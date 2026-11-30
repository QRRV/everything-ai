# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-turing-test-llms: language models in Turing's own, three-party game. Jones and Bergen
(2025) let 284 people play 1,023 games of five minutes, in which an interrogator chats with a person and a machine at
the same time and says which one is the person; GPT-4.5 with a persona prompt was picked as the person in 73% of the
games, ELIZA in 23%. The learner simulates judges who guess, guessing, the number of times the machine is picked in
each of a number of studies, and counts with share_at_least how often guessing does at least as well as a machine did.
The pictures show the learner's 10,000 guessing studies next to the 111 picks of GPT-4.5, and the share of the
course's studies that reach three results of the paper. And a choice: what passing shows.

Source, read on 29 November 2026: Cameron R. Jones and Benjamin K. Bergen, "Large Language Models Pass the Turing
Test", arXiv 2503.23674 (version 1, 31 March 2025): 126 undergraduates from UC San Diego (445 games) and 158 Prolific
participants (576 games), 1,023 games analyzed in all; 8 rounds each, 4 as interrogator and 4 as witness, 5 minutes;
the witnesses GPT-4.5, LLaMa-3.1-405B, GPT-4o and ELIZA, the prompt "You are about to participate in a Turing test.
Your goal is to convince the interrogator that you are a human.", and the persona "a young person who is introverted,
knowledgeable about internet culture, and uses slang"; the win rates 73% (69% undergraduates, 76% Prolific), 56%
(45%, 65%), 36%, 38%, 21% and 23%, with Table 1: GPT-4.5-PERSONA 111 of 147 games with Prolific, LLAMA-PERSONA 90 of
139 with Prolific and 49 of 108 with the undergraduates (not above chance, p = 0.83); "the first empirical evidence
that any artificial system passes a standard three-party Turing test"; "the Turing test is not a direct test of
intelligence, but a test of humanlikeness"; small talk in 61% of games, questions about feelings and experiences in
50%, "Only 12% of participants quizzed witnesses on knowledge and reasoning questions"; reasons: linguistic style 27%,
interactional dynamics 23%. The simulations with seed 2025 are the course's own. Every value a learner's code gives
back is shown through html.escape."""
import ast
import functools
import html

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-turing-test-llms"
LANGS = ("en", "nl")

# ======== the study and the simulations ===================================================================================

SEED = 2025         # the seed of the course's simulations
STUDIES = 10_000    # studies with judges who guess, in each simulation

# The witnesses with their share of games in which they were picked as the person (Jones and Bergen 2025, Section 2.1).
WITNESSES = [("gpt45-persona", 73), ("llama-persona", 56), ("llama", 38), ("gpt45", 36), ("eliza", 23), ("gpt4o", 21)]

# Three results of Table 1: the times the machine was picked, of the games it played.
RESULTS = [("gpt45-prolific", 111, 147), ("llama-prolific", 90, 139), ("llama-students", 49, 108)]


def guessing(seed, games, studies):
    """How often judges who guess pick the machine, in each of `studies` studies of `games` games."""
    rng = np.random.default_rng(seed)
    picks = rng.integers(0, 2, size=(studies, games))
    return picks.sum(axis=1)


def share_at_least(counts, wins):
    """The share of the studies in `counts` in which guessing picked the machine at least `wins` times."""
    hits = 0
    for count in counts:
        if count >= wins:
            hits = hits + 1
    return hits / len(counts)


@functools.lru_cache(maxsize=None)
def _studies(games: int) -> np.ndarray:
    """The course's 10,000 guessing studies of `games` games; the pictures read them, never change them."""
    out = guessing(SEED, games, STUDIES)
    out.setflags(write=False)
    return out


def numbers() -> dict:
    rng = np.random.default_rng(SEED)
    picks = rng.integers(0, 2, size=10)
    counts = _studies(147)
    return {"example": [int(x) for x in picks], "example_sum": int(picks.sum()), "first": [int(x) for x in counts[:5]],
            "low": int(counts.min()), "high": int(counts.max()),
            "shares": [share_at_least(_studies(games), wins) for _, wins, games in RESULTS],
            "people": 100 - WITNESSES[0][1], "participants": 126 + 158,
            "rates": [round(100 * wins / games) for _, wins, games in RESULTS]}


# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size}px;'
            f'font-weight:{weight};fill:{fill}">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none") -> str:
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="1" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2"/>')


def _arrow(x1: float, y1: float, x2: float, y2: float) -> list:
    """An arrow from (x1, y1) to (x2, y2), with its head at the end."""
    dx, dy = x2 - x1, y2 - y1
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    bx, by = x2 - 6 * ux, y2 - 6 * uy
    return [_line(x1, y1, bx, by, "var(--ea-ink-2)", 1.2),
            f'<polygon points="{x2:.1f},{y2:.1f} {bx - 3.5 * uy:.1f},{by + 3.5 * ux:.1f} '
            f'{bx + 3.5 * uy:.1f},{by - 3.5 * ux:.1f}" style="fill:var(--ea-ink-2)"/>']


def _num(x: float, lang: str) -> str:
    """A share with at most four decimals, without trailing zeros: a point in English, a comma in Dutch."""
    out = f"{round(float(x), 4) + 0.0:.4f}".rstrip("0").rstrip(".")
    return out.replace(".", ",") if lang == "nl" else out


IDEA_TEXT = {
    "en": {
        "interrogator": "interrogator", "person": "a person", "machine": "a machine", "chat": "chat, 5 minutes",
        "verdict": "Which of the two is the person?",
        "title": "Picked as the person, share of games", "chance": "chance: 50%",
        "names": {"gpt45-persona": "GPT-4.5, persona", "llama-persona": "LLaMa, persona", "llama": "LLaMa",
                  "gpt45": "GPT-4.5", "eliza": "ELIZA", "gpt4o": "GPT-4o"},
        "alt": "At the top, Turing's game with three parties: an interrogator chats for 5 minutes at the same time with a person and a machine, and says which of the two is the person. Below, a bar for each machine in the study of 2025: the share of games in which it was picked as the person. GPT-4.5 with the persona 73%, LLaMa with the persona 56%, LLaMa without it 38%, GPT-4.5 without it 36%, ELIZA 23% and GPT-4o 21%. A dashed line marks chance, 50%.",
    },
    "nl": {
        "interrogator": "ondervrager", "person": "een mens", "machine": "een machine", "chat": "chat, 5 minuten",
        "verdict": "Wie van de twee is de mens?",
        "title": "Gekozen als de mens, aandeel van de spellen", "chance": "toeval: 50%",
        "names": {"gpt45-persona": "GPT-4.5, persona", "llama-persona": "LLaMa, persona", "llama": "LLaMa",
                  "gpt45": "GPT-4.5", "eliza": "ELIZA", "gpt4o": "GPT-4o"},
        "alt": "Bovenaan het spel van Turing met drie partijen: een ondervrager chat 5 minuten tegelijk met een mens en een machine, en zegt wie van de twee de mens is. Daaronder een balk voor elke machine uit het onderzoek van 2025: het aandeel van de spellen waarin de machine als de mens werd gekozen. GPT-4.5 met de persona 73%, LLaMa met de persona 56%, LLaMa zonder persona 38%, GPT-4.5 zonder persona 36%, ELIZA 23% en GPT-4o 21%. Een gestippelde lijn markeert toeval, 50%.",
    },
}

_BAR0, _BAR_W = 112.0, 170.0      # where a bar of 0% starts, and how long 100% is


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    parts = [_rect(4, 42, 100, 26, "var(--ea-inset)", "var(--ea-ink-3)"),
             _t(54, 59, w["interrogator"], 11, 400, "var(--ea-ink)", "middle"),
             _rect(226, 8, 100, 26, "var(--ea-inset)", "var(--ea-ink-3)"),
             _t(276, 25, w["person"], 11, 400, "var(--ea-ink)", "middle"),
             _rect(226, 76, 100, 26, "var(--ea-inset)", "var(--ea-ink-3)"),
             _t(276, 93, w["machine"], 11, 400, "var(--ea-ink)", "middle"),
             *_arrow(106, 50, 224, 24), *_arrow(106, 60, 224, 86),
             _t(165, 58, w["chat"], 9.5, 400, "var(--ea-ink-2)", "middle"),
             _t(165, 122, w["verdict"], 11, 600, "var(--ea-ink)", "middle"),
             _line(4, 134, 326, 134, "var(--ea-line)", 1),
             _t(4, 152, w["title"], 9.5, 400, "var(--ea-ink-2)")]
    x50 = _BAR0 + 0.5 * _BAR_W
    top = 160
    for i, (key, rate) in enumerate(WITNESSES):
        y = top + i * 18
        parts += [_t(4, y + 11, w["names"][key], 10.5, 400, "var(--ea-ink)"),
                  _rect(_BAR0, y + 2, rate / 100 * _BAR_W, 12, "var(--ea-data)"),
                  _t(326, y + 11, f"{rate}%", 10.5, 600, "var(--ea-ink)", "end")]
    bottom = top + len(WITNESSES) * 18
    parts += [_line(x50, top - 2, x50, bottom + 2, "var(--ea-ink-2)", 1, "4 3"),
              _t(x50, bottom + 14, w["chance"], 9.5, 400, "var(--ea-ink-2)", "middle")]
    return _svg(bottom + 20, w["alt"], parts)


# ======== what the learner's function makes ==============================================================================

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


def _counts(x, games: int):
    """The learner's counts as whole numbers, one per study, each from 0 to `games`; None when they are not."""
    if isinstance(x, (str, bytes, bool)) or x is _STOPPED:
        return None
    try:
        a = np.asarray(x)
    except Exception:   # noqa: BLE001   anything an array cannot be made of
        return None
    if a.dtype.kind not in "iuf" or a.shape != (STUDIES,) or not np.all(np.isfinite(a)):
        return None
    if not np.all(a == np.round(a)) or a.min() < 0 or a.max() > games:
        return None
    return a.astype(int)


def _share(x):
    """The learner's share as a float from 0 to 1; None when it is not one."""
    if isinstance(x, (bool, np.bool_)) or not isinstance(x, (int, float, np.integer, np.floating)):
        return None
    x = float(x)
    return x if 0 <= x <= 1 else None


YOURS_TEXT = {
    "en": {
        "guessing": {
            "title": "Your judges who guess",
            "intro": "Your `guessing(2025, 147, 10000)`: 10,000 studies of 147 games, as many as GPT-4.5 with the persona played with Prolific, with judges who guess. Each bar shows in how many studies the machine was picked that many times. The line at the right is the real result of GPT-4.5: picked 111 times.",
            "none": "Your `guessing` does not give back one whole number per study yet, from 0 to 147: the picture appears when it does.",
            "right": "Right: in your 10,000 studies, judges who guess picked the machine between {low} and {high} times, never 111 times. Most studies land near half of 147, 73.5.",
            "off": "These are not the counts of the course's studies with seed 2025. Does the function use the course's `rng` and `picks`, and count the picks of each study?",
            "half": "half: 73.5", "real": "GPT-4.5: 111", "axis": "times the machine was picked, of 147 games",
            "alt": "A histogram of 10,000 studies of 147 games with judges who guess: the number of times the machine was picked, mostly between 60 and 87, around half of 147. A dashed line marks 73.5, half of the games, and a solid line far to the right marks 111, the times GPT-4.5 with the persona was really picked.",
        },
        "share_at_least": {
            "title": "Your share for three results",
            "intro": "For three results of the paper, the course's 10,000 studies with judges who guess, as a share of the games in which they picked the machine. The line marks the real result. At the right, what your `share_at_least` gives: the share of the studies that reach the real result.",
            "none": "Your `share_at_least` does not give back a share from 0 to 1 for every result yet: the picture appears when it does.",
            "right": "Right: guessing reaches GPT-4.5 in a share of {a} of the studies, and LLaMa with Prolific in a share of {b}: these results are far above chance. With the students, guessing reaches LLaMa in a share of {c}: that result could be luck.",
            "off": "A purple share differs from the share of the studies that reach the real result. Do you count the studies with at least `wins` picks?",
            "yours": "your share", "share_axis": "share of games in which the machine was picked",
            "names": {"gpt45-prolific": "GPT-4.5, persona, Prolific: {w} of {g}",
                      "llama-prolific": "LLaMa, persona, Prolific: {w} of {g}",
                      "llama-students": "LLaMa, persona, students: {w} of {g}"},
            "alt": "Three rows, one for each result: GPT-4.5 with the persona and Prolific, 111 of 147; LLaMa with the persona and Prolific, 90 of 139; LLaMa with the persona and the students, 49 of 108. Each row shows the course's 10,000 studies with judges who guess, around half of the games, and a line at the real result. At the right, the share of the studies that reach it, as your function counts it; a purple share differs from the course's.",
        },
    },
    "nl": {
        "guessing": {
            "title": "Jouw beoordelaars die gokken",
            "intro": "Je `guessing(2025, 147, 10000)`: 10.000 onderzoeken van 147 spellen, net zoveel als GPT-4.5 met de persona bij Prolific speelde, met beoordelaars die gokken. Elke balk laat zien in hoeveel onderzoeken de machine zo vaak werd gekozen. De lijn rechts is de echte uitslag van GPT-4.5: 111 keer gekozen.",
            "none": "Je `guessing` geeft nog niet voor elk onderzoek één heel getal terug, van 0 tot en met 147: de afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: in je 10.000 onderzoeken kozen beoordelaars die gokken de machine tussen {low} en {high} keer, nooit 111 keer. De meeste onderzoeken komen uit rond de helft van 147, 73,5.",
            "off": "Dit zijn niet de aantallen van de onderzoeken van de course met seed 2025. Gebruikt de functie de `rng` en `picks` van de course, en telt de functie per onderzoek hoe vaak de machine gekozen werd?",
            "half": "helft: 73,5", "real": "GPT-4.5: 111", "axis": "keren dat de machine gekozen werd, van 147 spellen",
            "alt": "Een histogram van 10.000 onderzoeken van 147 spellen met beoordelaars die gokken: hoe vaak de machine gekozen werd, meestal tussen 60 en 87 keer, rond de helft van 147. Een gestippelde lijn markeert 73,5, de helft van de spellen, en een doorgetrokken lijn ver naar rechts markeert 111, zo vaak als GPT-4.5 met de persona echt gekozen werd.",
        },
        "share_at_least": {
            "title": "Jouw aandeel bij drie uitslagen",
            "intro": "Bij drie uitslagen uit het stuk: de 10.000 onderzoeken van de course met beoordelaars die gokken, als aandeel van de spellen waarin de machine gekozen werd. De lijn markeert de echte uitslag. Rechts wat je `share_at_least` geeft: het aandeel van de onderzoeken dat de echte uitslag haalt.",
            "none": "Je `share_at_least` geeft nog niet bij elke uitslag een aandeel van 0 tot en met 1 terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: gokken haalt GPT-4.5 in een aandeel van {a} van de onderzoeken, en LLaMa bij Prolific in een aandeel van {b}: deze uitslagen liggen ver boven toeval. Bij de studenten haalt gokken LLaMa in een aandeel van {c}: deze uitslag kan toeval zijn.",
            "off": "Een paars aandeel verschilt van het aandeel van de onderzoeken dat de echte uitslag haalt. Tel je de onderzoeken met minstens `wins` keer gekozen?",
            "yours": "jouw aandeel", "share_axis": "aandeel van de spellen waarin de machine gekozen werd",
            "names": {"gpt45-prolific": "GPT-4.5, persona, Prolific: {w} van {g}",
                      "llama-prolific": "LLaMa, persona, Prolific: {w} van {g}",
                      "llama-students": "LLaMa, persona, studenten: {w} van {g}"},
            "alt": "Drie rijen, één voor elke uitslag: GPT-4.5 met de persona bij Prolific, 111 van 147; LLaMa met de persona bij Prolific, 90 van 139; LLaMa met de persona bij de studenten, 49 van 108. Elke rij toont de 10.000 onderzoeken van de course met beoordelaars die gokken, rond de helft van de spellen, en een lijn bij de echte uitslag. Rechts het aandeel van de onderzoeken dat deze uitslag haalt, zoals je functie het telt; een paars aandeel verschilt van dat van de course.",
        },
    },
}

_HX0, _HDX = 30.0, 4.0     # the histogram of 147 games: 45 picks at x = 30, 4 pixels a pick
_HLO, _HHI = 45, 115
_HBASE, _HTALL = 130.0, 96.0


def _hx(picks: float) -> float:
    return _HX0 + (picks - _HLO) * _HDX


def guessing_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["guessing"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(SEED, 147, STUDIES))
    counts = None if got is _STOPPED else _counts(got, 147)
    if counts is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    freq = np.bincount(np.clip(counts, _HLO, _HHI) - _HLO, minlength=_HHI - _HLO + 1)
    tallest = max(int(freq.max()), 1)
    parts = [_line(_HX0 - 2, _HBASE, _hx(_HHI) + 2, _HBASE, "var(--ea-axis)", 1)]
    for k, f in enumerate(freq):
        if f:
            h = f / tallest * _HTALL
            parts.append(_rect(_hx(_HLO + k) - 1.7, _HBASE - h, 3.4, h, "var(--ea-data)"))
    for v in range(50, 111, 10):
        parts += [_line(_hx(v), _HBASE, _hx(v), _HBASE + 3, "var(--ea-axis)", 1),
                  _t(_hx(v), _HBASE + 14, str(v), 10, 400, "var(--ea-ink-2)", "middle")]
    parts += [_line(_hx(73.5), 22, _hx(73.5), _HBASE, "var(--ea-ink-2)", 1, "4 3"),
              _t(_hx(73.5), 16, w["half"], 10, 400, "var(--ea-ink-2)", "middle"),
              _line(_hx(111), 22, _hx(111), _HBASE, "var(--ea-ink)", 1.6),
              _t(_hx(111), 16, w["real"], 10, 600, "var(--ea-ink)", "middle"),
              _t((_hx(_HLO) + _hx(_HHI)) / 2, _HBASE + 30, w["axis"], 10, 400, "var(--ea-ink-2)", "middle")]
    svg = _svg(_HBASE + 36, w["alt"], parts)
    if np.array_equal(counts, _studies(147)):
        said = _note(w["right"].format(low=int(counts.min()), high=int(counts.max())))
    else:
        said = _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


_ROW = 52.0
_SX0, _SW = 4.0, 232.0     # a share of 0 at x = 4, a share of 1 at x = 236


def share_at_least_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["share_at_least"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(_studies(games), wins) for _, wins, games in RESULTS])
    shares = [] if type(got) is not list else [_share(x) for x in got]
    if len(shares) != len(RESULTS) or any(s is None for s in shares):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    parts = [_t(326, 12, w["yours"], 9.5, 400, "var(--ea-ink-2)", "end"), _line(4, 18, 326, 18, "var(--ea-line)", 1)]
    wrong = []
    for i, ((key, wins, games), mine) in enumerate(zip(RESULTS, shares)):
        y0 = 20 + i * _ROW
        studies = _studies(games)
        freq = np.bincount(studies, minlength=games + 1)
        tallest = int(freq.max())
        bar = max(_SW / games, 1.2)
        parts.append(_t(4, y0 + 13, w["names"][key].format(w=wins, g=games), 10.5, 400, "var(--ea-ink)"))
        for c, f in enumerate(freq):
            if f:
                h = f / tallest * 24
                parts.append(_rect(_SX0 + c / games * _SW - bar / 2, y0 + 46 - h, bar, h, "var(--ea-data)"))
        parts += [_line(_SX0, y0 + 46, _SX0 + _SW, y0 + 46, "var(--ea-axis)", 1),
                  _line(_SX0 + wins / games * _SW, y0 + 18, _SX0 + wins / games * _SW, y0 + 46, "var(--ea-ink)", 1.6)]
        off = abs(mine - share_at_least(studies, wins)) > 1e-12
        wrong.append(off)
        parts.append(_t(326, y0 + 38, _num(mine, lang), 11.5, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)", "end"))
    bottom = 20 + len(RESULTS) * _ROW
    for share, label in ((0, "0%"), (0.5, "50%"), (1, "100%")):
        anchor = "start" if share == 0 else "end" if share == 1 else "middle"
        parts.append(_t(_SX0 + share * _SW, bottom + 8, label, 9.5, 400, "var(--ea-ink-2)", anchor))
    parts.append(_t(_SX0, bottom + 22, w["share_axis"], 9.5, 400, "var(--ea-ink-2)"))
    svg = _svg(bottom + 28, w["alt"], parts)
    if not any(wrong):
        said = _note(w["right"].format(a=_num(shares[0], lang), b=_num(shares[1], lang), c=_num(shares[2], lang)))
    else:
        said = _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# ======== the exercises ===================================================================================================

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

# exercise 1: guessing
_G_HEAD = ("import numpy as np\n"
           "\n"
           "\n"
           "def guessing(seed, games, studies):\n"
           "    rng = np.random.default_rng(seed)\n"
           "    picks = rng.integers(0, 2, size=(studies, games))\n")


def _g(fill: str) -> str:
    return _G_HEAD + f"    return {fill}\n"


_G_START = _g("...")
_G = _g("picks.sum(axis=1)")
_G_ALL = _g("picks.sum()")
_G_GAMES = _g("picks.sum(axis=0)")
_G_SHARE = _g("picks.mean(axis=1)")

# exercise 2: share_at_least
_S_HEAD = ("def share_at_least(counts, wins):\n"
           "    hits = 0\n"
           "    for count in counts:\n")
_S_TAIL = ("            hits = hits + 1\n"
           "    return hits / len(counts)\n")


def _s(fill: str) -> str:
    return _S_HEAD + f"        if {fill}:\n" + _S_TAIL


_S_START = _s("...")
_S = _s("count >= wins")
_S_ABOVE = _s("count > wins")
_S_BELOW = _s("count <= wins")
_S_EXACT = _s("count == wins")

EXERCISES = {
    "guessing": FunctionBox(
        name="guessing",
        function="guessing",
        start=_G_START,
        solution=_G,
        visible=[(7, 10, 3), (SEED, 147, 5)],
        hidden=[(SEED, 139, 4), (1950, 108, 6), (3, 1, 4), (11, 20, 1), (SEED, 147, 200)],
        first=[_DOTS],
        picture=guessing_picture,
        mistakes=[
            Mistake("all", wrong=_G_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you add up the picks of all studies together. Should there be one count for each study?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de keuzes van alle onderzoeken samen op. Hoort er niet één aantal per onderzoek te zijn?"),
            Mistake("games", wrong=_G_GAMES,
                    en="`{call}` gives {got}, and it should give {want}: you add up each column, so you get a count for each game, over all studies. Which way do the rows of `picks` go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt elke kolom op, dus krijg je een aantal per spel, over alle onderzoeken. Welke kant op lopen de rijen van `picks`?"),
            Mistake("share", wrong=_G_SHARE,
                    en="`{call}` gives {got}, and it should give {want}: you give the share of the games in each study. Should the function give the number of picks?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft per onderzoek het aandeel van de spellen. Moet de functie het aantal keuzes geven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what the function gives back: for each study, how many times the machine was picked.",
                      "nl": "Vervang de `...` door wat de functie teruggeeft: per onderzoek hoe vaak de machine gekozen werd."},
            "arguments": {"en": "The check calls `{call}`, with a seed, a number of games and a number of studies, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(seed, games, studies)`?",
                          "nl": "De check roept `{call}` aan, met een seed, een aantal spellen en een aantal onderzoeken, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(seed, games, studies)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the function give one count for each study, with the course's `rng` and `picks`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft de functie één aantal per onderzoek, met de `rng` en `picks` van de course?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your function work for any seed, number of games and number of studies?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie bij elke seed, elk aantal spellen en elk aantal onderzoeken?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return` and the counts?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return` en de aantallen?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how far is the real result of GPT-4.5 from the studies of judges who guess?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe ver ligt de echte uitslag van GPT-4.5 van de onderzoeken met beoordelaars die gokken?"},
        },
    ),
    "share_at_least": FunctionBox(
        name="share_at_least",
        function="share_at_least",
        start=_S_START,
        solution=_S,
        visible=[([70, 75, 81, 66], 75), ([80, 90], 75)],
        hidden=[([111, 110, 112], 111), ([49, 50, 48, 49, 30], 49), ([60, 70], 100), ([5], 5), ([1, 2, 3, 4, 5, 6, 7, 8], 6)],
        first=[_DOTS],
        picture=share_at_least_picture,
        mistakes=[
            Mistake("above", wrong=_S_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: a study in which guessing picked the machine exactly `wins` times does as well as the machine, and you leave it out. Should equal count too?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je laat een onderzoek weg waarin gokken de machine precies `wins` keer koos, terwijl zo'n onderzoek net zo goed scoort als de machine. Hoort gelijk niet ook mee te tellen?"),
            Mistake("below", wrong=_S_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: you count the studies in which guessing did at most as well as the machine. Which side of `wins` should you count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de onderzoeken waarin gokken hoogstens net zo goed scoorde als de machine. Welke kant van `wins` moet je tellen?"),
            Mistake("exact", wrong=_S_EXACT,
                    en="`{call}` gives {got}, and it should give {want}: you count only the studies in which guessing picked the machine exactly `wins` times. Do studies with even more picks count as well?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt alleen de onderzoeken waarin gokken de machine precies `wins` keer koos. Tellen onderzoeken met nog meer keuzes niet ook mee?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a study in which guessing did at least as well as the machine: `count` at least `wins`.",
                      "nl": "Vervang de `...` door de voorwaarde voor een onderzoek waarin gokken minstens net zo goed scoorde als de machine: `count` minstens `wins`."},
            "arguments": {"en": "The check calls `{call}`, with the counts of a number of studies and a number of picks, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(counts, wins)`?",
                          "nl": "De check roept `{call}` aan, met de aantallen van een aantal onderzoeken en een aantal keuzes, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(counts, wins)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you count exactly the studies in which `count` is at least `wins`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je precies de onderzoeken waarin `count` minstens `wins` is?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for any number of studies?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij elk aantal onderzoeken?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return hits / len(counts)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return hits / len(counts)`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which of the three results could be luck?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke van de drie uitslagen kan toeval zijn?"},
        },
    ),
}

# The lesson is done when these are correct. "meaning" is the choice question at the end.
REQUIRED = ["guessing", "share_at_least", "meaning"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("guessing", _G_START, "empty", None),
    ("guessing", "", "empty", None),
    ("guessing", _G, "correct", None),
    ("guessing", _g("np.sum(picks, axis=1)"), "correct", None),
    ("guessing", _g("picks.sum(axis=-1)"), "correct", None),
    ("guessing", _G_ALL, "wrong", "all"),
    ("guessing", _G_GAMES, "wrong", "games"),
    ("guessing", _G_SHARE, "wrong", "share"),
    ("guessing", _g("picks.max(axis=1)"), "wrong", None),
    ("guessing", _g("picks[:5].sum(axis=1)"), "almost", None),
    ("guessing", _g("pick.sum(axis=1)"), "error", None),
    ("guessing", _G.replace("def guessing(seed, games, studies):", "def guessing(seed, games):"), "error", "arguments"),
    ("guessing", _G.replace("    return picks.sum(axis=1)\n", "    if seed < 0:\n        return picks.sum(axis=1)\n"), "wrong",
     "unreached"),
    ("guessing", _G.replace("    return picks.sum(axis=1)\n", "    counts = picks.sum(axis=1)\n"), "wrong", "no-return"),
    ("guessing", _G.replace("    return picks.sum(axis=1)\n", "    print(picks.sum(axis=1))\n"), "wrong", "prints"),
    ("guessing", _G.replace("    return picks.sum(axis=1)\n", "    extra = ...\n    return picks.sum(axis=1)\n"), "wrong",
     "dots-left"),
    ("guessing", "x = 1\n", "wrong", "no-function"),
    ("share_at_least", _S_START, "empty", None),
    ("share_at_least", "", "empty", None),
    ("share_at_least", _S, "correct", None),
    ("share_at_least", _s("wins <= count"), "correct", None),
    ("share_at_least", _s("not count < wins"), "correct", None),
    ("share_at_least", _S_ABOVE, "wrong", "above"),
    ("share_at_least", _S_BELOW, "wrong", "below"),
    ("share_at_least", _S_EXACT, "wrong", "exact"),
    ("share_at_least", _s("count >= 0"), "wrong", None),
    ("share_at_least", _s("count >= wins and len(counts) < 5"), "almost", None),
    ("share_at_least", _s("count >= win"), "error", None),
    ("share_at_least", _S.replace("def share_at_least(counts, wins):", "def share_at_least(counts):"), "error", "arguments"),
    ("share_at_least", _S.replace("    return hits / len(counts)\n", "    if hits < 0:\n        return hits / len(counts)\n"),
     "wrong", "unreached"),
    ("share_at_least", _S.replace("    return hits / len(counts)\n", "    share = hits / len(counts)\n"), "wrong", "no-return"),
    ("share_at_least", _S.replace("    return hits / len(counts)\n", "    print(hits / len(counts))\n"), "wrong", "prints"),
    ("share_at_least", _S.replace("    return hits / len(counts)\n", "    extra = ...\n    return hits / len(counts)\n"), "wrong",
     "dots-left"),
    ("share_at_least", "x = 1\n", "wrong", "no-function"),
]
