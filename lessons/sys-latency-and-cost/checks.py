# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-latency-and-cost: the cost of a million tokens from the price of a GPU hour and the tokens
per second, the tokens per second of a batch from a step with a fixed part and a part per request, and the largest batch
whose answers stay within a time limit; the pictures of the learner's functions, the picture of the idea, and the demo
that times one step of a stand-in for a language model for five sizes of the batch on the learner's computer.

The numbers. The GPU of the lesson is made up: a step takes 20 ms for reading the weights, and 0.1 ms more for each
request in the batch, and an hour of the GPU costs 2 dollars. Real GPUs and models differ; the shape is the point: one
request at a time gives 49.75 tokens per second, at 11.17 dollars per million tokens, and a batch of 64 gives 2,424 tokens
per second, at 0.23 dollars, while each step takes 26.4 ms instead of 20.1. COURSE_DEMO is what demo() measured on the
course's computer (4 threads, PyTorch 2.14, CPU; the median of five runs, for each batch on its own): a step for 64 requests
took 7 times as long as a step for one, for 64 times the tokens. Across five runs, that ratio went from 6.8 to 8.7.

Facts: OpenAI's Batch API and Anthropic's Message Batches API take many requests at once, answer within 24 hours, and
charge half the usual price (their documentation, 2024). Every value a learner's code gives back is shown through
html.escape."""
import copy
import html
import math
import statistics
import time

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-latency-and-cost"
LANGS = ("en", "nl")

FIXED_MS = 20                  # the made-up GPU: reading the weights, once per step
PER_MS = 0.1                   # and the work for each request in the batch
PRICE = 2                      # dollars for one hour of the GPU, made up
ANSWER = 500                   # tokens in an answer
LIMIT = 15                     # seconds an answer may take, in exercise 3
BATCHES = [1, 2, 4, 8, 16, 32, 64, 128, 256]
STEP_MS = [20.1, 20.2, 20.4, 20.8, 21.6, 23.2, 26.4, 32.8, 45.6]   # FIXED_MS + PER_MS * batch, for each of BATCHES
ROWS = [1, 8, 64, 256]         # the batches of the pictures
LIMITS = [10, 11, 12, 15, 20, 25]
WIDTH, LAYERS = 2048, 8        # the stand-in of the demo: 8 layers of 2,048 units
DEMO_BATCHES = [1, 4, 16, 64, 256]
PICTURE_SECONDS = 3            # what the learner's function gets for all calls of a picture together

# What demo() measured on the course's computer: ms for one step, the median of five runs, for each batch on its own.
COURSE_DEMO = {1: 1.66, 4: 2.95, 16: 5.82, 64: 11.96, 256: 35.31}


# ======== the course's own answers ===========================================================================================

def cost_per_million(price_per_hour, tokens_per_second):
    return price_per_hour / (tokens_per_second * 3600) * 10 ** 6


def tokens_per_second(batch, fixed_ms, per_request_ms):
    step_ms = fixed_ms + batch * per_request_ms
    return batch / step_ms * 1000


def largest_batch(batches, step_ms, answer_tokens, limit_seconds):
    best = 0
    for i in range(len(batches)):
        seconds = step_ms[i] * answer_tokens / 1000
        if seconds <= limit_seconds:
            best = batches[i]
    return best


def step_of(batch) -> float:
    """ms for one step of the made-up GPU."""
    return FIXED_MS + PER_MS * batch


def speed_of(batch) -> float:
    """Tokens per second of the made-up GPU."""
    return tokens_per_second(batch, FIXED_MS, PER_MS)


def facts() -> dict:
    """The numbers the texts of the lesson use."""
    return {
        "steps": [round(step_of(b), 1) for b in BATCHES],
        "speed": {b: speed_of(b) for b in BATCHES},
        "cost": {b: cost_per_million(PRICE, speed_of(b)) for b in BATCHES},
        "answer": {b: step_of(b) * ANSWER / 1000 for b in BATCHES},
        "gain_64": speed_of(64) / speed_of(1),
        "slower_64": step_of(64) / step_of(1),
        "slower_256": step_of(256) / step_of(1),
        "cheaper_256": cost_per_million(PRICE, speed_of(1)) / cost_per_million(PRICE, speed_of(256)),
        "picked": {s: largest_batch(BATCHES, STEP_MS, ANSWER, s) for s in LIMITS},
        "demo_ratio": COURSE_DEMO[64] / COURSE_DEMO[1],
        "demo_gain": 64 * COURSE_DEMO[1] / COURSE_DEMO[64],
        "demo_speed": {b: b / COURSE_DEMO[b] * 1000 for b in DEMO_BATCHES},
    }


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


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1) -> str:
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}"/>')


def _rect(x: float, y: float, w: float, h: float, style: str, rx: float = 1.5) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" rx="{rx}" style="{style}"/>'


def _square(x: float, y: float, style: str) -> str:
    return _rect(x, y, 8, 8, style, 1)


_INK = "fill:var(--ea-ink)"
_INK_2 = "fill:var(--ea-ink-2)"
_LIGHT = "fill:var(--ea-ink-3);opacity:0.35"
_OFF = "fill:var(--ea-loss)"

IDEA_TEXT = {
    "en": {"fixed": "reading the weights", "per": "work for the requests", "row": "batch of {b}",
           "label": "{b} tokens in {ms} ms", "one": "1 token in {ms} ms", "unit": "ms for one step of the made-up GPU",
           "alt": "Four bars, one step of the made-up GPU for a batch of 1, 8, 64 and 256 requests. Each bar has a fixed part of 20 ms for reading the weights and a part of 0.1 ms for each request: 20.1 ms for 1 token, 20.8 ms for 8 tokens, 26.4 ms for 64 tokens and 45.6 ms for 256 tokens."},
    "nl": {"fixed": "de weights lezen", "per": "werk voor de verzoeken", "row": "batch van {b}",
           "label": "{b} tokens in {ms} ms", "one": "1 token in {ms} ms", "unit": "ms voor één stap van de verzonnen GPU",
           "alt": "Vier balken, één stap van de verzonnen GPU voor een batch van 1, 8, 64 en 256 verzoeken. Elke balk heeft een vast deel van 20 ms om de weights te lezen en een deel van 0,1 ms voor elk verzoek: 20,1 ms voor 1 token, 20,8 ms voor 8 tokens, 26,4 ms voor 64 tokens en 45,6 ms voor 256 tokens."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    scale = 300 / 50                      # px for one ms
    parts = []
    x = 6
    for key, style in [("fixed", _INK_2), ("per", _INK)]:
        parts += [_square(x, 3, style), _t(x + 12, 10.5, w[key], 9.5, 400, "var(--ea-ink-2)")]
        x += 12 + 5.2 * len(w[key]) + 16
    top_, row = 22, 32
    for k, b in enumerate(ROWS):
        y = top_ + k * row
        parts.append(_t(6, y + 9, w["row"].format(b=b), 9.5, 600, "var(--ea-ink)"))
        parts.append(_t(324, y + 9, w["one" if b == 1 else "label"].format(b=b, ms=number(step_of(b), lang, 1)), 9, 600,
                        "var(--ea-ink-2)", "end"))
        parts.append(_rect(6, y + 13, FIXED_MS * scale, 10, _INK_2, 1))
        parts.append(_rect(6 + FIXED_MS * scale, y + 13, max(PER_MS * b * scale, 1), 10, _INK, 1))
    bottom = top_ + len(ROWS) * row + 2
    for ms in range(0, 51, 10):
        x = 6 + ms * scale
        parts.append(_line(x, bottom - 4, x, bottom, "var(--ea-line)", 0.8))
        parts.append(_t(x, bottom + 10, str(ms), 9, 400, "var(--ea-ink-3)", "middle" if ms else "start"))
    parts.append(_t(6, bottom + 23, w["unit"], 9, 600, "var(--ea-ink-3)"))
    return _svg(bottom + 29, w["alt"], parts)


# ======== the pictures of the learner's functions ==========================================================================

YOURS_TEXT = {
    "en": {
        "cost": {"title": "Your cost per million tokens",
                 "intro": "Your `cost_per_million` for the made-up GPU at 2 dollars an hour, with the tokens per second of four batches: one request at a time, and 8, 64 and 256 at once.",
                 "row": "batch of {b}: {tps} tokens/s",
                 "label": "{cost} dollars",
                 "none": "Your `cost_per_million` gives no number for these batches yet.",
                 "right": "One request at a time costs 11.17 dollars per million tokens; a batch of 256 costs 0.10 dollars, less than a hundredth of it, on the same GPU at the same price per hour.",
                 "off": "For a batch of {b}, your function gives {got}, and it should be {want}.",
                 "unit": "dollars per million tokens",
                 "alt": "Four bars of dollars per million tokens by your cost_per_million, for the made-up GPU at 2 dollars an hour: for batches of 1, 8, 64 and 256 requests."},
        "speed": {"title": "Your tokens per second",
                  "intro": "Your `tokens_per_second` for the made-up GPU, with 20 ms per step for reading the weights and 0.1 ms more for each request, for four sizes of the batch.",
                  "row": "batch of {b}",
                  "label": "{tps} tokens/s, {ms} ms per step",
                  "none": "Your `tokens_per_second` gives no number for these batches yet.",
                  "right": "A batch of 64 gives 49 times the tokens per second of one request, while each step takes 26.4 ms instead of 20.1: each answer is about a third slower.",
                  "off": "For a batch of {b}, your function gives {got}, and it should be {want}.",
                  "unit": "tokens per second",
                  "alt": "Four bars of tokens per second by your tokens_per_second, for the made-up GPU with batches of 1, 8, 64 and 256 requests, each with the time of one step."},
        "batch": {"title": "Your batch for each limit",
                  "intro": "Your `largest_batch` for the made-up GPU and answers of 500 tokens, for six limits on how long an answer may take. The longer the bar, the larger the batch.",
                  "row": "limit {s} s",
                  "label": "batch of {b}: {cost} dollars per million",
                  "nothing": "no batch fits",
                  "other": "batch {b}",
                  "none": "Your `largest_batch` gives no number for these limits yet.",
                  "right": "Even one request takes 10.05 seconds for 500 tokens, so a limit of 10 seconds fits no batch. A limit of 15 seconds fits a batch of 64: 0.23 dollars per million tokens instead of 11.17.",
                  "off": "For a limit of {s} seconds, your function gives {got}, and it should be {want}.",
                  "alt": "Six rows, one per limit from 10 to 25 seconds, with the batch your largest_batch picks for answers of 500 tokens on the made-up GPU, and what a million tokens then cost."},
    },
    "nl": {
        "cost": {"title": "Jouw kosten per miljoen tokens",
                 "intro": "Je `cost_per_million` voor de verzonnen GPU van 2 dollar per uur, met de tokens per seconde van vier batches: één verzoek tegelijk, en 8, 64 en 256 tegelijk.",
                 "row": "batch van {b}: {tps} tokens/s",
                 "label": "{cost} dollar",
                 "none": "Je `cost_per_million` geeft nog geen getal voor deze batches.",
                 "right": "Eén verzoek tegelijk kost 11,17 dollar per miljoen tokens; een batch van 256 kost 0,10 dollar, minder dan een honderdste, op dezelfde GPU voor dezelfde prijs per uur.",
                 "off": "Voor een batch van {b} geeft je functie {got}, en het moet {want} zijn.",
                 "unit": "dollar per miljoen tokens",
                 "alt": "Vier balken met dollars per miljoen tokens volgens je cost_per_million, voor de verzonnen GPU van 2 dollar per uur: voor batches van 1, 8, 64 en 256 verzoeken."},
        "speed": {"title": "Jouw tokens per seconde",
                  "intro": "Je `tokens_per_second` voor de verzonnen GPU, met 20 ms per stap om de weights te lezen en 0,1 ms extra voor elk verzoek, voor vier groottes van de batch.",
                  "row": "batch van {b}",
                  "label": "{tps} tokens/s, {ms} ms per stap",
                  "none": "Je `tokens_per_second` geeft nog geen getal voor deze batches.",
                  "right": "Een batch van 64 geeft 49 keer zoveel tokens per seconde als één verzoek, terwijl elke stap 26,4 ms duurt in plaats van 20,1: elk antwoord is ongeveer een derde trager.",
                  "off": "Voor een batch van {b} geeft je functie {got}, en het moet {want} zijn.",
                  "unit": "tokens per seconde",
                  "alt": "Vier balken met tokens per seconde volgens je tokens_per_second, voor de verzonnen GPU met batches van 1, 8, 64 en 256 verzoeken, elk met de tijd van één stap."},
        "batch": {"title": "Jouw batch bij elke limiet",
                  "intro": "Je `largest_batch` voor de verzonnen GPU en antwoorden van 500 tokens, voor zes limieten op hoe lang een antwoord mag duren. Hoe langer de balk, hoe groter de batch.",
                  "row": "limiet {s} s",
                  "label": "batch van {b}: {cost} dollar per miljoen",
                  "nothing": "geen batch past",
                  "other": "batch {b}",
                  "none": "Je `largest_batch` geeft nog geen getal voor deze limieten.",
                  "right": "Zelfs één verzoek duurt 10,05 seconden voor 500 tokens, dus past er bij een limiet van 10 seconden geen batch. Bij een limiet van 15 seconden past een batch van 64: 0,23 dollar per miljoen tokens in plaats van 11,17.",
                  "off": "Bij een limiet van {s} seconden geeft je functie {got}, en het moet {want} zijn.",
                  "alt": "Zes rijen, één per limiet van 10 tot 25 seconden, met de batch die je largest_batch kiest voor antwoorden van 500 tokens op de verzonnen GPU, en wat een miljoen tokens dan kosten."},
    },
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
    """A number the way code writes it: 11.11111111111111, 64, 1e+30."""
    r = _real(v)
    if r is None:
        text_ = check._as_value(v)
        return text_ if len(text_) <= 60 else text_[:57] + "..."
    if isinstance(v, int) and not isinstance(v, bool) and abs(v) < 10 ** 30:
        return str(v)
    if r.is_integer() and abs(r) < 1e15:
        return str(int(r))
    return repr(r) if 1e-4 <= abs(r) < 1e15 or r == 0 else f"{r:.6g}"


def _small(x: float, lang: str, digits: int) -> str:
    """A number with `digits` decimals, or with three figures when it is too small for that: 0.23, 0.0000112; below a
    billionth the way Python writes it: 1.12e-12."""
    if x == 0 or abs(x) >= 10 ** -digits:
        return number(x, lang, digits)
    if abs(x) < 1e-9:
        return ("−" if x < 0 else "") + _local(f"{abs(x):.3g}", lang)
    return number(x, lang, 2 - math.floor(math.log10(abs(x))))


def _shown(v) -> str:
    return f"`{_code_number(v)}`"


def _close(a, b) -> bool:
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _values(fn, calls: list):
    """The learner's function on each of the calls, as floats; None when one gives no finite number."""
    got = _call(lambda: [fn(*copy.deepcopy(c)) for c in calls]) if fn else _STOPPED
    if not isinstance(got, list):
        return None, None
    values = [_real(v) for v in got]
    return (None, None) if any(v is None for v in values) else (values, got)


def _closing(w, said) -> str:
    return _note(said, _UI if said == w["right"] else _LOSS_UI)


def cost_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["cost"]
    values, raw = _values(_fn(seen), [(PRICE, speed_of(b)) for b in ROWS])
    if values is None:
        return _none(w)
    most = cost_per_million(PRICE, speed_of(1))
    scale, top_, row = 270 / most, 4, 34
    parts, said = [], w["right"]
    for k, (b, v, r) in enumerate(zip(ROWS, values, raw)):
        y = top_ + k * row
        want = cost_per_million(PRICE, speed_of(b))
        off = not _close(v, want)
        parts.append(_t(6, y + 11, w["row"].format(b=b, tps=whole(speed_of(b), lang)), 9.5, 600, "var(--ea-ink)"))
        label = w["label"].format(cost=_small(v, lang, 2)) if abs(v) < 1e9 else _code_number(r)
        parts.append(_t(324, y + 11, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "end"))
        width = max(min(v, 1.15 * most) * scale, 1.5) if v > 0 else 1.5
        parts.append(_rect(6, y + 15, width, 10, _OFF if off else _INK_2, 1.5))
        if off and said == w["right"]:
            said = w["off"].format(b=b, got=_shown(r), want=_shown(want))
    bottom = top_ + len(ROWS) * row
    parts.append(_t(6, bottom + 6, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = _note(w["intro"]) + _svg(bottom + 12, w["alt"], parts) + _closing(w, said)
    return yours.figure(w["title"], body, alt=w["title"])


def speed_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["speed"]
    values, raw = _values(_fn(seen), [(b, FIXED_MS, PER_MS) for b in ROWS])
    if values is None:
        return _none(w)
    most = speed_of(ROWS[-1])
    scale, top_, row = 270 / most, 4, 34
    parts, said = [], w["right"]
    for k, (b, v, r) in enumerate(zip(ROWS, values, raw)):
        y = top_ + k * row
        want = speed_of(b)
        off = not _close(v, want)
        parts.append(_t(6, y + 11, w["row"].format(b=b), 9.5, 600, "var(--ea-ink)"))
        if 0 < v < 1e9 and b / v * 1000 < 1e9:
            label = w["label"].format(tps=_small(v, lang, 0), ms=_small(b / v * 1000, lang, 1))
        else:
            label = _code_number(r)
        parts.append(_t(324, y + 11, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "end"))
        width = max(min(v, 1.15 * most) * scale, 1.5) if v > 0 else 1.5
        parts.append(_rect(6, y + 15, width, 10, _OFF if off else _INK_2, 1.5))
        if off and said == w["right"]:
            said = w["off"].format(b=b, got=_shown(r), want=_shown(want))
    bottom = top_ + len(ROWS) * row
    parts.append(_t(6, bottom + 6, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = _note(w["intro"]) + _svg(bottom + 12, w["alt"], parts) + _closing(w, said)
    return yours.figure(w["title"], body, alt=w["title"])


def _batch_x(b: float) -> float:
    """Where a batch ends on the log scale of the picture: 1 at a ninth of the bar, 256 at its end."""
    return 6 + 280 * min(max(math.log2(b) + 1, 0.3), 9.5) / 9


def batch_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["batch"]
    values, raw = _values(_fn(seen), [(BATCHES, STEP_MS, ANSWER, s) for s in LIMITS])
    if values is None:
        return _none(w)
    top_, row = 4, 34
    parts, said = [], w["right"]
    for k, (s, v, r) in enumerate(zip(LIMITS, values, raw)):
        y = top_ + k * row
        want = largest_batch(BATCHES, STEP_MS, ANSWER, s)
        off = not _close(v, want)
        parts.append(_t(6, y + 11, w["row"].format(s=s), 9.5, 600, "var(--ea-ink)"))
        if v == 0:
            label = w["nothing"]
        elif v in BATCHES:
            label = w["label"].format(b=int(v), cost=number(cost_per_million(PRICE, speed_of(int(v))), lang, 2))
        else:
            label = w["other"].format(b=_code_number(r))
        parts.append(_t(324, y + 11, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "end"))
        parts.append(_rect(6, y + 15, 280, 10, _LIGHT, 1.5))
        if v > 0:
            parts.append(_rect(6, y + 15, _batch_x(v) - 6, 10, _OFF if off else _INK_2, 1.5))
        elif off:
            parts.append(_rect(6, y + 15, 1.5, 10, _OFF, 1.5))
        if off and said == w["right"]:
            said = w["off"].format(s=s, got=_shown(r), want=_shown(want))
    bottom = top_ + len(LIMITS) * row
    for b in (1, 16, 256):
        x = _batch_x(b)
        parts.append(_t(x, bottom + 6, str(b), 9, 400, "var(--ea-ink-3)", "end" if b == 256 else "middle"))
    body = _note(w["intro"]) + _svg(bottom + 12, w["alt"], parts) + _closing(w, said)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: one step of a stand-in for a language model, for five sizes of the batch ===============================

def demo() -> dict:
    """ms for one step of 8 layers of 2,048 units, for each batch of DEMO_BATCHES: the median of 20 steps, after 3 to warm
    up. Each row of the batch stands for one request; a step gives each of them one output, the way a step of a language
    model gives each request one token."""
    import torch
    from torch import nn

    torch.manual_seed(0)
    model = nn.Sequential(*[nn.Linear(WIDTH, WIDTH) for _ in range(LAYERS)])
    out = {}
    with torch.no_grad():
        for batch in DEMO_BATCHES:
            x = torch.rand(batch, WIDTH)
            for _ in range(3):   # to warm up
                model(x)
            times = []
            for _ in range(20):
                start = time.perf_counter()
                model(x)
                times.append(time.perf_counter() - start)
            out[batch] = statistics.median(times) * 1000
    return out


DEMO_TEXT = {
    "en": {"row": "{b} at once", "label": "{tps} tokens/s, {ms} ms per step",
           "unit": "tokens per second on your computer",
           "said": "On your computer, a step for 64 requests at once took {ratio} times as long as a step for one, for 64 times the tokens: {gain} times the tokens per second.",
           "alt": "Five bars, one per size of the batch from 1 to 256: the tokens per second that one step of the stand-in reached on your computer, each with the time of the step. The larger the batch, the more tokens per second."},
    "nl": {"row": "{b} tegelijk", "label": "{tps} tokens/s, {ms} ms per stap",
           "unit": "tokens per seconde op jouw computer",
           "said": "Op jouw computer duurde een stap voor 64 verzoeken tegelijk {ratio} keer zo lang als een stap voor één, voor 64 keer zoveel tokens: {gain} keer zoveel tokens per seconde.",
           "alt": "Vijf balken, één per grootte van de batch van 1 tot 256: de tokens per seconde van één stap van de stand-in op jouw computer, elk met de tijd van de stap. Hoe groter de batch, hoe meer tokens per seconde."},
}


def demo_picture(measured: dict, lang: str) -> str:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    speeds = {b: b / measured[b] * 1000 for b in DEMO_BATCHES}
    scale, top_, row = 270 / max(speeds.values()), 4, 32
    parts = []
    for k, b in enumerate(DEMO_BATCHES):
        y = top_ + k * row
        parts.append(_t(6, y + 11, w["row"].format(b=b), 9.5, 600, "var(--ea-ink)"))
        parts.append(_t(324, y + 11, w["label"].format(tps=whole(speeds[b], lang), ms=number(measured[b], lang, 1)),
                        9, 600, "var(--ea-ink-2)", "end"))
        parts.append(_rect(6, y + 15, max(speeds[b] * scale, 1.5), 10, _INK_2, 1.5))
    bottom = top_ + len(DEMO_BATCHES) * row
    parts.append(_t(6, bottom + 6, w["unit"], 9, 600, "var(--ea-ink-3)"))
    return _svg(bottom + 12, w["alt"], parts)


def demo_say(measured: dict, lang: str) -> str:
    lang = _lang(lang)
    ratio = measured[64] / measured[1]
    return DEMO_TEXT[lang]["said"].format(ratio=number(ratio, lang, 1), gain=number(64 / ratio, lang, 1))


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
    return math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-12)


class _NamedList(list):
    """A list that a check message calls by its name in the lesson, such as BATCHES. The learner's code gets a plain
    copy."""

    def __init__(self, items, name):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(list(self), memo)


def _cost(line: str) -> str:
    return f"def cost_per_million(price_per_hour, tokens_per_second):\n    return {line}\n"


_K_START = _cost("...")
_K = _cost("price_per_hour / (tokens_per_second * 3600) * 10 ** 6")
_K_SECOND = _cost("price_per_hour / tokens_per_second * 10 ** 6")
_K_MINUTE = _cost("price_per_hour / (tokens_per_second * 60) * 10 ** 6")
_K_ONE = _cost("price_per_hour / (tokens_per_second * 3600)")
_K_DAY = _cost("price_per_hour / (tokens_per_second * 24 * 3600) * 10 ** 6")


def _speed(line: str) -> str:
    return ("def tokens_per_second(batch, fixed_ms, per_request_ms):\n"
            "    # one step gives every request in the batch one token\n"
            f"    step_ms = {line}\n"
            "    return batch / step_ms * 1000\n")


_V_START = _speed("...")
_V = _speed("fixed_ms + batch * per_request_ms")
_V_NO_BATCH = _speed("fixed_ms + per_request_ms")
_V_EVERY = _speed("batch * (fixed_ms + per_request_ms)")
_V_SECONDS = _speed("(fixed_ms + batch * per_request_ms) / 1000")


def _batch(line: str) -> str:
    return ("def largest_batch(batches, step_ms, answer_tokens, limit_seconds):\n"
            "    best = 0\n"
            "    for i in range(len(batches)):\n"
            "        # an answer takes answer_tokens steps of step_ms[i] ms each\n"
            f"        seconds = {line}\n"
            "        if seconds <= limit_seconds:\n"
            "            best = batches[i]\n"
            "    return best\n")


_B_START = _batch("...")
_B = _batch("step_ms[i] * answer_tokens / 1000")
_B_MS = _batch("step_ms[i] * answer_tokens")
_B_ONE = _batch("step_ms[i] / 1000")
_B_STRICT = _B.replace("if seconds <= limit_seconds", "if seconds < limit_seconds")

_BATCHES = _NamedList(BATCHES, "BATCHES")
_STEPS = _NamedList(STEP_MS, "STEP_MS")

EXERCISES = {
    "cost": FunctionBox(
        name="cost",
        function="cost_per_million",
        start=_K_START,
        solution=_K,
        show=_show_number,
        compare=_same_number,
        visible=[(PRICE, 50)],
        hidden=[(3, 1), (2, 2424), (0.5, 100), (10, 3600), (0, 50), (2.5, 7)],
        first=[_DOTS],
        picture=cost_picture,
        mistakes=[
            Mistake("per-second", wrong=_K_SECOND,
                    en="`{call}` gives {got}, and it should give {want}: that divides the price of an hour by the tokens of one second. How many tokens does the GPU make in an hour?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo deel je de prijs van een uur door de tokens van één seconde. Hoeveel tokens maakt de GPU in een uur?"),
            Mistake("minute", wrong=_K_MINUTE,
                    en="`{call}` gives {got}, and it should give {want}: that counts the tokens of a minute. How many seconds does an hour have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je de tokens van een minuut. Hoeveel seconden heeft een uur?"),
            Mistake("one-token", wrong=_K_ONE,
                    en="`{call}` gives {got}, and it should give {want}: that is the cost of one token. What do a million tokens cost?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de kosten van één token. Wat kost een miljoen tokens?"),
            Mistake("day", wrong=_K_DAY,
                    en="`{call}` gives {got}, and it should give {want}: that counts the tokens of a whole day for the price of one hour. Which tokens does one hour pay for?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je de tokens van een hele dag voor de prijs van één uur. Voor welke tokens betaal je één uur?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the dollars for a million tokens: the price of an hour, divided by the tokens the GPU makes in that hour, times a million.",
                      "nl": "Vervang de `...` door de dollars voor een miljoen tokens: de prijs van een uur, gedeeld door de tokens die de GPU in dat uur maakt, keer een miljoen."},
            "arguments": {"en": "The check calls `{call}`, with two numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(price_per_hour, tokens_per_second)`?",
                          "nl": "De check roept `{call}` aan, met twee getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(price_per_hour, tokens_per_second)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function divide `price_per_hour` by the tokens of one hour, and multiply by `10 ** 6`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt je functie `price_per_hour` door de tokens van één uur, en vermenigvuldigt de functie met `10 ** 6`?"},
            "almost": {"en": "Right for the made-up GPU. But `{call}` gives {got}, and it should give {want}. Does your function use its two arguments, and no fixed numbers for the price or the tokens?",
                       "nl": "Goed voor de verzonnen GPU. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de twee argumenten, en geen vaste getallen voor de prijs of de tokens?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. At 2 dollars an hour and 50 tokens per second, a million tokens cost 11.11 dollars. In the picture: what do a million tokens cost with 256 requests at once?",
                        "nl": "Goed in alle {n} gevallen. Bij 2 dollar per uur en 50 tokens per seconde kost een miljoen tokens 11,11 dollar. In het plaatje: wat kost een miljoen tokens met 256 verzoeken tegelijk?"},
        },
    ),
    "speed": FunctionBox(
        name="speed",
        function="tokens_per_second",
        start=_V_START,
        solution=_V,
        show=_show_number,
        compare=_same_number,
        visible=[(64, FIXED_MS, PER_MS)],
        hidden=[(1, 20, 0.1), (256, 20, 0.1), (10, 5, 0.5), (1, 1000, 0), (4, 2, 1), (3, 0, 1)],
        first=[_DOTS],
        picture=speed_picture,
        mistakes=[
            Mistake("no-batch", wrong=_V_NO_BATCH,
                    en="`{call}` gives {got}, and it should give {want}: that is the step of one request, however large the batch. How does the work of a step grow with each request?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de stap van één verzoek, hoe groot de batch ook is. Hoe groeit het werk van een stap met elk verzoek?"),
            Mistake("every-fixed", wrong=_V_EVERY,
                    en="`{call}` gives {got}, and it should give {want}: then every request reads the weights on its own, as without a batch. How often does one step read the weights?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dan leest elk verzoek de weights apart, zoals zonder batch. Hoe vaak leest één stap de weights?"),
            Mistake("seconds", wrong=_V_SECONDS,
                    en="`{call}` gives {got}, and it should give {want}: that is the step in seconds, and the last line already turns ms into seconds. Is `step_ms` in ms?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de stap in seconden, en de laatste regel rekent ms al om naar seconden. Staat `step_ms` in ms?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the ms of one step: the fixed part, once per step, and the part for each request in the batch.",
                      "nl": "Vervang de `...` door de ms van één stap: het vaste deel, één keer per stap, en het deel voor elk verzoek in de batch."},
            "arguments": {"en": "The check calls `{call}`, with three numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(batch, fixed_ms, per_request_ms)`?",
                          "nl": "De check roept `{call}` aan, met drie getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(batch, fixed_ms, per_request_ms)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `step_ms` the fixed part `fixed_ms` once, plus `per_request_ms` for each of the `batch` requests?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `step_ms` het vaste deel `fixed_ms` één keer, plus `per_request_ms` voor elk van de `batch` verzoeken?"},
            "almost": {"en": "Right for a batch of 64. But `{call}` gives {got}, and it should give {want}. Does your function use its three arguments, and no fixed numbers?",
                       "nl": "Goed voor een batch van 64. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de drie argumenten, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return batch / step_ms * 1000`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return batch / step_ms * 1000`?"},
            "correct": {"en": "Right in all {n} cases. On the made-up GPU, a batch of 64 gives about 2,424 tokens per second. In the picture: how much longer does a step take with 64 requests than with one?",
                        "nl": "Goed in alle {n} gevallen. Op de verzonnen GPU geeft een batch van 64 ongeveer 2.424 tokens per seconde. In het plaatje: hoeveel langer duurt een stap met 64 verzoeken dan met één?"},
        },
    ),
    "batch": FunctionBox(
        name="batch",
        function="largest_batch",
        start=_B_START,
        solution=_B,
        show=_show_number,
        compare=_same_number,
        visible=[(_BATCHES, _STEPS, ANSWER, LIMIT)],
        hidden=[(_BATCHES, _STEPS, ANSWER, 10), (_BATCHES, _STEPS, ANSWER, 25), (_BATCHES, _STEPS, 100, 2.2),
                ([1, 10, 100], [5, 6, 15], 1000, 6), ([2], [1000], 1, 1), ([], [], 10, 5)],
        first=[_DOTS],
        picture=batch_picture,
        mistakes=[
            Mistake("ms", wrong=_B_MS,
                    en="`{call}` gives {got}, and it should give {want}: that is the time of an answer in ms, and `limit_seconds` is in seconds. How many ms does a second have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de tijd van een antwoord in ms, en `limit_seconds` staat in seconden. Hoeveel ms heeft een seconde?"),
            Mistake("one-step", wrong=_B_ONE,
                    en="`{call}` gives {got}, and it should give {want}: that is the time of one step. How many steps does an answer of `answer_tokens` tokens take?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de tijd van één stap. Hoeveel stappen kost een antwoord van `answer_tokens` tokens?"),
            Mistake("strict", wrong=_B_STRICT,
                    en="`{call}` gives {got}, and it should give {want}: an answer that takes exactly `limit_seconds` stays within the limit. Does your `if` let it in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een antwoord van precies `limit_seconds` blijft binnen de limiet. Laat je `if` het antwoord toe?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with how many seconds one answer takes with `batches[i]` requests at once: `answer_tokens` steps of `step_ms[i]` ms each.",
                      "nl": "Vervang de `...` door hoeveel seconden één antwoord duurt met `batches[i]` verzoeken tegelijk: `answer_tokens` stappen van elk `step_ms[i]` ms."},
            "arguments": {"en": "The check calls `{call}`, with two lists and two numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(batches, step_ms, answer_tokens, limit_seconds)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten en twee getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(batches, step_ms, answer_tokens, limit_seconds)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `seconds` the ms of one step times the tokens of an answer, turned into seconds?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `seconds` de ms van één stap keer de tokens van een antwoord, omgerekend naar seconden?"},
            "almost": {"en": "Right for a limit of 15 seconds. But `{call}` gives {got}, and it should give {want}. Does your function use its four arguments, and give no fixed number?",
                       "nl": "Goed voor een limiet van 15 seconden. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de vier argumenten, en geeft de functie geen vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return best`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return best`?"},
            "correct": {"en": "Right in all {n} cases. Answers of 500 tokens within 15 seconds allow a batch of 64 on the made-up GPU. In the picture: which limit fits no batch at all?",
                        "nl": "Goed in alle {n} gevallen. Antwoorden van 500 tokens binnen 15 seconden laten op de verzonnen GPU een batch van 64 toe. In het plaatje: bij welke limiet past geen enkele batch?"},
        },
    ),
}

# The lesson is done when these are correct. "batchapi" is the choice question after the demo.
REQUIRED = ["cost", "speed", "batch", "batchapi"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("cost", _K_START, "empty", None),
    ("cost", "", "empty", None),
    ("cost", _K, "correct", None),
    ("cost", _cost("10 ** 6 * price_per_hour / (3600 * tokens_per_second)"), "correct", None),
    ("cost", "def cost_per_million(price_per_hour, tokens_per_second):\n    per_hour = tokens_per_second * 60 * 60\n"
             "    return price_per_hour / per_hour * 1000000\n", "correct", None),
    ("cost", _K_SECOND, "wrong", "per-second"),
    ("cost", _K_MINUTE, "wrong", "minute"),
    ("cost", _K_ONE, "wrong", "one-token"),
    ("cost", _K_DAY, "wrong", "day"),
    ("cost", _cost(repr(cost_per_million(2, 50))), "almost", None),
    ("cost", _cost("price_per_hour / (tokens_per_secnd * 3600) * 10 ** 6"), "error", None),
    ("cost", _cost("price_per_hour * tokens_per_second * 3600"), "wrong", None),
    ("cost", _K.replace("(price_per_hour, tokens_per_second)", "(price_per_hour)"), "error", "arguments"),
    ("cost", _K.replace("    return ", "    cost = "), "wrong", "no-return"),
    ("cost", _K.replace("    return ", "    print(").replace("10 ** 6\n", "10 ** 6)\n"), "wrong", "prints"),
    ("cost", _K.replace("    return price", "    extra = ...\n    return price"), "wrong", "dots-left"),
    ("cost", "x = 1\n", "wrong", "no-function"),
    ("speed", _V_START, "empty", None),
    ("speed", "", "empty", None),
    ("speed", _V, "correct", None),
    ("speed", _speed("per_request_ms * batch + fixed_ms"), "correct", None),
    ("speed", "def tokens_per_second(batch, fixed_ms, per_request_ms):\n    seconds = (fixed_ms + batch * per_request_ms) / 1000\n"
              "    return batch / seconds\n", "correct", None),
    ("speed", _V_NO_BATCH, "wrong", "no-batch"),
    ("speed", _V_EVERY, "wrong", "every-fixed"),
    ("speed", _V_SECONDS, "wrong", "seconds"),
    ("speed", "def tokens_per_second(batch, fixed_ms, per_request_ms):\n    return " + repr(tokens_per_second(64, 20, 0.1))
              + "\n", "almost", None),
    ("speed", _speed("fixed_ms + batch * per_request"), "error", None),
    ("speed", _speed("fixed_ms - batch * per_request_ms"), "wrong", None),
    ("speed", _V.replace("(batch, fixed_ms, per_request_ms)", "(batch, fixed_ms)"), "error", "arguments"),
    ("speed", _V.replace("    return batch / step_ms * 1000\n", ""), "wrong", "no-return"),
    ("speed", _V.replace("    return batch / step_ms * 1000\n", "    print(batch / step_ms * 1000)\n"), "wrong", "prints"),
    ("speed", _V.replace("    return batch", "    extra = ...\n    return batch"), "wrong", "dots-left"),
    ("speed", "x = 1\n", "wrong", "no-function"),
    ("batch", _B_START, "empty", None),
    ("batch", "", "empty", None),
    ("batch", _B, "correct", None),
    ("batch", _batch("answer_tokens * step_ms[i] / 1000"), "correct", None),
    ("batch", "def largest_batch(batches, step_ms, answer_tokens, limit_seconds):\n    best = 0\n"
              "    for i in range(len(batches)):\n        if step_ms[i] * answer_tokens <= limit_seconds * 1000:\n"
              "            best = batches[i]\n    return best\n", "correct", None),
    ("batch", _B_MS, "wrong", "ms"),
    ("batch", _B_ONE, "wrong", "one-step"),
    ("batch", _B_STRICT, "wrong", "strict"),
    ("batch", "def largest_batch(batches, step_ms, answer_tokens, limit_seconds):\n    return 64\n", "almost", None),
    ("batch", _batch("step_ms[i] * answer_token / 1000"), "error", None),
    ("batch", _batch("step_ms[i] + answer_tokens / 1000"), "wrong", None),
    ("batch", _B.replace("(batches, step_ms, answer_tokens, limit_seconds)", "(batches, step_ms, answer_tokens)"),
     "error", "arguments"),
    ("batch", _B.replace("    return best\n", ""), "wrong", "no-return"),
    ("batch", _B.replace("    return best\n", "    print(best)\n"), "wrong", "prints"),
    ("batch", _B.replace("    return best\n", "    extra = ...\n    return best\n"), "wrong", "dots-left"),
    ("batch", "x = 1\n", "wrong", "no-function"),
]
