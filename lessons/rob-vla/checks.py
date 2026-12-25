# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-vla: a vision-language-action model writes the actions of a robot as tokens, as RT-2 did.
One number of an action, here how far the gripper moves forward in one step (dx, from -2 to 2 cm), falls into one of
256 equal bins: the number of its bin is its token (to_token). Back from a token, the robot takes the middle of the bin
(from_token). The largest error the bins add over a recorded movement is at most half a bin (largest_error). The
figures of the idea, the slider over the number of bins, and the pictures of the learner's work. Nothing here is
random: every run gives the same."""
import contextlib
import html
import io
import math

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


# --- named values: the check's messages write them by name, the learner's code gets a plain copy -----------------------

class Named(list):
    """A list that the check's messages write by its name, such as DX. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return [copy.deepcopy(v, memo) for v in self]


# --- one number of an action, and its tokens ---------------------------------------------------------------------------

LOW, HIGH = -2.0, 2.0   # dx, how far the gripper moves forward in one step, in cm: from 2 cm back to 2 cm forward
BINS = 256              # as in RT-2: every number of an action becomes one of 256 tokens
DIMS = 7                # one action: 3 numbers for the move, 3 for the turn, 1 for the gripper
TOKENS_PER_ACTION = 8   # RT-2 adds one more: whether the task is done


def to_token(value, low, high, bins):
    value = min(max(value, low), high)
    token = int((value - low) / (high - low) * bins)
    return min(token, bins - 1)


def from_token(token, low, high, bins):
    width = (high - low) / bins
    return low + (token + 0.5) * width


def largest_error(path, low, high, bins):
    worst = 0.0
    for value in path:
        token = to_token(value, low, high, bins)
        back = from_token(token, low, high, bins)
        worst = max(worst, abs(back - value))
    return worst


def _dx() -> list:
    """dx at each of 25 steps of a gripper that reaches for a cup: it speeds up, slows down, and nearly stops at the
    end, with the small wiggles of a real recording. Rounded to a thousandth of a cm."""
    out = []
    for k in range(25):
        s = k / 24
        v = (0.04 + 1.75 * math.sin(math.pi * s) ** 2 - 0.3 * math.sin(2 * math.pi * s) ** 2 * (s > 0.75)
             + 0.05 * math.sin(16 * 0.37 * k + 1))
        out.append(round(v, 3))
    return out


DX = Named(_dx(), "DX")   # the recorded movement of the exercises and the slider
JOLT = 9.0                # one jolt when someone bumps the table: dx of 9 cm in one step, in the last question


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    errors = {b: largest_error(DX, LOW, HIGH, b) for b in STOPS}
    wide = largest_error(DX, LOW, JOLT, BINS)
    return {"width": (HIGH - LOW) / BINS, "half": (HIGH - LOW) / BINS / 2, "token_15": to_token(1.5, LOW, HIGH, BINS),
            "back_224": from_token(224, LOW, HIGH, BINS), "errors": errors,
            "fewest_under": min(b for b in STOPS if errors[b] <= LIMIT), "steps": len(DX),
            "dx_max": max(DX), "dx_min": min(DX), "wide_width": (JOLT - LOW) / BINS, "wide_error": wide,
            "unused": (JOLT - HIGH) / (JOLT - LOW), "token_07_8": to_token(0.7, LOW, HIGH, 8),
            "back_5_8": from_token(5, LOW, HIGH, 8)}


def example_lines() -> list:
    """What the worked example prints: the width of a bin and half of it, for dx from -2 to 2 cm in 256 bins; then
    the tokens per second for 8 tokens per action, at 3, 10 and 50 actions per second."""
    width = 4.0 / 256
    return [f"{width} {width / 2}"] + [f"{hz} {8 * hz}" for hz in (3, 10, 50)]


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 1) -> str:
    """A number for the text, rounded without trailing zeros: 0.0078, 224, 1.5; a decimal comma in Dutch, and a real
    minus sign."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{round(x, digits) + 0.0:g}"
    out = "0" if out in ("-0", "−0") else out
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _title(text_: str) -> str:
    return (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink-2)">'
            f'{html.escape(text_)}</div>')


def _plot(panels: list, alt: str, lang: str, height: int = 230) -> str:
    out = chart.figure(panels, alt=alt, width=330, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


_STEPS = list(range(len(DX)))


# --- the figures of the idea -------------------------------------------------------------------------------------------

# the models on the timeline: name, when (a year with its part), parameters in billions, and how far above (or below)
# the dot its label goes, in steps of ten times: the labels then keep clear of each other and of the dots
MODELS = (("RT-1", 2022.95, 0.035, 0.38), ("RT-2", 2023.55, 55.0, -0.38), ("Octo", 2024.37, 0.093, -0.4),
          ("OpenVLA", 2024.45, 7.0, 0.35), ("π0", 2024.83, 3.3, -0.4), ("GR00T N1", 2025.21, 2.2, 0.5),
          ("SmolVLA", 2025.42, 0.45, -0.4))

IDEA_TEXT = {
    "en": {
        "bins": "One number, one token",
        "alt_bins": "The range of dx from −2 to 2 cm split into 8 equal bins, numbered 0 to 7. The value 0.7 cm falls in bin 5, from 0.5 to 1 cm; back from token 5 the robot takes the middle of the bin, 0.75 cm.",
        "key_bins": "With 8 bins, each 0.5 cm wide: dx = 0.7 cm becomes token 5, and token 5 becomes 0.75 cm, the middle of its bin. RT-2 uses 256 bins.",
        "x_dx": "dx (cm per step)", "value": "0.7", "back": "0.75", "token": "token 5",
        "models": "Seven models, four years",
        "alt_models": "Vision-language-action models by date and by number of parameters, on a scale where each step is ten times more: RT-1 at the end of 2022 with 35 million, RT-2 in 2023 with 55 billion, Octo, OpenVLA and π0 in 2024, GR00T N1 and SmolVLA in 2025.",
        "key_models": "Parameters of each model in billions, on a scale where each step up is ten times more. Bigger is not always newer: SmolVLA of 2025 has 0.45 billion, RT-2 of 2023 has 55 billion.",
        "x_year": "year", "y_params": "parameters (billions)",
    },
    "nl": {
        "bins": "Eén getal, één token",
        "alt_bins": "Het bereik van dx van −2 tot 2 cm verdeeld in 8 gelijke bins, genummerd 0 tot en met 7. De waarde 0,7 cm valt in bin 5, van 0,5 tot 1 cm; terug van token 5 neemt de robot het midden van de bin, 0,75 cm.",
        "key_bins": "Met 8 bins van elk 0,5 cm breed wordt dx = 0,7 cm token 5, en wordt token 5 weer 0,75 cm, het midden van de bin. RT-2 gebruikt 256 bins.",
        "x_dx": "dx (cm per stap)", "value": "0,7", "back": "0,75", "token": "token 5",
        "models": "Zeven modellen, vier jaar",
        "alt_models": "Vision-language-action models naar datum en naar aantal parameters, op een schaal met elke stap tien keer zoveel: RT-1 eind 2022 met 35 miljoen, RT-2 in 2023 met 55 miljard, Octo, OpenVLA en π0 in 2024, GR00T N1 en SmolVLA in 2025.",
        "key_models": "Het aantal parameters van elk model in miljarden, op een schaal met elke stap omhoog tien keer zoveel. Groter is niet altijd nieuwer: SmolVLA uit 2025 heeft 0,45 miljard, RT-2 uit 2023 heeft 55 miljard.",
        "x_year": "jaar", "y_params": "parameters (miljarden)",
    },
}


def bins_html(lang: str) -> str:
    """Eight bins over the range of dx, a value that falls in bin 5, and the middle of that bin."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    p = chart.Panel(x=(-2.0, 2.0), y=(0.0, 3.0), xlabel=w["x_dx"], xticks=[-2.0, -1.0, 0.0, 1.0, 2.0], yticks=[])
    p.line([-2.0, 2.0], [1.2, 1.2], role="ink-3", width=1.2)
    for k in range(9):
        x = -2.0 + 0.5 * k
        p.line([x, x], [0.95, 1.45], role="ink-3", width=1.2)
    for k in range(8):
        p.text(-1.75 + 0.5 * k, 0.5, str(k), role="ink-3")
    p.rect(0.5, 0.95, 1.0, 1.45, role="ink", solid=False)
    p.arrow(0.7, 2.3, 0.7, 1.6, role="ink-2", width=1.6)
    p.points([0.7], [1.2], role="ink", r=4.5)
    p.text(0.7, 2.65, f'{w["value"]} → {w["token"]} → {w["back"]}', role="ink")
    return yours.figure(w["bins"], _plot([p], w["alt_bins"], lang, height=200) + _note(w["key_bins"]),
                        alt=w["alt_bins"])


def models_html(lang: str) -> str:
    """The models on a timeline, with their parameters on a log scale."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    p = chart.Panel(x=(2022.5, 2026.0), y=(0.01, 200.0), xlabel=w["x_year"], ylabel=w["y_params"], ylog=True,
                    xticks=[2023.0, 2024.0, 2025.0])
    p.points([m[1] for m in MODELS], [m[2] for m in MODELS], role="ink", r=4.5)
    for name, when, size, up in MODELS:
        p.text(when, size * 10 ** up, name, role="ink-2", halo=True)
    out = _plot([p], w["alt_models"], lang, height=240)
    return yours.figure(w["models"], out.replace(",0<", "<") + _note(w["key_models"]), alt=w["alt_models"])


# --- the slider: the number of bins ------------------------------------------------------------------------------------

STOPS = (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024)   # the stops of the slider
START_BINS = 8                                        # where the slider starts: few enough to see the steps
LIMIT = 0.05                                          # the task: no step off by more than this, in cm

EXPLORE_TEXT = {
    "en": {"title": "dx with {bins} bins", "x": "step", "y": "dx (cm)",
           "alt": "The recorded dx at 25 steps of a reach for a cup, dashed, and the value the robot gets back from the token of each step, as dots, with {bins} bins from −2 to 2 cm.",
           "key": "Dashed: the recording. Dots: back from the tokens, the middle of each bin.",
           "said": "**{bins} bins**, each {width} cm wide: back from its token, a step is off by at most {error} cm, more than 0.05 cm.",
           "under": "**{bins} bins**, each {width} cm wide: back from its token, a step is off by at most {error} cm, under 0.05 cm."},
    "nl": {"title": "dx met {bins} bins", "x": "stap", "y": "dx (cm)",
           "alt": "De opgenomen dx op 25 stappen van een beweging naar een kopje, gestreept, en de waarde terug uit het token van elke stap, als stippen, met {bins} bins van −2 tot 2 cm.",
           "key": "Gestreept: de opname. Stippen: terug uit de tokens, het midden van elke bin.",
           "said": "**{bins} bins** van elk {width} cm breed: terug uit het token zit een stap hooguit {error} cm ernaast, meer dan 0,05 cm.",
           "under": "**{bins} bins** van elk {width} cm breed: terug uit het token zit een stap hooguit {error} cm ernaast, onder 0,05 cm."},
}


def _stop(bins) -> int:
    try:
        bins = float(bins)
    except (TypeError, ValueError, OverflowError):
        bins = START_BINS
    if not math.isfinite(bins) or bins <= 0:
        bins = START_BINS if not math.isfinite(bins) else STOPS[0]
    return min(STOPS, key=lambda v: abs(math.log2(v) - math.log2(bins)))


def _fit(x: float) -> str:
    """A small number with two meaningful digits at most: 0.5, 0.016, 0.0039."""
    return f"{float(f'{x:.2g}'):g}"


def bins_said(bins, lang: str) -> str:
    bins = _stop(bins)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    error = largest_error(DX, LOW, HIGH, bins)
    width = (HIGH - LOW) / bins
    args = {"bins": bins, "width": _fit(width), "error": _fit(error)}
    if lang == "nl":
        args = {k: str(v).replace(".", ",") for k, v in args.items()}
    return w["under" if error <= LIMIT else "said"].format(**args)


def bins_frame(bins, lang: str) -> tuple:
    bins = _stop(bins)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    back = [from_token(to_token(v, LOW, HIGH, bins), LOW, HIGH, bins) for v in DX]
    p = chart.Panel(x=(0, 24), y=(-0.5, 2.5), title=w["title"].format(bins=bins), xlabel=w["x"], ylabel=w["y"],
                    xticks=[0, 8, 16, 24], yticks=[0.0, 1.0, 2.0])
    if bins <= 16:
        for k in range(bins + 1):
            edge = LOW + (HIGH - LOW) * k / bins
            if -0.5 <= edge <= 2.5:
                p.line([0, 24], [edge, edge], role="ink-3", width=0.6)
    p.line(_STEPS, list(DX), role="ink-3", width=1.6, dashed=True)
    p.points(_STEPS, [min(max(b, -0.6), 2.6) for b in back], role="ink", r=3.5)
    body = _plot([p], w["alt"].format(bins=bins), lang, height=230) + _note(w["key"])
    return body, bins_said(bins, lang)


# --- what the pictures do with the learner's function ------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make, seconds: float = PICTURE_SECONDS):
    """make() within a time limit, with what it prints thrown away; _SLOW when the time runs out, _STOPPED when it
    stops with an error."""
    from everything_ai.check import Timeout, with_time_limit
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return with_time_limit(make, max(seconds, 0.05))
    except Timeout:
        return _SLOW
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED


def _number(v):
    """v as a finite float, or None; True and False, and text such as "224", are not numbers here."""
    if isinstance(v, (bool, str, bytes)):
        return None
    try:
        out = float(v)
    except Exception:   # noqa: BLE001
        return None
    return out if math.isfinite(out) else None


def _whole(v):
    """v as an int when it is a whole number (an int, or a float such as 224.0), else None."""
    x = _number(v)
    if x is None or x != int(x) or abs(x) > 10 ** 9:
        return None
    return int(x)


def same_number(got, want) -> bool:
    """The same number within a billionth; True and False are not numbers."""
    g, w = _number(got), _number(want)
    return g is not None and w is not None and math.isclose(g, w, rel_tol=1e-9, abs_tol=1e-12)


def same_token(got, want) -> bool:
    """The same whole number: 224 and 224.0 count, 224.5 and True do not."""
    g = _whole(got)
    return g is not None and g == want


PICTURE_TEXT = {
    "en": {
        "to_token": {
            "title": "Your tokens",
            "head": "The token of dx at each of the 25 steps of DX: the course's as circles, yours as blue dots.",
            "x": "step", "y": "token",
            "none": "Your function gives no whole number yet: your tokens show here when it does.",
            "same": "All 25 tokens are right: from {lo} to {hi}, of the 256 from 0 to 255.",
            "other": "Your tokens differ from the course's at {n} of the 25 steps.",
            "outside": "Your function gives token {t}, and the vocabulary has the tokens 0 to 255.",
            "edge": "Your 25 tokens are right, but for dx = 2.0 your function gives {t}: the last bin is 255.",
        },
        "from_token": {
            "title": "Your values back",
            "head": "For each of the 25 steps of DX, how far the value back from its token lies from the recording, in cm: the course's as circles, yours as blue dots. The dashed lines are half a bin, 0.0078 cm.",
            "x": "step", "y": "error (cm)",
            "none": "Your function gives no number yet: your values show here when it does.",
            "same": "Your values are the middles of the bins: every step lies within half a bin, 0.0078 cm, of the recording.",
            "other": "Your values differ from the middles of the bins at {n} of the 25 steps, by up to {big} cm.",
        },
        "largest_error": {
            "title": "Your largest errors",
            "head": "The largest error over DX for 2 to 1024 bins, on scales where each step is a factor: the course's as circles on a line, yours as blue dots.",
            "x": "bins", "y": "largest error (cm)",
            "none": "Your function gives no number yet: your errors show here when it does.",
            "same": "The same as the course's: {e} cm for 256 bins, and every doubling of the bins halves the largest error.",
            "other": "Your function differs from the course's for {n} of the 10 numbers of bins: for 256 bins it gives {e} cm, and the course's {want} cm.",
        },
    },
    "nl": {
        "to_token": {
            "title": "Jouw tokens",
            "head": "Het token van dx op elk van de 25 stappen van DX: van de course als rondjes, van jou als blauwe stippen.",
            "x": "stap", "y": "token",
            "none": "Je functie geeft nog geen heel getal: je tokens verschijnen hier zodra je functie dat doet.",
            "same": "Alle 25 tokens kloppen: van {lo} tot {hi}, van de 256 van 0 tot en met 255.",
            "other": "Je tokens wijken op {n} van de 25 stappen af van de tokens van de course.",
            "outside": "Je functie geeft token {t}, en de vocabulary heeft de tokens 0 tot en met 255.",
            "edge": "Je 25 tokens kloppen, maar bij dx = 2,0 geeft je functie {t}: de laatste bin is 255.",
        },
        "from_token": {
            "title": "Jouw waarden terug",
            "head": "Voor elk van de 25 stappen van DX: hoe ver de waarde terug uit het token van de opname ligt, in cm. Van de course als rondjes, van jou als blauwe stippen. De gestreepte lijnen liggen op een halve bin, 0,0078 cm.",
            "x": "stap", "y": "fout (cm)",
            "none": "Je functie geeft nog geen getal: je waarden verschijnen hier zodra je functie dat doet.",
            "same": "Je waarden zijn de middens van de bins: elke stap ligt binnen een halve bin, 0,0078 cm, van de opname.",
            "other": "Je waarden wijken op {n} van de 25 stappen af van de middens van de bins, tot {big} cm.",
        },
        "largest_error": {
            "title": "Jouw grootste fouten",
            "head": "De grootste fout over DX bij 2 tot 1024 bins, op schalen met elke stap een factor: van de course als rondjes op een lijn, van jou als blauwe stippen.",
            "x": "bins", "y": "grootste fout (cm)",
            "none": "Je functie geeft nog geen getal: je fouten verschijnen hier zodra je functie dat doet.",
            "same": "Net als de course: {e} cm bij 256 bins, en elke verdubbeling van de bins halveert de grootste fout.",
            "other": "Je functie wijkt bij {n} van de 10 aantallen bins af van de course: bij 256 bins geeft je functie {e} cm, en de course {want} cm.",
        },
    },
}


def _failed(got) -> bool:
    return got is _STOPPED or got is _SLOW


def _figure(w: dict, panel, lang: str, text_: str) -> str:
    body = _plot([panel], w["head"], lang, height=220)
    return yours.figure(w["title"], _note(w["head"]) + body + _note(text_), alt=w["head"])


def _empty(w: dict, lang: str) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["head"])


def _str(x: float, lang: str) -> str:
    out = _fit(abs(x))
    out = ("−" if x < 0 else "") + out
    return out.replace(".", ",") if lang == "nl" else out


def to_token_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["to_token"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w, lang)
    got = _call(lambda: [fn(v, LOW, HIGH, BINS) for v in DX])
    if _failed(got) or not isinstance(got, list):
        return _empty(w, lang)
    mine = [_whole(g) for g in got]
    if any(m is None for m in mine):
        return _empty(w, lang)
    want = [to_token(v, LOW, HIGH, BINS) for v in DX]
    p = chart.Panel(x=(0, 24), y=(0, 255), xlabel=w["x"], ylabel=w["y"], xticks=[0, 8, 16, 24],
                    yticks=[0, 64, 128, 192, 255])
    p.points(_STEPS, want, role="ink-3", r=4.5, hollow=True)
    p.points(_STEPS, [min(max(m, -10), 265) for m in mine], role="pred", r=3)
    outside = [m for m in mine if not 0 <= m <= 255]
    differ = sum(m != t for m, t in zip(mine, want))
    if outside:
        text_ = w["outside"].format(t=outside[0])
    elif differ:
        text_ = w["other"].format(n=differ)
    else:
        edge = _call(lambda: fn(HIGH, LOW, HIGH, BINS))
        edge_token = None if _failed(edge) else _whole(edge)
        if edge_token is not None and edge_token != BINS - 1:
            text_ = w["edge"].format(t=edge_token)
        else:
            text_ = w["same"].format(lo=min(want), hi=max(want))
    return _figure(w, p, lang, text_)


def from_token_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["from_token"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w, lang)
    tokens = [to_token(v, LOW, HIGH, BINS) for v in DX]
    got = _call(lambda: [fn(t, LOW, HIGH, BINS) for t in tokens])
    if _failed(got) or not isinstance(got, list):
        return _empty(w, lang)
    mine = [_number(g) for g in got]
    if any(m is None for m in mine):
        return _empty(w, lang)
    want = [from_token(t, LOW, HIGH, BINS) for t in tokens]
    half = (HIGH - LOW) / BINS / 2
    p = chart.Panel(x=(0, 24), y=(-0.02, 0.02), xlabel=w["x"], ylabel=w["y"], xticks=[0, 8, 16, 24],
                    yticks=[-0.02, -0.01, 0.0, 0.01, 0.02])
    for edge in (-half, half):
        p.line([0, 24], [edge, edge], role="ink-3", width=1.2, dashed=True)
    p.points(_STEPS, [c - v for c, v in zip(want, DX)], role="ink-3", r=4.5, hollow=True)
    p.points(_STEPS, [min(max(m - v, -0.025), 0.025) for m, v in zip(mine, DX)], role="pred", r=3)
    differ = [abs(m - c) for m, c in zip(mine, want) if not math.isclose(m, c, rel_tol=1e-9, abs_tol=1e-12)]
    if differ:
        text_ = w["other"].format(n=len(differ), big=_str(max(differ), lang))
    else:
        text_ = w["same"]
    return _figure(w, p, lang, text_)


def largest_error_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["largest_error"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w, lang)
    got = _call(lambda: [fn(list(DX), LOW, HIGH, b) for b in STOPS])
    if _failed(got) or not isinstance(got, list):
        return _empty(w, lang)
    mine = [_number(g) for g in got]
    if any(m is None for m in mine):
        return _empty(w, lang)
    want = [largest_error(DX, LOW, HIGH, b) for b in STOPS]
    p = chart.Panel(x=(1.5, 1400), y=(0.001, 2.0), xlabel=w["x"], ylabel=w["y"], xlog=True, ylog=True,
                    xticks=[2, 8, 32, 128, 512])
    p.line(list(STOPS), want, role="ink-3", width=1.4)
    p.points(list(STOPS), want, role="ink-3", r=4.5, hollow=True)
    shown = [(b, min(max(m, 0.0011), 1.9)) for b, m in zip(STOPS, mine)]
    p.points([b for b, _ in shown], [m for _, m in shown], role="pred", r=3)
    differ = sum(not math.isclose(m, c, rel_tol=1e-9, abs_tol=1e-12) for m, c in zip(mine, want))
    at = STOPS.index(BINS)
    if differ:
        text_ = w["other"].format(n=differ, e=_str(mine[at], lang), want=_str(want[at], lang))
    else:
        text_ = w["same"].format(e=_str(want[at], lang))
    return _figure(w, p, lang, text_)


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["to_token", "from_token", "largest_error", "range"]

_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


def _short(v) -> str:
    """A number as Python writes it, a float rounded to seven decimals: 224, -2.0, 1.5078125, 0.0069375."""
    if isinstance(v, int):
        out = str(v)
        return out if len(out) <= 20 else out[:20] + "…"
    out = repr(round(v, 7) + 0.0) if abs(v) < 1e15 else f"{v:g}"
    return "0.0" if out == "-0.0" else out


def _code(v, depth: int = 0) -> str:
    """A value the way code writes it, numbers rounded to seven decimals."""
    if depth > 4:
        return "…"
    if isinstance(v, Named):
        return v.name
    if isinstance(v, str):
        return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(v, bool) or v is None:
        return "None" if v is None else repr(bool(v))
    if isinstance(v, int):
        return _short(v)
    if isinstance(v, float):
        return _short(v) if math.isfinite(v) else repr(v)
    if isinstance(v, tuple):
        inner = ", ".join(_code(x, depth + 1) for x in v[:8])
        return "(" + inner + ("," if len(v) == 1 else "") + ")"
    if isinstance(v, list):
        return "[" + ", ".join(_code(x, depth + 1) for x in v[:6]) + (", …" if len(v) > 6 else "") + "]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `224`, `1.5078125`, `None`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


def _missing_error(e) -> bool:
    return isinstance(e, TypeError) and "missing" in str(e) and "argument" in str(e)


# exercise 1: to_token, dx = 1.5 cm in 256 bins from -2 to 2 cm first
TO_TOKEN_CASES = [(1.5, LOW, HIGH, BINS), (2.0, LOW, HIGH, BINS), (LOW, LOW, HIGH, BINS), (5.0, LOW, HIGH, BINS),
                  (-3.0, LOW, HIGH, BINS), (0.5, 0.0, 1.0, 4), (0.25, 0.0, 1.0, 4), (0.7, LOW, HIGH, 8),
                  (-0.01, LOW, HIGH, BINS)]
_T_START = ("def to_token(value, low, high, bins):\n"
            "    # value: one number of an action; low and high: its range; bins: how many tokens there are\n"
            "    value = min(max(value, low), high)\n"
            "    token = int(...)\n"
            "    return min(token, ...)\n")


def _t(part: str = "(value - low) / (high - low) * bins", last: str = "bins - 1") -> str:
    out = _T_START.replace("    token = int(...)\n", f"    token = int({part})\n", 1)
    return out.replace("    return min(token, ...)\n", f"    return min(token, {last})\n", 1)


_T = _t()
_T_NO_LOW = _t(part="value / (high - low) * bins")
_T_HIGH = _t(part="(value - low) / high * bins")
_T_MINUS_ONE = _t(part="(value - low) / (high - low) * (bins - 1)")
_T_EDGE = _t(last="bins")

# exercise 2: from_token, token 224 back to a number first
FROM_TOKEN_CASES = [(224, LOW, HIGH, BINS), (0, LOW, HIGH, BINS), (255, LOW, HIGH, BINS), (5, LOW, HIGH, 8),
                    (2, 0.0, 1.0, 4), (0, 0.0, 10.0, 10), (128, LOW, HIGH, BINS)]
_F_START = ("def from_token(token, low, high, bins):\n"
            "    # token: a whole number from 0 to bins - 1; low and high: the range of the number\n"
            "    width = ...\n"
            "    return low + ... * width\n")


def _f(width: str = "(high - low) / bins", where: str = "(token + 0.5)") -> str:
    out = _F_START.replace("    width = ...\n", f"    width = {width}\n", 1)
    return out.replace("    return low + ... * width\n", f"    return low + {where} * width\n", 1)


_F = _f()
_F_LEFT = _f(where="token")
_F_RIGHT = _f(where="(token + 1)")
_F_BRACKETS = _f(where="token + 0.5")
_F_MINUS_ONE = _f(width="(high - low) / (bins - 1)")
_F_NO_LOW = _f(width="high / bins")

# exercise 3: largest_error, the recorded movement DX in 256 bins first
ERROR_CASES = [(DX, LOW, HIGH, BINS), ([0.3, -0.3], -1.0, 1.0, 4), ([5.0], LOW, HIGH, BINS), ([0.1, 0.9], 0.0, 1.0, 10),
               ([], LOW, HIGH, BINS), (DX, LOW, HIGH, 8), (DX, LOW, JOLT, BINS)]
_E_START = ("def largest_error(path, low, high, bins):\n"
            "    # path: the values of one number over a movement; low, high, bins: as in to_token\n"
            "    worst = 0.0\n"
            "    for value in path:\n"
            "        token = to_token(value, low, high, bins)\n"
            "        back = ...\n"
            "        worst = max(worst, ...)\n"
            "    return worst\n")


def _e(back: str = "from_token(token, low, high, bins)", error: str = "abs(back - value)") -> str:
    out = _E_START.replace("        back = ...\n", f"        back = {back}\n", 1)
    return out.replace("        worst = max(worst, ...)\n", f"        worst = max(worst, {error})\n", 1)


_E = _e()
_E_SIGNED = _e(error="back - value")
_E_TOKEN = _e(error="abs(token - value)")
_E_VALUE_IN = _e(back="from_token(value, low, high, bins)")

EXERCISES = {
    "to_token": FunctionBox(
        name="to_token",
        picture=to_token_picture,
        function="to_token",
        names={},
        start=_T_START,
        solution=_T,
        show=show_value,
        compare=same_token,
        visible=TO_TOKEN_CASES[:1],
        hidden=TO_TOKEN_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-low", wrong=_T_NO_LOW,
                    en="`{call}` gives {got}, and it should give {want}: you count the bins from 0, and the range starts at `low`, at −2 cm. How far does 1.5 lie above `low`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de bins vanaf 0, en het bereik begint bij `low`, op −2 cm. Hoe ver ligt 1,5 boven `low`?"),
            Mistake("high", wrong=_T_HIGH,
                    en="`{call}` gives {got}, and it should give {want}: you divide by `high`, and the range is `high - low` wide, 4 cm. What part of the range lies below `value`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt door `high`, en het bereik is `high - low` breed, 4 cm. Welk deel van het bereik ligt onder `value`?"),
            Mistake("minus-one", wrong=_T_MINUS_ONE,
                    en="`{call}` gives {got}, and it should give {want}: you split the range into `bins - 1` bins, one too few. The range has `bins` bins of the same width: by what do you multiply the part of the range?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je verdeelt het bereik in `bins - 1` bins, één te weinig. Het bereik heeft `bins` bins van dezelfde breedte: waarmee vermenigvuldig je het deel van het bereik?"),
            Mistake("edge", wrong=_T_EDGE,
                    en="`{call}` gives {got}, and it should give {want}: for `value` equal to `high`, your token is `bins`, one past the last bin. The tokens run from 0 to `bins - 1`: which is the last?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij een `value` gelijk aan `high` is je token `bins`, één voorbij de laatste bin. De tokens lopen van 0 tot en met `bins - 1`: welke is de laatste?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: how many bins `value` lies above `low`, and the last token.",
                      "nl": "Vervang de twee keer `...`: hoeveel bins `value` boven `low` ligt, en het laatste token."},
            "arguments": {"en": "The check calls `{call}`, with a number, a range and a number of bins, and the `def` line of your function has another number of names between its parentheses. Can you keep `(value, low, high, bins)`?",
                          "nl": "De check roept `{call}` aan, met een getal, een bereik en een aantal bins, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(value, low, high, bins)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the part of the range below `value`, `(value - low) / (high - low)`, multiplied by `bins`, and is the last token `bins - 1`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Wordt het deel van het bereik onder `value`, `(value - low) / (high - low)`, vermenigvuldigd met `bins`, en is het laatste token `bins - 1`?"},
            "almost": {"en": "Right for 1.5 cm. But `{call}` gives {got}, and it should give {want}. Does your function use the `value`, `low`, `high` and `bins` it gets?",
                       "nl": "Goed voor 1,5 cm. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `value`, `low`, `high` en `bins` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a token, a whole number. Does it still end with `return min(token, ...)`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een token zijn, een heel getal. Eindigt je functie nog met `return min(token, ...)`?"},
            "correct": {"en": "Right: 1.5 cm lies 3.5 cm above −2, which is 224 bins of 1/64 cm, so its token is 224. The check also tried the edges of the range, numbers outside it, and a range from 0 to 1 in 4 bins.",
                        "nl": "Goed: 1,5 cm ligt 3,5 cm boven −2, en dat zijn 224 bins van 1/64 cm: het token is 224. De check probeerde ook de randen van het bereik, getallen erbuiten, en een bereik van 0 tot 1 in 4 bins."},
        },
    ),
    "from_token": FunctionBox(
        name="from_token",
        picture=from_token_picture,
        function="from_token",
        names={},
        start=_F_START,
        solution=_F,
        show=show_value,
        compare=same_number,
        visible=FROM_TOKEN_CASES[:1],
        hidden=FROM_TOKEN_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("left", wrong=_F_LEFT,
                    en="`{call}` gives {got}, and it should give {want}: your number is the left edge of the bin, so every number comes back too small, by up to a whole bin. Where does the middle of bin `token` lie, counted in bins from `low`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je getal is de linkerrand van de bin, en elk getal komt dan te klein terug, tot een hele bin. Waar ligt het midden van bin `token`, geteld in bins vanaf `low`?"),
            Mistake("right", wrong=_F_RIGHT,
                    en="`{call}` gives {got}, and it should give {want}: your number is the right edge of the bin, so every number comes back too large. The middle lies between the left edge, `token`, and the right edge: how far from the left?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je getal is de rechterrand van de bin, en elk getal komt dan te groot terug. Het midden ligt tussen de linkerrand, `token`, en de rechterrand: hoe ver van links?"),
            Mistake("brackets", wrong=_F_BRACKETS,
                    en="`{call}` gives {got}, and it should give {want}: Python multiplies before it adds, so only the 0.5 is multiplied by `width`, and `token` is added as a whole number of cm. What keeps `token + 0.5` together?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: Python vermenigvuldigt eerst en telt pas daarna op. Alleen de 0,5 gaat dan keer `width`, en `token` telt mee als een heel aantal cm. Wat houdt `token + 0.5` bij elkaar?"),
            Mistake("minus-one", wrong=_F_MINUS_ONE,
                    en="`{call}` gives {got}, and it should give {want}: your bins are `(high - low) / (bins - 1)` wide, a little too wide, so the error grows toward the top of the range. Into how many bins does `to_token` split the range?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je bins zijn `(high - low) / (bins - 1)` breed, iets te breed, en de fout groeit naar de bovenkant van het bereik. In hoeveel bins verdeelt `to_token` het bereik?"),
            Mistake("no-low", wrong=_F_NO_LOW,
                    en="`{call}` gives {got}, and it should give {want}: your width is `high / bins`, and the range from −2 to 2 cm is `high - low` wide, 4 cm. How wide is the whole range?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je breedte is `high / bins`, en het bereik van −2 tot 2 cm is `high - low` breed, 4 cm. Hoe breed is het hele bereik?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: how wide one bin is, and how many bins from `low` the middle of bin `token` lies.",
                      "nl": "Vervang de twee keer `...`: hoe breed één bin is, en hoeveel bins vanaf `low` het midden van bin `token` ligt."},
            "arguments": {"en": "The check calls `{call}`, with a token, a range and a number of bins, and the `def` line of your function has another number of names between its parentheses. Can you keep `(token, low, high, bins)`?",
                          "nl": "De check roept `{call}` aan, met een token, een bereik en een aantal bins, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(token, low, high, bins)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `width` the range divided by `bins`, and does the middle of bin `token` lie `(token + 0.5)` bins above `low`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `width` het bereik gedeeld door `bins`, en ligt het midden van bin `token` `(token + 0.5)` bins boven `low`?"},
            "almost": {"en": "Right for token 224. But `{call}` gives {got}, and it should give {want}. Does your function use the `token`, `low`, `high` and `bins` it gets?",
                       "nl": "Goed voor token 224. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `token`, `low`, `high` en `bins` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number in cm. Does it still end with `return low + ... * width`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal in cm zijn. Eindigt je functie nog met `return low + ... * width`?"},
            "correct": {"en": "Right: token 224 comes back as 1.5078125 cm, the middle of the bin from 1.5 to 1.515625 cm, so 1.5 cm comes back 0.0078 cm too large. The check also turned back the first and the last token, and tokens of other ranges.",
                        "nl": "Goed: token 224 komt terug als 1,5078125 cm, het midden van de bin van 1,5 tot 1,515625 cm, en 1,5 cm komt dan 0,0078 cm te groot terug. De check zette ook het eerste en het laatste token terug, en tokens van andere bereiken."},
        },
    ),
    "largest_error": FunctionBox(
        name="largest_error",
        picture=largest_error_picture,
        function="largest_error",
        names={"to_token": to_token, "from_token": from_token},
        start=_E_START,
        solution=_E,
        show=show_value,
        compare=same_number,
        visible=ERROR_CASES[:1],
        hidden=ERROR_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("missing", error=_missing_error,
                    en="With `{call}`, your function stops: a function of the course gets fewer arguments than it needs. `from_token` takes four: the token, `low`, `high` and `bins`. Which are missing?",
                    nl="Met `{call}` stopt je functie: een functie van de course krijgt minder argumenten dan nodig. `from_token` neemt er vier: het token, `low`, `high` en `bins`. Welke ontbreken?"),
            Mistake("signed", wrong=_E_SIGNED,
                    en="`{call}` gives {got}, and it should give {want}: you keep only the errors where `back` lies above `value`, and the largest error of `DX` lies below it, at −0.0069 cm. An error of 0.0069 cm too little counts as much as one too much: what makes both positive?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt alleen de fouten over met `back` boven `value`, en de grootste fout van `DX` ligt eronder, op −0,0069 cm. Een fout van 0,0069 cm te weinig telt even zwaar als 0,0069 cm te veel: wat maakt beide positief?"),
            Mistake("token", wrong=_E_TOKEN,
                    en="`{call}` gives {got}, and it should give {want}: you compare `token`, a bin number such as 224, with `value`, a number in cm. Which number in cm does the robot get back from `token`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt `token`, het nummer van een bin zoals 224, met `value`, een getal in cm. Welk getal in cm krijgt de robot terug uit `token`?"),
            Mistake("value-in", wrong=_E_VALUE_IN,
                    en="`{call}` gives {got}, and it should give {want}: you give `from_token` the number `value` itself, and it takes a token. Which line turned `value` into a token?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft `from_token` het getal `value` zelf, en `from_token` neemt een token. Welke regel maakte van `value` een token?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the number back from `token`, and the error of this step, the same above and below `value`.",
                      "nl": "Vervang de twee keer `...`: het getal terug uit `token`, en de fout van deze stap, even groot boven als onder `value`."},
            "arguments": {"en": "The check calls `{call}`, with a movement, a range and a number of bins, and the `def` line of your function has another number of names between its parentheses. Can you keep `(path, low, high, bins)`?",
                          "nl": "De check roept `{call}` aan, met een beweging, een bereik en een aantal bins, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(path, low, high, bins)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `back` equal to `from_token(token, low, high, bins)`, and is the error of a step `abs(back - value)`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `back` gelijk aan `from_token(token, low, high, bins)`, en is de fout van een stap `abs(back - value)`?"},
            "almost": {"en": "Right for `DX` in 256 bins. But `{call}` gives {got}, and it should give {want}. Does your function use the `path`, `low`, `high` and `bins` it gets?",
                       "nl": "Goed voor `DX` in 256 bins. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `path`, `low`, `high` en `bins` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number in cm. Does it still end with `return worst`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal in cm zijn. Eindigt je functie nog met `return worst`?"},
            "correct": {"en": "Right: over the 25 steps of `DX`, the tokens add at most 0.0069 cm, less than half a bin, 0.0078 cm. The check also tried a movement with a step outside the range, which adds 3 cm, an empty movement, and `DX` in 8 bins: 0.245 cm.",
                        "nl": "Goed: over de 25 stappen van `DX` voegen de tokens hooguit 0,0069 cm toe, minder dan een halve bin, 0,0078 cm. De check probeerde ook een beweging met een stap buiten het bereik, goed voor 3 cm, een lege beweging, en `DX` in 8 bins: 0,245 cm."},
        },
    ),
}

CASES = [
    ("to_token", _T_START, "empty", None),
    ("to_token", _T, "correct", None),
    ("to_token", _T_NO_LOW, "wrong", "no-low"),
    ("to_token", _T_HIGH, "wrong", "high"),
    ("to_token", _T_MINUS_ONE, "wrong", "minus-one"),
    ("to_token", _T_EDGE, "wrong", "edge"),
    ("to_token", _t(last="..."), "wrong", "dots-left"),
    ("to_token", "def to_token(value, low, high, bins):\n"
                 "    if value <= low:\n"
                 "        return 0\n"
                 "    if value >= high:\n"
                 "        return bins - 1\n"
                 "    return int((value - low) * bins / (high - low))\n", "correct", None),
    ("to_token", "def to_token(value, low, high, bins):\n    return 224\n", "almost", None),
    ("from_token", _F_START, "empty", None),
    ("from_token", _F, "correct", None),
    ("from_token", _F_LEFT, "wrong", "left"),
    ("from_token", _F_RIGHT, "wrong", "right"),
    ("from_token", _F_BRACKETS, "wrong", "brackets"),
    ("from_token", _F_MINUS_ONE, "wrong", "minus-one"),
    ("from_token", _F_NO_LOW, "wrong", "no-low"),
    ("from_token", _f(where="..."), "wrong", "dots-left"),
    ("from_token", "def from_token(token, low, high, bins):\n"
                   "    left = low + token * (high - low) / bins\n"
                   "    right = low + (token + 1) * (high - low) / bins\n"
                   "    return (left + right) / 2\n", "correct", None),
    ("from_token", "def from_token(token, low, high, bins):\n    return 1.5078125\n", "almost", None),
    ("largest_error", _E_START, "empty", None),
    ("largest_error", _E, "correct", None),
    ("largest_error", _E_SIGNED, "wrong", "signed"),
    ("largest_error", _E_TOKEN, "wrong", "token"),
    ("largest_error", _E_VALUE_IN, "wrong", "value-in"),
    ("largest_error", _e(back="from_token(token)"), "error", "missing"),
    ("largest_error", _e(error="..."), "wrong", "dots-left"),
    ("largest_error", _e(error="abs(value - back)"), "correct", None),
    ("largest_error", "def largest_error(path, low, high, bins):\n"
                      "    errors = [abs(from_token(to_token(v, low, high, bins), low, high, bins) - v) for v in path]\n"
                      "    return max(errors, default=0.0)\n", "correct", None),
    ("largest_error", "def largest_error(path, low, high, bins):\n    return 0.0069375\n", "almost", None),
]
