# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-design-guidelines: missing counts, for each phase of a review, how many guidelines an AI
product misses, and share gives the share of the guidelines that apply which a product follows.

Sources, read for this lesson:
- S. Amershi and others, "Guidelines for Human-AI Interaction", CHI 2019, Glasgow, ACM, 13 pages, DOI
  10.1145/3290605.3300233, read in the camera-ready copy on microsoft.com: "we obtained 168 potential AI design
  guidelines" (the introduction says "over 150 AI-related design recommendations"); "Filtering reduced our set of
  concepts to 20."; an internal evaluation ended "revising the set down to 18."; "We organized the guidelines into
  four top-level categories based on when during the user's interaction they applied": Initially, During
  interaction, When wrong and Over time; Table 1 lists the 18, among them "Make clear what the system can do", "Make
  clear how well the system can do what it can do" ("Help the user understand how often the AI system may make
  mistakes."), "Time services based on context", "Match relevant social norms", "Mitigate social biases", "Support
  efficient dismissal", "Support efficient correction", "Make clear why the system did what it did", "Learn from
  user behavior", "Update and adapt cautiously" and "Notify users about changes". A user study with "49 HCI
  practitioners" tested the guidelines on "20 popular AI-infused products" in 10 categories, among them navigation,
  music recommenders, email and voice assistants, each guideline on a scale from "clearly violated" to "clearly
  applied", or "does not apply": "participants identified 785 examples of the 18 guidelines, after the adjustments
  ...: 313 applications, 277 violations, 89 neutrals ..., and 106 instances of 'does not apply'." "Guideline 11 ...
  had one of the highest number of violations." "Guidelines 3, 5, and 6 had the highest number of 'does not apply'
  ratings." A voice assistant that broke guideline 1: "When [the assistant] was invoked verbally...I was not given
  any indication of what commands I could request." A navigation app that applied guideline 11: "The route chosen by
  the app was made based on the Fastest Route, which is shown in the subtext." The discussion: "We anticipate
  situations where there will be interactions and trade-offs in attempts to employ several of the guidelines." and
  "some guidelines do not directly apply to AI systems that lack graphical user interfaces (e.g., voice-based virtual
  assistants and activity trackers)."
- Google PAIR, People + AI Guidebook, pair.withgoogle.com/guidebook-v2 (CC BY-NC-SA 4.0, quoted only): "Originally
  launched in 2019, they've been updated with new insights."; six chapters: User Needs + Defining Success, Data
  Collection + Evaluation, Mental Models, Explainability + Trust, Feedback + Control, Errors + Graceful Failure; from
  the chapter Mental Models: "Mental models help set expectations for what a product can and can't do." and "Be
  up-front about what your product can and can't do the first time the user interacts with it."
- Microsoft HAX Toolkit, microsoft.com/en-us/haxtoolkit: "The HAX Toolkit is for teams building user-facing AI
  products."; its parts are the Guidelines for Human-AI Interaction, a design library, a playbook, and the HAX Workbook:
  "Work together with your team to prioritize which Guidelines to implement in your product." The page does not
  spell out the name HAX.

The quick checks lean on the lesson hai-mental-models (the News Feed users who blamed their friends, and the gulf of
execution). The four products and all their answers are made up; the study's products are not named here. Learner
text in the pictures goes through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-design-guidelines"
LANGS = ("en", "nl")
# ======== the course's own functions and the made-up data ================================================================

def missing(review):
    """For each phase of a review, how many of its guidelines the product misses: the answers that are "no"."""
    counts = {}
    for phase, answers in review.items():
        counts[phase] = 0
        for answer in answers:
            if answer == "no":
                counts[phase] = counts[phase] + 1
    return counts


def share(answers):
    """The share of the guidelines that apply which the product follows: the "yes" answers out of the "yes" and "no"
    answers; an answer "n/a" (does not apply) counts in neither."""
    yes = 0
    no = 0
    for answer in answers:
        if answer == "yes":
            yes += 1
        if answer == "no":
            no += 1
    return yes / (yes + no)


# The 18 guidelines of Amershi and others (2019), by number, in their four phases.
PHASES = {"initially": [1, 2], "during": [3, 4, 5, 6], "when wrong": [7, 8, 9, 10, 11],
          "over time": [12, 13, 14, 15, 16, 17, 18]}

# Four made-up AI products, each walked along the 18 guidelines: for each phase, one answer per guideline, in the
# order of their numbers. "yes": the product applies it; "no": the product misses it; "n/a": it does not apply.
PRODUCTS = {
    "mail": {"initially": ["yes", "no"], "during": ["yes", "yes", "yes", "yes"],
             "when wrong": ["yes", "yes", "yes", "no", "no"],
             "over time": ["yes", "no", "yes", "yes", "no", "yes", "no"]},
    "route": {"initially": ["yes", "yes"], "during": ["yes", "yes", "n/a", "yes"],
              "when wrong": ["yes", "yes", "yes", "yes", "yes"],
              "over time": ["yes", "no", "no", "n/a", "no", "no", "yes"]},
    "speaker": {"initially": ["no", "no"], "during": ["yes", "n/a", "n/a", "yes"],
                "when wrong": ["yes", "yes", "no", "yes", "no"],
                "over time": ["yes", "yes", "n/a", "no", "n/a", "no", "no"]},
    "music": {"initially": ["yes", "no"], "during": ["yes", "yes", "n/a", "no"],
              "when wrong": ["yes", "yes", "no", "n/a", "yes"],
              "over time": ["yes", "n/a", "no", "yes", "no", "yes", "no"]},
}

# What the study of Amershi and others (2019) counted.
STUDY = {"start": 168, "after_filtering": 20, "guidelines": 18, "people": 49, "products": 20, "categories": 10,
         "examples": 785, "applied": 313, "violated": 277, "neutral": 89, "not_apply": 106}


def all_answers(review) -> list:
    """The answers of a review in one list, phase after phase."""
    return [a for answers in review.values() for a in answers]


def numbers() -> dict:
    """The numbers the text uses."""
    tally = {key: {a: all_answers(r).count(a) for a in ("yes", "no", "n/a")} for key, r in PRODUCTS.items()}
    return {
        "missing": {key: missing(r) for key, r in PRODUCTS.items()},
        "share": {key: round(share(all_answers(r)), 4) for key, r in PRODUCTS.items()},
        "of_all": {key: round(tally[key]["yes"] / 18, 4) for key in PRODUCTS},
        "tally": tally,
        "phase_total": {phase: sum(missing(r)[phase] for r in PRODUCTS.values()) for phase in PHASES},
        "example": PRODUCTS["mail"]["when wrong"].count("no"),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:600px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "title": "18 guidelines in four phases",
        "caption": "after Amershi and others (2019), in short",
        "time": "a person's time with the product",
        "phases": {"initially": "initially", "during": "during interaction", "when wrong": "when wrong",
                   "over time": "over time"},
        "count": "{n} guidelines",
        "keys": {"initially": ["what it can do", "and how well"], "during": ["the right moment", "social norms, no bias"],
                 "when wrong": ["dismiss, correct", "and say why"], "over time": ["learn with care", "tell what changes"]},
        "alt": "Along a person's time with an AI product, after Amershi and others (2019): initially, guidelines 1 and "
               "2, such as making clear what the system can do and how well; during interaction, guidelines 3 to 6, "
               "such as the right moment and social norms; when wrong, guidelines 7 to 11, such as easy dismissal and "
               "correction, and saying why; over time, guidelines 12 to 18, such as learning with care and telling "
               "users what changes.",
    },
    "nl": {
        "title": "18 richtlijnen in vier fasen",
        "caption": "naar Amershi en anderen (2019), kort",
        "time": "de tijd die iemand met het product werkt",
        "phases": {"initially": "aan het begin", "during": "tijdens gebruik", "when wrong": "bij een fout",
                   "over time": "na verloop van tijd"},
        "count": "{n} richtlijnen",
        "keys": {"initially": ["wat het kan", "en hoe goed"], "during": ["het goede moment", "normen, geen bias"],
                 "when wrong": ["negeren, verbeteren", "en zeggen waarom"],
                 "over time": ["voorzichtig leren", "melden wat verandert"]},
        "alt": "Langs de tijd die iemand met een AI-product werkt, naar Amershi en anderen (2019): aan het begin de "
               "richtlijnen 1 en 2, zoals duidelijk maken wat het systeem kan en hoe goed; tijdens gebruik de "
               "richtlijnen 3 tot en met 6, zoals het goede moment en sociale normen; bij een fout de richtlijnen 7 "
               "tot en met 11, zoals makkelijk negeren en verbeteren, en zeggen waarom; na verloop van tijd de "
               "richtlijnen 12 tot en met 18, zoals voorzichtig leren en melden wat er verandert.",
    },
}


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


def _arrow(x1: float, y1: float, x2: float, y2: float, color: str, width: float = 1.2) -> list:
    """A line from (x1, y1) to (x2, y2) with its head at (x2, y2)."""
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    size = 4.0 + width
    bx, by = x2 - ux * size, y2 - uy * size
    px, py = -uy * size * 0.5, ux * size * 0.5
    return [_line(x1, y1, bx + ux * 0.5, by + uy * 0.5, color, width),
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
            f'style="fill:{color};stroke:none"/>']


def _range(numbers_: list) -> str:
    return f"{numbers_[0]}–{numbers_[-1]}"


def idea_picture(lang: str) -> str:
    """In ink, after Amershi and others (2019): the four phases of a person's time with an AI product, each a box with
    a square for each of its guidelines, and below it what its guidelines ask, in short."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3, inset = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-inset)"
    parts = [_t(8, 14, w["title"], 8.5, 700, ink), _t(8, 25, w["caption"], 6.5, 600, ink2)]
    # the time a person spends with the product
    parts.append(_t(14, 38, w["time"], 6.5, 600, ink2))
    parts += _arrow(14, 43, 316, 43, ink3, 1.0)
    width, gap, y = 71.0, 6.0, 50.0
    for k, (phase, numbers_) in enumerate(PHASES.items()):
        x = 14 + k * (width + gap)
        parts += [_rect(x, y, width, 40, inset, ink, rx=3),
                  _t(x + 5, y + 11, w["phases"][phase], 6.5, 700, ink),
                  _t(x + width - 5, y + 34, _range(numbers_), 6, 700, ink, "end")]
        parts += [_rect(x + 5 + j * 8.5, y + 17, 6, 6, ink2, rx=1) for j in range(len(numbers_))]
        parts.append(_t(x + 5, y + 34, w["count"].format(n=len(numbers_)), 6, 600, ink2))
        for j, line_ in enumerate(w["keys"][phase]):
            parts.append(_t(x + 2, y + 52 + 9 * j, line_, 6, 600, ink2))
    return _svg(y + 72, w["alt"], parts)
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


# ======== the pictures of the learner's own missing and share ============================================================

YOURS_TEXT = {
    "en": {
        "missing": {
            "title": "Your missing() for four made-up AI products",
            "intro": "Four made-up AI products, each walked along the 18 guidelines. Each square is one guideline, from "
                     "1 on the left to 18 on the right, in its phase: filled where the product applies it, open where "
                     "the product misses it, and a dash where it does not apply. The bar under each phase is what your "
                     "`missing` counts there.",
            "none": "As soon as your `missing` gives a dict of counts for each review, the bars appear here.",
            "right": "Right: each product misses the most over time, 13 of the 28 guidelines of that phase together. "
                     "The voice assistant misses both guidelines of the start: what it can do, and how well. Which "
                     "phase would you fix first in each product?",
            "off": "Your bars differ from the dashed bars of the course. Does your `missing` count each answer "
                   "`\"no\"` in the phase where it stands, one more at each `\"no\"`?",
            "odd": "Your `missing` gives counts that are not whole numbers from 0 up, or phases that are not in the "
                   "review. What should the count of a phase be before its first `\"no\"`?",
            "elsewhere": "For these four products, your `missing` gives the same as the course. The check tries other "
                         "reviews too: what does the check say there?",
        },
        "share": {
            "title": "Your share() for the same four products",
            "intro": "For each product, the bar is what your `share` gives for all 18 of its answers: the share of the "
                     "guidelines that apply which the product follows. The counts below it say how many answers are "
                     "`\"yes\"`, `\"no\"` and `\"n/a\"`.",
            "none": "As soon as your `share` gives one number for each product, the bars appear here.",
            "right": "Right: the navigation app follows 0.75 of the guidelines that apply to it, the email replies "
                     "0.67, the playlists 0.6 and the voice assistant 0.5. Divided by all 18, the voice assistant "
                     "would get 0.39, since 4 of its 18 guidelines do not apply. Would you choose between two products "
                     "by this one number?",
            "off": "Your bars differ from the dashed bars of the course. Does your `share` leave out the answers "
                   "`\"n/a\"`, and divide `yes` by the guidelines that do apply?",
            "odd": "Your `share` gives values outside the range from 0 to 1. A share runs from 0, nothing followed, to "
                   "1, everything followed: what do you divide by?",
            "elsewhere": "For these four products, your `share` gives the same as the course. The check tries other "
                         "answers too: what does the check say there?",
        },
        "products": {"mail": "email replies", "route": "navigation", "speaker": "voice assistant",
                     "music": "playlists"},
        "phases": {"initially": "initially", "during": "during", "when wrong": "when wrong", "over time": "over time"},
        "legend": {"yes": "applied", "no": "missing", "n/a": "does not apply"},
        "yours": {"missing": "your missing()", "share": "your share()"},
        "course": "course",
        "tally": "\"yes\" {yes} · \"no\" {no} · \"n/a\" {na}",
        "alt_missing": "your missing gives: {rows}",
        "alt_share": "your share gives: {rows}",
    },
    "nl": {
        "missing": {
            "title": "Je missing() voor vier verzonnen AI-producten",
            "intro": "Vier verzonnen AI-producten, elk langs de 18 richtlijnen gelopen. Elk vierkantje is één "
                     "richtlijn, van 1 links tot 18 rechts, in de eigen fase: gevuld waar het product de richtlijn "
                     "toepast, open waar het product de richtlijn mist, en een streepje waar de richtlijn niet van "
                     "toepassing is. De balk onder elke fase is wat je `missing` daar telt.",
            "none": "Zodra je `missing` voor elke review een dict met tellingen geeft, verschijnen de balken hier.",
            "right": "Goed: elk product mist het meest na verloop van tijd, samen 13 van de 28 richtlijnen van deze "
                     "fase. De spraakassistent mist beide richtlijnen van het begin: wat het systeem kan, en hoe goed. "
                     "Welke fase zou jij bij elk product als eerste aanpakken?",
            "off": "Je balken wijken af van de gestippelde balken van de course. Telt je `missing` elk antwoord "
                   "`\"no\"` in de fase waar het antwoord staat, één meer bij elke `\"no\"`?",
            "odd": "Je `missing` geeft tellingen die geen hele getallen vanaf 0 zijn, of fasen die niet in de review "
                   "staan. Met welke telling begint een fase, nog zonder `\"no\"`?",
            "elsewhere": "Voor deze vier producten geeft je `missing` hetzelfde als de course. De check probeert ook "
                         "andere reviews: wat zegt de check daar?",
        },
        "share": {
            "title": "Je share() voor dezelfde vier producten",
            "intro": "Bij elk product is de balk wat je `share` geeft voor alle 18 antwoorden: het deel van de "
                     "richtlijnen die gelden dat het product volgt. De tellingen eronder zeggen hoeveel "
                     "antwoorden `\"yes\"`, `\"no\"` en `\"n/a\"` zijn.",
            "none": "Zodra je `share` voor elk product één getal geeft, verschijnen de balken hier.",
            "right": "Goed: de navigatie volgt 0,75 van de richtlijnen die gelden, de e-mailantwoorden "
                     "0,67, de afspeellijsten 0,6 en de spraakassistent 0,5. Gedeeld door alle 18 zou de "
                     "spraakassistent 0,39 krijgen, omdat 4 van de 18 richtlijnen niet van toepassing zijn. Zou jij "
                     "op dit ene getal kiezen tussen twee producten?",
            "off": "Je balken wijken af van de gestippelde balken van de course. Laat je `share` de antwoorden "
                   "`\"n/a\"` weg, en deelt je `share` `yes` door de richtlijnen die wel van toepassing zijn?",
            "odd": "Je `share` geeft waarden buiten het bereik van 0 tot 1. Een deel loopt van 0, niets gevolgd, tot "
                   "1, alles gevolgd: waardoor deel je?",
            "elsewhere": "Voor deze vier producten geeft je `share` hetzelfde als de course. De check probeert ook "
                         "andere antwoorden: wat zegt de check daar?",
        },
        "products": {"mail": "e-mailantwoorden", "route": "navigatie", "speaker": "spraakassistent",
                     "music": "afspeellijsten"},
        "phases": {"initially": "begin", "during": "tijdens", "when wrong": "bij een fout",
                   "over time": "na verloop van tijd"},
        "legend": {"yes": "toegepast", "no": "ontbreekt", "n/a": "niet van toepassing"},
        "yours": {"missing": "je missing()", "share": "je share()"},
        "course": "course",
        "tally": "\"yes\" {yes} · \"no\" {no} · \"n/a\" {na}",
        "alt_missing": "je missing geeft: {rows}",
        "alt_share": "je share geeft: {rows}",
    },
}


def _number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))


def _differs(a: float, b: float) -> bool:
    return abs(a - b) > 1e-6 * max(1.0, abs(b))


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found) is not list or not check.same_value(found, want)


def _clamp(v: float, low: float, high: float) -> float:
    return min(max(v, low), high)


def _short(v: float, lang: str) -> str:
    """A value in the picture: rounded to 2 decimals, and a huge one with an exponent."""
    if abs(v) >= 1e4:
        return _num(float(f"{v:.2g}"), lang)
    return _num(round(v, 2) + 0.0, lang)


def _missing_values(fn):
    """fn(review) for each product, stopping with an error when one is not a dict of finite numbers."""
    def run_():
        found = {}
        for key, review in PRODUCTS.items():
            v = fn(copy.deepcopy(review))
            if type(v) is not dict or not all(_number(x) for x in v.values()):
                raise ValueError("not a dict of numbers")
            found[key] = dict(v)
        return found
    return run_


def _share_values(fn):
    """fn(answers) for all answers of each product, stopping with an error when one is not a finite number."""
    def run_():
        found = {}
        for key, review in PRODUCTS.items():
            v = fn(all_answers(review))
            if not _number(v):
                raise ValueError("not one number")
            found[key] = float(v)
        return found
    return run_


_STEP, _CELL, _GAP, _CELLS_X = 12.0, 9.5, 8.0, 70.0   # the squares of the picture of Exercise 1


def _group_x(phase: str) -> float:
    """Where the squares of a phase start."""
    x = _CELLS_X
    for p, numbers_ in PHASES.items():
        if p == phase:
            return x
        x += len(numbers_) * _STEP + _GAP
    raise KeyError(phase)


def _cell(x: float, y: float, answer: str) -> str:
    if answer == "yes":
        return _rect(x, y, _CELL, _CELL, "var(--ea-ink-3)", rx=1)
    if answer == "no":
        return _rect(x + 0.6, y + 0.6, _CELL - 1.2, _CELL - 1.2, "var(--ea-page)", "var(--ea-ink)", rx=1)
    return _line(x + 2, y + _CELL / 2, x + _CELL - 2, y + _CELL / 2, "var(--ea-ink-3)", 1.0)


def _count_text(v, lang: str) -> str:
    return _num(v, lang) if _number(v) else "?"


def missing_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["missing"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(_missing_values(fn))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {key: missing(r) for key, r in PRODUCTS.items()}
    off = any(got[key] != want[key] for key in PRODUCTS)
    odd = any(set(got[key]) != set(PHASES) or any(v < 0 or v != int(v) for v in got[key].values())
              for key in PRODUCTS)
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    color = loss if off else pred
    parts = [_t(322, 10, words_["yours"]["missing"], 6.3, 700, color, "end")]
    for phase in PHASES:
        parts.append(_t(_group_x(phase), 22, words_["phases"][phase], 6, 700, ink2))
    y, rows = 30.0, []
    for key, review in PRODUCTS.items():
        bad = got[key] != want[key]
        parts.append(_t(8, y + 7.5, words_["products"][key], 6.5, 700, ink2))
        shown = []
        for phase, answers in review.items():
            x = _group_x(phase)
            parts += [_cell(x + j * _STEP, y, a) for j, a in enumerate(answers)]
            v = got[key].get(phase)
            n = len(answers)
            if _number(v) and v > 0:
                width = _clamp(v, 0, n) * _STEP - (_STEP - _CELL)
                parts.append(_rect(x, y + 13, width, 5, loss if bad else pred, rx=1))
                end = x + width + 2
            else:
                end = x
            parts.append(_t(end, y + 18, _count_text(v, lang), 6, 700, loss if bad else pred))
            if bad:
                c = want[key][phase]
                if c > 0:
                    parts.append(_rect(x, y + 21, c * _STEP - (_STEP - _CELL), 4, "none", ink2, "2 1.5", rx=0))
            shown.append(f"{words_['phases'][phase]} {_count_text(v, lang)}")
        if bad:
            parts.append(_t(322, y + 25, words_["course"], 6, 600, ink2, "end"))
        rows.append(f"{words_['products'][key]}: " + ", ".join(shown))
        y += 32 if bad else 26
    # the legend
    legend_y = y + 4
    x = _CELLS_X
    for answer in ("yes", "no", "n/a"):
        parts.append(_cell(x, legend_y, answer))
        label = words_["legend"][answer]
        parts.append(_t(x + _CELL + 3, legend_y + 7.5, label, 6, 600, ink2))
        x += _CELL + 3 + len(label) * 3.3 + 10
    alt = words_["alt_missing"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, missing) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(legend_y + 16, alt, parts) + note, alt=w["title"])


_BAR_X0, _BAR_X1 = 70.0, 250.0   # where 0 and 1 lie in the picture of Exercise 2


def _bar_x(v: float) -> float:
    return _BAR_X0 + (_BAR_X1 - _BAR_X0) * v


def share_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["share"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(_share_values(fn))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {key: share(all_answers(r)) for key, r in PRODUCTS.items()}
    off = any(_differs(got[key], want[key]) for key in PRODUCTS)
    odd = any(v < -1e-9 or v > 1 + 1e-9 for v in got.values())
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    color = loss if off else pred
    parts = [_t(322, 10, words_["yours"]["share"], 6.3, 700, color, "end")]
    y, rows = 20.0, []
    for key, review in PRODUCTS.items():
        v = got[key]
        bad = _differs(v, want[key])
        tone = loss if bad else pred
        parts.append(_t(8, y + 7.5, words_["products"][key], 6.5, 700, ink2))
        parts.append(_line(_BAR_X0, y - 1, _BAR_X0, y + 10, ink3, 0.6))
        width = _bar_x(_clamp(v, 0, 1.08)) - _BAR_X0
        if width > 0:
            parts.append(_rect(_BAR_X0, y, width, 9, tone, rx=1))
        parts.append(_t(_BAR_X0 + max(width, 0) + 3, y + 7.5, _short(v, lang), 6.5, 700, tone))
        below = y + 19
        if bad:
            parts.append(_rect(_BAR_X0, y + 12, _bar_x(want[key]) - _BAR_X0, 4, "none", ink2, "2 1.5", rx=0))
            parts.append(_t(_bar_x(want[key]) + 3, y + 16.5, words_["course"], 6, 600, ink2))
            below = y + 25
        tally = {a: all_answers(review).count(a) for a in ("yes", "no", "n/a")}
        parts.append(_t(_BAR_X0, below, words_["tally"].format(yes=tally["yes"], no=tally["no"], na=tally["n/a"]),
                        6, 600, ink2))
        rows.append(f"{words_['products'][key]} {_short(v, lang)}")
        y = below + 10
    axis = y + 2
    parts.append(_line(_BAR_X0, axis, _BAR_X1, axis, ink3, 0.6))
    for p in (0, 0.25, 0.5, 0.75, 1):
        parts += [_line(_bar_x(p), axis, _bar_x(p), axis + 3, ink3, 0.6),
                  _t(_bar_x(p), axis + 11, _num(p, lang), 6.3, 600, ink2, "middle")]
    alt = words_["alt_share"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, share) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(axis + 18, alt, parts) + note, alt=w["title"])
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
    """A number the way Python shows it: a whole number as such, else rounded to 4 decimals, and a huge one as
    `4.2e+18`."""
    if isinstance(x, int):
        return str(x)
    x = float(x)
    if not math.isfinite(x) or abs(x) >= 1e6:
        return f"{x:.3g}"
    return repr(round(x, 4) + 0.0)


def _shown(v) -> str:
    """A value in a check message: numbers as Python shows them, a dict, list or text as the lesson writes code, and
    anything else as Python writes it."""
    if _number(v) or isinstance(v, float):
        return _plain_number(v)
    if type(v) in (dict, list, str):
        return check._as_code(v)
    return check._as_python(v)


# exercise 1: missing, for each phase of a review how many guidelines the product misses
def _xd(fill: str) -> str:
    return ("def missing(review):\n    counts = {}\n    for phase, answers in review.items():\n        counts[phase] = 0\n"
            '        for answer in answers:\n            if answer == "no":\n'
            f"                counts[phase] = {fill}\n    return counts\n")


_X_START = _xd("...")
_X = _xd("counts[phase] + 1")
_X_MINUS = _xd("counts[phase] - 1")
_X_ALL = _xd("len(answers)")
_X_ONE = _xd("1")


# exercise 2: share, the share of the guidelines that apply which the product follows
def _sd(fill: str) -> str:
    return ('def share(answers):\n    yes = 0\n    no = 0\n    for answer in answers:\n        if answer == "yes":\n'
            '            yes += 1\n        if answer == "no":\n            no += 1\n' f"    return {fill}\n")


_S_START = _sd("...")
_S = _sd("yes / (yes + no)")
_S_MISSED = _sd("no / (yes + no)")
_S_RATIO = _sd("yes / no")
_S_PERCENT = _sd("100 * yes / (yes + no)")
_S_COUNT = _sd("yes")
_S_ALL = _sd("yes / len(answers)")

# In every visible case of missing, each phase misses at most one guideline, so that a count set to 1 at each "no"
# gives the same; the hidden cases have phases that miss two or more. No visible case of share has an answer "n/a",
# so that dividing by all answers gives the same; the hidden cases have them.
_X_VISIBLE = [({"initially": ["yes", "no"], "when wrong": ["no", "yes", "yes"]},),
              ({"during": ["yes", "yes", "n/a"]},),
              ({"initially": ["n/a", "yes"], "over time": ["no", "n/a"]},)]
_S_VISIBLE = [(["yes", "no", "yes", "yes"],), (["no", "no", "yes", "no", "no"],), (["yes", "yes"],)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "missing": FunctionBox(
        name="missing",
        function="missing",
        start=_X_START,
        solution=_X,
        visible=_X_VISIBLE,
        hidden=[(PRODUCTS["mail"],), (PRODUCTS["route"],), (PRODUCTS["speaker"],), (PRODUCTS["music"],),
                ({"over time": ["no", "yes", "no", "no"]},), ({},), ({"when wrong": ["n/a", "no", "no"]},)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=missing_picture,
        mistakes=[
            Mistake("minus", wrong=_X_MINUS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your count goes down at each `\"no\"`. A "
                       "missing guideline adds to what the phase misses: which way should the count go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je telling gaat omlaag bij elke `\"no\"`. "
                       "Een ontbrekende richtlijn komt erbij bij wat de fase mist: welke kant moet de telling op?"),
            Mistake("all", wrong=_X_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts every guideline of "
                       "the phase as soon as one is `\"no\"`. Which answers should count?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt elke richtlijn van de fase "
                       "zodra er één `\"no\"` is. Welke antwoorden moeten meetellen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the new count of the phase.",
                      "nl": "Vervang de `...` door de nieuwe telling van de fase."},
            "arguments": _args_text("review", {"en": "a review: for each phase, the list of its answers",
                                               "nl": "een review: voor elke fase de lijst met antwoorden"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function raise "
                            "`counts[phase]` by one for each answer `\"no\"` of the phase?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Verhoogt je functie `counts[phase]` met "
                            "één bij elk antwoord `\"no\"` van de fase?"},
            "almost": {"en": "Right for the cases the check shows first, in which each phase misses at most one "
                             "guideline. But `{call}` gives `{got}`, and it should give `{want}`. When a phase misses "
                             "two guidelines, what should the count become at the second `\"no\"`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke fase hoogstens één "
                             "richtlijn mist. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Als een fase twee "
                             "richtlijnen mist, wat moet de telling dan worden bij de tweede `\"no\"`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which phase do all four products miss the most?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke fase missen alle vier producten het "
                              "meest?"},
        },
    ),
    "share": FunctionBox(
        name="share",
        function="share",
        start=_S_START,
        solution=_S,
        visible=_S_VISIBLE,
        hidden=[(all_answers(PRODUCTS["route"]),), (all_answers(PRODUCTS["speaker"]),), (["yes", "n/a"],),
                (["n/a", "no", "yes", "n/a"],), (["no"],), (all_answers(PRODUCTS["music"]),),
                (all_answers(PRODUCTS["mail"]),), (["yes", "n/a", "n/a", "n/a"],)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=share_picture,
        mistakes=[
            Mistake("missed", wrong=_S_MISSED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the share of the "
                       "guidelines that the product misses. Which of the two counts belongs on top of the fraction?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het deel van de "
                       "richtlijnen dat het product mist. Welke van de twee tellingen hoort boven de deelstreep?"),
            Mistake("ratio", wrong=_S_RATIO,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides by the guidelines "
                       "the product misses, so the result can be above 1. What should you divide by, so that the "
                       "share runs from 0 to 1?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt door de richtlijnen die "
                       "het product mist, en de uitkomst kan zo boven 1 komen. Waardoor moet je delen, zodat het deel "
                       "van 0 tot 1 loopt?"),
            Mistake("percent", wrong=_S_PERCENT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives a percentage. The "
                       "check asks for a share from 0 to 1: what do you leave out?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een percentage. De check "
                       "vraagt om een deel van 0 tot 1: wat laat je weg?"),
            Mistake("count", wrong=_S_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives how many guidelines "
                       "the product applies, not the share. What do you divide that count by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft hoeveel richtlijnen het "
                       "product toepast, niet het deel. Waardoor deel je deze telling?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of the guidelines that apply which the product follows.",
                      "nl": "Vervang de `...` door het deel van de richtlijnen die gelden dat het product "
                            "volgt."},
            "arguments": _args_text("answers", {"en": "a list of answers", "nl": "een lijst met antwoorden"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function divide the "
                            "guidelines the product applies by the guidelines that apply, so that the result runs "
                            "from 0 to 1?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Deelt je functie de richtlijnen die het "
                            "product toepast door de richtlijnen die gelden, zodat de uitkomst van 0 tot "
                            "1 loopt?"},
            "almost": {"en": "Right for the cases the check shows first, in which every guideline applies. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. A guideline that does not apply is "
                             "neither followed nor missed: should it count in what you divide by?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke richtlijn van "
                             "toepassing is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Een richtlijn met "
                             "`\"n/a\"` wordt niet gevolgd en ook niet gemist: hoort zo'n richtlijn mee te tellen bij "
                             "het getal waardoor je deelt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which product gains the most when you leave out "
                              "the answers `\"n/a\"`?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk product wint het meest als je de "
                              "antwoorden `\"n/a\"` weglaat?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["missing", "share", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("missing", _X_START, "empty", None),
    ("missing", "", "empty", None),
    ("missing", _X, "correct", None),
    ("missing", _xd("1 + counts[phase]"), "correct", None),
    ("missing", _xd("counts.get(phase, 0) + 1"), "correct", None),
    ("missing", _X.replace("counts[phase] = counts[phase] + 1", "counts[phase] += 1"), "correct", None),
    ("missing", _X_MINUS, "wrong", "minus"),
    ("missing", _xd("counts[phase] + -1"), "wrong", "minus"),
    ("missing", _X_ALL, "wrong", "all"),
    ("missing", _xd("len(answers) + 0"), "wrong", "all"),
    ("missing", _X_ONE, "almost", None),
    ("missing", _xd("True + 0"), "almost", None),
    ("missing", _xd("counts[phase] + 2"), "wrong", None),
    ("missing", _xd("counts[phase] + 1)"), "error", None),
    ("missing", _X.replace("def missing(review):", "def missing(review, phase):"), "error", "arguments"),
    ("missing", _X.replace("    return counts\n", "    if counts == 0:\n        return counts\n"), "wrong", "unreached"),
    ("missing", _X.replace("    return counts", "    answer = counts"), "wrong", "no-return"),
    ("missing", _X.replace("    return counts", "    print(counts)"), "wrong", "prints"),
    ("missing", _X.replace("    return counts", "    more = ...\n    return counts"), "wrong", "dots-left"),
    ("missing", "x = 1\n", "wrong", "no-function"),
    ("share", _S_START, "empty", None),
    ("share", "", "empty", None),
    ("share", _S, "correct", None),
    ("share", _sd("yes / (no + yes)"), "correct", None),
    ("share", _sd("1 - no / (yes + no)"), "correct", None),
    ("share", _sd('yes / (len(answers) - answers.count("n/a"))'), "correct", None),
    ("share", _S_MISSED, "wrong", "missed"),
    ("share", _sd("no / (no + yes)"), "wrong", "missed"),
    ("share", _S_RATIO, "wrong", "ratio"),
    ("share", _sd("(yes / no)"), "wrong", "ratio"),
    ("share", _S_PERCENT, "wrong", "percent"),
    ("share", _sd("yes * 100 / (yes + no)"), "wrong", "percent"),
    ("share", _S_COUNT, "wrong", "count"),
    ("share", _sd("yes + 0"), "wrong", "count"),
    ("share", _S_ALL, "almost", None),
    ("share", _sd("yes / (len(answers))"), "almost", None),
    ("share", _sd("yes / (yes + no + 1)"), "wrong", None),
    ("share", _sd("yes / (yes + no))"), "error", None),
    ("share", _S.replace("def share(answers):", "def share(answers, review):"), "error", "arguments"),
    ("share", _S.replace("    return ", "    if answers == 0:\n        return "), "wrong", "unreached"),
    ("share", _S.replace("    return", "    result ="), "wrong", "no-return"),
    ("share", _S.replace("    return ", "    print(yes)\n    result = "), "wrong", "prints"),
    ("share", _S.replace("    return", "    more = ...\n    return"), "wrong", "dots-left"),
    ("share", "x = 1\n", "wrong", "no-function"),
]
