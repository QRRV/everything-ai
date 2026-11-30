# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson cog-heuristics-biases: the course's own `share_fallacy` and `share_right`, the exercises with
their known mistakes, the idea picture of the conjunction rule and of an anchor, and the pictures of the judgments the
learner's function counts as the conjunction fallacy and of the learner's shares right beside what was said.

Sources, read on 30 November 2026. Amos Tversky and Daniel Kahneman, "Judgment under Uncertainty: Heuristics and
Biases", Science, Vol. 185 (27 September 1974), pp. 1124-1131: "This article shows that people rely on a limited
number of heuristic principles"; "In general, these heuristics are quite useful, but sometimes they lead to severe and
systematic errors."; "There are situations in which people assess the frequency of a class or the probability of an
event by the ease with which instances or occurrences can be brought to mind."; "This judgmental heuristic is called
availability."; "Is it more likely that the word starts with r or that r is the third letter?"; "Because it is much
easier to search for words by their first letter than by their third letter, most people judge words that begin with a
given consonant to be more numerous"; in the anchoring experiment, "a number between 0 and 100 was determined by
spinning a wheel of fortune", and "the median estimates of the percentage of African countries in the United Nations
were 25 and 45 for groups that received 10 and 65, respectively, as starting points."; "Payoffs for accuracy did not
reduce the anchoring effect."; "Two groups of high school students estimated, within 5 seconds, a numerical expression
that was written on the blackboard." (8x7x6x5x4x3x2x1 against 1x2x3x4x5x6x7x8); "The median estimate for the ascending
sequence was 512, while the median estimate for the descending sequence was 2,250. The correct answer is 40,320.";
with 98 percent intervals, the true values fell outside "for about 30 percent of the problems"; "Experienced
researchers are also prone to the same biases".
Amos Tversky and Daniel Kahneman, "Extensional versus intuitive reasoning: The conjunction fallacy in probability
judgment", Psychological Review, Vol. 90, No. 4 (October 1983), from p. 293: "Linda is 31 years old, single, outspoken
and very bright."; a philosophy major, concerned as a student with discrimination and social justice, at
anti-nuclear demonstrations; "Linda is a bank teller. (T)" and "Linda is a bank teller and is active in the feminist
movement. (T&F)"; "A conjunction cannot be more probable than one of its constituents."; "we presented the
description of Linda to a group of 142 undergraduates at UBC"; "Overall, 85% of respondents indicated that T&F was
more probable than T"; "The violation of the conjunction rule in a direct comparison of B to A&B is called the
conjunction fallacy."; "The description of Linda was constructed to be representative of an active feminist (F)".
Amos Tversky and Daniel Kahneman, "The Framing of Decisions and the Psychology of Choice", Science, New Series, Vol.
211, No. 4481 (Jan. 30, 1981), pp. 453-458: an "unusual Asian disease, which is expected to kill 600 people"; Problem 1
[N = 152]: "If Program A is adopted, 200 people will be saved. [72 percent]", Program B with a 1/3 probability that 600
people will be saved [28 percent]; Problem 2 [N = 155]: "If Program C is adopted 400 people will die. [22 percent]",
Program D with a 1/3 probability that nobody will die [78 percent]; "However, it is easy to see that the two problems
are effectively identical."
Sarah Lichtenstein, Baruch Fischhoff and L. D. Phillips, "Calibration of probabilities: The state of the art",
Oregon Research Institute (August 1976), DTIC ADA033248: "across all the many occasions that you assign a probability
of .8, in the long run 80% of them should turn out to be true."; "If, instead, only 70% are true," ... "you are
overconfident."; "Overconfidence is found in most tasks; that is, people tend to overestimate how much they know.";
"For example, 20 to 50% of the true values lie outside the .01 and .99 fractiles, instead of the prescribed 2%.";
"Weather forecasters, who typically have had several years of experience in assessing probabilities, are quite well
calibrated."
Marcel Binz and Eric Schulz, "Using cognitive psychology to understand GPT-3", arXiv:2206.14576 (21 June 2022), Max
Planck Institute for Biological Cybernetics: "GPT-3, just like people, chose the second option, thereby falling for the
conjunction fallacy."; "Unlike people, GPT-3 did not fall for the base-rate fallacy"; "these vignettes or similar
texts might have been part of its training set."; "small perturbations to vignette-based tasks can lead GPT-3 vastly
astray".
The judgments and the quiz answers of the pictures and the checks are made up for this lesson, in the pattern these
studies found. Every value a learner's code gives back is shown through html.escape."""
import ast
import html
import math
from numbers import Real

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-heuristics-biases"
LANGS = ("en", "nl")
# ======== the course's own functions ======================================================================================

# The judgments of the picture of share_fallacy: twenty made-up people each give the probability that Linda is a bank
# teller, and the probability that Linda is a bank teller and active in the feminist movement, in the pattern of
# Tversky and Kahneman: 17 of the 20 call the second one more likely, one gives both the same, and two get it right.
P_TELLER = [0.05, 0.1, 0.1, 0.2, 0.05, 0.15, 0.1, 0.3, 0.05, 0.2, 0.1, 0.25, 0.15, 0.05, 0.1, 0.4, 0.2, 0.1, 0.3, 0.15]
P_BOTH = [0.3, 0.4, 0.25, 0.5, 0.2, 0.35, 0.6, 0.45, 0.1, 0.3, 0.1, 0.5, 0.4, 0.25, 0.05, 0.6, 0.1, 0.3, 0.55, 0.45]

# The answers of the picture of share_right: one made-up person answers 60 quiz questions and says each time how sure they
# are, 50 to 100 percent, ten times each; at each level, RIGHT says how many of the ten were right. Surer than right at
# every level above 50 percent, as in the studies of overconfidence.
LEVELS = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
RIGHT = [5, 5, 6, 6, 7, 7]


def _quiz() -> tuple:
    """The 60 answers: the levels in turn, and at each level the first RIGHT ones right."""
    confidences, correct, seen = [], [], [0] * len(LEVELS)
    for k in range(10 * len(LEVELS)):
        j = (k * 5) % len(LEVELS)
        confidences.append(LEVELS[j])
        correct.append(seen[j] < RIGHT[j])
        seen[j] = seen[j] + 1
    return confidences, correct


CONFIDENCES, CORRECT = _quiz()


def share_fallacy(p_teller, p_both):
    """The share of people who call 'bank teller and feminist' more likely than 'bank teller'."""
    count = 0
    for i in range(len(p_teller)):
        if p_both[i] > p_teller[i]:
            count = count + 1
    return count / len(p_teller)


def share_right(confidences, correct, level):
    """How often the answers given with this confidence were right: P(right | said level)."""
    said = 0
    right = 0
    for i in range(len(confidences)):
        if confidences[i] == level:
            said = said + 1
            if correct[i]:
                right = right + 1
    return right / said


def numbers() -> dict:
    """The numbers the texts of the lesson name."""
    return {
        # the worked example: 40 bank tellers among 1000 people like Linda, 10 of them active feminists
        "p_teller": 40 / 1000, "p_f_given_t": 10 / 40, "p_both": 40 / 1000 * (10 / 40),
        # Tversky and Kahneman: the true product against the two median guesses
        "product": math.prod(range(1, 9)), "up_share": 512 / 40320, "down_share": 2250 / 40320,
        # the Asian disease: 200 of 600 saved is 400 of 600 dead
        "saved": 200, "dead": 600 - 200,
        # the exercises and the pictures
        "share_4": share_fallacy([0.1, 0.2, 0.3, 0.4], [0.3, 0.2, 0.1, 0.5]),
        "share_5": share_fallacy([0.05, 0.1, 0.2, 0.15, 0.3], [0.2, 0.3, 0.35, 0.3, 0.2]),
        "share_20": share_fallacy(P_TELLER, P_BOTH),
        "rate_8": share_right([0.8, 0.8, 0.5, 0.8, 0.8], [True, False, False, True, False], 0.8),
        "rate_9": share_right([0.9, 0.6, 0.9, 0.9, 0.9], [True, True, False, True, True], 0.9),
        "rates": [share_right(CONFIDENCES, CORRECT, x) for x in LEVELS],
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


# the idea picture: the bank tellers among which the feminist bank tellers sit, beside the two guesses of a product
IDEA_TEXT = {
    "en": {
        "left": "One group inside another",
        "outer": "bank tellers like Linda: 40",
        "inner": "of whom feminists: 10",
        "rule": "so P(T and F) ≤ P(T)",
        "right": "Guessed within 5 seconds",
        "rows": [("8×7×6×5×4×3×2×1", "2,250"), ("1×2×3×4×5×6×7×8", "512"), ("the true product", "40,320")],
        "low": "both medians far below the truth",
        "alt": "Left: among 1000 people like Linda, a box of 40 bank tellers with inside it a smaller box of the 10 "
               "bank tellers who are also feminists, so the probability of teller and feminist can never be higher "
               "than that of teller. Right: three bars. High school students guessed 8×7×6×5×4×3×2×1 at 2,250 and "
               "1×2×3×4×5×6×7×8 at 512 (medians); the true product is 40,320, so both bars are tiny beside the "
               "third.",
    },
    "nl": {
        "left": "De ene groep binnen de andere",
        "outer": "bankmedewerkers zoals Linda: 40",
        "inner": "waarvan feminist: 10",
        "rule": "dus P(T en F) ≤ P(T)",
        "right": "Geschat binnen 5 seconden",
        "rows": [("8×7×6×5×4×3×2×1", "2.250"), ("1×2×3×4×5×6×7×8", "512"), ("het echte product", "40.320")],
        "low": "beide medianen ver onder de echte waarde",
        "alt": "Links: onder 1000 mensen zoals Linda een vak met 40 bankmedewerkers, met daarin een kleiner vak met de "
               "10 bankmedewerkers die ook feminist zijn; de kans op bankmedewerker en feminist kan dus nooit hoger "
               "zijn dan de kans op bankmedewerker. Rechts: drie staven. Scholieren schatten 8×7×6×5×4×3×2×1 op "
               "2.250 en 1×2×3×4×5×6×7×8 op 512 (medianen); het echte product is 40.320, en de eerste twee staven "
               "zijn naast de derde dus piepklein.",
    },
}
# the right panel: bars from _BX0, the true product _BW wide
_BX0, _BW = 186.0, 136.0
_TRUTH = 40320


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    parts = [_t(4, 12, w["left"], 8.5, 600, ink2)]
    # left: the 40 bank tellers, and inside them the 10 who are also feminists
    parts.append(_rect(6, 22, 160, 104, "none", ink2))
    parts.append(_t(12, 36, w["outer"], 7.5, 600, ink))
    parts.append(_rect(54, 52, 100, 62, "none", ink))
    parts.append(_t(62, 68, w["inner"], 7.5, 600, ink))
    parts.append(_t(86, 142, w["rule"], 8, 600, ink, "middle"))
    # right: the two median guesses against the true product
    parts.append(_t(_BX0, 12, w["right"], 8.5, 600, ink2))
    for k, (label, value) in enumerate(w["rows"]):
        y = 34 + 34 * k
        number = int(value.replace(",", "").replace(".", ""))
        parts.append(_t(_BX0, y, label, 7.5, 400 if k < 2 else 600, ink))
        parts.append(_t(_BX0 + _BW, y, value, 7.5, 600, ink, "end"))
        parts.append(_rect(_BX0, y + 5, max(1.5, _BW * number / _TRUTH), 9, ink2 if k < 2 else ink, rx=1.5))
    parts.append(_t(_BX0 + _BW / 2, 142, w["low"], 7, 400, ink2, "middle"))
    return _svg(150, w["alt"], parts)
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


# ======== the learner's own work ==========================================================================================

YOURS_TEXT = {
    "en": {
        "fallacy": {
            "title": "Your share_fallacy() over twenty judgments",
            "intro": "Each point is one made-up person: the probability that Linda is a bank teller (T) to the right, and that Linda is a bank teller and active in the feminist movement (T and F) up. In the shaded area, T and F is higher than T. A purple point is one that your `share_fallacy` counts, called for that person alone; the number is your `share_fallacy` over all twenty.",
            "none": "Your `share_fallacy` does not give back a number for each person yet. The picture appears when it does.",
            "right": "Right: 17 of the 20 made-up people, 0.85, put T and F above T, as 85% of the 142 students of Tversky and Kahneman did. The point on the dashed line gives both the same: possible, if every bank teller like Linda is a feminist. Is a point below the line a sharper judge, or only a cautious one?",
            "off": "A purple point outside the shaded area, or an open point inside it, differs from the course. Does your test count a person exactly when `p_both[i]` is higher than `p_teller[i]`?",
        },
        "rate": {
            "title": "Your share_right() beside what was said",
            "intro": "One made-up person answers 60 quiz questions and says each time how sure they are: 50 to 100 percent, ten times each. Each point is your `share_right` at one level: the share of right answers among the answers given with that confidence. On the dashed line, what is said and what is right are the same.",
            "none": "Your `share_right` does not give back a number for each of the six levels yet. The picture appears when it does.",
            "right": "Right: at 100 percent sure, 7 of the 10 answers were right, and the purple gap grows the surer this person is. Weather forecasters land close to the dashed line. Which of their habits could help here?",
            "off": "A purple point differs from the course, and the open circles show what the course gives. Does your `share_right` divide the right answers by the answers given with this confidence?",
        },
        "t_axis": "P(T) →",
        "tf_axis": "↑ P(T and F)",
        "shaded": "T and F above T",
        "share": "your share_fallacy",
        "students": "142 students (1983): 0.85",
        "legend_fallacy": ["counted", "not counted", "T and F equal to T"],
        "said_axis": "how sure, as said →",
        "right_axis": "↑ share right",
        "legend_rate": ["your share_right", "said = right", "surer than right", "the course"],
        "alt_fallacy": "Twenty made-up judgments of P(T) and P(T and F) for Linda; 17 lie in the area where T and F is "
                       "higher than T. Your share_fallacy counts {counted} of them and gives {share} over all twenty.",
        "alt_rate": "Your share_right for the levels 50 to 100 percent: {rates}; what was said would put each point on "
                    "the diagonal.",
    },
    "nl": {
        "fallacy": {
            "title": "Jouw share_fallacy() over twintig oordelen",
            "intro": "Elk punt is één verzonnen persoon: de kans dat Linda bankmedewerker is (T) naar rechts, en de kans dat Linda bankmedewerker is en actief in de feministische beweging (T en F) omhoog. In het gekleurde vlak is T en F hoger dan T. Een paars punt telt je `share_fallacy` mee, aangeroepen voor alleen deze persoon; het getal is je `share_fallacy` over alle twintig.",
            "none": "Je `share_fallacy` geeft nog geen getal terug voor elke persoon. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: 17 van de 20 verzonnen personen, 0,85, zetten T en F boven T, net als 85% van de 142 studenten van Tversky en Kahneman. Het punt op de stippellijn geeft beide dezelfde kans: kan, als elke bankmedewerker zoals Linda feminist is. Oordeelt een punt onder de lijn scherper, of alleen voorzichtiger?",
            "off": "Een paars punt buiten het gekleurde vlak, of een open punt erin, verschilt van de course. Telt je toets iemand precies dan mee als `p_both[i]` hoger is dan `p_teller[i]`?",
        },
        "rate": {
            "title": "Jouw share_right() naast wat gezegd werd",
            "intro": "Eén verzonnen persoon beantwoordt 60 quizvragen en zegt elke keer hoe zeker het antwoord is: 50 tot 100 procent, tien keer elk. Elk punt is je `share_right` bij één niveau: het deel goede antwoorden onder de antwoorden met deze zekerheid. Op de stippellijn zijn wat gezegd wordt en wat goed is gelijk.",
            "none": "Je `share_right` geeft nog geen getal terug voor elk van de zes niveaus. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: bij 100 procent zeker waren 7 van de 10 antwoorden goed, en het paarse gat groeit naarmate deze persoon zekerder is. Weersvoorspellers komen dicht bij de stippellijn uit. Welke gewoonte van weersvoorspellers kan hier helpen?",
            "off": "Een paars punt verschilt van de course, en de open cirkels laten zien wat de course geeft. Deelt je `share_right` de goede antwoorden door de antwoorden met deze zekerheid?",
        },
        "t_axis": "P(T) →",
        "tf_axis": "↑ P(T en F)",
        "shaded": "T en F boven T",
        "share": "jouw share_fallacy",
        "students": "142 studenten (1983): 0,85",
        "legend_fallacy": ["meegeteld", "niet meegeteld", "T en F gelijk aan T"],
        "said_axis": "hoe zeker, gezegd →",
        "right_axis": "↑ deel goed",
        "legend_rate": ["jouw share_right", "gezegd = goed", "zekerder dan goed", "de course"],
        "alt_fallacy": "Twintig verzonnen oordelen over P(T) en P(T en F) voor Linda; 17 liggen in het vlak waar T en F "
                       "hoger is dan T. Je share_fallacy telt er {counted} mee en geeft {share} over alle twintig.",
        "alt_rate": "Je share_right voor de niveaus 50 tot 100 procent: {rates}; wat gezegd werd, zou elk punt op de "
                    "diagonaal zetten.",
    },
}


def _real(x) -> bool:
    """A number, int or float or a numpy number, and not a bool."""
    return isinstance(x, Real) and not isinstance(x, bool) and math.isfinite(float(x))


def _number(got) -> float:
    if not _real(got):
        raise TypeError("not a number")
    return float(got)


def _short(x: float, lang: str) -> str:
    """0.85, 0.5 and 1, with a decimal comma in Dutch."""
    text_ = f"{x:.2f}".rstrip("0").rstrip(".") if abs(x) < 1e6 else f"{x:.3g}"
    return text_.replace(".", ",") if lang == "nl" else text_


# the chart of judgments: 0 to 0.6 along both axes
_FX0, _FX1, _FY0, _FY1, _FMAX = 40.0, 190.0, 178.0, 28.0, 0.6


def _fx(p: float) -> float:
    return _FX0 + (_FX1 - _FX0) * p / _FMAX


def _fy(p: float) -> float:
    return _FY0 - (_FY0 - _FY1) * p / _FMAX


def fallacy_svg(flags: list, share: float, words: dict, lang: str) -> tuple:
    """The twenty judgments, the ones the learner counts in purple; True as second value when it differs."""
    want = [b > t for t, b in zip(P_TELLER, P_BOTH)]
    off = flags != want or abs(share - share_fallacy(P_TELLER, P_BOTH)) > 1e-9
    ink2, axis = "var(--ea-ink-2)", "var(--ea-axis)"
    parts = [f'<polygon points="{_fx(0):.1f},{_fy(0):.1f} {_fx(_FMAX):.1f},{_fy(_FMAX):.1f} {_fx(0):.1f},'
             f'{_fy(_FMAX):.1f}" style="fill:var(--ea-loss-wash)"/>']
    parts += [_line(_FX0, _FY0, _FX1, _FY0, axis), _line(_FX0, _FY0, _FX0, _FY1, axis)]
    parts.append(_line(_fx(0), _fy(0), _fx(_FMAX), _fy(_FMAX), ink2, 1.2, "4 3"))
    for p in (0, 0.2, 0.4, 0.6):
        parts.append(_t(_FX0 - 4, _fy(p) + 3, _short(p, lang), 7, 400, ink2, "end"))
        parts.append(_t(_fx(p), _FY0 + 10, _short(p, lang), 7, 400, ink2, "middle"))
    parts.append(_t(_FX1, _FY0 + 21, words["t_axis"], 7.5, 600, ink2, "end"))
    parts.append(_t(_FX0, 16, words["tf_axis"], 7.5, 600, ink2))
    parts.append(_t(_FX0 + 6, _FY1 + 12, words["shaded"], 7, 600, "var(--ea-loss-text)"))
    for t, b, counted in zip(P_TELLER, P_BOTH, flags):
        style = "fill:var(--ea-loss)" if counted else "fill:none;stroke:var(--ea-data);stroke-width:1.2"
        parts.append(f'<circle cx="{_fx(t):.1f}" cy="{_fy(b):.1f}" r="3.2" style="{style}"/>')
    # right: the learner's share over all twenty, beside the students of 1983, and the legend
    x = 206.0
    parts.append(_t(x, 40, words["share"], 7.5, 400, ink2))
    parts.append(_t(x, 60, _short(share, lang), 16, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)"))
    parts.append(_t(x, 76, words["students"], 7, 400, ink2))
    marks = [f'<circle cx="{x + 4:.1f}" cy="{{y}}" r="3.2" style="fill:var(--ea-loss)"/>',
             f'<circle cx="{x + 4:.1f}" cy="{{y}}" r="3.2" style="fill:none;stroke:var(--ea-data);stroke-width:1.2"/>']
    for k, label in enumerate(words["legend_fallacy"]):
        y = 104 + 16 * k
        if k < 2:
            parts.append(marks[k].replace("{y}", f"{y - 3:.1f}"))
        else:
            parts.append(_line(x, y - 3, x + 10, y - 3, ink2, 1.2, "4 3"))
        parts.append(_t(x + 14, y, label, 7.5, 400, ink2))
    alt = words["alt_fallacy"].format(counted=sum(1 for f in flags if f), share=_short(share, lang))
    return _svg(206, alt, parts), off


def fallacy_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["fallacy"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        each = [_number(fn([t], [b])) for t, b in zip(P_TELLER, P_BOTH)]
        return each, _number(fn(list(P_TELLER), list(P_BOTH)))

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not tuple:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    each, share = got
    svg, off = fallacy_svg([v > 0.5 for v in each], share, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


# the chart of shares right: 45 to 105 percent said along x, 0 to 1 right along y
_RX0, _RX1, _RY0, _RY1 = 44.0, 318.0, 214.0, 64.0


def _rx(level: float) -> float:
    return _RX0 + (_RX1 - _RX0) * (level - 0.45) / 0.6


def _ry(share: float) -> float:
    s = 1.1 if share > 1.1 else (-0.05 if share < -0.05 else share)
    return _RY0 - (_RY0 - _RY1) * s


def rate_svg(got: list, words: dict, lang: str) -> tuple:
    """The learner's share right at each level beside the diagonal; True as second value when it differs."""
    want = [share_right(CONFIDENCES, CORRECT, x) for x in LEVELS]
    off = any(abs(g - v) > 1e-9 for g, v in zip(got, want))
    ink2, axis = "var(--ea-ink-2)", "var(--ea-axis)"
    parts = [_line(_RX0, _RY0, _RX1, _RY0, axis), _line(_RX0, _RY0, _RX0, _RY1, axis)]
    parts.append(_line(_rx(0.45), _ry(0.45), _rx(1.05), _ry(1.05), ink2, 1.2, "4 3"))
    for s in (0, 0.5, 1):
        parts.append(_t(_RX0 - 4, _ry(s) + 3, _short(s, lang), 7, 400, ink2, "end"))
    for level in LEVELS:
        parts.append(_t(_rx(level), _RY0 + 10, f"{round(level * 100)}%", 7, 400, ink2, "middle"))
    parts.append(_t(_RX1, _RY0 + 21, words["said_axis"], 7.5, 600, ink2, "end"))
    parts.append(_t(_RX0, _RY1 - 24, words["right_axis"], 7.5, 600, ink2))
    color = "var(--ea-loss)" if off else "var(--ea-pred)"
    for level, g, v in zip(LEVELS, got, want):
        if off:
            parts.append(f'<circle cx="{_rx(level):.1f}" cy="{_ry(v):.1f}" r="4" '
                         f'style="fill:none;stroke:var(--ea-ink-2);stroke-width:1.2;stroke-dasharray:2 2"/>')
        elif g < level:
            parts.append(_line(_rx(level), _ry(g), _rx(level), _ry(level), "var(--ea-loss)", 2))
        parts.append(f'<circle cx="{_rx(level):.1f}" cy="{_ry(g):.1f}" r="3.4" style="fill:{color}"/>')
        parts.append(_t(_rx(level) + 6, _ry(g) + 3, _short(g, lang), 7, 400, ink2))
    legend = [(words["legend_rate"][0], "dot"), (words["legend_rate"][1], "dash")]
    legend.append((words["legend_rate"][3], "open") if off else (words["legend_rate"][2], "gap"))
    x = _RX0
    for label, kind in legend:
        if kind == "dot":
            parts.append(f'<circle cx="{x + 5:.1f}" cy="9" r="3.4" style="fill:{color}"/>')
        elif kind == "dash":
            parts.append(_line(x, 9, x + 12, 9, ink2, 1.2, "4 3"))
        elif kind == "gap":
            parts.append(_line(x + 5, 3, x + 5, 15, "var(--ea-loss)", 2))
        else:
            parts.append(f'<circle cx="{x + 5:.1f}" cy="9" r="4" '
                         f'style="fill:none;stroke:var(--ea-ink-2);stroke-width:1.2;stroke-dasharray:2 2"/>')
        parts.append(_t(x + 16, 12, label, 7.5, 400, ink2))
        x += 26 + 4.1 * len(label)
    alt = words["alt_rate"].format(rates=", ".join(_short(g, lang) for g in got))
    return _svg(244, alt, parts), off


def rate_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["rate"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [_number(fn(list(CONFIDENCES), list(CORRECT), x)) for x in LEVELS])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = rate_svg(got, words, lang)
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

# exercise 1: share_fallacy
_F_HEAD = ("def share_fallacy(p_teller, p_both):\n"
           "    count = 0\n"
           "    for i in range(len(p_teller)):\n")
_F_TAIL = ("            count = count + 1\n"
           "    return count / len(p_teller)\n")


def _fa(fill: str) -> str:
    return _F_HEAD + f"        if {fill}:\n" + _F_TAIL


_F_START = _fa("...")
_F = _fa("p_both[i] > p_teller[i]")
_F_TIES = _fa("p_both[i] >= p_teller[i]")
_F_REVERSED = _fa("p_both[i] < p_teller[i]")
_F_DIFFERENT = _fa("p_both[i] != p_teller[i]")

# exercise 2: share_right
_H_HEAD = ("def share_right(confidences, correct, level):\n"
           "    said = 0\n"
           "    right = 0\n"
           "    for i in range(len(confidences)):\n"
           "        if confidences[i] == level:\n"
           "            said = said + 1\n"
           "            if correct[i]:\n"
           "                right = right + 1\n")


def _hr(fill: str) -> str:
    return _H_HEAD + f"    return {fill}\n"


_H_START = _hr("...")
_H = _hr("right / said")
_H_ALL = _hr("right / len(confidences)")
_H_COUNT = _hr("right")
_H_FLIPPED = _hr("said / right")

EXERCISES = {
    "fallacy": FunctionBox(
        name="fallacy",
        function="share_fallacy",
        start=_F_START,
        solution=_F,
        visible=[([0.1, 0.2, 0.3, 0.4], [0.3, 0.2, 0.1, 0.5]), ([0.05, 0.1, 0.2, 0.15, 0.3], [0.2, 0.3, 0.35, 0.3, 0.2])],
        hidden=[([0.3, 0.5], [0.32, 0.5]), ([0.2], [0.6]), ([0.6], [0.1]), ([0.25, 0.25, 0.25], [0.25, 0.3, 0.2]),
                ([0.1, 0.1, 0.1, 0.1, 0.1], [0.2, 0.2, 0.2, 0.2, 0.05]), ([0.5, 0.01], [0.49, 0.02]),
                ([0.0, 1.0], [0.0, 1.0])],
        python_values=True,
        first=[_DOTS],
        picture=fallacy_picture,
        mistakes=[
            Mistake("ties", wrong=_F_TIES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your check also counts a person who gives both the same probability. Can 'teller and feminist' be just as likely as 'teller', if every bank teller like Linda is a feminist?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je check telt ook een persoon met twee gelijke kansen mee. Kan 'bankmedewerker en feminist' even waarschijnlijk zijn als 'bankmedewerker', als elke bankmedewerker zoals Linda feminist is?"),
            Mistake("reversed", wrong=_F_REVERSED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your check counts the people who get it right, with 'teller and feminist' below 'teller'. Which of the two may never be the higher one?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je check telt de mensen die het goed doen, met 'bankmedewerker en feminist' onder 'bankmedewerker'. Welke van de twee mag nooit de hoogste zijn?"),
            Mistake("different", wrong=_F_DIFFERENT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your check counts every person who gives two different probabilities, also with 'teller' as the higher one. Which way round breaks the rule?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je check telt iedereen met twee verschillende kansen, ook met 'bankmedewerker' als de hoogste. Welke kant op breekt de regel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for one person: does person `i` find 'teller and feminist' more probable than 'teller'?",
                      "nl": "Vervang de `...` door de toets voor één persoon: vindt persoon `i` 'bankmedewerker en feminist' waarschijnlijker dan 'bankmedewerker'?"},
            "arguments": {"en": "The check calls `{call}`, with two lists of probabilities, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(p_teller, p_both)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten kansen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(p_teller, p_both)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your test count a person exactly when 'teller and feminist' gets a higher probability than 'teller'?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je toets iemand precies dan mee als 'bankmedewerker en feminist' een hogere kans krijgt dan 'bankmedewerker'?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your test count every person whose 'teller and feminist' is higher, even by a little?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je toets iedereen mee bij wie 'bankmedewerker en feminist' hoger is, ook als het verschil klein is?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return count / len(p_teller)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return count / len(p_teller)`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: on which side of the dashed line does every purple point lie?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: aan welke kant van de stippellijn ligt elk paars punt?"},
        },
    ),
    "rate": FunctionBox(
        name="rate",
        function="share_right",
        start=_H_START,
        solution=_H,
        visible=[([0.8, 0.8, 0.5, 0.8, 0.8], [True, False, False, True, False], 0.8),
                 ([0.9, 0.6, 0.9, 0.9, 0.9], [True, True, False, True, True], 0.9)],
        hidden=[([0.9, 0.6, 0.9, 0.9], [True, True, True, False], 0.9), ([1.0, 1.0], [True, False], 1.0),
                ([0.7], [False], 0.7), ([0.5, 0.6, 0.6, 0.6], [False, True, True, True], 0.6),
                ([0.6, 0.6, 0.6, 0.9, 0.9, 0.9], [True, False, False, True, True, False], 0.6),
                ([0.8, 0.8, 0.8], [True, True, True], 0.8)],
        python_values=True,
        first=[_DOTS],
        picture=rate_picture,
        mistakes=[
            Mistake("all", wrong=_H_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you divide by all answers, including the ones given with another confidence. Among which answers do you count the right ones?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je deelt door alle antwoorden, inclusief de antwoorden met een andere zekerheid. Onder welke antwoorden tel je de goede?"),
            Mistake("count", wrong=_H_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives back how many answers were right, not which share. By what number do you divide?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft terug hoeveel antwoorden goed waren, niet welk deel. Door welk getal deel je?"),
            Mistake("flipped", wrong=_H_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your division is upside down, so the result is 1 or more. Which count goes on top?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je deling staat op zijn kop, en de uitkomst is dan 1 of meer. Welke telling komt boven de deelstreep?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of right answers among the answers given with this confidence.",
                      "nl": "Vervang de `...` door het deel goede antwoorden onder de antwoorden met deze zekerheid."},
            "arguments": {"en": "The check calls `{call}`, with a list of confidences, a list of right and wrong, and a level, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(confidences, correct, level)`?",
                          "nl": "De check roept `{call}` aan, met een lijst zekerheden, een lijst goed en fout, en een niveau, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(confidences, correct, level)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give back the right answers divided by the answers given with this confidence?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie de goede antwoorden gedeeld door de antwoorden met deze zekerheid terug?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Do you round the share, while the check wants it exactly?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Rond je het deel af, terwijl de check het precies wil?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does the last line still start with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: at which level is the gap between what was said and what was right the largest?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welk niveau is het gat tussen wat gezegd werd en wat goed was het grootst?"},
        },
    ),
}

# The lesson is done when these are correct. "shortcut" is the choice question at the end.
REQUIRED = ["fallacy", "rate", "shortcut"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("fallacy", _F_START, "empty", None),
    ("fallacy", "", "empty", None),
    ("fallacy", _F, "correct", None),
    ("fallacy", _fa("p_teller[i] < p_both[i]"), "correct", None),
    ("fallacy", _fa("p_both[i] - p_teller[i] > 0"), "correct", None),
    ("fallacy", _fa("not p_both[i] <= p_teller[i]"), "correct", None),
    ("fallacy", _F_TIES, "wrong", "ties"),
    ("fallacy", _F_REVERSED, "wrong", "reversed"),
    ("fallacy", _F_DIFFERENT, "wrong", "different"),
    ("fallacy", _fa("p_both[i] - p_teller[i] > 0.05"), "almost", None),
    ("fallacy", _fa("p_both[i] > 0.25"), "wrong", None),
    ("fallacy", _fa("p_both[i] > p_tellr[i]"), "error", None),
    ("fallacy", _F.replace("def share_fallacy(p_teller, p_both):", "def share_fallacy(p_teller):"), "error", "arguments"),
    ("fallacy", _F.replace("    return count / len(p_teller)\n", "    if count < -100:\n        return count / len(p_teller)\n"), "wrong", "unreached"),
    ("fallacy", _F.replace("    return count / len(p_teller)\n", "    result = count / len(p_teller)\n"), "wrong", "no-return"),
    ("fallacy", _F.replace("    return count / len(p_teller)\n", "    print(count / len(p_teller))\n"), "wrong", "prints"),
    ("fallacy", _F.replace("    return count / len(p_teller)\n", "    extra = ...\n    return count / len(p_teller)\n"), "wrong", "dots-left"),
    ("fallacy", "x = 1\n", "wrong", "no-function"),
    ("rate", _H_START, "empty", None),
    ("rate", "", "empty", None),
    ("rate", _H, "correct", None),
    ("rate", _hr("right / said * 1.0"), "correct", None),
    ("rate", _hr("1 / said * right"), "correct", None),
    ("rate", _hr("(right / said)"), "correct", None),
    ("rate", _H_ALL, "wrong", "all"),
    ("rate", _H_COUNT, "wrong", "count"),
    ("rate", _H_FLIPPED, "wrong", "flipped"),
    ("rate", _hr("round(right / said, 2)"), "almost", None),
    ("rate", _hr("said / len(confidences)"), "wrong", None),
    ("rate", _hr("rigth / said"), "error", None),
    ("rate", _H.replace("def share_right(confidences, correct, level):", "def share_right(confidences, correct):"), "error", "arguments"),
    ("rate", _H.replace("    return right / said\n", "    if level < -100:\n        return right / said\n"), "wrong", "unreached"),
    ("rate", _H.replace("    return right / said\n", "    result = right / said\n"), "wrong", "no-return"),
    ("rate", _H.replace("    return right / said\n", "    print(right / said)\n"), "wrong", "prints"),
    ("rate", _H.replace("    return right / said\n", "    extra = ...\n    return right / said\n"), "wrong", "dots-left"),
    ("rate", "x = 1\n", "wrong", "no-function"),
]
