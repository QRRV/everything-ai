# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson num-integers-floats: how many values an integer of a given number of bits holds, the gap
between a float and the next one, how far storing a number as a float32 moves it, the pictures of the learner's
functions, and the demo that shows the 32 bits of a float32.

The formats are those of IEEE 754 (1985, revised 2008 and 2019): float32 has 1 sign bit, 8 exponent bits and
23 mantissa bits, float64 1, 11 and 52. NumPy's integers int8 to int64 use two's complement, which holds -2 ** (n - 1)
to 2 ** (n - 1) - 1. The 4K picture is 3,840 by 2,160 pixels; the UN counted 8 billion people on Earth in November 2022.

Every value a learner's code gives back is shown through html.escape."""
import html
import math
import re
import struct

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "num-integers-floats"
LANGS = ("en", "nl")

# ======== the numbers ========================================================================================================

INT_BITS = [8, 16, 32, 64]                    # NumPy's int8, int16, int32 and int64
MANTISSA = {"float32": 23, "float64": 52}     # the mantissa bits of NumPy's two float types
EXPONENT = {"float32": 8, "float64": 11}      # the exponent bits
PIXELS_4K = 3840 * 2160                       # 8,294,400
PEOPLE = 8_000_000_000                        # people on Earth, November 2022
SEED = 2026                                   # the numbers of the picture of float32_errors


def int_range(bits):
    highest = 2 ** (bits - 1) - 1
    lowest = -highest - 1
    return lowest, highest


def gap(x, mantissa_bits):
    exponent = math.floor(np.log2(x))
    return 2 ** (exponent - mantissa_bits)


def float32_errors(values):
    stored = np.float32(values)
    return (stored - values) / values


def float32_bits(x: float) -> str:
    """The 32 bits of x as a float32: sign, 8 exponent bits, 23 mantissa bits."""
    return f'{struct.unpack(">I", struct.pack(">f", x))[0]:032b}'


def facts() -> dict:
    """The numbers the lesson's texts print."""
    return {
        "ranges": {b: int_range(b) for b in INT_BITS},
        "whole_float32": 2 ** (MANTISSA["float32"] + 1),            # the last whole number before gaps of 2
        "whole_float64": 2 ** (MANTISSA["float64"] + 1),
        "step_float32": 2.0 ** -MANTISSA["float32"],                 # the gap between 1 and 2
        "step_float64": 2.0 ** -MANTISSA["float64"],
        "digits_float32": math.log10(2 ** (MANTISSA["float32"] + 1)),   # about 7
        "digits_float64": math.log10(2 ** (MANTISSA["float64"] + 1)),   # about 16
        "largest_float32": float(np.finfo(np.float32).max),
        "largest_float64": float(np.finfo(np.float64).max),
        "half_gap": 2.0 ** -(MANTISSA["float32"] + 1),               # the largest relative error of a float32
        "example": (np.int8([100, 120, 127]) + 10).tolist(),
        "sum": 0.1 + 0.2,
    }


# ======== how numbers are written =============================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_SUPER = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
_PLAIN = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789−")
_RAISED = re.compile("[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+")   # an exponent, which a picture draws raised and smaller


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _dutch(text_: str) -> str:
    """1,234.5 as Dutch writes it: 1.234,5."""
    return text_.replace(",", "_").replace(".", ",").replace("_", ".")


def _local(text_: str, lang: str) -> str:
    return _dutch(text_) if lang == "nl" else text_


def whole(n: int, lang: str) -> str:
    """A whole number with its thousands marked: 2,147,483,647, in Dutch 2.147.483.647; a minus as a real minus."""
    return _local(f"{n:,}", lang).replace("-", "−")


def power(p: int) -> str:
    """10 to the power p, as a label: 1, 10⁵, 10⁻¹⁵."""
    return "1" if p == 0 else "10" + str(p).translate(_SUPER)


def sci(x: float, lang: str, digits: int = 2) -> str:
    """A number in powers of 10: 9.2 × 10¹⁸, in Dutch 9,2 × 10¹⁸; 0 as 0."""
    if x == 0:
        return "0"
    p = math.floor(math.log10(abs(x)))
    m = x / 10 ** p
    if round(abs(m), digits - 1) >= 10:
        p, m = p + 1, m / 10
    return _local(f"{m:.{digits - 1}f}", lang).replace("-", "−") + " × 10" + str(p).translate(_SUPER)


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code, and 10¹⁸ gets a raised 18: fonts draw ¹ and ⁸ unlike each other."""
    text_ = "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))
    return _RAISED.sub(lambda m: f"<sup>{m.group().translate(_PLAIN)}</sup>", text_)


def _raised(text_: str, size_: float) -> str:
    """Escaped SVG text in which an exponent such as the ¹⁸ of 10¹⁸ is drawn raised and smaller."""
    pieces = _RAISED.split(html.escape(text_))
    powers = _RAISED.findall(html.escape(text_))
    out = pieces[0]
    lift = 0.4 * size_
    for power_, rest in zip(powers, pieces[1:]):
        out += (f'<tspan dy="{-lift:.1f}" style="font-size:{0.72 * size_:.1f}px">{power_.translate(_PLAIN)}</tspan>'
                f'<tspan dy="{lift:.1f}">{rest}</tspan>')
    return out


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size_: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size_}px;'
            f'font-weight:{weight};fill:{fill};white-space:pre" xml:space="preserve">{_raised(text_, size_)}</text>')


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


# ======== the picture of the idea: the bits of int32, float32 and float64 =====================================================

IDEA_TEXT = {
    "en": {"legend": {"sign": "sign", "exponent": "exponent", "mantissa": "mantissa or number"},
           "rows": {"int32": "whole numbers only, about 2.1 billion either way",
                    "float32": "about 7 digits, up to 3.4 × 10³⁸",
                    "float64": "about 16 digits, up to 1.8 × 10³⁰⁸"},
           "bits": "4 px per bit",
           "alt": "Three bars of bits: an int32 of 32 bits, 1 for the sign and 31 for the number; a float32 of 32 bits, "
                  "1 for the sign, 8 for the exponent and 23 for the mantissa; and a float64 of 64 bits, 1, 11 and 52."},
    "nl": {"legend": {"sign": "teken", "exponent": "exponent", "mantissa": "mantisse of getal"},
           "rows": {"int32": "alleen gehele getallen, zo'n 2,1 miljard naar elke kant",
                    "float32": "ongeveer 7 cijfers, tot 3,4 × 10³⁸",
                    "float64": "ongeveer 16 cijfers, tot 1,8 × 10³⁰⁸"},
           "bits": "4 px per bit",
           "alt": "Drie balken met bits: een int32 van 32 bits, 1 voor het teken en 31 voor het getal; een float32 van "
                  "32 bits, 1 voor het teken, 8 voor de exponent en 23 voor de mantisse; en een float64 van 64 bits, 1, 11 "
                  "en 52."},
}
_IDEA_ROWS = [("int32", [("sign", 1), ("mantissa", 31)]),
              ("float32", [("sign", 1), ("exponent", 8), ("mantissa", 23)]),
              ("float64", [("sign", 1), ("exponent", 11), ("mantissa", 52)])]
_FILL = {"sign": "var(--ea-ink)", "exponent": "var(--ea-ink-3)", "mantissa": "var(--ea-ink-2)"}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    parts = []
    x = 0.0
    for key in ("sign", "exponent", "mantissa"):
        parts.append(_rect(x, 6, 10, 10, f"fill:{_FILL[key]}", 1))
        parts.append(_t(x + 14, 15, w["legend"][key], 10.5, 400, "var(--ea-ink-2)"))
        x += 14 + 6.2 * len(w["legend"][key]) + 16
    x0 = 62
    for i, (name, segments) in enumerate(_IDEA_ROWS):
        y = 34 + i * 46
        parts.append(_t(0, y + 13, name, 12, 600))
        left = x0
        for key, n in segments:
            parts.append(_rect(left, y, 4 * n - 0.6, 18, f"fill:{_FILL[key]}", 1))
            if n > 1:
                parts.append(_t(left + 2 * n, y + 13, str(n), 10.5, 600, "var(--ea-page)", "middle"))
            left += 4 * n
        parts.append(_t(x0, y + 32, w["rows"][name], 10.5, 400, "var(--ea-ink-2)"))
    return _svg(34 + 3 * 46 - 6, w["alt"], parts)


# ======== the pictures of the learner's work ==================================================================================

YOURS_TEXT = {
    "en": {"range": {
               "title": "Your integers, from 8 to 64 bits",
               "intro": "The highest value your `int_range` gives for 8, 16, 32 and 64 bits, on a log scale. The two thin "
                        "lines are two counts from outside the computer.",
               "marks": ["pixels in a 4K picture", "people on Earth"],
               "none": "Your `int_range` stops with an error, takes too long, or does not give two numbers with a whole "
                       "number of 1 or more as the second, so the picture waits.",
               "right": "An int32 counts the 8,294,400 pixels of a 4K picture, but not the more than 8 billion people on "
                        "Earth: that takes an int64.",
               "off": "Your function gives `{got}` for {bits} bits, and {bits} bits hold `{want}`.",
               "alt": "Four bars on a log scale with the highest value of an integer of 8, 16, 32 and 64 bits as the "
                      "learner's function gives it, next to the pixels of a 4K picture and the people on Earth."},
           "gap": {
               "title": "Your gaps, from float32 to float64",
               "intro": "The gap your `gap` gives at every power of 2 from 0.0078 to 10¹⁸, with 23 mantissa bits for a "
                        "float32 and 52 for a float64. Both axes are log scales.",
               "names": {23: "float32", 52: "float64"},
               "one": "gap of 1",
               "none": "Your `gap` stops with an error, takes too long, or does not give a number above 0 for every "
                       "number, so the picture waits.",
               "right": "Every power of 2 doubles the gap, so both lines climb in small steps, as fast as the numbers "
                        "themselves. A float32 has gaps of 2 above 16,777,216 and loses whole numbers there; a float64 "
                        "keeps every whole number up to 9,007,199,254,740,992.",
               "off": "Your function gives `{got}` for `{call}`, and the gap there is `{want}`.",
               "alt": "Two lines of steps on log scales with the gap between a number and the next float32 and float64, "
                      "as the learner's function gives it, next to a line at a gap of 1."},
           "error": {
               "title": "Your errors of 200 numbers",
               "intro": "The error your `float32_errors` gives for 200 numbers from 0.001 to 10⁹, as a part of each "
                        "number. The two thin lines are half a gap above and below: 1 part in 16,777,216.",
               "none": "Your `float32_errors` stops with an error, takes too long, or does not give one number for each "
                       "of the 200 numbers, so the picture waits.",
               "right": "All 200 errors stay between the two lines: storing a number as a float32 moves it by at most "
                        "1 part in 16.8 million, as much for 0.001 as for a billion.",
               "off": "Your function gives `{got}` for `{value}`, and a float32 moves `{value}` by `{want}` of itself.",
               "alt": "Two hundred dots, one per number from 0.001 to a billion on a log scale, at the error of storing "
                      "it as a float32 as a part of the number, between two lines at plus and minus half a gap."}},
    "nl": {"range": {
               "title": "Je integers, van 8 tot 64 bits",
               "intro": "De grootste waarde die je `int_range` geeft voor 8, 16, 32 en 64 bits, op een logaritmische "
                        "schaal. De twee dunne lijnen zijn twee aantallen van buiten de computer.",
               "marks": ["pixels in een 4K-beeld", "mensen op aarde"],
               "none": "Je `int_range` stopt met een fout, duurt te lang, of geeft geen twee getallen met als tweede een "
                       "geheel getal van 1 of meer, dus wacht het plaatje.",
               "right": "Een int32 telt de 8.294.400 pixels van een 4K-beeld, maar niet de meer dan 8 miljard mensen op "
                        "aarde: daar is een int64 voor nodig.",
               "off": "Je functie geeft `{got}` voor {bits} bits, en {bits} bits bevatten `{want}`.",
               "alt": "Vier balken op een logaritmische schaal met de grootste waarde van een integer van 8, 16, 32 en "
                      "64 bits volgens de functie van de leerling, naast de pixels van een 4K-beeld en de mensen "
                      "op aarde."},
           "gap": {
               "title": "Je gaten, van float32 tot float64",
               "intro": "Het gat dat je `gap` geeft bij elke macht van 2 van 0,0078 tot 10¹⁸, met 23 bits mantisse voor "
                        "een float32 en 52 voor een float64. Beide assen zijn logaritmisch.",
               "names": {23: "float32", 52: "float64"},
               "one": "gat van 1",
               "none": "Je `gap` stopt met een fout, duurt te lang, of geeft niet voor elk getal een getal boven 0, dus "
                       "wacht het plaatje.",
               "right": "Elke macht van 2 verdubbelt het gat, dus stijgen beide lijnen in kleine treden, net zo snel als "
                        "de getallen zelf. Een float32 heeft gaten van 2 boven 16.777.216 en slaat daar gehele "
                        "getallen over; een float64 houdt elk geheel getal tot 9.007.199.254.740.992.",
               "off": "Je functie geeft `{got}` voor `{call}`, en het gat is daar `{want}`.",
               "alt": "Twee lijnen met treden op logaritmische schalen met het gat tussen een getal en de volgende "
                      "float32 en float64 volgens de functie van de leerling, naast een lijn bij een gat van 1."},
           "error": {
               "title": "Je fouten van 200 getallen",
               "intro": "De fout die je `float32_errors` geeft voor 200 getallen van 0,001 tot 10⁹, als deel van elk "
                        "getal. De twee dunne lijnen liggen een half gat erboven en eronder: 1 deel op 16.777.216.",
               "none": "Je `float32_errors` stopt met een fout, duurt te lang, of geeft niet voor elk van de 200 getallen "
                       "één getal, dus wacht het plaatje.",
               "right": "Alle 200 fouten blijven tussen de twee lijnen: een getal als float32 bewaren verschuift het "
                        "hooguit 1 deel op 16,8 miljoen, voor 0,001 net zo goed als voor een miljard.",
               "off": "Je functie geeft `{got}` voor `{value}`, en een float32 verschuift `{value}` met `{want}` van "
                      "zichzelf.",
               "alt": "Tweehonderd stippen, één per getal van 0,001 tot een miljard op een logaritmische schaal, op de "
                      "fout van het bewaren als float32 als deel van het getal, tussen twee lijnen op plus en min een "
                      "half gat."}},
}

_STOPPED = object()   # what _call gives for a function that stopped with an error
PICTURE_SECONDS = 3   # what the learner's function gets for all calls of a picture together
GAP_POWERS = range(-7, 60)   # the powers of 2 of the picture of gap: 2 ** -7 = 0.0078 to 2 ** 59
GAP_PROBES = [(16_777_216, 23), (1.0, 52), (0.1, 52), (3.0, 52), (0.75, 23)]   # where the picture says what differs
GAP_STYLES = {23: ("var(--ea-ink)", 2.0), 52: ("var(--ea-ink-2)", 1.8)}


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


def _number(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_))


def _finite(v):
    """v as a float when it is a finite number, else _STOPPED."""
    if not _number(v):
        return _STOPPED
    try:
        v = float(v)
    except OverflowError:   # an int too large for a float
        return _STOPPED
    return v if math.isfinite(v) else _STOPPED


def _code_number(v) -> str:
    """A number the way code writes it: 127, 2, 1.388e-17, 9223372036854775807."""
    if isinstance(v, (int, np.integer)) and not isinstance(v, (bool, np.bool_)):
        return str(int(v))
    if _number(v):
        v = float(v)
        return str(int(v)) if v.is_integer() and abs(v) < 1e15 else f"{v:.4g}"
    return check._as_value(v)


def _pair_text(v) -> str:
    if isinstance(v, (tuple, list)) and len(v) == 2 and all(_number(x) for x in v):
        return f"({_code_number(v[0])}, {_code_number(v[1])})"
    text_ = check._as_value(v)
    return text_ if len(text_) <= 60 else text_[:57] + "..."


def range_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["range"]
    fn = _fn(seen)
    got = _call(lambda: [fn(b) for b in INT_BITS]) if fn else _STOPPED
    highs = []
    if isinstance(got, list):
        for out in got:
            if not (isinstance(out, (tuple, list)) and len(out) == 2 and all(_number(x) for x in out)):
                break
            high = out[1]
            if isinstance(high, (int, np.integer)):
                high = int(high)
            elif _finite(high) is not _STOPPED and float(high).is_integer():
                high = int(float(high))
            else:
                break
            if high < 1:
                break
            highs.append(high)
    if len(highs) < len(INT_BITS):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, x1, top = 50, 300, 36

    def x(v: int) -> float:
        return x0 + (x1 - x0) * min(math.log10(max(v, 1)), 19.0) / 19.0

    bottom = top + len(INT_BITS) * 26 - 8
    parts = []
    for p in (0, 5, 10, 15):
        parts.append(_line(x(10 ** p), 28, x(10 ** p), bottom, "var(--ea-line)"))
        parts.append(_t(x(10 ** p), 22, power(p), 9.5, 400, "var(--ea-ink-3)", "middle"))
    for k, (count, label) in enumerate(zip((PIXELS_4K, PEOPLE), w["marks"])):
        parts.append(_line(x(count), 28, x(count), bottom + 6, "var(--ea-ink-3)", 1))
        parts.append(_t(x(count) + (3 if k else -3), bottom + 14, label, 9.5, 400, "var(--ea-ink-2)",
                        "start" if k else "end"))
    for i, (bits, high) in enumerate(zip(INT_BITS, highs)):
        y = top + i * 26
        end = x(high)
        parts.append(_t(0, y + 11, f"int{bits}", 11.5, 600))
        parts.append(_rect(x0, y, max(2.0, end - x0), 14, "fill:var(--ea-ink)"))
        label = whole(high, lang) if high < 10 ** 12 else sci(float(high), lang) if high < 10 ** 19 else "> " + power(19)
        if end + 6 + 6.2 * len(label) <= 328:
            parts.append(_t(end + 5, y + 11, label, 10.5, 600))
        else:
            parts.append(_t(end - 4, y + 11, label, 10.5, 600, "var(--ea-page)", "end"))
    wrong = [(b, out) for b, out in zip(INT_BITS, got) if tuple(out) != int_range(b)]
    if wrong:
        b, out = wrong[0]
        said = w["off"].format(got=_pair_text(out), bits=b, want=_pair_text(int_range(b)))
    else:
        said = w["right"]
    body = _note(w["intro"]) + _svg(bottom + 20, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


def _gap_points():
    """The x values of the picture of gap: each power of 2, and just below the next one, so the steps stand upright."""
    return [v for k in GAP_POWERS for v in (2.0 ** k, 2.0 ** (k + 1) * (1 - 2 ** -40))]


def gap_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["gap"]
    fn = _fn(seen)
    xs = _gap_points()
    got = _call(lambda: {m: [fn(v, m) for v in xs] for m in (23, 52)}) if fn else _STOPPED
    lines = {}
    if isinstance(got, dict):
        for m, values in got.items():
            values = [_finite(v) for v in values]
            if any(v is _STOPPED or v <= 0 for v in values):
                break
            lines[m] = values
    if len(lines) < 2:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, x1, y0, y1 = 44, 268, 150, 18
    lo_x, hi_x = math.log10(2.0 ** GAP_POWERS[0]), math.log10(2.0 ** (GAP_POWERS[-1] + 1))
    lo_y, hi_y = -19.0, 11.0

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (math.log10(v) - lo_x) / (hi_x - lo_x)

    def y(v: float) -> float:
        return y0 - (y0 - y1) * (min(max(math.log10(v), lo_y), hi_y) - lo_y) / (hi_y - lo_y)

    parts = []
    for p in (-15, -10, -5, 0, 5, 10):
        parts.append(_line(x0, y(10.0 ** p), x1, y(10.0 ** p), "var(--ea-line)"))
        parts.append(_t(x0 - 4, y(10.0 ** p) + 3.5, power(p), 9.5, 400, "var(--ea-ink-3)", "end"))
    for p in (0, 5, 10, 15):
        parts.append(_line(x(10.0 ** p), y1, x(10.0 ** p), y0, "var(--ea-line)"))
        parts.append(_t(x(10.0 ** p), y0 + 13, power(p), 9.5, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_line(x0, y(1.0), x1, y(1.0), "var(--ea-ink-3)", 1, "4 3"))
    parts.append(_t(x0 + 3, y(1.0) - 4, w["one"], 9.5, 400, "var(--ea-ink-2)"))
    ends = []
    for m in (23, 52):
        color, width = GAP_STYLES[m]
        points = " ".join(f"{x(v):.1f},{y(g):.1f}" for v, g in zip(xs, lines[m]))
        parts.append(f'<polyline points="{points}" style="fill:none;stroke:{color};stroke-width:{width}"/>')
        ends.append([y(lines[m][-1]) + 3.5, m])
    ends.sort()
    if ends[1][0] - ends[0][0] < 12:
        ends[1][0] = ends[0][0] + 12
    for ly, m in ends:
        parts.append(_t(x1 + 6, min(max(ly, y1 + 4), y0 + 3.5), w["names"][m], 10.5, 600, GAP_STYLES[m][0]))
    said = w["right"]
    for value, m in GAP_PROBES:
        out = _call(lambda value=value, m=m: fn(value, m))
        want = gap(value, m)
        if not (_finite(out) is not _STOPPED and math.isclose(float(out), want, rel_tol=1e-9)):
            call = f"gap({value:_}, {m})" if isinstance(value, int) else f"gap({value}, {m})"
            said = w["off"].format(got=_code_number(out) if out is not _STOPPED else "?", call=call,
                                   want=_code_number(want))
            break
    body = _note(w["intro"]) + _svg(y0 + 20, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


def picture_values() -> np.ndarray:
    """The 200 numbers of the picture of float32_errors: from 0.001 to a billion, the same every time."""
    return np.sort(10.0 ** np.random.default_rng(SEED).uniform(-3, 9, 200))


def error_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["error"]
    fn = _fn(seen)
    values = picture_values()
    got = _call(lambda: fn(values.copy())) if fn else _STOPPED
    errors = None
    if got is not _STOPPED and not isinstance(got, (str, bytes, dict)):
        try:
            errors = np.asarray(got, dtype=float)
        except (TypeError, ValueError, OverflowError):
            errors = None
    if errors is None or errors.shape != values.shape or not np.all(np.isfinite(errors)):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, x1, y0, y1 = 58, 322, 136, 20
    top = 8e-8
    half = 2.0 ** -24

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (math.log10(v) + 3) / 12

    def y(e: float) -> float:
        return (y0 + y1) / 2 - (y0 - y1) / 2 * min(max(e, -top), top) / top

    parts = [_line(x0, y(0.0), x1, y(0.0), "var(--ea-line)"),
             _t(x0 - 5, y(0.0) + 3.5, "0", 9.5, 400, "var(--ea-ink-3)", "end")]
    for sign in (1, -1):
        parts.append(_line(x0, y(sign * half), x1, y(sign * half), "var(--ea-ink-3)", 1, "4 3"))
        parts.append(_t(x0 - 5, y(sign * half) + 3.5, ("+" if sign > 0 else "−") + sci(half, lang, 1), 9.5, 400,
                        "var(--ea-ink-3)", "end"))
    for p in (-3, 0, 3, 6, 9):
        parts.append(_line(x(10.0 ** p), y0, x(10.0 ** p), y0 + 4, "var(--ea-ink-3)"))
        parts.append(_t(x(10.0 ** p), y0 + 16, power(p), 9.5, 400, "var(--ea-ink-3)", "middle"))
    parts.extend(_dot(x(v), y(e), 1.7, "fill:var(--ea-ink)") for v, e in zip(values, errors))
    want = float32_errors(values)
    off = ~np.isclose(errors, want, rtol=1e-6, atol=0.0)
    if off.any():
        i = int(np.argmax(off))
        said = w["off"].format(got=f"{errors[i]:.3g}", value=f"{values[i]:.4g}", want=f"{want[i]:.3g}")
    else:
        said = w["right"]
    body = _note(w["intro"]) + _svg(y0 + 22, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: the 32 bits of a float32 ==================================================================================

DEMO_TEXT = {
    "en": {"title": "{x} as a float32",
           "groups": {"sign": "sign", "exponent": "exponent", "mantissa": "mantissa: 23 bits"},
           "legend": "filled: 1, open: 0",
           "exponent": "exponent bits {bits} = {n}, minus 127: {e}",
           "value": "= {sign}{m} × 2 to the power {e}",
           "stored": "stored: {v}",
           "gap": "gap to the next float32: {g}",
           "said": ["0.1 has no end in base 2: its mantissa repeats 1001 1001 and so on, and the float32 cuts it off "
                    "after 23 bits, at 0.100000001490116.",
                    "0.5 is 1 × 2 to the power −1: the mantissa is all zeros, and 0.5 is stored exactly.",
                    "3 is 1.5 × 2 to the power 1: the first mantissa bit is the half, and 3 is stored exactly.",
                    "100 is 1.5625 × 2 to the power 6: stored exactly, and the next float32 is 0.0000076 further on.",
                    "16,777,216 is 2 to the power 24: from here on, the gap to the next float32 is 2.",
                    "16,777,217 falls in that gap of 2: the float32 rounds it to 16,777,216, with the same 32 bits.",
                    "3 × 10 to the power 38 is close to the largest float32: the exponent is 127, and the gap to the next "
                    "float32 is about 2 × 10 to the power 31."],
           "alt": "The 32 bits of the chosen number as a float32, filled for a 1 and open for a 0, in three groups: "
                  "1 sign bit, 8 exponent bits and 23 mantissa bits, with the exponent, the value that is stored and "
                  "the gap to the next float32 under them."},
    "nl": {"title": "{x} als float32",
           "groups": {"sign": "teken", "exponent": "exponent", "mantissa": "mantisse: 23 bits"},
           "legend": "gevuld: 1, open: 0",
           "exponent": "exponentbits {bits} = {n}, min 127: {e}",
           "value": "= {sign}{m} × 2 tot de macht {e}",
           "stored": "bewaard: {v}",
           "gap": "gat tot de volgende float32: {g}",
           "said": ["0,1 houdt in grondtal 2 nooit op: de mantisse herhaalt 1001 1001 enzovoort, en de float32 kapt na "
                    "23 bits af, bij 0,100000001490116.",
                    "0,5 is 1 × 2 tot de macht −1: de mantisse is helemaal nul, en 0,5 wordt precies bewaard.",
                    "3 is 1,5 × 2 tot de macht 1: het eerste bit van de mantisse is de helft, en 3 wordt precies bewaard.",
                    "100 is 1,5625 × 2 tot de macht 6: precies bewaard, en de volgende float32 ligt 0,0000076 verder.",
                    "16.777.216 is 2 tot de macht 24: vanaf hier is het gat tot de volgende float32 2.",
                    "16.777.217 valt in dat gat van 2: de float32 rondt af op 16.777.216, met dezelfde 32 bits.",
                    "3 × 10 tot de macht 38 ligt dicht bij de grootste float32: de exponent is 127, en het gat tot de "
                    "volgende float32 is ongeveer 2 × 10 tot de macht 31."],
           "alt": "De 32 bits van het gekozen getal als float32, gevuld voor een 1 en open voor een 0, in drie groepen: "
                  "1 bit voor het teken, 8 bits exponent en 23 bits mantisse, met de exponent, de bewaarde waarde en het "
                  "gat tot de volgende float32 eronder."},
}
DEMO_VALUES = [0.1, 0.5, 3.0, 100.0, 16_777_216.0, 16_777_217.0, 3e38]


def _shown_x(v: float, lang: str) -> str:
    """A number of the demo as the lesson writes it: 0.1, 16,777,216, 3 × 10³⁸."""
    if v >= 1e16:
        return sci(v, lang, 1)
    return whole(int(v), lang) if float(v).is_integer() else _local(f"{v:g}", lang)


def _stored_text(v: float, lang: str) -> str:
    if abs(v) >= 1e16:
        return sci(v, lang, 9)
    return _local(f"{v:.15g}", lang) if not float(v).is_integer() else whole(int(v), lang)


def _gap_text(g: float, lang: str) -> str:
    """A gap of the demo: 2 as 2, 0.0000076 as 7.63 × 10⁻⁶."""
    return whole(int(g), lang) if g.is_integer() and 1 <= g < 1e6 else sci(g, lang, 3)


def _bit_x(i: int) -> float:
    """Where bit i of a float32 starts: a little room between the sign, the exponent and the mantissa."""
    return 12 + 9 * i + 4 * (i >= 1) + 4 * (i >= 9)


def frame(value: float, lang: str) -> tuple[str, str]:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    k = min(range(len(DEMO_VALUES)),
            key=lambda i: abs(math.log10(DEMO_VALUES[i]) - math.log10(max(float(value), 1e-12))))
    v = DEMO_VALUES[k]
    bits = float32_bits(v)
    stored = float(np.float32(v))
    n = int(bits[1:9], 2)
    e = n - 127
    m = 1 + int(bits[9:], 2) / 2 ** 23
    parts = [_t(0, 15, w["title"].format(x=_shown_x(v, lang)), 12.5, 600),
             _t(326, 15, w["legend"], 9.5, 400, "var(--ea-ink-3)", "end")]
    for i, b in enumerate(bits):
        style = "fill:var(--ea-ink-2)" if b == "1" else "fill:none;stroke:var(--ea-ink-3);stroke-width:1"
        parts.append(_rect(_bit_x(i), 28, 7.4, 16, style, 1.2))
    for key, (a, z) in {"sign": (0, 0), "exponent": (1, 8), "mantissa": (9, 31)}.items():
        left, right = _bit_x(a), _bit_x(z) + 7.4
        parts.append(_line(left, 50, right, 50, "var(--ea-ink-3)"))
        anchor_x = left if key == "sign" else (left + right) / 2
        parts.append(_t(anchor_x, 62, w["groups"][key], 9.5, 400, "var(--ea-ink-2)",
                        "start" if key == "sign" else "middle"))
    sign = "−" if bits[0] == "1" else "+"
    lines = [w["exponent"].format(bits=bits[1:9], n=n, e=str(e).replace("-", "−")),
             w["value"].format(sign=sign, m=_local(f"{m:.9g}", lang), e=str(e).replace("-", "−")),
             w["stored"].format(v=_stored_text(stored, lang)),
             w["gap"].format(g=_gap_text(float(np.spacing(np.float32(v))), lang))]
    for j, line in enumerate(lines):
        parts.append(_t(0, 84 + j * 17, line, 11, 600 if j == 2 else 400, "var(--ea-ink)" if j == 2 else "var(--ea-ink-2)"))
    return _svg(84 + len(lines) * 17 - 6, w["alt"], parts), w["said"][k]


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


class _Array(np.ndarray):
    """Numbers that a check message writes the way the lesson's code does: np.array([0.1, 1.5, 1000.1]). The
    learner's code gets a plain copy."""

    def __repr__(self):
        return f"np.array({np.asarray(self).tolist()})"

    def __deepcopy__(self, memo):
        return np.array(self)


def _a(values) -> np.ndarray:
    return np.array(values, dtype=float).view(_Array)


class _Big(int):
    """A whole number that shows itself as Python can write it, with underscores: 16_777_216."""

    def __repr__(self):
        return f"{int(self):_}"


def _show_pair(v) -> str:
    return f"`{_pair_text(v)}`"


def _show_number(v) -> str:
    return f"`{_code_number(v)}`" if _number(v) else f"`{_pair_text(v)}`"


def _show_array(v) -> str:
    try:
        a = np.asarray(v, dtype=float)
    except (TypeError, ValueError, OverflowError):
        a = None
    if a is None or isinstance(v, (str, bytes, dict)) or a.ndim != 1:
        text_ = check._as_value(v)
        text_ = text_ if len(text_) <= 60 else text_[:57] + "..."
        return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"
    return "`[" + ", ".join(_code_number(float(x)) for x in a[:6]) + (", ..." if a.size > 6 else "") + "]`"


def _same_gap(a, b) -> bool:
    """The same gap, within one part in a billion: these numbers are far below 1e-9, so no margin in absolute terms."""
    if _number(a) and _number(b):
        try:
            return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=0.0)
        except OverflowError:
            return False
    return check.same_value(a, b)


def _same_errors(a, b) -> bool:
    """The same errors, one per number, within one part in a million of each: no margin in absolute terms."""
    if isinstance(a, (str, bytes, dict)) or isinstance(b, (str, bytes, dict)) or a is None or b is None:
        return False
    try:
        a_, b_ = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    except (TypeError, ValueError, OverflowError):
        return False
    return a_.shape == b_.shape and bool(np.allclose(a_, b_, rtol=1e-6, atol=0.0, equal_nan=False))


# exercise 1: int_range
def _r(line: str) -> str:
    return ("def int_range(bits):\n"
            f"    highest = {line}\n"
            "    lowest = -highest - 1\n"
            "    return lowest, highest\n")


_R_START = _r("...")
_R = _r("2 ** (bits - 1) - 1")
_R_ALL = _r("2 ** bits - 1")
_R_NO_ZERO = _r("2 ** (bits - 1)")
_R_SQUARE = _r("bits ** 2 - 1")
_R_TIMES = _r("2 * (bits - 1) - 1")


# exercise 2: gap
def _g(line: str) -> str:
    return ("import math\n"
            "import numpy as np\n"
            "\n"
            "\n"
            "def gap(x, mantissa_bits):\n"
            f"    exponent = {line}\n"
            "    return 2 ** (exponent - mantissa_bits)\n")


_G_START = _g("...")
_G = _g("math.floor(np.log2(x))")
_G_NO_FLOOR = _g("np.log2(x)")
_G_ROUND = _g("round(np.log2(x))")
_G_INT = _g("int(np.log2(x))")
_G_TEN = _g("math.floor(np.log10(x))")


# exercise 3: float32_errors
def _e(line: str) -> str:
    return ("import numpy as np\n"
            "\n"
            "\n"
            "def float32_errors(values):\n"
            "    stored = np.float32(values)\n"
            f"    return {line}\n")


_E_START = _e("...")
_E = _e("(stored - values) / values")
_E_ABSOLUTE = _e("stored - values")
_E_FLIPPED = _e("(values - stored) / values")
_E_RATIO = _e("stored / values")
_E_PERCENT = _e("(stored - values) / values * 100")

NUMBERS = _a([0.1, 1.5, 1000.1])   # the numbers of the example call of float32_errors

EXERCISES = {
    "range": FunctionBox(
        name="range",
        function="int_range",
        start=_R_START,
        solution=_R,
        show=_show_pair,
        visible=[(8,)],
        hidden=[(16,), (32,), (64,), (4,), (2,), (1,)],
        first=[_DOTS],
        picture=range_picture,
        mistakes=[
            Mistake("all-bits", wrong=_R_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your highest value uses all 8 bits for the size of the number. The first bit says whether the number is negative: how many patterns are left for 0 and the positive numbers?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je grootste waarde gebruikt alle 8 bits voor de grootte van het getal. Het eerste bit zegt of het getal negatief is: hoeveel patronen blijven er over voor 0 en de positieve getallen?"),
            Mistake("no-zero", wrong=_R_NO_ZERO,
                    en="`{call}` gives {got}, one more than it should, {want}. Half of the 256 patterns of 8 bits are negative numbers; one of the other half is 0. Where does the positive side end?",
                    nl="`{call}` geeft {got}, één meer dan het moet zijn, {want}. De helft van de 256 patronen van 8 bits zijn negatieve getallen; één van de andere helft is 0. Waar houdt de positieve kant op?"),
            Mistake("square", wrong=_R_SQUARE,
                    en="`{call}` gives {got}, and it should give {want}: `bits ** 2` is `bits` times itself. The patterns of `bits` bits are 2 times 2 times 2, `bits` times over. Which of the two is the base?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `bits ** 2` is `bits` keer zichzelf. De patronen van `bits` bits zijn 2 keer 2 keer 2, `bits` keer achter elkaar. Welke van de twee is het grondtal?"),
            Mistake("times", wrong=_R_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: `*` multiplies once, and every extra bit doubles the number of patterns. Which operator raises 2 to a power?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `*` vermenigvuldigt één keer, en elk extra bit verdubbelt het aantal patronen. Welke operator verheft 2 tot een macht?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `highest` is the largest value an integer of `bits` bits holds.",
                      "nl": "Vervang de `...` zodat `highest` gelijk is aan de grootste waarde die een integer van `bits` bits kan bevatten."},
            "arguments": {"en": "The check calls `{call}`, with the number of bits, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(bits)`?",
                          "nl": "De check roept `{call}` aan, met het aantal bits, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(bits)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `highest` half of the patterns of `bits` bits, minus the one that 0 takes?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `highest` de helft van de patronen van `bits` bits, min het patroon van 0?"},
            "almost": {"en": "Right for 8 bits. But `{call}` gives {got}, and it should give {want}. Does `highest` use `bits`, and no fixed numbers?",
                       "nl": "Goed voor 8 bits. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt `highest` de naam `bits`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return lowest, highest`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return lowest, highest`?"},
            "correct": {"en": "Right in all {n} cases. 8 bits hold −128 to 127, 32 bits −2,147,483,648 to 2,147,483,647. In the picture: which count fits in an int32, and which needs an int64?",
                        "nl": "Goed in alle {n} gevallen. 8 bits bevatten −128 tot 127, 32 bits −2.147.483.648 tot 2.147.483.647. In het plaatje: welk aantal past in een int32, en welk aantal vraagt een int64?"},
        },
    ),
    "gap": FunctionBox(
        name="gap",
        function="gap",
        start=_G_START,
        solution=_G,
        show=_show_number,
        compare=_same_gap,
        visible=[(_Big(16_777_216), 23)],
        hidden=[(1.0, 52), (0.1, 52), (3.0, 52), (1e16, 52), (0.75, 23), (1000.0, 23), (5.5, 10)],
        first=[_DOTS],
        picture=gap_picture,
        mistakes=[
            Mistake("no-floor", wrong=_G_NO_FLOOR,
                    en="`{call}` gives {got}, and it should give {want}: your `exponent` is a fraction. The exponent of a float is a whole number, the power of 2 at or below `x`. What turns a fraction into the whole number below it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `exponent` is een breuk. De exponent van een float is een geheel getal, de macht van 2 gelijk aan of onder `x`. Wat maakt van een breuk het gehele getal eronder?"),
            Mistake("round", wrong=_G_ROUND,
                    en="`{call}` gives {got}, and it should give {want}: `round` goes to the nearest whole number, so 3 gets the exponent of 4, and 0.1 that of 0.125. The exponent is the power of 2 at or below `x`: which way should it always go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `round` gaat naar het dichtstbijzijnde gehele getal, dus krijgt 3 de exponent van 4, en 0,1 de exponent van 0,125. De exponent is de macht van 2 gelijk aan of onder `x`: welke kant moet het altijd op?"),
            Mistake("toward-zero", wrong=_G_INT,
                    en="`{call}` gives {got}, and it should give {want}. `int` cuts the fraction off toward 0: that is down for numbers of 1 and more, and up for numbers below 1. Which function always goes down?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. `int` kapt de breuk af richting 0: omlaag voor getallen van 1 en meer, en omhoog voor getallen onder 1. Welke functie gaat altijd omlaag?"),
            Mistake("base-ten", wrong=_G_TEN,
                    en="`{call}` gives {got}, and it should give {want}: your exponent counts powers of 10. A float counts in powers of 2: which log gives that exponent?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je exponent telt machten van 10. Een float telt in machten van 2: welke log geeft de exponent in machten van 2?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `exponent` is the exponent of `x`: the power of 2 at or below `x`, as a whole number.",
                      "nl": "Vervang de `...` zodat `exponent` de exponent van `x` is: de macht van 2 gelijk aan of onder `x`, als geheel getal."},
            "arguments": {"en": "The check calls `{call}`, with a number and the mantissa bits, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(x, mantissa_bits)`?",
                          "nl": "De check roept `{call}` aan, met een getal en de bits van de mantisse, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(x, mantissa_bits)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `exponent` the whole number of the power of 2 at or below `x`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `exponent` het gehele getal van de macht van 2 gelijk aan of onder `x`?"},
            "almost": {"en": "Right for 16,777,216. But `{call}` gives {got}, and it should give {want}. Does `exponent` use `x`, and no fixed number?",
                       "nl": "Goed voor 16.777.216. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt `exponent` de naam `x`, en geen vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right in all {n} cases. Above 16,777,216, the gaps of a float32 are 2, and above 1e16 those of a float64 too. In the picture: how often does each line double?",
                        "nl": "Goed in alle {n} gevallen. Boven 16.777.216 zijn de gaten van een float32 2, en boven 1e16 geldt dat ook voor een float64. In het plaatje: hoe vaak verdubbelt elke lijn?"},
        },
    ),
    "error": FunctionBox(
        name="error",
        function="float32_errors",
        start=_E_START,
        solution=_E,
        show=_show_array,
        compare=_same_errors,
        visible=[(NUMBERS,)],
        hidden=[(_a([3.0, 1 / 3, 2.0 ** 30 + 1]),), (_a([0.001, 7.7, 123456789.0]),), (_a([16_777_217.0]),),
                (_a([]),), (_a([2.5, 0.2, 1e30]),)],
        first=[_DOTS],
        picture=error_picture,
        mistakes=[
            Mistake("absolute", wrong=_E_ABSOLUTE,
                    en="`{call}` gives {got}: how far each number moved, in its own size, and it should give {want}. As a part of the number itself: by what do you divide?",
                    nl="`{call}` geeft {got}: hoe ver elk getal verschoof, in de eigen grootte, en het moet {want} zijn. Als deel van het getal zelf: waardoor deel je?"),
            Mistake("flipped", wrong=_E_FLIPPED,
                    en="`{call}` gives {got}, and it should give {want}: every error has the wrong sign. The error is the stored number minus the number: which comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke fout heeft het verkeerde teken. De fout is het bewaarde getal min het getal: welke komt eerst?"),
            Mistake("ratio", wrong=_E_RATIO,
                    en="`{call}` gives {got}: about 1 for every number, the stored number as a part of the number, and it should give {want}. What do you take off the stored number first, to keep only the error?",
                    nl="`{call}` geeft {got}: ongeveer 1 voor elk getal, het bewaarde getal als deel van het getal, en het moet {want} zijn. Wat haal je eerst van het bewaarde getal af, zodat alleen de fout overblijft?"),
            Mistake("percent", wrong=_E_PERCENT,
                    en="`{call}` gives {got}, 100 times what it should give, {want}. The check wants a part of the number, not a percentage: what can go?",
                    nl="`{call}` geeft {got}, 100 keer wat het moet zijn, {want}. De check wil een deel van het getal, geen percentage: wat kan weg?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that the function gives back the error of each number as a part of the number: the stored number minus the number, divided by the number.",
                      "nl": "Vervang de `...` zodat de functie de fout van elk getal teruggeeft als deel van het getal: het bewaarde getal min het getal, gedeeld door het getal."},
            "arguments": {"en": "The check calls `{call}`, with one array of numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(values)`?",
                          "nl": "De check roept `{call}` aan, met één array met getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(values)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is each error the stored number minus the number, divided by the number?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is elke fout het bewaarde getal min het getal, gedeeld door het getal?"},
            "almost": {"en": "Right for 0.1, 1.5 and 1000.1. But `{call}` gives {got}, and it should give {want}. Does your function use `stored` and `values`, and no fixed numbers?",
                       "nl": "Goed voor 0,1, 1,5 en 1000,1. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `stored` en `values`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right in all {n} cases. 0.1 moves by `1.5e-08` of itself, and 1.5 not at all: a half fits exactly. In the picture: does any error get past the two lines?",
                        "nl": "Goed in alle {n} gevallen. 0,1 verschuift `1.5e-08` van zichzelf, en 1,5 helemaal niet: een half past precies. In het plaatje: komt er een fout voorbij de twee lijnen?"},
        },
    ),
}

# The lesson is done when these are correct. "sum" is the choice question after the demo.
REQUIRED = ["range", "gap", "error", "sum"]


def _almost_errors() -> str:
    return _e("np.array(" + repr([float(v) for v in float32_errors(np.array(NUMBERS))]) + ")")


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("range", _R_START, "empty", None),
    ("range", "", "empty", None),
    ("range", _R, "correct", None),
    ("range", "def int_range(bits):\n"
              "    half = 2 ** bits // 2\n"
              "    return -half, half - 1\n", "correct", None),
    ("range", _r("2 ** bits / 2 - 1"), "correct", None),
    ("range", _R_ALL, "wrong", "all-bits"),
    ("range", _R_NO_ZERO, "wrong", "no-zero"),
    ("range", _R_SQUARE, "wrong", "square"),
    ("range", _R_TIMES, "wrong", "times"),
    ("range", _r("127"), "almost", None),
    ("range", _r("2 ** (bit - 1) - 1"), "error", None),
    ("range", _r("2 ** (bits + 1) - 1"), "wrong", None),
    ("range", _R.replace("def int_range(bits):", "def int_range():"), "error", "arguments"),
    ("range", _R.replace("    return lowest, highest\n", ""), "wrong", "no-return"),
    ("range", _R.replace("    return lowest, highest\n", "    print(lowest, highest)\n"), "wrong", "prints"),
    ("range", _R.replace("    return lowest, highest\n", "    extra = ...\n    return lowest, highest\n"), "wrong",
     "dots-left"),
    ("range", "x = 1\n", "wrong", "no-function"),
    ("gap", _G_START, "empty", None),
    ("gap", "", "empty", None),
    ("gap", _G, "correct", None),
    ("gap", _g("math.floor(math.log2(x))"), "correct", None),
    ("gap", _g("int(np.floor(np.log2(x)))"), "correct", None),
    ("gap", _G_NO_FLOOR, "wrong", "no-floor"),
    ("gap", _G_ROUND, "wrong", "round"),
    ("gap", _G_INT, "wrong", "toward-zero"),
    ("gap", _G_TEN, "wrong", "base-ten"),
    ("gap", _g("24"), "almost", None),
    ("gap", _g("math.floor(np.log2(y))"), "error", None),
    ("gap", _g("math.floor(np.log(x))"), "wrong", None),
    ("gap", _G.replace("def gap(x, mantissa_bits):", "def gap(x):"), "error", "arguments"),
    ("gap", _G.replace("    return 2 ** (exponent - mantissa_bits)\n", ""), "wrong", "no-return"),
    ("gap", _G.replace("    return 2 ** (exponent - mantissa_bits)\n", "    print(2 ** (exponent - mantissa_bits))\n"),
     "wrong", "prints"),
    ("gap", _G.replace("    return 2", "    extra = ...\n    return 2"), "wrong", "dots-left"),
    ("gap", "x = 1\n", "wrong", "no-function"),
    ("error", _E_START, "empty", None),
    ("error", "", "empty", None),
    ("error", _E, "correct", None),
    ("error", _e("stored / values - 1"), "correct", None),
    ("error", _e("(stored - values) / stored"), "correct", None),
    ("error", _E_ABSOLUTE, "wrong", "absolute"),
    ("error", _E_FLIPPED, "wrong", "flipped"),
    ("error", _E_RATIO, "wrong", "ratio"),
    ("error", _E_PERCENT, "wrong", "percent"),
    ("error", _almost_errors(), "almost", None),
    ("error", _e("(stored - value) / values"), "error", None),
    ("error", _e("(stored - values) / 2"), "wrong", None),
    ("error", _E.replace("def float32_errors(values):", "def float32_errors(values, bits):"), "error", "arguments"),
    ("error", _E.replace("    return (stored - values) / values\n", ""), "wrong", "no-return"),
    ("error", _E.replace("    return (stored - values) / values\n", "    print((stored - values) / values)\n"), "wrong",
     "prints"),
    ("error", _E.replace("    return (stored", "    extra = ...\n    return (stored"), "wrong", "dots-left"),
    ("error", "x = 1\n", "wrong", "no-function"),
]
