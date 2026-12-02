# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-trust: gap gives how much more often a person follows a system than the system is right,
and appropriate gives the share of the cases where the person relies on the system appropriately, following it where
it is right and not where it is wrong.

Sources, read for this lesson:
- J. D. Lee and K. A. See, "Trust in automation: designing for appropriate reliance", Human Factors 46(1) (2004)
  50-80, DOI 10.1518/hfes.46.1.50_30392 (the published version, hosted by Aalto University): "Trust can be defined as
  the attitude that an agent will help achieve an individual's goals in a situation characterized by uncertainty and
  vulnerability."; "In the context of trust and reliance, trust is an attitude and reliance is a behavior.";
  "Calibration refers to the correspondence between a person's trust in the automation and the automation's
  capabilities"; "Overtrust is poor calibration in which trust exceeds system capabilities; with distrust, trust
  falls short of the automation's capabilities."; "In Figure 2, good calibration is represented by the diagonal
  line, where the level of trust matches automation capabilities. Above this line is overtrust, and below it is
  distrust."; the caption of Figure 2: "Overtrust may lead to misuse and distrust may lead to disuse."; "Resolution
  refers to how precisely a judgment of trust differentiates levels of automation capability"; performance, process
  and purpose as the bases of trust, which Table 1 relates to the ability, integrity and benevolence of Mayer and
  others; "Trust influences reliance on automation; however, it does not determine reliance."; "Appropriate trust and
  reliance depend on how well the capabilities of the automation are conveyed to the user." The paper has no one
  sentence that says to rely on a system where it is right and not where it is wrong: the lesson says that in its
  own words.
- R. C. Mayer, J. H. Davis and F. D. Schoorman, "An integrative model of organizational trust", Academy of
  Management Review 20(3) (1995) 709-734: "three characteristics of a trustee appear often in the literature:
  ability, benevolence, and integrity."; trust as "the willingness of a party to be vulnerable to the actions of
  another party".
- R. Parasuraman and V. Riley, "Humans and automation: use, misuse, disuse, abuse", Human Factors 39(2) (1997)
  230-253 (the abstract): "Misuse refers to over reliance on automation, which can result in failures of monitoring
  or decision biases."; "Disuse, or the neglect or underutilization of automation, is commonly caused by alarms that
  activate falsely."
- P. Robinette, W. Li, R. Allen, A. M. Howard and A. R. Wagner, "Overtrust of robots in emergency evacuation
  scenarios", HRI 2016, 101-108, DOI 10.1109/HRI.2016.7451740 (the author copy hosted at Duke, and the Georgia Tech
  news release of 29 February 2016): "To our surprise, all 26 participants followed the robot in the emergency,";
  "despite half observing the same robot perform poorly in a navigation guidance task just minutes before."; the
  circuitous robot entered an unrelated room and went around in a circle twice; the robot pointed to a back exit
  away from the door with a lighted emergency exit sign through which the participants had come in; "Only three
  participants noticed the emergency exit sign behind the robot"; in a smaller follow-up, where the robot pointed into
  a dark room whose doorway furniture blocked, "Two of six participants followed the robot's guidance and squeezed
  past the couch into the dark room." and "An additional two participants stood with the robot".
- A. Y. Lin, K. Kuehl, J. Schoening and B. Hecht, "Understanding 'Death by GPS': A systematic study of catastrophic
  incidents associated with personal navigation technologies", CHI 2017, 1154-1166, DOI 10.1145/3025453.3025737 (the
  full text on the site of B. Hecht): 158 news stories about unique incidents, published in 2010 or later; "our corpus
  describes the deaths of 52 people in total, including two children."; "These deaths occurred across 45 incidents,
  or 28% of our corpus."; one of the stories is about a tourist who drove a rental car across a beach into the
  Atlantic Ocean.
- S. Sendelbach and M. Funk, "Alarm fatigue: a patient safety concern", AACN Advanced Critical Care 24(4) (2013)
  378-386: "Research has demonstrated that 72% to 99% of clinical alarms are false."; alarm fatigue "can result in
  desensitization to alarms and missed alarms."
- Y. Zhang, Q. V. Liao and R. K. E. Bellamy, "Effect of confidence and explanation on accuracy and trust calibration
  in AI-assisted decision making", FAT* 2020, DOI 10.1145/3351095.3372852 (arXiv 2001.02114): "confidence score can
  help calibrate people's trust in an AI model, but trust calibration alone is not sufficient to improve AI-assisted
  decision making"; 72 participants in the first experiment and nine in the second, which found "no evidence that
  showing explanation was more effective in trust calibration than the baseline."
- Mata v. Avianca, Inc., No. 22-cv-1461 (PKC), U.S. District Court for the Southern District of New York, Opinion
  and Order on Sanctions of 22 June 2023: the lawyers "submitted non-existent judicial opinions with fake quotes and
  citations created by the artificial intelligence tool ChatGPT"; the court imposed a penalty of 5,000 US dollars,
  jointly and severally, on the lawyers and their firm.

The quick checks quote G. Bansal and others (CHI 2021) and S. Lichtenstein, B. Fischhoff and L. D. Phillips (1976)
as the lessons hai-human-ai-teams and cog-heuristics-biases record them.

The 20 trips, the app and the four people are made up. Learner text in the pictures goes through html.escape.
"""
import ast
import copy
import html
import math

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-trust"
LANGS = ("en", "nl")
# ======== the course's own gap and appropriate, and the made-up trips ==================================================

def gap(followed, right):
    f = np.array(followed)
    r = np.array(right)
    return f.mean() - r.mean()


def appropriate(followed, right):
    f = np.array(followed)
    r = np.array(right)
    good = f == r
    return good.mean()


# The made-up trips of the pictures: on 20 trips, a navigation app advises a detour around a traffic jam. RIGHT says
# for each trip whether the detour really was faster (1) or not (0): the app is right on 14 of the 20 trips. Each
# made-up person follows the advice (1) or not (0).
RIGHT = [1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1]
PEOPLE = [
    [1] * 20,                                                         # always follows
    [0] * 20,                                                         # never follows
    [1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1],    # follows on 14 trips, without looking
    [1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1],    # checks the advice before following
]


def numbers() -> dict:
    """The numbers the text uses."""
    return {
        "trips": len(RIGHT),
        "right": sum(RIGHT),
        "followed": [sum(p) for p in PEOPLE],
        "gap": [round(float(gap(p, RIGHT)), 2) for p in PEOPLE],
        "appropriate": [round(float(appropriate(p, RIGHT)) * len(RIGHT)) for p in PEOPLE],
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:520px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "x": "how reliable the system is",
        "y": "trust",
        "low": "low",
        "high": "high",
        "calibrated": "calibrated trust",
        "over": "too much trust",
        "under": "too little trust",
        "points": ["always follows", "follows 14 times", "never follows"],
        "alt": "A square with how reliable a system is from low to high along the bottom, and trust from low to high "
               "up the side. A line from the bottom left to the top right is calibrated trust: as much trust as the "
               "system deserves. Above the line is too much trust, below it too little. Three made-up people use an "
               "app that is right on 14 of 20 trips: the person who always follows sits above the line, the person "
               "who never follows below it, and the person who follows on 14 trips on the line.",
    },
    "nl": {
        "x": "hoe betrouwbaar het systeem is",
        "y": "vertrouwen",
        "low": "weinig",
        "high": "veel",
        "calibrated": "calibrated trust",
        "over": "te veel vertrouwen",
        "under": "te weinig vertrouwen",
        "points": ["volgt altijd", "volgt 14 keer", "volgt nooit"],
        "alt": "Een vierkant met langs de onderkant hoe betrouwbaar een systeem is, van weinig tot veel, en langs de "
               "zijkant het vertrouwen, van weinig tot veel. Een lijn van linksonder naar rechtsboven is calibrated "
               "trust: zoveel vertrouwen als het systeem verdient. Boven de lijn is te veel vertrouwen, eronder te "
               "weinig. Drie verzonnen mensen gebruiken een app die op 14 van de 20 ritten gelijk heeft: wie altijd "
               "volgt zit boven de lijn, wie nooit volgt eronder, en wie op 14 ritten volgt op de lijn.",
    },
}


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


def idea_picture(lang: str) -> str:
    """Trust against how reliable a system is: the line of calibrated trust, too much trust above it and too little
    below it, and three made-up people of the lesson as dots (ink only)."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    x0, x1, top, bottom = 30.0, 196.0, 10.0, 160.0

    def x_of(v):
        return x0 + v * (x1 - x0)

    def y_of(v):
        return bottom - v * (bottom - top)

    parts = [_rect(x0, top, x1 - x0, bottom - top, "none", ink3, rx=0),
             _line(x_of(0), y_of(0), x_of(1), y_of(1), ink, 1.6),
             _t(x_of(0.64), y_of(0.64) - 6, w["calibrated"], 7.5, 700, ink, "end"),
             _t(x_of(0.04), y_of(0.9), w["over"], 7.5, 600, ink2),
             _t(x_of(0.96), y_of(0.08), w["under"], 7.5, 600, ink2, "end"),
             _t(x0, bottom + 10, w["low"], 7, 400, ink2),
             _t(x1, bottom + 10, w["high"], 7, 400, ink2, "end"),
             _t((x0 + x1) / 2, bottom + 21, w["x"], 7, 700, ink2, "middle"),
             _t(x0 - 4, bottom, w["low"], 7, 400, ink2, "end"),
             _t(x0 - 4, top + 6, w["high"], 7, 400, ink2, "end"),
             f'<text x="{x0 - 16:.1f}" y="{(top + bottom) / 2:.1f}" transform="rotate(-90 {x0 - 16:.1f} '
             f'{(top + bottom) / 2:.1f})" style="font-size:7px;font-weight:700;fill:{ink2}" '
             f'text-anchor="middle">{html.escape(w["y"])}</text>']
    reliable = sum(RIGHT) / len(RIGHT)
    for share, label in zip((1.0, reliable, 0.0), w["points"]):
        parts.append(f'<circle cx="{x_of(reliable):.1f}" cy="{y_of(share):.1f}" r="3.2" '
                     f'style="fill:{ink};stroke:none"/>')
        parts.append(_line(x_of(reliable) + 4, y_of(share), x1 + 6, y_of(share), ink3, 0.6))
        parts.append(_t(x1 + 9, y_of(share) + 2.5, label, 7, 600, ink))
    return _svg(bottom + 26, w["alt"], parts)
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


# ======== the pictures of the learner's own gap and appropriate ========================================================

YOURS_TEXT = {
    "en": {
        "gap": {
            "title": "Your gap() for four made-up people",
            "intro": "On 20 made-up trips, a navigation app advises a detour around a traffic jam, and the detour "
                     "really is faster on 14 of them. Four made-up people decide on each trip whether to follow the "
                     "advice. Each bar is your `gap` for one person: to the right, the person follows more often "
                     "than the app is right; to the left, less often.",
            "none": "As soon as your `gap` gives a number for each person, the bars appear here.",
            "right": "Right: the person who always follows trusts the app 0.3 too much, and the person who never "
                     "follows 0.7 too little. The third person follows on 14 trips, exactly as often as the app is "
                     "right, so the gap is 0. Does that make every choice of this person a good one?",
            "off": "Your bar differs from the course's where a dashed bar runs beside yours. For which person, and "
                   "do you subtract the share of `r` from the share of `f`?",
            "elsewhere": "For these four people, your `gap` gives the same as the course's. The check also tries "
                         "other people: what does it say there?",
        },
        "appropriate": {
            "title": "Your appropriate() trip by trip",
            "intro": "The same 20 trips. The top row shows where the app was right (a filled square) and where it "
                     "was wrong (an open square). In the row of each person, a filled square means the person "
                     "followed the advice. A colored square is a good choice by your `appropriate`, called on that "
                     "one trip. The bar on the right is your `appropriate` for all 20 trips.",
            "none": "As soon as your `appropriate` gives a number for each person, the rows appear here.",
            "right": "Right: following on 14 trips without looking gives 12 good choices out of 20, fewer than "
                     "always following (14). The person who checks the advice follows on 13 trips and makes 17 good "
                     "choices. On which trips does that person still choose wrong?",
            "off": "Your row differs from the course's where a dashed square or bar runs beside yours. On which "
                   "trips, and is `good` `True` both when the person follows a right app and when the person "
                   "skips a wrong one?",
            "elsewhere": "For these four people, your `appropriate` gives the same as the course's. The check also "
                         "tries other people: what does it say there?",
        },
        "labels": ["always follows", "never follows", "follows 14 times, without looking", "checks the advice"],
        "app": "the app was right",
        "under": "trusts too little",
        "over": "trusts too much",
        "alt_gap": "your gap: {values}",
        "alt_appropriate": "your appropriate: {values}",
    },
    "nl": {
        "gap": {
            "title": "Je gap() voor vier verzonnen mensen",
            "intro": "Op 20 verzonnen ritten raadt een navigatie-app een omweg rond een opstopping aan, en op 14 "
                     "ritten is de omweg echt sneller. Vier verzonnen mensen kiezen bij elke rit: het advies volgen of niet. Elke "
                     "balk is je `gap` voor één persoon: naar rechts volgt de persoon vaker dan de app gelijk heeft, "
                     "naar links minder vaak.",
            "none": "Zodra je `gap` voor elke persoon een getal geeft, verschijnen hier de balken.",
            "right": "Goed: wie altijd volgt, vertrouwt de app 0,3 te veel, en wie nooit volgt 0,7 te weinig. De "
                     "derde persoon volgt op 14 ritten, precies zo vaak als de app gelijk heeft, dus is de gap 0. "
                     "Is daarmee elke keuze van deze persoon goed?",
            "off": "Je balk wijkt af van de course waar een gestippelde balk naast de jouwe loopt. Bij welke persoon, "
                   "en trek je het deel van `r` af van het deel van `f`?",
            "elsewhere": "Voor deze vier mensen geeft je `gap` hetzelfde als de course. De check probeert ook andere "
                         "mensen: wat zegt de check daar?",
        },
        "appropriate": {
            "title": "Je appropriate() rit voor rit",
            "intro": "Dezelfde 20 ritten. De bovenste rij laat zien waar de app gelijk had (een gevuld vierkantje) en "
                     "waar de app fout zat (een open vierkantje). In de rij van elke persoon betekent een gevuld "
                     "vierkantje dat de persoon het advies volgde. Een gekleurd vierkantje is een goede keuze volgens "
                     "je `appropriate`, aangeroepen op alleen deze rit. De balk rechts is je `appropriate` voor alle 20 "
                     "ritten.",
            "none": "Zodra je `appropriate` voor elke persoon een getal geeft, verschijnen hier de rijen.",
            "right": "Goed: op 14 ritten volgen zonder te kijken geeft 12 goede keuzes van de 20, minder dan altijd "
                     "volgen (14). Wie het advies controleert volgt op 13 ritten en maakt 17 goede keuzes. Op welke "
                     "ritten kiest deze persoon nog verkeerd?",
            "off": "Je rij wijkt af van de course waar een gestippeld vierkantje of een gestippelde balk naast de "
                   "jouwe staat. Op welke ritten, en is `good` `True` als de persoon een app met gelijk volgt en "
                   "ook als de persoon een app met ongelijk overslaat?",
            "elsewhere": "Voor deze vier mensen geeft je `appropriate` hetzelfde als de course. De check probeert ook "
                         "andere mensen: wat zegt de check daar?",
        },
        "labels": ["volgt altijd", "volgt nooit", "volgt 14 keer, zonder te kijken", "controleert het advies"],
        "app": "de app had gelijk",
        "under": "vertrouwt te weinig",
        "over": "vertrouwt te veel",
        "alt_gap": "je gap: {values}",
        "alt_appropriate": "je appropriate: {values}",
    },
}


def _number(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_)) \
        and math.isfinite(float(v))


def _checked(fn):
    """fn, stopping with an error when it gives something that is not a number; the number as a float."""
    def run_(*args):
        v = fn(*args)
        if isinstance(v, np.ndarray) and v.ndim == 0:
            v = v.item()
        if not _number(v):
            raise ValueError("not a number")
        return float(v)
    return run_


def _differs(a: list, b: list) -> bool:
    return any(abs(x - y) > 1e-6 for x, y in zip(a, b))


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    return type(found) is not list or not check.same_value(found, [course(*c) for c in cases])


def _verdict_note(w: dict, off: bool, elsewhere: bool) -> str:
    """The note under a picture: what differs in the picture, else what differs in the check, else why it is right."""
    if off:
        return _note(w["off"], _LOSS_UI)
    return _note(w["elsewhere"], _LOSS_UI) if elsewhere else _note(w["right"])


def gap_svg(got: list, course: list, lang: str) -> tuple:
    """A row per person: the learner's gap as a bar from 0, to the right for too much trust and to the left for too
    little, the course's bar dashed beside it where they differ; True when a gap differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    off = _differs(got, course)
    fill = loss if off else pred
    zero, scale, row = 214.0, 104.0, 30.0

    def x_of(v):
        return zero + min(max(v, -1.0), 1.0) * scale

    parts = []
    for k, (mine, want, label) in enumerate(zip(got, course, words_["labels"])):
        top = 6 + k * row
        parts.append(_t(8, top + 8, label, 7, 700, ink2))
        y = top + 12
        parts.append(_rect(min(x_of(0), x_of(mine)), y, abs(x_of(mine) - x_of(0)), 9, fill, "none", rx=1))
        if abs(mine - want) > 1e-6:
            parts.append(_rect(min(x_of(0), x_of(want)), y, abs(x_of(want) - x_of(0)), 9, "none", ink2, "2 1.5",
                               rx=1))
        anchor, dx = ("start", 4) if mine >= 0 else ("end", -4)
        parts.append(_t(x_of(mine) + dx, y + 7.5, _num(round(mine, 3), lang), 8, 700, fill, anchor))
    bottom = 6 + len(got) * row
    parts.append(_line(x_of(0), 14, x_of(0), bottom, ink2, 1.0))
    parts.append(_line(x_of(-1), bottom, x_of(1), bottom, ink3, 0.8))
    for v in (-1, -0.5, 0, 0.5, 1):
        parts.append(_line(x_of(v), bottom, x_of(v), bottom + 3, ink3, 0.8))
        parts.append(_t(x_of(v), bottom + 12, _num(v, lang), 7, 400, ink2, "middle"))
    parts.append(_t(x_of(-1), bottom + 23, "← " + words_["under"], 7, 600, ink2))
    parts.append(_t(x_of(1), bottom + 23, words_["over"] + " →", 7, 600, ink2, "end"))
    values = "; ".join(f"{label}: {_num(round(v, 3), lang)}" for label, v in zip(words_["labels"], got))
    return _svg(bottom + 28, words_["alt_gap"].format(values=values), parts), off


def _cells(top: float, filled: list, colors: list, dashed: list) -> list:
    """A row of squares: filled or open, in a color, with a dashed square beside it where the course differs."""
    parts = []
    for i, (full, color, dash) in enumerate(zip(filled, colors, dashed)):
        x = 8 + i * 12
        parts.append(_rect(x, top, 9, 9, color if full else "none", color, rx=1))
        if dash:
            parts.append(_rect(x - 1.5, top - 1.5, 12, 12, "none", "var(--ea-ink-2)", "2 1.5", rx=1))
    return parts


def appropriate_svg(trips: list, shares: list, course_trips: list, course_shares: list, lang: str) -> tuple:
    """The app's row and a row per person: a square per trip, filled where the person followed, colored where the
    learner's appropriate calls that trip a good choice; on the right the learner's share as a bar, and the course's
    dashed beside it where they differ; True when a trip or a share differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    off = _differs(shares, course_shares) or any(_differs(a, b) for a, b in zip(trips, course_trips))
    color = loss if off else pred
    bar_x, bar_w, row = 258.0, 66.0, 30.0
    parts = [_t(8, 12, words_["app"], 7, 700, ink2)]
    parts += _cells(16, [r == 1 for r in RIGHT], [ink2] * len(RIGHT), [False] * len(RIGHT))
    for k, (mine, want, mine_share, want_share, person, label) in enumerate(
            zip(trips, course_trips, shares, course_shares, PEOPLE, words_["labels"])):
        top = 34 + k * row
        parts.append(_t(8, top + 8, label, 7, 700, ink2))
        good = [v > 0.5 for v in mine]
        parts += _cells(top + 12, [f == 1 for f in person], [color if g else ink3 for g in good],
                        [abs(a - b) > 1e-6 for a, b in zip(mine, want)])
        y = top + 12
        parts.append(_rect(bar_x, y, bar_w, 9, "var(--ea-inset)", ink3, rx=1))
        parts.append(_rect(bar_x, y, bar_w * min(max(mine_share, 0.0), 1.0), 9, color, "none", rx=1))
        if abs(mine_share - want_share) > 1e-6:
            parts.append(_rect(bar_x, y, bar_w * want_share, 9, "none", ink2, "2 1.5", rx=1))
        parts.append(_t(bar_x + bar_w, top + 8, _num(round(mine_share, 3), lang), 8, 700, color, "end"))
    values = "; ".join(f"{label}: {_num(round(v, 3), lang)}" for label, v in zip(words_["labels"], shares))
    return _svg(34 + len(PEOPLE) * row, words_["alt_appropriate"].format(values=values), parts), off


def gap_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["gap"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [_checked(fn)(list(p), list(RIGHT)) for p in PEOPLE])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = gap_svg(got, [float(gap(p, RIGHT)) for p in PEOPLE], lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, gap))
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def _per_trip(fn, person: list) -> list:
    """fn called on each trip alone: one 0 or 1 for each of the 20 trips."""
    return [fn([f], [r]) for f, r in zip(person, RIGHT)]


def appropriate_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["appropriate"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(
        lambda: [[_per_trip(_checked(fn), p) for p in PEOPLE], [_checked(fn)(list(p), list(RIGHT)) for p in PEOPLE]])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    course = [[[float(v) for v in _per_trip(appropriate, p)] for p in PEOPLE],
              [float(appropriate(p, RIGHT)) for p in PEOPLE]]
    svg, off = appropriate_svg(got[0], got[1], course[0], course[1], lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, appropriate))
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
    """A value in a check message, the way Python shows it: `0.25`, and a list as code."""
    return check._as_python(v)


_IMPORT = "import numpy as np\n\n\n"
_ARRAYS = "    f = np.array(followed)\n    r = np.array(right)\n"


# exercise 1: gap
def _gg(fill: str) -> str:
    return _IMPORT + "def gap(followed, right):\n" + _ARRAYS + f"    return {fill}\n"


_G_START = _gg("...")
_G = _gg("f.mean() - r.mean()")
_G_SIGN = _gg("r.mean() - f.mean()")
_G_COUNTS = _gg("f.sum() - r.sum()")
_G_TRUST = _gg("f.mean()")
_G_MATCH = _gg("(f == r).mean()")
_G_ABS = _gg("abs(f.mean() - r.mean())")


# exercise 2: appropriate
def _ag(fill: str) -> str:
    return _IMPORT + "def appropriate(followed, right):\n" + _ARRAYS + f"    good = {fill}\n" + "    return good.mean()\n"


_A_START = _ag("...")
_A = _ag("f == r")
_A_FOLLOWS = _ag("f == 1")
_A_RIGHT = _ag("r == 1")
_A_BOTH = _ag("f * r")
_A_FLIP = _ag("f != r")
_A_OVER = _ag("f <= r")

_G_VISIBLE = [([1, 1, 1, 1], [1, 1, 0, 1]), ([1, 0, 1, 1], [0, 1, 1, 1]),
              ([1, 1, 1, 1, 1, 1, 1, 1], [1, 0, 1, 0, 1, 1, 0, 1])]
_A_VISIBLE = [([1, 1, 1, 1], [1, 1, 0, 1]), ([1, 0, 1, 0], [1, 0, 0, 0]),
              ([0, 0, 1, 1, 1, 0, 1, 1], [0, 0, 1, 1, 0, 0, 1, 1])]

EXERCISES = {
    "gap": FunctionBox(
        name="gap",
        function="gap",
        start=_G_START,
        solution=_G,
        visible=_G_VISIBLE,
        hidden=[([0, 0, 0, 0], [1, 1, 0, 1]), ([0, 1, 0, 0], [1, 1, 1, 1]), ([1], [1]), ([0], [1]), ([1], [0]),
                ([1, 0], [0, 1]), (list(PEOPLE[3]), list(RIGHT)), (list(PEOPLE[1]), list(RIGHT))],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=gap_picture,
        mistakes=[
            Mistake("sign", wrong=_G_SIGN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the sign is turned around, so a person "
                       "who follows more often than the system is right comes out below 0. Which share comes first?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: het teken is omgedraaid, dus komt iemand "
                       "die vaker volgt dan het systeem gelijk heeft onder de 0 uit. Welk deel komt eerst?"),
            Mistake("counts", wrong=_G_COUNTS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you subtract counts, so the answer grows "
                       "with the number of cases. Which method of an array gives a share?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je trekt aantallen van elkaar af, dus "
                       "groeit het antwoord met het aantal gevallen. Welke methode van een array geeft een deel?"),
            Mistake("trust", wrong=_G_TRUST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is how often the person follows. "
                       "Compared with what?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zo vaak volgt de persoon. Vergeleken met "
                       "wat?"),
            Mistake("match", wrong=_G_MATCH,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you count the cases where following and "
                       "being right go together, which is Exercise 2. Here you compare two shares: how often the "
                       "person follows, and how often the system is right. Can you subtract them?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je telt de gevallen waarin volgen en gelijk "
                       "hebben samengaan, en dat is Oefening 2. Hier vergelijk je twee delen: hoe vaak de persoon "
                       "volgt, en hoe vaak het systeem gelijk heeft. Kun je de delen van elkaar aftrekken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with how much more often the person follows than the system is "
                            "right: the share of `f` minus the share of `r`.",
                      "nl": "Vervang de `...` door hoeveel vaker de persoon volgt dan het systeem gelijk heeft: het "
                            "deel van `f` min het deel van `r`."},
            "arguments": {"en": "The check calls `{call}`, with two lists of 0 and 1, and the `def` line of your "
                                "function has a different number of names between its parentheses. Can you keep "
                                "`(followed, right)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten van 0 en 1, en de `def`-regel van je "
                                "functie heeft een ander aantal namen tussen de haakjes. Kun je `(followed, right)` "
                                "houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Do you take the share of the cases "
                            "the person follows, minus the share of the cases the system is right?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neem je het deel van de gevallen "
                            "waarin de persoon volgt, min het deel van de gevallen waarin het systeem gelijk heeft?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the person follows less often than the system is right. How does "
                             "the answer show trust that is too low?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier volgt de persoon minder vaak dan het systeem gelijk heeft. "
                             "Hoe laat het antwoord te weinig vertrouwen zien?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een "
                                "`return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: whose trust matches the app on average?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: van wie past het vertrouwen gemiddeld "
                              "bij de app?"},
        },
    ),
    "appropriate": FunctionBox(
        name="appropriate",
        function="appropriate",
        start=_A_START,
        solution=_A,
        visible=_A_VISIBLE,
        hidden=[([0, 0, 0, 0], [1, 1, 0, 1]), ([0, 1, 0, 0], [1, 1, 1, 1]), ([1], [1]), ([0], [1]), ([1], [0]),
                ([0], [0]), ([1, 0], [0, 1]), (list(PEOPLE[2]), list(RIGHT)), (list(PEOPLE[3]), list(RIGHT))],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=appropriate_picture,
        mistakes=[
            Mistake("follows", wrong=_A_FOLLOWS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is how often the person follows, "
                       "whether the system is right or not. Where does `r` come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zo vaak volgt de persoon, of het systeem nu "
                       "gelijk heeft of niet. Waar komt `r` in je antwoord?"),
            Mistake("right", wrong=_A_RIGHT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is how often the system is right, "
                       "whatever the person does. Where does `f` come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zo vaak heeft het systeem gelijk, wat de "
                       "persoon ook doet. Waar komt `f` in je antwoord?"),
            Mistake("both", wrong=_A_BOTH,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you only count the cases where the person "
                       "follows a system that is right. Is not following a system that is wrong also a good choice?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je telt alleen de gevallen waarin de "
                       "persoon een systeem volgt dat gelijk heeft. Is een systeem dat fout zit niet volgen ook een "
                       "goede keuze?"),
            Mistake("flip", wrong=_A_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you count the cases where following and "
                       "being right do not go together, the wrong choices. Which comparison gives the good ones?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je telt de gevallen waarin volgen en gelijk "
                       "hebben niet samengaan, de verkeerde keuzes. Welke vergelijking geeft de goede?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a comparison that is `True` where the person follows a system "
                            "that is right, or does not follow a system that is wrong.",
                      "nl": "Vervang de `...` door een vergelijking: `True` waar de persoon een systeem volgt dat "
                            "gelijk heeft, of een systeem dat fout zit niet volgt."},
            "arguments": {"en": "The check calls `{call}`, with two lists of 0 and 1, and the `def` line of your "
                                "function has a different number of names between its parentheses. Can you keep "
                                "`(followed, right)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten van 0 en 1, en de `def`-regel van je "
                                "functie heeft een ander aantal namen tussen de haakjes. Kun je `(followed, right)` "
                                "houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is `good` `True` exactly where "
                            "following and being right go together: both 1, or both 0?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is `good` precies `True` waar volgen "
                            "en gelijk hebben samengaan: allebei 1, of allebei 0?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the person does not follow a system that is right. Is that a good "
                             "choice?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier volgt de persoon een systeem met gelijk niet. Is dat een "
                             "goede keuze?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een "
                                "`return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: who relies on the app in the right trips?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wie leunt op de app bij de juiste ritten?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["gap", "appropriate", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("gap", _G_START, "empty", None),
    ("gap", "", "empty", None),
    ("gap", _G, "correct", None),
    ("gap", _gg("np.mean(f) - np.mean(r)"), "correct", None),
    ("gap", _gg("(f - r).mean()"), "correct", None),
    ("gap", _gg("sum(followed) / len(followed) - sum(right) / len(right)"), "correct", None),
    ("gap", _G_SIGN, "wrong", "sign"),
    ("gap", _gg("np.mean(r) - np.mean(f)"), "wrong", "sign"),
    ("gap", _G_COUNTS, "wrong", "counts"),
    ("gap", _G_TRUST, "wrong", "trust"),
    ("gap", _G_MATCH, "wrong", "match"),
    ("gap", _G_ABS, "almost", None),
    ("gap", _gg("abs(np.mean(f) - np.mean(r))"), "almost", None),
    ("gap", _gg("0"), "wrong", None),
    ("gap", _gg("f.mean() - r.mean())"), "error", None),
    ("gap", _G.replace("def gap(followed, right):", "def gap(followed):"), "error", "arguments"),
    ("gap", _G.replace("    return ", "    if len(right) == -1:\n        return "), "wrong", "unreached"),
    ("gap", _G.replace("return", "answer ="), "wrong", "no-return"),
    ("gap", _G.replace("    return ", "    print(f.mean() - r.mean())\n    answer = "), "wrong", "prints"),
    ("gap", _G.replace("    r = np.array(right)\n", "    r = np.array(right)\n    extra = ...\n"), "wrong", "dots-left"),
    ("gap", "x = 1\n", "wrong", "no-function"),
    ("appropriate", _A_START, "empty", None),
    ("appropriate", "", "empty", None),
    ("appropriate", _A, "correct", None),
    ("appropriate", _ag("r == f"), "correct", None),
    ("appropriate", _ag("f * r + (1 - f) * (1 - r)"), "correct", None),
    ("appropriate", _ag("1 - abs(f - r)"), "correct", None),
    ("appropriate", _A_FOLLOWS, "wrong", "follows"),
    ("appropriate", _ag("f"), "wrong", "follows"),
    ("appropriate", _A_RIGHT, "wrong", "right"),
    ("appropriate", _ag("r"), "wrong", "right"),
    ("appropriate", _A_BOTH, "wrong", "both"),
    ("appropriate", _ag("(f == 1) & (r == 1)"), "wrong", "both"),
    ("appropriate", _A_FLIP, "wrong", "flip"),
    ("appropriate", _A_OVER, "almost", None),
    ("appropriate", _ag("r >= f"), "almost", None),
    ("appropriate", _ag("f == f"), "wrong", None),
    ("appropriate", _ag("f == r)"), "error", None),
    ("appropriate", _A.replace("def appropriate(followed, right):", "def appropriate(followed):"), "error",
     "arguments"),
    ("appropriate", _A.replace("    return good.mean()\n", "    if len(right) == -1:\n        return good.mean()\n"),
     "wrong", "unreached"),
    ("appropriate", _A.replace("    return good.mean()\n", "    answer = good.mean()\n"), "wrong", "no-return"),
    ("appropriate", _A.replace("    return good.mean()\n", "    print(good.mean())\n"), "wrong", "prints"),
    ("appropriate", _A.replace("    r = np.array(right)\n", "    r = np.array(right)\n    extra = ...\n"), "wrong",
     "dots-left"),
    ("appropriate", "x = 1\n", "wrong", "no-function"),
]
