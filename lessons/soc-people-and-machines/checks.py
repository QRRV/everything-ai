# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson soc-people-and-machines: what is hard for whom, and what the AI Act forbids. Eight tasks to
sort into hard for people and hard for a robot (Moravec's paradox); the course's table of twelve uses of AI with the
level of risk each typically has under the AI Act, and the seven uses of a made-up bank, to count per level; the
highest fine for a prohibited practice, 35 million euros or 7% of a company's turnover in a year; and a choice of
which of four systems the Act forbids.

The levels in the table are the course's reading of the AI Act as it stood on 29 November 2026, for teaching: the level
of a real system depends on exactly what it does and for whom, and the lesson says so. It is not legal advice."""
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake, Sort

LESSON = "soc-people-and-machines"
LANGS = ("en", "nl")

# ======== the AI Act: the four levels, the course's table and the bank ==================================================

LEVELS = ("unacceptable", "high", "limited", "minimal")   # the risk pyramid, from the top down

# every use of the table with its typical level, and where the AI Act puts it
_TABLE = [
    ("social-score", "unacceptable"),      # Article 5(1)(c): social scoring
    ("emotion-at-work", "unacceptable"),   # Article 5(1)(f): inferring emotions at work, not for medical or safety reasons
    ("crime-profile", "unacceptable"),     # Article 5(1)(d): predicting a crime from a profile alone
    ("cv-screening", "high"),              # Annex III, point 4(a): selecting job applicants
    ("credit-score", "high"),              # Annex III, point 5(b): the creditworthiness of people
    ("exam-grading", "high"),              # Annex III, point 3(b): evaluating learning outcomes
    ("benefit-check", "high"),             # Annex III, point 5(a): eligibility for public benefits
    ("chatbot", "limited"),                # Article 50(1): it has to say that it is an AI
    ("deepfake", "limited"),               # Article 50(4): it has to say that it was made
    ("spam-filter", "minimal"),
    ("route-planner", "minimal"),
    ("translation", "minimal"),
]
BANK_USES = ["chatbot", "spam-filter", "credit-score", "translation", "cv-screening", "emotion-at-work", "route-planner"]

FIXED_FINE = 35 * 10 ** 6   # euros: Article 99(3)
SHARE = 7                   # percent of the turnover in the year before: Article 99(3)
TURNOVER = 2 * 10 ** 9      # the company of exercise 2: a turnover of 2 billion euros


class _NamedList(list):
    """A list that the check shows as `C.BANK`, and that a learner's function gets as a plain copy."""

    def __init__(self, name: str, values):
        super().__init__(values)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return list(self)


class _NamedDict(dict):
    """A dictionary that the check shows as `C.TIERS`, and that a learner's function gets as a plain copy."""

    def __init__(self, name: str, values):
        super().__init__(values)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return dict(self)


TIERS = _NamedDict("C.TIERS", dict(_TABLE))
BANK = _NamedList("C.BANK", BANK_USES)
ALL_USES = _NamedList("C.ALL_USES", [use for use, _ in _TABLE])


def tier_counts(uses, tiers) -> dict:
    """How many of `uses` there are at each level of the pyramid, by the levels in `tiers`."""
    counts = {level: 0 for level in LEVELS}
    for use in uses:
        counts[tiers[use]] = counts[tiers[use]] + 1
    return counts


def max_fine(turnover: float) -> float:
    """The highest fine for a prohibited practice: 35 million euros, or 7% of the turnover when that is higher."""
    return max(FIXED_FINE, SHARE / 100 * turnover)


def facts() -> dict:
    """The numbers the texts give, worked out from the table, the bank and the fines."""
    return {
        "table": tier_counts(ALL_USES, TIERS),
        "bank": tier_counts(BANK, TIERS),
        "fine": max_fine(TURNOVER),
        "small": max_fine(100 * 10 ** 6),
        "turning": FIXED_FINE * 100 / SHARE,
    }


# ======== numbers and small pieces of pictures ============================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_BAND = "fill:var(--ea-page);stroke:var(--ea-ink-3);stroke-width:1"


def number(x: float, digits: int, lang: str) -> str:
    """A number for the lesson's text: a decimal comma and a thousands dot in Dutch."""
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


def millions(x: float, lang: str) -> str:
    """Euros as millions in a picture: 140 million, 1.5 billion; in Dutch 140 miljoen, 1,5 miljard."""
    if abs(x) >= 10 ** 9:
        v, word = x / 10 ** 9, {"en": "billion", "nl": "miljard"}[lang]
    else:
        v, word = x / 10 ** 6, {"en": "million", "nl": "miljoen"}[lang]
    text_ = f"{round(v, 1):g}" if abs(v - round(v)) > 1e-9 else f"{round(v):d}"
    return (text_.replace(".", ",") if lang == "nl" else text_) + " " + word


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size}px;font-weight:{weight};'
            f'fill:{fill}">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _names(names: list, lang: str) -> str:
    """credit scores and CV screening; in Dutch kredietscores en cv's selecteren."""
    if len(names) <= 1:
        return "".join(names)
    return ", ".join(names[:-1]) + (" en " if lang == "nl" else " and ") + names[-1]


USE_TEXT = {
    "en": {"social-score": "social scoring", "emotion-at-work": "emotions of staff", "crime-profile": "crime from a profile",
           "cv-screening": "CV screening", "credit-score": "credit scores", "exam-grading": "grading exams",
           "benefit-check": "benefit checks", "chatbot": "chatbot", "deepfake": "deepfakes", "spam-filter": "spam filter",
           "route-planner": "route planner", "translation": "translation"},
    "nl": {"social-score": "social scoring", "emotion-at-work": "emoties van personeel",
           "crime-profile": "misdaad uit een profiel", "cv-screening": "cv's selecteren", "credit-score": "kredietscores",
           "exam-grading": "examens nakijken", "benefit-check": "uitkeringen toetsen", "chatbot": "chatbot",
           "deepfake": "deepfakes", "spam-filter": "spamfilter", "route-planner": "routeplanner", "translation": "vertalen"},
}

LEVEL_TEXT = {
    "en": {"unacceptable": "unacceptable risk", "high": "high risk", "limited": "limited risk", "minimal": "minimal risk"},
    "nl": {"unacceptable": "onaanvaardbaar risico", "high": "hoog risico", "limited": "beperkt risico",
           "minimal": "minimaal risico"},
}

DUTY_TEXT = {
    "en": {"unacceptable": "prohibited", "high": "strict requirements", "limited": "say that it is an AI",
           "minimal": "no new duties"},
    "nl": {"unacceptable": "verboden", "high": "strenge eisen", "limited": "zeggen dat het een AI is",
           "minimal": "geen nieuwe plichten"},
}

TABLE_TEXT = {
    "en": {"intro": "The twelve uses in `C.TIERS`, with the level each typically has:",
           "head": ["Key", "What the system does", "Level"],
           "what": {"social-score": "rates people on their behavior, and treats them worse for it",
                    "emotion-at-work": "infers the emotions of staff at work",
                    "crime-profile": "predicts from a profile alone that someone will commit a crime",
                    "cv-screening": "ranks job applicants by their CVs",
                    "credit-score": "scores whether a person can pay back a loan",
                    "exam-grading": "grades the exams of pupils",
                    "benefit-check": "checks whether someone may get a benefit",
                    "chatbot": "answers the questions of customers",
                    "deepfake": "makes a video of a person who never said its words",
                    "spam-filter": "sorts email into spam and ok",
                    "route-planner": "plans the routes of delivery vans",
                    "translation": "translates letters"}},
    "nl": {"intro": "De twaalf toepassingen in `C.TIERS`, met het niveau dat elk meestal heeft:",
           "head": ["Key", "Wat het systeem doet", "Niveau"],
           "what": {"social-score": "beoordeelt mensen op gedrag, en behandelt mensen met een lage score slechter",
                    "emotion-at-work": "leidt de emoties van personeel op het werk af",
                    "crime-profile": "voorspelt uit alleen een profiel dat iemand een misdaad zal plegen",
                    "cv-screening": "rangschikt sollicitanten op het cv",
                    "credit-score": "schat of iemand een lening kan terugbetalen",
                    "exam-grading": "kijkt de examens van leerlingen na",
                    "benefit-check": "toetst of iemand een uitkering mag krijgen",
                    "chatbot": "beantwoordt de vragen van klanten",
                    "deepfake": "maakt een video van iemand die de woorden nooit zei",
                    "spam-filter": "deelt e-mail in als spam of ok",
                    "route-planner": "plant de routes van bestelbusjes",
                    "translation": "vertaalt brieven"}},
}


def uses_table(lang: str) -> str:
    """The table of the twelve uses, as Markdown under the text of exercise 1."""
    lang = _lang(lang)
    w = TABLE_TEXT[lang]
    rows = [f"| `\"{use}\"` | {w['what'][use]} | `\"{level}\"` |" for use, level in _TABLE]
    return "\n".join([w["intro"], "", "| " + " | ".join(w["head"]) + " |", "|---|---|---|"] + rows)


# ======== the picture of the idea: the risk pyramid =======================================================================

IDEA_TEXT = {
    "en": {"title": "The AI Act's risk pyramid",
           "examples": {"unacceptable": "social scoring, emotions at work", "high": "CV screening, credit scores",
                        "limited": "chatbots, deepfakes", "minimal": "spam filters, games"},
           "alt": "A pyramid of four layers. At the narrow top, unacceptable risk: prohibited, such as social scoring "
                  "and emotions at work. Then high risk: strict requirements, such as CV screening and credit scores. "
                  "Then limited risk: say that it is an AI, such as chatbots and deepfakes. At the wide bottom, minimal "
                  "risk: no new duties, such as spam filters and games."},
    "nl": {"title": "De risicopiramide van de AI Act",
           "examples": {"unacceptable": "social scoring, emoties op het werk", "high": "cv's selecteren, kredietscores",
                        "limited": "chatbots, deepfakes", "minimal": "spamfilters, games"},
           "alt": "Een piramide van vier lagen. Bovenaan, het smalst, onaanvaardbaar risico: verboden, zoals social "
                  "scoring en emoties op het werk. Dan hoog risico: strenge eisen, zoals cv's selecteren en kredietscores. "
                  "Dan beperkt risico: zeggen dat het een AI is, zoals chatbots en deepfakes. Onderaan, het breedst, "
                  "minimaal risico: geen nieuwe plichten, zoals spamfilters en games."},
}

_PYRAMID = {"left": 4, "width": 136, "top": 30, "band": 48, "lift": 26}   # the bands; lift: the apex above the first band


def _band(k: int, style: str) -> str:
    """Band k of the pyramid, counted from the top, as a polygon."""
    p = _PYRAMID
    total = 4 * p["band"] + p["lift"]
    mid = p["left"] + p["width"] / 2

    def half(y: float) -> float:
        return p["width"] / 2 * (y - p["top"] + p["lift"]) / total

    y0, y1 = p["top"] + k * p["band"], p["top"] + (k + 1) * p["band"]
    points = [(mid - half(y0), y0), (mid + half(y0), y0), (mid + half(y1), y1), (mid - half(y1), y1)]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" style="{style}"/>'


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    p = _PYRAMID
    parts = [_t(0, 15, w["title"], 14, 600)]
    for k, level in enumerate(LEVELS):
        parts.append(_band(k, _BAND))
        y = p["top"] + k * p["band"]
        parts.append(_t(150, y + 15, LEVEL_TEXT[lang][level], 12, 600))
        parts.append(_t(150, y + 30, DUTY_TEXT[lang][level], 11.5, 400, "var(--ea-ink-2)"))
        parts.append(_t(150, y + 44, w["examples"][level], 11, 400, "var(--ea-ink-3)"))
    return _svg(p["top"] + 4 * p["band"] + 6, w["alt"], parts)


# ======== the pictures of the learner's work =============================================================================

_STOPPED = object()   # what _call gives for a function that stopped with an error
PICTURE_SECONDS = 3   # what the learner's function gets for each call of a picture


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


def _counts(got) -> dict | None:
    """got as a dictionary with a whole number of 0 or more for each of the four levels, or None."""
    if not isinstance(got, dict) or set(got) != set(LEVELS):
        return None
    if not all(isinstance(got[k], int) and not isinstance(got[k], bool) and 0 <= got[k] < 10 ** 6 for k in LEVELS):
        return None
    return dict(got)


def _real(v):
    """v as a float when it is one finite number (not a bool), else None."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    try:
        v = float(v)
    except (OverflowError, ValueError, TypeError):
        return None
    return v if math.isfinite(v) else None


YOURS_TEXT = {
    "en": {
        "counts": {"title": "The bank on the pyramid",
                   "intro": "The seven uses of the bank, at their level in `C.TIERS`, with the number your `tier_counts` gives:",
                   "none": "Your `tier_counts` gives no dictionary with a whole number for each of the four levels yet: "
                           "the picture appears when it does.",
                   "right": "Your counts match the bank's seven uses: 1 prohibited, 2 with strict requirements, 1 that must "
                            "say it is an AI, and 3 with no new duties.",
                   "off": "Your `tier_counts` gives {got} at {level}, and the bank has {want} there.",
                   "alt": "A pyramid of four layers with the number your function counts in each layer, and beside each "
                          "layer the uses of the bank at that level."},
        "fine": {"title": "The highest fine, by turnover",
                 "intro": "Your `max_fine` for turnovers from 0 to 2 billion euros, beside the rule of Article 99(3):",
                 "none": "Your `max_fine` gives no number for every turnover from 0 to 2 billion euros yet: the picture "
                         "appears when it does.",
                 "x": "turnover in a year (euros)", "y": "highest fine (euros)",
                 "mine": "your max_fine", "act": "the rule",
                 "right": "Your line follows the rule: 35 million euros up to a turnover of 500 million, and 7% of the "
                          "turnover above it, 140 million at 2 billion.",
                 "off": "At a turnover of {turnover} euros, your `max_fine` gives {got} euros, and the rule gives {want}.",
                 "above": "Your line leaves the top of the picture.",
                 "alt": "A chart of the highest fine against the turnover of a company: the rule is flat at 35 million "
                        "euros up to a turnover of 500 million and then rises to 140 million at 2 billion; your function "
                        "is drawn as a line beside it."},
    },
    "nl": {
        "counts": {"title": "De bank op de piramide",
                   "intro": "De zeven toepassingen van de bank, op het niveau in `C.TIERS`, met het aantal dat je `tier_counts` geeft:",
                   "none": "Je `tier_counts` geeft nog geen dictionary met een heel getal voor elk van de vier niveaus: "
                           "de afbeelding verschijnt zodra dat zo is.",
                   "right": "Je aantallen kloppen met de zeven toepassingen van de bank: 1 verboden, 2 met strenge eisen, "
                            "1 die moet zeggen dat het een AI is, en 3 zonder nieuwe plichten.",
                   "off": "Je `tier_counts` geeft {got} bij {level}, en de bank heeft er {want}.",
                   "alt": "Een piramide van vier lagen met in elke laag het aantal dat je functie telt, en naast elke laag "
                          "de toepassingen van de bank op dat niveau."},
        "fine": {"title": "De hoogste boete, naar omzet",
                 "intro": "Je `max_fine` voor een omzet van 0 tot 2 miljard euro, naast de regel van artikel 99, lid 3:",
                 "none": "Je `max_fine` geeft nog geen getal voor elke omzet van 0 tot 2 miljard euro: de afbeelding "
                         "verschijnt zodra dat zo is.",
                 "x": "omzet in een jaar (euro)", "y": "hoogste boete (euro)",
                 "mine": "je max_fine", "act": "de regel",
                 "right": "Je lijn volgt de regel: 35 miljoen euro tot een omzet van 500 miljoen, en daarboven 7% van "
                          "de omzet, 140 miljoen bij 2 miljard.",
                 "off": "Bij een omzet van {turnover} euro geeft je `max_fine` {got} euro, en de regel geeft {want}.",
                 "above": "Je lijn loopt boven de afbeelding uit.",
                 "alt": "Een grafiek van de hoogste boete tegen de omzet van een bedrijf: de regel ligt vlak op 35 "
                        "miljoen euro tot een omzet van 500 miljoen en stijgt dan tot 140 miljoen bij 2 miljard; je "
                        "functie staat als lijn ernaast."},
    },
}


def counts_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["counts"]
    fn = _fn(seen)
    got = _call(lambda: fn(list(BANK_USES), dict(_TABLE))) if fn is not None else None
    counts = _counts(got) if got is not _STOPPED else None
    if counts is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = tier_counts(BANK_USES, dict(_TABLE))
    p = _PYRAMID
    parts = []
    off = []
    for k, level in enumerate(LEVELS):
        y = p["top"] - 20 + k * p["band"]
        mine = counts[level]
        wrong = mine != want[level]
        style = "fill:var(--ea-page);stroke:var(--ea-loss);stroke-width:1.5" if wrong else _BAND
        parts.append(_shifted_band(k, style, -20))
        ink = "var(--ea-loss-text)" if wrong else "var(--ea-ink)"
        parts.append(_t(p["left"] + p["width"] / 2, y + 33, str(mine), 15, 700, ink, "middle"))
        names = [USE_TEXT[lang][u] for u in BANK_USES if TIERS[u] == level]
        parts.append(_t(150, y + 17, LEVEL_TEXT[lang][level], 12, 600))
        for j, line in enumerate(_lines(names, lang)):
            parts.append(_t(150, y + 32 + 12 * j, line, 10.5, 400, "var(--ea-ink-2)"))
        if wrong:
            off.append(w["off"].format(got=mine, level=LEVEL_TEXT[lang][level], want=want[level]))
    svg = _svg(4 * p["band"] + 16, w["alt"], parts)
    said = _note(" ".join(off), _LOSS_UI) if off else _note(w["right"])
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def _lines(names: list, lang: str, width: int = 30) -> list:
    """The names as one line, or two when one would run past the edge of the picture."""
    one = _names(names, lang)
    if len(one) <= width or len(names) < 2:
        return [one]
    return [", ".join(names[:-1]) + ("" if len(names) == 2 else ","), ("en " if lang == "nl" else "and ") + names[-1]]


def _shifted_band(k: int, style: str, dy: float) -> str:
    """Band k of the pyramid, moved dy up or down."""
    band = _band(k, style)
    head, points, tail = band.split('"', 2)[0], band.split('"')[1], band.split('"', 2)[2]
    moved = " ".join(f"{float(x):.1f},{float(y) + dy:.1f}" for x, y in (pair.split(",") for pair in points.split()))
    return f'{head}"{moved}"{tail}'


_TURNOVERS = [i * 10 ** 8 for i in range(21)]   # 0 to 2 billion euros, the points of the picture of exercise 2
_FINE_TOP = 150 * 10 ** 6                        # the top of the picture: 150 million euros


def fine_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["fine"]
    fn = _fn(seen)
    got = _call(lambda: [fn(t) for t in _TURNOVERS]) if fn is not None else None
    values = [_real(v) for v in got] if isinstance(got, list) else None
    if values is None or any(v is None for v in values):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    left, right, top, bottom = 52, 322, 44, 194

    def sx(t: float) -> float:
        return left + (right - left) * t / _TURNOVERS[-1]

    def sy(v: float) -> float:
        return bottom - (bottom - top) * max(0.0, min(v, _FINE_TOP)) / _FINE_TOP

    parts = [f'<line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" style="stroke:var(--ea-line);stroke-width:1"/>',
             f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" style="stroke:var(--ea-line);stroke-width:1"/>']
    for v in (0, 50, 100, 150):   # millions of euros
        parts.append(_t(left - 4, sy(v * 10 ** 6) + 4, str(v), 10.5, 400, "var(--ea-ink-3)", "end"))
    for t in (0, 0.5, 1, 1.5, 2):   # billions of euros
        label = f"{t:g}".replace(".", ",") if lang == "nl" else f"{t:g}"
        parts.append(_t(sx(t * 10 ** 9), bottom + 14, label, 10.5, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(left, 34, w["y"] + " · " + {"en": "million", "nl": "miljoen"}[lang], 10.5, 400, "var(--ea-ink-2)"))
    parts.append(_t(right, bottom + 28, w["x"] + " · " + {"en": "billion", "nl": "miljard"}[lang], 10.5, 400,
                    "var(--ea-ink-2)", "end"))
    act = " ".join(f"{sx(t):.1f},{sy(max_fine(t)):.1f}" for t in _TURNOVERS)
    mine = " ".join(f"{sx(t):.1f},{sy(v):.1f}" for t, v in zip(_TURNOVERS, values))
    parts.append(f'<polyline points="{act}" style="fill:none;stroke:var(--ea-ink-3);stroke-width:1.5;'
                 f'stroke-dasharray:5 4"/>')
    wrong = [(t, v) for t, v in zip(_TURNOVERS, values) if not math.isclose(v, max_fine(t), rel_tol=1e-6, abs_tol=1)]
    ink = "var(--ea-loss)" if wrong else "var(--ea-ink)"
    parts.append(f'<polyline points="{mine}" style="fill:none;stroke:{ink};stroke-width:2"/>')
    parts.append(f'<line x1="0" y1="10" x2="20" y2="10" style="stroke:{ink};stroke-width:2"/>'
                 + _t(25, 14, w["mine"], 10.5, 400, "var(--ea-ink-2)"))
    parts.append(f'<line x1="150" y1="10" x2="170" y2="10" style="stroke:var(--ea-ink-3);stroke-width:1.5;'
                 f'stroke-dasharray:5 4"/>' + _t(175, 14, w["act"], 10.5, 400, "var(--ea-ink-2)"))
    svg = _svg(bottom + 34, w["alt"], parts)
    if not wrong:
        said = _note(w["right"])
    else:
        t, v = next((t, v) for t, v in reversed(list(zip(_TURNOVERS, values))) if (t, v) in wrong)
        text_ = w["off"].format(turnover=millions(t, lang) if t else "0", got=_amount(v, lang),
                                want=_amount(max_fine(t), lang))
        if any(v > _FINE_TOP for v in values):
            text_ += " " + w["above"]
        said = _note(text_, _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def _amount(v: float, lang: str) -> str:
    """Euros for the text under a picture: 140 million, 14 billion, or the plain number below a million."""
    return millions(v, lang) if abs(v) >= 10 ** 6 else number(v, 0 if float(v).is_integer() else 2, lang)


def _plain_number(v: float) -> str:
    """A number of euros the way code writes it: 140000000.0, 35000000."""
    return str(int(v)) if float(v).is_integer() and abs(v) < 1e15 else f"{v:.6g}"


# ======== the exercises ===================================================================================================

def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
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


def _same_number(a, b) -> bool:
    """The same number, within one part in a billion."""
    ra, rb = _real(a), _real(b)
    if ra is None or rb is None:
        return check.same_value(a, b)
    return math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-6)


def _show_number(v) -> str:
    r = _real(v)
    text_ = _plain_number(r) if r is not None else check._as_value(v)
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


# exercise 1: tier_counts
_N_HEAD = ("def tier_counts(uses, tiers):\n"
           "    counts = {\"unacceptable\": 0, \"high\": 0, \"limited\": 0, \"minimal\": 0}\n"
           "    for use in uses:\n"
           "        level = tiers[use]\n")
_N_END = "    return counts\n"


def _n(line: str) -> str:
    return _N_HEAD + f"        {line}\n" + _N_END


_N_START = _n("...")
_N = _n("counts[level] = counts[level] + 1")
_N_ONE = _n("counts[level] = 1")
_N_EARLY = _N_HEAD + "        counts[level] = counts[level] + 1\n        return counts\n"

# exercise 2: max_fine
_F_HEAD = ("def max_fine(turnover):\n"
           "    fixed = 35 * 10 ** 6\n")
_F_END = "    return max(fixed, share)\n"


def _f(expression: str) -> str:
    return _F_HEAD + f"    share = {expression}\n" + _F_END


_F_START = _f("...")
_F = _f("0.07 * turnover")
_F_SEVEN = _f("7 * turnover")
_F_SEVENTY = _f("0.7 * turnover")
_F_LOWER = _F.replace("max(fixed, share)", "min(fixed, share)")

# two made-up uses with a table of their own: a function that reads C.TIERS, and not the table it gets, counts 0
_OWN = (["x", "y", "x"], {"x": "high", "y": "minimal"})

MORAVEC = Sort(
    name="moravec",
    groups={
        "people": {"en": "Hard for people, easy for a computer", "nl": "Moeilijk voor mensen, makkelijk voor een computer"},
        "robot": {"en": "Easy for people, hard for a robot", "nl": "Makkelijk voor mensen, moeilijk voor een robot"},
    },
    items={
        "divide": {"en": "**Long division.** Divide 7,346,912 by 4,817, to ten decimal places.",
                   "nl": "**Een staartdeling.** Deel 7.346.912 door 4.817, tot op tien decimalen."},
        "chess": {"en": "**Chess.** Beat the world champion at chess.",
                  "nl": "**Schaken.** Winnen van de wereldkampioen schaken."},
        "numbers": {"en": "**A thousand numbers.** Learn 1,000 phone numbers by heart in a minute, and say the 637th.",
                    "nl": "**Duizend nummers.** In een minuut 1.000 telefoonnummers uit je hoofd leren, en het 637e opzeggen."},
        "tic-tac-toe": {"en": "**Every game of tic-tac-toe.** Make all 549,946 calls of minimax on the empty board, without one slip.",
                        "nl": "**Elk potje boter-kaas-en-eieren.** Alle 549.946 aanroepen van minimax op het lege bord doen, zonder één vergissing."},
        "coffee": {"en": "**Coffee in a strange kitchen.** Walk into a house you have never seen, find the coffee and a cup, and make a cup of coffee.",
                   "nl": "**Koffie in een vreemde keuken.** Een huis binnenlopen waar je nooit was, de koffie en een kopje vinden, en koffie zetten."},
        "laundry": {"en": "**A basket of laundry.** Take crumpled clothes from a basket, one at a time, and fold each one.",
                    "nl": "**Een mand was.** Verfrommelde kleren één voor één uit een mand pakken, en elk stuk opvouwen."},
        "laces": {"en": "**Shoelaces.** Tie the laces of a pair of shoes in a bow.",
                  "nl": "**Veters.** De veters van een paar schoenen strikken."},
        "table": {"en": "**Clearing the table.** Clear a table after dinner: plates, glasses and cutlery of every shape, without breaking anything.",
                  "nl": "**De tafel afruimen.** Een tafel afruimen na het eten: borden, glazen en bestek in alle vormen, zonder iets te breken."},
    },
    solution={"divide": "people", "chess": "people", "numbers": "people", "tic-tac-toe": "people",
              "coffee": "robot", "laundry": "robot", "laces": "robot", "table": "robot"},
    nudge={
        "divide": {"en": "How long does a pocket calculator take for this, and how long would you?",
                   "nl": "Hoe lang doet een rekenmachine hierover, en hoe lang zou je er zelf over doen?"},
        "chess": {"en": "Since 1997, who wins at chess: the best person, or a program?",
                  "nl": "Wie wint er sinds 1997 met schaken: de beste mens, of een programma?"},
        "numbers": {"en": "For a computer, 1,000 phone numbers are a few kilobytes of memory. Could you learn them in a minute?",
                    "nl": "Voor een computer zijn 1.000 telefoonnummers een paar kilobyte geheugen. Zou jij de nummers in een minuut leren?"},
        "tic-tac-toe": {"en": "Your minimax made all these calls in a few seconds. How long would they take you by hand?",
                        "nl": "Je minimax deed al deze aanroepen in een paar seconden. Hoe lang zou je er met de hand over doen?"},
        "coffee": {"en": "A person does this without thinking. Does a robot know where the cups are in a house it has never seen?",
                   "nl": "Een mens doet dit zonder nadenken. Weet een robot waar de kopjes staan in een huis waar de robot nooit was?"},
        "laundry": {"en": "Every shirt in the basket lies crumpled in another way. Is that easy for a robot's hand, or for yours?",
                    "nl": "Elk shirt in de mand ligt anders verfrommeld. Is dat makkelijk voor een robothand, of voor jouw hand?"},
        "laces": {"en": "A child of six learns this. What must a robot be able to do for it: see, feel, or both?",
                  "nl": "Een kind van zes leert dit. Wat moet een robot kunnen om dit te doen: zien, voelen, of allebei?"},
        "table": {"en": "Glasses, plates and forks each ask for another grip. Who does that without thinking?",
                  "nl": "Glazen, borden en vorken vragen elk om een andere greep. Wie doet dat zonder nadenken?"},
    },
    texts={
        "missing": {"en": "I cannot see your choices. Run the cell with the eight tasks again.",
                    "nl": "Ik zie je keuzes niet. Voer de cel met de acht taken opnieuw uit."},
        "empty": {"en": "Put each task in the column that fits it.",
                  "nl": "Zet elke taak in de kolom die erbij past."},
        "unfinished": {"en": "Everything you sorted so far is right. Sort the rest too ({n} to go).",
                       "nl": "Wat je tot nu toe indeelde klopt allemaal. Deel ook de rest in (nog {n})."},
        "wrong": {"en": "*{item}* fits the other column better.",
                  "nl": "*{item}* past beter bij de andere kolom."},
        "correct": {"en": "All {n} are right. Arithmetic, chess, remembering and searching every game are hard for people and easy for a computer. Seeing, grasping and moving in a world that is never twice the same are easy for people, and in 2026 still hard for a robot: Moravec's paradox.",
                    "nl": "Alle {n} kloppen. Rekenen, schaken, onthouden en elk potje doorzoeken zijn moeilijk voor mensen en makkelijk voor een computer. Zien, pakken en bewegen in een wereld die nooit twee keer hetzelfde is, zijn makkelijk voor mensen, en in 2026 nog moeilijk voor een robot: de paradox van Moravec."},
    },
)

EXERCISES = {
    "counts": FunctionBox(
        name="counts",
        function="tier_counts",
        start=_N_START,
        solution=_N,
        visible=[(BANK, TIERS)],
        hidden=[([], TIERS), (["chatbot", "chatbot"], TIERS), (["social-score"], TIERS), (ALL_USES, TIERS), _OWN],
        first=[_DOTS],
        picture=counts_picture,
        mistakes=[
            Mistake("set-one", wrong=_N_ONE,
                    en="`{call}` gives {got}, and it should give {want}: a level with three uses still shows 1. Does your line add 1 to the count so far, or put 1 in its place?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een niveau met drie toepassingen staat nog op 1. Telt je regel 1 op bij wat er al stond, of zet je regel er 1 neer?"),
            Mistake("return-early", wrong=_N_EARLY,
                    en="`{call}` gives {got}, and it should give {want}: only the first use is counted. Does `return counts` still stand under the loop, at the level of `for`, and not inside it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: alleen de eerste toepassing is geteld. Staat `return counts` nog onder de loop, op de hoogte van `for`, en niet erin?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a line that adds 1 to the count of `level` in `counts`.",
                      "nl": "Vervang de `...` door een regel die 1 optelt bij het aantal van `level` in `counts`."},
            "arguments": {"en": "The check calls `{call}`, with a list of uses and a dictionary, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(uses, tiers)`?",
                          "nl": "De check roept `{call}` aan, met een lijst toepassingen en een dictionary, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(uses, tiers)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your line make `counts[level]` one more for every use?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Maakt je regel `counts[level]` één hoger voor elke toepassing?"},
            "almost": {"en": "Right for the bank. But `{call}` gives {got}, and it should give {want}. Does your function count the uses and the table it gets, and not fixed numbers?",
                       "nl": "Goed voor de bank. Maar `{call}` geeft {got}, en het moet {want} zijn. Telt je functie de toepassingen en de tabel die de functie krijgt, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return counts`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return counts`?"},
            "correct": {"en": "Right in all {n} cases. The bank has 1 use at the top, the emotions of staff, which it may not use; 2 with strict requirements, credit scores and CV screening; 1 that must say it is an AI, the chatbot; and 3 with no new duties. In the picture: which level holds the most uses?",
                        "nl": "Goed in alle {n} gevallen. De bank heeft 1 toepassing bovenaan, de emoties van personeel, en mag deze toepassing niet gebruiken; 2 met strenge eisen, kredietscores en cv's selecteren; 1 die moet zeggen dat het een AI is, de chatbot; en 3 zonder nieuwe plichten. In de afbeelding: op welk niveau staan de meeste toepassingen?"},
        },
    ),
    "fine": FunctionBox(
        name="fine",
        function="max_fine",
        start=_F_START,
        solution=_F,
        visible=[(TURNOVER,)],
        hidden=[(100 * 10 ** 6,), (500 * 10 ** 6,), (0,), (10 ** 10,), (6 * 10 ** 11,)],
        show=_show_number,
        compare=_same_number,
        first=[_DOTS],
        picture=fine_picture,
        mistakes=[
            Mistake("seven", wrong=_F_SEVEN,
                    en="`{call}` gives {got}, and it should give {want}: seven times the turnover, not 7% of it. How do you write 7% as a number?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zeven keer de omzet, niet 7% ervan. Hoe schrijf je 7% als getal?"),
            Mistake("seventy", wrong=_F_SEVENTY,
                    en="`{call}` gives {got}, and it should give {want}: 70% of the turnover. How many hundredths of the turnover is 7%?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: 70% van de omzet. Hoeveel honderdsten van de omzet is 7%?"),
            Mistake("lower", wrong=_F_LOWER,
                    en="`{call}` gives {got}, and it should give {want}: the lower of the two. That is the rule for small and medium-sized companies and start-ups. For the other companies, which of the two counts?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de laagste van de twee. Dat is de regel voor kleine en middelgrote bedrijven en start-ups. Welke van de twee telt bij de andere bedrijven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with 7% of `turnover`, in euros.",
                      "nl": "Vervang de `...` door 7% van `turnover`, in euro."},
            "arguments": {"en": "The check calls `{call}`, with one number, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(turnover)`?",
                          "nl": "De check roept `{call}` aan, met één getal, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(turnover)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `share` 7 hundredths of `turnover`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `share` 7 honderdsten van `turnover`?"},
            "almost": {"en": "Right for 2 billion euros. But `{call}` gives {got}, and it should give {want}. Does `share` use the `turnover` your function gets, and not a fixed number?",
                       "nl": "Goed voor 2 miljard euro. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt `share` de `turnover` die je functie krijgt, en geen vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return max(fixed, share)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return max(fixed, share)`?"},
            "correct": {"en": "Right in all {n} cases. A turnover of 2 billion euros allows a fine of up to 140 million; a turnover of 100 million still allows 35 million, since 7% of it is only 7 million. In the picture: from what turnover on does the 7% count?",
                        "nl": "Goed in alle {n} gevallen. Een omzet van 2 miljard euro maakt een boete tot 140 miljoen mogelijk; een omzet van 100 miljoen nog altijd 35 miljoen, want 7% ervan is slechts 7 miljoen. In de afbeelding: vanaf welke omzet telt de 7%?"},
        },
    ),
    "moravec": MORAVEC,
}

# The lesson is done when these are correct. "banned" is the choice question at the end.
REQUIRED = ["counts", "fine", "moravec", "banned"]

_SORTED = dict(MORAVEC.solution)

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("counts", _N_START, "empty", None),
    ("counts", "", "empty", None),
    ("counts", _N, "correct", None),
    ("counts", _n("counts[level] = 1 + counts[level]"), "correct", None),
    ("counts", _n("counts[tiers[use]] = counts[tiers[use]] + 1"), "correct", None),
    ("counts", _N_ONE, "wrong", "set-one"),
    ("counts", _N_EARLY, "wrong", "return-early"),
    ("counts", _n("counts[level] = counts[level] + 2"), "wrong", None),
    ("counts", _n("counts[level] = counts[level] + len(uses)"), "wrong", None),
    ("counts", "def tier_counts(uses, tiers):\n    return {\"unacceptable\": 1, \"high\": 2, \"limited\": 1, \"minimal\": 3}\n",
     "almost", None),
    ("counts", _n("counts[use] = counts[use] + 1"), "error", None),
    ("counts", _N.replace("def tier_counts(uses, tiers):", "def tier_counts(uses):"), "error", "arguments"),
    ("counts", _N.replace("    return counts\n", ""), "wrong", "no-return"),
    ("counts", _N.replace("    return counts\n", "    print(counts)\n"), "wrong", "prints"),
    ("counts", _N.replace("    return counts\n", "    extra = ...\n    return counts\n"), "wrong", "dots-left"),
    ("counts", "x = 1\n", "wrong", "no-function"),
    ("fine", _F_START, "empty", None),
    ("fine", "", "empty", None),
    ("fine", _F, "correct", None),
    ("fine", _f("turnover * 0.07"), "correct", None),
    ("fine", _f("7 / 100 * turnover"), "correct", None),
    ("fine", _f("turnover / 100 * 7"), "correct", None),
    ("fine", _F_SEVEN, "wrong", "seven"),
    ("fine", _F_SEVENTY, "wrong", "seventy"),
    ("fine", _F_LOWER, "wrong", "lower"),
    ("fine", _f("0.07"), "wrong", None),
    ("fine", _f("140 * 10 ** 6"), "almost", None),
    ("fine", _f("0.07 * turnovr"), "error", None),
    ("fine", _F.replace("def max_fine(turnover):", "def max_fine(turnover, year):"), "error", "arguments"),
    ("fine", _F.replace("    return max(fixed, share)\n", ""), "wrong", "no-return"),
    ("fine", _F.replace("    return max(fixed, share)\n", "    print(max(fixed, share))\n"), "wrong", "prints"),
    ("fine", _F.replace("    return max(fixed, share)\n", "    extra = ...\n    return max(fixed, share)\n"), "wrong",
     "dots-left"),
    ("fine", "x = 1\n", "wrong", "no-function"),
    ("moravec", {}, "empty", None),
    ("moravec", _SORTED, "correct", None),
    ("moravec", {"divide": "people", "coffee": "robot"}, "wrong", "unfinished"),
    ("moravec", _SORTED | {"divide": "robot"}, "wrong", "wrong:divide"),
    ("moravec", _SORTED | {"chess": "robot"}, "wrong", "wrong:chess"),
    ("moravec", _SORTED | {"numbers": "robot"}, "wrong", "wrong:numbers"),
    ("moravec", _SORTED | {"tic-tac-toe": "robot"}, "wrong", "wrong:tic-tac-toe"),
    ("moravec", _SORTED | {"coffee": "people"}, "wrong", "wrong:coffee"),
    ("moravec", _SORTED | {"laundry": "people"}, "wrong", "wrong:laundry"),
    ("moravec", _SORTED | {"laces": "people"}, "wrong", "wrong:laces"),
    ("moravec", _SORTED | {"table": "people"}, "wrong", "wrong:table"),
]
