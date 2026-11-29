# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-energy-per-answer: the energy per FLOP of a GPU, the watt-hours of one answer of a chat
model from its FLOPs, and how long everyday things run on that energy; the pictures of the learner's functions, and the
demo in which one answer grows from 100 to 20,000 tokens beside the published numbers.

The numbers. Published energy per answer: Alex de Vries (Joule, 2023) about 3 Wh for a GPT-3.5 question, an estimate
with 175 billion parameters, A100 servers at 800 W per GPU and 4,000 tokens in and 2,000 out (as Epoch AI sums it up);
Josh You for Epoch AI (7 February 2025) about 0.3 Wh for a typical GPT-4o question: 100 billion parameters used per
token, 2 FLOPs per parameter per token, 500 tokens, an H100 at 989 trillion FLOP/s reaching 10% of them, 1,500 W per GPU
with server and data center at 70% of it; with 10,000 tokens of input about 2.5 Wh, with 100,000 almost 40 Wh. Sam
Altman, The Gentle Singularity (June 2025): the average ChatGPT question about 0.34 Wh, "about what an oven would use in
a little over one second, or a high-efficiency lightbulb would use in a couple of minutes". Cooper Elsworth and others,
Google (arXiv 2508.15734, 21 August 2025): the median text answer of the Gemini app in May 2025 used 0.24 Wh, counting
the busy accelerators, the CPUs and memory, the idle machines kept ready and the data centers (PUE 1.09), 0.10 Wh for
the busy accelerators alone, 33 times less energy than in May 2024, "less energy than watching nine seconds of
television". Melanie Nakagawa and Juan Lavista Ferres, Microsoft (15 June 2026): a typical question to some of the
largest models uses 0.16 to 0.60 Wh, depending on its length, the model and the data center, 4 to 20 times less than
previous measurements; a PC of about 40 W and a microwave of 1,000 W as comparisons. GPUs at full speed, 16-bit dense
FLOP/s and the most power from the makers' datasheets: V100 125 trillion and 300 W, A100 312 trillion and 400 W, H100
989.4 trillion and 700 W, B200 2,250 trillion and 1,000 W in the HGX B200. The other watts of everyday things are round
typical values.

Every value a learner's code gives back is shown through html.escape."""
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-energy-per-answer"
LANGS = ("en", "nl")

# GPUs at full speed: 16-bit dense FLOP/s and the most power in watts, from the makers' datasheets
GPUS = [
    {"key": "v100", "name": "V100", "year": 2017, "flop_s": 125e12, "flop_text": "125e12", "watts": 300},
    {"key": "a100", "name": "A100", "year": 2020, "flop_s": 312e12, "flop_text": "312e12", "watts": 400},
    {"key": "h100", "name": "H100", "year": 2022, "flop_s": 989.4e12, "flop_text": "989.4e12", "watts": 700},
    {"key": "b200", "name": "B200", "year": 2024, "flop_s": 2250e12, "flop_text": "2250e12", "watts": 1000},
]
USED = 0.10            # the share of its FLOP/s an answering GPU reaches, as Epoch AI assumes
PER_FLOP = 7.1e-12     # joules per FLOP of an H100 at 700 W and a tenth of its FLOP/s, rounded
PUE = 1.09             # Google's data centers in 2025

# Epoch AI's estimate for a typical GPT-4o answer (February 2025)
EPOCH = {"active": 100e9, "tokens": 500, "flop_s": 989e12, "used": 0.10, "watts": 1500, "share": 0.70}

# The answers of the picture of answer_wh: parameters used per token and tokens written
SCENARIOS = [
    {"key": "small", "params": 8e9, "params_text": "8e9", "tokens": 300},
    {"key": "typical", "params": 100e9, "params_text": "100e9", "tokens": 500},
    {"key": "long", "params": 100e9, "params_text": "100e9", "tokens": 5000},
    {"key": "big", "params": 400e9, "params_text": "400e9", "tokens": 5000},
]

# Published energy per answer in Wh: a range where low and high differ
PUBLISHED = [
    {"key": "devries", "low": 3.0, "high": 3.0, "text": "3"},
    {"key": "epoch", "low": 0.3, "high": 0.3, "text": "0.3"},
    {"key": "openai", "low": 0.34, "high": 0.34, "text": "0.34"},
    {"key": "google", "low": 0.24, "high": 0.24, "text": "0.24"},
    {"key": "chips", "low": 0.10, "high": 0.10, "text": "0.10"},
    {"key": "microsoft", "low": 0.16, "high": 0.60, "text": "0.16–0.60"},
]
GOOGLE_WH = 0.24
OLD_WH = 3.0

# Everyday things and their watts: round typical values
EVERYDAY = {"lamp": 10, "pc": 40, "tv": 100, "microwave": 1000, "kettle": 2000}

DEMO_PARAMS = 100e9
DEMO_VALUES = [100, 200, 500, 1000, 2000, 5000, 10000, 20000]
PICTURE_SECONDS = 3   # what the learner's function gets for all calls of a picture together


def joules_per_flop(watts, flop_s, used):
    per_flop = watts / (flop_s * used)
    return per_flop


def answer_wh(params, tokens, per_flop, pue):
    flops = 2 * params * tokens
    wh = flops * per_flop * pue / 3600
    return wh


def seconds_of(wh, things):
    result = {}
    for name in things:
        result[name] = 3600 * wh / things[name]
    return result


def demo_wh(tokens: float) -> float:
    """The demo's estimate: 100 billion parameters on H100 GPUs at a tenth of their FLOP/s, and a PUE of 1.09."""
    return answer_wh(DEMO_PARAMS, tokens, PER_FLOP, PUE)


def facts() -> dict:
    """The numbers the lesson's texts use, worked out here."""
    e = EPOCH
    flops = 2 * e["active"] * e["tokens"]
    seconds = flops / (e["flop_s"] * e["used"])
    joules = seconds * e["watts"] * e["share"]
    full = {g["key"]: joules_per_flop(g["watts"], g["flop_s"], 1.0) for g in GPUS}
    tenth = {g["key"]: joules_per_flop(g["watts"], g["flop_s"], USED) for g in GPUS}
    return {
        "epoch_flops": flops, "epoch_seconds": seconds, "epoch_joules": joules, "epoch_wh": joules / 3600,
        "full": full, "tenth": tenth, "fall": full["v100"] / full["b200"],
        "answers": {s["key"]: answer_wh(s["params"], s["tokens"], PER_FLOP, PUE) for s in SCENARIOS},
        "seconds": seconds_of(GOOGLE_WH, EVERYDAY), "altman": seconds_of(0.34, {"oven": 1000, "lamp": 10}),
        "demo": {v: demo_wh(v) for v in DEMO_VALUES},
        "google_ratio": 0.24 / 0.10,
    }


# ======== numbers and drawing =================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _local(text_: str, lang: str) -> str:
    """1,234.5 as Dutch writes it: 1.234,5."""
    return text_.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else text_


def whole(n: float, lang: str) -> str:
    """A whole number with its thousands marked: 1,287,000, in Dutch 1.287.000."""
    return _local(f"{int(round(n)):,}", lang).replace("-", "−")


def number(x: float, lang: str, digits: int = 1) -> str:
    """A number with `digits` decimals and its thousands marked: 21.6, in Dutch 21,6."""
    return _local(f"{x:,.{digits}f}", lang).replace("-", "−")


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


_HALO = ";paint-order:stroke;stroke:var(--ea-page);stroke-width:3px;stroke-linejoin:round"


def _t(x: float, y: float, text_: str, size_: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", halo: bool = False) -> str:
    """A text; with a halo, a line drawn before it stops short of the letters."""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size_}px;'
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


def _dot(x: float, y: float, r: float, style: str) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="{style}"/>'


def _arrow(points: list, stroke: str = "var(--ea-ink-2)", width: float = 1.4) -> str:
    """A line through `points` with an arrowhead at the last one."""
    (xa, ya), (xb, yb) = points[-2], points[-1]
    d = math.hypot(xb - xa, yb - ya) or 1.0
    ux, uy = (xb - xa) / d, (yb - ya) / d
    tip, back, side = (xb, yb), (xb - 7 * ux, yb - 7 * uy), (-uy * 3.5, ux * 3.5)
    shaft = points[:-1] + [back]
    head = (f"{tip[0]:.1f},{tip[1]:.1f} {back[0] + side[0]:.1f},{back[1] + side[1]:.1f} "
            f"{back[0] - side[0]:.1f},{back[1] - side[1]:.1f}")
    return (f'<polyline points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in shaft)}" '
            f'style="fill:none;stroke:{stroke};stroke-width:{width}"/>'
            f'<polygon points="{head}" style="fill:{stroke}"/>')


def _log_x(v: float, lo: float, hi: float, x0: float, x1: float) -> float:
    """Where v sits on a log scale from lo at x0 to hi at x1; values outside stay at the ends."""
    v = min(max(v, lo), hi)
    return x0 + (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (x1 - x0)


def _wh(v: float, lang: str) -> str:
    """Watt-hours with two significant decimals for small values: 0.010, 0.21, 2.15, 8.6."""
    if v < 0.1:
        return number(v, lang, 3)
    if v < 10:
        return number(v, lang, 2)
    return number(v, lang, 1)


# ======== the picture of the idea: from FLOPs to watt-hours ==================================================================

IDEA_TEXT = {
    "en": {"boxes": [("FLOPs of the answer", "2 × parameters × tokens"),
                     ("joules in the GPUs", "watts ÷ FLOP/s reached, per FLOP"),
                     ("joules from the grid", "with cooling and conversion"),
                     ("watt-hours of the answer", "")],
           "steps": ["× energy per FLOP", "× PUE", "÷ 3,600"],
           "head": "a typical answer:",
           "values": ["100 trillion", "710 J", "774 J", "0.21 Wh"],
           "alt": "Four boxes from top to bottom joined by arrows: the FLOPs of the answer, 2 times the parameters times "
                  "the tokens; times the energy per FLOP gives the joules in the GPUs; times the PUE the joules from "
                  "the grid; divided by 3,600 the watt-hours. Beside them a typical answer: 100 trillion FLOPs, 710 "
                  "joules, 774 joules, 0.21 Wh."},
    "nl": {"boxes": [("FLOPs van het antwoord", "2 × parameters × tokens"),
                     ("joule in de GPU's", "watt ÷ gehaalde FLOP/s, per FLOP"),
                     ("joule uit het net", "met koeling en omzetting"),
                     ("wattuur van het antwoord", "")],
           "steps": ["× energie per FLOP", "× PUE", "÷ 3.600"],
           "head": "een gewoon antwoord:",
           "values": ["100 biljoen", "710 J", "774 J", "0,21 Wh"],
           "alt": "Vier blokken van boven naar beneden, verbonden door pijlen: de FLOPs van het antwoord, 2 keer de "
                  "parameters keer de tokens; keer de energie per FLOP geeft het aantal joule in de GPU's; keer de PUE "
                  "het aantal joule uit het net; gedeeld door 3.600 het aantal wattuur. Ernaast een gewoon antwoord: "
                  "100 biljoen FLOPs, 710 joule, 774 joule, 0,21 Wh."},
}


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    x0, width = 6, 176
    mid = x0 + width / 2
    parts = [_t(196, 11, w["head"], 9, 600, "var(--ea-ink-3)")]
    for k, (main, sub) in enumerate(w["boxes"]):
        y0 = 18 + k * 50
        last = k == len(w["boxes"]) - 1
        parts.append(_rect(x0, y0, width, 30, "fill:var(--ea-page);stroke:"
                           + ("var(--ea-ink);stroke-width:1.4" if last else "var(--ea-line);stroke-width:1"), 3))
        if sub:
            parts.append(_t(mid, y0 + 13, main, 10.5, 700, "var(--ea-ink)", "middle"))
            parts.append(_t(mid, y0 + 25, sub, 9, 400, "var(--ea-ink-3)", "middle"))
        else:
            parts.append(_t(mid, y0 + 19, main, 10.5, 700, "var(--ea-ink)", "middle"))
        parts.append(_t(196, y0 + 19, w["values"][k], 10.5, 700 if last else 400,
                        "var(--ea-ink)" if last else "var(--ea-ink-2)"))
        if not last:
            parts.append(_arrow([(mid, y0 + 31), (mid, y0 + 49)], "var(--ea-ink-3)", 1.2))
            parts.append(_t(mid + 8, y0 + 44, w["steps"][k], 9.5, 600, "var(--ea-ink-2)"))
    return _svg(206, w["alt"], parts)


# ======== the pictures of the learner's work ==================================================================================

YOURS_TEXT = {
    "en": {"flop": {
               "title": "Your energy per FLOP of four GPUs",
               "intro": "Four NVIDIA GPUs from 2017 to 2024 at their most power. Your `joules_per_flop` gives the "
                        "picojoules per FLOP at all of their FLOP/s, and at a tenth of them, as when they answer.",
               "gpu": "{name} ({year}), {watts} W",
               "full": "at full speed", "tenth": "at a tenth of the FLOP/s", "unit": "picojoules per FLOP, yours",
               "none": "Your `joules_per_flop` stops with an error, takes too long, or does not give a number above 0 "
                       "for each GPU, so the picture waits.",
               "right": "At full speed, the energy per FLOP fell from 2.40 picojoules on the V100 to 0.44 on the B200, "
                        "5.4 times less. An H100 that reaches a tenth of its FLOP/s uses 7.07 picojoules per FLOP, ten "
                        "times as much as at full speed.",
               "off": "Your function gives `{got}` for `joules_per_flop({watts}, {flop_s}, {used})`, and that GPU uses "
                      "`{want}` joules per FLOP.",
               "alt": "Four rows, the V100, A100, H100 and B200, each with a thin bar for the picojoules per FLOP at "
                      "full speed and a thick bar for a tenth of the FLOP/s; the bars get shorter from 2017 to 2024."},
           "answer": {
               "title": "Your watt-hours of four answers",
               "intro": "Four answers on H100 GPUs at a tenth of their FLOP/s (`7.1e-12` joules per FLOP) and a PUE "
                        "of 1.09. The dots are what your `answer_wh` gives, on a log scale; the dashed lines are two "
                        "published numbers.",
               "labels": {"small": "8 billion parameters, 300 tokens", "typical": "100 billion parameters, 500 tokens",
                          "long": "100 billion parameters, 5,000 tokens", "big": "400 billion parameters, 5,000 tokens"},
               "google": "Google, measured: 0.24", "devries": "estimate of 2023: 3", "unit": "Wh per answer, log scale",
               "none": "Your `answer_wh` stops with an error, takes too long, or does not give a number above 0 for "
                       "each answer, so the picture waits.",
               "right": "The energy grows with the parameters times the tokens: from 0.010 Wh for a small model and a "
                        "short answer to 8.6 Wh for 400 billion parameters and 5,000 tokens, more than 800 times as "
                        "much. Only the typical answer lands near Google's 0.24 Wh.",
               "off": "Your function gives `{got}` for `answer_wh({params}, {tokens}, 7.1e-12, 1.09)`, and that answer "
                      "takes `{want}` Wh.",
               "alt": "Four rows, one per answer, each with a dot on a log scale of watt-hours; dashed lines mark "
                      "Google's measured 0.24 Wh and the estimate of 3 Wh from 2023."},
           "seconds": {
               "title": "Your seconds on Google's 0.24 Wh",
               "intro": "How long five everyday things run on the energy of Google's median answer, as your "
                        "`seconds_of` gives it, on a log scale.",
               "labels": {"lamp": "LED lamp, 10 W", "pc": "PC, 40 W", "tv": "TV, 100 W", "microwave": "microwave, 1,000 W",
                          "kettle": "kettle, 2,000 W"},
               "unit": "seconds, log scale",
               "none": "Your `seconds_of` stops with an error, takes too long, or does not give back a dict, so the "
                       "picture waits.",
               "right": "On 0.24 Wh, a 10 W LED lamp burns 86.4 seconds, a TV of 100 W 8.6 seconds, as Google wrote, "
                        "and a kettle of 2,000 W less than half a second.",
               "missing": "Your function gives no number for `\"{name}\"`.",
               "off": "Your function gives `{got}` for `\"{name}\"`, and at {watts} W, 0.24 Wh lasts `{want}` "
                      "seconds.",
               "alt": "Five rows, from an LED lamp to a kettle, each with a bar for the seconds it runs on 0.24 Wh, "
                      "on a log scale from a tenth of a second to five minutes."}},
    "nl": {"flop": {
               "title": "Je energie per FLOP van vier GPU's",
               "intro": "Vier GPU's van NVIDIA van 2017 tot 2024 op het hoogste vermogen. Je `joules_per_flop` geeft "
                        "het aantal picojoule per FLOP bij alle FLOP/s, en bij een tiende ervan, zoals bij het "
                        "antwoorden.",
               "gpu": "{name} ({year}), {watts} W",
               "full": "op volle snelheid", "tenth": "bij een tiende van de FLOP/s", "unit": "picojoule per FLOP, van jou",
               "none": "Je `joules_per_flop` stopt met een fout, duurt te lang, of geeft niet voor elke GPU een getal "
                       "boven 0, dus wacht het plaatje.",
               "right": "Op volle snelheid daalde de energie per FLOP van 2,40 picojoule op de V100 naar 0,44 op de "
                        "B200, 5,4 keer minder. Een H100 met een tiende van de FLOP/s gebruikt 7,07 picojoule per "
                        "FLOP, tien keer zoveel als op volle snelheid.",
               "off": "Je functie geeft `{got}` voor `joules_per_flop({watts}, {flop_s}, {used})`, en deze GPU gebruikt "
                      "`{want}` joule per FLOP.",
               "alt": "Vier rijen, de V100, A100, H100 en B200, elk met een dunne balk voor het aantal picojoule per "
                      "FLOP op volle snelheid en een dikke balk voor een tiende van de FLOP/s; de balken worden korter "
                      "van 2017 tot 2024."},
           "answer": {
               "title": "Je wattuur van vier antwoorden",
               "intro": "Vier antwoorden op H100-GPU's met een tiende van de FLOP/s (`7.1e-12` joule per FLOP) en een "
                        "PUE van 1,09. De stippen zijn wat je `answer_wh` geeft, op een logaritmische schaal; de lijnen "
                        "van streepjes zijn twee gepubliceerde getallen.",
               "labels": {"small": "8 miljard parameters, 300 tokens", "typical": "100 miljard parameters, 500 tokens",
                          "long": "100 miljard parameters, 5.000 tokens", "big": "400 miljard parameters, 5.000 tokens"},
               "google": "Google, gemeten: 0,24", "devries": "schatting uit 2023: 3",
               "unit": "Wh per antwoord, logaritmische schaal",
               "none": "Je `answer_wh` stopt met een fout, duurt te lang, of geeft niet voor elk antwoord een getal "
                       "boven 0, dus wacht het plaatje.",
               "right": "De energie groeit met de parameters keer de tokens: van 0,010 Wh voor een klein model en een "
                        "kort antwoord tot 8,6 Wh voor 400 miljard parameters en 5.000 tokens, meer dan 800 keer "
                        "zoveel. Alleen het gewone antwoord komt in de buurt van de 0,24 Wh van Google.",
               "off": "Je functie geeft `{got}` voor `answer_wh({params}, {tokens}, 7.1e-12, 1.09)`, en dit antwoord "
                      "kost `{want}` Wh.",
               "alt": "Vier rijen, één per antwoord, elk met een stip op een logaritmische schaal van wattuur; lijnen "
                      "van streepjes markeren de gemeten 0,24 Wh van Google en de schatting van 3 Wh uit 2023."},
           "seconds": {
               "title": "Je seconden op de 0,24 Wh van Google",
               "intro": "Hoe lang vijf gewone apparaten draaien op de energie van het mediane antwoord van Google, "
                        "volgens je `seconds_of`, op een logaritmische schaal.",
               "labels": {"lamp": "ledlamp, 10 W", "pc": "pc, 40 W", "tv": "tv, 100 W", "microwave": "magnetron, 1.000 W",
                          "kettle": "waterkoker, 2.000 W"},
               "unit": "seconden, logaritmische schaal",
               "none": "Je `seconds_of` stopt met een fout, duurt te lang, of geeft geen dict terug, dus wacht het "
                       "plaatje.",
               "right": "Op 0,24 Wh brandt een ledlamp van 10 W 86,4 seconden en een tv van 100 W 8,6 seconden, zoals "
                        "Google schreef, en een waterkoker van 2.000 W nog geen halve seconde.",
               "missing": "Je functie geeft geen getal voor `\"{name}\"`.",
               "off": "Je functie geeft `{got}` voor `\"{name}\"`, en bij {watts} W duurt 0,24 Wh `{want}` seconden.",
               "alt": "Vijf rijen, van een ledlamp tot een waterkoker, elk met een balk voor het aantal seconden op "
                      "0,24 Wh, op een logaritmische schaal van een tiende seconde tot vijf minuten."}},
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
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        try:
            import numpy as np
            if isinstance(v, np.ndarray) and v.size == 1 and v.dtype.kind in "iuf":
                v = v.item()
            elif isinstance(v, (np.integer, np.floating)):
                v = v.item()
            else:
                return None
        except ImportError:
            return None
    try:
        v = float(v)
    except (OverflowError, ValueError, TypeError):
        return None
    return v if math.isfinite(v) else None


def _code_number(v) -> str:
    """A number the way code writes it: 21588000, 0.7, 7.074994946432181e-12."""
    r = _real(v)
    if r is None:
        text_ = check._as_value(v)
        return text_ if len(text_) <= 60 else text_[:57] + "..."
    if r.is_integer() and abs(r) < 1e15:
        return str(int(r))
    return repr(r) if 1e-4 <= abs(r) < 1e15 or r == 0 else f"{r:.6g}"


def _close(a, b) -> bool:
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-30)


def _value_label(parts: list, x_end: float, y: float, shown: str, off: bool) -> None:
    """The number of a bar: right of its end, or inside its end when it would not fit."""
    if x_end + 4 + 6.2 * len(shown) < 330:
        parts.append(_t(x_end + 4, y, shown, 9.5, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)", halo=True))
    else:
        parts.append(_t(x_end - 4, y, shown, 9.5, 600, "var(--ea-page)", "end"))


def flop_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["flop"]
    fn = _fn(seen)
    calls = [(g["watts"], g["flop_s"], used) for g in GPUS for used in (1.0, USED)]
    got = _call(lambda: [fn(*c) for c in calls]) if fn else _STOPPED
    values = [_real(v) for v in got] if isinstance(got, list) else [None]
    if any(v is None or v <= 0 for v in values):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, scale = 120, 150 / 25
    parts = [_t(x0, 11, w["unit"], 9, 600, "var(--ea-ink-3)"),
             _rect(6, 18, 14, 5, "fill:var(--ea-ink-3)", 1), _t(24, 23, w["full"], 9, 400, "var(--ea-ink-2)"),
             _rect(120, 16, 14, 8, "fill:var(--ea-ink-2)", 1), _t(138, 23, w["tenth"], 9, 400, "var(--ea-ink-2)")]
    said = w["right"]
    for k, g in enumerate(GPUS):
        y = 42 + k * 38
        parts.append(_t(6, y + 11, w["gpu"].format(name=g["name"], year=g["year"], watts=whole(g["watts"], lang)),
                        9.5, 400, "var(--ea-ink-2)"))
        for j, used in enumerate((1.0, USED)):
            v = values[2 * k + j]
            want = joules_per_flop(g["watts"], g["flop_s"], used)
            off = not _close(v, want)
            pj = v * 1e12
            width = max(scale * min(pj, 25), 1.5)
            top, height = (y, 6) if j == 0 else (y + 9, 10)
            fill = "var(--ea-loss)" if off else ("var(--ea-ink-3)" if j == 0 else "var(--ea-ink-2)")
            parts.append(_rect(x0, top, width, height, f"fill:{fill}", 1))
            shown = number(pj, lang, 2) if pj < 1000 else f"{v:.3g}"
            _value_label(parts, x0 + width, top + height - 0.5, shown, off)
            if off and said == w["right"]:
                said = w["off"].format(got=_code_number(v), watts=g["watts"], flop_s=g["flop_text"], used=used,
                                       want=_code_number(want))
    parts.append(_line(x0, 32, x0, 42 + 4 * 38 - 14, "var(--ea-line)"))
    body = _note(w["intro"]) + _svg(42 + 4 * 38 - 8, w["alt"], parts) + _note(said, _UI if said == w["right"] else _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


def answer_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["answer"]
    fn = _fn(seen)
    got = _call(lambda: [fn(s["params"], s["tokens"], PER_FLOP, PUE) for s in SCENARIOS]) if fn else _STOPPED
    values = [_real(v) for v in got] if isinstance(got, list) else [None]
    if any(v is None or v <= 0 for v in values):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    lo, hi, x0, x1 = 0.003, 30, 40, 316
    bottom = 40 + 4 * 34 - 8

    def px(v: float) -> float:
        return _log_x(v, lo, hi, x0, x1)

    parts = []
    for tick in (0.01, 0.1, 1, 10):
        parts.append(_line(px(tick), bottom, px(tick), bottom + 4, "var(--ea-ink-3)"))
        parts.append(_t(px(tick), bottom + 14, _local(f"{tick:g}", lang), 9, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(x1, bottom + 27, w["unit"], 9, 400, "var(--ea-ink-3)", "end"))
    for ref, value, y_label in (("google", GOOGLE_WH, 11), ("devries", OLD_WH, 23)):
        parts.append(_line(px(value), y_label + 4, px(value), bottom, "var(--ea-ink-3)", 1, "3 3"))
    parts.append(_t(px(GOOGLE_WH), 11, w["google"], 9, 400, "var(--ea-ink-2)", "middle", halo=True))
    parts.append(_t(px(OLD_WH), 23, w["devries"], 9, 400, "var(--ea-ink-2)", "middle", halo=True))
    said = w["right"]
    for k, (s, v) in enumerate(zip(SCENARIOS, values)):
        y = 40 + k * 34
        want = answer_wh(s["params"], s["tokens"], PER_FLOP, PUE)
        off = not _close(v, want)
        parts.append(_line(x0, y + 12, x1, y + 12, "var(--ea-line)"))
        parts.append(_t(6, y + 2, w["labels"][s["key"]], 9.5, 400, "var(--ea-ink-2)", halo=True))
        x = px(v)
        parts.append(_dot(x, y + 12, 4, "fill:var(--ea-loss)" if off else "fill:var(--ea-ink)"))
        shown = (_wh(v, lang) if v < 10 ** 6 else _code_number(v)) + " Wh"
        if x + 8 + 5.8 * len(shown) < 330:
            parts.append(_t(x + 8, y + 15.5, shown, 9.5, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)", halo=True))
        else:
            parts.append(_t(x - 8, y + 15.5, shown, 9.5, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)", "end",
                            halo=True))
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(v), params=s["params_text"], tokens=s["tokens"],
                                   want=_code_number(want))
    body = _note(w["intro"]) + _svg(bottom + 32, w["alt"], parts) + _note(said, _UI if said == w["right"] else _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


def _few(x: float, lang: str) -> str:
    """A number of seconds for a bar: 86.4, 0.86, 0.0024, 150,000."""
    if abs(x) >= 1e15:
        return f"{x:.3g}"
    if abs(x) >= 1000:
        return whole(x, lang)
    if abs(x) >= 1:
        return number(x, lang, 1)
    if abs(x) >= 0.01 or x == 0:
        return number(x, lang, 2)
    return _local(f"{x:.2g}", lang)


def seconds_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["seconds"]
    fn = _fn(seen)
    got = _call(lambda: fn(GOOGLE_WH, copy.deepcopy(EVERYDAY))) if fn else _STOPPED
    if not isinstance(got, dict):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = seconds_of(GOOGLE_WH, EVERYDAY)
    lo, hi, x0, x1 = 0.1, 300, 120, 316
    bottom = 18 + 5 * 26

    def px(v: float) -> float:
        return _log_x(v, lo, hi, x0, x1)

    parts = []
    for tick, text_ in ((0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")):
        parts.append(_line(px(tick), 12, px(tick), bottom, "var(--ea-line)"))
        parts.append(_t(px(tick), bottom + 12, _local(text_, lang), 9, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(x1, bottom + 25, w["unit"], 9, 400, "var(--ea-ink-3)", "end"))
    said = w["right"]
    for k, name in enumerate(EVERYDAY):
        y = 18 + k * 26
        parts.append(_t(6, y + 11, w["labels"][name], 9.5, 400, "var(--ea-ink-2)"))
        mine = _real(got.get(name)) if name in got else None
        if mine is None:
            parts.append(_t(x0 + 4, y + 11, "?", 9.5, 600, "var(--ea-loss-text)"))
            if said == w["right"]:
                said = (w["missing"].format(name=name) if name not in got
                        else w["off"].format(got=_code_number(got[name]), name=name, watts=whole(EVERYDAY[name], lang),
                                             want=_code_number(want[name])))
            continue
        off = not _close(mine, want[name])
        width = max(px(mine) - x0, 1.5) if mine > 0 else 1.5
        parts.append(_rect(x0, y + 3, width, 11, "fill:var(--ea-loss)" if off else "fill:var(--ea-ink-2)", 1.5))
        _value_label(parts, x0 + width, y + 12, _few(mine, lang), off)
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(mine), name=name, watts=whole(EVERYDAY[name], lang),
                                   want=_code_number(want[name]))
    body = _note(w["intro"]) + _svg(bottom + 30, w["alt"], parts) + _note(said, _UI if said == w["right"] else _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: one answer from 100 to 20,000 tokens ======================================================================

DEMO_TEXT = {
    "en": {"labels": {"devries": "de Vries, estimate, 2023", "epoch": "Epoch AI, estimate, 2025",
                      "openai": "OpenAI, average, 2025", "google": "Google, measured, 2025",
                      "chips": "Google, chips alone", "microsoft": "Microsoft, typical, 2026"},
           "estimate": "estimate: {wh} Wh", "unit": "Wh per answer, log scale",
           "seconds": "{n} seconds", "minutes": "{n} minutes",
           "said": "{v} tokens: about {wh} Wh, {times} times Google's measured 0.24 Wh. A 10 W LED lamp burns {t} on it.",
           "alt": "Six rows of published energy per answer on a log scale of watt-hours, from 0.10 to 3 Wh, with a "
                  "vertical line for the estimate of an answer of the chosen length; the line moves right as the "
                  "answer gets longer."},
    "nl": {"labels": {"devries": "de Vries, schatting, 2023", "epoch": "Epoch AI, schatting, 2025",
                      "openai": "OpenAI, gemiddeld, 2025", "google": "Google, gemeten, 2025",
                      "chips": "Google, alleen chips", "microsoft": "Microsoft, gewoon, 2026"},
           "estimate": "schatting: {wh} Wh", "unit": "Wh per antwoord, logaritmische schaal",
           "seconds": "{n} seconden", "minutes": "{n} minuten",
           "said": "{v} tokens: ongeveer {wh} Wh, {times} keer de gemeten 0,24 Wh van Google. Een ledlamp van 10 W "
                   "brandt er {t} op.",
           "alt": "Zes rijen met gepubliceerde energie per antwoord op een logaritmische schaal van wattuur, van 0,10 "
                  "tot 3 Wh, met een verticale lijn voor de schatting van een antwoord met de gekozen lengte; de lijn "
                  "schuift naar rechts als het antwoord langer wordt."},
}


def _lamp_time(wh: float, lang: str) -> str:
    w = DEMO_TEXT[lang]
    seconds = 3600 * wh / EVERYDAY["lamp"]
    if seconds < 90:
        return w["seconds"].format(n=whole(seconds, lang))
    return w["minutes"].format(n=number(seconds / 60, lang, 1))


def frame(v: float, lang: str) -> tuple[str, str]:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    g = min(DEMO_VALUES, key=lambda d: abs(d - float(v)))
    wh = demo_wh(g)
    lo, hi, x0, x1 = 0.01, 30, 136, 318
    top, row = 34, 20
    bottom = top + len(PUBLISHED) * row - 6

    def px(value: float) -> float:
        return _log_x(value, lo, hi, x0, x1)

    parts = []
    for tick in (0.01, 0.1, 1, 10):
        parts.append(_line(px(tick), top - 8, px(tick), bottom, "var(--ea-line)"))
        parts.append(_t(px(tick), bottom + 12, _local(f"{tick:g}", lang), 9, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(x1, bottom + 25, w["unit"], 9, 400, "var(--ea-ink-3)", "end"))
    # the estimate: a line across the rows, drawn before their labels
    x = px(wh)
    parts.append(_line(x, top - 12, x, bottom, "var(--ea-ink)", 1.8))
    label = w["estimate"].format(wh=_wh(wh, lang))
    width = 5.4 * len(label)
    lx = min(max(x, x0 + width / 2), 330 - width / 2 - 2)
    parts.append(_t(lx, top - 16, label, 9.5, 700, "var(--ea-ink)", "middle", halo=True))
    for k, p in enumerate(PUBLISHED):
        y = top + k * row
        parts.append(_t(6, y + 3.5, w["labels"][p["key"]], 9, 400, "var(--ea-ink-2)"))
        if p["low"] == p["high"]:
            parts.append(_dot(px(p["low"]), y, 3.5, "fill:var(--ea-ink-2)"))
            end = px(p["low"]) + 6
        else:
            parts.append(_rect(px(p["low"]), y - 3, px(p["high"]) - px(p["low"]), 6, "fill:var(--ea-ink-3)", 2))
            end = px(p["high"]) + 4
        parts.append(_t(end, y + 3.5, _local(p["text"], lang), 8.5, 400, "var(--ea-ink-3)", halo=True))
    said = w["said"].format(v=whole(g, lang), wh=_wh(wh, lang), times=number(wh / GOOGLE_WH, lang, 1),
                            t=_lamp_time(wh, lang))
    return _svg(bottom + 31, w["alt"], parts), said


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


def _show_number(v) -> str:
    text_ = _code_number(v)
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_number(a, b) -> bool:
    """The same number, within one part in a billion."""
    ra, rb = _real(a), _real(b)
    if ra is None or rb is None:
        return check.same_value(a, b)
    return math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-30)


class _NamedDict(dict):
    """A dict that a check message calls by its name in the lesson, such as EVERYDAY. The learner's code gets a plain
    copy."""

    def __init__(self, items, name):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(dict(self), memo)


_EVERYDAY = _NamedDict(EVERYDAY, "EVERYDAY")


class _Num(float):
    """A number that a check message writes the way the lesson does, such as `989.4e12`. The learner's code gets a
    plain float."""

    def __new__(cls, value, shown):
        obj = super().__new__(cls, value)
        obj.shown = shown
        return obj

    def __repr__(self):
        return self.shown

    def __deepcopy__(self, memo):
        return float(self)


def _n(text_: str) -> _Num:
    return _Num(float(text_), text_)


def _short(r: float) -> str:
    """A number for a dict in a message: 86.4, 0.864, 1080, 150000, 7.07e-13."""
    if r.is_integer() and abs(r) < 1e15:
        return str(int(r))
    if 1000 <= abs(r) < 1e15:
        return f"{r:.0f}"
    if 1e-3 <= abs(r) < 1000:
        return f"{r:.4g}"
    return f"{r:.3g}"


def _show_dict(v) -> str:
    """A dict the way the check writes it: a few entries, rounded, and how many there are."""
    if not isinstance(v, dict):
        text_ = _code_number(v)
    else:
        items = []
        for key, value in list(v.items())[:3]:
            r = _real(value)
            items.append(f"{check._as_value(key)[:20]}: " + (_short(r) if r is not None else check._as_value(value)[:20]))
        rest = f", … {len(v)} in all" if len(v) > 3 else ""
        text_ = "{" + ", ".join(items) + rest + "}"
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_dict(a, b) -> bool:
    if not isinstance(a, dict) or not isinstance(b, dict) or set(a) != set(b):
        return False
    return all(_real(a[k]) is not None and _same_number(a[k], b[k]) for k in a)


def _f(line: str) -> str:
    return ("def joules_per_flop(watts, flop_s, used):\n"
            f"    per_flop = {line}\n"
            "    return per_flop\n")


_F_START = _f("...")
_F = _f("watts / (flop_s * used)")
_F_NO_USED = _f("watts / flop_s")
_F_BRACKETS = _f("watts / flop_s * used")
_F_UPSIDE = _f("flop_s * used / watts")


def _a(line: str) -> str:
    return ("def answer_wh(params, tokens, per_flop, pue):\n"
            "    flops = 2 * params * tokens            # the FLOPs of the whole answer\n"
            f"    wh = {line}\n"
            "    return wh\n")


_A_START = _a("...")
_A = _a("flops * per_flop * pue / 3600")
_A_NO_PUE = _a("flops * per_flop / 3600")
_A_JOULES = _a("flops * per_flop * pue")
_A_THOUSAND = _a("flops * per_flop * pue / 1000")
_A_DIVIDE_PUE = _a("flops * per_flop / pue / 3600")


def _s(value: str) -> str:
    return ("def seconds_of(wh, things):\n"
            "    result = {}                     # name: seconds\n"
            "    for name in things:\n"
            f"        result[name] = {value}\n"
            "    return result\n")


_S_START = _s("...")
_S = _s("3600 * wh / things[name]")
_S_HOURS = _s("wh / things[name]")
_S_MINUTES = _s("60 * wh / things[name]")
_S_UPSIDE = _s("3600 * things[name] / wh")
_S_JOULES = _s("3600 * wh")

EXERCISES = {
    "flop": FunctionBox(
        name="flop",
        function="joules_per_flop",
        start=_F_START,
        solution=_F,
        show=_show_number,
        compare=_same_number,
        visible=[(700, _n("989.4e12"), 0.1)],
        hidden=[(300, _n("125e12"), 1.0), (1000, _n("2250e12"), 0.5), (1050, _n("989e12"), 0.1), (400, _n("312e12"), 0.25),
                (2, 4, 0.5)],
        first=[_DOTS],
        picture=flop_picture,
        mistakes=[
            Mistake("no-used", wrong=_F_NO_USED,
                    en="`{call}` gives {got}, ten times too little, and it should give {want}: that is the energy per FLOP when the GPU reaches all of its FLOP/s. It uses its watts while it does a tenth of the work. What do you multiply `flop_s` by?",
                    nl="`{call}` geeft {got}, tien keer te weinig, en het moet {want} zijn: zoveel energie per FLOP kost het als de GPU alle FLOP/s haalt. De GPU gebruikt het vermogen terwijl een tiende van het werk gebeurt. Waarmee vermenigvuldig je `flop_s`?"),
            Mistake("brackets", wrong=_F_BRACKETS,
                    en="`{call}` gives {got}, a hundred times too little, and it should give {want}: without brackets, Python first divides by `flop_s` and then multiplies by `used`. How do you make Python divide by `flop_s` times `used`?",
                    nl="`{call}` geeft {got}, honderd keer te weinig, en het moet {want} zijn: zonder haakjes deelt Python eerst door `flop_s` en vermenigvuldigt Python daarna met `used`. Hoe laat je Python delen door `flop_s` keer `used`?"),
            Mistake("upside-down", wrong=_F_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: your number is FLOPs per joule, the work for each joule. Which of the two goes on top for the joules per FLOP?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je getal is FLOPs per joule, het werk per joule. Welke van de twee komt bovenaan voor het aantal joule per FLOP?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `per_flop` gets the joules per FLOP of the work the GPU really does.",
                      "nl": "Vervang de `...` zodat `per_flop` het aantal joule per FLOP krijgt van het werk dat de GPU echt doet."},
            "arguments": {"en": "The check calls `{call}`, with the watts, the FLOP/s and the share reached, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(watts, flop_s, used)`?",
                          "nl": "De check roept `{call}` aan, met het aantal watt, de FLOP/s en het gehaalde deel, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(watts, flop_s, used)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `per_flop` divide the watts by the FLOP/s the GPU really reaches?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt `per_flop` het aantal watt door de echt gehaalde FLOP/s?"},
            "almost": {"en": "Right for the H100. But `{call}` gives {got}, and it should give {want}. Does your function use `watts`, `flop_s` and `used`, and no fixed numbers?",
                       "nl": "Goed voor de H100. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `watts`, `flop_s` en `used`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return per_flop`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return per_flop`?"},
            "correct": {"en": "Right in all {n} cases. An H100 at a tenth of its FLOP/s uses about 7.1 picojoules per FLOP. In the picture: how much less does a B200 use than a V100?",
                        "nl": "Goed in alle {n} gevallen. Een H100 met een tiende van de FLOP/s gebruikt ongeveer 7,1 picojoule per FLOP. In het plaatje: hoeveel minder gebruikt een B200 dan een V100?"},
        },
    ),
    "answer": FunctionBox(
        name="answer",
        function="answer_wh",
        start=_A_START,
        solution=_A,
        show=_show_number,
        compare=_same_number,
        visible=[(_n("100e9"), 500, 7.1e-12, 1.09)],
        hidden=[(_n("8e9"), 300, 7.1e-12, 1.09), (_n("400e9"), 5000, 7.1e-12, 1.09), (1000, 1, 1.0, 1.0),
                (1, 1800, 1.0, 1.5), (_n("175e9"), 2000, 1e-11, 1.2)],
        first=[_DOTS],
        picture=answer_picture,
        mistakes=[
            Mistake("no-pue", wrong=_A_NO_PUE,
                    en="`{call}` gives {got}, and it should give {want}: that is the energy in the GPUs alone. The building takes more from the grid for cooling and conversion. Which number says how much more?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zoveel energie gaat er alleen in de GPU's. Het gebouw haalt meer uit het net voor koeling en omzetting. Welk getal zegt hoeveel meer?"),
            Mistake("joules", wrong=_A_JOULES,
                    en="`{call}` gives {got}, 3,600 times too much, and it should give {want}: those are joules, the energy of one watt for one second. How many seconds make an hour?",
                    nl="`{call}` geeft {got}, 3.600 keer te veel, en het moet {want} zijn: dat is het aantal joule (één joule is de energie van één watt gedurende één seconde). Hoeveel seconden is een uur?"),
            Mistake("thousand", wrong=_A_THOUSAND,
                    en="`{call}` gives {got}, and it should give {want}: dividing by 1,000 turns joules into kilojoules, not into watt-hours. How many joules make one watt-hour?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: delen door 1.000 maakt van joule kilojoule, geen wattuur. Hoeveel joule is één wattuur?"),
            Mistake("divide-pue", wrong=_A_DIVIDE_PUE,
                    en="`{call}` gives {got}, and it should give {want}: dividing by the PUE makes the energy from the grid smaller than the energy in the GPUs. Does the grid give more or less than the GPUs use?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: delen door de PUE maakt de energie uit het net kleiner dan de energie in de GPU's. Levert het net meer of minder dan de GPU's gebruiken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `wh` gets the watt-hours of the answer from the grid.",
                      "nl": "Vervang de `...` zodat `wh` het aantal wattuur van het antwoord uit het net krijgt."},
            "arguments": {"en": "The check calls `{call}`, with the parameters, the tokens, the energy per FLOP and the PUE, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(params, tokens, per_flop, pue)`?",
                          "nl": "De check roept `{call}` aan, met de parameters, de tokens, de energie per FLOP en de PUE, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(params, tokens, per_flop, pue)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `wh` multiply the FLOPs by the energy per FLOP and the PUE, and turn joules into watt-hours?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldigt `wh` de FLOPs met de energie per FLOP en de PUE, en maakt de regel van joule wattuur?"},
            "almost": {"en": "Right for the typical answer. But `{call}` gives {got}, and it should give {want}. Does your function use `flops`, `per_flop` and `pue`, and no fixed numbers other than 3,600?",
                       "nl": "Goed voor het gewone antwoord. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `flops`, `per_flop` en `pue`, en geen vaste getallen behalve 3.600?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return wh`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return wh`?"},
            "correct": {"en": "Right in all {n} cases. The typical answer takes about 0.21 Wh. In the picture: how many times as much does the biggest answer take as the smallest?",
                        "nl": "Goed in alle {n} gevallen. Het gewone antwoord kost ongeveer 0,21 Wh. In het plaatje: hoeveel keer zoveel kost het grootste antwoord als het kleinste?"},
        },
    ),
    "seconds": FunctionBox(
        name="seconds",
        function="seconds_of",
        start=_S_START,
        solution=_S,
        show=_show_dict,
        compare=_same_dict,
        visible=[(0.24, _EVERYDAY)],
        hidden=[(3.0, _EVERYDAY), (1.0, {"a": 3600}), (0.5, {}), (0.34, {"oven": 1000, "lamp": 10})],
        first=[_DOTS],
        picture=seconds_picture,
        mistakes=[
            Mistake("hours", wrong=_S_HOURS,
                    en="`{call}` gives {got}, and it should give {want}: watt-hours divided by watts give hours, not seconds. How many seconds are in an hour?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: wattuur gedeeld door watt geeft uren, geen seconden. Hoeveel seconden zitten er in een uur?"),
            Mistake("minutes", wrong=_S_MINUTES,
                    en="`{call}` gives {got}, sixty times too little, and it should give {want}: those are minutes. How many seconds are in an hour?",
                    nl="`{call}` geeft {got}, zestig keer te weinig, en het moet {want} zijn: dat zijn minuten. Hoeveel seconden zitten er in een uur?"),
            Mistake("upside-down", wrong=_S_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: with your numbers, a kettle would run longer than a lamp. Which goes on top: the energy or the watts?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met je getallen draait een waterkoker langer dan een lamp. Wat komt bovenaan: de energie of het aantal watt?"),
            Mistake("joules", wrong=_S_JOULES,
                    en="`{call}` gives {got}, and it should give {want}: every thing gets the same number, the joules of the energy. How do the watts of each thing come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk apparaat krijgt hetzelfde getal, het aantal joule van de energie. Hoe telt het aantal watt van elk apparaat mee?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `result` gets the seconds each thing runs on `wh` watt-hours.",
                      "nl": "Vervang de `...` zodat `result` voor elk apparaat het aantal seconden op `wh` wattuur krijgt."},
            "arguments": {"en": "The check calls `{call}`, with the watt-hours and a dict of things, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(wh, things)`?",
                          "nl": "De check roept `{call}` aan, met het aantal wattuur en een dict met apparaten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(wh, things)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `result[name]` get the joules of `wh` divided by the watts of `things[name]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt `result[name]` het aantal joule van `wh` gedeeld door het aantal watt van `things[name]`?"},
            "almost": {"en": "Right for Google's 0.24 Wh. But `{call}` gives {got}, and it should give {want}. Does your function use `wh` and `things`, and no fixed names or numbers other than 3,600?",
                       "nl": "Goed voor de 0,24 Wh van Google. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `wh` en `things`, en geen vaste namen of getallen behalve 3.600?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return result`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return result`?"},
            "correct": {"en": "Right in all {n} cases. On 0.24 Wh, a TV of 100 W runs 8.6 seconds. In the picture: which thing runs less than a second?",
                        "nl": "Goed in alle {n} gevallen. Op 0,24 Wh draait een tv van 100 W 8,6 seconden. In het plaatje: welk apparaat draait korter dan een seconde?"},
        },
    ),
}

# The lesson is done when these are correct. "agree" is the choice question after the demo.
REQUIRED = ["flop", "answer", "seconds", "agree"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("flop", _F_START, "empty", None),
    ("flop", "", "empty", None),
    ("flop", _F, "correct", None),
    ("flop", _f("watts / flop_s / used"), "correct", None),
    ("flop", _f("1 / (flop_s * used / watts)"), "correct", None),
    ("flop", _F_NO_USED, "wrong", "no-used"),
    ("flop", _F_BRACKETS, "wrong", "brackets"),
    ("flop", _F_UPSIDE, "wrong", "upside-down"),
    ("flop", _f("7.074994946432181e-12"), "almost", None),
    ("flop", _f("watts / (flop * used)"), "error", None),
    ("flop", _f("watts / (flop_s * used) * 2"), "wrong", None),
    ("flop", _F.replace("def joules_per_flop(watts, flop_s, used):", "def joules_per_flop(watts, flop_s):"), "error",
     "arguments"),
    ("flop", _F.replace("    return per_flop\n", ""), "wrong", "no-return"),
    ("flop", _F.replace("    return per_flop\n", "    print(per_flop)\n"), "wrong", "prints"),
    ("flop", _F.replace("    return per_flop\n", "    extra = ...\n    return per_flop\n"), "wrong", "dots-left"),
    ("flop", "x = 1\n", "wrong", "no-function"),
    ("answer", _A_START, "empty", None),
    ("answer", "", "empty", None),
    ("answer", _A, "correct", None),
    ("answer", _a("flops * per_flop * pue / 60 / 60"), "correct", None),
    ("answer", _a("pue * flops * per_flop / 3600"), "correct", None),
    ("answer", _A_NO_PUE, "wrong", "no-pue"),
    ("answer", _A_JOULES, "wrong", "joules"),
    ("answer", _A_THOUSAND, "wrong", "thousand"),
    ("answer", _A_DIVIDE_PUE, "wrong", "divide-pue"),
    ("answer", _a("0.21497222222222223"), "almost", None),
    ("answer", _a("flops * per_flop * PUE / 3600"), "error", None),
    ("answer", _a("flops * per_flop * pue / 3600 / 2"), "wrong", None),
    ("answer", _A.replace("def answer_wh(params, tokens, per_flop, pue):", "def answer_wh(params, tokens, per_flop):"),
     "error", "arguments"),
    ("answer", _A.replace("    return wh\n", ""), "wrong", "no-return"),
    ("answer", _A.replace("    return wh\n", "    print(wh)\n"), "wrong", "prints"),
    ("answer", _A.replace("    return wh\n", "    extra = ...\n    return wh\n"), "wrong", "dots-left"),
    ("answer", "x = 1\n", "wrong", "no-function"),
    ("seconds", _S_START, "empty", None),
    ("seconds", "", "empty", None),
    ("seconds", _S, "correct", None),
    ("seconds", _s("wh * 3600 / things[name]"), "correct", None),
    ("seconds", _s("wh / things[name] * 60 * 60"), "correct", None),
    ("seconds", _S_HOURS, "wrong", "hours"),
    ("seconds", _S_MINUTES, "wrong", "minutes"),
    ("seconds", _S_UPSIDE, "wrong", "upside-down"),
    ("seconds", _S_JOULES, "wrong", "joules"),
    ("seconds", "def seconds_of(wh, things):\n    return " + repr(seconds_of(0.24, EVERYDAY)) + "\n", "almost", None),
    ("seconds", _s("3600 * wh / thing[name]"), "error", None),
    ("seconds", _s("3600 * wh / things[name] + 1"), "wrong", None),
    ("seconds", _S.replace("def seconds_of(wh, things):", "def seconds_of(wh):"), "error", "arguments"),
    ("seconds", _S.replace("    return result\n", ""), "wrong", "no-return"),
    ("seconds", _S.replace("    return result\n", "    print(result)\n"), "wrong", "prints"),
    ("seconds", _S.replace("    return result\n", "    extra = ...\n    return result\n"), "wrong", "dots-left"),
    ("seconds", "x = 1\n", "wrong", "no-function"),
]
