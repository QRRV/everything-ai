# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-prefill-decode: the seconds of an answer from the tokens of the prompt and of the answer
and the speeds of reading and writing, the share of the time that goes to writing for a list of requests, and the most
tokens per second one request can get when every step reads all the weights; the pictures of the learner's functions,
the picture of the idea, and the demo that times the prefill and the decode phase of Qwen3-0.6B on the learner's
computer.

The numbers. COURSE_DEMO is what demo() measured on the course's computer (4 threads, PyTorch 2.14, the chat model in 4
bytes per number on the CPU; the median of five runs, each in a fresh Python): reading the prompt of 518 tokens took
1.42 seconds, about 365 tokens per second, and writing 50 tokens took 4.30 seconds, about 12 tokens per second; per token,
writing took 31 times as long. Across the five runs, reading took 1.40 to 1.55 seconds and writing 4.21 to 4.85, and the
factor per token went from 30 to 36. READ and WRITE are those speeds, rounded. Qwen3-0.6B has 596,049,920 numbers (data/qwen3-0.6b-base.json, the
embedding counted once, as the output layer shares it): 2.38 GB in 4 bytes each. PyTorch read 1 GB of the course's RAM
in 24.6 ms with four threads (a sum, the median of seven): about 44 GB per second, COURSE_RAM. H100 is the 3.35 TB per
second of its HBM3, from sys-memory-hierarchy.

Facts: Anthropic's price page gives the same factor 5 between a token written and a token read for all its models, and
OpenAI's page 5 or 6, by model (both read on 29 November 2026). Every value a learner's code gives back is shown through
html.escape."""
import copy
import html
import math
import statistics
import time

from everything_ai import chat, check, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-prefill-decode"
LANGS = ("en", "nl")
DOWNLOADS = {"Qwen3-0.6B": chat.FILES}   # what the demo downloads, for the line under the header

READ = 360                     # tokens per second for reading the prompt, the demo on the course's computer, rounded
WRITE = 12                     # tokens per second for writing the answer
PARAMS = 596_049_920           # the numbers of Qwen3-0.6B
H100 = 3.35e12                 # bytes per second from the HBM3 of an H100
COURSE_RAM = 44e9              # bytes per second PyTorch reads from the RAM of the course's computer, with four threads
ANSWER_TOKENS = 50             # the tokens the demo writes
PROMPTS = [500, 2000, 100]     # exercise 2: three requests, the tokens of their prompts
ANSWERS = [50, 100, 300]       # and of their answers
PICTURE_SECONDS = 3            # what the learner's function gets for all calls of a picture together

# The requests of the picture of exercise 1: a key for the name, the tokens of the prompt and of the answer.
REQUESTS = [("question", 30, 200), ("summary", 2000, 100), ("report", 8000, 300), ("story", 500, 800)]
# The mixes of the picture of exercise 2: a key, the prompts and the answers.
MIXES = [("chat", [40, 60, 80], [150, 200, 120]), ("summaries", [3000, 5000, 2000], [100, 150, 80]),
         ("check", PROMPTS, ANSWERS), ("document", [20000], [200])]
# The memories of the picture of exercise 3: a key, the bytes per second, and the bytes per number of the weights.
MEMORIES = [("h100-2", H100, 2), ("h100-4", H100, 4), ("course-2", COURSE_RAM, 2), ("course-4", COURSE_RAM, 4)]

# What demo() measured on the course's computer: the tokens of the prompt, and the seconds of reading it and of writing
# ANSWER_TOKENS tokens; the median of five runs.
COURSE_DEMO = {"prompt": 518, "read": 1.42, "write": 4.30}

# The prompt of the demo: the start of tiny-shakespeare.txt, up to the end of the first scene's first exchange.
DEMO_ASK = "Tell in a few sentences what happens in this scene."
DEMO_END = "All:\nCome, come.\n"


# ======== the course's own answers ===========================================================================================

def answer_seconds(prompt_tokens, answer_tokens, read_per_second, write_per_second):
    return prompt_tokens / read_per_second + answer_tokens / write_per_second


def writing_share(prompts, answers, read_per_second, write_per_second):
    reading = 0
    writing = 0
    for i in range(len(prompts)):
        reading = reading + prompts[i] / read_per_second
        writing = writing + answers[i] / write_per_second
    return writing / (reading + writing)


def most_tokens_per_second(params, bytes_per_number, bandwidth):
    return bandwidth / (params * bytes_per_number)


def facts() -> dict:
    """The numbers the texts of the lesson use."""
    d = COURSE_DEMO
    return {
        "read_speed": d["prompt"] / d["read"],
        "write_speed": ANSWER_TOKENS / d["write"],
        "read_ms": d["read"] / d["prompt"] * 1000,
        "write_ms": d["write"] / ANSWER_TOKENS * 1000,
        "per_token": (d["write"] / ANSWER_TOKENS) / (d["read"] / d["prompt"]),
        "longer": d["write"] / d["read"],
        "summary": answer_seconds(2000, 100, READ, WRITE),
        "requests": {key: answer_seconds(p, a, READ, WRITE) for key, p, a in REQUESTS},
        "shares": {key: writing_share(p, a, READ, WRITE) for key, p, a in MIXES},
        "most": {key: most_tokens_per_second(PARAMS, b, bw) for key, bw, b in MEMORIES},
        "weights_4": PARAMS * 4,
        "weights_2": PARAMS * 2,
        "fastest_step_ms": PARAMS * 4 / COURSE_RAM * 1000,
        "even": READ / WRITE,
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
    "en": {"pre": "prefill: {n} tokens in one pass", "dec": "decode: {a} tokens, one step each", "once": "weights read once",
           "many": "weights read {a} times", "unit": "seconds on the course's computer",
           "alt": "Two rows on a line of seconds. The prefill reads the 518 tokens of the prompt in one pass of 1.42 seconds and reads the weights once. The decode phase then writes 50 tokens in 50 short steps of 86 ms each, 4.30 seconds in all, and reads the weights 50 times."},
    "nl": {"pre": "prefill: {n} tokens in één keer", "dec": "decode: {a} tokens, één stap per token",
           "once": "weights één keer gelezen", "many": "weights {a} keer gelezen", "unit": "seconden op de computer van de course",
           "alt": "Twee rijen op een lijn van seconden. De prefill leest de 518 tokens van de prompt in één keer, in 1,42 seconden, en leest de weights één keer. Daarna schrijft de decode-fase 50 tokens in 50 korte stappen van elk 86 ms, samen 4,30 seconden, en leest de weights 50 keer."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    d = COURSE_DEMO
    scale = 300 / 6                       # px for one second
    step = d["write"] / ANSWER_TOKENS * scale
    parts = []
    y1, y2 = 4, 40
    parts.append(_t(6, y1 + 9, w["pre"].format(n=d["prompt"]), 9.5, 600, "var(--ea-ink)"))
    parts.append(_t(324, y1 + 9, w["once"], 9, 600, "var(--ea-ink-2)", "end"))
    parts.append(_rect(6, y1 + 14, d["read"] * scale, 12, _INK_2, 1.5))
    parts.append(_t(6, y2 + 9, w["dec"].format(a=ANSWER_TOKENS), 9.5, 600, "var(--ea-ink)"))
    parts.append(_t(324, y2 + 9, w["many"].format(a=ANSWER_TOKENS), 9, 600, "var(--ea-ink-2)", "end"))
    x = 6 + d["read"] * scale
    for _ in range(ANSWER_TOKENS):
        parts.append(_rect(x, y2 + 14, step - 0.9, 12, _INK, 0.5))
        x += step
    bottom = y2 + 32
    for s in range(7):
        x = 6 + s * scale
        parts.append(_line(x, bottom - 3, x, bottom + 1, "var(--ea-line)", 0.8))
        parts.append(_t(x, bottom + 11, str(s), 9, 400, "var(--ea-ink-3)", "middle" if 0 < s < 6 else ("start" if s == 0 else "end")))
    parts.append(_t(6, bottom + 24, w["unit"], 9, 600, "var(--ea-ink-3)"))
    return _svg(bottom + 30, w["alt"], parts)


# ======== the pictures of the learner's functions ==========================================================================

YOURS_TEXT = {
    "en": {
        "seconds": {"title": "Your seconds for an answer",
                    "intro": "Your `answer_seconds` for four requests on the course's computer: reading at 360 tokens per second, writing at 12.",
                    "names": {"question": "a question", "summary": "a summary", "report": "a long report", "story": "a story"},
                    "row": "{name}: {p} in, {a} out",
                    "label": "{s} s",
                    "read": "reading the prompt", "write": "writing the answer",
                    "none": "Your `answer_seconds` gives no number for these requests yet.",
                    "right": "A story of 800 tokens takes 68 seconds, and a report of 8,000 tokens with 300 to write takes 47. On this computer, one written token takes as long as 30 read ones.",
                    "off": "For {name}, your function gives {got}, and it should be {want}.",
                    "unit": "seconds on the course's computer",
                    "alt": "Four bars of seconds by your answer_seconds, for a question, a summary, a long report and a story, each split into reading the prompt and writing the answer."},
        "share": {"title": "Your share of writing",
                  "intro": "Your `writing_share` for four sets of requests on the course's computer: the longer the dark part, the more of the time goes to writing.",
                  "names": {"chat": "a chat", "summaries": "three summaries", "check": "the check's requests", "document": "one long document"},
                  "row": "{name}: {p} in, {a} out",
                  "label": "{p}% writing",
                  "none": "Your `writing_share` gives no number for these requests yet.",
                  "right": "In a chat, almost all the time goes to writing. Reading takes as long as writing only when the prompt is 30 times as long as the answer: three summaries of 10,000 tokens with 330 to write spend half the time writing, and one document of 20,000 tokens with 200 to write less than a quarter.",
                  "off": "For {name}, your function gives {got}, and it should be {want}.",
                  "unit": "share of the time spent writing",
                  "alt": "Four bars of the share of the time spent writing by your writing_share, for a chat, three summaries, the three requests of the check and one long document."},
        "most": {"title": "Your most tokens per second",
                 "intro": "Your `most_tokens_per_second` for Qwen3-0.6B, with its 596,049,920 numbers, in two memories and two sizes of a number. Each tick to the right is 10 times as many.",
                 "names": {"h100-2": "H100, 2 bytes per number", "h100-4": "H100, 4 bytes per number",
                           "course-2": "course's computer, 2 bytes per number", "course-4": "course's computer, 4 bytes per number"},
                 "label": "{t} tokens/s",
                 "none": "Your `most_tokens_per_second` gives no number for these memories yet.",
                 "right": "One request at a time, Qwen3-0.6B can write at most 2,810 tokens per second on an H100 in 2 bytes per number, and at most 18.5 on the course's computer in 4 bytes per number. The demo there wrote about 12.",
                 "off": "For {name}, your function gives {got}, and it should be {want}.",
                 "unit": "most tokens per second for one request",
                 "alt": "Four bars on a scale of powers of 10, the most tokens per second by your most_tokens_per_second for Qwen3-0.6B: on an H100 and on the course's computer, with 2 and with 4 bytes per number."},
    },
    "nl": {
        "seconds": {"title": "Jouw seconden voor een antwoord",
                    "intro": "Je `answer_seconds` voor vier verzoeken op de computer van de course: lezen met 360 tokens per seconde, schrijven met 12.",
                    "names": {"question": "een vraag", "summary": "een samenvatting", "report": "een lang rapport", "story": "een verhaal"},
                    "row": "{name}: {p} in, {a} uit",
                    "label": "{s} s",
                    "read": "de prompt lezen", "write": "het antwoord schrijven",
                    "none": "Je `answer_seconds` geeft nog geen getal voor deze verzoeken.",
                    "right": "Een verhaal van 800 tokens duurt 68 seconden, en een rapport van 8.000 tokens met 300 om te schrijven duurt 47. Op deze computer duurt één geschreven token even lang als 30 gelezen tokens.",
                    "off": "Voor {name} geeft je functie {got}, en het moet {want} zijn.",
                    "unit": "seconden op de computer van de course",
                    "alt": "Vier balken met seconden volgens je answer_seconds, voor een vraag, een samenvatting, een lang rapport en een verhaal, elk verdeeld in de prompt lezen en het antwoord schrijven."},
        "share": {"title": "Jouw deel voor schrijven",
                  "intro": "Je `writing_share` voor vier groepen verzoeken op de computer van de course: hoe langer het donkere deel, hoe meer tijd naar schrijven gaat.",
                  "names": {"chat": "een chat", "summaries": "drie samenvattingen", "check": "de verzoeken van de check", "document": "één lang document"},
                  "row": "{name}: {p} in, {a} uit",
                  "label": "{p}% schrijven",
                  "none": "Je `writing_share` geeft nog geen getal voor deze verzoeken.",
                  "right": "In een chat gaat bijna alle tijd naar schrijven. Lezen duurt pas even lang als schrijven bij een prompt van 30 keer de lengte van het antwoord: drie samenvattingen van 10.000 tokens met 330 om te schrijven besteden de helft van de tijd aan schrijven, en één document van 20.000 tokens met 200 om te schrijven minder dan een kwart.",
                  "off": "Voor {name} geeft je functie {got}, en het moet {want} zijn.",
                  "unit": "deel van de tijd voor schrijven",
                  "alt": "Vier balken met het deel van de tijd voor schrijven volgens je writing_share, voor een chat, drie samenvattingen, de drie verzoeken van de check en één lang document."},
        "most": {"title": "Jouw hoogste aantal tokens per seconde",
                 "intro": "Je `most_tokens_per_second` voor Qwen3-0.6B, met de 596.049.920 getallen van het model, in twee geheugens en twee groottes van een getal. Elk streepje naar rechts is 10 keer zoveel.",
                 "names": {"h100-2": "H100, 2 bytes per getal", "h100-4": "H100, 4 bytes per getal",
                           "course-2": "computer van de course, 2 bytes per getal", "course-4": "computer van de course, 4 bytes per getal"},
                 "label": "{t} tokens/s",
                 "none": "Je `most_tokens_per_second` geeft nog geen getal voor deze geheugens.",
                 "right": "Met één verzoek tegelijk schrijft Qwen3-0.6B hoogstens 2.810 tokens per seconde op een H100 met 2 bytes per getal, en hoogstens 18,5 op de computer van de course met 4 bytes per getal. De demo schreef daar ongeveer 12.",
                 "off": "Voor {name} geeft je functie {got}, en het moet {want} zijn.",
                 "unit": "hoogste aantal tokens per seconde voor één verzoek",
                 "alt": "Vier balken op een schaal van machten van 10, het hoogste aantal tokens per seconde volgens je most_tokens_per_second voor Qwen3-0.6B: op een H100 en op de computer van de course, met 2 en met 4 bytes per getal."},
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


def _legend(parts: list, items: list, y: float = 3) -> None:
    x = 6
    for text_, style in items:
        parts += [_square(x, y, style), _t(x + 12, y + 7.5, text_, 9.5, 400, "var(--ea-ink-2)")]
        x += 12 + 5.2 * len(text_) + 16


def seconds_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["seconds"]
    values, raw = _values(_fn(seen), [(p, a, READ, WRITE) for _, p, a in REQUESTS])
    if values is None:
        return _none(w)
    wants = [answer_seconds(p, a, READ, WRITE) for _, p, a in REQUESTS]
    most = max(wants)
    scale, top_, row = 270 / most, 20, 34
    parts, said = [], w["right"]
    _legend(parts, [(w["read"], _INK_2), (w["write"], _INK)])
    for k, ((key, p, a), v, r, want) in enumerate(zip(REQUESTS, values, raw, wants)):
        y = top_ + k * row
        off = not _close(v, want)
        name = w["names"][key]
        parts.append(_t(6, y + 11, w["row"].format(name=name, p=whole(p, lang), a=whole(a, lang)), 9.5, 600, "var(--ea-ink)"))
        label = w["label"].format(s=_small(v, lang, 1)) if abs(v) < 1e9 else _code_number(r)
        parts.append(_t(324, y + 11, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "end"))
        if off:
            width = max(min(v, 1.15 * most) * scale, 1.5) if v > 0 else 1.5
            parts.append(_rect(6, y + 15, width, 10, _OFF, 1.5))
            if said == w["right"]:
                said = w["off"].format(name=name, got=_shown(r), want=_shown(want))
        else:
            reading = p / READ * scale
            parts.append(_rect(6, y + 15, max(reading, 1), 10, _INK_2, 1.5))
            parts.append(_rect(6 + max(reading, 1), y + 15, max(a / WRITE * scale, 1), 10, _INK, 1.5))
    bottom = top_ + len(REQUESTS) * row
    parts.append(_t(6, bottom + 6, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = _note(w["intro"]) + _svg(bottom + 12, w["alt"], parts) + _closing(w, said)
    return yours.figure(w["title"], body, alt=w["title"])


def share_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["share"]
    values, raw = _values(_fn(seen), [(p, a, READ, WRITE) for _, p, a in MIXES])
    if values is None:
        return _none(w)
    top_, row = 4, 34
    parts, said = [], w["right"]
    for k, ((key, p, a), v, r) in enumerate(zip(MIXES, values, raw)):
        y = top_ + k * row
        want = writing_share(p, a, READ, WRITE)
        off = not _close(v, want)
        name = w["names"][key]
        parts.append(_t(6, y + 11, w["row"].format(name=name, p=whole(sum(p), lang), a=whole(sum(a), lang)), 9.5, 600,
                        "var(--ea-ink)"))
        label = w["label"].format(p=whole(100 * v, lang)) if 0 <= v <= 1 else _code_number(r)
        parts.append(_t(324, y + 11, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "end"))
        parts.append(_rect(6, y + 15, 280, 10, _LIGHT, 1.5))
        part = min(max(v, 0), 1) * 280
        if part > 0:
            parts.append(_rect(6, y + 15, part, 10, _OFF if off else _INK_2, 1.5))
        elif off:
            parts.append(_rect(6, y + 15, 1.5, 10, _OFF, 1.5))
        if off and said == w["right"]:
            said = w["off"].format(name=name, got=_shown(r), want=_shown(want))
    bottom = top_ + len(MIXES) * row
    parts.append(_t(6, bottom + 6, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = _note(w["intro"]) + _svg(bottom + 12, w["alt"], parts) + _closing(w, said)
    return yours.figure(w["title"], body, alt=w["title"])


_TOP_POWER = 4.3   # the scale of the picture of exercise 3 runs from 1 to 10 to this power


def _power_x(v: float) -> float:
    """Where v ends on the scale of powers of 10: 1 at the start, 10,000 near the end."""
    return 6 + 280 * min(max(math.log10(v), 0), _TOP_POWER) / _TOP_POWER if v > 0 else 6


def _speed_label(v: float, lang: str) -> str:
    return number(v, lang, 1) if abs(v) < 100 else whole(v, lang)


def most_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["most"]
    values, raw = _values(_fn(seen), [(PARAMS, b, bw) for _, bw, b in MEMORIES])
    if values is None:
        return _none(w)
    top_, row = 4, 34
    parts, said = [], w["right"]
    for k, ((key, bw, b), v, r) in enumerate(zip(MEMORIES, values, raw)):
        y = top_ + k * row
        want = most_tokens_per_second(PARAMS, b, bw)
        off = not _close(v, want)
        name = w["names"][key]
        parts.append(_t(6, y + 11, name, 9.5, 600, "var(--ea-ink)"))
        label = w["label"].format(t=_speed_label(v, lang)) if 0.05 <= v < 1e9 else _code_number(r)
        parts.append(_t(324, y + 11, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "end"))
        parts.append(_rect(6, y + 15, max(_power_x(v) - 6, 1.5), 10, _OFF if off else _INK_2, 1.5))
        if off and said == w["right"]:
            said = w["off"].format(name=name, got=_shown(r), want=_shown(want))
    bottom = top_ + len(MEMORIES) * row
    for power in range(5):
        x = _power_x(10 ** power)
        parts.append(_line(x, bottom - 4, x, bottom, "var(--ea-line)", 0.8))
        parts.append(_t(x, bottom + 10, whole(10 ** power, lang), 9, 400, "var(--ea-ink-3)", "start" if power == 0 else "middle"))
    parts.append(_t(6, bottom + 23, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = _note(w["intro"]) + _svg(bottom + 29, w["alt"], parts) + _closing(w, said)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: the prefill and the decode phase of Qwen3-0.6B ============================================================

def demo_prompt() -> str:
    """The prompt of the demo, in the chat template of Qwen3: the question, and the start of tiny-shakespeare.txt."""
    from everything_ai import chat
    text = (paths.ROOT / "data" / "tiny-shakespeare.txt").read_text(encoding="utf-8")
    scene = text[: text.index(DEMO_END) + len(DEMO_END)].strip()
    return chat.prompt([{"role": "user", "content": DEMO_ASK + "\n\n" + scene}])


def demo(model=None, ids=None, enc=None, answer_tokens: int = ANSWER_TOKENS) -> dict:
    """Time the prefill of the prompt and `answer_tokens` steps of the decode phase, each taking the most likely token:
    {"prompt": tokens of the prompt, "read": seconds of the prefill, "write": seconds of all steps, "steps": the seconds
    of each step, "text": what the model wrote}. Without `model`, the chat model of the course and the demo's prompt;
    one token goes through first, unmeasured, so that PyTorch's first-time work does not count."""
    import torch
    if model is None:
        from everything_ai import chat
        c = chat.loaded()
        model, enc, ids = c.model, c.enc, c.tokens(demo_prompt())
    with torch.no_grad():
        model(torch.tensor([ids[:1]]), [{} for _ in model.blocks], last=True)   # to warm up
        caches = [{} for _ in model.blocks]
        start = time.perf_counter()
        logits = model(torch.tensor([ids]), caches, last=True)[0, -1]
        read = time.perf_counter() - start
        out, steps = [], []
        token = int(logits.argmax())
        for _ in range(answer_tokens):
            out.append(token)
            start = time.perf_counter()
            logits = model(torch.tensor([[token]]), caches)[0, -1]
            steps.append(time.perf_counter() - start)
            token = int(logits.argmax())
    return {"prompt": len(ids), "read": read, "write": sum(steps), "steps": steps,
            "text": enc.decode(out) if enc is not None else None}


def downloaded() -> bool:
    """Whether the chat model of the course is on this computer."""
    from everything_ai import chat
    return chat.downloaded()


def download_or_stop(button, texts: dict) -> None:
    """Stop the cell until the chat model is downloaded; the button downloads it (everything_ai.chat)."""
    from everything_ai import chat
    chat.download_or_stop(button, texts)


def demo_or_problem():
    """demo(), or "memory" when the memory of the computer is full."""
    from everything_ai import chat
    try:
        return demo()
    except Exception as e:   # noqa: BLE001   only a full memory is told apart
        if chat.memory_full(e):
            return "memory"
        raise


DEMO_TEXT = {
    "en": {"read": "reading the prompt: {n} tokens", "write": "writing the answer: {a} tokens",
           "label": "{s} s, {ms} ms per token", "unit": "seconds on your computer",
           "said": "On your computer, reading the {n} tokens of the prompt took {read} seconds, {read_ms} ms per token, and writing {a} tokens took {write} seconds, {write_ms} ms per token: a written token took {ratio} times as long as a read one.",
           "title": "What Qwen3 wrote", "note": "The {a} tokens of the decode phase, each the most likely token at its step.",
           "memory": "The memory of your computer is full. Close other programs, and press the button again.",
           "alt": "Two bars of seconds measured on your computer: reading the prompt in the prefill, and writing the answer in the decode phase, each with its milliseconds per token."},
    "nl": {"read": "de prompt lezen: {n} tokens", "write": "het antwoord schrijven: {a} tokens",
           "label": "{s} s, {ms} ms per token", "unit": "seconden op jouw computer",
           "said": "Op jouw computer duurde het lezen van de {n} tokens van de prompt {read} seconden, {read_ms} ms per token, en het schrijven van {a} tokens {write} seconden, {write_ms} ms per token: een geschreven token duurde {ratio} keer zo lang als een gelezen token.",
           "title": "Wat Qwen3 schreef", "note": "De {a} tokens van de decode-fase: bij elke stap het waarschijnlijkste token.",
           "memory": "Het geheugen van je computer is vol. Sluit andere programma's, en druk opnieuw op de knop.",
           "alt": "Twee balken met seconden, gemeten op jouw computer: de prompt lezen in de prefill, en het antwoord schrijven in de decode-fase, elk met de milliseconden per token."},
}


def demo_picture(measured: dict, lang: str) -> str:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    a = len(measured.get("steps", [])) or ANSWER_TOKENS
    rows = [(w["read"].format(n=whole(measured["prompt"], lang)), measured["read"], measured["prompt"], _INK_2),
            (w["write"].format(a=whole(a, lang)), measured["write"], a, _INK)]
    most = max(measured["read"], measured["write"])
    scale, top_, row = 270 / most, 4, 34
    parts = []
    for k, (name, seconds, tokens, style) in enumerate(rows):
        y = top_ + k * row
        parts.append(_t(6, y + 11, name, 9.5, 600, "var(--ea-ink)"))
        label = w["label"].format(s=number(seconds, lang, 2), ms=number(seconds / tokens * 1000, lang, 1))
        parts.append(_t(324, y + 11, label, 9, 600, "var(--ea-ink-2)", "end"))
        parts.append(_rect(6, y + 15, max(seconds * scale, 1.5), 10, style, 1.5))
    bottom = top_ + len(rows) * row
    parts.append(_t(6, bottom + 6, w["unit"], 9, 600, "var(--ea-ink-3)"))
    return _svg(bottom + 12, w["alt"], parts)


def demo_say(measured: dict, lang: str) -> str:
    lang = _lang(lang)
    a = len(measured.get("steps", [])) or ANSWER_TOKENS
    read_ms = measured["read"] / measured["prompt"] * 1000
    write_ms = measured["write"] / a * 1000
    return DEMO_TEXT[lang]["said"].format(n=whole(measured["prompt"], lang), read=number(measured["read"], lang, 2),
                                          read_ms=number(read_ms, lang, 1), a=whole(a, lang),
                                          write=number(measured["write"], lang, 2), write_ms=number(write_ms, lang, 1),
                                          ratio=whole(write_ms / read_ms, lang))


def demo_answer(measured: dict, lang: str) -> str:
    """What the model wrote in the demo, framed as the course frames a model's answer; empty without a text."""
    from everything_ai import chat
    lang = _lang(lang)
    if not measured.get("text"):
        return ""
    w = DEMO_TEXT[lang]
    return chat.answer_picture(measured["text"], w["note"].format(a=len(measured["steps"])), w["title"])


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




def _seconds(line: str) -> str:
    return ("def answer_seconds(prompt_tokens, answer_tokens, read_per_second, write_per_second):\n"
            f"    return {line}\n")


_S_START = _seconds("...")
_S = _seconds("prompt_tokens / read_per_second + answer_tokens / write_per_second")
_S_READ = _seconds("prompt_tokens / read_per_second")
_S_WRITE = _seconds("answer_tokens / write_per_second")
_S_SWAPPED = _seconds("prompt_tokens / write_per_second + answer_tokens / read_per_second")
_S_ONE_SPEED = _seconds("(prompt_tokens + answer_tokens) / read_per_second")


def _share(line: str) -> str:
    return ("def writing_share(prompts, answers, read_per_second, write_per_second):\n"
            "    reading = 0\n"
            "    writing = 0\n"
            "    for i in range(len(prompts)):\n"
            "        reading = reading + prompts[i] / read_per_second\n"
            f"        writing = {line}\n"
            "    return writing / (reading + writing)\n")


_W_START = _share("...")
_W = _share("writing + answers[i] / write_per_second")
_W_LAST = _share("answers[i] / write_per_second")
_W_READ_SPEED = _share("writing + answers[i] / read_per_second")
_W_PROMPTS = _share("writing + prompts[i] / write_per_second")


class _Written(float):
    """A large number shown in a call the way the lesson writes it: 3.35e12, not 3350000000000.0."""

    def __repr__(self):
        mantissa, _, power = f"{float(self):g}".partition("e")
        return mantissa + "e" + str(int(power)) if power else mantissa


def _most(line: str) -> str:
    return ("def most_tokens_per_second(params, bytes_per_number, bandwidth):\n"
            "    # every step of the decode phase reads all the weights once\n"
            f"    return {line}\n")


_M_START = _most("...")
_M = _most("bandwidth / (params * bytes_per_number)")
_M_SECONDS = _most("params * bytes_per_number / bandwidth")
_M_NO_BYTES = _most("bandwidth / params")
_M_BITS = _most("bandwidth / (params * bytes_per_number * 8)")

EXERCISES = {
    "seconds": FunctionBox(
        name="seconds",
        function="answer_seconds",
        start=_S_START,
        solution=_S,
        show=_show_number,
        compare=_same_number,
        visible=[(2000, 100, READ, WRITE)],
        hidden=[(518, 50, 390, 11), (0, 100, 390, 11), (1000, 0, 500, 10), (10, 10, 100, 1), (30, 200, 400, 20),
                (7, 3, 2.5, 0.5)],
        first=[_DOTS],
        picture=seconds_picture,
        mistakes=[
            Mistake("read-only", wrong=_S_READ,
                    en="`{call}` gives {got}, and it should give {want}: that is only the reading of the prompt. How long does writing the answer take?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is alleen het lezen van de prompt. Hoe lang duurt het schrijven van het antwoord?"),
            Mistake("write-only", wrong=_S_WRITE,
                    en="`{call}` gives {got}, and it should give {want}: that is only the writing of the answer. How long does reading the prompt take before it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is alleen het schrijven van het antwoord. Hoe lang duurt eerst het lezen van de prompt?"),
            Mistake("swapped", wrong=_S_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: that reads the prompt at the speed of writing, and writes at the speed of reading. Which speed belongs to which tokens?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo lees je de prompt met de snelheid van schrijven, en schrijf je met de snelheid van lezen. Welke snelheid hoort bij welke tokens?"),
            Mistake("one-speed", wrong=_S_ONE_SPEED,
                    en="`{call}` gives {got}, and it should give {want}: that reads and writes all tokens at the speed of reading. How fast does the model write?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo lees en schrijf je alle tokens met de snelheid van lezen. Hoe snel schrijft het model?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the seconds of the whole answer: the tokens of the prompt divided by the speed of reading, plus the tokens of the answer divided by the speed of writing.",
                      "nl": "Vervang de `...` door de seconden van het hele antwoord: de tokens van de prompt gedeeld door de snelheid van lezen, plus de tokens van het antwoord gedeeld door de snelheid van schrijven."},
            "arguments": {"en": "The check calls `{call}`, with four numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(prompt_tokens, answer_tokens, read_per_second, write_per_second)`?",
                          "nl": "De check roept `{call}` aan, met vier getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(prompt_tokens, answer_tokens, read_per_second, write_per_second)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function add the seconds of reading, `prompt_tokens` at `read_per_second`, to the seconds of writing?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt je functie de seconden van het lezen (`prompt_tokens` met `read_per_second`) op bij de seconden van het schrijven?"},
            "almost": {"en": "Right for the summary. But `{call}` gives {got}, and it should give {want}. Does your function use its four arguments, and no fixed numbers?",
                       "nl": "Goed voor de samenvatting. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de vier argumenten, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. On the course's computer, a summary of 2,000 tokens with 100 to write takes 13.89 seconds. In the picture: which request takes longest?",
                        "nl": "Goed in alle {n} gevallen. Op de computer van de course duurt een samenvatting van 2.000 tokens met 100 om te schrijven 13,89 seconden. In het plaatje: welk verzoek duurt het langst?"},
        },
    ),
    "share": FunctionBox(
        name="share",
        function="writing_share",
        start=_W_START,
        solution=_W,
        show=_show_number,
        compare=_same_number,
        visible=[(PROMPTS, ANSWERS, READ, WRITE)],
        hidden=[([518], [50], 390, 11), ([100, 100], [10, 10], 100, 10), ([1000], [0], 500, 10), ([0, 0], [5, 5], 100, 10),
                ([20000], [200], 390, 11), ([10, 400, 30], [300, 20, 1], 50, 5)],
        first=[_DOTS],
        picture=share_picture,
        mistakes=[
            Mistake("last-only", wrong=_W_LAST,
                    en="`{call}` gives {got}, and it should give {want}: then `writing` keeps only the last request. How does `reading` add each request to what it had?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dan onthoudt `writing` alleen het laatste verzoek. Hoe telt `reading` elk verzoek op bij wat er al stond?"),
            Mistake("read-speed", wrong=_W_READ_SPEED,
                    en="`{call}` gives {got}, and it should give {want}: that writes at the speed of reading. Which speed belongs to the answers?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo schrijf je met de snelheid van lezen. Welke snelheid hoort bij de antwoorden?"),
            Mistake("prompts", wrong=_W_PROMPTS,
                    en="`{call}` gives {got}, and it should give {want}: that writes the tokens of the prompts. Which tokens does the model write?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo schrijf je de tokens van de prompts. Welke tokens schrijft het model?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with `writing` plus the seconds of writing the answer of request `i`, as the line above adds the reading.",
                      "nl": "Vervang de `...` door `writing` plus de seconden voor het schrijven van het antwoord van verzoek `i`, zoals de regel erboven het lezen optelt."},
            "arguments": {"en": "The check calls `{call}`, with two lists and two numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(prompts, answers, read_per_second, write_per_second)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten en twee getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(prompts, answers, read_per_second, write_per_second)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `writing` grow in each round of the loop by the tokens of answer `i` divided by `write_per_second`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit `writing` in elke ronde van de loop met de tokens van antwoord `i` gedeeld door `write_per_second`?"},
            "almost": {"en": "Right for the three requests. But `{call}` gives {got}, and it should give {want}. Does your function use its arguments, and give no fixed number?",
                       "nl": "Goed voor de drie verzoeken. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de argumenten, en geeft de functie geen vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return writing / (reading + writing)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return writing / (reading + writing)`?"},
            "correct": {"en": "Right in all {n} cases. The three requests read 2,600 tokens and write 450, and 0.84 of the time goes to writing. In the picture: when does reading take most of the time?",
                        "nl": "Goed in alle {n} gevallen. De drie verzoeken lezen 2.600 tokens en schrijven er 450, en 0,84 van de tijd gaat naar schrijven. In het plaatje: wanneer kost lezen de meeste tijd?"},
        },
    ),
    "most": FunctionBox(
        name="most",
        function="most_tokens_per_second",
        start=_M_START,
        solution=_M,
        show=_show_number,
        compare=_same_number,
        visible=[(PARAMS, 2, _Written(H100))],
        hidden=[(PARAMS, 4, _Written(COURSE_RAM)), (_Written(1e9), 2, _Written(1e12)), (100, 1, 1000),
                (_Written(7e9), 2, _Written(3.35e12)), (1000, 4, 1), (_Written(8e9), 1, _Written(8e9))],
        first=[_DOTS],
        picture=most_picture,
        mistakes=[
            Mistake("seconds", wrong=_M_SECONDS,
                    en="`{call}` gives {got}, and it should give {want}: that is the seconds of one step, reading all the weights. How many such steps fit in one second?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de seconden van één stap die alle weights leest. Hoeveel van zulke stappen passen in één seconde?"),
            Mistake("no-bytes", wrong=_M_NO_BYTES,
                    en="`{call}` gives {got}, and it should give {want}: that counts each number as one byte. How many bytes do the weights take?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo telt elk getal als één byte. Hoeveel bytes nemen de weights in?"),
            Mistake("bits", wrong=_M_BITS,
                    en="`{call}` gives {got}, and it should give {want}: that counts bits, and `bandwidth` is in bytes per second. Do you need the 8?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je bits, en `bandwidth` staat in bytes per seconde. Heb je de 8 nodig?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the most tokens per second: the bytes per second of the memory, divided by the bytes of all the weights.",
                      "nl": "Vervang de `...` door het hoogste aantal tokens per seconde: de bytes per seconde van het geheugen, gedeeld door de bytes van alle weights."},
            "arguments": {"en": "The check calls `{call}`, with three numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(params, bytes_per_number, bandwidth)`?",
                          "nl": "De check roept `{call}` aan, met drie getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(params, bytes_per_number, bandwidth)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function divide `bandwidth` by the bytes of the weights, `params` numbers of `bytes_per_number` bytes each?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt je functie `bandwidth` door de bytes van de weights (`params` getallen van elk `bytes_per_number` bytes)?"},
            "almost": {"en": "Right for the H100. But `{call}` gives {got}, and it should give {want}. Does your function use its three arguments, and no fixed numbers?",
                       "nl": "Goed voor de H100. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de drie argumenten, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. On an H100, Qwen3-0.6B in 2 bytes per number can write at most about 2,810 tokens per second for one request. In the picture: how many on the course's computer?",
                        "nl": "Goed in alle {n} gevallen. Op een H100 schrijft Qwen3-0.6B met 2 bytes per getal hoogstens ongeveer 2.810 tokens per seconde voor één verzoek. In het plaatje: hoeveel op de computer van de course?"},
        },
    ),
}

# The lesson is done when these are correct. "prices" is the choice question after the demo.
REQUIRED = ["seconds", "share", "most", "prices"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("seconds", _S_START, "empty", None),
    ("seconds", "", "empty", None),
    ("seconds", _S, "correct", None),
    ("seconds", _seconds("answer_tokens / write_per_second + prompt_tokens / read_per_second"), "correct", None),
    ("seconds", "def answer_seconds(prompt_tokens, answer_tokens, read_per_second, write_per_second):\n"
                "    reading = prompt_tokens / read_per_second\n    writing = answer_tokens / write_per_second\n"
                "    return reading + writing\n", "correct", None),
    ("seconds", _S_READ, "wrong", "read-only"),
    ("seconds", _S_WRITE, "wrong", "write-only"),
    ("seconds", _S_SWAPPED, "wrong", "swapped"),
    ("seconds", _S_ONE_SPEED, "wrong", "one-speed"),
    ("seconds", _seconds(repr(answer_seconds(2000, 100, READ, WRITE))), "almost", None),
    ("seconds", _seconds("prompt_tokens / read_per_second + answer_tokens / write_per_secnd"), "error", None),
    ("seconds", _seconds("prompt_tokens * read_per_second + answer_tokens * write_per_second"), "wrong", None),
    ("seconds", _S.replace("(prompt_tokens, answer_tokens, read_per_second, write_per_second)",
                           "(prompt_tokens, answer_tokens, read_per_second)"), "error", "arguments"),
    ("seconds", _S.replace("    return ", "    seconds = "), "wrong", "no-return"),
    ("seconds", _S.replace("    return ", "    print(").replace("write_per_second\n", "write_per_second)\n"), "wrong", "prints"),
    ("seconds", _S.replace("    return prompt", "    extra = ...\n    return prompt"), "wrong", "dots-left"),
    ("seconds", "x = 1\n", "wrong", "no-function"),
    ("share", _W_START, "empty", None),
    ("share", "", "empty", None),
    ("share", _W, "correct", None),
    ("share", _share("answers[i] / write_per_second + writing"), "correct", None),
    ("share", "def writing_share(prompts, answers, read_per_second, write_per_second):\n"
              "    reading = sum(prompts) / read_per_second\n    writing = sum(answers) / write_per_second\n"
              "    return writing / (reading + writing)\n", "correct", None),
    ("share", _W_LAST, "wrong", "last-only"),
    ("share", _W_READ_SPEED, "wrong", "read-speed"),
    ("share", _W_PROMPTS, "wrong", "prompts"),
    ("share", "def writing_share(prompts, answers, read_per_second, write_per_second):\n    return "
              + repr(writing_share(PROMPTS, ANSWERS, READ, WRITE)) + "\n", "almost", None),
    ("share", _share("writing + answer[i] / write_per_second"), "error", None),
    ("share", _share("writing - answers[i] / write_per_second"), "wrong", None),
    ("share", _W.replace("(prompts, answers, read_per_second, write_per_second)", "(prompts, answers, read_per_second)"),
     "error", "arguments"),
    ("share", _W.replace("    return writing / (reading + writing)\n", ""), "wrong", "no-return"),
    ("share", _W.replace("    return writing / (reading + writing)\n", "    print(writing / (reading + writing))\n"),
     "wrong", "prints"),
    ("share", _W.replace("    return writing", "    extra = ...\n    return writing"), "wrong", "dots-left"),
    ("share", "x = 1\n", "wrong", "no-function"),
    ("most", _M_START, "empty", None),
    ("most", "", "empty", None),
    ("most", _M, "correct", None),
    ("most", _most("bandwidth / params / bytes_per_number"), "correct", None),
    ("most", "def most_tokens_per_second(params, bytes_per_number, bandwidth):\n    weight_bytes = params * bytes_per_number\n"
             "    seconds = weight_bytes / bandwidth\n    return 1 / seconds\n", "correct", None),
    ("most", _M_SECONDS, "wrong", "seconds"),
    ("most", _M_NO_BYTES, "wrong", "no-bytes"),
    ("most", _M_BITS, "wrong", "bits"),
    ("most", _most(repr(most_tokens_per_second(PARAMS, 2, H100))), "almost", None),
    ("most", _most("bandwidth / (params * bytes_per_numbr)"), "error", None),
    ("most", _most("bandwidth * params * bytes_per_number"), "wrong", None),
    ("most", _M.replace("(params, bytes_per_number, bandwidth)", "(params, bandwidth)"), "error", "arguments"),
    ("most", _M.replace("    return ", "    most = "), "wrong", "no-return"),
    ("most", _M.replace("    return ", "    print(").replace("bytes_per_number)\n", "bytes_per_number))\n"), "wrong", "prints"),
    ("most", _M.replace("    return band", "    extra = ...\n    return band"), "wrong", "dots-left"),
    ("most", "x = 1\n", "wrong", "no-function"),
]
