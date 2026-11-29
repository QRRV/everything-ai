# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-ttft-tpot: the time per output token (TPOT) of a streamed answer from the times its
tokens arrived, the time to first token (TTFT) of every request to a server that answers one request at a time, and
the goodput of a server: the requests per second that stay within the limits it promised; the pictures of the
learner's functions, the picture of the idea, and the demo that streams two answers of Qwen3-0.6B on the learner's
computer and notes when each token arrives.

The numbers. COURSE_STREAMS is what demo() measured on the course's computer (4 threads, PyTorch 2.14, the chat model
in 4 bytes per number on the CPU), in the third of five runs, each in a fresh Python: the run whose TTFTs were the
median for both prompts. The short prompt of 25 tokens got its first token after 0.226 seconds and a TPOT of 78.8 ms;
the long prompt of 518 tokens, the scene of sys-prefill-decode, after 1.468 seconds, with a TPOT of 92.6 ms. Across
the five runs, the TTFT of the long prompt went from 1.41 to 1.52 seconds and its TPOT from 86 to 98 ms; the median
TPOT of the short prompt was 76.9 ms (the first run, its short stream slowed down by the computer, gave 415).

The server of the exercises is the course's computer as a server that answers one request at a time: a prompt of 360
tokens read at 360 tokens per second (sys-prefill-decode), so a first token after 1 second, then 60 more tokens at 12
per second: 6 seconds per request, 61 tokens. The limits it promises, a TTFT of at most 3 seconds and a TPOT of at most
0.1 seconds, are made up for the lesson. Every value a learner's code gives back is shown through html.escape."""
import copy
import html
import math
import time

from everything_ai import chat, check, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-ttft-tpot"
LANGS = ("en", "nl")
DOWNLOADS = {"Qwen3-0.6B": chat.FILES}   # what the demo downloads, for the line under the header

ANSWER_TOKENS = 40             # the tokens of each answer the demo streams
TTFT_ALONE = 1                 # the server: seconds to the first token of a request on its own
REQUEST_SECONDS = 6            # and seconds for the whole request on its own
ANSWER = 61                    # the tokens of each answer the server writes
SERVER_TPOT = 1 / 12           # its seconds between two tokens
TTFT_LIMIT = 3                 # the limits the server promises: the most seconds to the first token
TPOT_LIMIT = 0.1               # and the most seconds between two tokens
REQUESTS = 10                  # the requests of the busy server
PICTURE_SECONDS = 3            # what the learner's function gets for all calls of a picture together

# Exercise 1: the first five tokens of the long prompt on the course's computer, in seconds after sending the prompt.
STREAM = [1.47, 1.56, 1.64, 1.72, 1.8]
# Exercise 2: ten requests to the server, one every 5 seconds.
ARRIVALS = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45]
# Exercise 3: the log of eight requests to a server that writes for many requests at once, in 20 seconds.
LOG_TTFTS = [0.8, 3.0, 1.2, 4.5, 0.9, 2.4, 6.2, 1.9]
LOG_TPOTS = [0.06, 0.07, 0.1, 0.05, 0.14, 0.09, 0.13, 0.12]
LOG_SECONDS = 20

# What demo() measured on the course's computer: the tokens of each prompt, and the seconds after sending it until
# each of the 40 tokens of the answer arrived.
COURSE_STREAMS = {
    "short": {"prompt": 25, "times": [
        0.226, 0.305, 0.386, 0.465, 0.553, 0.708, 0.777, 0.844, 0.911, 0.976, 1.042, 1.108, 1.178, 1.248, 1.316, 1.388,
        1.46, 1.543, 1.618, 1.694, 1.773, 1.843, 1.911, 1.988, 2.068, 2.146, 2.223, 2.32, 2.409, 2.497, 2.58, 2.653,
        2.724, 2.799, 2.875, 2.951, 3.029, 3.108, 3.222, 3.297]},
    "long": {"prompt": 518, "times": [
        1.468, 1.556, 1.639, 1.72, 1.802, 1.882, 1.963, 2.042, 2.123, 2.204, 2.284, 2.362, 2.442, 2.535, 2.638, 2.74,
        2.837, 2.938, 3.061, 3.167, 3.273, 3.38, 3.485, 3.604, 3.731, 3.834, 3.932, 4.019, 4.102, 4.19, 4.298, 4.384,
        4.471, 4.564, 4.665, 4.749, 4.83, 4.912, 4.998, 5.081]},
}
# The made-up streams of the picture of exercise 1: a phone that writes a token every 120 ms after 0.9 seconds, and a
# server that sends the tokens in bursts of 5, every half second, after 2.1 seconds.
MADE_UP = {"phone": [round(0.9 + 0.12 * k, 3) for k in range(ANSWER_TOKENS)],
           "bursts": [round(2.1 + 0.5 * (k // 5), 3) for k in range(ANSWER_TOKENS)]}
QUEUE_GAPS = [7, 5, 4]                 # the picture of exercise 2: a request every 7, 5 or 4 seconds
GOODPUT_GAPS = [10, 8, 7, 6, 5, 4]     # the picture of exercise 3

# The prompts of the demo: a short question, and the question of sys-prefill-decode with the start of
# tiny-shakespeare.txt, up to the end of the first scene's first exchange.
SHORT_ASK = "Tell in a few sentences what a play by Shakespeare is like."
DEMO_ASK = "Tell in a few sentences what happens in this scene."
DEMO_END = "All:\nCome, come.\n"


# ======== the course's own answers ===========================================================================================

def tpot(times):
    return (times[-1] - times[0]) / (len(times) - 1)


def first_token_seconds(arrivals, ttft_alone, request_seconds):
    ttfts = []
    free = 0
    for i in range(len(arrivals)):
        start = max(arrivals[i], free)
        ttfts.append(start - arrivals[i] + ttft_alone)
        free = start + request_seconds
    return ttfts


def goodput(ttfts, tpots, ttft_limit, tpot_limit, seconds):
    good = 0
    for i in range(len(ttfts)):
        if ttfts[i] <= ttft_limit and tpots[i] <= tpot_limit:
            good = good + 1
    return good / seconds


def server(gap: float, requests: int = REQUESTS) -> dict:
    """The busy server with a request every `gap` seconds: the arrivals, the TTFT and TPOT of every request, the
    seconds from the first arrival until the last token, the throughput, and the goodput within the limits."""
    arrivals = [gap * k for k in range(requests)]
    ttfts = first_token_seconds(arrivals, TTFT_ALONE, REQUEST_SECONDS)
    starts = [a + t - TTFT_ALONE for a, t in zip(arrivals, ttfts)]
    seconds = starts[-1] + REQUEST_SECONDS
    tpots = [SERVER_TPOT] * requests
    return {"arrivals": arrivals, "ttfts": ttfts, "tpots": tpots, "seconds": seconds,
            "throughput": requests * ANSWER / seconds,
            "goodput": goodput(ttfts, tpots, TTFT_LIMIT, TPOT_LIMIT, seconds),
            "good": sum(1 for t in ttfts if t <= TTFT_LIMIT)}


def facts() -> dict:
    """The numbers the texts of the lesson use."""
    short, long_ = COURSE_STREAMS["short"]["times"], COURSE_STREAMS["long"]["times"]
    return {
        "short_ttft": short[0], "long_ttft": long_[0],
        "short_tpot_ms": tpot(short) * 1000, "long_tpot_ms": tpot(long_) * 1000,
        "ttft_ratio": long_[0] / short[0],
        "stream": tpot(STREAM),
        "queue": first_token_seconds(ARRIVALS, TTFT_ALONE, REQUEST_SECONDS),
        "log": goodput(LOG_TTFTS, LOG_TPOTS, TTFT_LIMIT, TPOT_LIMIT, LOG_SECONDS),
        "servers": {g: server(g) for g in sorted(set(GOODPUT_GAPS + QUEUE_GAPS))},
        "phone_ms": tpot(MADE_UP["phone"]) * 1000, "bursts_ms": tpot(MADE_UP["bursts"]) * 1000,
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


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, style: str, rx: float = 1.5) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" rx="{rx}" style="{style}"/>'


def _square(x: float, y: float, style: str) -> str:
    return _rect(x, y, 8, 8, style, 1)


_INK = "fill:var(--ea-ink)"
_INK_2 = "fill:var(--ea-ink-2)"
_LIGHT = "fill:var(--ea-ink-3);opacity:0.35"
_OFF = "fill:var(--ea-loss)"


def _legend(parts: list, items: list, y: float = 3) -> None:
    """A row of keys: (text, style) with a square, or (text, None) with a stroke like a token."""
    x = 6
    for text_, style in items:
        if style is None:
            parts.append(_line(x + 4, y - 1, x + 4, y + 9, "var(--ea-ink)", 1))
        else:
            parts.append(_square(x, y, style))
        parts.append(_t(x + 12, y + 7.5, text_, 9.5, 400, "var(--ea-ink-2)"))
        x += 12 + 5.2 * len(text_) + 16


STREAM_TEXT = {
    "en": {"wait": "waiting for the first token", "token": "a token arrives",
           "label": "TTFT {ttft} s, TPOT {tpot} ms", "unit": "seconds after sending the prompt"},
    "nl": {"wait": "wachten op het eerste token", "token": "een token komt binnen",
           "label": "TTFT {ttft} s, TPOT {tpot} ms", "unit": "seconden na het versturen van de prompt"},
}


def _stream_rows(parts: list, rows: list, top_: float, scale: float, under=None) -> float:
    """Rows of a streamed answer: a title, a label on the right, the wait for the first token as a light bar, and a
    stroke for every token. `rows` are (title, times, label, off); `under(k, y)` adds to row k. The bottom."""
    row = 40 if under else 34
    for k, (title, times, label, off) in enumerate(rows):
        y = top_ + k * row
        parts.append(_t(6, y + 11, title, 9.5, 600, "var(--ea-ink)"))
        parts.append(_t(324, y + 11, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "end"))
        parts.append(_line(6, y + 22, 324, y + 22, "var(--ea-line)", 0.6))
        if times:
            parts.append(_rect(6, y + 17, times[0] * scale, 10, _LIGHT, 1.5))
        for t in times:
            x = 6 + min(max(t, 0), 318 / scale) * scale
            parts.append(_line(x, y + 15, x, y + 29, "var(--ea-ink)", 1))
        if under:
            under(k, y)
    return top_ + len(rows) * row


def _axis(parts: list, bottom: float, seconds: int, scale: float, unit: str) -> float:
    for s in range(seconds + 1):
        x = 6 + s * scale
        parts.append(_line(x, bottom - 3, x, bottom + 1, "var(--ea-line)", 0.8))
        parts.append(_t(x, bottom + 11, str(s), 9, 400, "var(--ea-ink-3)",
                        "middle" if 0 < s < seconds else ("start" if s == 0 else "end")))
    parts.append(_t(6, bottom + 24, unit, 9, 600, "var(--ea-ink-3)"))
    return bottom + 30


def _stream_label(times: list, lang: str) -> str:
    if len(times) < 2:
        return STREAM_TEXT[lang]["label"].split(",")[0].format(ttft=number(times[0], lang, 2)) if times else ""
    return STREAM_TEXT[lang]["label"].format(ttft=number(times[0], lang, 2), tpot=whole(tpot(times) * 1000, lang))


def streams_picture(streams: dict, names: dict, alt: str, lang: str) -> str:
    """The streamed answers of `streams` ({key: {"prompt", "times"}}) on one line of seconds."""
    lang = _lang(lang)
    w = STREAM_TEXT[lang]
    longest = max([s["times"][-1] for s in streams.values() if s["times"]] + [6])
    seconds = math.ceil(longest)
    scale = 318 / seconds
    parts = []
    _legend(parts, [(w["wait"], _LIGHT), (w["token"], None)])
    rows = [(names[key].format(n=whole(s["prompt"], lang)), s["times"], _stream_label(s["times"], lang), False)
            for key, s in streams.items()]
    bottom = _stream_rows(parts, rows, 18, scale)
    end = _axis(parts, bottom + 2, seconds, scale, w["unit"])
    return _svg(end, alt, parts)


IDEA_TEXT = {
    "en": {"names": {"short": "a short prompt: {n} tokens", "long": "a long prompt: {n} tokens"},
           "alt": "Two streamed answers of 40 tokens on a line of seconds, measured on the course's computer. After a short prompt of 25 tokens, the first token came after 0.23 seconds, and then a token every 79 ms on average. After a long prompt of 518 tokens, the first token came after 1.47 seconds, and then a token every 93 ms."},
    "nl": {"names": {"short": "een korte prompt: {n} tokens", "long": "een lange prompt: {n} tokens"},
           "alt": "Twee gestreamde antwoorden van 40 tokens op een lijn van seconden, gemeten op de computer van de course. Na een korte prompt van 25 tokens kwam het eerste token na 0,23 seconden, en daarna gemiddeld elke 79 ms een token. Na een lange prompt van 518 tokens kwam het eerste token na 1,47 seconden, en daarna elke 93 ms een token."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    return streams_picture(COURSE_STREAMS, w["names"], w["alt"], lang)


# ======== the pictures of the learner's functions ==========================================================================

YOURS_TEXT = {
    "en": {
        "tpot": {"title": "Your TPOT for four streams",
                 "intro": "Your `tpot` for four streamed answers of 40 tokens: the two of the demo on the course's computer, and two made up. The line under a row starts at the first token and runs 39 gaps of your TPOT: when your TPOT is right, it ends under the last token.",
                 "names": {"short": "course, short prompt", "long": "course, long prompt", "phone": "a phone, made up",
                           "bursts": "a server sending bursts, made up"},
                 "label": "TPOT {ms} ms",
                 "none": "Your `tpot` gives no number for these streams yet.",
                 "right": "After the long prompt, the course's computer wrote a token every 93 ms on average, against 79 ms after the short one. The server in bursts sends 5 tokens at once every half second: single gaps of 0 or 500 ms, and a TPOT of 90 ms.",
                 "off": "For {name}, your function gives {got}, and it should be {want}.",
                 "alt": "Four streamed answers of 40 tokens on a line of seconds, each with a line under it that runs 39 gaps of the TPOT by your tpot: the two of the demo on the course's computer, a made-up phone, and a made-up server that sends tokens in bursts."},
        "queue": {"title": "Your TTFTs for a busy server",
                  "intro": "Your `first_token_seconds` for the server of the guess: 10 requests, each with its first token after 1 second and done after 6 seconds on its own, arriving every 7, 5 or 4 seconds. A column per request; the dashed line is a TTFT of 3 seconds.",
                  "names": {7: "every 7 s", 5: "every 5 s", 4: "every 4 s"},
                  "limit": "3 s",
                  "none": "Your `first_token_seconds` gives no list of 10 numbers for these requests yet.",
                  "right": "Every 7 seconds, the server is free when each request comes: a TTFT of 1 second for all. Every 5 seconds, each request waits 1 second longer than the one before; every 4 seconds, 2 seconds longer, and the last request waits 19 seconds for its first token.",
                  "off": "For a request every {gap} seconds, your function gives {got}, and it should be {want}.",
                  "unit": "TTFT in seconds, a column per request",
                  "alt": "Three groups of 10 columns, the TTFT of each request by your first_token_seconds, for a request every 7, every 5 and every 4 seconds, with a dashed line at 3 seconds."},
        "goodput": {"title": "Your goodput for a busy server",
                    "intro": "The server of Exercise 2, with 10 requests arriving every 10 to every 4 seconds, and a TPOT of 83 ms. Left the throughput, from the course: the tokens written per second. Right your `goodput`: the requests per second with a TTFT of at most 3 seconds and a TPOT of at most 0.1 seconds, both over the seconds until the last token.",
                    "names": {10: "every 10 s", 8: "every 8 s", 7: "every 7 s", 6: "every 6 s", 5: "every 5 s", 4: "every 4 s"},
                    "head_left": "throughput, tokens/s", "head_right": "goodput, requests/s",
                    "none": "Your `goodput` gives no number for these requests yet.",
                    "right": "Throughput climbs as requests come faster, to 10.2 tokens per second once the server never rests. Goodput climbs with it up to a request every 6 seconds, and then falls: with a request every 4 seconds, the server writes as many tokens as ever, and only 2 of the 10 requests get their first token within 3 seconds.",
                    "off": "For a request every {gap} seconds, your function gives {got}, and it should be {want}.",
                    "alt": "Six rows, for a request every 10, 8, 7, 6, 5 and 4 seconds: on the left a bar of the throughput, on the right a bar of the goodput by your goodput."},
    },
    "nl": {
        "tpot": {"title": "Jouw TPOT voor vier streams",
                 "intro": "Je `tpot` voor vier gestreamde antwoorden van 40 tokens: de twee van de demo op de computer van de course, en twee verzonnen. De lijn onder een rij begint bij het eerste token en loopt 39 tussenpozen van jouw TPOT: met de goede TPOT eindigt de lijn onder het laatste token.",
                 "names": {"short": "course, korte prompt", "long": "course, lange prompt", "phone": "een telefoon, verzonnen",
                           "bursts": "een server met tokens in groepjes, verzonnen"},
                 "label": "TPOT {ms} ms",
                 "none": "Je `tpot` geeft nog geen getal voor deze streams.",
                 "right": "Na de lange prompt schreef de computer van de course gemiddeld elke 93 ms een token, tegen 79 ms na de korte. De server met groepjes stuurt elke halve seconde 5 tokens tegelijk: losse tussenpozen van 0 of 500 ms, en een TPOT van 90 ms.",
                 "off": "Voor {name} geeft je functie {got}, en het moet {want} zijn.",
                 "alt": "Vier gestreamde antwoorden van 40 tokens op een lijn van seconden, elk met een lijn eronder van 39 tussenpozen van de TPOT volgens je tpot: de twee van de demo op de computer van de course, een verzonnen telefoon, en een verzonnen server met tokens in groepjes."},
        "queue": {"title": "Jouw TTFT's voor een drukke server",
                  "intro": "Je `first_token_seconds` voor de server van de gok: 10 verzoeken, elk met het eerste token na 1 seconde en klaar na 6 seconden als het verzoek alleen is, met elke 7, 5 of 4 seconden een nieuw verzoek. Een kolom per verzoek; de streepjeslijn is een TTFT van 3 seconden.",
                  "names": {7: "elke 7 s", 5: "elke 5 s", 4: "elke 4 s"},
                  "limit": "3 s",
                  "none": "Je `first_token_seconds` geeft nog geen lijst van 10 getallen voor deze verzoeken.",
                  "right": "Met elke 7 seconden een verzoek is de server vrij als elk verzoek binnenkomt: een TTFT van 1 seconde voor allemaal. Met elke 5 seconden wacht elk verzoek 1 seconde langer dan het vorige verzoek; met elke 4 seconden 2 seconden langer, en het laatste verzoek wacht 19 seconden op het eerste token.",
                  "off": "Voor elke {gap} seconden een verzoek geeft je functie {got}, en het moet {want} zijn.",
                  "unit": "TTFT in seconden, een kolom per verzoek",
                  "alt": "Drie groepen van 10 kolommen, de TTFT van elk verzoek volgens je first_token_seconds, voor elke 7, elke 5 en elke 4 seconden een verzoek, met een streepjeslijn bij 3 seconden."},
        "goodput": {"title": "Jouw goodput voor een drukke server",
                    "intro": "De server van oefening 2, met 10 verzoeken van elke 10 tot elke 4 seconden, en een TPOT van 83 ms. Links de throughput, van de course: de geschreven tokens per seconde. Rechts je `goodput`: de verzoeken per seconde met een TTFT van hoogstens 3 seconden en een TPOT van hoogstens 0,1 seconde, allebei over de seconden tot het laatste token.",
                    "names": {10: "elke 10 s", 8: "elke 8 s", 7: "elke 7 s", 6: "elke 6 s", 5: "elke 5 s", 4: "elke 4 s"},
                    "head_left": "throughput, tokens/s", "head_right": "goodput, verzoeken/s",
                    "none": "Je `goodput` geeft nog geen getal voor deze verzoeken.",
                    "right": "De throughput stijgt als de verzoeken sneller komen, tot 10,2 tokens per seconde zodra de server nooit stilstaat. De goodput stijgt mee tot elke 6 seconden een verzoek, en zakt daarna: met elke 4 seconden een verzoek schrijft de server evenveel tokens als altijd, en krijgen alleen 2 van de 10 verzoeken het eerste token binnen 3 seconden.",
                    "off": "Voor elke {gap} seconden een verzoek geeft je functie {got}, en het moet {want} zijn.",
                    "alt": "Zes rijen, voor elke 10, 8, 7, 6, 5 en 4 seconden een verzoek: links een balk met de throughput, rechts een balk met de goodput volgens je goodput."},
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
    """A number the way code writes it, rounded to 10 figures: 0.0825, not 0.08250000000000002; a list of numbers
    the same way; anything else the way the check writes a value."""
    if isinstance(v, (list, tuple)) and len(v) <= 40:
        inner = ", ".join(_code_number(x) for x in v)
        return f"[{inner}]" if isinstance(v, list) else f"({inner})"
    r = _real(v)
    if r is None:
        text_ = check._as_value(v)
        return text_ if len(text_) <= 60 else text_[:57] + "..."
    if isinstance(v, int) and not isinstance(v, bool) and abs(v) < 10 ** 30:
        return str(v)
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


def _values(fn, calls: list):
    """The learner's function on each of the calls, as floats; None when one gives no finite number."""
    got = _call(lambda: [fn(*copy.deepcopy(c)) for c in calls]) if fn else _STOPPED
    if not isinstance(got, list):
        return None, None
    values = [_real(v) for v in got]
    return (None, None) if any(v is None for v in values) else (values, got)


def _closing(w, said) -> str:
    return _note(said, _UI if said == w["right"] else _LOSS_UI)


def tpot_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["tpot"]
    streams = [("short", COURSE_STREAMS["short"]["times"]), ("long", COURSE_STREAMS["long"]["times"]),
               ("phone", MADE_UP["phone"]), ("bursts", MADE_UP["bursts"])]
    values, raw = _values(_fn(seen), [(list(times),) for _, times in streams])
    if values is None:
        return _none(w)
    seconds = 6
    scale = 318 / seconds
    parts, said, rows, offs = [], w["right"], [], []
    _legend(parts, [(STREAM_TEXT[lang]["wait"], _LIGHT), (STREAM_TEXT[lang]["token"], None)])
    for (key, times), v, r in zip(streams, values, raw):
        want = tpot(times)
        off = not _close(v, want)
        label = w["label"].format(ms=whole(v * 1000, lang)) if -1e6 < v * 1000 < 1e6 else _code_number(r)
        rows.append((w["names"][key], times, label, off))
        offs.append(off)
        if off and said == w["right"]:
            said = w["off"].format(name=w["names"][key], got=_shown(r), want=_shown(want))

    def under(k, y):
        times, v = streams[k][1], values[k]
        x0 = 6 + times[0] * scale
        end = times[0] + (len(times) - 1) * v
        x1 = 6 + min(max(end, -1), seconds + 0.2) * scale
        stroke = "var(--ea-loss)" if offs[k] else "var(--ea-ink-2)"
        parts.append(_line(x0, y + 33, max(x1, 2), y + 33, stroke, 2))
        parts.append(_line(max(x1, 2), y + 30, max(x1, 2), y + 36, stroke, 1.2))

    bottom = _stream_rows(parts, rows, 18, scale, under)
    end = _axis(parts, bottom + 2, seconds, scale, STREAM_TEXT[lang]["unit"])
    body = _note(w["intro"]) + _svg(end, w["alt"], parts) + _closing(w, said)
    return yours.figure(w["title"], body, alt=w["title"])


def _ttfts(fn, gap: float):
    """The learner's TTFTs for the busy server with a request every `gap` seconds, as floats; None when they are not
    a list of 10 finite numbers."""
    got = _call(lambda: fn([gap * k for k in range(REQUESTS)], TTFT_ALONE, REQUEST_SECONDS)) if fn else _STOPPED
    if not isinstance(got, (list, tuple)) or len(got) != REQUESTS:
        return None, got
    values = [_real(v) for v in got]
    return (None, got) if any(v is None for v in values) else (values, got)


def queue_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["queue"]
    fn = _fn(seen)
    found = [_ttfts(fn, gap) for gap in QUEUE_GAPS]
    if any(values is None for values, _ in found):
        return _none(w)
    top_value = 20                       # seconds at the top of a column
    height, base = 84, 98                # px for top_value, and the y of the bottom of the columns
    panel, gap_px = 104, 3
    parts, said = [], w["right"]
    for p, (gap, (values, raw)) in enumerate(zip(QUEUE_GAPS, found)):
        x0 = 6 + p * (panel + 3)
        wants = first_token_seconds([gap * k for k in range(REQUESTS)], TTFT_ALONE, REQUEST_SECONDS)
        off = not all(_close(v, want) for v, want in zip(values, wants))
        width = (panel - 4 - gap_px * (REQUESTS - 1)) / REQUESTS
        parts.append(_line(x0, base, x0 + panel - 4, base, "var(--ea-line)", 0.8))
        for k, (v, want) in enumerate(zip(values, wants)):
            x = x0 + k * (width + gap_px)
            h = min(max(v, 0), top_value * 1.05) / top_value * height
            style = _OFF if not _close(v, want) else _INK_2
            parts.append(_rect(x, base - max(h, 1.2), width, max(h, 1.2), style, 1))
        parts.append(_t(x0, base + 12, w["names"][gap], 9.5, 600, "var(--ea-ink)"))
        if off and said == w["right"]:
            said = w["off"].format(gap=gap, got=_shown(raw), want=_shown(wants))
    y_limit = base - TTFT_LIMIT / top_value * height
    parts.append(_line(6, y_limit, 324, y_limit, "var(--ea-ink-3)", 1, "3 2"))
    parts.append(_t(8, y_limit - 3, w["limit"], 9, 600, "var(--ea-ink-3)", "start", halo=True))
    parts.append(_t(6, base + 25, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = _note(w["intro"]) + _svg(base + 31, w["alt"], parts) + _closing(w, said)
    return yours.figure(w["title"], body, alt=w["title"])


def goodput_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["goodput"]
    servers = [server(g) for g in GOODPUT_GAPS]
    calls = [(s["ttfts"], s["tpots"], TTFT_LIMIT, TPOT_LIMIT, s["seconds"]) for s in servers]
    values, raw = _values(_fn(seen), calls)
    if values is None:
        return _none(w)
    most_t = max(s["throughput"] for s in servers)
    most_g = max(s["goodput"] for s in servers)
    left, right, bar = 74, 202, 84          # where the two bars start, and the px of the longest
    top_, row = 22, 26
    parts, said = [_t(left, 10, w["head_left"], 9, 600, "var(--ea-ink-3)"),
                   _t(right, 10, w["head_right"], 9, 600, "var(--ea-ink-3)")], w["right"]
    for k, (gap, s, v, r) in enumerate(zip(GOODPUT_GAPS, servers, values, raw)):
        y = top_ + k * row
        off = not _close(v, s["goodput"])
        parts.append(_t(6, y + 11, w["names"][gap], 9.5, 600, "var(--ea-ink)"))
        t_w = s["throughput"] / most_t * bar
        parts.append(_rect(left, y + 3, t_w, 10, _INK_2, 1.5))
        parts.append(_t(left + t_w + 4, y + 11.5, number(s["throughput"], lang, 1), 9, 600, "var(--ea-ink-2)"))
        g_w = max(min(max(v, 0), most_g * 1.1) / most_g * bar, 1.2)
        parts.append(_rect(right, y + 3, g_w, 10, _OFF if off else _INK, 1.5))
        label = number(v, lang, 3) if -1e6 < v < 1e6 else _code_number(r)
        fits = right + g_w + 4 + 5.2 * len(label) <= 326
        parts.append(_t(right + g_w + 4 if fits else 324, y + 11.5, label, 9, 600,
                        "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "start" if fits else "end", halo=not fits))
        if off and said == w["right"]:
            said = w["off"].format(gap=gap, got=_shown(r), want=_shown(s["goodput"]))
    bottom = top_ + len(GOODPUT_GAPS) * row
    body = _note(w["intro"]) + _svg(bottom + 2, w["alt"], parts) + _closing(w, said)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: two streamed answers of Qwen3-0.6B =========================================================================

def demo_messages() -> dict:
    """The two conversations of the demo: the short question, and the question with the start of tiny-shakespeare.txt."""
    text = (paths.ROOT / "data" / "tiny-shakespeare.txt").read_text(encoding="utf-8")
    scene = text[: text.index(DEMO_END) + len(DEMO_END)].strip()
    return {"short": [{"role": "user", "content": SHORT_ASK}],
            "long": [{"role": "user", "content": DEMO_ASK + "\n\n" + scene}]}


def demo(model=None, show=None, answer_tokens: int = ANSWER_TOKENS, every: float = 0.2) -> dict:
    """Stream an answer of `answer_tokens` tokens to each of the two conversations, each token the most likely one,
    and note when each token arrives: {"short": {"prompt": tokens of the prompt, "times": seconds after sending the
    prompt until each token arrived, "text": the answer}, "long": {...}}. `show(streams, key)` hears the streams so
    far at most once every `every` seconds, while it writes the answer of `key`. Without `model`, the chat model of
    the course; an answer of 2 tokens goes first, unmeasured, so that PyTorch's first-time work does not count."""
    if model is None:
        model = chat.loaded()
    conversations = demo_messages()
    model.answer(conversations["short"], temperature=0, max_tokens=2)   # to warm up
    out = {key: {"prompt": len(model.tokens(chat.prompt(m))), "times": [], "text": ""} for key, m in conversations.items()}
    for key, messages in conversations.items():
        times, shown = out[key]["times"], [0.0]
        start = time.perf_counter()

        def heard(text, times=times, start=start, key=key, shown=shown):
            now = time.perf_counter()
            times.append(now - start)
            out[key]["text"] = text
            if show is not None and now - shown[0] > every:
                shown[0] = now
                show(out, key)
        answer = model.answer(messages, temperature=0, max_tokens=answer_tokens, heard=heard)
        out[key]["text"], out[key]["prompt"] = answer["text"], answer["prompt_tokens"]
    return out


def downloaded() -> bool:
    """Whether the chat model of the course is on this computer."""
    return chat.downloaded()


def download_or_stop(button, texts: dict) -> None:
    """Stop the cell until the chat model is downloaded; the button downloads it (everything_ai.chat)."""
    chat.download_or_stop(button, texts)


DEMO_TEXT = {
    "en": {"names": {"short": "short prompt: {n} tokens", "long": "long prompt: {n} tokens"},
           "said": "On your computer, the first token came {short_ttft} seconds after the short prompt of {short_n} tokens, and {long_ttft} seconds after the long prompt of {long_n} tokens: {ratio} times as long. Between tokens, the model took {short_tpot} ms on average after the short prompt, and {long_tpot} ms after the long one.",
           "title": "What Qwen3 wrote about the scene", "title_short": "What Qwen3 writes to the short prompt", "note": "The {a} tokens of the answer to the long prompt, each the most likely token at its step.",
           "writing": "Qwen3 is writing: {k} of {a} tokens …",
           "memory": "The memory of your computer is full. Close other programs, and press the button again.",
           "alt": "Two streamed answers measured on your computer, on a line of seconds: a stroke for each token as it arrived, after a short and after a long prompt, each with its TTFT and TPOT."},
    "nl": {"names": {"short": "korte prompt: {n} tokens", "long": "lange prompt: {n} tokens"},
           "said": "Op jouw computer kwam het eerste token {short_ttft} seconden na de korte prompt van {short_n} tokens, en {long_ttft} seconden na de lange prompt van {long_n} tokens: {ratio} keer zo lang. Tussen twee tokens zat gemiddeld {short_tpot} ms na de korte prompt, en {long_tpot} ms na de lange.",
           "title": "Wat Qwen3 schreef over de scène", "title_short": "Wat Qwen3 schrijft op de korte prompt", "note": "De {a} tokens van het antwoord op de lange prompt: bij elke stap het waarschijnlijkste token.",
           "writing": "Qwen3 schrijft: {k} van {a} tokens …",
           "memory": "Het geheugen van je computer is vol. Sluit andere programma's, en druk opnieuw op de knop.",
           "alt": "Twee gestreamde antwoorden, gemeten op jouw computer, op een lijn van seconden: een streepje voor elk token op het moment van binnenkomst, na een korte en na een lange prompt, elk met de TTFT en de TPOT."},
}


def demo_picture(measured: dict, lang: str) -> str:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    return streams_picture(measured, w["names"], w["alt"], lang)


def demo_live(measured: dict, key: str, lang: str) -> str:
    """The streams so far, and what the model wrote so far for `key`."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    note = w["writing"].format(k=len(measured[key]["times"]), a=ANSWER_TOKENS)
    return demo_picture(measured, lang) + chat.answer_picture(measured[key]["text"], note, w["title"] if key == "long" else w["title_short"])


def demo_or_problem(show_html, lang: str):
    """demo(), with the streams so far handed to `show_html(html)`; or "memory" when the memory of the computer is full."""
    try:
        return demo(show=lambda measured, key: show_html(demo_live(measured, key, lang)))
    except Exception as e:   # noqa: BLE001   only a full memory is told apart
        if chat.memory_full(e):
            return "memory"
        raise


def demo_say(measured: dict, lang: str) -> str:
    lang = _lang(lang)
    s, l_ = measured["short"], measured["long"]
    return DEMO_TEXT[lang]["said"].format(
        short_ttft=number(s["times"][0], lang, 2), short_n=whole(s["prompt"], lang),
        long_ttft=number(l_["times"][0], lang, 2), long_n=whole(l_["prompt"], lang),
        ratio=number(l_["times"][0] / s["times"][0], lang, 1),
        short_tpot=whole(tpot(s["times"]) * 1000, lang), long_tpot=whole(tpot(l_["times"]) * 1000, lang))


def demo_answer(measured: dict, lang: str) -> str:
    """What the model wrote to the long prompt, framed as the course frames a model's answer; empty without a text."""
    lang = _lang(lang)
    long_ = measured["long"]
    if not long_.get("text"):
        return ""
    w = DEMO_TEXT[lang]
    return chat.answer_picture(long_["text"], w["note"].format(a=len(long_["times"])), w["title"])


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


def _tpot(line: str) -> str:
    return ("def tpot(times):\n"
            "    # times[k]: the seconds from sending the prompt until token k arrived\n"
            f"    return {line}\n")


_T_START = _tpot("...")
_T = _tpot("(times[-1] - times[0]) / (len(times) - 1)")
_T_ALL = _tpot("(times[-1] - times[0]) / len(times)")
_T_WITH_FIRST = _tpot("times[-1] / len(times)")
_T_ONE_GAP = _tpot("times[1] - times[0]")
_T_TOTAL = _tpot("times[-1] - times[0]")


def _queue(line: str) -> str:
    return ("def first_token_seconds(arrivals, ttft_alone, request_seconds):\n"
            "    ttfts = []\n"
            "    free = 0\n"
            "    for i in range(len(arrivals)):\n"
            f"        start = {line}\n"
            "        ttfts.append(start - arrivals[i] + ttft_alone)\n"
            "        free = start + request_seconds\n"
            "    return ttfts\n")


_Q_START = _queue("...")
_Q = _queue("max(arrivals[i], free)")
_Q_NO_WAIT = _queue("arrivals[i]")
_Q_FREE = _queue("free")
_Q_ADDED = _queue("arrivals[i] + free")
_Q_MIN = _queue("min(arrivals[i], free)")


def _good(line: str) -> str:
    return ("def goodput(ttfts, tpots, ttft_limit, tpot_limit, seconds):\n"
            "    good = 0\n"
            "    for i in range(len(ttfts)):\n"
            f"        if {line}:\n"
            "            good = good + 1\n"
            "    return good / seconds\n")


_G_START = _good("...")
_G = _good("ttfts[i] <= ttft_limit and tpots[i] <= tpot_limit")
_G_TTFT = _good("ttfts[i] <= ttft_limit")
_G_TPOT = _good("tpots[i] <= tpot_limit")
_G_OR = _good("ttfts[i] <= ttft_limit or tpots[i] <= tpot_limit")
_G_STRICT = _good("ttfts[i] < ttft_limit and tpots[i] < tpot_limit")
_G_ALL = _good("True")

EXERCISES = {
    "tpot": FunctionBox(
        name="tpot",
        function="tpot",
        start=_T_START,
        solution=_T,
        show=_shown,
        compare=_same,
        visible=[(STREAM,)],
        hidden=[([0.5, 1.0],), ([2, 2.5, 3, 3.5],), ([1.2, 1.3, 1.9, 2.0, 2.1],), ([0, 0.08, 0.16, 0.24],),
                ([3.0, 3.0, 3.0, 4.2],), (COURSE_STREAMS["long"]["times"],)],
        first=[_DOTS],
        picture=tpot_picture,
        mistakes=[
            Mistake("all-tokens", wrong=_T_ALL,
                    en="`{call}` gives {got}, and it should give {want}: that divides by the number of tokens. How many gaps lie between five tokens?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo deel je door het aantal tokens. Hoeveel tussenpozen liggen er tussen vijf tokens?"),
            Mistake("with-first", wrong=_T_WITH_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: that counts the wait for the first token as well. Where does the first gap begin?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo telt het wachten op het eerste token mee. Waar begint de eerste tussenpoos?"),
            Mistake("one-gap", wrong=_T_ONE_GAP,
                    en="`{call}` gives {got}, and it should give {want}: that is the first gap alone. Do all gaps take as long?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is alleen de eerste tussenpoos. Duren alle tussenpozen even lang?"),
            Mistake("total", wrong=_T_TOTAL,
                    en="`{call}` gives {got}, and it should give {want}: that is the time from the first token to the last. Over how many gaps is it spread?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de tijd van het eerste token tot het laatste. Over hoeveel tussenpozen is deze tijd verdeeld?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the TPOT: the time from the first token to the last, divided by the gaps between the tokens.",
                      "nl": "Vervang de `...` door de TPOT: de tijd van het eerste token tot het laatste, gedeeld door de tussenpozen tussen de tokens."},
            "arguments": {"en": "The check calls `{call}`, with one list, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(times)`?",
                          "nl": "De check roept `{call}` aan, met één lijst, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(times)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function divide the time from `times[0]` to `times[-1]` by the gaps between the tokens?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt je functie de tijd van `times[0]` tot `times[-1]` door de tussenpozen tussen de tokens?"},
            "almost": {"en": "Right for the five tokens. But `{call}` gives {got}, and it should give {want}. Does your function use `times`, and no fixed numbers?",
                       "nl": "Goed voor de vijf tokens. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `times`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its last line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. The first five tokens of the long prompt came about 82 ms apart; over all 40, the TPOT was 93 ms. In the picture: which stream has gaps of 0 ms?",
                        "nl": "Goed in alle {n} gevallen. De eerste vijf tokens van de lange prompt kwamen ongeveer 82 ms na elkaar; over alle 40 was de TPOT 93 ms. In het plaatje: welke stream heeft tussenpozen van 0 ms?"},
        },
    ),
    "queue": FunctionBox(
        name="queue",
        function="first_token_seconds",
        start=_Q_START,
        solution=_Q,
        show=_shown,
        compare=_same,
        visible=[(ARRIVALS, TTFT_ALONE, REQUEST_SECONDS)],
        hidden=[([0, 7, 14], 1, 6), ([0, 0, 0], 0.5, 2), ([3], 1, 6), ([0, 1, 10, 11], 2, 4), ([10, 12, 30], 1.5, 5)],
        first=[_DOTS],
        picture=queue_picture,
        mistakes=[
            Mistake("no-wait", wrong=_Q_NO_WAIT,
                    en="`{call}` gives {got}, and it should give {want}: that starts each request the moment it arrives, even while the server is still busy. When can the server start on the next request?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo begint elk verzoek zodra het binnenkomt, ook als de server nog bezig is. Wanneer kan de server aan het volgende verzoek beginnen?"),
            Mistake("free-only", wrong=_Q_FREE,
                    en="`{call}` gives {got}, and it should give {want}: that starts each request as soon as the server is free, even before the request arrives. Can the server start on a request that has not come in yet?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo begint elk verzoek zodra de server vrij is, ook als het verzoek nog niet binnen is. Kan de server beginnen aan een verzoek dat nog niet binnen is?"),
            Mistake("added", wrong=_Q_ADDED,
                    en="`{call}` gives {got}, and it should give {want}: that adds the moment of arriving to the moment the server is free. Which of the two moments decides when the request starts?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je het moment van binnenkomen op bij het moment waarop de server vrij is. Welk van de twee momenten bepaalt wanneer het verzoek begint?"),
            Mistake("earlier", wrong=_Q_MIN,
                    en="`{call}` gives {got}, and it should give {want}: that takes the earlier of the two moments. Can a request start before it has arrived, or before the server is free?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo neem je het vroegste van de twee momenten. Kan een verzoek beginnen voordat het binnen is, of voordat de server vrij is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the moment the server starts on request `i`: when the request arrives, or when the server is free, whichever comes later.",
                      "nl": "Vervang de `...` door het moment waarop de server aan verzoek `i` begint: als het verzoek binnenkomt, of als de server vrij is, wat het laatst komt."},
            "arguments": {"en": "The check calls `{call}`, with a list and two numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(arrivals, ttft_alone, request_seconds)`?",
                          "nl": "De check roept `{call}` aan, met een lijst en twee getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(arrivals, ttft_alone, request_seconds)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `start` wait both for `arrivals[i]` and for `free`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Wacht `start` zowel op `arrivals[i]` als op `free`?"},
            "almost": {"en": "Right for the ten requests. But `{call}` gives {got}, and it should give {want}. Does your function use its arguments, and give no fixed list?",
                       "nl": "Goed voor de tien verzoeken. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de argumenten, en geeft de functie geen vaste lijst?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return ttfts`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return ttfts`?"},
            "correct": {"en": "Right in all {n} cases. With a request every 5 seconds and 6 seconds of work for each, every request waits 1 second longer than the one before. In the picture: what happens with a request every 7 seconds?",
                        "nl": "Goed in alle {n} gevallen. Met elke 5 seconden een verzoek en 6 seconden werk per verzoek wacht elk verzoek 1 seconde langer dan het vorige verzoek. In het plaatje: wat gebeurt er met elke 7 seconden een verzoek?"},
        },
    ),
    "goodput": FunctionBox(
        name="goodput",
        function="goodput",
        start=_G_START,
        solution=_G,
        show=_shown,
        compare=_same,
        visible=[(LOG_TTFTS, LOG_TPOTS, TTFT_LIMIT, TPOT_LIMIT, LOG_SECONDS)],
        hidden=[([1, 2], [0.05, 0.05], 3, 0.1, 10), ([3, 3], [0.1, 0.2], 3, 0.1, 4), ([5], [0.05], 3, 0.1, 1),
                ([1, 4, 1], [0.2, 0.05, 0.05], 2, 0.1, 60), ([0.5, 0.6, 0.7, 0.8], [0.03, 0.03, 0.03, 0.03], 1, 0.05, 2),
                ([2, 2, 9], [0.3, 0.1, 0.1], 2.5, 0.15, 30)],
        first=[_DOTS],
        picture=goodput_picture,
        mistakes=[
            Mistake("ttft-only", wrong=_G_TTFT,
                    en="`{call}` gives {got}, and it should give {want}: that only looks at the TTFT. What about a request whose tokens come too slowly after the first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo kijk je alleen naar de TTFT. Wat doe je met een verzoek waarvan de tokens na het eerste te traag komen?"),
            Mistake("tpot-only", wrong=_G_TPOT,
                    en="`{call}` gives {got}, and it should give {want}: that only looks at the TPOT. What about a request whose first token comes too late?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo kijk je alleen naar de TPOT. Wat doe je met een verzoek waarvan het eerste token te laat komt?"),
            Mistake("either", wrong=_G_OR,
                    en="`{call}` gives {got}, and it should give {want}: that counts a request that keeps one of the two limits. Should a good request keep one limit, or both?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo telt een verzoek mee dat één van de twee grenzen haalt. Moet een goed verzoek één grens halen, of allebei?"),
            Mistake("strict", wrong=_G_STRICT,
                    en="`{call}` gives {got}, and it should give {want}: a request exactly at a limit does not count. Is a TTFT of exactly 3 seconds within a limit of 3 seconds?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo telt een verzoek precies op een grens niet mee. Valt een TTFT van precies 3 seconden binnen een grens van 3 seconden?"),
            Mistake("all", wrong=_G_ALL,
                    en="`{call}` gives {got}, and it should give {want}: that counts every request. Which requests stay within both limits?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je elk verzoek. Welke verzoeken blijven binnen allebei de grenzen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a good request: a TTFT of at most `ttft_limit`, and a TPOT of at most `tpot_limit`.",
                      "nl": "Vervang de `...` door de voorwaarde voor een goed verzoek: een TTFT van hoogstens `ttft_limit`, en een TPOT van hoogstens `tpot_limit`."},
            "arguments": {"en": "The check calls `{call}`, with two lists and three numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(ttfts, tpots, ttft_limit, tpot_limit, seconds)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten en drie getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(ttfts, tpots, ttft_limit, tpot_limit, seconds)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the `if` let a request through only when `ttfts[i]` is at most `ttft_limit` and its TPOT at most `tpot_limit`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Laat de `if` een verzoek alleen door als `ttfts[i]` hoogstens `ttft_limit` is en de TPOT hoogstens `tpot_limit`?"},
            "almost": {"en": "Right for the log of eight requests. But `{call}` gives {got}, and it should give {want}. Does your function use its arguments, and give no fixed number?",
                       "nl": "Goed voor het log van acht verzoeken. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de argumenten, en geeft de functie geen vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return good / seconds`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return good / seconds`?"},
            "correct": {"en": "Right in all {n} cases. 4 of the 8 requests stayed within both limits: a goodput of 0.2 requests per second. In the picture: when does the goodput fall while the throughput stays high?",
                        "nl": "Goed in alle {n} gevallen. 4 van de 8 verzoeken bleven binnen allebei de grenzen: een goodput van 0,2 verzoeken per seconde. In het plaatje: wanneer zakt de goodput terwijl de throughput hoog blijft?"},
        },
    ),
}

# The lesson is done when these are correct. "matters" is the choice question after the demo.
REQUIRED = ["tpot", "queue", "goodput", "matters"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("tpot", _T_START, "empty", None),
    ("tpot", "", "empty", None),
    ("tpot", _T, "correct", None),
    ("tpot", _tpot("(times[len(times) - 1] - times[0]) / (len(times) - 1)"), "correct", None),
    ("tpot", "def tpot(times):\n    total = 0\n    for k in range(1, len(times)):\n"
             "        total = total + times[k] - times[k - 1]\n    return total / (len(times) - 1)\n", "correct", None),
    ("tpot", _T_ALL, "wrong", "all-tokens"),
    ("tpot", _T_WITH_FIRST, "wrong", "with-first"),
    ("tpot", _T_ONE_GAP, "wrong", "one-gap"),
    ("tpot", _T_TOTAL, "wrong", "total"),
    ("tpot", _tpot(repr(tpot(STREAM))), "almost", None),
    ("tpot", _tpot("(times[-1] - times[0]) / (len(time) - 1)"), "error", None),
    ("tpot", _tpot("(times[-1] + times[0]) / (len(times) - 1)"), "wrong", None),
    ("tpot", _T.replace("def tpot(times):", "def tpot(times, tokens):"), "error", "arguments"),
    ("tpot", _T.replace("    return ", "    gap = "), "wrong", "no-return"),
    ("tpot", _T.replace("    return ", "    print(").replace("- 1)\n", "- 1))\n"), "wrong", "prints"),
    ("tpot", _T.replace("    return (", "    extra = ...\n    return ("), "wrong", "dots-left"),
    ("tpot", "x = 1\n", "wrong", "no-function"),
    ("queue", _Q_START, "empty", None),
    ("queue", "", "empty", None),
    ("queue", _Q, "correct", None),
    ("queue", _queue("max(free, arrivals[i])"), "correct", None),
    ("queue", _Q.replace("        start = max(arrivals[i], free)\n",
                         "        start = free\n        if arrivals[i] > free:\n            start = arrivals[i]\n"),
     "correct", None),
    ("queue", _Q_NO_WAIT, "wrong", "no-wait"),
    ("queue", _Q_FREE, "wrong", "free-only"),
    ("queue", _Q_ADDED, "wrong", "added"),
    ("queue", _Q_MIN, "wrong", "earlier"),
    ("queue", "def first_token_seconds(arrivals, ttft_alone, request_seconds):\n    return "
              + repr(first_token_seconds(ARRIVALS, TTFT_ALONE, REQUEST_SECONDS)) + "\n", "almost", None),
    ("queue", _queue("max(arrival[i], free)"), "error", None),
    ("queue", _queue("max(arrivals[i], free) + request_seconds"), "wrong", None),
    ("queue", _Q.replace("(arrivals, ttft_alone, request_seconds)", "(arrivals, ttft_alone)"), "error", "arguments"),
    ("queue", _Q.replace("    return ttfts\n", ""), "wrong", "no-return"),
    ("queue", _Q.replace("    return ttfts\n", "    print(ttfts)\n"), "wrong", "prints"),
    ("queue", _Q.replace("    return ttfts\n", "    extra = ...\n    return ttfts\n"), "wrong", "dots-left"),
    ("queue", "x = 1\n", "wrong", "no-function"),
    ("goodput", _G_START, "empty", None),
    ("goodput", "", "empty", None),
    ("goodput", _G, "correct", None),
    ("goodput", _good("tpots[i] <= tpot_limit and ttfts[i] <= ttft_limit"), "correct", None),
    ("goodput", _good("not (ttfts[i] > ttft_limit or tpots[i] > tpot_limit)"), "correct", None),
    ("goodput", _G_TTFT, "wrong", "ttft-only"),
    ("goodput", _G_TPOT, "wrong", "tpot-only"),
    ("goodput", _G_OR, "wrong", "either"),
    ("goodput", _G_STRICT, "wrong", "strict"),
    ("goodput", _G_ALL, "wrong", "all"),
    ("goodput", "def goodput(ttfts, tpots, ttft_limit, tpot_limit, seconds):\n    return "
                + repr(goodput(LOG_TTFTS, LOG_TPOTS, TTFT_LIMIT, TPOT_LIMIT, LOG_SECONDS)) + "\n", "almost", None),
    ("goodput", _good("ttfts[i] <= ttft_limit and tpot[i] <= tpot_limit"), "error", None),
    ("goodput", _good("ttfts[i] >= ttft_limit and tpots[i] >= tpot_limit"), "wrong", None),
    ("goodput", _G.replace("(ttfts, tpots, ttft_limit, tpot_limit, seconds)", "(ttfts, tpots, ttft_limit, tpot_limit)"),
     "error", "arguments"),
    ("goodput", _G.replace("    return good / seconds\n", ""), "wrong", "no-return"),
    ("goodput", _G.replace("    return good / seconds\n", "    print(good / seconds)\n"), "wrong", "prints"),
    ("goodput", _G.replace("    return good", "    extra = ...\n    return good"), "wrong", "dots-left"),
    ("goodput", "x = 1\n", "wrong", "no-function"),
]
