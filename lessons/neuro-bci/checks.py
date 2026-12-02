# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson neuro-bci: average takes the mean of many noisy pieces of EEG, one per flash, so that the P300
stands out, and bits counts the information in one choice of a brain-computer interface.

Sources, read for this lesson:
- J. R. Wolpaw, N. Birbaumer, D. J. McFarland, G. Pfurtscheller and T. M. Vaughan, "Brain-computer interfaces for
  communication and control", Clinical Neurophysiology 113 (2002) 767-791 (a PDF on classes.engineering.wustl.edu):
  "A BCI is a communication system in which messages or commands that an individual sends to the external world do
  not pass through the brain's normal output pathways of peripheral nerves and muscles."; "Current BCIs have maximum
  information transfer rates up to 10–25 bits/min."; the caption of its Figure 4 gives the bits per trial, B = log2 N
  + P log2 P + (1 - P) log2[(1 - P)/(N - 1)], "if a trial has N possible choices" and "if the probability (P) that the
  desired choice will actually be selected is always the same", after Pierce (1980) "and originally from Shannon and
  Weaver, 1964". On the P300: "Infrequent or particularly significant auditory, visual, or somatosensory stimuli, when
  interspersed with frequent or routine stimuli, typically evoke in the EEG over parietal cortex a positive peak at
  about 300 ms". On rhythms: "primary sensory or motor cortical areas often display 8–12 Hz EEG activity"; "Movement
  or preparation for movement is typically accompanied by a decrease in mu and beta rhythms, particularly
  contralateral to the movement."
- D. J. McFarland, W. A. Sarnacki and J. R. Wolpaw, "Brain-computer interface (BCI) operation: optimizing information
  transfer rates", Biological Psychology 63 (2003) 237-251 (a PDF on neurotechcenter.org): "where N is the number of
  possible targets, and P is the probability that the target is hit."; "Bit rate or bits/min, can then be computed by
  dividing B by the trial duration in min."
- L. A. Farwell and E. Donchin, "Talking off the top of your head: toward a mental prosthesis utilizing event-related
  brain potentials", Electroencephalography and Clinical Neurophysiology 70 (1988) 510-523 (the abstract on
  digitalcommons.usf.edu): "This detection is achieved by repeatedly flashing rows and columns of the matrix.";
  "When the elements containing the chosen character are flashed, a P300 is elicited," "and it is this P300 that
  is detected by the computer."; "subjects can communicate 12.0 bits, or 2.3 characters, per min."
- J. Pan and others, "Advances in P300 brain-computer interface spellers", Frontiers in Human Neuroscience 16 (2022)
  1077717: "The paradigm was a matrix with six rows and columns (row-column paradigm, RCP)".
- S. Sutton, M. Braren, J. Zubin and E. R. John, "Evoked-Potential Correlates of Stimulus Uncertainty", Science 150
  (1965) 1187-1188 (the abstract on scilit.com): "which reaches peak amplitude at about 300 milliseconds".
- G. F. Woodman, "A brief introduction to the use of event-related potentials in studies of perception and
  attention", Attention, Perception, & Psychophysics 72 (2010) 2031-2046: the components are "embedded in the
  background EEG, which is at least an order of magnitude larger."
- D. Talsma, "Auto-adaptive averaging", Psychophysiology 45 (2008) 216-228: "Ideally, if the ERP signal is constant,
  the signal-to-noise ratio of the average improves by the square root of the number of trials included in the
  average".
- D. Zhu, J. Bieger, G. Garcia Molina and R. M. Aarts, "A survey of stimulation methods used in SSVEP-based BCIs",
  Computational Intelligence and Neuroscience (2010) 702357: looking at a flickering light gives oscillations in the
  EEG, especially over the primary visual cortex, "matching the frequency or harmonics of that RVS".
- G. Pfurtscheller, C. Brunner, A. Schlögl and F. H. Lopes da Silva, "Mu rhythm (de)synchronization and EEG
  single-trial classification of different motor imagery tasks", NeuroImage 31 (2006) 153-159: "Such a mu ERD was
  found in all subjects during right and left hand motor imagery with a clear contralateral dominance."
- J. J. Vidal, "Toward Direct Brain-Computer Communication", Annual Review of Biophysics and Bioengineering 2 (1973)
  157-180 (the title only).
- F. R. Willett and others, "A high-performance speech neuroprosthesis", Nature 620 (2023) 1031-1036 (the abstract on
  ideas.repec.org): the participant "can no longer speak intelligibly owing to amyotrophic lateral sclerosis";
  "decoded at 62 words per minute, which is 3.4 times as fast as the previous record"; it "begins to approach the
  speed of natural conversation (160 words per minute)".

The EEG pieces, with their P300 and noise, and the speller with its accuracy per round are made up. The noise is
smaller than in a real EEG, so that 64 flashes are enough to show the idea. The pieces come from
np.random.default_rng(60). Learner text in the pictures goes through html.escape.
"""
import ast
import html
import math

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "neuro-bci"
LANGS = ("en", "nl")


# ======== the course's own average, bits and made-up recordings =======================================================

def average(trials):
    trials = np.array(trials)
    return trials.mean(axis=0)


def bits(n, p):
    if p == 1:
        return np.log2(n)
    miss = (1 - p) * np.log2((1 - p) / (n - 1))
    return np.log2(n) + p * np.log2(p) + miss


# The picture of Exercise 1, made up: a piece of EEG after each of 64 flashes, at 25 moments from 0 to 600 ms. After
# a flash of the row with the chosen letter, a bump of 8 microvolts rises around 300 ms; after a flash of another row,
# there is none. Both have noise that swings about 10 microvolts, less than in a real EEG.
TIMES = list(range(0, 625, 25))
PEAK, WIDTH, SIZE = 300, 60, 8.0
NOISE = 10.0
FLASHES = 64
COUNTS = [1, 4, 16, 64]
SHAPE = np.array([SIZE * math.exp(-((t - PEAK) / WIDTH) ** 2 / 2) for t in TIMES])
_RNG = np.random.default_rng(60)
CHOSEN = SHAPE + _RNG.normal(0, NOISE, (FLASHES, len(TIMES)))
OTHER = _RNG.normal(0, NOISE, (FLASHES, len(TIMES)))


def averages(fn=None) -> list:
    """For each count in COUNTS, the average of the first pieces of the chosen row and of another row, made with fn
    (the course's average when None)."""
    fn = fn or average
    return [(fn(CHOSEN[:k].copy()), fn(OTHER[:k].copy())) for k in COUNTS]


# The picture of Exercise 2, made up: a speller with 36 letters. In each round, the 6 rows and 6 columns each flash
# once, 0.2 seconds per flash, and each letter starts with a pause of 3 seconds. More rounds make fewer mistakes.
LETTERS = 36
ROUNDS = list(range(1, 11))
ACCURACY = [0.30, 0.50, 0.64, 0.74, 0.81, 0.86, 0.90, 0.93, 0.95, 0.96]
FLASH_MS = 200
PAUSE = 3


def seconds(rounds: int) -> float:
    """The time for one letter with this many rounds."""
    return PAUSE + rounds * 12 * FLASH_MS / 1000


def per_minute(fn=None) -> list:
    """The bits per minute for each number of rounds, with the bits of fn (the course's bits when None)."""
    fn = fn or bits
    return [fn(LETTERS, p) * 60 / seconds(k) for k, p in zip(ROUNDS, ACCURACY)]


def numbers() -> dict:
    """The numbers the text uses."""
    rates = per_minute()
    best = max(range(len(rates)), key=lambda i: rates[i])
    return {
        "example": [float(np.log2(n)) for n in (2, 4, 36)],
        "perfect_minute": round(float(np.log2(36)) * 6, 1),
        "noise": [NOISE / math.sqrt(k) for k in COUNTS],
        "best": (ROUNDS[best], round(float(rates[best]), 1)),
        "first": round(float(rates[0]), 1),
        "last": round(float(rates[-1]), 1),
        "speller_a": round(float(bits(36, 0.8)) * 6, 1),
        "speller_b": round(float(bits(2, 1)) * 30, 1),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:560px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_MONO = "var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", font: str = "") -> str:
    family = f"font-family:{font};" if font else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="{family}font-size:{size}px;'
            f'font-weight:{weight};fill:{fill}">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none", dash: str = "", rx: float = 3) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="{rx:.0f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2{dashed}"/>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-ink-2)", width: float = 1.2,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


IDEA_TEXT = {
    "en": {
        "grid": "flash rows and columns",
        "one": "one flash",
        "many": "average of 64 flashes",
        "ms": "ms after the flash",
        "alt": "Left: a grid of six by six characters, A to Z, 1 to 9 and an underscore, with the third row lit up and "
               "the letter P inside a circle. Right: two pieces of EEG on the same scale, from 0 to 600 milliseconds "
               "after a flash, with a line at 300 milliseconds. After one flash, the line swings wildly; the average "
               "of 64 flashes is calm, with a small bump at 300 milliseconds.",
    },
    "nl": {
        "grid": "rijen en kolommen lichten op",
        "one": "één flits",
        "many": "gemiddelde van 64 flitsen",
        "ms": "ms na de flits",
        "alt": "Links: een rooster van zes bij zes tekens, A tot en met Z, 1 tot en met 9 en een liggend streepje, "
               "met de derde rij opgelicht en de letter P in een cirkel. Rechts: twee stukken EEG op dezelfde schaal, "
               "van 0 tot 600 milliseconden na een flits, met een lijn bij 300 milliseconden. Na één flits slingert "
               "de lijn wild heen en weer; het gemiddelde van 64 flitsen is rustig, met een kleine bult bij 300 "
               "milliseconden.",
    },
}

GRID = ["ABCDEF", "GHIJKL", "MNOPQR", "STUVWX", "YZ1234", "56789_"]
_LIT_ROW, _CHOSEN_COL = 2, 3          # the row lit up, and the column of the chosen letter P
_SPAN = 24.0                          # the pictures show the EEG from -24 to 24 microvolts


def _trace(values, x0: float, x1: float, mid: float, half: float, stroke: str, width: float, dash: str = "") -> str:
    """A piece of EEG as a line, from TIMES[0] at x0 to TIMES[-1] at x1, clipped to the span."""
    pts = []
    for t, v in zip(TIMES, values):
        x = x0 + (t - TIMES[0]) / (TIMES[-1] - TIMES[0]) * (x1 - x0)
        y = mid - max(-_SPAN, min(_SPAN, float(v))) / _SPAN * half
        pts.append(f"{x:.1f},{y:.1f}")
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<polyline points="{" ".join(pts)}" style="fill:none;stroke:{stroke};stroke-width:{width}'
            f'{dashed};stroke-linejoin:round"/>')


def idea_picture(lang: str) -> str:
    """The grid of a speller with one row lit up, and one piece of EEG beside the average of 64 (ink only)."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(74, 11, w["grid"], 7, 600, ink2, "middle")]
    cw, ch, gx, gy = 21.0, 17.0, 11.0, 20.0
    parts.append(_rect(gx - 2, gy + _LIT_ROW * ch, 6 * cw + 4, ch, "var(--ea-inset)", ink2, rx=2))
    for r, row in enumerate(GRID):
        for c, letter in enumerate(row):
            chosen = r == _LIT_ROW and c == _CHOSEN_COL
            parts.append(_t(gx + c * cw + cw / 2, gy + r * ch + 12, letter, 8.5, 700 if chosen else 400, ink, "middle",
                            _MONO))
    cx, cy = gx + _CHOSEN_COL * cw + cw / 2, gy + _LIT_ROW * ch + ch / 2 + 0.5
    parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="7.5" style="fill:none;stroke:{ink};stroke-width:1.2"/>')
    x0, x1 = 172.0, 318.0
    for k, (label, values, mid) in enumerate(((w["one"], CHOSEN[0], 44.0), (w["many"], CHOSEN.mean(axis=0), 104.0))):
        parts.append(_t(x0, mid - 26, label, 7, 600, ink2))
        parts.append(_line(x0, mid, x1, mid, "var(--ea-line)", 0.8))
        parts.append(_trace(values, x0, x1, mid, 26.0, ink if k else ink2, 1.3 if k else 1.0))
    x300 = x0 + 300 / 600 * (x1 - x0)
    parts.append(_line(x300, 16, x300, 130, ink3, 0.8))
    for t in (0, 300, 600):
        parts.append(_t(x0 + t / 600 * (x1 - x0), 140, str(t), 6.5, 400, ink2, "middle"))
    parts.append(_t((x0 + x1) / 2, 150, w["ms"], 6.5, 400, ink2, "middle"))
    return _svg(154, w["alt"], parts)
_STOPPED = object()   # what _call gives for a function that stopped with an error
PICTURE_SECONDS = 3   # what the learner's function gets for each picture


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


YOURS_TEXT = {
    "en": {
        "average": {
            "title": "Your average() over more and more flashes",
            "intro": "Each panel is your `average` of the first 1, 4, 16 or 64 made-up pieces of EEG: after a flash of "
                     "the row with the chosen letter, and after a flash of another row. Only the chosen row has a bump "
                     "at 300 ms, hidden in noise.",
            "none": "Once your `average` gives back one number for each of the 25 moments, the averages appear here.",
            "right": "Right: after one flash, the bump drowns in the noise; after 64, the noise is 8 times smaller, "
                     "the square root of 64, and the bump at 300 ms stands out. How many flashes would make the noise "
                     "16 times smaller?",
            "off": "Your averages, the solid lines, differ from the course's average of the chosen row, the dashed "
                   "line. Does your `average` give one mean for each moment, over all the flashes?",
        },
        "bits": {
            "title": "Your bits() in a made-up speller",
            "intro": "A made-up speller with 36 letters flashes each of its 6 rows and 6 columns once per round, 0.2 "
                     "seconds per flash, after a pause of 3 seconds per letter. More rounds make fewer mistakes, but "
                     "take longer. The dots are bits per minute, from your `bits` times the letters per minute.",
            "none": "Once your `bits` gives back a number every time, the bits per minute appear here.",
            "right": "Right: with 1 round the speller makes too many mistakes, with 10 it is too slow, and 4 rounds "
                     "give the most: 14.3 bits per minute. What would happen to the best number of rounds if the "
                     "pause were longer?",
            "off": "Your bits per minute, the solid line, differ from the course's, the dashed line. Do the misses "
                   "in your `bits` spread over the `n - 1` wrong options?",
        },
        "flashes": ["1 flash", "4 flashes", "16 flashes", "64 flashes"],
        "chosen": "chosen row",
        "other": "other row",
        "ms": "300 ms",
        "rounds": "rounds per letter",
        "right_share": "right",
        "per_minute": "bits per minute",
        "best": "best: {rounds} rounds, {value} bits per minute",
        "best_one": "best: 1 round, {value} bits per minute",
        "alt_average": "your average of the chosen row at 300 ms after 1, 4, 16 and 64 flashes: {values}",
        "alt_bits": "the bits per minute from your bits for 1 to 10 rounds: {values}",
    },
    "nl": {
        "average": {
            "title": "Je average() over steeds meer flitsen",
            "intro": "Elk vak is je `average` van de eerste 1, 4, 16 of 64 verzonnen stukken EEG: na een flits van "
                     "de rij met de gekozen letter, en na een flits van een andere rij. Alleen bij de gekozen rij "
                     "zit er een bult bij 300 ms in de ruis verstopt.",
            "none": "Zodra je `average` voor elk van de 25 momenten één getal teruggeeft, verschijnen hier de "
                    "gemiddelden.",
            "right": "Goed: na één flits verdrinkt de bult in de ruis; na 64 flitsen is de ruis 8 keer zo klein, de "
                     "wortel uit 64, en steekt de bult bij 300 ms erbovenuit. Hoeveel flitsen maken de ruis 16 keer "
                     "zo klein?",
            "off": "Je gemiddelden, de doorgetrokken lijnen, wijken af van het gemiddelde van de course voor de "
                   "gekozen rij, de gestippelde lijn. Geeft je `average` voor elk moment één gemiddelde, over alle "
                   "flitsen?",
        },
        "bits": {
            "title": "Je bits() in een verzonnen speller",
            "intro": "Een verzonnen speller met 36 letters laat elke ronde elk van de 6 rijen en 6 kolommen één keer "
                     "oplichten, 0,2 seconde per flits, na een pauze van 3 seconden per letter. Meer rondes geven "
                     "minder fouten, maar duren langer. De stippen zijn bits per minuut: je `bits` maal het aantal "
                     "letters per minuut.",
            "none": "Zodra je `bits` elke keer een getal teruggeeft, verschijnen hier de bits per minuut.",
            "right": "Goed: met 1 ronde maakt de speller te veel fouten, met 10 rondes is de speller te traag, en 4 "
                     "rondes geven de meeste bits: 14,3 per minuut. Wat gebeurt er met het beste aantal rondes bij een "
                     "langere pauze?",
            "off": "Je bits per minuut, de doorgetrokken lijn, wijken af van de course, de gestippelde lijn. Verdeel "
                   "je in `bits` de missers over de `n - 1` foute opties?",
        },
        "flashes": ["1 flits", "4 flitsen", "16 flitsen", "64 flitsen"],
        "chosen": "gekozen rij",
        "other": "andere rij",
        "ms": "300 ms",
        "rounds": "rondes per letter",
        "right_share": "goed",
        "per_minute": "bits per minuut",
        "best": "best: {rounds} rondes, {value} bits per minuut",
        "best_one": "best: 1 ronde, {value} bits per minuut",
        "alt_average": "je gemiddelde van de gekozen rij bij 300 ms na 1, 4, 16 en 64 flitsen: {values}",
        "alt_bits": "de bits per minuut uit je bits voor 1 tot en met 10 rondes: {values}",
    },
}


def _close(a: float, b: float) -> bool:
    return abs(a - b) <= 1e-6 * max(1.0, abs(b))


def _numbers_ok(value, length: int):
    """The learner's value as a list of floats when it is `length` finite numbers that are not too large, else None."""
    try:
        arr = np.asarray(value, dtype=float)
    except (TypeError, ValueError):
        return None
    if arr.shape != (length,) or not np.all(np.isfinite(arr)) or np.any(np.abs(arr) > 1e6):
        return None
    return [float(v) for v in arr]


_PW, _PH = 160.0, 88.0                  # one panel of the picture of Exercise 1
_PANEL_AT = [(4.0, 18.0), (168.0, 18.0), (4.0, 112.0), (168.0, 112.0)]


def average_svg(got: list, lang: str) -> tuple:
    """Four panels with the learner's averages of the chosen row and another row, and the course's average of the
    chosen row dashed where they differ; True when an average differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3, line = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)",
                                    "var(--ea-line)")
    course = averages()
    off = any(not _close(a, b) for mine, want in zip(got, course) for m, w in zip(mine, want) for a, b in zip(m, w))
    stroke = loss if off else pred
    parts = [_t(8, 10, words_["chosen"], 6.5, 600, stroke), _t(70, 10, words_["other"], 6.5, 600, ink3)]
    for k, ((px, py), (mine, want)) in enumerate(zip(_PANEL_AT, zip(got, course))):
        x0, x1, mid, half = px + 8, px + _PW - 8, py + 44, 30.0
        parts.append(_rect(px, py, _PW - 4, _PH, "none", line, rx=3))
        parts.append(_t(px + 6, py + 10, words_["flashes"][k], 6.5, 600, ink2))
        parts.append(_line(x0, mid, x1, mid, line, 0.8))
        x300 = x0 + 300 / 600 * (x1 - x0)
        parts.append(_line(x300, py + 13, x300, py + _PH - 10, line, 0.8))
        parts.append(_t(x300, py + _PH - 3, words_["ms"], 6, 400, ink2, "middle"))
        parts.append(_trace(mine[1], x0, x1, mid, half, ink3, 1.0))
        if off:
            parts.append(_trace(want[0], x0, x1, mid, half, ink2, 1.1, "3 2"))
        parts.append(_trace(mine[0], x0, x1, mid, half, stroke, 1.5))
    at = TIMES.index(PEAK)
    values = ", ".join(f"{n}: {mine[0][at]:.1f}" for n, mine in zip(COUNTS, got))
    return _svg(204, words_["alt_average"].format(values=values), parts), off


_BX0, _BX1 = 76.0, 310.0                # the axis of the rounds in the picture of Exercise 2
_STEPS = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10 ** 4, 2 * 10 ** 4, 5 * 10 ** 4, 10 ** 5,
          2 * 10 ** 5, 5 * 10 ** 5, 10 ** 6, 2 * 10 ** 6, 5 * 10 ** 6]


def _bx(rounds: int) -> float:
    return _BX0 + (rounds - ROUNDS[0]) / (ROUNDS[-1] - ROUNDS[0]) * (_BX1 - _BX0)


def bits_svg(got: list, lang: str) -> tuple:
    """The learner's bits per minute for each number of rounds, the course's dashed where they differ, and the best
    number of rounds; True when a value differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink, ink2, line = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-line)")
    course = per_minute()
    off = any(not _close(a, b) for a, b in zip(got, course))
    stroke = loss if off else pred
    top_v = max(16.0, max(got + course))
    low_v = min(0.0, min(got + course))
    top, height = 26.0, 92.0
    base = top + height

    def vy(value: float) -> float:
        return top + (top_v - value) / (top_v - low_v) * height

    parts = [_t(4, top - 12, words_["per_minute"], 6.5, 600, ink2)]
    step = next(s_ for s_ in _STEPS if (top_v - low_v) / s_ <= 6)
    for value in range(math.ceil(low_v / step) * step, math.floor(top_v) + 1, step):
        parts.append(_line(_BX0, vy(value), _BX1, vy(value), line, 0.8))
        parts.append(_t(_BX0 - 4, vy(value) + 2.5, f"{value:g}", 6.5, 400, ink2, "end"))
    for k, p in zip(ROUNDS, ACCURACY):
        parts.append(_t(_bx(k), base + 10, str(k), 6.5, 400, ink2, "middle"))
        parts.append(_t(_bx(k), base + 20, f"{round(p * 100)}%", 6, 400, ink2, "middle"))
    parts.append(_t(_BX0 - 10, base + 10, words_["rounds"], 6, 600, ink2, "end"))
    parts.append(_t(_BX0 - 10, base + 20, words_["right_share"], 6, 600, ink2, "end"))
    if off:
        coords = " ".join(f"{_bx(k):.1f},{vy(v):.1f}" for k, v in zip(ROUNDS, course))
        parts.append(f'<polyline points="{coords}" style="fill:none;stroke:{ink2};stroke-width:1.1;'
                     f'stroke-dasharray:3 2"/>')
    coords = " ".join(f"{_bx(k):.1f},{vy(v):.1f}" for k, v in zip(ROUNDS, got))
    parts.append(f'<polyline points="{coords}" style="fill:none;stroke:{stroke};stroke-width:1.5"/>')
    for k, v in zip(ROUNDS, got):
        parts.append(f'<circle cx="{_bx(k):.1f}" cy="{vy(v):.1f}" r="2.4" style="fill:{stroke};stroke:none"/>')
    best = max(range(len(got)), key=lambda i: got[i])
    bx, by = _bx(ROUNDS[best]), vy(got[best])
    label = words_["best_one" if ROUNDS[best] == 1 else "best"].format(rounds=ROUNDS[best],
                                                                        value=_decimal(round(got[best], 1), lang))
    anchor = "start" if bx < 190 else "end"
    parts.append(_t(bx + (6 if anchor == "start" else -6), max(by - 6, top - 2), label, 6.5, 600, ink, anchor))
    values = ", ".join(f"{k}: {v:.1f}" for k, v in zip(ROUNDS, got))
    return _svg(base + 26, words_["alt_bits"].format(values=values), parts), off


def _decimal(value: float, lang: str) -> str:
    text_ = f"{value:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def average_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["average"]
    fn = _fn(seen)

    def checked(trials):
        value = _numbers_ok(fn(trials), len(TIMES))
        if value is None:
            raise ValueError("not one number per moment")
        return value

    def run_():
        return averages(checked)

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = average_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def bits_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["bits"]
    fn = _fn(seen)

    def checked(n, p):
        value = _numbers_ok([fn(n, p)], 1)
        if value is None:
            raise ValueError("not a number")
        return value[0]

    def run_():
        return per_minute(checked)

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = bits_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])
def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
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

# ======== the exercises ===================================================================================================

def _shown(v) -> str:
    """A value in a check message: numbers rounded to 4 decimals, and an array of numbers as a list."""
    try:
        if isinstance(v, np.ndarray) and v.dtype.kind in "iuf" and v.ndim <= 2:
            return repr(np.round(v.astype(float), 4).tolist())
        if isinstance(v, (float, np.floating)) and math.isfinite(v):
            return repr(round(float(v), 4))
        if isinstance(v, np.integer):
            return repr(int(v))
    except (TypeError, ValueError):
        pass
    return check._as_code(v) if isinstance(v, (str, list)) else repr(v)


# exercise 1: average
_A_HEAD = ("import numpy as np\n\n\n"
           "def average(trials):\n"
           "    trials = np.array(trials)\n")


def _ag(fill: str) -> str:
    return _A_HEAD + f"    return {fill}\n"


_A_START = _ag("...")
_A = _ag("trials.mean(axis=0)")
_A_ROWS = _ag("trials.mean(axis=1)")
_A_ALL = _ag("trials.mean()")
_A_SUM = _ag("trials.sum(axis=0)")
_A_TWO = _ag("(trials[0] + trials[1]) / 2")

# exercise 2: bits
_B_HEAD = ("import numpy as np\n\n\n"
           "def bits(n, p):\n"
           "    if p == 1:\n"
           "        return np.log2(n)\n")
_B_END = "    return np.log2(n) + p * np.log2(p) + miss\n"


def _bg(fill: str) -> str:
    return _B_HEAD + f"    miss = {fill}\n" + _B_END


_B_START = _bg("...")
_B = _bg("(1 - p) * np.log2((1 - p) / (n - 1))")
_B_HIT = _bg("p * np.log2((1 - p) / (n - 1))")
_B_FLIP = _bg("(1 - p) * np.log2((n - 1) / (1 - p))")
_B_BARE = _bg("np.log2((1 - p) / (n - 1))")
_B_ONE = _bg("(1 - p) * np.log2(1 - p)")

EXERCISES = {
    "average": FunctionBox(
        name="average",
        function="average",
        start=_A_START,
        solution=_A,
        visible=[([[1, 3], [5, 7]],), ([[4, -2, 0], [0, 2, 6]],), ([[5, 1], [-5, 1]],)],
        hidden=[([[0, 0], [3, 3], [6, 9]],), ([[2], [4], [6], [8]],), ([[1, -1], [1, -1], [1, -1]],),
                ([[10, 0, 5], [0, 10, 5], [5, 5, 5], [1, 1, 1]],), ([[0.5, 1.5], [1.5, 0.5], [1.0, 1.0]],),
                ([[3, 6, 9, 12], [1, 2, 3, 4], [2, 4, 6, 8]],), ([[-4, 8], [4, -8], [0, 0], [8, 4], [2, 6]],), ([[1, 2, 3]],)],
        show=_shown,
        first=[_DOTS],
        picture=average_picture,
        mistakes=[
            Mistake("rows", wrong=_A_ROWS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `axis=1` takes the mean along each row, "
                       "so you get one number per flash. The task asks for one number per moment: which axis goes "
                       "down the rows?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `axis=1` neemt het gemiddelde langs elke "
                       "rij, zodat je één getal per flits krijgt. De opdracht vraagt één getal per moment: welke axis "
                       "gaat langs de rijen omlaag?"),
            Mistake("all", wrong=_A_ALL,
                    en="`{call}` gives `{got}`: one number, the mean of everything in the array. The task asks for "
                       "one mean for each moment: which `axis` should `.mean` work along?",
                    nl="`{call}` geeft `{got}`: één getal, het gemiddelde van alles in de array. De opdracht vraagt "
                       "een gemiddelde voor elk moment: langs welke `axis` moet `.mean` werken?"),
            Mistake("sum", wrong=_A_SUM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `.sum` adds the pieces up, so the noise "
                       "and the bump both grow with every flash. What do you do after adding up, for an average?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `.sum` telt de stukken op, zodat de ruis "
                       "en de bult allebei groeien bij elke flits. Wat doe je na het optellen, voor een gemiddelde?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the mean of `trials` for each moment: one number per column, "
                            "over all the rows.",
                      "nl": "Vervang de `...` door het gemiddelde van `trials` voor elk moment: één getal per "
                            "kolom, over alle rijen."},
            "arguments": {"en": "The check calls `{call}`, with one list of pieces, and the `def` line of your "
                                "function has a different number of names between its parentheses. Can you keep "
                                "`(trials)`?",
                          "nl": "De check roept `{call}` aan, met één lijst stukken, en de `def`-regel van je functie "
                                "heeft een ander aantal namen tussen de haakjes. Kun je `(trials)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give one mean "
                            "for each moment, over all the flashes?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie voor elk moment één "
                            "gemiddelde, over alle flitsen?"},
            "almost": {"en": "Right for the cases the check shows first, which have two flashes each. But `{call}` "
                             "gives `{got}`, and it should give `{want}`: here, the number of flashes differs. Does "
                             "your average use every row?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met elk twee flitsen. Maar "
                             "`{call}` geeft `{got}`, en het moet `{want}` zijn: hier is het aantal flitsen anders. "
                             "Gebruikt je gemiddelde elke rij?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does its last line still start "
                                "with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met "
                                "`return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: after how many flashes can you tell the "
                              "chosen row from the other one?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: na hoeveel flitsen zie je het verschil "
                              "tussen de gekozen rij en de andere?"},
        },
    ),
    "bits": FunctionBox(
        name="bits",
        function="bits",
        start=_B_START,
        solution=_B,
        visible=[(2, 0.5), (2, 0.75), (2, 0.9)],
        hidden=[(36, 0.9), (4, 0.25), (4, 0.5), (36, 0.8), (10, 0.6), (3, 0.9), (36, 0.5), (6, 0.95), (36, 1),
                (2, 0.6), (5, 0.2), (8, 0.75)],
        show=_shown,
        first=[_DOTS],
        picture=bits_picture,
        mistakes=[
            Mistake("hit", wrong=_B_HIT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `p` is the share that comes out right, "
                       "but the misses are the other part. Which share of the choices goes wrong?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `p` is het deel dat goed uitvalt, en de "
                       "missers zijn juist het andere deel. Welk deel van de keuzes gaat fout?"),
            Mistake("flip", wrong=_B_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with the fraction upside down, the "
                       "misses add bits, so a speller that errs would carry more than a perfect one. Which way round "
                       "should the fraction be?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met de breuk omgekeerd leveren de missers "
                       "bits op, zodat een speller met fouten meer zou doorgeven dan een perfecte. Hoe hoort de "
                       "breuk om te staan?"),
            Mistake("bare", wrong=_B_BARE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the misses count as often as they "
                       "happen, so their logarithm needs a weight. What do you multiply it by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: de missers tellen alleen mee voor het "
                       "deel van de keuzes dat fout gaat, dus heeft de logaritme een weging nodig. Waarmee "
                       "vermenigvuldig je de logaritme?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the term for the misses: the share that goes wrong, times the "
                            "log2 of what each wrong option gets.",
                      "nl": "Vervang de `...` door de term voor de missers: het deel dat fout gaat, maal de log2 van "
                            "wat elke foute optie krijgt."},
            "arguments": {"en": "The check calls `{call}`, with a number of options and a share that comes out "
                                "right, and the `def` line of your function has a different number of names between "
                                "its parentheses. Can you keep `(n, p)`?",
                          "nl": "De check roept `{call}` aan, met een aantal opties en een deel dat goed uitvalt, en "
                                "de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je "
                                "`(n, p)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is `miss` the share that goes "
                            "wrong, times the log2 of that share spread over the `n - 1` wrong options?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is `miss` het deel dat fout gaat, "
                            "maal de log2 van dat deel verdeeld over de `n - 1` foute opties?"},
            "almost": {"en": "Right for the cases the check shows first, with two options each. But `{call}` gives "
                             "`{got}`, and it should give `{want}`: here, there are more options. Over how many "
                             "wrong options do the misses spread?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met elk twee opties. Maar "
                             "`{call}` geeft `{got}`, en het moet `{want}` zijn: hier zijn er meer opties. Over hoeveel "
                             "foute opties verdelen de missers zich?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with the "
                                "`return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met de "
                                "`return`-regel?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many rounds per letter give the most bits "
                              "per minute?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel rondes per letter geven de meeste "
                              "bits per minuut?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["average", "bits", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("average", _A_START, "empty", None),
    ("average", "", "empty", None),
    ("average", _A, "correct", None),
    ("average", _ag("trials.sum(axis=0) / len(trials)"), "correct", None),
    ("average", _ag("np.mean(trials, axis=0)"), "correct", None),
    ("average", _A_ROWS, "wrong", "rows"),
    ("average", _A_ALL, "wrong", "all"),
    ("average", _A_SUM, "wrong", "sum"),
    ("average", _A_TWO, "almost", None),
    ("average", _ag("(trials[0] + trials[-1]) / 2"), "almost", None),
    ("average", _ag("trials[0]"), "wrong", None),
    ("average", _ag("trials.mean(axs=0)"), "error", None),
    ("average", _A.replace("def average(trials):", "def average(trials, k):"), "error", "arguments"),
    ("average", _A.replace("    return trials.mean(axis=0)\n", "    if len(trials) > 50:\n        return trials.mean(axis=0)\n"), "wrong", "unreached"),
    ("average", _A.replace("    return trials.mean(axis=0)\n", "    answer = trials.mean(axis=0)\n"), "wrong", "no-return"),
    ("average", _A.replace("    return trials.mean(axis=0)\n", "    print(trials.mean(axis=0))\n"), "wrong", "prints"),
    ("average", _A.replace(_A_HEAD, _A_HEAD + "    extra = ...\n"), "wrong", "dots-left"),
    ("average", "x = 1\n", "wrong", "no-function"),
    ("bits", _B_START, "empty", None),
    ("bits", "", "empty", None),
    ("bits", _B, "correct", None),
    ("bits", _bg("(1 - p) * (np.log2(1 - p) - np.log2(n - 1))"), "correct", None),
    ("bits", _bg("(1 - p) * np.log2(1 - p) - (1 - p) * np.log2(n - 1)"), "correct", None),
    ("bits", _B_HIT, "wrong", "hit"),
    ("bits", _B_FLIP, "wrong", "flip"),
    ("bits", _B_BARE, "wrong", "bare"),
    ("bits", _B_ONE, "almost", None),
    ("bits", _bg("(1 - p) * np.log2((1 - p) / (2 - 1))"), "almost", None),
    ("bits", _bg("(1 - p) * np.log2(n - 1)"), "wrong", None),
    ("bits", _bg("(1 - p) * np.log((1 - p) / (n - 1))"), "wrong", None),
    ("bits", _bg("(1 - p) * np.log2((1 - p) / (n - 1)"), "error", None),
    ("bits", _B.replace("def bits(n, p):", "def bits(n):"), "error", "arguments"),
    ("bits", _B.replace(_B_END, "    if n > 50:\n" + _B_END.replace("    return", "        return")), "wrong", "unreached"),
    ("bits", _B.replace("return", "answer ="), "wrong", "no-return"),
    ("bits", _B.replace(_B_END, "    print(np.log2(n) + p * np.log2(p) + miss)\n"), "wrong", "prints"),
    ("bits", _B.replace(_B_HEAD, _B_HEAD + "    extra = ...\n"), "wrong", "dots-left"),
    ("bits", "x = 1\n", "wrong", "no-function"),
]
