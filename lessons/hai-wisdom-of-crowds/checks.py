# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-wisdom-of-crowds: crowd_error gives how far the average of many guesses lies from the
truth, and beaten gives the share of the judges that are farther from the truth than that average.

Sources, read for this lesson:
- F. Galton, "Vox populi", Nature 75 (1907) 450-451, 7 March 1907, DOI 10.1038/075450a0 (the scans on galton.org and
  gwern.net): a weight-judging competition "at the annual show of the West of England Fat Stock and Poultry
  Exhibition recently held at Plymouth"; cards "for 6d. each"; "After weeding thirteen cards out of the collection, as
  being defective or illegible, there remained 787 for discussion."; "the middlemost estimate expresses the vox
  populi"; "Now the middlemost estimate is 1207 lb."; "The dressed weight proved to be 1198 lbs."; 9 lb., or 0.8 per
  cent., too high.
- K. F. Wallis, "Revisiting Francis Galton's forecasting competition", Statistical Science 29(3) (2014) 420-424,
  DOI 10.1214/14-STS468 (arXiv 1410.3989): the letter of the organizer gives "10 cwt, 2 qt and 21 lbs, that is, 1197
  pounds"; the middlemost card "is the 394th in the ranked list, which is 1208 pounds"; "So the true error in the
  middlemost estimate is 11 lb."; Galton's letter "The ballot-box" (Nature 75 (1907) 509-510) "reports the correct
  mean of all the figures as 1197 pounds"; "Indeed, using the correct value of the outcome, the mean estimate has zero
  error."
- J. Surowiecki, The Wisdom of Crowds (Doubleday, 2004): four conditions of a wise crowd, diversity of opinion,
  independence, decentralization and aggregation (as a review in the Yale Law & Policy Review and the summaries of the
  book give them; the lesson puts them in its own words).
- J. Lorenz, H. Rauhut, F. Schweitzer and D. Helbing, "How social influence can undermine the wisdom of crowd
  effect", PNAS 108(22) (2011) 9020-9025, DOI 10.1073/pnas.1008636108: "we demonstrate by experimental evidence
  (N = 144) that even mild social influence can undermine the wisdom of crowd effect in simple estimation tasks";
  social influence "substantially reduces the diversity of the group without improving its accuracy";
  "Psychologically, however, the convergence of estimates significantly boosts individuals' confidence."; the same
  paper: "the collective error slightly declines under social influence".
- A. Krogh and J. Vedelsby, "Neural network ensembles, cross validation, and active learning", Advances in Neural
  Information Processing Systems 7 (NIPS 1994, published 1995) 231-238: the generalization error of the ensemble is
  the weighted average of the errors of the networks minus the weighted average of their ambiguities, the disagreement
  among the networks; "We want the networks to disagree!"
- E. Kim, A. Garg, K. Peng and N. Garg, "Correlated errors in large language models", ICML 2025, PMLR 267
  (arXiv 2506.07962): "over 350 LLMs overall"; "on one leaderboard dataset, models agree 60% of the time when both
  models err"; "larger and more accurate models have highly correlated errors, even with distinct architectures and
  providers".
- P. Schoenegger, I. Tuminauskaite, P. S. Park, R. V. S. Bastos and P. E. Tetlock, "Wisdom of the silicon crowd: LLM
  ensemble prediction capabilities rival human crowd accuracy", Science Advances 10(45) (2024) eadp1528: "a crowd of
  twelve LLMs" on "31 binary questions" against "a crowd of 925 human forecasters from a three-month forecasting
  tournament", "not statistically different from the human crowd"; GPT-4 and Claude 2 improved "by between 17% and
  28%" when shown the median human prediction, "though this leads to less accurate predictions than simply averaging
  human and machine forecasts".
- M. Steyvers, H. Tejeda, G. Kerrigan and P. Smyth, "Bayesian modeling of human-AI complementarity", PNAS 119(11)
  (2022) e2111547119: "Even at comparable levels of performance, human participants and machine classifiers make
  different types of errors."; "Effective AI advice should not only be accurate but also be as independent as
  possible from human judgment."
- T. W. Malone, on edge.org (21 November 2012): "I'd define collective intelligence as groups of individuals acting
  collectively in ways that seem intelligent."
- A. W. Woolley, C. F. Chabris, A. Pentland, N. Hashmi and T. W. Malone, "Evidence for a collective intelligence
  factor in the performance of human groups", Science 330(6004) (2010) 686-688: 699 people in groups; the factor "is
  not strongly correlated with the average or maximum individual intelligence of group members". M. Credé and
  G. Howardson, Journal of Applied Psychology 102(10) (2017) 1483-1492: "insufficient support for the existence of a
  collective intelligence construct".
- S. E. Page, "Making the Difference: Applying a Logic of Diversity", Academy of Management Perspectives 21(4) (2007)
  6-20, from the book The Difference (Princeton University Press, 2007): "Collective error equals average error minus
  prediction diversity."

The marbles, the jar, the judges and their guesses are made up. Learner text in the pictures goes through
html.escape.
"""
import ast
import copy
import html
import math

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-wisdom-of-crowds"
LANGS = ("en", "nl")

# ======== the course's own crowd_error and beaten, and the made-up crowds =============================================

def crowd_error(guesses, truth):
    x = np.array(guesses)
    return abs(x.mean() - truth)


def beaten(guesses, truth):
    x = np.array(guesses)
    crowd = x.mean()
    farther = abs(x - truth) > abs(crowd - truth)
    return farther.mean()


# The made-up crowds of the pictures: 40 judges guess how many marbles are in a jar that holds 800. OWN is the own
# error of each judge, a whole number from -200 to 200, drawn once with
# np.random.default_rng(366).integers(-200, 201, size=40).
TRUTH = 800
OWN = [-188, -143, -115, 47, -19, -190, 192, 2, -48, 165, 54, 1, 112, 130, -83, 163, 47, -50, -87, -49,
       -118, -96, 31, 69, 87, 79, 49, 17, 31, 144, -193, 43, 27, 145, -63, -107, -188, -69, 91, -63]
SHARED = 90          # the error every judge of the second crowd shares, as if all of them heard the same wrong hint
SIZES = range(1, len(OWN) + 1)
ROW = 20             # the judges in each row of the second picture


def crowd_alone() -> list:
    """Each guess is the truth plus the judge's own error."""
    return [TRUTH + e for e in OWN]


def crowd_shared() -> list:
    """Each guess is the truth plus the shared error plus the judge's own error."""
    return [TRUTH + SHARED + e for e in OWN]


def curve(guesses: list, fn=None) -> list:
    """The crowd's error of the first k judges, for k = 1 to 40, by fn (the course's crowd_error when None)."""
    fn = fn or crowd_error
    return [fn(guesses[:k], TRUTH) for k in SIZES]


def example() -> list:
    """What the worked example prints."""
    rng = np.random.default_rng(787)
    own = rng.integers(-200, 201, size=1000)
    return [own[:5].mean(), own[:50].mean(), own.mean(), (90 + own).mean()]


def numbers() -> dict:
    """The numbers the text uses."""
    alone, shared = crowd_alone(), crowd_shared()
    at = (1, 5, 10, 20, 40)
    return {
        "judges": len(OWN),
        "alone": [float(curve(alone)[k - 1]) for k in at],
        "shared": [float(curve(shared)[k - 1]) for k in at],
        "single": float(np.mean(np.abs(OWN))),
        "beaten": [round(float(beaten(alone[:ROW], TRUTH)) * ROW), round(float(beaten(shared[:ROW], TRUTH)) * ROW)],
        "example": [float(v) for v in example()],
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
        "labels": ["40 judges, each on their own", "the same 40, all 90 too high"],
        "truth": "truth {v}",
        "average": "average {v}",
        "alt": "Two rows of 40 dots, the guesses of 40 made-up judges, on a line from 560 to 1,120, with the truth at "
               "800. In the first row, each judge only has an own error, and the average of the guesses lies at "
               "796, 4 from the truth. In the second row, every guess is also 90 too high, and the average lies at "
               "886, 86 from the truth.",
    },
    "nl": {
        "labels": ["40 beoordelaars, elk op zich", "dezelfde 40, allemaal 90 te hoog"],
        "truth": "waarheid {v}",
        "average": "gemiddelde {v}",
        "alt": "Twee rijen van 40 stippen, de schattingen van 40 verzonnen beoordelaars, op een lijn van 560 tot "
               "1.120, met de waarheid op 800. In de eerste rij heeft elke beoordelaar alleen een eigen fout, en "
               "ligt het gemiddelde van de schattingen op 796, 4 van de waarheid af. In de tweede rij is elke "
               "schatting ook nog 90 te hoog, en ligt het gemiddelde op 886, 86 van de waarheid af.",
    },
}


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


def idea_picture(lang: str) -> str:
    """Two rows of dots, the 40 guesses of each made-up crowd, with the truth and the average of the guesses
    (ink only)."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    a, b = 8.0, 322.0

    def x_of(v):
        return a + (v - _LEFT) / (_RIGHT - _LEFT) * (b - a)

    parts = []
    height = 62.0
    for k, (guesses, label) in enumerate(zip((crowd_alone(), crowd_shared()), w["labels"])):
        top = 6 + k * height
        axis = top + 32
        crowd = float(np.mean(guesses))
        parts.append(_t(a, top + 6, label, 7, 700, ink2))
        parts.append(_line(a, axis + 4, b, axis + 4, ink2, 0.8))
        xs = [x_of(g) for g in guesses]
        for x, level in zip(xs, _stacked(xs)):
            parts.append(f'<circle cx="{x:.1f}" cy="{axis + 1 - level * 4.6:.1f}" r="2.1" '
                         f'style="fill:{ink};stroke:none"/>')
        parts.append(_line(x_of(TRUTH), axis - 16, x_of(TRUTH), axis + 7, ink, 1.4))
        parts.append(_t(x_of(TRUTH), axis + 15, w["truth"].format(v=TRUTH), 7, 600, ink, "middle"))
        parts.append(_line(x_of(crowd), axis + 4, x_of(crowd), axis + 9, ink, 1.4))
        parts.append(_t(x_of(crowd), axis + 24, w["average"].format(v=_num(round(crowd), lang)), 7, 400, ink2,
                        "middle"))
    return _svg(6 + 2 * height, w["alt"], parts)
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


# ======== the pictures of the learner's own crowd_error and beaten ====================================================

YOURS_TEXT = {
    "en": {
        "crowd": {
            "title": "Your crowd_error() as the crowd grows",
            "intro": "Two made-up crowds of 40 judges guess how many marbles are in a jar that holds 800. In the "
                     "first, each judge only has an own error. In the second, every judge is also 90 too high, as "
                     "if all of them heard the same wrong hint. Each line is your `crowd_error` for the first 1, "
                     "2, 3, up to 40 judges of a crowd.",
            "none": "As soon as your `crowd_error` gives a number for each crowd, the lines appear here.",
            "right": "Right: on their own, the crowd's error drops from 188 with one judge to under 4 with 40. With "
                     "the shared error, it ends near 90: more judges do not remove what all of them share. Would "
                     "1,000 judges with the same hint get below 50?",
            "off": "Your line differs from the course's where a dashed line runs beside yours. At which crowd "
                   "sizes does your error differ, and do you take the average first?",
            "elsewhere": "For these two crowds, your `crowd_error` gives the same as the course's. The check also "
                         "tries other crowds: what does it say there?",
        },
        "beaten": {
            "title": "Your beaten() on 20 judges, in both crowds",
            "intro": "The first 20 judges of both crowds. Each dot is the guess of one judge. The band around the "
                     "truth reaches as far as the crowd's average lies from it: a judge outside the band is farther "
                     "from the truth than the crowd. The bar on the right is what your `beaten` gives.",
            "none": "As soon as your `beaten` gives a number for each crowd, the bars appear here.",
            "right": "Right: on their own, the crowd beats 18 of the 20 judges. With the shared error, the crowd's "
                     "average lies at 887, and it beats only 12 of the 20: the judges whose own error points the "
                     "other way are closer to the truth than the crowd. Which judges are inside the band there?",
            "off": "Your bar differs from the course's where a dashed bar runs beside yours. In which crowd, and "
                   "does your `farther` look at the distance from the truth?",
            "elsewhere": "For these two crowds, your `beaten` gives the same as the course's. The check also tries "
                         "other crowds: what does it say there?",
        },
        "labels": ["on their own", "all 90 too high"],
        "x": "judges in the crowd",
        "y": "crowd's error",
        "truth": "truth {v}",
        "average": "average {v}",
        "share": "your beaten: {v}",
        "alt_crowd": "your crowd_error: {values}",
        "alt_beaten": "your beaten: {values}",
    },
    "nl": {
        "crowd": {
            "title": "Je crowd_error() terwijl de menigte groeit",
            "intro": "Twee verzonnen menigtes van 40 beoordelaars schatten hoeveel knikkers er in een pot zitten "
                     "waar er 800 in passen. In de eerste heeft elke beoordelaar alleen een eigen fout. In de "
                     "tweede schat elke beoordelaar ook nog 90 te hoog, alsof iedereen dezelfde verkeerde tip "
                     "kreeg. Elke lijn is je `crowd_error` voor de eerste 1, 2, 3, tot en met 40 beoordelaars van "
                     "een menigte.",
            "none": "Zodra je `crowd_error` voor elke menigte een getal geeft, verschijnen hier de lijnen.",
            "right": "Goed: elk op zich zakt de fout van de menigte van 188 bij één beoordelaar tot onder de 4 bij "
                     "40. Met de gedeelde fout eindigt de lijn rond de 90: meer beoordelaars halen niet weg wat "
                     "iedereen deelt. Zouden 1.000 beoordelaars met dezelfde tip onder de 50 komen?",
            "off": "Je lijn wijkt af van de course waar een gestippelde lijn naast de jouwe loopt. Bij welke "
                   "groottes van de menigte wijkt je fout af, en neem je eerst het gemiddelde?",
            "elsewhere": "Voor deze twee menigtes geeft je `crowd_error` hetzelfde als de course. De check probeert "
                         "ook andere menigtes: wat zegt de check daar?",
        },
        "beaten": {
            "title": "Je beaten() op 20 beoordelaars, in beide menigtes",
            "intro": "De eerste 20 beoordelaars van beide menigtes. Elke stip is de schatting van één beoordelaar. "
                     "De band rond de waarheid reikt zo ver als het gemiddelde van de menigte ervan af ligt: een "
                     "beoordelaar buiten de band zit verder van de waarheid dan de menigte. De balk rechts is wat je "
                     "`beaten` geeft.",
            "none": "Zodra je `beaten` voor elke menigte een getal geeft, verschijnen hier de balken.",
            "right": "Goed: elk op zich verslaat de menigte 18 van de 20 beoordelaars. Met de gedeelde fout ligt "
                     "het gemiddelde van de menigte op 887, en verslaat de menigte er nog 12 van de 20: de "
                     "beoordelaars met een eigen fout naar de andere kant zitten dichter bij de waarheid dan de "
                     "menigte. Welke beoordelaars zitten daar binnen de band?",
            "off": "Je balk wijkt af van de course waar een gestippelde balk naast de jouwe loopt. In welke menigte, "
                   "en kijkt je `farther` naar de afstand tot de waarheid?",
            "elsewhere": "Voor deze twee menigtes geeft je `beaten` hetzelfde als de course. De check probeert ook "
                         "andere menigtes: wat zegt de check daar?",
        },
        "labels": ["elk op zich", "allemaal 90 te hoog"],
        "x": "beoordelaars in de menigte",
        "y": "fout van de menigte",
        "truth": "waarheid {v}",
        "average": "gemiddelde {v}",
        "share": "je beaten: {v}",
        "alt_crowd": "je crowd_error: {values}",
        "alt_beaten": "je beaten: {values}",
    },
}
_TOP = 200.0     # the largest error the first picture shows
_LEFT, _RIGHT = 560.0, 1120.0   # the guesses the second picture shows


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


def curve_svg(got: list, course: list, lang: str) -> tuple:
    """The crowd's error against the size of the crowd: a line per crowd by the learner's function, the course's line
    dashed beside it where they differ, and the name of each crowd at the end of its line; True when a line differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    off = any(_differs(a, b) for a, b in zip(got, course))
    stroke = loss if off else pred
    low = -_TOP if any(v < 0 for line in got for v in line) else 0.0
    x0, x1, top, bottom = 40.0, 252.0, 18.0, 132.0
    n = len(SIZES)

    def x_of(k):
        return x0 + (k - 1) / (n - 1) * (x1 - x0)

    def y_of(v):
        v = min(max(v, low), _TOP)
        return bottom - (v - low) / (_TOP - low) * (bottom - top)

    parts = [_t(x0 - 30, 10, words_["y"], 7, 700, ink2)]
    step = 50 if low == 0 else 100
    for v in range(int(low), int(_TOP) + 1, step):
        parts.append(_line(x0, y_of(v), x1, y_of(v), ink3, 0.6))
        parts.append(_t(x0 - 4, y_of(v) + 2.5, _num(v, lang), 7, 400, ink2, "end"))
    for k in (1, 10, 20, 30, 40):
        parts.append(_t(x_of(k), bottom + 10, str(k), 7, 400, ink2, "middle"))
    parts.append(_t((x0 + x1) / 2, bottom + 21, words_["x"], 7, 700, ink2, "middle"))

    def points(line):
        return " ".join(f"{x_of(k):.1f},{y_of(v):.1f}" for k, v in zip(SIZES, line))

    ends = []
    for mine, want, label in zip(got, course, words_["labels"]):
        if _differs(mine, want):
            parts.append(f'<polyline points="{points(want)}" style="fill:none;stroke:{ink2};stroke-width:1.2;'
                         f'stroke-dasharray:2 1.5"/>')
        parts.append(f'<polyline points="{points(mine)}" style="fill:none;stroke:{stroke};stroke-width:1.8;'
                     f'stroke-linejoin:round"/>')
        ends.append([y_of(mine[-1]) + 2.5, label])
    ends.sort()
    if len(ends) == 2 and ends[1][0] - ends[0][0] < 10:   # two names close together: move them apart
        middle = (ends[0][0] + ends[1][0]) / 2
        ends[0][0], ends[1][0] = middle - 5, middle + 5
    for y, label in ends:
        parts.append(_t(x1 + 4, y, label, 7, 600, stroke))
    values = "; ".join(f"{label}: {_num(round(line[-1], 1), lang)}" for label, line in zip(words_["labels"], got))
    return _svg(bottom + 26, words_["alt_crowd"].format(values=values), parts), off


def _stacked(xs: list) -> list:
    """For each dot, how many dots sit below it, so that dots closer than 4.6 pixels stack up instead of overlapping."""
    levels, placed = [], []
    for x in xs:
        level = 0
        while any(abs(x - px) < 4.6 and pl == level for px, pl in placed):
            level += 1
        placed.append((x, level))
        levels.append(level)
    return levels


def rows_svg(got: list, course: list, crowds: list, lang: str) -> tuple:
    """A row per crowd: the guesses of 20 judges as dots on a line, the truth, the band as wide as the crowd's
    distance from the truth and the crowd's average; on the right the learner's share as a bar, and the course's
    dashed beside it where they differ; True when a share differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    off = _differs(got, course)
    fill = loss if off else pred
    a, b, bar_x, bar_w = 8.0, 246.0, 258.0, 66.0

    def x_of(v):
        v = min(max(v, _LEFT), _RIGHT)
        return a + (v - _LEFT) / (_RIGHT - _LEFT) * (b - a)

    parts = []
    height = 64.0
    for k, (mine, want, guesses, label) in enumerate(zip(got, course, crowds, words_["labels"])):
        top = 6 + k * height
        axis = top + 34
        crowd = float(np.mean(guesses))
        distance = abs(crowd - TRUTH)
        parts.append(_t(a, top + 6, label, 7, 700, ink2))
        parts.append(_rect(x_of(TRUTH - distance), axis - 13, x_of(TRUTH + distance) - x_of(TRUTH - distance), 17,
                           "var(--ea-inset)", "none", rx=1))
        parts.append(_line(a, axis + 4, b, axis + 4, ink3, 0.8))
        xs = [x_of(g) for g in guesses]
        for x, level in zip(xs, _stacked(xs)):
            parts.append(f'<circle cx="{x:.1f}" cy="{axis + 1 - level * 4.6:.1f}" r="2.1" '
                         f'style="fill:{ink2};stroke:none"/>')
        parts.append(_line(x_of(TRUTH), axis - 15, x_of(TRUTH), axis + 7, ink, 1.4))
        parts.append(_t(x_of(TRUTH), axis + 15, words_["truth"].format(v=TRUTH), 7, 600, ink, "middle"))
        parts.append(_line(x_of(crowd), axis + 4, x_of(crowd), axis + 9, ink, 1.4))
        parts.append(_t(x_of(crowd), axis + 24, words_["average"].format(v=_num(round(crowd), lang)), 7, 400, ink2,
                        "middle"))
        parts.append(_rect(bar_x, axis - 8, bar_w, 9, "var(--ea-inset)", ink3, rx=1))
        parts.append(_rect(bar_x, axis - 8, bar_w * min(max(mine, 0.0), 1.0), 9, fill, "none", rx=1))
        if abs(mine - want) > 1e-6:
            parts.append(_rect(bar_x, axis - 8, bar_w * want, 9, "none", ink2, "2 1.5", rx=1))
        parts.append(_t(bar_x + bar_w, axis + 12, _num(round(mine, 3), lang), 8, 700, fill, "end"))
    values = "; ".join(f"{label}: {_num(round(v, 3), lang)}" for label, v in zip(words_["labels"], got))
    return _svg(6 + len(got) * height, words_["alt_beaten"].format(values=values), parts), off


def crowd_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["crowd"]
    fn = _fn(seen)
    crowds = (crowd_alone(), crowd_shared())
    got = _STOPPED if fn is None else _call(lambda: [curve(c, _checked(fn)) for c in crowds])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = curve_svg(got, [[float(v) for v in curve(c)] for c in crowds], lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, crowd_error))
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def beaten_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["beaten"]
    fn = _fn(seen)
    crowds = (crowd_alone()[:ROW], crowd_shared()[:ROW])
    got = _STOPPED if fn is None else _call(lambda: [_checked(fn)(list(c), TRUTH) for c in crowds])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = rows_svg(got, [float(beaten(c, TRUTH)) for c in crowds], crowds, lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, beaten))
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
    """A value in a check message, the way Python shows it: `10.0`, and a list as code."""
    return check._as_python(v)


_IMPORT = "import numpy as np\n\n\n"


# exercise 1: crowd_error
def _cg(fill: str) -> str:
    return _IMPORT + "def crowd_error(guesses, truth):\n    x = np.array(guesses)\n" + f"    return {fill}\n"


_C_START = _cg("...")
_C = _cg("abs(x.mean() - truth)")
_C_AVERAGE = _cg("abs(x - truth).mean()")
_C_MEDIAN = _cg("abs(np.median(x) - truth)")
_C_FIRST = _cg("abs(x[0] - truth)")
_C_SQUARED = _cg("(x.mean() - truth) ** 2")
_C_SIGNED = _cg("x.mean() - truth")


# exercise 2: beaten
def _bg(fill: str) -> str:
    return (_IMPORT + "def beaten(guesses, truth):\n    x = np.array(guesses)\n    crowd = x.mean()\n"
            + f"    farther = {fill}\n" + "    return farther.mean()\n")


_B_START = _bg("...")
_B = _bg("abs(x - truth) > abs(crowd - truth)")
_B_CLOSER = _bg("abs(x - truth) < abs(crowd - truth)")
_B_SIGN = _bg("x - truth > crowd - truth")
_B_TO_CROWD = _bg("abs(x - crowd) > abs(crowd - truth)")
_B_GUESS = _bg("abs(x - truth) > crowd")
_B_TIES = _bg("abs(x - truth) >= abs(crowd - truth)")

_VISIBLE = [([900, 700, 860, 780], 800), ([950, 820, 870, 890, 970], 800), ([12, 3, 7, 10], 6)]

EXERCISES = {
    "crowd": FunctionBox(
        name="crowd",
        function="crowd_error",
        start=_C_START,
        solution=_C,
        visible=_VISIBLE,
        hidden=[([700, 750, 790], 800), ([5], 3), ([5], 8), ([6, 6, 6], 6), ([1.5, 2.5, 4.0], 2), ([-10, 30], 0),
                ([1207, 1150, 1260, 1180], 1198), (list(range(600, 1001, 25)), 790)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=crowd_picture,
        mistakes=[
            Mistake("average", wrong=_C_AVERAGE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is how far a single judge lies "
                       "from the truth, on average. The exercise asks for the error of the crowd's guess. Which do "
                       "you take first: the average of the guesses, or the distance from the truth?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zo ver ligt één beoordelaar gemiddeld "
                       "van de waarheid af. De oefening vraagt om de fout van de schatting van de menigte. Wat neem "
                       "je eerst: het gemiddelde van de schattingen, of de afstand tot de waarheid?"),
            Mistake("median", wrong=_C_MEDIAN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you take the middlemost guess, the "
                       "median, as Galton did. The exercise asks for the average. Which method of an array gives "
                       "the average?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je neemt de middelste schatting, de "
                       "mediaan, zoals Galton deed. De oefening vraagt om het gemiddelde. Welke methode van een "
                       "array geeft het gemiddelde?"),
            Mistake("first", wrong=_C_FIRST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is the error of the first judge "
                       "alone. Where do the other judges come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: dat is de fout van alleen de eerste "
                       "beoordelaar. Waar komen de andere beoordelaars in je antwoord?"),
            Mistake("squared", wrong=_C_SQUARED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you square the distance, so it no "
                       "longer counts in marbles. Which function drops the sign without squaring?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je kwadrateert de afstand, dus is de "
                       "afstand niet meer in knikkers. Welke functie laat het teken weg zonder te kwadrateren?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with how far the crowd's guess, the average of `x`, lies from "
                            "`truth`.",
                      "nl": "Vervang de `...` door hoe ver de schatting van de menigte, het gemiddelde van `x`, van "
                            "`truth` af ligt."},
            "arguments": {"en": "The check calls `{call}`, with a list of guesses and the truth, and the `def` line "
                                "of your function has a different number of names between its parentheses. Can you "
                                "keep `(guesses, truth)`?",
                          "nl": "De check roept `{call}` aan, met een lijst schattingen en de waarheid, en de "
                                "`def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je "
                                "`(guesses, truth)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Do you take the average of the "
                            "guesses first, and then how far it lies from the truth?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neem je eerst het gemiddelde van de "
                            "schattingen, en dan hoe ver dat van de waarheid af ligt?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the crowd guesses too low. Can an error, a distance, be "
                             "negative?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier ligt het gemiddelde van de menigte onder de waarheid. Kan een "
                             "fout, een afstand, negatief zijn?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een "
                                "`return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: what happens to the error of each crowd as "
                              "it grows?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wat gebeurt er met de fout van elke "
                              "menigte als de menigte groeit?"},
        },
    ),
    "beaten": FunctionBox(
        name="beaten",
        function="beaten",
        start=_B_START,
        solution=_B,
        visible=_VISIBLE,
        hidden=[([5, 7, 9], 6), ([800, 750, 850], 800), ([5], 3), ([700, 750, 790, 900], 800),
                ([1207, 1150, 1260, 1180], 1198), ([-10, 30, 4], 0), (list(range(600, 1001, 25)), 790)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=beaten_picture,
        mistakes=[
            Mistake("closer", wrong=_B_CLOSER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is the share of the judges who are "
                       "closer to the truth than the crowd. Which way should the comparison point?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: dat is het deel van de beoordelaars dat "
                       "dichter bij de waarheid zit dan de menigte. Welke kant moet de vergelijking op wijzen?"),
            Mistake("sign", wrong=_B_SIGN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: without `abs`, a judge who guesses far "
                       "too low never counts as farther away. How far is a guess of 700 from a truth of 800?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zonder `abs` telt een beoordelaar ver onder "
                       "de waarheid nooit als verder weg. Hoe ver ligt een schatting van 700 van een waarheid van "
                       "800?"),
            Mistake("to-crowd", wrong=_B_TO_CROWD,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you measure how far each judge is from "
                       "the crowd. Farther from what should each judge be?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je meet hoe ver elke beoordelaar van de "
                       "menigte af zit. Verder weg van wat moet elke beoordelaar zijn?"),
            Mistake("guess", wrong=_B_GUESS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you compare each judge's distance with "
                       "the crowd's guess itself, not with how far that guess lies from the truth. What is the "
                       "crowd's distance from `truth`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je vergelijkt de afstand van elke "
                       "beoordelaar met de schatting van de menigte zelf, niet met de afstand tussen de schatting van "
                       "de menigte en de waarheid. Wat is de afstand van de menigte tot `truth`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a comparison that is `True` for each judge who is farther from "
                            "`truth` than `crowd` is.",
                      "nl": "Vervang de `...` door een vergelijking: `True` voor elke beoordelaar verder van "
                            "`truth` dan `crowd`."},
            "arguments": {"en": "The check calls `{call}`, with a list of guesses and the truth, and the `def` line "
                                "of your function has a different number of names between its parentheses. Can you "
                                "keep `(guesses, truth)`?",
                          "nl": "De check roept `{call}` aan, met een lijst schattingen en de waarheid, en de "
                                "`def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je "
                                "`(guesses, truth)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is `farther` `True` exactly for "
                            "the judges whose distance from the truth is larger than the crowd's?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is `farther` precies `True` voor de "
                            "beoordelaars van wie de afstand tot de waarheid groter is dan de afstand van de menigte?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, a judge is exactly as far from the truth as the crowd. Does the "
                             "crowd beat a judge who is just as good?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier zit een beoordelaar precies even ver van de waarheid als "
                             "de menigte. Verslaat de menigte een beoordelaar met dezelfde afstand?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een "
                                "`return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many judges does each crowd beat?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel beoordelaars verslaat elke "
                              "menigte?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["crowd", "beaten", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("crowd", _C_START, "empty", None),
    ("crowd", "", "empty", None),
    ("crowd", _C, "correct", None),
    ("crowd", _cg("abs(np.mean(x) - truth)"), "correct", None),
    ("crowd", _cg("abs(truth - x.mean())"), "correct", None),
    ("crowd", _cg("abs(sum(guesses) / len(guesses) - truth)"), "correct", None),
    ("crowd", _C_AVERAGE, "wrong", "average"),
    ("crowd", _cg("np.mean(abs(x - truth))"), "wrong", "average"),
    ("crowd", _C_MEDIAN, "wrong", "median"),
    ("crowd", _C_FIRST, "wrong", "first"),
    ("crowd", _C_SQUARED, "wrong", "squared"),
    ("crowd", _C_SIGNED, "almost", None),
    ("crowd", _cg("np.mean(x) - truth"), "almost", None),
    ("crowd", _cg("0"), "wrong", None),
    ("crowd", _cg("abs(x.mean() - truth))"), "error", None),
    ("crowd", _C.replace("def crowd_error(guesses, truth):", "def crowd_error(guesses):"), "error", "arguments"),
    ("crowd", _C.replace("    return ", "    if truth == -1:\n        return "), "wrong", "unreached"),
    ("crowd", _C.replace("return", "answer ="), "wrong", "no-return"),
    ("crowd", _C.replace("    return ", "    print(abs(x.mean() - truth))\n    answer = "), "wrong", "prints"),
    ("crowd", _C.replace("    x = np.array(guesses)\n", "    x = np.array(guesses)\n    extra = ...\n"),
     "wrong", "dots-left"),
    ("crowd", "x = 1\n", "wrong", "no-function"),
    ("beaten", _B_START, "empty", None),
    ("beaten", "", "empty", None),
    ("beaten", _B, "correct", None),
    ("beaten", _bg("abs(crowd - truth) < abs(x - truth)"), "correct", None),
    ("beaten", _bg("abs(truth - x) > abs(truth - crowd)"), "correct", None),
    ("beaten", _B_CLOSER, "wrong", "closer"),
    ("beaten", _bg("abs(crowd - truth) > abs(x - truth)"), "wrong", "closer"),
    ("beaten", _B_SIGN, "wrong", "sign"),
    ("beaten", _bg("x > crowd"), "wrong", "sign"),
    ("beaten", _B_TO_CROWD, "wrong", "to-crowd"),
    ("beaten", _B_GUESS, "wrong", "guess"),
    ("beaten", _B_TIES, "almost", None),
    ("beaten", _bg("abs(crowd - truth) <= abs(x - truth)"), "almost", None),
    ("beaten", _bg("x == x"), "wrong", None),
    ("beaten", _bg("abs(x - truth) > abs(crowd - truth))"), "error", None),
    ("beaten", _B.replace("def beaten(guesses, truth):", "def beaten(guesses):"), "error", "arguments"),
    ("beaten", _B.replace("    return farther.mean()\n", "    if truth == -1:\n        return farther.mean()\n"),
     "wrong", "unreached"),
    ("beaten", _B.replace("    return farther.mean()\n", "    answer = farther.mean()\n"), "wrong", "no-return"),
    ("beaten", _B.replace("    return farther.mean()\n", "    print(farther.mean())\n"), "wrong", "prints"),
    ("beaten", _B.replace("    crowd = x.mean()\n", "    crowd = x.mean()\n    extra = ...\n"), "wrong", "dots-left"),
    ("beaten", "x = 1\n", "wrong", "no-function"),
]
