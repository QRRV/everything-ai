# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson cog-prospect-theory: the course's own `value` and `present`, the exercises with their known
mistakes, the idea picture of the value function of prospect theory, and the pictures of the learner's value function
with a fair bet, and of two rewards a day apart that the learner's `present` discounts.

Sources, read on 30 November 2026. Daniel Kahneman and Amos Tversky, "Prospect Theory: An Analysis of Decision under
Risk", Econometrica, Vol. 47, No. 2 (1979), pp. 263-291, doi 10.2307/1914185: problem 1, N = 72, A: 2,500 with
probability .33, 2,400 with probability .66, 0 with probability .01, against B: 2,400 with certainty, 18 and 82
percent; problem 2, N = 72, C: 2,500 with probability .33, 0 with probability .67, against D: 2,400 with probability
.34, 0 with probability .66, 83 and 17 percent; "The data show that 82 per cent of the subjects chose B in Problem 1,
and 83 per cent of the subjects chose C in Problem 2."; the example "was introduced by the French economist Maurice
Allais in 1953"; "people overweight outcomes that are considered certain, relative to outcomes which are merely
probable", "a phenomenon which we label the certainty effect."; problem 11, N = 70: "In addition to whatever you own,
you have been given 1,000. You are now asked to choose between" (1,000, .50) and (500), 16 and 84 percent; problem 12,
N = 68, given 2,000, (-1,000, .50) and (-500), 69 and 31 percent; "An essential feature of the present theory is that
the carriers of value are changes in wealth or welfare, rather than final states."; "A salient characteristic of
attitudes to changes in welfare is that losses loom larger than gains."; "Indeed, most people find symmetric bets of
the form (x,.50; -x,.50) distinctly unattractive."; the abstract: "The value function is normally concave for gains,
commonly convex for losses, and is generally steeper for losses than for gains."
Amos Tversky and Daniel Kahneman, "Advances in prospect theory: Cumulative representation of uncertainty", Journal of
Risk and Uncertainty, Vol. 5, No. 4 (1992), pp. 297-323, doi 10.1007/BF00122574: "we recruited 25 graduate students
from Berkeley and Stanford"; the value function x to the power alpha for gains and minus lambda times (-x) to the power
beta for losses; "for even chances to win and lose, a prospect will only be acceptable if the gain is at least twice as
large as the loss."; "The median exponent of the value function was 0.88 for both gains and losses, in accord with
diminishing sensitivity."; "The median λ was 2.25, indicating pronounced loss aversion." (the scan garbles the λ).
Daniel Kahneman, Jack L. Knetsch and Richard H. Thaler, "Experimental Tests of the Endowment Effect and the Coase
Theorem", Journal of Political Economy, Vol. 98, No. 6 (1990), pp. 1325-1348, doi 10.1086/261737: "Thaler (1980)
labeled the increased value of a good to an individual when the good becomes part of the individual's endowment the
"endowment effect.""; "This effect is a manifestation of "loss aversion,""; experiment 6, "The subjects in experiment
6 were 77 Simon Fraser students.", the median valuations 7.12 dollars for sellers, 3.12 for choosers
and 2.87 for buyers (the paper writes them with a dollar sign)
Daniel Ellsberg, "Risk, Ambiguity, and the Savage Axioms", The Quarterly Journal of Economics, Vol. 75, No. 4 (1961),
pp. 643-669, doi 10.2307/1884324 (also RAND paper P-2173): its abstract on the RAND page says "Such self-consistent
behavior violating the Savage axioms seems to occur in situations that can be described as highly ambiguous."; the urn
with 30 red balls and 60 balls of two other colors in an unknown mix, and the usual preference for the bet on red, are
told after the summary on the Wikipedia page "Ellsberg paradox", since the scan of the paper has no text to read.
Amanda L. Calvert, Leonard Green and Joel Myerson, "Discounting in pigeons when the choice is between two delayed
rewards: implications for species comparisons", Frontiers in Neuroscience, Vol. 5, Article 96 (2011), doi
10.3389/fnins.2011.00096: "The decrease in the value of a reward as the delay to its receipt increases is well
described by a simple hyperbolic function (Mazur, 1987):" V = A/(1 + kD); "Exponential discounting assumes that the
subjective value of a delayed reward decreases by a constant proportion"; "both humans and non-human animals show the
preference reversals predicted by Figure 1".
Jingru Jia, Zehua Yuan, Junhao Pan, Paul E. McNamara and Deming Chen, "Decision-Making Behavior Evaluation Framework
for LLMs under Uncertain Context", arXiv 2406.05972, version 2 (1 November 2024): the models "ChatGPT-4.0-Turbo,
Claude-3-Opus, and Gemini-1.0-pro."; "LLMs generally exhibit patterns similar to humans, such as risk aversion and loss
aversion", "with a tendency to overweight small probabilities", and "there are significant variations in the degree to
which these behaviors are expressed across different LLMs".
The rate K of `present` and the two rewards of its picture, 100 on one day and 110 a day later, are made up for this
lesson. Every value a learner's code gives back is shown through html.escape."""
import ast
import html
import math
from numbers import Real

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-prospect-theory"
LANGS = ("en", "nl")

# ======== the course's own functions ======================================================================================

# The value function of Tversky and Kahneman (1992): the median exponent and the median loss aversion of their subjects.
ALPHA = 0.88
LAMBDA = 2.25

# The made-up rate of hyperbolic discounting per day, and the two rewards of the picture of present: 100 on one day, or
# 110 a day later. WAITS are the days until the 100.
K = 0.375
SOONER, LATER = 100, 110
WAITS = list(range(13))


def value(x):
    """The value of a gain or a loss x in prospect theory: x ** ALPHA for a gain, and LAMBDA times as steep for a loss."""
    if x >= 0:
        return x ** ALPHA
    return -LAMBDA * (-x) ** ALPHA


def present(amount, days):
    """The value now of an amount that comes after this many days, with hyperbolic discounting at the rate K."""
    return amount / (1 + K * days)


def bet(gain, loss, value_=value) -> float:
    """The value of a bet that wins gain or loses loss with even chances."""
    return 0.5 * value_(gain) + 0.5 * value_(-loss)


def picks_later(wait: float, present_=present) -> bool:
    """True when the 110 a day after the 100 is worth more now than the 100 that comes after wait days."""
    return present_(LATER, wait + 1) > present_(SOONER, wait)


def switch_day(present_=present):
    """The first wait from which the later 110 is chosen, or None when it never is within WAITS."""
    later = [w for w in WAITS if picks_later(w, present_)]
    return later[0] if later else None


def numbers() -> dict:
    """The numbers the texts of the lesson name."""
    return {
        # the value of 100 and of -100, and the fair bet of 100 either way
        "v100": round(value(100), 2), "v_100": round(value(-100), 2), "bet_100": round(bet(100, 100), 2),
        # the gain that makes a bet against a loss of 100 worth exactly 0
        "needed": round(100 * LAMBDA ** (1 / ALPHA), 1),
        # problems 11 and 12 of Kahneman and Tversky (1979), with the value function alone: the same final states,
        # and the sure 500 is chosen above the 1,000, the gamble on losing 1,000 above the sure loss of 500
        "p11": [round(0.5 * value(1000), 1), round(value(500), 1)],
        "p12": [round(0.5 * value(-1000), 1), round(value(-500), 1)],
        # problems 1 and 2: the expected values
        "p1": [0.33 * 2500 + 0.66 * 2400, 2400], "p2": [round(0.33 * 2500), round(0.34 * 2400)],
        # Kahneman, Knetsch and Thaler (1990), experiment 6: sellers against buyers
        "endowment": round(7.12 / 2.87, 2),
        # the rewards of the picture of present
        "now": [present(SOONER, 0), round(present(LATER, 1), 2)],
        "far": [round(present(SOONER, 30), 2), round(present(LATER, 31), 2)],
        "switch": switch_day(),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:480px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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



# the idea picture: the value function of prospect theory, with what +100, -100 and an even bet of either are worth
IDEA_TEXT = {
    "en": {
        "rule": "value: x ** 0.88 for a gain, −2.25 × (−x) ** 0.88 for a loss",
        "gains": "gains",
        "losses": "losses",
        "ref": "reference point",
        "gain_point": "+100 is worth {v}",
        "loss_point": "−100 is worth {v}",
        "bet": "even bet of ±100: {v}",
        "steeper": "steeper for losses",
        "alt": "The value function of prospect theory, with gains to the right of the reference point and losses to the "
               "left. It bends flatter as gains grow, and it falls more steeply for losses: a gain of 100 is worth "
               "{gain}, a loss of 100 is worth {loss}, so an even bet of winning or losing 100 is worth {bet}, less "
               "than nothing.",
    },
    "nl": {
        "rule": "waarde: x ** 0,88 bij winst, −2,25 × (−x) ** 0,88 bij kwijtraken",
        "gains": "erop vooruit",
        "losses": "erop achteruit",
        "ref": "referentiepunt",
        "gain_point": "+100 is {v} waard",
        "loss_point": "−100 is {v} waard",
        "bet": "gelijke kans op ±100: {v}",
        "steeper": "steiler bij kwijtraken",
        "alt": "De value function van prospect theory, met erop vooruitgaan rechts van het referentiepunt en erop "
               "achteruitgaan links. De curve wordt vlakker naarmate de winst groeit, en daalt steiler bij kwijtraken: "
               "100 winnen is {gain} waard, 100 kwijtraken {loss}, en een gelijke kans op 100 winnen of 100 "
               "kwijtraken is {bet} waard, minder dan niets.",
    },
}

# the axes of the value pictures: x from -200 to 200 over 280 pixels, value 0 at _Y0, 0.45 pixels per unit of value
_X0, _XS, _Y0, _YS = 170.0, 0.7, 80.0, 0.45
_XMIN, _XMAX = -200, 200


def _px(x: float) -> float:
    return _X0 + _XS * x


def _py(v: float) -> float:
    return _Y0 - _YS * v


def _poly(points: list, stroke: str, width: float = 1.6, dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" style="fill:none;stroke:{stroke};stroke-width:{width}{dashed}"/>'


def _dot(x: float, y: float, r: float, fill: str) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{fill}"/>'


def _num(x: float, lang: str) -> str:
    """57.54 and -129.47 with a real minus sign, with a decimal comma in Dutch."""
    text_ = f"{abs(x):.2f}".rstrip("0").rstrip(".") if abs(x) < 1e6 else f"{abs(x):.3g}"
    text_ = text_.replace(".", ",") if lang == "nl" else text_
    return ("−" if x < 0 and text_ != "0" else "") + text_


def _axes(parts: list, words: dict, bottom: float) -> None:
    ink2, line = "var(--ea-ink-2)", "var(--ea-line)"
    parts.append(_line(_px(_XMIN), _Y0, _px(_XMAX), _Y0, line, 1))
    parts.append(_line(_X0, 22, _X0, bottom, line, 1))
    parts.append(_t(_px(_XMAX), _Y0 - 5, words["gains"], 7.5, 400, ink2, "end"))
    parts.append(_t(_px(_XMIN), _Y0 - 5, words["losses"], 7.5, 400, ink2))
    for x in (-200, -100, 100, 200):
        parts.append(_line(_px(x), _Y0 - 2, _px(x), _Y0 + 2, line, 1))


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    gain, loss = value(100), value(-100)
    worth = bet(100, 100)
    parts = [_t(165, 11, w["rule"], 7.5, 600, ink2, "middle")]
    bottom = _py(value(_XMIN)) + 4
    _axes(parts, w, bottom)
    parts.append(_t(_X0 - 4, _Y0 - 5, w["ref"], 7, 400, ink2, "end"))
    curve = [(_px(x), _py(value(x))) for x in range(_XMIN, _XMAX + 1, 5)]
    parts.append(_poly(curve, ink, 2))
    # +100, -100 and the even bet of either
    for x, v, key, at in ((100, gain, "gain_point", _px(100) + 5), (-100, loss, "loss_point", _X0 + 6)):
        parts.append(_line(_px(x), _Y0, _px(x), _py(v), ink3, 1, "2 2"))
        parts.append(_line(_X0, _py(v), _px(x), _py(v), ink3, 1, "2 2"))
        parts.append(_dot(_px(x), _py(v), 2.8, ink))
        parts.append(_t(at, _py(v) + (10 if v > 0 else 3), w[key].format(v=_num(v, lang)), 7.5, 600, ink))
    parts.append(_dot(_X0, _py(worth), 2.6, ink2))
    parts.append(_t(_X0 + 6, _py(worth) + 3, w["bet"].format(v=_num(worth, lang)), 7.5, 600, ink2))
    parts.append(_t(_X0 - 6, 168, w["steeper"], 7, 400, ink2, "end"))
    alt = w["alt"].format(gain=_num(gain, lang), loss=_num(loss, lang), bet=_num(worth, lang))
    return _svg(bottom + 8, alt, parts)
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
        "value": {
            "title": "Your value() from −200 to 200",
            "intro": "The line is your `value` for every gain and loss from −200 to 200, with the reference point in the middle. The dots are +100 and −100, and the row below says what an even bet of winning or losing 100 is worth with your function.",
            "none": "Your `value` does not give back a number for each amount from −200 to 200 yet. The picture appears when it does.",
            "right": "Right: a loss of 100 weighs about 2.25 times as much as a gain of 100, so the even bet is worth less than nothing, and it is turned down. How much would heads have to pay before your `value` takes the bet?",
            "off": "The dashed line is the course's value function, and yours differs from it. Does your loss come out negative, and 2.25 times as steep as a gain?",
        },
        "present": {
            "title": "Your present() for 100, or 110 a day later",
            "intro": "Each column is one moment of choice: the 100 comes after the days below it, the 110 a day later. The dot is what your `present` says the 110 is worth now, as a share of what the 100 is worth; above the line, the 110 is worth more. The row at the bottom says which one is chosen.",
            "none": "Your `present` does not give back a number for each amount and wait yet. The picture appears when it does.",
            "right": "Right: close by, the 100 is worth more than the 110 a day later, and from day 8 on, the 110 wins. Hyperbolic discounting turns the choice around. Would a discount by a constant proportion per day ever turn it?",
            "off": "A choice in purple differs from the course. Does your `present` divide the amount by 1 plus `K` times the days?",
        },
        "bet_row": "even bet of ±100: worth {v}, so {verdict}",
        "take": "take it",
        "refuse": "turn it down",
        "days": "days until the 100",
        "share": "the 110 a day later, as a share of the 100",
        "equal": "worth the same",
        "switch": "from day {d}: the 110",
        "never": "the 110 never wins here",
        "always": "the 110 always wins here",
        "alt_value": "Your value from −200 to 200: {points}. {row}.",
        "alt_point": "{x}: {v}",
        "alt_present": "Your present for 100 after a wait, or 110 a day later: {rows}. {switch}.",
        "alt_wait": "day {d}: {a} against {b}, {pick}",
    },
    "nl": {
        "value": {
            "title": "Je value() van −200 tot 200",
            "intro": "De lijn is je `value` voor elk bedrag van −200 tot 200, winst rechts en kwijtraken links, met het referentiepunt in het midden. De stippen zijn +100 en −100, en de onderste rij zegt wat een gelijke kans op 100 winnen of 100 kwijtraken waard is met je functie.",
            "none": "Je `value` geeft nog geen getal terug voor elk bedrag van −200 tot 200. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: 100 kwijtraken weegt ongeveer 2,25 keer zo zwaar als 100 winnen, dus is de gelijke kans minder dan niets waard, en wordt de gok afgeslagen. Hoeveel moet kop opleveren voordat je `value` de gok aanneemt?",
            "off": "De stippellijn is de value function van de course, en de jouwe wijkt ervan af. Is je waarde bij kwijtraken negatief, en 2,25 keer zo steil als bij winst?",
        },
        "present": {
            "title": "Je present() voor 100, of 110 een dag later",
            "intro": "Elke kolom is één moment van kiezen: de 100 komt na het aantal dagen eronder, de 110 een dag later. De stip is wat de 110 volgens je `present` nu waard is, als deel van wat de 100 waard is; boven de lijn is de 110 meer waard. De onderste rij zegt welke gekozen wordt.",
            "none": "Je `present` geeft nog geen getal terug voor elk bedrag en elke wachttijd. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: dichtbij is de 100 meer waard dan de 110 een dag later, en vanaf dag 8 wint de 110. Hyperbolic discounting draait de keuze om. Zou een afwaardering met een vast deel per dag de keuze ooit omdraaien?",
            "off": "Een paarse keuze wijkt af van de course. Deelt je `present` het bedrag door 1 plus `K` keer het aantal dagen?",
        },
        "bet_row": "gelijke kans op ±100: {v} waard, dus {verdict}",
        "take": "aannemen",
        "refuse": "afslaan",
        "days": "dagen tot de 100",
        "share": "de 110 een dag later, als deel van de 100",
        "equal": "even veel waard",
        "switch": "vanaf dag {d}: de 110",
        "never": "de 110 wint hier nooit",
        "always": "de 110 wint hier altijd",
        "alt_value": "Je value van −200 tot 200: {points}. {row}.",
        "alt_point": "{x}: {v}",
        "alt_present": "Je present voor 100 na een wachttijd, of 110 een dag later: {rows}. {switch}.",
        "alt_wait": "dag {d}: {a} tegen {b}, {pick}",
    },
}


def _real(x) -> bool:
    """A number, int or float or a numpy number, and not a bool."""
    return isinstance(x, Real) and not isinstance(x, bool) and math.isfinite(float(x))


def _number(got) -> float:
    if not _real(got):
        raise TypeError("not a number")
    if abs(float(got)) > 1e9:
        raise ValueError("too large to draw")
    return float(got)


_VMIN, _VMAX = -260.0, 140.0   # the values the picture of value can show; beyond, a line stops at the edge


def _clamp(v: float, low: float, high: float) -> float:
    return low if v < low else (high if v > high else v)


def value_svg(got: dict, words: dict, lang: str) -> tuple:
    """The learner's value function with the course's dashed beside it when they differ; True when they differ."""
    ink2, pred = "var(--ea-ink-2)", "var(--ea-pred)"
    off = any(abs(v - value(x)) > 1e-6 * max(1.0, abs(value(x))) for x, v in got.items())
    bottom = _py(_VMIN)
    parts = []
    _axes(parts, IDEA_TEXT[lang], bottom)
    if off:
        parts.append(_poly([(_px(x), _py(value(x))) for x in got], ink2, 1.2, "3 2"))
    parts.append(_poly([(_px(x), _py(_clamp(v, _VMIN, _VMAX))) for x, v in got.items()], pred, 2))
    for x in (100, -100):
        parts.append(_dot(_px(x), _py(_clamp(got[x], _VMIN, _VMAX)), 2.8, pred))
    worth = 0.5 * got[100] + 0.5 * got[-100]
    takes = worth > 0
    verdict = words["take"] if takes else words["refuse"]
    row = words["bet_row"].format(v=_num(worth, lang), verdict=verdict)
    parts.append(_t(165, bottom + 14, row, 8, 600, "var(--ea-loss-text)" if takes else "var(--ea-ink)", "middle"))
    points = "; ".join(words["alt_point"].format(x=_num(x, lang), v=_num(got[x], lang)) for x in (-200, -100, 0, 100, 200))
    alt = words["alt_value"].format(points=points, row=row[0].upper() + row[1:])
    return _svg(bottom + 22, alt, parts), off or takes


def value_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["value"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        return {x: _number(fn(x)) for x in range(_XMIN, _XMAX + 1, 10)}

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = value_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


# the columns of the picture of present: one per wait, 22 pixels apart; the 110 as a share of the 100, from 0.6 at _RB
# to 1.2 at the top, 200 pixels per unit
_PX0, _PDX, _RB, _RS, _RMIN, _RMAX = 40.0, 22.0, 140.0, 200.0, 0.6, 1.2


def _ratio(a: float, b: float) -> float:
    """What the 110 is worth as a share of what the 100 is worth, kept within the picture."""
    if a <= 0:
        return _RMAX if b > a else _RMIN
    return _clamp(b / a, _RMIN, _RMAX)


def present_svg(got: dict, words: dict, lang: str) -> tuple:
    """Per wait, the 110 a day later as a share of the 100, the learner's choice under each column, and the day the
    110 starts to win; True when a choice differs from the course."""
    ink, ink2, ink3, pred, line = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-pred)", "var(--ea-line)"
    off = False
    right = _PX0 + _PDX * WAITS[-1] + 10
    parts = [_t(_PX0 - 10, 12, words["share"], 7.5, 600, ink2)]
    for r in (0.8, 1.0, 1.2):
        y = _RB - _RS * (r - _RMIN)
        parts.append(_t(_PX0 - 14, y + 3, _num(r, lang), 7, 400, ink2, "end"))
        parts.append(_line(_PX0 - 10, y, right, y, ink3 if r == 1.0 else line, 1 if r == 1.0 else 0.6,
                           "" if r == 1.0 else "1 3"))
    parts.append(_t(right, _RB - _RS * (1.0 - _RMIN) + 10, words["equal"], 7, 400, ink2, "end"))
    points, rows = [], []
    mine_switch = None
    for k, wait in enumerate(WAITS):
        x = _PX0 + _PDX * k
        a, b = got[(SOONER, wait)], got[(LATER, wait + 1)]
        points.append((x, _RB - _RS * (_ratio(a, b) - _RMIN)))
        later = b > a
        if later and mine_switch is None:
            mine_switch = wait
        wrong = later != picks_later(wait)
        off = off or wrong
        pick = str(LATER if later else SOONER)
        parts.append(_t(x, _RB + 12, str(wait), 7, 400, ink2, "middle"))
        parts.append(_t(x, _RB + 25, pick, 7.5, 600, "var(--ea-loss-text)" if wrong else (ink if later else ink2),
                        "middle"))
        rows.append(words["alt_wait"].format(d=wait, a=_num(a, lang), b=_num(b, lang), pick=pick))
    parts.append(_poly(points, pred, 1.6))
    parts.extend(_dot(x, y, 2.4, pred) for x, y in points)
    if mine_switch is None:
        switch = words["never"]
    elif mine_switch == WAITS[0]:
        switch = words["always"]
    else:
        switch = words["switch"].format(d=mine_switch)
        xs = _PX0 + _PDX * (mine_switch - 0.5)
        parts.append(_line(xs, 18, xs, _RB + 16, ink3, 1, "2 2"))
    parts.append(_t(right, 12, switch, 7.5, 600, ink, "end"))
    parts.append(_t(165, _RB + 39, words["days"], 7.5, 400, ink2, "middle"))
    alt = words["alt_present"].format(rows="; ".join(rows), switch=switch[0].upper() + switch[1:])
    return _svg(_RB + 45, alt, parts), off


def present_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["present"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = {}
        for wait in WAITS:
            out[(SOONER, wait)] = _number(fn(SOONER, wait))
            out[(LATER, wait + 1)] = _number(fn(LATER, wait + 1))
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = present_svg(got, words, lang)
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

# exercise 1: value
_V_HEAD = ("ALPHA = 0.88\n"
           "LAMBDA = 2.25\n"
           "\n"
           "\n"
           "def value(x):\n"
           "    if x >= 0:\n"
           "        return x ** ALPHA\n")


def _va(fill: str) -> str:
    return _V_HEAD + f"    return {fill}\n"


_V_START = _va("...")
_V = _va("-LAMBDA * (-x) ** ALPHA")
_V_SIGN = _va("LAMBDA * (-x) ** ALPHA")
_V_SYMMETRIC = _va("-(-x) ** ALPHA")
_V_NEGATIVE = _va("-LAMBDA * x ** ALPHA")
_V_STRAIGHT = _va("LAMBDA * x")

# exercise 2: present
_P_HEAD = ("K = 0.375\n"
           "\n"
           "\n"
           "def present(amount, days):\n")


def _pr(fill: str) -> str:
    return _P_HEAD + f"    return {fill}\n"


_P_START = _pr("...")
_P = _pr("amount / (1 + K * days)")
_P_ORDER = _pr("amount / 1 + K * days")
_P_GROW = _pr("amount * (1 + K * days)")
_P_NOK = _pr("amount / (1 + days)")
_P_EXPONENTIAL = _pr("amount * (1 - K) ** days")

EXERCISES = {
    "value": FunctionBox(
        name="value",
        function="value",
        start=_V_START,
        solution=_V,
        visible=[(100,), (-100,)],
        hidden=[(0,), (-1,), (-50,), (250,), (-0.5,), (-1000,), (10,), (-200,)],
        python_values=True,
        first=[_DOTS],
        picture=value_picture,
        mistakes=[
            Mistake("sign", wrong=_V_SIGN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your loss comes out as a positive value, as if losing were good. Which sign does the value of a loss need?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je waarde bij kwijtraken is positief, alsof kwijtraken goed is. Welk teken hoort bij de waarde van iets kwijtraken?"),
            Mistake("symmetric", wrong=_V_SYMMETRIC,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your loss weighs exactly as much as a gain of the same size. Where does `LAMBDA` come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: bij jou weegt kwijtraken precies even zwaar als een even grote winst. Waar komt `LAMBDA` in de berekening?"),
            Mistake("negative", wrong=_V_NEGATIVE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: in Python, a negative number to a power such as 0.88 does not give an ordinary number, but one with a j in it. Can you take the power of the size of the loss, which is positive, and put the minus sign in front?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: in Python geeft een negatief getal tot een macht zoals 0,88 geen gewoon getal: er staat een j in. Kun je de macht nemen van de grootte van wat je kwijtraakt, een positief getal, en daar een minteken voor zetten?"),
            Mistake("straight", wrong=_V_STRAIGHT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your loss is a straight line, without the power. Does the loss side bend like the gain side, with `ALPHA`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je waarde bij kwijtraken is een rechte lijn, zonder de macht. Buigt de kant van kwijtraken net als de kant van winst, met `ALPHA`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the value of a loss.",
                      "nl": "Vervang de `...` door de waarde van iets kwijtraken."},
            "arguments": {"en": "The check calls `{call}`, with one amount, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(x)`?",
                          "nl": "De check roept `{call}` aan, met één bedrag, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(x)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your loss negative, with the power `ALPHA` of its size and `LAMBDA` times as heavy as a gain?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je waarde bij kwijtraken negatief, met de macht `ALPHA` van de grootte en `LAMBDA` keer zo zwaar als een winst?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your loss depend on `x`, or on a fixed number?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Hangt je waarde bij kwijtraken af van `x`, of van een vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does the last line still start with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: is the line steeper to the left of the reference point or to the right?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: is de lijn steiler links van het referentiepunt of rechts?"},
        },
    ),
    "present": FunctionBox(
        name="present",
        function="present",
        start=_P_START,
        solution=_P,
        visible=[(100, 0), (110, 1), (100, 8)],
        hidden=[(110, 7), (50, 2), (1, 1000), (0, 5), (200, 0.5), (110, 31), (100, 30), (7, 3)],
        python_values=True,
        first=[_DOTS],
        picture=present_picture,
        mistakes=[
            Mistake("order", wrong=_P_ORDER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: Python divides before it adds, so your line divides by 1 only and then adds `K * days`. Which part should the parentheses hold together?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: Python deelt voordat het optelt, dus deelt je regel alleen door 1 en telt daarna `K * days` erbij. Welk deel moeten de haakjes bij elkaar houden?"),
            Mistake("grow", wrong=_P_GROW,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your amount grows with the wait, while a reward that comes later is worth less now. Should you multiply or divide?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: bij jou groeit het bedrag met de wachttijd, terwijl een beloning die later komt nu minder waard is. Moet je vermenigvuldigen of delen?"),
            Mistake("nok", wrong=_P_NOK,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you divide by 1 plus the days, without the rate `K`. Where does `K` come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je deelt door 1 plus het aantal dagen, zonder de factor `K`. Waar komt `K` in de berekening?"),
            Mistake("exponential", wrong=_P_EXPONENTIAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you take off the same share every day, which is exponential discounting. Hyperbolic discounting divides the amount by 1 plus `K` times the days. Can you write that?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je haalt er elke dag hetzelfde deel af, en dat is exponential discounting. Hyperbolic discounting deelt het bedrag door 1 plus `K` keer het aantal dagen. Kun je dat schrijven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what the amount is worth now, after `days` days.",
                      "nl": "Vervang de `...` door wat het bedrag nu waard is, na `days` dagen."},
            "arguments": {"en": "The check calls `{call}`, with an amount and a number of days, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(amount, days)`?",
                          "nl": "De check roept `{call}` aan, met een bedrag en een aantal dagen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(amount, days)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function divide the amount by 1 plus `K` times the days?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Deelt je functie het bedrag door 1 plus `K` keer het aantal dagen?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Do you round the value, while the check wants it exactly?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Rond je de waarde af, terwijl de check de waarde precies wil?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does the line still start with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: from which day on does the 110 win?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: vanaf welke dag wint de 110?"},
        },
    ),
}

# The lesson is done when these are correct. "keep" is the choice question at the end.
REQUIRED = ["value", "present", "keep"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("value", _V_START, "empty", None),
    ("value", "", "empty", None),
    ("value", _V, "correct", None),
    ("value", _va("-LAMBDA * abs(x) ** ALPHA"), "correct", None),
    ("value", _va("-(LAMBDA * (-x) ** ALPHA)"), "correct", None),
    ("value", _va("-2.25 * (-x) ** 0.88"), "correct", None),
    ("value", _V_SIGN, "wrong", "sign"),
    ("value", _V_SYMMETRIC, "wrong", "symmetric"),
    ("value", _V_NEGATIVE, "wrong", "negative"),
    ("value", _V_STRAIGHT, "wrong", "straight"),
    ("value", _va("-LAMBDA * 100 ** ALPHA"), "almost", None),
    ("value", _va("x"), "wrong", None),
    ("value", _va("-LAMBDA * (-x) ** ALPHAA"), "error", None),
    ("value", _V.replace("def value(x):", "def value(x, y):"), "error", "arguments"),
    ("value", _V.replace("    return -LAMBDA * (-x) ** ALPHA\n",
                         "    if x < -10000:\n        return -LAMBDA * (-x) ** ALPHA\n"), "wrong", "unreached"),
    ("value", _V.replace("        return x ** ALPHA\n", "        result = x ** ALPHA\n").replace(
        "    return -LAMBDA * (-x) ** ALPHA\n", "    result = -LAMBDA * (-x) ** ALPHA\n"), "wrong", "no-return"),
    ("value", _V.replace("    return -LAMBDA * (-x) ** ALPHA\n", "    print(-LAMBDA * (-x) ** ALPHA)\n"), "wrong",
     "prints"),
    ("value", _V.replace("    return -LAMBDA * (-x) ** ALPHA\n",
                         "    extra = ...\n    return -LAMBDA * (-x) ** ALPHA\n"), "wrong", "dots-left"),
    ("value", "x = 1\n", "wrong", "no-function"),
    ("present", _P_START, "empty", None),
    ("present", "", "empty", None),
    ("present", _P, "correct", None),
    ("present", _pr("amount / (K * days + 1)"), "correct", None),
    ("present", _pr("amount * 1 / (1 + 0.375 * days)"), "correct", None),
    ("present", _P_ORDER, "wrong", "order"),
    ("present", _P_GROW, "wrong", "grow"),
    ("present", _P_NOK, "wrong", "nok"),
    ("present", _P_EXPONENTIAL, "wrong", "exponential"),
    ("present", _pr("round(amount / (1 + K * days))"), "almost", None),
    ("present", _pr("amount - K * days"), "wrong", None),
    ("present", _pr("amount / (1 + K * dayz)"), "error", None),
    ("present", _P.replace("def present(amount, days):", "def present(amount):"), "error", "arguments"),
    ("present", _P.replace("    return amount / (1 + K * days)\n",
                           "    if days < -1:\n        return amount / (1 + K * days)\n"), "wrong", "unreached"),
    ("present", _P.replace("    return amount / (1 + K * days)\n", "    result = amount / (1 + K * days)\n"), "wrong",
     "no-return"),
    ("present", _P.replace("    return amount / (1 + K * days)\n", "    print(amount / (1 + K * days))\n"), "wrong",
     "prints"),
    ("present", _P.replace("    return amount / (1 + K * days)\n",
                           "    extra = ...\n    return amount / (1 + K * days)\n"), "wrong", "dots-left"),
    ("present", "x = 1\n", "wrong", "no-function"),
]
