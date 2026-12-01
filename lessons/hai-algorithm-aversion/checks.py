# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-algorithm-aversion: extra gives how much more error a human makes than a model, as a share,
and woa gives the average weight of advice of a group: the share of the way from a first estimate to the advice that
each person moved.

Sources, read for this lesson:
- B. J. Dietvorst, J. P. Simmons and C. Massey, "Algorithm aversion: people erroneously avoid algorithms after seeing
  them err", Journal of Experimental Psychology: General 144(1) (2015) 114-126, DOI 10.1037/xge0000033 (the published
  version on the site of the Wharton School, and the abstract in the repository of the University of Pennsylvania):
  "Research shows that evidence-based algorithms more accurately predict the future than do human forecasters."; "Yet
  when forecasters are deciding whether to use a human forecaster or a statistical algorithm, they often choose the
  human forecaster."; "We show that people are especially averse to algorithmic forecasters after seeing them perform,
  even when they see them outperform a human forecaster."; "This is because people more quickly lose confidence in
  algorithmic than human forecasters after seeing them make the same mistake."; "In 5 studies, participants either saw
  an algorithm make forecasts, a human make forecasts, both, or neither."; "They then decided whether to tie their
  incentives to the future predictions of the algorithm or the human."; "Participants who saw the algorithm perform
  were less confident in it, and less likely to choose it over an inferior human forecaster."; the tasks
  were forecasts of the success of MBA applicants and of the rank of US states by number of departing airline
  passengers; humans made "15-29% more error than the model in the MBA student forecasting task" and "90-97% more
  error than the model in the airline passenger forecasting task"; "610 of 741 [83%] across the five studies" saw the
  model outperform the human; "seeing algorithms err makes people less confident in them". The share of people who
  chose the model in each condition is only in a figure and is not used.
- J. M. Logg, J. A. Minson and D. A. Moore, "Algorithm appreciation: people prefer algorithmic to human judgment",
  Organizational Behavior and Human Decision Processes 151 (2019) 90-103, DOI 10.1016/j.obhdp.2018.12.005 (the author
  version on eScholarship): "lay people adhere more to advice when they think it comes from an algorithm"; weight of
  advice is 0 when a participant ignores advice and 100% when the participant takes it over; in Experiment 1A,
  people estimated "the weight of a person in a photograph"; "Everyone received the same advice (163 lb), which was
  actually the average estimate of 415 participants", labeled as coming from other people or an algorithm, and "164 lb
  was the actual weight"; weight of advice 0.45 with the label algorithm against 0.30 with the label people; "Yet,
  researchers predicted the opposite result (Experiment 1D)."; in Experiment 3, people chose whose estimate would set
  their bonus: "participants even chose the algorithm's estimate over their own estimate (66%)", and 88% chose it over
  another participant's estimate; in Experiment 4, 70 national security professionals "took less advice than lay
  people", and "the experts heavily discounted all advice sources".
- B. J. Dietvorst, J. P. Simmons and C. Massey, "Overcoming algorithm aversion: people will use imperfect algorithms if
  they can (even slightly) modify them", Management Science 64(3) (2018) 1155-1170, DOI 10.1287/mnsc.2016.2643 (the
  published version on the site of the Wharton School): forecasts of the percentile of high-school students on a math
  test, with a model "off by 17.5 percentiles on average"; Study 1: "only 32% of participants in the can't-change
  condition chose to use the model's forecasts", against 76% when they could adjust each forecast by up to 10
  percentiles; Study 2: 47% against 71%, 71% and 68% for adjustments of up to 10, 5 and 2 percentiles; people who
  could adjust made smaller errors overall, and "Participants in our studies did often worsen the algorithm's
  forecasts when given the ability to adjust them."
- W. M. Grove and P. E. Meehl, "Comparative efficiency of informal (subjective, impressionistic) and formal
  (mechanical, algorithmic) prediction procedures: the clinical-statistical controversy", Psychology, Public Policy,
  and Law 2 (1996) 293-323 (the full text on a site of the University of Minnesota), reporting the meta-analysis of
  W. M. Grove, D. H. Zald, B. S. Lebow, B. E. Snitz and C. Nelson, Psychological Assessment 12(1) (2000) 19-30, DOI
  10.1037/1040-3590.12.1.19: "Of the 136 studies, 64 favored the actuary by this criterion, 64 showed approximately
  equivalent accuracy, and 8 favored the clinician."
- N. Castelo, M. W. Bos and D. R. Lehmann, "Task-dependent algorithm aversion", Journal of Marketing Research 56(5)
  (2019) 809-825, as the authors summarize it in NIM Marketing Intelligence Review 11(2) (2019), DOI
  10.2478/nimmir-2019-0012: "consumers trust algorithms more for objective tasks that involve quantifiable and
  measurable facts", and the opposite for tasks like hiring employees.
- E. Bogert, A. Schecter and R. T. Watson, "Humans rely more on algorithms than social influence as a task becomes more
  difficult", Scientific Reports 11 (2021), DOI 10.1038/s41598-021-87480-9 (the abstract).
- N. Agarwal, A. Moehring, P. Rajpurkar and T. Salz, "Combining human expertise with artificial intelligence:
  experimental evidence from radiology", NBER Working Paper 31422 (2023, revised), DOI 10.3386/w31422 (a working
  paper): "In total, 227 radiologists participated in our experiment.", reading chest X-ray cases; AI assistance "does not improve radiologists'
  average diagnostic quality, even though its predictions are more accurate than 78% of them"; radiologists
  "underweight AI predictions"; the paper calls under-weighting the AI "automation neglect".

The quick checks lean on the lesson hai-trust: appropriate reliance on an app that is right on 14 of 20 trips, and the
words of R. Parasuraman and V. Riley (1997) as that lesson quotes them: "Disuse, or the neglect or underutilization of
automation, is commonly caused by alarms that activate falsely."

The 10 rounds, the forecasts, the jar of sweets and the ten guessers are made up. Learner text in the pictures goes
through html.escape.
"""
import ast
import copy
import html
import math

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-algorithm-aversion"
LANGS = ("en", "nl")
# ======== the course's own extra and woa, and the made-up rounds and guesses =============================================

def extra(model, human, truth):
    m = np.array(model)
    h = np.array(human)
    t = np.array(truth)
    model_error = abs(m - t)
    human_error = abs(h - t)
    return human_error.mean() / model_error.mean() - 1


def woa(first, advice, final):
    s = np.array(first)
    a = np.array(advice)
    f = np.array(final)
    moved = (f - s) / (a - s)
    return moved.mean()


# The made-up rounds of the worked example and of the picture of Exercise 1: a model and a human forecast the
# percentile of 10 made-up applicants. The model's errors add up to 150 and the human's to 180, but the model's miss
# in round 2 (45) is the biggest of all.
TRUTH = [62, 35, 80, 47, 71, 55, 28, 90, 66, 40]
MODEL = [70, 80, 68, 57, 56, 64, 42, 79, 50, 50]
HUMAN = [42, 50, 62, 69, 55, 74, 49, 73, 80, 58]

# The made-up guessers of the picture of Exercise 2: ten people guess how many sweets are in a jar and all get the
# same advice, 480. The first five see the label "algorithm", the last five "other people". One person of the second
# group moves away from the advice.
ADVICE = 480
FIRST = [300, 640, 400, 720, 360, 320, 600, 420, 680, 380]
FINAL = [390, 520, 420, 600, 390, 360, 540, 405, 530, 405]
GROUPS = [range(0, 5), range(5, 10)]


def numbers() -> dict:
    """The numbers the text uses."""
    m_err = [abs(x - t) for x, t in zip(MODEL, TRUTH)]
    h_err = [abs(x - t) for x, t in zip(HUMAN, TRUTH)]
    return {
        "rounds": len(TRUTH),
        "model_error": sum(m_err),
        "human_error": sum(h_err),
        "model_max": max(m_err),
        "human_max": max(h_err),
        "extra": round(float(extra(MODEL, HUMAN, TRUTH)), 3),
        "after_two": round(float(extra(MODEL[:2], HUMAN[:2], TRUTH[:2])), 3),
        "ahead_from": next(k for k in range(1, 11)
                           if all(extra(MODEL[:j], HUMAN[:j], TRUTH[:j]) > 0 for j in range(k, 11))),
        "woa": [round(float(woa([FIRST[i] for i in g], [ADVICE] * 5, [FINAL[i] for i in g])), 3) for g in GROUPS],
        "away": [i for i in range(10) if (FINAL[i] - FIRST[i]) * (ADVICE - FIRST[i]) < 0],
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "aversion": "algorithm aversion",
        "aversion_caption": "which forecaster people choose",
        "human": "human",
        "algorithm": "algorithm",
        "before": "no mistake seen yet",
        "after": "after seeing it err",
        "appreciation": "algorithm appreciation",
        "appreciation_caption": "how far people move toward the same advice",
        "own": "own guess",
        "advice": "advice",
        "people_label": "label: other people, {v}",
        "algorithm_label": "label: algorithm, {v}",
        "alt": "Two tracks. Algorithm aversion: on a line from choosing the human to choosing the algorithm, people move "
               "toward the human after seeing the algorithm err. Algorithm appreciation: on a line from the own guess "
               "to the advice, people moved 0.30 of the way when the advice was labeled as coming from other people, "
               "and 0.45 when the same advice was labeled as coming from an algorithm.",
    },
    "nl": {
        "aversion": "algorithm aversion",
        "aversion_caption": "welke voorspeller mensen kiezen",
        "human": "mens",
        "algorithm": "algoritme",
        "before": "nog geen fout gezien",
        "after": "na het zien van een fout",
        "appreciation": "algorithm appreciation",
        "appreciation_caption": "hoe ver mensen opschuiven naar hetzelfde advies",
        "own": "eigen schatting",
        "advice": "advies",
        "people_label": "label: andere mensen, {v}",
        "algorithm_label": "label: algoritme, {v}",
        "alt": "Twee lijnen. Algorithm aversion: op een lijn van de mens kiezen naar het algoritme kiezen schuiven "
               "mensen op naar de mens nadat mensen het algoritme een fout zagen maken. Algorithm appreciation: op een lijn van "
               "de eigen schatting naar het advies schoven mensen 0,30 van de afstand op bij het label andere mensen, "
               "en 0,45 bij hetzelfde advies met het label algoritme.",
    },
}

# Logg, Minson and Moore (2019), Experiment 1A: weight of advice with the label other people, and with the label
# algorithm, for the same advice
LOGG = (0.30, 0.45)


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


def _circle(x: float, y: float, r: float, fill: str, stroke: str = "none", dash: str = "", width: float = 1.2) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _arrow(x1: float, x2: float, y: float, color: str) -> list:
    """A level arrow from x1 to x2, with its head at x2."""
    d = 6 if x2 > x1 else -6
    return [_line(x1, y, x2 - d * 0.8, y, color),
            f'<polygon points="{x2:.1f},{y:.1f} {x2 - d:.1f},{y - 3:.1f} {x2 - d:.1f},{y + 3:.1f}" '
            f'style="fill:{color};stroke:none"/>']


def idea_picture(lang: str) -> str:
    """Two tracks: aversion moves the choice toward the human after an error is seen; appreciation moves people
    further toward the same advice when it is labeled as an algorithm's (ink only)."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    x0, x1 = 70.0, 270.0
    parts = [_t(8, 14, w["aversion"], 8.5, 700, ink), _t(8, 26, w["aversion_caption"], 7, 600, ink2),
             _line(x0, 48, x1, 48, ink3), _t(x0 - 6, 51, w["human"], 7.5, 700, ink2, "end"),
             _t(x1 + 6, 51, w["algorithm"], 7.5, 700, ink2),
             _circle(230, 48, 3.5, ink), _t(230, 39, w["before"], 7, 600, ink2, "middle"),
             _circle(120, 48, 3.5, "var(--ea-page)", ink), _t(120, 63, w["after"], 7, 600, ink2, "middle")]
    parts += _arrow(224, 126, 48, ink2)
    people, algorithm = (x0 + v * (x1 - x0) for v in LOGG)
    shown = [f"{v:.2f}".replace(".", ",") if lang == "nl" else f"{v:.2f}" for v in LOGG]
    parts += [_t(8, 88, w["appreciation"], 8.5, 700, ink), _t(8, 100, w["appreciation_caption"], 7, 600, ink2),
              _line(x0, 124, x1, 124, ink3), _line(x0, 120, x0, 128, ink3), _line(x1, 120, x1, 128, ink3),
              _t(x0 - 6, 127, w["own"], 7.5, 700, ink2, "end"), _t(x1 + 6, 127, w["advice"], 7.5, 700, ink2),
              _circle(people, 124, 3.5, "var(--ea-page)", ink),
              _t(people, 139, w["people_label"].format(v=shown[0]), 7, 600, ink2, "middle"),
              _circle(algorithm, 124, 3.5, ink),
              _t(algorithm, 115, w["algorithm_label"].format(v=shown[1]), 7, 600, ink2, "middle")]
    parts += _arrow(people + 5, algorithm - 5, 124, ink2)
    return _svg(146, w["alt"], parts)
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


# ======== the pictures of the learner's own extra and woa ==============================================================

YOURS_TEXT = {
    "en": {
        "extra": {
            "title": "Your extra() on 10 made-up rounds",
            "intro": "A model and a made-up human forecast the percentile of 10 made-up applicants. The bars show the "
                     "error of each forecast: filled for the model, open for the human. The line shows your `extra` "
                     "over the rounds so far: above the zero line, the human has made more error than the model; "
                     "below it, less.",
            "none": "As soon as your `extra` gives a number for the rounds so far, the line appears here.",
            "right": "Right: over all 10 rounds, the human makes 20% more error than the model. Yet after round 2, "
                     "the line is below zero: the model's one big miss made the human look better. Someone who "
                     "stopped watching then would choose the human. From which round on does the model stay ahead?",
            "off": "Your line differs from the course where a dashed circle sits beside a point. Do you divide the "
                   "human's average error by the model's average error, and take off 1?",
            "elsewhere": "For these 10 rounds, your `extra` gives the same as the course. The check tries other cases "
                         "too: what does the check say there?",
        },
        "woa": {
            "title": "Your woa() for ten made-up people",
            "intro": "Ten made-up people guess how many sweets are in a jar, then all get the same advice: 480. The "
                     "first five see the label \"algorithm\", the other five \"other people\". Each line runs from a "
                     "person's first guess (0) to the advice (1); the dot is your `woa` for that one person. The bars "
                     "are your `woa` for each group.",
            "none": "As soon as your `woa` gives a number for each person, the lines appear here.",
            "right": "Right: with the label \"algorithm\", the group moved 0.45 of the way on average; with \"other "
                     "people\", 0.3, for the same advice. One person in the second group moved away from the advice "
                     "and gets a share below 0. Why does that person pull the second group down?",
            "off": "Your dots differ from the course where a dashed circle sits beside them. Is `moved` the share of "
                   "the way from the first guess to the advice, with its sign?",
            "elsewhere": "For these ten people, your `woa` gives the same as the course. The check tries other cases "
                         "too: what does the check say there?",
        },
        "model": "model",
        "human": "human",
        "round": "round",
        "ahead": "model ahead",
        "behind": "human ahead",
        "line": "your extra",
        "groups": ["algorithm", "other people"],
        "first": "first guess",
        "advice": "advice",
        "alt_extra": "your extra after each round: {values}",
        "alt_woa": "your woa per group: {values}",
    },
    "nl": {
        "extra": {
            "title": "Je extra() over 10 verzonnen rondes",
            "intro": "Een model en een verzonnen mens voorspellen het percentiel van 10 verzonnen kandidaten. De "
                     "balken tonen de fout van elke voorspelling: gevuld voor het model, open voor de mens. De lijn "
                     "toont je `extra` over de rondes tot dan toe: boven de nullijn maakte de mens grotere fouten dan "
                     "het model, eronder kleinere.",
            "none": "Zodra je `extra` een getal geeft voor de rondes tot dan toe, verschijnt hier de lijn.",
            "right": "Goed: over alle 10 rondes is de fout van de mens gemiddeld 20% groter dan de fout van het "
                     "model. Toch zit de lijn na ronde 2 onder nul: de ene grote misser van het model liet de mens "
                     "beter lijken. Wie daar stopte met kijken zou de mens kiezen. Vanaf welke ronde blijft het model "
                     "voor?",
            "off": "Je lijn wijkt af van de course waar een gestippeld rondje naast een punt staat. Deel je de "
                   "gemiddelde fout van de mens door de gemiddelde fout van het model, en haal je er 1 af?",
            "elsewhere": "Voor deze 10 rondes geeft je `extra` hetzelfde als de course. De check probeert ook andere "
                         "gevallen: wat zegt de check daar?",
        },
        "woa": {
            "title": "Je woa() voor tien verzonnen mensen",
            "intro": "Tien verzonnen mensen schatten hoeveel snoepjes er in een pot zitten, en krijgen daarna "
                     "allemaal hetzelfde advies: 480. De eerste vijf zien het label \"algoritme\", de andere vijf "
                     "\"andere mensen\". Elke lijn loopt van de eerste schatting van een persoon (0) naar het advies "
                     "(1); de stip is je `woa` voor alleen deze persoon. De balken zijn je `woa` per groep.",
            "none": "Zodra je `woa` voor elke persoon een getal geeft, verschijnen hier de lijnen.",
            "right": "Goed: met het label \"algoritme\" schoof de groep gemiddeld 0,45 van de afstand op; met "
                     "\"andere mensen\" 0,3, bij hetzelfde advies. Eén persoon in de tweede groep schoof weg van het "
                     "advies en krijgt een deel onder 0. Waarom trekt deze persoon de tweede groep omlaag?",
            "off": "Je stippen wijken af van de course waar een gestippeld rondje naast een stip staat. Is `moved` "
                   "het deel van de afstand van de eerste schatting naar het advies, met het teken erbij?",
            "elsewhere": "Voor deze tien mensen geeft je `woa` hetzelfde als de course. De check probeert ook andere "
                         "gevallen: wat zegt de check daar?",
        },
        "model": "model",
        "human": "mens",
        "round": "ronde",
        "ahead": "model voor",
        "behind": "mens voor",
        "line": "je extra",
        "groups": ["algoritme", "andere mensen"],
        "first": "eerste schatting",
        "advice": "advies",
        "alt_extra": "je extra na elke ronde: {values}",
        "alt_woa": "je woa per groep: {values}",
    },
}


def _number(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_)) \
        and math.isfinite(float(v))


def _checked(fn):
    """fn, stopping with an error when it gives something that is not a number; the number as a float."""
    def run_(*args):
        with np.errstate(all="ignore"):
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

    def run_():
        with np.errstate(all="ignore"):
            return [fn(*copy.deepcopy(c)) for c in cases]
    found = _call(run_)
    with np.errstate(all="ignore"):
        want = [course(*c) for c in cases]
    return type(found) is not list or not check.same_value(found, want)


def _verdict_note(w: dict, off: bool, elsewhere: bool) -> str:
    """The note under a picture: what differs in the picture, else what differs in the check, else why it is right."""
    if off:
        return _note(w["off"], _LOSS_UI)
    return _note(w["elsewhere"], _LOSS_UI) if elsewhere else _note(w["right"])


def _shown_number(v: float, lang: str, digits: int = 3) -> str:
    shown = _num(round(v, digits), lang)
    return _num(float(f"{v:.2g}"), lang) if len(shown) > 7 else shown


def _bar(x: float, y: float, width: float, mine: float, want: float, color: str, lang: str) -> list:
    """A bar from 0 to 1 with the learner's share, the course's share dashed where it differs, and the number."""
    parts = [_rect(x, y, width, 9, "var(--ea-inset)", "var(--ea-ink-3)", rx=1),
             _rect(x, y, width * min(max(mine, 0.0), 1.0), 9, color, "none", rx=1)]
    if abs(mine - want) > 1e-6:
        parts.append(_rect(x, y, width * min(max(want, 0.0), 1.0), 9, "none", "var(--ea-ink-2)", "2 1.5", rx=1))
    parts.append(_t(x + width + 5, y + 8, _shown_number(mine, lang), 8, 700, color))
    return parts


_BAR_X, _BAR_W = 128.0, 150.0


def _rounds_x(i: int) -> float:
    return 62.0 + i * 24.0


def _extra_y(v: float) -> float:
    return 135.0 - 30.0 * min(max(v, -0.6), 1.6)


def extra_svg(mine: list, want: list, lang: str) -> tuple:
    """The error of the model (filled) and the human (open) in each round, and the learner's extra over the rounds
    so far as a line, with the course's point dashed where it differs; True when anything differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    off = _differs(mine, want)
    color = loss if off else pred
    parts = [_rect(8, 4, 6, 6, ink2, ink2, rx=1), _t(17, 10, words_["model"], 7, 700, ink2),
             _rect(52, 4, 6, 6, "none", ink2, rx=1), _t(61, 10, words_["human"], 7, 700, ink2),
             _t(8, 73, words_["round"], 7, 700, ink2)]
    for i, (t, m, h) in enumerate(zip(TRUTH, MODEL, HUMAN)):
        x = _rounds_x(i)
        parts += [_rect(x - 6, 64 - abs(m - t), 5, abs(m - t), ink2, "none", rx=0),
                  _rect(x + 1, 64 - abs(h - t), 5, abs(h - t), "none", ink2, rx=0),
                  _t(x, 73, str(i + 1), 7, 600, ink3, "middle")]
    parts += [_line(56, 64, 290, 64, ink3), _line(56, _extra_y(0), 290, _extra_y(0), ink3),
              _t(8, 104, words_["line"], 7, 700, color), _t(8, 128, words_["ahead"], 7, 600, ink2),
              _t(8, 147, words_["behind"], 7, 600, ink2)]
    points = [(_rounds_x(i), _extra_y(v)) for i, v in enumerate(mine)]
    path = " ".join(f"{'M' if k == 0 else 'L'} {x:.1f} {y:.1f}" for k, (x, y) in enumerate(points))
    parts.append(f'<path d="{path}" style="fill:none;stroke:{color};stroke-width:1.2"/>')
    for i, (v, w_) in enumerate(zip(mine, want)):
        parts.append(_circle(_rounds_x(i), _extra_y(v), 2.4, color))
        if abs(v - w_) > 1e-6:
            parts.append(_circle(_rounds_x(i), _extra_y(w_), 3.8, "none", ink2, "2 1.5", 0.8))
    parts.append(_t(_rounds_x(9) + 8, _extra_y(mine[-1]) + 3, _shown_number(mine[-1], lang, 2), 8, 700, color))
    values = "; ".join(_shown_number(v, lang, 2) for v in mine)
    return _svg(160, words_["alt_extra"].format(values=values), parts), off


def _guess_x(v: float) -> float:
    return 120.0 + 100.0 * min(max(v, -0.45), 1.45)


def _guess_y(i: int) -> float:
    return 22.0 + i * 13.0 + (6.0 if i >= 5 else 0.0)


def woa_svg(people: list, groups: list, course_people: list, course_groups: list, lang: str) -> tuple:
    """A line per person from the first guess (0) to the advice (1) with the learner's weight of advice as a dot, the
    course's dashed where it differs; then the learner's woa per group as a bar; True when anything differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    off = _differs(people, course_people) or _differs(groups, course_groups)
    color = loss if off else pred
    parts = [_t(_guess_x(0), 12, words_["first"], 7, 600, ink2, "middle"),
             _t(_guess_x(1), 12, words_["advice"], 7, 600, ink2, "middle")]
    for i, (v, w_) in enumerate(zip(people, course_people)):
        y = _guess_y(i)
        if i in (0, 5):
            parts.append(_t(8, y + 3, words_["groups"][i // 5], 7, 700, ink2))
        parts += [_line(_guess_x(0), y, _guess_x(1), y, ink3), _line(_guess_x(0), y - 2.5, _guess_x(0), y + 2.5, ink3),
                  _line(_guess_x(1), y - 2.5, _guess_x(1), y + 2.5, ink3), _circle(_guess_x(v), y, 2.6, color)]
        if abs(v - w_) > 1e-6:
            parts.append(_circle(_guess_x(w_), y, 3.8, "none", ink2, "2 1.5", 0.8))
        parts.append(_t(272, y + 3, _shown_number(v, lang, 2), 7, 700, color))
    top = _guess_y(9) + 14
    for k, (mine, want, label) in enumerate(zip(groups, course_groups, words_["groups"])):
        y = top + k * 18
        parts.append(_t(8, y + 8, label, 7, 700, ink2))
        parts += _bar(_BAR_X, y + 1, _BAR_W, mine, want, color, lang)
    values = "; ".join(f"{label}: {_shown_number(v, lang)}" for label, v in zip(words_["groups"], groups))
    return _svg(top + 2 * 18 + 4, words_["alt_woa"].format(values=values), parts), off


def _prefix(fn) -> list:
    """fn on the first k rounds, for k from 1 to 10."""
    return [fn(MODEL[:k], HUMAN[:k], TRUTH[:k]) for k in range(1, len(TRUTH) + 1)]


def extra_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["extra"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: _prefix(_checked(fn)))
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = extra_svg(got, [float(v) for v in _prefix(extra)], lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, extra))
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def _people(fn) -> list:
    """fn on each person alone."""
    return [fn([s], [ADVICE], [f]) for s, f in zip(FIRST, FINAL)]


def _groups(fn) -> list:
    """fn on each group of five."""
    return [fn([FIRST[i] for i in g], [ADVICE] * len(g), [FINAL[i] for i in g]) for g in GROUPS]


def woa_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["woa"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [_people(_checked(fn)), _groups(_checked(fn))])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    course = [[float(v) for v in _people(woa)], [float(v) for v in _groups(woa)]]
    svg, off = woa_svg(got[0], got[1], course[0], course[1], lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, woa))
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
    """A value in a check message, the way Python shows it: `0.5`, and a list as code."""
    return check._as_python(v)


_IMPORT = "import numpy as np\n\n\n"


# exercise 1: extra
def _eg(fill: str) -> str:
    return (_IMPORT + "def extra(model, human, truth):\n    m = np.array(model)\n    h = np.array(human)\n"
            "    t = np.array(truth)\n    model_error = abs(m - t)\n    human_error = abs(h - t)\n"
            + f"    return {fill}\n")


_E_START = _eg("...")
_E = _eg("human_error.mean() / model_error.mean() - 1")
_E_DIFF = _eg("human_error.mean() - model_error.mean()")
_E_RATIO = _eg("human_error.mean() / model_error.mean()")
_E_FLIP = _eg("model_error.mean() / human_error.mean() - 1")
_E_HUMAN = _eg("1 - model_error.mean() / human_error.mean()")
_E_ROUNDS = _eg("(human_error / model_error).mean() - 1")


# exercise 2: woa
def _wg(fill: str) -> str:
    return (_IMPORT + "def woa(first, advice, final):\n    s = np.array(first)\n    a = np.array(advice)\n"
            "    f = np.array(final)\n" + f"    moved = {fill}\n" + "    return moved.mean()\n")


_W_START = _wg("...")
_W = _wg("(f - s) / (a - s)")
_W_DIST = _wg("f - s")
_W_LEFT = _wg("(a - f) / (a - s)")
_W_OWN = _wg("(f - s) / s")
_W_FINAL = _wg("f / a")
_W_ABS = _wg("abs(f - s) / abs(a - s)")

_E_VISIBLE = [([14, 48], [15, 45], [10, 60]), ([74, 16, 49], [76, 26, 39], [70, 20, 45]),
              ([12, 46, 96, 22], [5, 60, 75, 50], [10, 50, 90, 30])]
_W_VISIBLE = [([300, 600], [480, 480], [390, 480]), ([40, 80, 20, 60], [50, 50, 50, 50], [45, 50, 20, 55]),
              ([10, 30], [20, 10], [20, 25])]


def _args_text(args: str) -> dict:
    return {"en": "The check calls `{call}`, with three lists of numbers, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": "De check roept `{call}` aan, met drie lijsten met getallen, en de `def`-regel van je functie heeft "
                  f"een ander aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "extra": FunctionBox(
        name="extra",
        function="extra",
        start=_E_START,
        solution=_E,
        visible=_E_VISIBLE,
        hidden=[([12, 8], [15, 5], [10, 10]), ([11, 30], [13, 22], [10, 20]), ([50, 70, 20], [40, 72, 25], [50, 60, 30]),
                ([5, 9, 13, 30], [7, 3, 20, 31], [6, 6, 16, 28]), (list(MODEL), list(HUMAN), list(TRUTH))],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=extra_picture,
        mistakes=[
            Mistake("diff", wrong=_E_DIFF,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is how much larger the human's "
                       "average error is, in the units of the forecasts, not as a share. How many times as large is "
                       "the human's error?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zo veel groter is de gemiddelde fout van de "
                       "mens, in de eenheid van de voorspellingen, en dat is geen deel. Hoeveel keer zo groot is de "
                       "fout van de mens?"),
            Mistake("ratio", wrong=_E_RATIO,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is how many times as large the "
                       "human's error is. 1.25 times as large is 25% more: what do you still take off?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zo veel keer zo groot is de fout van de "
                       "mens. 1,25 keer zo groot is 25% meer: wat haal je er nog af?"),
            Mistake("flip", wrong=_E_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you divide the model's error by the "
                       "human's, the wrong way round. Which error goes on top?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je deelt de fout van het model door de fout "
                       "van de mens. Welke fout hoort boven de deelstreep?"),
            Mistake("human", wrong=_E_HUMAN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you compare with the human's error, so you "
                       "get how much less error the model makes, as a share of the human's. The question compares "
                       "with the model: which error do you divide by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je vergelijkt met de fout van de mens, en "
                       "zo krijg je hoeveel kleiner de fout van het model is, als deel van de fout van de mens. De "
                       "vraag vergelijkt met het model: door welke fout deel je?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with how much more error the human makes than the model, as a share: "
                            "the human's average error divided by the model's, minus 1.",
                      "nl": "Vervang de `...` door hoeveel groter de fout van de mens is dan de fout van het model, als "
                            "deel: de gemiddelde fout van de mens gedeeld door de gemiddelde fout van het model, min 1."},
            "arguments": _args_text("model, human, truth"),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Do you divide the human's average "
                            "error by the model's average error, and take off 1?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Deel je de gemiddelde fout van de mens "
                            "door de gemiddelde fout van het model, en haal je er 1 af?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the human's error is not the same multiple of the model's error in "
                             "every round. Do you divide the averages, or average the divisions?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier is de fout van de mens niet in elke ronde hetzelfde veelvoud "
                             "van de fout van het model. Deel je de gemiddelden, of neem je het gemiddelde van de "
                             "delingen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: after which round does the human look better "
                              "than the model?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: na welke ronde lijkt de mens beter dan het "
                              "model?"},
        },
    ),
    "woa": FunctionBox(
        name="woa",
        function="woa",
        start=_W_START,
        solution=_W,
        visible=_W_VISIBLE,
        hidden=[([100], [200], [125]), ([420, 300], [480, 480], [405, 480]), ([50, 10], [60, 30], [70, 10]),
                ([200, 500, 350], [300, 300, 300], [150, 450, 300])]
        + [([FIRST[i] for i in g], [ADVICE] * len(g), [FINAL[i] for i in g]) for g in GROUPS],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=woa_picture,
        mistakes=[
            Mistake("distance", wrong=_W_DIST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is how far each person moved, not "
                       "which share of the way. What do you divide by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zo ver schoof elke persoon op, en dat is "
                       "geen deel van de afstand. Waardoor deel je?"),
            Mistake("left", wrong=_W_LEFT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is the share of the way each person "
                       "did not move, from the final guess to the advice. Which share starts at the first guess?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: dat is het deel van de afstand dat elke "
                       "persoon niet opschoof, van de laatste schatting naar het advies. Welk deel begint bij de "
                       "eerste schatting?"),
            Mistake("own", wrong=_W_OWN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you divide by the first guess itself, so "
                       "you get how much the guess changed compared with its own size. Which distance should the move "
                       "be compared with?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je deelt door de eerste schatting zelf, en "
                       "zo krijg je hoeveel de schatting veranderde naast de eigen grootte. Met welke afstand moet je "
                       "het opschuiven vergelijken?"),
            Mistake("final", wrong=_W_FINAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you divide the final guess by the advice, "
                       "so someone whose first guess was already close to the advice scores high without moving. "
                       "Where does the first guess `s` come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je deelt de laatste schatting door het "
                       "advies, en zo scoort iemand met een eerste schatting dicht bij het advies al hoog zonder op te "
                       "schuiven. Waar komt de eerste schatting `s` in je antwoord?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with an array that has, for each person, the share of the way from the "
                            "first estimate to the advice that the person moved.",
                      "nl": "Vervang de `...` door een array met per persoon het deel van de afstand van de eerste "
                            "schatting naar het advies dat de persoon opschoof."},
            "arguments": _args_text("first, advice, final"),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is `moved` 0 for someone who keeps "
                            "the first guess, and 1 for someone who takes over the advice?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is `moved` 0 voor iemand met dezelfde "
                            "eerste en laatste schatting, en 1 voor wie het advies overneemt?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, someone moves away from the advice. Does your share keep its sign?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier schuift iemand weg van het advies. Houdt je deel het teken?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which label moved people further?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk label liet mensen verder opschuiven?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["extra", "woa", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("extra", _E_START, "empty", None),
    ("extra", "", "empty", None),
    ("extra", _E, "correct", None),
    ("extra", _eg("np.mean(human_error) / np.mean(model_error) - 1"), "correct", None),
    ("extra", _eg("human_error.sum() / model_error.sum() - 1"), "correct", None),
    ("extra", _eg("(human_error.mean() - model_error.mean()) / model_error.mean()"), "correct", None),
    ("extra", _E_DIFF, "wrong", "diff"),
    ("extra", _eg("np.mean(human_error) - np.mean(model_error)"), "wrong", "diff"),
    ("extra", _E_RATIO, "wrong", "ratio"),
    ("extra", _eg("human_error.sum() / model_error.sum()"), "wrong", "ratio"),
    ("extra", _E_FLIP, "wrong", "flip"),
    ("extra", _E_HUMAN, "wrong", "human"),
    ("extra", _eg("(human_error.mean() - model_error.mean()) / human_error.mean()"), "wrong", "human"),
    ("extra", _E_ROUNDS, "almost", None),
    ("extra", _eg("np.mean(human_error / model_error) - 1"), "almost", None),
    ("extra", _eg("0"), "wrong", None),
    ("extra", _eg("human_error.mean() / model_error.mean() - 1)"), "error", None),
    ("extra", _E.replace("def extra(model, human, truth):", "def extra(model, human):"), "error", "arguments"),
    ("extra", _E.replace("    return ", "    if len(model) == -1:\n        return "), "wrong", "unreached"),
    ("extra", _E.replace("return", "answer ="), "wrong", "no-return"),
    ("extra", _E.replace("    return ", "    print(human_error.mean())\n    answer = "), "wrong", "prints"),
    ("extra", _E.replace("    t = np.array(truth)\n", "    t = np.array(truth)\n    more = ...\n"), "wrong",
     "dots-left"),
    ("extra", "x = 1\n", "wrong", "no-function"),
    ("woa", _W_START, "empty", None),
    ("woa", "", "empty", None),
    ("woa", _W, "correct", None),
    ("woa", _wg("(s - f) / (s - a)"), "correct", None),
    ("woa", _wg("np.divide(f - s, a - s)"), "correct", None),
    ("woa", _wg("1 - (a - f) / (a - s)"), "correct", None),
    ("woa", _W_DIST, "wrong", "distance"),
    ("woa", _wg("-(s - f)"), "wrong", "distance"),
    ("woa", _W_LEFT, "wrong", "left"),
    ("woa", _wg("1 - (f - s) / (a - s)"), "wrong", "left"),
    ("woa", _W_OWN, "wrong", "own"),
    ("woa", _wg("f / s - 1"), "wrong", "own"),
    ("woa", _W_FINAL, "wrong", "final"),
    ("woa", _W_ABS, "almost", None),
    ("woa", _wg("abs((f - s) / (a - s))"), "almost", None),
    ("woa", _wg("a - s"), "wrong", None),
    ("woa", _wg("(f - s) / (a - s))"), "error", None),
    ("woa", _W.replace("def woa(first, advice, final):", "def woa(first, final):"), "error", "arguments"),
    ("woa", _W.replace("    return moved", "    if len(first) == -1:\n        return moved"), "wrong", "unreached"),
    ("woa", _W.replace("    return moved", "    answer = moved"), "wrong", "no-return"),
    ("woa", _W.replace("    return moved", "    print(moved)\n    answer = moved"), "wrong", "prints"),
    ("woa", _W.replace("    f = np.array(final)\n", "    f = np.array(final)\n    more = ...\n"), "wrong",
     "dots-left"),
    ("woa", "x = 1\n", "wrong", "no-function"),
]
