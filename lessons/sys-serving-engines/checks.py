# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-serving-engines: the step in which each waiting request joins the batch with static
batching (a batch keeps its slots until its longest answer is done) and with continuous batching (after every step,
finished requests leave and waiting ones take their slots), and the tokens per second of both; the pictures of the
learner's functions, the picture of the idea, and the demo that runs a made-up serving engine on 400 requests.

The numbers. All requests in the exercises wait at once, and every step gives each request in the batch one token, as
in sys-latency-and-cost; a request's first token comes in the step it joins (the prefill is left out). A step takes
20 ms, the fixed part of the made-up GPU of sys-latency-and-cost. The demo uses that GPU in full: a step takes 20 ms
plus 0.1 ms for every request in the batch, and with static batching a finished request keeps its place in the batch
until the batch is done. Its 400 requests are made up: answers of 6 to 915 tokens (a lognormal spread around 120
tokens, seed 7), arriving at random (exponential gaps, the same seed) at the pace of the slider. Every value a
learner's code gives back is shown through html.escape."""
import bisect
import copy
import html
import math

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-serving-engines"
LANGS = ("en", "nl")

SLOTS = 4                      # the slots of the batch in the exercises
STEP_MS = 20                   # ms per step in the exercises
PICTURE_SECONDS = 3            # what the learner's function gets for all calls of a picture together
# Exercises 1-3: the tokens of the answers of ten requests, A to J, that all wait at once.
LENGTHS = [6, 2, 8, 3, 1, 5, 2, 4, 3, 2]
# The picture of the idea: eight requests with 4 slots.
IDEA_LENGTHS = [7, 2, 4, 3, 5, 1, 2, 6]
# The guess: a batch of four answers, and a fifth request that comes in just after the batch starts.
GUESS_LENGTHS = [20, 30, 40, 400]
EQUAL = [5] * 10               # the picture of exercise 3: ten answers of the same length

# The demo: the made-up GPU of sys-latency-and-cost, and 400 made-up requests.
FIXED_MS = 20                  # ms of every step, for reading the weights
PER_REQUEST_MS = 0.1           # and ms for every request in the batch
TTFT_LIMIT = 3                 # the limits of sys-ttft-tpot: the most seconds to the first token
TPOT_LIMIT = 0.1               # and the most seconds between two tokens
DEMO_REQUESTS = 400
DEMO_SEED = 7
RATES = (1, 12)                # the slider of requests per second
SLOT_CHOICES = [8, 16, 32, 64]
DEMO_RATE, DEMO_SLOTS = 4, 32  # where the sliders start
BIG_SLOTS = 32                 # the picture of exercise 3: the 400 requests all at once, with 32 slots
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def demo_requests() -> tuple:
    """The 400 made-up requests of the demo: the tokens of each answer, and the gaps between arrivals for one request
    per second."""
    rng = np.random.default_rng(DEMO_SEED)
    lengths = np.clip(np.round(rng.lognormal(np.log(120), 0.9, DEMO_REQUESTS)), 4, 1000).astype(int)
    gaps = rng.exponential(1.0, DEMO_REQUESTS)
    return [int(n) for n in lengths], [float(g) for g in gaps]


# ======== the course's own answers ===========================================================================================

def static_starts(lengths, slots):
    starts = []
    step = 0
    for first in range(0, len(lengths), slots):
        batch = lengths[first:first + slots]
        for k in range(len(batch)):
            starts.append(step)
        step = step + max(batch)
    return starts


def continuous_starts(lengths, slots):
    starts = []
    left = []
    step = 0
    while len(starts) < len(lengths):
        while len(left) < slots and len(starts) < len(lengths):
            starts.append(step)
            left.append(lengths[len(starts) - 1])
        left = [n - 1 for n in left if n > 1]
        step = step + 1
    return starts


def tokens_per_second(starts, lengths, step_ms):
    ends = np.array(starts) + np.array(lengths)
    seconds = max(ends) * step_ms / 1000
    return np.sum(lengths) / seconds


def steps_of(starts, lengths) -> int:
    """The steps until the last answer is done."""
    return max(s + n for s, n in zip(starts, lengths))


def busy_share(starts, lengths, slots) -> float:
    """The share of the slot steps that write a token."""
    return sum(lengths) / (slots * steps_of(starts, lengths))


def simulate(rate: float, slots: int, way: str, requests: tuple | None = None) -> dict:
    """The made-up serving engine of the demo: `rate` requests per second to the made-up GPU with `slots` slots, in
    batches made in `way` ("static" or "continuous"). Gives the steps ([seconds at its start, slots writing]), the
    arrivals, the TTFT and TPOT of every request, the seconds from the first arrival until the last token, the
    throughput, the mean TTFT, the share and the goodput within the limits."""
    lengths, gaps = requests if requests is not None else demo_requests()
    n = len(lengths)
    arrivals = [0.0] * n
    for k in range(1, n):
        arrivals[k] = arrivals[k - 1] + gaps[k] / rate
    first, last = [0.0] * n, [0.0] * n
    running = []              # [request, tokens still to write]
    size = 0                  # the requests in the batch: the running ones, or with static batching the whole batch
    t, waiting, steps = 0.0, 0, []
    while waiting < n or running:
        if not running and waiting < n and arrivals[waiting] > t:
            t = arrivals[waiting]
        if way == "continuous" or not running:
            while len(running) < slots and waiting < n and arrivals[waiting] <= t:
                running.append([waiting, lengths[waiting]])
                waiting += 1
            size = len(running)
        writing = [r for r in running if r[1] > 0]
        steps.append((t, len(writing)))
        t += (FIXED_MS + PER_REQUEST_MS * size) / 1000
        for r in writing:
            if r[1] == lengths[r[0]]:
                first[r[0]] = t
            r[1] -= 1
            if r[1] == 0:
                last[r[0]] = t
        if way == "continuous":
            running = [r for r in running if r[1] > 0]
        elif all(r[1] == 0 for r in running):
            running = []
    ttfts = [f - a for f, a in zip(first, arrivals)]
    tpots = [(e - f) / (m - 1) if m > 1 else 0.0 for e, f, m in zip(last, first, lengths)]
    seconds = t
    good = sum(1 for a, b in zip(ttfts, tpots) if a <= TTFT_LIMIT and b <= TPOT_LIMIT)
    return {"steps": steps, "arrivals": arrivals, "ttfts": ttfts, "tpots": tpots, "seconds": seconds,
            "throughput": sum(lengths) / seconds, "mean_ttft": sum(ttfts) / n, "share": good / n,
            "goodput": good / seconds, "slots": slots}


def facts() -> dict:
    """The numbers the texts of the lesson use."""
    big, _ = demo_requests()
    out = {}
    for name, lengths in (("check", LENGTHS), ("idea", IDEA_LENGTHS), ("guess", GUESS_LENGTHS + [10]),
                          ("equal", EQUAL), ("big", big)):
        slots = BIG_SLOTS if name == "big" else SLOTS
        s, c = static_starts(lengths, slots), continuous_starts(lengths, slots)
        out[name] = {"static": s, "continuous": c, "static_steps": steps_of(s, lengths),
                     "continuous_steps": steps_of(c, lengths), "static_busy": busy_share(s, lengths, slots),
                     "continuous_busy": busy_share(c, lengths, slots),
                     "static_tps": float(tokens_per_second(s, lengths, STEP_MS)),
                     "continuous_tps": float(tokens_per_second(c, lengths, STEP_MS)),
                     "static_mean": sum(s) / len(s), "continuous_mean": sum(c) / len(c),
                     "tokens": sum(lengths)}
    out["demo"] = {(rate, slots): {way: simulate(rate, slots, way) for way in ("static", "continuous")}
                   for rate, slots in ((DEMO_RATE, DEMO_SLOTS), (1, 32), (8, 32), (10, 32), (12, 32), (12, 64))}
    out["big_range"] = (min(big), max(big))
    return out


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
    """A whole number with its thousands marked: 1,287, in Dutch 1.287."""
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


_INK = "fill:var(--ea-ink)"
_INK_2 = "fill:var(--ea-ink-2)"
_BAR = "fill:var(--ea-ink-2);opacity:0.3"
_BAR_OFF = "fill:var(--ea-loss);opacity:0.4"
_CELL = "fill:none;stroke:var(--ea-line);stroke-width:0.7"
_OFF = "fill:var(--ea-loss)"

ROW = 15                       # px of a slot row in a timeline
TIMELINE_TEXT = {
    "en": {"label": "{steps} steps, {busy}% busy", "unit": "steps", "names": {"static": "static batching",
                                                                             "continuous": "continuous batching"}},
    "nl": {"label": "{steps} stappen, {busy}% bezet", "unit": "stappen", "names": {"static": "static batching",
                                                                                  "continuous": "continuous batching"}},
}


def _rows_of(starts: list, lengths: list, slots: int) -> tuple:
    """For each request, the row it sits in: the first slot that is free at its start, taking the requests by their
    start and then in order; a request that finds no slot free gets a row below the slots. And the number of rows."""
    free_at = [0.0] * slots
    rows = [0] * len(starts)
    for k in sorted(range(len(starts)), key=lambda k: (starts[k], k)):
        row = next((r for r, f in enumerate(free_at) if f <= starts[k]), None)
        if row is None:
            free_at.append(0.0)
            row = len(free_at) - 1
        rows[k] = row
        free_at[row] = starts[k] + lengths[k]
    return rows, len(free_at)


def _timeline(parts: list, title: str, starts: list, lengths: list, slots: int, top_: float, shown: int,
              offs: list, lang: str) -> float:
    """A row for each slot and a bar for each request, from the step it joins to its last token; a cell for every
    slot step. `offs[k]` marks request k as off. Requests beyond the slots get rows of their own. The bottom."""
    w = TIMELINE_TEXT[lang]
    scale = 318 / shown
    rows, count = _rows_of(starts, lengths, slots)
    count = min(count, slots + 3)
    end = steps_of(starts, lengths)
    label = w["label"].format(steps=whole(end, lang), busy=whole(100 * sum(lengths) / (slots * end), lang)) \
        if 0 < end < 10 ** 6 else ""
    parts.append(_t(6, top_ + 10, title, 9.5, 600, "var(--ea-ink)"))
    parts.append(_t(324, top_ + 10, label, 9, 600, "var(--ea-loss-text)" if any(offs) else "var(--ea-ink-2)", "end"))
    y0 = top_ + 16
    for r in range(count):
        y = y0 + r * ROW
        for s in range(shown):
            parts.append(_rect(6 + s * scale + 0.6, y, scale - 1.2, ROW - 2.5, _CELL, 1.5))
    for k, (s, n) in enumerate(zip(starts, lengths)):
        if rows[k] >= count:
            continue
        y = y0 + rows[k] * ROW
        x0 = 6 + min(max(s, 0), shown) * scale
        x1 = 6 + min(max(s + n, 0), shown) * scale
        if x1 - x0 < 1:
            continue
        parts.append(_rect(x0 + 0.6, y, x1 - x0 - 1.2, ROW - 2.5, _BAR_OFF if offs[k] else _BAR, 1.5))
        parts.append(_t(x0 + 4, y + 9.5, LETTERS[k % 26], 8.5, 600,
                        "var(--ea-loss-text)" if offs[k] else "var(--ea-ink)"))
    return y0 + count * ROW


def _step_axis(parts: list, bottom: float, shown: int, lang: str) -> float:
    scale = 318 / shown
    for s in range(0, shown + 1, 2):
        x = 6 + s * scale
        parts.append(_line(x, bottom, x, bottom + 3, "var(--ea-line)", 0.8))
        parts.append(_t(x, bottom + 13, str(s), 9, 400, "var(--ea-ink-3)",
                        "middle" if 0 < s < shown else ("start" if s == 0 else "end")))
    parts.append(_t(6, bottom + 26, TIMELINE_TEXT[lang]["unit"], 9, 600, "var(--ea-ink-3)"))
    return bottom + 31


IDEA_TEXT = {
    "en": {"alt": "Two timelines of the same eight requests, A to H, with 4 slots. With static batching, A to D run until A, the longest, is done after 7 steps, and E to H then take 6 more: 13 steps, with many empty cells. With continuous batching, E joins in step 2, as soon as B is done, and every freed slot is filled at once: 10 steps."},
    "nl": {"alt": "Twee tijdlijnen van dezelfde acht verzoeken, A tot en met H, met 4 plekken. Met static batching lopen A tot en met D tot A, de langste, na 7 stappen klaar is, en E tot en met H nemen daarna nog 6 stappen: 13 stappen, met veel lege vakjes. Met continuous batching komt E erbij in stap 2, zodra B klaar is, en elke vrije plek wordt meteen gevuld: 10 stappen."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    names = TIMELINE_TEXT[lang]["names"]
    parts, shown = [], 14
    none = [False] * len(IDEA_LENGTHS)
    bottom = _timeline(parts, names["static"], static_starts(IDEA_LENGTHS, SLOTS), IDEA_LENGTHS, SLOTS, 2, shown,
                       none, lang)
    bottom = _timeline(parts, names["continuous"], continuous_starts(IDEA_LENGTHS, SLOTS), IDEA_LENGTHS, SLOTS,
                       bottom + 10, shown, none, lang)
    end = _step_axis(parts, bottom + 2, shown, lang)
    return _svg(end, IDEA_TEXT[lang]["alt"], parts)


# ======== the pictures of the learner's functions ==========================================================================

YOURS_TEXT = {
    "en": {
        "static": {"title": "Your static batching",
                   "intro": "Your `static_starts` for the ten requests of the check, A to J, with 4 slots: a row for each slot, and for each request a bar from the step it joins to its last token. An empty cell is a slot that writes nothing in that step.",
                   "mine": "your static batching",
                   "none": "Your `static_starts` gives no list of 10 steps for these requests yet.",
                   "right": "The first batch, A to D, takes 8 steps, as long as C, its longest answer; B is done after 2 steps, and its slot stays empty for 6. E to H wait until step 8, and I and J until step 13: all done after 16 steps, with 36 of the 64 slot steps writing a token.",
                   "off": "For the ten requests with 4 slots, your function gives {got}, and it should be {want}.",
                   "alt": "Four rows, one for each slot, with a bar for each of the ten requests from the step it joins in your static_starts to its last token."},
        "continuous": {"title": "Your continuous batching",
                       "intro": "The same ten requests with 4 slots: on top static batching, from the course; below your `continuous_starts`. Each request is a bar from the step it joins to its last token.",
                       "mine": "your continuous batching",
                       "none": "Your `continuous_starts` gives no list of 10 steps for these requests yet.",
                       "right": "B is done after 2 steps, and E takes its slot in step 2: every slot that frees up is filled in the next step. All ten answers are done after 10 steps instead of 16, with 36 of the 40 slot steps writing a token, and a request joins after 2.7 steps on average, against 5.8.",
                       "off": "For the ten requests with 4 slots, your function gives {got}, and it should be {want}.",
                       "alt": "Two timelines of the ten requests with 4 slots: static batching from the course on top, and below the steps in which each request joins in your continuous_starts."},
        "throughput": {"title": "Your tokens per second",
                       "intro": "Your `tokens_per_second` for three sets of requests that all wait at once, with a step of 20 ms: the ten requests of the check with 4 slots, 400 made-up requests of 6 to 915 tokens with 32 slots, and ten answers of 5 tokens with 4 slots. For each, the steps of static and of continuous batching come from the course.",
                       "names": {"check": "the ten requests", "big": "400 requests", "equal": "ten equal answers"},
                       "ways": {"static": "static", "continuous": "continuous"},
                       "unit": "tokens/s",
                       "none": "Your `tokens_per_second` gives no number for these requests yet.",
                       "right": "With answers of different lengths, continuous batching writes far more tokens per second: 180 against 112.5 for the ten requests, and {big_c} against {big_s} for the 400. Ten answers of 5 tokens all end in the same step, so no slot frees up early, and both ways write 166.7 tokens per second.",
                       "off": "For {name} with {way} batching, your function gives {got}, and it should be {want}.",
                       "alt": "Three pairs of bars, the tokens per second by your tokens_per_second with static and with continuous batching: for the ten requests of the check, for 400 made-up requests, and for ten answers of the same length."},
    },
    "nl": {
        "static": {"title": "Jouw static batching",
                   "intro": "Je `static_starts` voor de tien verzoeken van de check, A tot en met J, met 4 plekken: een rij per plek, en voor elk verzoek een balk van de stap waarin het erbij komt tot het laatste token. Een leeg vakje is een plek die in deze stap niets schrijft.",
                   "mine": "jouw static batching",
                   "none": "Je `static_starts` geeft nog geen lijst van 10 stappen voor deze verzoeken.",
                   "right": "De eerste batch van A tot en met D duurt 8 stappen, zo lang als C, het langste antwoord; B is na 2 stappen klaar, en de plek van B blijft 6 stappen leeg. E tot en met H wachten tot stap 8, en I en J tot stap 13: alles klaar na 16 stappen, en in 36 van de 64 plekstappen wordt een token geschreven.",
                   "off": "Voor de tien verzoeken met 4 plekken geeft je functie {got}, en het moet {want} zijn.",
                   "alt": "Vier rijen, één per plek, met een balk voor elk van de tien verzoeken van de stap waarin het erbij komt volgens je static_starts tot het laatste token."},
        "continuous": {"title": "Jouw continuous batching",
                       "intro": "Dezelfde tien verzoeken met 4 plekken: bovenaan static batching, van de course; daaronder je `continuous_starts`. Elk verzoek is een balk van de stap waarin het erbij komt tot het laatste token.",
                       "mine": "jouw continuous batching",
                       "none": "Je `continuous_starts` geeft nog geen lijst van 10 stappen voor deze verzoeken.",
                       "right": "B is na 2 stappen klaar, en E neemt in stap 2 de plek van B: elke vrijgekomen plek wordt in de volgende stap gevuld. Alle tien antwoorden zijn klaar na 10 stappen in plaats van 16, in 36 van de 40 plekstappen wordt een token geschreven, en een verzoek komt er gemiddeld na 2,7 stappen bij, tegen 5,8.",
                       "off": "Voor de tien verzoeken met 4 plekken geeft je functie {got}, en het moet {want} zijn.",
                       "alt": "Twee tijdlijnen van de tien verzoeken met 4 plekken: bovenaan static batching van de course, en daaronder de stappen waarin elk verzoek erbij komt volgens je continuous_starts."},
        "throughput": {"title": "Jouw tokens per seconde",
                       "intro": "Je `tokens_per_second` voor drie groepen verzoeken die allemaal tegelijk wachten, met een stap van 20 ms: de tien verzoeken van de check met 4 plekken, 400 verzonnen verzoeken van 6 tot 915 tokens met 32 plekken, en tien antwoorden van 5 tokens met 4 plekken. Voor elke groep komen de stappen van static en van continuous batching van de course.",
                       "names": {"check": "de tien verzoeken", "big": "400 verzoeken", "equal": "tien even lange antwoorden"},
                       "ways": {"static": "static", "continuous": "continuous"},
                       "unit": "tokens/s",
                       "none": "Je `tokens_per_second` geeft nog geen getal voor deze verzoeken.",
                       "right": "Met antwoorden van verschillende lengte schrijft continuous batching veel meer tokens per seconde: 180 tegen 112,5 voor de tien verzoeken, en {big_c} tegen {big_s} voor de 400. Tien antwoorden van 5 tokens eindigen allemaal in dezelfde stap, dus komt er nooit vroeg een plek vrij, en schrijven beide manieren 166,7 tokens per seconde.",
                       "off": "Voor {name} met {way} batching geeft je functie {got}, en het moet {want} zijn.",
                       "alt": "Drie paren balken, de tokens per seconde volgens je tokens_per_second met static en met continuous batching: voor de tien verzoeken van de check, voor 400 verzonnen verzoeken, en voor tien even lange antwoorden."},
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
    if isinstance(v, bool):
        return None
    if isinstance(v, np.ndarray):
        if v.size != 1 or v.dtype.kind not in "iuf":
            return None
        v = v.item()
    elif isinstance(v, (np.integer, np.floating)):
        v = v.item()
    elif not isinstance(v, (int, float)):
        return None
    try:
        v = float(v)
    except (OverflowError, ValueError, TypeError):
        return None
    return v if math.isfinite(v) else None


def _code_number(v) -> str:
    """A number the way code writes it, rounded to 10 figures: 112.5, not 112.50000000000001; a list of numbers
    the same way; anything else the way the check writes a value."""
    if isinstance(v, (list, tuple)) and len(v) <= 40:
        inner = ", ".join(_code_number(x) for x in v)
        return f"[{inner}]" if isinstance(v, list) else f"({inner})"
    r = _real(v)
    if r is None:
        text_ = check._as_value(v)
        return text_ if len(text_) <= 60 else text_[:57] + "..."
    if isinstance(v, (int, np.integer)) and not isinstance(v, bool) and abs(int(v)) < 10 ** 30:
        return str(int(v))
    if r.is_integer() and abs(r) < 1e15:
        return str(int(r)) + ".0"
    return f"{r:.10g}"


def _shown(v) -> str:
    text_ = _code_number(v)
    if len(text_) > 80:
        text_ = text_[:77] + "..."
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _close(a, b) -> bool:
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _closing(w, said) -> str:
    return _note(said, _UI if said == w["right"] else _LOSS_UI)


def _starts(fn, lengths: list, slots: int):
    """The learner's steps for `lengths` with `slots` slots, as floats; None when they are not a list of one finite
    number for each request."""
    got = _call(lambda: fn(list(lengths), slots)) if fn else _STOPPED
    if not isinstance(got, (list, tuple)) or len(got) != len(lengths):
        return None, got
    values = [_real(v) for v in got]
    return (None, got) if any(v is None for v in values) else (values, got)


def _starts_picture(seen, key: str, want_fn) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang][key]
    values, raw = _starts(_fn(seen), LENGTHS, SLOTS)
    if values is None:
        return _none(w)
    wants = want_fn(LENGTHS, SLOTS)
    offs = [not _close(v, want) for v, want in zip(values, wants)]
    shown = 20
    parts, top_ = [], 2
    if key == "continuous":
        top_ = _timeline(parts, TIMELINE_TEXT[lang]["names"]["static"], static_starts(LENGTHS, SLOTS), LENGTHS, SLOTS,
                         top_, shown, [False] * len(LENGTHS), lang) + 10
    bottom = _timeline(parts, w["mine"], values, LENGTHS, SLOTS, top_, shown, offs, lang)
    end = _step_axis(parts, bottom + 2, shown, lang)
    said = w["off"].format(got=_shown(raw), want=_shown(wants)) if any(offs) else w["right"]
    body = _note(w["intro"]) + _svg(end, w["alt"], parts) + _closing(w, said)
    return yours.figure(w["title"], body, alt=w["title"])


def static_picture(seen) -> str:
    return _starts_picture(seen, "static", static_starts)


def continuous_picture(seen) -> str:
    return _starts_picture(seen, "continuous", continuous_starts)


def throughput_sets() -> list:
    """The three sets of the picture of exercise 3: (key, lengths, slots)."""
    big, _ = demo_requests()
    return [("check", LENGTHS, SLOTS), ("big", big, BIG_SLOTS), ("equal", EQUAL, SLOTS)]


def throughput_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["throughput"]
    calls, wants = [], []
    for key, lengths, slots in throughput_sets():
        for way, starts_fn in (("static", static_starts), ("continuous", continuous_starts)):
            starts = starts_fn(lengths, slots)
            calls.append((key, way, (starts, list(lengths), STEP_MS)))
            wants.append(float(tokens_per_second(starts, lengths, STEP_MS)))
    fn = _fn(seen)
    got = _call(lambda: [fn(*copy.deepcopy(c)) for _, _, c in calls]) if fn else _STOPPED
    if not isinstance(got, list):
        return _none(w)
    values = [_real(v) for v in got]
    if any(v is None for v in values):
        return _none(w)
    left, bar, top_, row = 72, 190, 4, 17
    parts, said, y = [], None, top_
    for g in range(3):
        most = max(wants[2 * g], wants[2 * g + 1])
        key = calls[2 * g][0]
        parts.append(_t(6, y + 10, w["names"][key], 9.5, 600, "var(--ea-ink)"))
        for j in range(2):
            i = 2 * g + j
            way = calls[i][1]
            off = not _close(values[i], wants[i])
            yy = y + 14 + j * row
            parts.append(_t(left - 6, yy + 10, w["ways"][way], 9, 400, "var(--ea-ink-2)", "end"))
            b_w = max(min(max(values[i], 0), most * 1.15) / most * bar, 1.2)
            parts.append(_rect(left, yy + 2, b_w, 10, _OFF if off else (_INK if way == "continuous" else _INK_2), 1.5))
            label = number(values[i], lang, 1) if -1e6 < values[i] < 1e6 else _code_number(got[i])
            fits = left + b_w + 4 + 5.2 * len(label) <= 326
            parts.append(_t(left + b_w + 4 if fits else 324, yy + 10.5, label, 9, 600,
                            "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "start" if fits else "end",
                            halo=not fits))
            if off and said is None:
                said = w["off"].format(name=w["names"][key], way=w["ways"][way], got=_shown(got[i]),
                                       want=_shown(wants[i]))
        y += 14 + 2 * row + 8
    parts.append(_t(left, y + 4, w["unit"], 9, 600, "var(--ea-ink-3)"))
    right = w["right"].format(big_c=number(wants[3], lang, 1), big_s=number(wants[2], lang, 1))
    w_ = dict(w, right=right)
    body = _note(w["intro"]) + _svg(y + 10, w["alt"], parts) + _closing(w_, said or right)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: a made-up serving engine ==================================================================================

DEMO_TEXT = {
    "en": {"names": {"static": "static batching", "continuous": "continuous batching"},
           "rate": "Requests per second", "slots": "Slots in the batch",
           "tps": "{tps} tokens/s",
           "under": "first token after {ttft} s on average; {share}% within 3 s",
           "last": "last request arrives", "unit": "seconds after the first request",
           "full": "all {slots} slots",
           "alt": "Two strips over the seconds of the run, for static and for continuous batching: the height is the share of the slots that write a token at that moment, with the tokens per second, the average wait for the first token and the share of requests with a first token within 3 seconds."},
    "nl": {"names": {"static": "static batching", "continuous": "continuous batching"},
           "rate": "Verzoeken per seconde", "slots": "Plekken in de batch",
           "tps": "{tps} tokens/s",
           "under": "eerste token gemiddeld na {ttft} s; {share}% binnen 3 s",
           "last": "laatste verzoek komt binnen", "unit": "seconden na het eerste verzoek",
           "full": "alle {slots} plekken",
           "alt": "Twee stroken over de seconden van de run, voor static en voor continuous batching: de hoogte is het deel van de plekken dat op dat moment een token schrijft, met de tokens per seconde, de gemiddelde wachttijd op het eerste token en het deel van de verzoeken met een eerste token binnen 3 seconden."},
}


def _seconds_axis(parts: list, bottom: float, seconds: float, scale: float, unit: str) -> float:
    raw = seconds / 5
    tick = next(t for t in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000) if t >= raw)
    s = 0
    while s <= seconds + 1e-9:
        x = 6 + s * scale
        parts.append(_line(x, bottom, x, bottom + 3, "var(--ea-line)", 0.8))
        parts.append(_t(x, bottom + 13, str(s), 9, 400, "var(--ea-ink-3)", "middle" if s > 0 else "start"))
        s += tick
    parts.append(_t(6, bottom + 26, unit, 9, 600, "var(--ea-ink-3)"))
    return bottom + 31


def _strip(parts: list, texts: list, run: dict, seconds: float, top_: float, title: str, right: str, under: str,
           style: str, full: str) -> float:
    """The share of the slots writing a token over the seconds of `run`, as a filled strip, with its texts apart so
    that a line drawn between the two stops short of the letters. The bottom."""
    scale, height, points = 318 / seconds, 34, 159
    texts.append(_t(6, top_ + 10, title, 9.5, 600, "var(--ea-ink)", halo=True))
    texts.append(_t(324, top_ + 10, right, 9, 600, "var(--ea-ink-2)", "end", halo=True))
    y0 = top_ + 16
    parts.append(_line(6, y0, 324, y0, "var(--ea-line)", 0.6, "3 2"))
    parts.append(_line(6, y0 + height, 324, y0 + height, "var(--ea-line)", 0.8))
    starts = [s[0] for s in run["steps"]]
    path = [f"M6,{y0 + height:.1f}"]
    for i in range(points + 1):
        t = i * seconds / points
        k = bisect.bisect_right(starts, t) - 1
        writing = run["steps"][k][1] if 0 <= k and t <= run["seconds"] else 0
        path.append(f"L{6 + t * scale:.1f},{y0 + height - height * writing / run['slots']:.1f}")
    path.append(f"L324,{y0 + height:.1f}Z")
    parts.append(f'<path d="{"".join(path)}" style="{style}"/>')
    texts.append(_t(8, y0 + 9, full, 8.5, 400, "var(--ea-ink-3)", halo=True))
    texts.append(_t(6, y0 + height + 12, under, 9, 400, "var(--ea-ink-2)", halo=True))
    return y0 + height + 16


def demo_picture(rate: float, slots: int, lang: str) -> str:
    """The demo: the 400 made-up requests at `rate` per second, with `slots` slots, in both ways."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    runs = {way: simulate(rate, slots, way) for way in ("static", "continuous")}
    seconds = max(r["seconds"] for r in runs.values())
    parts, texts, y = [], [], 2
    styles = {"static": "fill:var(--ea-ink-2);opacity:0.45", "continuous": "fill:var(--ea-ink);opacity:0.7"}
    for way, run in runs.items():
        under = w["under"].format(ttft=number(run["mean_ttft"], lang, 1 if run["mean_ttft"] >= 0.95 else 2),
                                  share=whole(100 * run["share"], lang))
        y = _strip(parts, texts, run, seconds, y, w["names"][way], w["tps"].format(tps=whole(run["throughput"], lang)),
                   under, styles[way], w["full"].format(slots=slots)) + 8
    last = runs["static"]["arrivals"][-1]
    x = 6 + last / seconds * 318
    parts.append(_line(x, 14, x, y - 8, "var(--ea-ink-3)", 1, "3 2"))
    parts += texts
    parts.append(_t(x + 3 if x < 220 else x - 3, y - 2, w["last"], 9, 600, "var(--ea-ink-3)",
                    "start" if x < 220 else "end", halo=True))
    end = _seconds_axis(parts, y + 4, seconds, 318 / seconds, w["unit"])
    return _svg(end, w["alt"], parts)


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


def _same(a, b) -> bool:
    """The same number, or the same list of numbers, within one part in a billion."""
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    ra, rb = _real(a), _real(b)
    if ra is None or rb is None:
        return check.same_value(a, b)
    return math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-12)


def _static(line: str) -> str:
    return ("def static_starts(lengths, slots):\n"
            "    starts = []\n"
            "    step = 0\n"
            "    for first in range(0, len(lengths), slots):\n"
            "        batch = lengths[first:first + slots]\n"
            "        for k in range(len(batch)):\n"
            "            starts.append(step)\n"
            f"        step = {line}\n"
            "    return starts\n")


_S_START = _static("...")
_S = _static("step + max(batch)")
_S_SUM = _static("step + sum(batch)")
_S_FIRST = _static("step + batch[0]")
_S_MIN = _static("step + min(batch)")
_S_COUNT = _static("step + len(batch)")
_S_ONE = _static("step + 1")


def _continuous(line: str) -> str:
    return ("def continuous_starts(lengths, slots):\n"
            "    starts = []\n"
            "    left = []\n"
            "    step = 0\n"
            "    while len(starts) < len(lengths):\n"
            "        while len(left) < slots and len(starts) < len(lengths):\n"
            "            starts.append(step)\n"
            "            left.append(lengths[len(starts) - 1])\n"
            f"        left = {line}\n"
            "        step = step + 1\n"
            "    return starts\n")


_C_START = _continuous("...")
_C = _continuous("[n - 1 for n in left if n > 1]")
_C_LATE = _continuous("[n - 1 for n in left if n > 0]")
_C_EARLY = _continuous("[n - 1 for n in left if n > 2]")
_C_EMPTY = _continuous("[]")


def _tps(line: str) -> str:
    return ("import numpy as np\n"
            "\n"
            "def tokens_per_second(starts, lengths, step_ms):\n"
            "    ends = np.array(starts) + np.array(lengths)\n"
            f"    seconds = {line}\n"
            "    return np.sum(lengths) / seconds\n")


_P_START = _tps("...")
_P = _tps("max(ends) * step_ms / 1000")
_P_LAST = _tps("ends[-1] * step_ms / 1000")
_P_SUM = _tps("np.sum(ends) * step_ms / 1000")
_P_STARTS = _tps("max(starts) * step_ms / 1000")
_P_MS = _tps("max(ends) * step_ms")
_P_COUNT = _tps("len(ends) * step_ms / 1000")

_STATIC_CHECK = static_starts(LENGTHS, SLOTS)
_CONT_CHECK = continuous_starts(LENGTHS, SLOTS)
_SETS = [([3, 1, 2], 1), ([5, 5, 5, 5], 2), ([2, 7, 1], 4), ([4, 1, 1, 2], 2), ([1, 9, 2, 2, 8], 3), ([6], 2),
         (GUESS_LENGTHS + [10], 4)]

EXERCISES = {
    "static": FunctionBox(
        name="static",
        function="static_starts",
        start=_S_START,
        solution=_S,
        show=_shown,
        compare=_same,
        visible=[(LENGTHS, SLOTS)],
        hidden=_SETS,
        first=[_DOTS],
        picture=static_picture,
        mistakes=[
            Mistake("sum", wrong=_S_SUM,
                    en="`{call}` gives {got}, and it should give {want}: that waits for all the tokens of a batch, one answer after the other. Do the answers of one batch take turns, or does each step give every request a token?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo wacht je op alle tokens van een batch, het ene antwoord na het andere. Komen de antwoorden van één batch om de beurt, of geeft elke stap elk verzoek een token?"),
            Mistake("first", wrong=_S_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: that lets the next batch start when the first answer of the batch is done. Is the batch done then?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo begint de volgende batch zodra het eerste antwoord van de batch klaar is. Is de batch dan klaar?"),
            Mistake("shortest", wrong=_S_MIN,
                    en="`{call}` gives {got}, and it should give {want}: that lets the next batch start when the shortest answer is done, while the others still write. When does static batching free its slots?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo begint de volgende batch zodra het kortste antwoord klaar is, terwijl de andere nog schrijven. Wanneer geeft static batching de plekken vrij?"),
            Mistake("count", wrong=_S_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: that moves on by the number of requests in the batch. How many steps does a batch take?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo schuif je op met het aantal verzoeken in de batch. Hoeveel stappen duurt een batch?"),
            Mistake("one", wrong=_S_ONE,
                    en="`{call}` gives {got}, and it should give {want}: that gives each batch a single step. How many tokens does each answer write?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo krijgt elke batch één enkele stap. Hoeveel tokens schrijft elk antwoord?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the step at which the next batch can start: when every answer of this batch is done.",
                      "nl": "Vervang de `...` door de stap waarop de volgende batch kan beginnen: als elk antwoord van deze batch klaar is."},
            "arguments": {"en": "The check calls `{call}`, with a list and a number, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(lengths, slots)`?",
                          "nl": "De check roept `{call}` aan, met een lijst en een getal, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(lengths, slots)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `step` move on by as many steps as the longest answer of the batch?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Schuift `step` op met zoveel stappen als het langste antwoord van de batch?"},
            "almost": {"en": "Right for the ten requests. But `{call}` gives {got}, and it should give {want}. Does your function use its arguments, and give no fixed list?",
                       "nl": "Goed voor de tien verzoeken. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de argumenten, en geeft de functie geen vaste lijst?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return starts`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return starts`?"},
            "correct": {"en": "Right in all {n} cases. Each batch takes as many steps as its longest answer, and the next batch waits for it. In the picture: how many cells stay empty?",
                        "nl": "Goed in alle {n} gevallen. Elke batch duurt zoveel stappen als het langste antwoord, en de volgende batch wacht erop. In het plaatje: hoeveel vakjes blijven leeg?"},
        },
    ),
    "continuous": FunctionBox(
        name="continuous",
        function="continuous_starts",
        start=_C_START,
        solution=_C,
        show=_shown,
        compare=_same,
        visible=[(LENGTHS, SLOTS)],
        hidden=_SETS,
        first=[_DOTS],
        picture=continuous_picture,
        mistakes=[
            Mistake("late", wrong=_C_LATE,
                    en="`{call}` gives {got}, and it should give {want}: that keeps a request in the batch for one step after its last token, so its slot frees up a step late. How many tokens does a request with 1 left have after this step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo blijft een verzoek na het laatste token nog een stap in de batch, en komt de plek een stap te laat vrij. Hoeveel tokens heeft een verzoek met nog 1 over na deze stap?"),
            Mistake("early", wrong=_C_EARLY,
                    en="`{call}` gives {got}, and it should give {want}: that lets a request leave while it still has a token to write. Which requests still write after this step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo gaat een verzoek eruit terwijl het nog een token moet schrijven. Welke verzoeken schrijven na deze stap nog?"),
            Mistake("empties", wrong=_C_EMPTY,
                    en="`{call}` gives {got}, and it should give {want}: that empties the whole batch after every step. Which requests should stay?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo maak je na elke stap de hele batch leeg. Welke verzoeken moeten blijven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what `left` holds after this step: one token fewer for each request, without the requests that are done.",
                      "nl": "Vervang de `...` door wat `left` na deze stap bevat: één token minder voor elk verzoek, zonder de verzoeken die klaar zijn."},
            "arguments": {"en": "The check calls `{call}`, with a list and a number, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(lengths, slots)`?",
                          "nl": "De check roept `{call}` aan, met een lijst en een getal, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(lengths, slots)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every request in `left` lose one token, and does a request leave right after its last token?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt elk verzoek in `left` één token minder, en gaat een verzoek eruit direct na het laatste token?"},
            "almost": {"en": "Right for the ten requests. But `{call}` gives {got}, and it should give {want}. Does your function use its arguments, and give no fixed list?",
                       "nl": "Goed voor de tien verzoeken. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de argumenten, en geeft de functie geen vaste lijst?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return starts`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return starts`?"},
            "correct": {"en": "Right in all {n} cases. A freed slot is filled in the next step, so the ten answers are done after 10 steps instead of 16. In the picture: which request joins first in a freed slot?",
                        "nl": "Goed in alle {n} gevallen. Een vrije plek wordt in de volgende stap gevuld, dus zijn de tien antwoorden klaar na 10 stappen in plaats van 16. In het plaatje: welk verzoek komt als eerste op een vrije plek?"},
        },
    ),
    "throughput": FunctionBox(
        name="throughput",
        function="tokens_per_second",
        start=_P_START,
        solution=_P,
        show=_shown,
        compare=_same,
        visible=[(_STATIC_CHECK, LENGTHS, STEP_MS)],
        hidden=[(_CONT_CHECK, LENGTHS, STEP_MS), ([0, 0, 4, 4], [4, 1, 1, 2], 25), ([0, 0, 1, 2], [4, 1, 1, 2], 25),
                ([0], [6], 20), ([0, 0, 0, 0, 400], GUESS_LENGTHS + [10], 20), ([0, 0, 0, 0, 20], GUESS_LENGTHS + [10], 20)],
        first=[_DOTS],
        picture=throughput_picture,
        mistakes=[
            Mistake("last", wrong=_P_LAST,
                    en="`{call}` gives {got}, and it should give {want}: that stops the clock when the last request in the list is done. Is that always the answer that ends last?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo stopt de klok als het laatste verzoek in de lijst klaar is. Is dat altijd het antwoord dat het laatst eindigt?"),
            Mistake("sum", wrong=_P_SUM,
                    en="`{call}` gives {got}, and it should give {want}: that adds up the ends of all requests, as if they ran one after the other. Until which step does the server write?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je de eindes van alle verzoeken op, alsof de verzoeken na elkaar liepen. Tot welke stap schrijft de server?"),
            Mistake("starts", wrong=_P_STARTS,
                    en="`{call}` gives {got}, and it should give {want}: that stops the clock when the last request joins. Is the server done at that moment?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo stopt de klok als het laatste verzoek erbij komt. Is de server op dat moment klaar?"),
            Mistake("ms", wrong=_P_MS,
                    en="`{call}` gives {got}, and it should give {want}: that gives the time in ms, so you get tokens per ms. How many ms go into a second?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo is de tijd in ms, en krijg je tokens per ms. Hoeveel ms gaan er in een seconde?"),
            Mistake("count", wrong=_P_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: that counts one step for each request. How many steps does the server run?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je één stap per verzoek. Hoeveel stappen draait de server?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the seconds until the last answer is done: the last step of all, times `step_ms`, in seconds.",
                      "nl": "Vervang de `...` door de seconden tot het laatste antwoord klaar is: de laatste stap van allemaal, keer `step_ms`, in seconden."},
            "arguments": {"en": "The check calls `{call}`, with two lists and a number, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(starts, lengths, step_ms)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten en een getal, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(starts, lengths, step_ms)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `seconds` the time until the answer that ends last, in seconds?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `seconds` de tijd tot het antwoord dat het laatst eindigt, in seconden?"},
            "almost": {"en": "Right for the ten requests. But `{call}` gives {got}, and it should give {want}. Does your function use its arguments, and give no fixed number?",
                       "nl": "Goed voor de tien verzoeken. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de argumenten, en geeft de functie geen vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return np.sum(lengths) / seconds`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return np.sum(lengths) / seconds`?"},
            "correct": {"en": "Right in all {n} cases. Static batching wrote 36 tokens in 16 steps of 20 ms: 112.5 tokens per second. In the picture: when does continuous batching write no more than static batching?",
                        "nl": "Goed in alle {n} gevallen. Static batching schreef 36 tokens in 16 stappen van 20 ms: 112,5 tokens per seconde. In het plaatje: wanneer schrijft continuous batching niet meer dan static batching?"},
        },
    ),
}

# The lesson is done when these are correct. "engine" is the choice question at the end.
REQUIRED = ["static", "continuous", "throughput", "engine"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("static", _S_START, "empty", None),
    ("static", "", "empty", None),
    ("static", _S, "correct", None),
    ("static", _static("max(batch) + step"), "correct", None),
    ("static", _S.replace(
        "        step = step + max(batch)\n",
        "        longest = 0\n        for n in batch:\n            if n > longest:\n                longest = n\n"
        "        step = step + longest\n"), "correct", None),
    ("static", _S_SUM, "wrong", "sum"),
    ("static", _S_FIRST, "wrong", "first"),
    ("static", _S_MIN, "wrong", "shortest"),
    ("static", _S_COUNT, "wrong", "count"),
    ("static", _S_ONE, "wrong", "one"),
    ("static", "def static_starts(lengths, slots):\n    return " + repr(_STATIC_CHECK) + "\n", "almost", None),
    ("static", _static("step + max(batches)"), "error", None),
    ("static", _static("step + max(batch) + 1"), "wrong", None),
    ("static", _S.replace("(lengths, slots)", "(lengths)"), "error", "arguments"),
    ("static", _S.replace("    return starts\n", ""), "wrong", "no-return"),
    ("static", _S.replace("    return starts\n", "    print(starts)\n"), "wrong", "prints"),
    ("static", _S.replace("    return starts\n", "    extra = ...\n    return starts\n"), "wrong", "dots-left"),
    ("static", "x = 1\n", "wrong", "no-function"),
    ("continuous", _C_START, "empty", None),
    ("continuous", "", "empty", None),
    ("continuous", _C, "correct", None),
    ("continuous", _continuous("[n - 1 for n in left if n - 1 > 0]"), "correct", None),
    ("continuous", _continuous("[n - 1 for n in left if n >= 2]"), "correct", None),
    ("continuous", _C_LATE, "wrong", "late"),
    ("continuous", _C_EARLY, "wrong", "early"),
    ("continuous", _C_EMPTY, "wrong", "empties"),
    ("continuous", "def continuous_starts(lengths, slots):\n    return " + repr(_CONT_CHECK) + "\n", "almost", None),
    ("continuous", _continuous("[n - 1 for n in lefts if n > 1]"), "error", None),
    ("continuous", _continuous("[n for n in left]"), "slow", None),
    ("continuous", _C.replace("(lengths, slots)", "(lengths)"), "error", "arguments"),
    ("continuous", _C.replace("    return starts\n", ""), "wrong", "no-return"),
    ("continuous", _C.replace("    return starts\n", "    print(starts)\n"), "wrong", "prints"),
    ("continuous", _C.replace("    return starts\n", "    extra = ...\n    return starts\n"), "wrong", "dots-left"),
    ("continuous", "x = 1\n", "wrong", "no-function"),
    ("throughput", _P_START, "empty", None),
    ("throughput", "", "empty", None),
    ("throughput", _P, "correct", None),
    ("throughput", _tps("np.max(ends) * step_ms / 1000"), "correct", None),
    ("throughput", _tps("ends.max() / 1000 * step_ms"), "correct", None),
    ("throughput", _P_LAST, "wrong", "last"),
    ("throughput", _P_SUM, "wrong", "sum"),
    ("throughput", _P_STARTS, "wrong", "starts"),
    ("throughput", _P_MS, "wrong", "ms"),
    ("throughput", _P_COUNT, "wrong", "count"),
    ("throughput", "def tokens_per_second(starts, lengths, step_ms):\n    return "
                   + repr(float(tokens_per_second(_STATIC_CHECK, LENGTHS, STEP_MS))) + "\n", "almost", None),
    ("throughput", _tps("max(end) * step_ms / 1000"), "error", None),
    ("throughput", _tps("max(ends) * step_ms / 100"), "wrong", None),
    ("throughput", _P.replace("(starts, lengths, step_ms)", "(starts, lengths)"), "error", "arguments"),
    ("throughput", _P.replace("    return np.sum(lengths) / seconds\n", ""), "wrong", "no-return"),
    ("throughput", _P.replace("    return np.sum(lengths) / seconds\n", "    print(np.sum(lengths) / seconds)\n"),
     "wrong", "prints"),
    ("throughput", _P.replace("    return np.sum", "    extra = ...\n    return np.sum"), "wrong", "dots-left"),
    ("throughput", "x = 1\n", "wrong", "no-function"),
]
