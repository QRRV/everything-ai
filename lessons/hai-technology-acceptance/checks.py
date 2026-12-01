# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-technology-acceptance: scores gives the scale score of each person on a questionnaire with
Likert-scale statements, and fit finds with gradient descent the weights that predict from such scores how strongly
people intend to use a system.

Sources, read for this lesson:
- F. D. Davis, "Perceived usefulness, perceived ease of use, and user acceptance of information technology", MIS
  Quarterly 13(3) (1989) 319-340, DOI 10.2307/249008 (a scan of the full paper): perceived usefulness is the degree
  to which a person believes that using a particular system would improve job performance (p. 320, paraphrased);
  "Perceived ease of use, in contrast, refers to the degree to which a person believes that using a particular system
  would be free of effort." (p. 320); Study 1: "A sample of 120 users within IBM Canada's Toronto Development
  Laboratory were given a questionnaire asking them to rate the usefulness and ease of use of two systems available
  there: PROFS electronic mail and the XEDIT file editor." and "Responses were obtained from 112 participants" (p.
  326); Study 2: "The lab study involved 40 voluntary participants who were evening MBA students at Boston
  University." (p. 330), with one hour of hands-on experience with Chart-Master and Pendraw each; six statements per
  belief in the final scales (p. 340), such as "Using CHART-MASTER in my job would enable me to accomplish tasks more
  quickly." and "I would find CHART-MASTER easy to use.", rated on seven steps; Table 9 (p. 332), a regression of
  self-reported usage on both beliefs: Study 1, pooled over 184 ratings, a weight b of .57 for usefulness and .07 for
  ease of use; Study 2, pooled over 80 ratings, .75 and .17; "In both studies, usefulness was significantly more
  strongly linked to usage than was ease of use." (p. 333); "users are often willing to cope with some difficulty of
  use in a system that provides critically needed functionality." (p. 333); "no amount of ease of use can compensate
  for a system that does not perform a useful function." (pp. 333-334); the results fit "an ease of use --> usefulness
  --> usage chain of causality" (p. 334); "the usage measures employed were selfreported as opposed to objectively
  measured" (p. 334, as the scan prints it).
- V. Venkatesh, M. G. Morris, G. B. Davis and F. D. Davis, "User acceptance of information technology: toward a
  unified view", MIS Quarterly 27(3) (2003) 425-478, DOI 10.2307/30036540 (the paper up to about p. 459, and the
  abstract on SSRN): eight models compared, among them "the theory of reasoned action, the technology acceptance
  model" and "the theory of planned behavior"; "Using data from four organizations over a six-month period with three
  points of measurement, the eight models explained between 17 percent and 53 percent of the variance in user
  intentions to use information technology."; UTAUT, "with four core determinants of intention and usage, and up to
  four moderators of key relationships", "found to outperform the eight individual models (adjusted R2 of 69
  percent)" and "confirmed with data from two new organizations with similar results (adjusted R2 of 70 percent)";
  215 people, each measured three times (p. 439); performance expectancy, the degree to which a person believes that
  using the system will help to attain gains in job performance (p. 447, paraphrased); "Effort expectancy is defined
  as the degree of ease associated with the use of the system." (p. 450); social influence, the degree to which a
  person perceives that important others believe that the person should use the new system (p. 451, paraphrased);
  "Facilitating conditions are defined as the degree to which an individual believes that an organizational and
  technical infrastructure exists to support use of the system." (p. 453); "Facilitating conditions will not have a
  significant influence on behavioral intention." (H4a, p. 454): they act on use; the moderators gender, age,
  experience and voluntariness of use (Figure 3, p. 447); "Seven-point scales were used for all of the
  aforementioned constructs' measurement" (p. 438).
- R. Likert, "A technique for the measurement of attitudes", Archives of Psychology No. 140 (1932), 55 pages (the
  record of the Wellcome Collection; the text itself was not read): the five answers "strongly approve; approve ;
  undecided; disapprove; strongly disapprove", as L. W. Ferguson (1941) reports Likert's method (the page of the Mead
  Project), and the scoring "numerical values from 1 to 5 are assigned to each alternative for each statement" in
  R. Likert, S. Roslow and G. Murphy (1934) (the page of the Mead Project).
- L. Cornelissen, C. Egher, V. van Beek, L. Williamson and D. Hommes, "The drivers of acceptance of artificial
  intelligence-powered care pathways among medical professionals: web-based survey study", JMIR Formative Research
  6(6) (2022) e33368, DOI 10.2196/33368 (the paper): "The web-based survey was completed by 67 medical professionals
  in the Netherlands."; "the model explained 75.4% of the variance in the acceptance of AI-powered care pathways";
  "Medical performance expectancy was the most significant predictor of AI-powered care pathway acceptance among
  medical professionals." (a weight of .465).
- R. Zheng, X. Jiang, L. Shen and four more authors, "Investigating clinicians' intentions and influencing
  factors for using an intelligence-enabled diagnostic clinical decision support system in health care systems:
  cross-sectional survey", Journal of Medical Internet Research 27 (2025) e62732, DOI 10.2196/62732 (the paper): "We
  collected a total of 247 questionnaires."; "Performance expectations (β=0.228; P<.001) and perceived risk
  (β=-0.579; P<.001) were both significant predictors of use intention."; "Contrary to expectations, perceived ease
  of use (β=0.108; P=.07) did not have a significant impact on use intention."
- I. Benbasat and H. Barki, "Quo vadis, TAM?", Journal of the Association for Information Systems 8(4) (2007)
  211-218 (the paper): the focus on TAM "has created an illusion of progress in knowledge accumulation" (p. 211), with
  "very little research effort going into investigating what actually makes a system useful" (p. 212).

The quick checks lean on the lessons hai-trust (calibrated trust and appropriate reliance: a made-up driver who
follows an app on 14 of 20 trips, as often as the app is right) and ml-linear-regression-numpy (X @ w + b gives a
prediction for each row of X).

The eight people of the pictures, their answers to the statements and their intentions are made up. Learner text in
the pictures goes through html.escape.
"""
import ast
import copy
import html
import math

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-technology-acceptance"
LANGS = ("en", "nl")
# ======== the course's own scores and fit, and the made-up questionnaire ================================================

def scores(answers):
    a = np.array(answers)
    return a.mean(axis=1)


def fit(X, y, lr, steps):
    X = np.array(X)
    y = np.array(y)
    w = np.zeros(X.shape[1])
    b = 0.0
    for step in range(steps):
        r = y - (X @ w + b)
        grad_w = -2 * (r @ X) / len(y)
        grad_b = -2 * r.mean()
        w = w - lr * grad_w
        b = b - lr * grad_b
    return w, b


# Davis (1989), Table 9: the weights b of a regression of self-reported usage on both beliefs, Study 1 pooled over
# 184 ratings (usefulness, ease of use), and Study 2 pooled over 80 ratings.
DAVIS = (0.57, 0.07)
DAVIS_LAB = (0.75, 0.17)

# The worked example: two systems rated by the same person, (usefulness, ease of use): useful but hard, easy but not
# useful; predicted usage with the weights of Davis's Study 1, without b.
SYSTEMS = [[6, 3], [3, 6]]

# The made-up questionnaire of the pictures: eight people, A to H, each with four statements about how useful a new
# system is and four about how easy it is to use, answered from 1 to 7, and their answer to "I intend to use the
# system in the coming months", from 1 to 7. Ease of use goes along with usefulness, and the intention follows
# usefulness.
PEOPLE = ["A", "B", "C", "D", "E", "F", "G", "H"]
USEFUL = [[3, 3, 2, 2], [5, 5, 6, 5], [7, 7, 7, 5], [7, 6, 6, 5], [4, 5, 5, 5], [5, 6, 5, 3], [1, 1, 1, 1],
          [5, 4, 3, 3]]
EASE = [[3, 2, 3, 3], [7, 7, 6, 7], [5, 6, 6, 6], [7, 7, 5, 5], [5, 4, 4, 5], [5, 5, 6, 6], [2, 2, 2, 1], [2, 1, 1, 2]]
INTENTION = [3, 5, 6, 7, 4, 5, 2, 4]

# The learning rate and the number of steps with which the pictures call fit: enough to settle on these scores.
LR, STEPS = 0.02, 3000


def _columns(*columns) -> list:
    """Scores side by side: a row for each person, a column for each score."""
    return [list(row) for row in zip(*columns)]


def _fits(fn) -> list:
    """The three fits of the picture of Exercise 2: ease of use alone, usefulness alone, and both; the weights of
    each as floats."""
    u, e = [float(v) for v in scores(USEFUL)], [float(v) for v in scores(EASE)]
    out = []
    for X in (_columns(e), _columns(u), _columns(u, e)):
        w, _ = fn(X, list(INTENTION), LR, STEPS)
        out.append([float(v) for v in w])
    return out


def numbers() -> dict:
    """The numbers the text uses."""
    useful, ease = scores(USEFUL), scores(EASE)
    alone_e, alone_u, both = _fits(fit)
    predicted = np.array(SYSTEMS) @ np.array(DAVIS)
    return {
        "useful": [round(float(v), 2) for v in useful],
        "ease": [round(float(v), 2) for v in ease],
        "ease_alone": round(alone_e[0], 2),
        "useful_alone": round(alone_u[0], 2),
        "both": [round(v, 2) for v in both],
        "systems": [round(float(v), 2) for v in predicted],
        "gap": round(float(predicted[0] - predicted[1]), 2),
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
        "tam": "technology acceptance model",
        "tam_caption": "Davis (1989), IBM: weights of a regression of use on both beliefs",
        "useful": "perceived usefulness",
        "ease": "perceived ease of use",
        "use": "use",
        "utaut": "UTAUT",
        "utaut_caption": "Venkatesh and colleagues (2003): four things, and what changes the links",
        "performance": "performance expectancy",
        "effort": "effort expectancy",
        "social": "social influence",
        "conditions": "facilitating conditions",
        "intention": "intention",
        "moderators": "changed by gender, age, experience, voluntary use",
        "alt": "Two diagrams. The technology acceptance model: perceived usefulness and perceived ease of use both point "
               "to use, with weights of 0.57 for usefulness and 0.07 for ease of use in the study of Davis at IBM, "
               "and ease of use also points to usefulness. UTAUT: performance expectancy, effort expectancy and "
               "social influence point to the intention to use, the intention points to use, and facilitating "
               "conditions point to use directly; gender, age, experience and voluntary use change how strong the "
               "links are.",
    },
    "nl": {
        "tam": "technology acceptance model",
        "tam_caption": "Davis (1989), IBM: weights van een regressie van gebruik op beide",
        "useful": "ervaren nut",
        "ease": "ervaren gebruiksgemak",
        "use": "gebruik",
        "utaut": "UTAUT",
        "utaut_caption": "Venkatesh en collega's (2003): vier dingen, en wat de verbanden verandert",
        "performance": "prestatieverwachting",
        "effort": "inspanningsverwachting",
        "social": "sociale invloed",
        "conditions": "faciliterende omstandigheden",
        "intention": "intentie",
        "moderators": "veranderd door gender, leeftijd, ervaring, vrijwillig gebruik",
        "alt": "Twee schema's. Het technology acceptance model: ervaren nut en ervaren gebruiksgemak wijzen allebei "
               "naar gebruik, met weights van 0,57 voor nut en 0,07 voor gebruiksgemak in het onderzoek van Davis bij "
               "IBM, en gebruiksgemak wijst ook naar nut. UTAUT: prestatieverwachting, inspanningsverwachting en "
               "sociale invloed wijzen naar de intentie om te gebruiken, de intentie wijst naar gebruik, en "
               "faciliterende omstandigheden wijzen direct naar gebruik; gender, leeftijd, ervaring en vrijwillig "
               "gebruik veranderen hoe sterk de verbanden zijn.",
    },
}


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


def _circle(x: float, y: float, r: float, fill: str, stroke: str = "none", dash: str = "", width: float = 1.2) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _arrow(x1: float, y1: float, x2: float, y2: float, color: str, width: float = 1.2) -> list:
    """A line from (x1, y1) to (x2, y2) with its head at (x2, y2)."""
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    size = 5.0 + width
    bx, by = x2 - ux * size, y2 - uy * size
    px, py = -uy * size * 0.5, ux * size * 0.5
    return [_line(x1, y1, bx + ux * 0.5, by + uy * 0.5, color, width),
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
            f'style="fill:{color};stroke:none"/>']


def _box(x: float, y: float, w: float, h: float, label: str, color: str) -> list:
    return [_rect(x, y, w, h, "var(--ea-page)", color, rx=3), _t(x + w / 2, y + h / 2 + 3, label, 7.5, 700, color,
                                                                  "middle")]


def idea_picture(lang: str) -> str:
    """Two diagrams in ink: the technology acceptance model with the weights of Davis's Study 1, and UTAUT with its
    four things, the intention and use."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["tam"], 8.5, 700, ink), _t(8, 26, w["tam_caption"], 7, 600, ink2)]
    parts += _box(8, 38, 116, 20, w["useful"], ink) + _box(8, 84, 116, 20, w["ease"], ink)
    parts += _box(238, 61, 84, 20, w["use"], ink)
    parts += _arrow(66, 84, 66, 59, ink2)
    parts += _arrow(125, 50, 237, 68, ink, 2.6) + _arrow(125, 92, 237, 75, ink2, 0.8)
    parts += [_t(178, 51, _num(DAVIS[0], lang), 8, 700, ink, "middle"),
              _t(178, 96, _num(DAVIS[1], lang), 8, 700, ink2, "middle")]
    parts += [_t(8, 130, w["utaut"], 8.5, 700, ink), _t(8, 142, w["utaut_caption"], 7, 600, ink2)]
    left = [w["performance"], w["effort"], w["social"], w["conditions"]]
    for k, label in enumerate(left):
        parts += _box(8, 152 + 24 * k, 124, 18, label, ink)
    parts += _box(170, 176, 66, 18, w["intention"], ink) + _box(256, 200, 66, 18, w["use"], ink)
    for k in range(3):
        parts += _arrow(133, 161 + 24 * k, 169, 182 + 3 * (k - 1), ink2)
    parts += _arrow(237, 188, 262, 199, ink2) + _arrow(133, 233, 255, 212, ink2)
    parts.append(_t(8, 260, w["moderators"], 7, 600, ink3))
    return _svg(268, w["alt"], parts)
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


# ======== the pictures of the learner's own scores and fit ==============================================================

YOURS_TEXT = {
    "en": {
        "scores": {
            "title": "Your scores() for eight made-up people",
            "intro": "Eight made-up people, A to H, answered four statements about how useful a new system is and four "
                     "about how easy it is to use, each from 1 to 7. A small dot is an answer. The thick line is your "
                     "`scores` for each person, with the number beside it.",
            "none": "As soon as your `scores` gives a number for each of the eight people, the lines appear here.",
            "right": "Right: H finds the system hard to use, 1.5, but fairly useful, 3.75. B finds it the easiest to "
                     "use, 6.75, but C finds it the most useful, 6.5. Do the two scores of a person go together?",
            "off": "Your lines differ from the course where a dashed line sits beside them. Do you take the mean of "
                   "the four answers in each row?",
            "elsewhere": "For these eight people, your `scores` gives the same as the course. The check tries other "
                         "cases too: what does the check say there?",
        },
        "fit": {
            "title": "Your fit() on the scores of eight made-up people",
            "intro": "The intentions of the eight made-up people, from 1 to 7, predicted three times with your "
                     "`fit`: from ease of use alone, from usefulness alone, and from both scores at once, with "
                     "`lr` at 0.02 and 3000 steps. The bars are the weights your `fit` finds.",
            "none": "As soon as your `fit` gives a weight for each score, and `b`, the bars appear here.",
            "right": "Right: on its own, ease of use gets a weight of 0.62, since the people who find the system easy "
                     "also tend to find it useful. With usefulness in the model as well, the weight of ease of use "
                     "drops to 0.04, as in the study of Davis. Which of the two would you work on first?",
            "off": "Your bars differ from the course where a dashed outline sits beside them. Is your `r` the "
                   "intentions minus the predictions of the model, for every person at once?",
            "elsewhere": "For these scores, your `fit` gives the same as the course. The check tries other cases "
                         "too: what does the check say there?",
        },
        "useful": "usefulness, 4 statements",
        "ease": "ease of use, 4 statements",
        "weight": "weight",
        "alone": "alone",
        "both": "both at once",
        "rows": ["ease of use", "usefulness", "usefulness", "ease of use"],
        "alt_scores": "your scores per person, usefulness and ease of use: {values}",
        "alt_fit": "your weights: {values}",
    },
    "nl": {
        "scores": {
            "title": "Je scores() voor acht verzonnen mensen",
            "intro": "Acht verzonnen mensen, A tot en met H, gaven antwoord op vier stellingen over hoe nuttig een "
                     "nieuw systeem is en vier over hoe makkelijk het systeem in het gebruik is, elk van 1 tot 7. Een "
                     "kleine stip is een antwoord. Het dikke streepje is je `scores` per persoon, met het getal "
                     "ernaast.",
            "none": "Zodra je `scores` voor elk van de acht mensen een getal geeft, verschijnen hier de streepjes.",
            "right": "Goed: H vindt het systeem moeilijk in het gebruik, 1,5, maar redelijk nuttig, 3,75. B vindt het "
                     "systeem het makkelijkst, 6,75, maar C vindt het systeem het nuttigst, 6,5. Gaan de twee scores van een "
                     "persoon samen op?",
            "off": "Je streepjes wijken af van de course waar een gestippeld streepje naast staat. Neem je het "
                   "gemiddelde van de vier antwoorden in elke rij?",
            "elsewhere": "Voor deze acht mensen geeft je `scores` hetzelfde als de course. De check probeert ook "
                         "andere gevallen: wat zegt de check daar?",
        },
        "fit": {
            "title": "Je fit() op de scores van acht verzonnen mensen",
            "intro": "De intenties van de acht verzonnen mensen, van 1 tot 7, drie keer voorspeld met je `fit`: uit "
                     "alleen het gebruiksgemak, uit alleen het nut, en uit beide scores tegelijk, met `lr` op 0,02 en "
                     "3000 stappen. De balken zijn de weights van je `fit`.",
            "none": "Zodra je `fit` een weight voor elke score geeft, en `b`, verschijnen hier de balken.",
            "right": "Goed: als enige score krijgt het gebruiksgemak een weight van 0,62, omdat wie het systeem "
                     "makkelijk vindt, het meestal ook nuttig vindt. Met het nut ook in het model zakt de "
                     "weight van het gebruiksgemak naar 0,04, net als in het onderzoek van Davis. Aan welke van de "
                     "twee zou je als eerste werken?",
            "off": "Je balken wijken af van de course waar een gestippelde rand naast een balk staat. Is je `r` de "
                   "intenties min de voorspellingen van het model, voor iedereen tegelijk?",
            "elsewhere": "Voor deze scores geeft je `fit` hetzelfde als de course. De check probeert ook andere "
                         "gevallen: wat zegt de check daar?",
        },
        "useful": "nut, 4 stellingen",
        "ease": "gebruiksgemak, 4 stellingen",
        "weight": "weight",
        "alone": "alleen",
        "both": "beide tegelijk",
        "rows": ["gebruiksgemak", "nut", "nut", "gebruiksgemak"],
        "alt_scores": "je scores per persoon, nut en gebruiksgemak: {values}",
        "alt_fit": "je weights: {values}",
    },
}


def _number(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_)) \
        and math.isfinite(float(v))


def _checked_scores(fn):
    """fn, stopping with an error when it does not give a number for each row of answers; the numbers as floats."""
    def run_(answers):
        with np.errstate(all="ignore"):
            v = fn(copy.deepcopy(answers))
        if not isinstance(v, (list, tuple, np.ndarray)) or np.ndim(v) != 1 or len(v) != len(answers) \
                or not all(_number(x) for x in v):
            raise ValueError("not a number for each person")
        return [float(x) for x in v]
    return run_


def _checked_fit(fn):
    """fn, stopping with an error when it does not give the weights, one for each column, and b; the weights as
    floats."""
    def run_(X, y, lr, steps):
        with np.errstate(all="ignore"):
            v = fn(copy.deepcopy(X), list(y), lr, steps)
        if not isinstance(v, (list, tuple)) or len(v) != 2 or not _number(v[1]):
            raise ValueError("not the weights and b")
        weights = v[0]
        if not isinstance(weights, (list, tuple, np.ndarray)) or np.ndim(weights) != 1 \
                or len(weights) != len(X[0]) or not all(_number(x) for x in weights):
            raise ValueError("not a weight for each score")
        return [float(x) for x in weights], float(v[1])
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


def _shown_number(v: float, lang: str, digits: int = 2) -> str:
    shown = _num(round(v, digits), lang)
    return _num(float(f"{v:.2g}"), lang) if len(shown) > 6 else shown


_PANELS = (30.0, 188.0)   # where the step 1 of each panel sits; 16 points for each step up to 7


def _answer_x(left: float, v: float) -> float:
    return left + 16.0 * (min(max(v, 0.6), 7.4) - 1)


def _answer_dots(left: float, y: float, answers: list, color: str) -> list:
    """The answers of one person as small dots on the steps 1 to 7, side by side where they are the same."""
    parts = []
    for v in sorted(set(answers)):
        n = answers.count(v)
        for j in range(n):
            parts.append(_circle(_answer_x(left, v) + (j - (n - 1) / 2) * 3.6, y, 1.5, color))
    return parts


def scores_svg(mine: list, want: list, lang: str) -> tuple:
    """For each made-up person, the answers to the statements about usefulness and about ease of use as dots, and the
    learner's score as a thick line with its number, the course's dashed where it differs; True when anything
    differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    off = any(_differs(m, w_) for m, w_ in zip(mine, want))
    color = loss if off else pred
    parts = [_t(_PANELS[0], 14, words_["useful"], 7, 700, ink2), _t(_PANELS[1], 14, words_["ease"], 7, 700, ink2)]
    last = 32.0 + 16.0 * (len(PEOPLE) - 1)
    for k, name in enumerate(PEOPLE):
        y = 32.0 + 16.0 * k
        parts.append(_t(8, y + 3, name, 7.5, 700, ink2))
        for left, answers, got, course in zip(_PANELS, (USEFUL, EASE), mine, want):
            parts += [_line(left, y, left + 96, y, ink3, 0.6)] + _answer_dots(left, y, answers[k], ink2)
            if abs(got[k] - course[k]) > 1e-6:
                x = _answer_x(left, course[k])
                parts.append(_line(x, y - 6, x, y + 6, ink2, 1.0, "2 1.5"))
            x = _answer_x(left, got[k])
            parts += [_line(x, y - 6, x, y + 6, color, 2.2),
                      _t(left + 109, y + 3, _shown_number(got[k], lang), 7, 700, color)]
    for left in _PANELS:
        for v in (1, 4, 7):
            parts.append(_t(_answer_x(left, v), last + 16, str(v), 7, 600, ink2, "middle"))
    values = "; ".join(f"{name}: {_shown_number(u, lang)} {_shown_number(e, lang)}"
                       for name, u, e in zip(PEOPLE, mine[0], mine[1]))
    return _svg(last + 22, words_["alt_scores"].format(values=values), parts), off


_W_ZERO, _W_SCALE = 150.0, 130.0


def _weight_x(v: float) -> float:
    return _W_ZERO + _W_SCALE * min(max(v, -0.3), 1.05)


def fit_svg(mine: list, want: list, lang: str) -> tuple:
    """The weights of the three fits as bars from the zero line: ease of use alone, usefulness alone, and both at
    once; the course's dashed where they differ; True when anything differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    flat_mine = [mine[0][0], mine[1][0], mine[2][0], mine[2][1]]
    flat_want = [want[0][0], want[1][0], want[2][0], want[2][1]]
    off = _differs(flat_mine, flat_want)
    color = loss if off else pred
    parts = [_t(_W_ZERO, 12, words_["weight"], 7, 700, ink2, "middle"),
             _t(8, 30, words_["alone"], 7.5, 700, ink2), _t(8, 82, words_["both"], 7.5, 700, ink2)]
    ys = [38.0, 54.0, 90.0, 106.0]
    for y, label, got, course in zip(ys, words_["rows"], flat_mine, flat_want):
        parts.append(_t(_W_ZERO - 8, y + 7, label, 7, 600, ink2, "end"))
        left, right = sorted((_W_ZERO, _weight_x(got)))
        parts.append(_rect(left, y, right - left, 9, color, "none", rx=1))
        if abs(got - course) > 1e-6:
            lo, hi = sorted((_W_ZERO, _weight_x(course)))
            parts.append(_rect(lo, y, hi - lo, 9, "none", ink2, "2 1.5", rx=1))
        parts.append(_t(326, y + 7.5, _shown_number(got, lang), 8, 700, color, "end"))
    parts.append(_line(_W_ZERO, 18, _W_ZERO, 122, ink3, 0.8))
    for v in (0, 0.5, 1):
        parts.append(_t(_weight_x(v), 134, _num(v, lang), 7, 600, ink2, "middle"))
    labels = [f"{words_['alone']} {words_['rows'][0]}", f"{words_['alone']} {words_['rows'][1]}",
              f"{words_['both']} {words_['rows'][2]}", f"{words_['both']} {words_['rows'][3]}"]
    values = "; ".join(f"{label}: {_shown_number(v, lang)}" for label, v in zip(labels, flat_mine))
    return _svg(140, words_["alt_fit"].format(values=values), parts), off


def scores_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["scores"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [_checked_scores(fn)(USEFUL), _checked_scores(fn)(EASE)])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [[float(v) for v in scores(USEFUL)], [float(v) for v in scores(EASE)]]
    svg, off = scores_svg(got, want, lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, scores))
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def fit_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["fit"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: _fits(lambda *a: _checked_fit(fn)(*a)))
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = _fits(fit)
    svg, off = fit_svg(got, want, lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, fit))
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

def _plain_number(x) -> str:
    """A number the way Python shows it, rounded to 4 decimals: `0.5`, `1.0`, and a huge one as `4.2e+18`."""
    x = float(x)
    if not math.isfinite(x) or abs(x) >= 1e6:
        return f"{x:.3g}"
    return repr(round(x, 4) + 0.0)


def _shown(v) -> str:
    """A value in a check message: numbers rounded to 4 decimals, an array as a list, and the weights and b of fit
    as `([0.5], 0.0)`."""
    if type(v) is tuple:
        return "(" + ", ".join(_shown(x) for x in v) + ")"
    if isinstance(v, (list, np.ndarray)):
        return "[" + ", ".join(_shown(x) for x in v) + "]"
    if _number(v) or isinstance(v, (float, np.floating)):
        return _plain_number(v)
    return check._as_python(v)


_IMPORT = "import numpy as np\n\n\n"


# exercise 1: scores
def _sg(fill: str) -> str:
    return _IMPORT + "def scores(answers):\n    a = np.array(answers)\n" + f"    return {fill}\n"


_S_START = _sg("...")
_S = _sg("a.mean(axis=1)")
_S_COLUMNS = _sg("a.mean(axis=0)")
_S_ALL = _sg("a.mean()")
_S_SUM = _sg("a.sum(axis=1)")
_S_FOUR = _sg("a.sum(axis=1) / 4")


# exercise 2: fit
_FIT_HEAD = (_IMPORT + "def fit(X, y, lr, steps):\n    X = np.array(X)\n    y = np.array(y)\n"
             "    w = np.zeros(X.shape[1])\n    b = 0.0\n    for step in range(steps):\n")
_FIT_TAIL = ("        grad_w = -2 * (r @ X) / len(y)\n        grad_b = -2 * r.mean()\n        w = w - lr * grad_w\n"
             "        b = b - lr * grad_b\n    return w, b\n")


def _fg(fill: str) -> str:
    return _FIT_HEAD + f"        r = {fill}\n" + _FIT_TAIL


_F_START = _fg("...")
_F = _fg("y - (X @ w + b)")
_F_SIGN = _fg("(X @ w + b) - y")
_F_PRED = _fg("X @ w + b")
_F_Y = _fg("y")
_F_NO_B = _fg("y - X @ w")

_S_VISIBLE = [([[7, 6, 6, 5], [2, 3, 1, 2]],), ([[4, 4, 5, 5], [7, 7, 7, 7], [1, 2, 2, 1]],), ([[3, 5, 4, 6]],)]
_F_VISIBLE = [([[2], [0], [-2]], [1, 0, -1], 0.1, 100), ([[1, 1], [-1, 0], [0, -1]], [2, -1, -1], 0.1, 500),
              ([[2, 1], [-2, -1], [0, 1], [0, -1]], [2, -2, 0, 0], 0.1, 500)]


def _survey(*columns) -> list:
    """The made-up scores of the pictures as rows: one column for each list of answers."""
    return _columns(*[[float(v) for v in scores(c)] for c in columns])


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "scores": FunctionBox(
        name="scores",
        function="scores",
        start=_S_START,
        solution=_S,
        visible=_S_VISIBLE,
        hidden=[([[7, 6, 7, 6, 5, 7], [2, 3, 2, 1, 2, 2], [4, 4, 4, 4, 4, 4]],), ([[1, 2, 1], [5, 4, 5]],),
                ([[5, 5, 5, 5]],), (copy.deepcopy(USEFUL),), (copy.deepcopy(EASE),)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=scores_picture,
        mistakes=[
            Mistake("columns", wrong=_S_COLUMNS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: a mean for each statement, down the "
                       "columns, and the check expects one for each person. Which direction of `a` holds the "
                       "answers of one person?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: een gemiddelde per stelling, langs de "
                       "kolommen, en de check verwacht er één per persoon. In welke richting van `a` staan de "
                       "antwoorden van één persoon?"),
            Mistake("all", wrong=_S_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: one mean over all the answers of all "
                       "the people together. How do you get one number for each person?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: één gemiddelde over alle antwoorden van "
                       "alle mensen samen. Hoe krijg je één getal per persoon?"),
            Mistake("sum", wrong=_S_SUM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the sum of the answers of each person. "
                       "Likert added the answers up, but here the score stays on the same steps as the answers, from "
                       "1 to 7. Which number for each person does that?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: de som van de antwoorden per persoon. "
                       "Likert telde de antwoorden op, maar hier blijft de score op dezelfde stappen als de "
                       "antwoorden, van 1 tot 7. Welk getal per persoon doet dat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the scale score of each person: the mean of the answers in the "
                            "row of that person.",
                      "nl": "Vervang de `...` door de score van elke persoon: het gemiddelde van de antwoorden in de "
                            "rij van de persoon."},
            "arguments": _args_text("answers", {"en": "a list of rows of answers",
                                                "nl": "een lijst met rijen antwoorden"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Do you take the mean of each row "
                            "of `a`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neem je het gemiddelde van elke rij "
                            "van `a`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, each person answered six statements. Does your function count the "
                             "statements, or does it count on four?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier gaf elke persoon antwoord op zes stellingen. Telt je "
                             "functie de stellingen, of gaat je functie uit van vier?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: who finds the system hard to use, but fairly "
                              "useful?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wie vindt het systeem moeilijk in het "
                              "gebruik, maar redelijk nuttig?"},
        },
    ),
    "fit": FunctionBox(
        name="fit",
        function="fit",
        start=_F_START,
        solution=_F,
        visible=_F_VISIBLE,
        hidden=[([[6], [4], [2]], [6, 5, 4], 0.02, 3000), ([[2], [0], [-2]], [1, 0, -1], 0.1, 1),
                ([[7, 6], [5, 5], [2, 3], [4, 6]], [6, 5, 2, 4], 0.02, 3000),
                (_survey(USEFUL, EASE), list(INTENTION), LR, STEPS), (_survey(EASE), list(INTENTION), LR, STEPS)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=fit_picture,
        mistakes=[
            Mistake("sign", wrong=_F_SIGN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the weights run off. Your `r` is the "
                       "predictions minus the intentions, so with these slopes every step goes uphill. Which comes "
                       "first in a residual?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: de weights schieten weg. Je `r` is de "
                       "voorspellingen min de intenties, en met deze hellingen gaat elke stap bergop. Wat komt eerst "
                       "in een residu?"),
            Mistake("prediction", wrong=_F_PRED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: nothing moves. Your `r` is the "
                       "prediction itself, and with `w` and `b` at 0, the prediction is 0 for everyone. What should "
                       "the prediction be compared with?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: niets beweegt. Je `r` is de voorspelling "
                       "zelf, en met `w` en `b` op 0 is de voorspelling 0 voor iedereen. Waarmee moet de "
                       "voorspelling vergeleken worden?"),
            Mistake("intentions", wrong=_F_Y,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `r` is the intentions alone, so "
                       "every step pushes the same way and the weights keep growing. What should come off the "
                       "intentions?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `r` is alleen de intenties, en zo duwt "
                       "elke stap dezelfde kant op en blijven de weights groeien. Wat moet er van de intenties af?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the residuals `r`: the intention of each person minus the "
                            "prediction of the model for that person.",
                      "nl": "Vervang de `...` door de residuen `r`: de intentie van elke persoon min de voorspelling "
                            "van het model voor de persoon."},
            "arguments": _args_text("X, y, lr, steps",
                                    {"en": "the scores, the intentions, a learning rate and a number of steps",
                                     "nl": "de scores, de intenties, een learning rate en een aantal stappen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is `r` the intentions `y` minus the "
                            "predictions of the model, for every person at once?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is `r` de intenties `y` min de "
                            "voorspellingen van het model, voor iedereen tegelijk?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the scores run from 1 to 7, and the best `b` is not 0. Does your "
                             "prediction use `b`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier lopen de scores van 1 tot 7, en de beste `b` is niet 0. "
                             "Gebruikt je voorspelling `b`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: what happens to the weight of ease of use once "
                              "usefulness is in the model too?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wat gebeurt er met de weight van het "
                              "gebruiksgemak zodra het nut ook in het model zit?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["scores", "fit", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("scores", _S_START, "empty", None),
    ("scores", "", "empty", None),
    ("scores", _S, "correct", None),
    ("scores", _sg("np.mean(a, axis=1)"), "correct", None),
    ("scores", _sg("a.mean(1)"), "correct", None),
    ("scores", _sg("a.sum(axis=1) / a.shape[1]"), "correct", None),
    ("scores", _sg("[sum(row) / len(row) for row in answers]"), "correct", None),
    ("scores", _S_COLUMNS, "wrong", "columns"),
    ("scores", _sg("np.mean(a, axis=0)"), "wrong", "columns"),
    ("scores", _S_ALL, "wrong", "all"),
    ("scores", _sg("np.mean(a)"), "wrong", "all"),
    ("scores", _S_SUM, "wrong", "sum"),
    ("scores", _sg("np.sum(a, axis=1)"), "wrong", "sum"),
    ("scores", _S_FOUR, "almost", None),
    ("scores", _sg("a.sum(axis=1) * 0.25"), "almost", None),
    ("scores", _sg("0"), "wrong", None),
    ("scores", _sg("a.mean(axis=1))"), "error", None),
    ("scores", _S.replace("def scores(answers):", "def scores(answers, n):"), "error", "arguments"),
    ("scores", _S.replace("    return ", "    if len(answers) == -1:\n        return "), "wrong", "unreached"),
    ("scores", _S.replace("return", "answer ="), "wrong", "no-return"),
    ("scores", _S.replace("    return ", "    print(a)\n    answer = "), "wrong", "prints"),
    ("scores", _S.replace("    a = np.array(answers)\n", "    a = np.array(answers)\n    more = ...\n"), "wrong",
     "dots-left"),
    ("scores", "x = 1\n", "wrong", "no-function"),
    ("fit", _F_START, "empty", None),
    ("fit", "", "empty", None),
    ("fit", _F, "correct", None),
    ("fit", _fg("y - X @ w - b"), "correct", None),
    ("fit", _fg("-(X @ w + b - y)"), "correct", None),
    ("fit", _fg("y - (np.dot(X, w) + b)"), "correct", None),
    ("fit", _F_SIGN, "wrong", "sign"),
    ("fit", _fg("X @ w + b - y"), "wrong", "sign"),
    ("fit", _F_PRED, "wrong", "prediction"),
    ("fit", _F_Y, "wrong", "intentions"),
    ("fit", _F_NO_B, "almost", None),
    ("fit", _fg("y - X @ w + b"), "almost", None),
    ("fit", _fg("y - 1"), "wrong", None),
    ("fit", _fg("y - (w @ X + b)"), "error", None),
    ("fit", _fg("y - (X @ w + b))"), "error", None),
    ("fit", _F.replace("def fit(X, y, lr, steps):", "def fit(X, y, lr):"), "error", "arguments"),
    ("fit", _F.replace("    return w, b", "    if len(y) == -1:\n        return w, b"), "wrong", "unreached"),
    ("fit", _F.replace("    return w, b", "    answer = w, b"), "wrong", "no-return"),
    ("fit", _F.replace("    return w, b", "    print(w, b)\n    answer = w, b"), "wrong", "prints"),
    ("fit", _F.replace("    b = 0.0\n", "    b = 0.0\n    more = ...\n"), "wrong", "dots-left"),
    ("fit", "x = 1\n", "wrong", "no-function"),
]
