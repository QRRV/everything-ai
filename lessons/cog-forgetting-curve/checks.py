# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson cog-forgetting-curve: Ebbinghaus's savings and the replication of Murre and Dros, the
formula of 1885, the course's savings and recall, the exercises with their known mistakes, the idea picture of the
forgetting curve, and the pictures of the learner's savings on seven delays and of the learner's recall on a schedule of
reviews.

Sources, read on 30 November 2026. Hermann Ebbinghaus, Memory: A Contribution to Experimental Psychology (1885,
translated by Henry A. Ruger and Clara E. Bussenius, 1913), archive.org: "The tests were all made upon myself and have
primarily only individual significance."; p. 8, "The second learning requires noticeably less time or a noticeably
smaller number of repetitions than the first."; pp. 22-23, a list counted as learned "when, the initial syllable being
given, a series could be recited at the first attempt, without hesitation, at a certain rate, and with the
consciousness of being correct."
Jaap M. J. Murre and Joeri Dros, "Replication and Analysis of Ebbinghaus' Forgetting Curve", PLoS One, Vol. 10, No. 7
(2015), e0120644, doi 10.1371/journal.pone.0120644: "We present a successful replication of Ebbinghaus' classic
forgetting curve from 1880 based on the method of savings."; "One subject spent 70 hours learning lists and relearning
them"; "The results are similar to Ebbinghaus' original data."; "Savings is defined as the relative amount of time saved
on the second learning trial as a result of having had the first."; "If it takes just as long to relearn the list as it
took to learn it originally, then savings is 0."; the example "(5/25 = 0.2 or 20%)"; Table 3, the savings of
Ebbinghaus after 20 minutes, 1 hour, 9 hours, 1 day, 2 days, 6 days and 31 days, 0.582, 0.442, 0.358, 0.337, 0.278,
0.254 and 0.211, drawn at 19 minutes, 63 minutes and 8.75 hours for the first three, and of the replication, 0.472,
0.373, 0.276, 0.317, 0.230, 0.168 and 0.041; the formula of 1885, "Q(t) = 1.84 / ((log t)^1.25 + 1.84), where the log is
taken with base 10", with t in minutes; "savings after 1 day (or 2 days) seems higher than expected."
English Wikipedia, "Serial-position effect": "the tendency of a person to recall the first and last items in a series
best, and the middle items worst."; "people tend to begin recall with the end of the list, recalling those items best
(the recency effect)."; "Among earlier list items, the first few items are recalled more frequently than the middle
items (the primacy effect)."; "One suggested reason for the primacy effect is that the initial items presented are most
effectively stored in long-term memory"; "One theorised reason for the recency effect is that these items are still
present in working memory when recall is solicited."; a distractor task, "if exceeding 15 to 30 seconds in duration,
can cancel out the recency effect." (Bjork and Whitten, 1974).
Nelson F. Liu and colleagues, "Lost in the Middle: How Language Models Use Long Contexts", Transactions of the
Association for Computational Linguistics, Vol. 12 (2024), pp. 157-173, doi 10.1162/tacl_a_00638: "performance is often highest when relevant information occurs at the
beginning or end of the input context"; "significantly degrades when models must access relevant information in the
middle of long contexts"; section 6.3, "The U-shaped curve we observe in this work has a connection in psychology known
as the serial-position effect".
English Wikipedia, "Spacing effect": "The spacing effect demonstrates that learning is more effective when study
sessions are spaced out."; on Cepeda and colleagues (2006), "participants who used spaced practice on memory tasks
outperformed those using massed practice in 259 out of 271 cases." Nicholas J. Cepeda and colleagues, "Distributed
practice in verbal recall tasks: A review and quantitative synthesis", Psychological Bulletin, Vol. 132, No. 3 (2006),
pp. 354-380, PubMed 16719566: "This review found 839 assessments of distributed practice in 317 experiments located in
184 articles."; "the ISI producing maximal retention increased as retention interval increased". Nicholas J. Cepeda and
colleagues, "Spacing effects in learning: a temporal ridgeline of optimal retention", Psychological Science, Vol. 19,
No. 11 (2008), pp. 1095-1102, PubMed 19076480: "more than 1,350 individuals were taught a set of facts"; "after a gap of
up to 3.5 months"; "A final test was administered at a further delay of up to 1 year."; "The optimal gap increased as
test delay increased."; "the optimal gap declined from about 20 to 40% of a 1-week test delay" "to about 5 to 10% of a
1-year test delay."
Henry L. Roediger III and Jeffrey D. Karpicke, "Test-Enhanced Learning: Taking Memory Tests Improves Long-Term
Retention", Psychological Science, Vol. 17, No. 3 (2006), pp. 249-255: "Testing is a powerful means of improving
learning, not just assessing it."; experiment 1, 120 students, a week later "The tested group recalled 56% of the
material, whereas the restudy group recalled only 42%"; experiment 2, 180 students in the groups SSSS, SSST and STTT,
after 5 minutes "(83% vs. 78%)" and "the STTT group (71%)", after a week "The STTT group recalled more than the SSST
group (61% vs. 56%)" and "the SSSS group (40%)"; Table 2, how well the groups expected to remember the text a week
later, from 1 (not very well) to 7 (very well): SSSS 4.8, SSST 4.2, STTT 4.0; "Testing has a powerful effect on
long-term retention."
Burr Settles and Brendan Meeder, "A Trainable Spaced Repetition Model for Language Learning", Proceedings of the 54th
Annual Meeting of the Association for Computational Linguistics (2016), pp. 1848-1858, doi 10.18653/v1/P16-1174: "We
present half-life regression (HLR), a novel model for spaced repetition practice"; equation 1, p = 2^(-delta/h), the
chance p of recalling a word delta days after it was last practiced, with h its half-life; "Central to the theory of
memory is the Ebbinghaus model, also known as the forgetting curve (Ebbinghaus, 1885)."; "12.9 million student-word
lesson and practice session traces"; "HLR was able to improve Duolingo daily student engagement by 12% in an
operational user study."
The times of 1000 seconds for learning and of 418 to 789 seconds for relearning are made up for this lesson, chosen so
that their savings are those of Ebbinghaus. The schedule of reviews on days 0, 1, 3, 7 and 15, with a half-life that
starts at 1 day and doubles after each review, is the lesson's own example. Every value a learner's code gives back is
shown through html.escape."""
import ast
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-forgetting-curve"
LANGS = ("en", "nl")

# ======== the course's functions ==========================================================================================

DELAYS = [19, 63, 525, 1440, 2880, 8640, 44640]   # minutes: 20 minutes, 1 hour, 9 hours, 1, 2, 6 and 31 days
EBBINGHAUS = [0.582, 0.442, 0.358, 0.337, 0.278, 0.254, 0.211]   # savings, Murre and Dros (2015), Table 3
DROS = [0.472, 0.373, 0.276, 0.317, 0.230, 0.168, 0.041]         # the replication, same table
K, POWER = 1.84, 1.25   # the formula of 1885: K / (log10(t) ** POWER + K), t in minutes
FIRST = 1000            # made up: seconds to learn a list the first time
AGAIN = [418, 558, 642, 663, 722, 746, 789]   # made up: seconds to relearn it, so that the savings are Ebbinghaus's


def curve(minutes: float) -> float:
    """Ebbinghaus's formula of 1885: the savings after minutes."""
    return K / (math.log10(minutes) ** POWER + K)


def savings(first, second):
    """The share of the first learning time that relearning saved."""
    saved = first - second
    return saved / first


def recall(days, half_life):
    """The chance to recall a word days after the last practice, with a half-life in days (Settles and Meeder)."""
    halvings = days / half_life
    return 2 ** -halvings


REVIEWS = [0, 1, 3, 7, 15]   # the lesson's own schedule: a review on these days
END = 30                     # the schedule runs to day 30
STEP = 0.25                  # the picture computes the chance every quarter of a day


def schedule(fn=recall) -> list:
    """(day, chance) every STEP days up to END: after each review, the half-life doubles, starting at 1 day."""
    points = []
    for k in range(int(END / STEP) + 1):
        day = k * STEP
        last = [r for r in REVIEWS if r <= day][-1]
        half_life = 2 ** REVIEWS.index(last)
        points.append((day, fn(day - last, half_life)))
    return points


def numbers() -> dict:
    """The numbers the lesson's text gives: the savings, the formula at three delays, and the chance before each review."""
    before = [recall(b - a, 2 ** k) for k, (a, b) in enumerate(zip(REVIEWS, REVIEWS[1:]))]
    return {"savings": [round(savings(FIRST, s), 3) for s in AGAIN],
            "curve": [round(curve(t), 3) for t in (19, 1440, 44640)],
            "before": [round(p, 3) for p in before],
            "gaps": [b - a for a, b in zip(REVIEWS, REVIEWS[1:])],
            "next": REVIEWS[-1] + 2 ** (len(REVIEWS) - 1),
            "alone": recall(END, 1)}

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



# the forgetting curve on a time axis in factors of ten: from 10 minutes to about 6 weeks
_LX0, _LX1, _LOG0, _LOG1 = 40.0, 318.0, 1.0, 4.8
_TICKS = (0, 1, 2, 3, 5, 6)   # the delays with a label below the axis; 2 days has a tick only


def _lx(minutes: float) -> float:
    return _LX0 + (math.log10(minutes) - _LOG0) / (_LOG1 - _LOG0) * (_LX1 - _LX0)


def _ly(share: float, top: float, height: float, most: float) -> float:
    return top + height * (1 - share / most)


def _dot(x: float, y: float, fill: str, stroke: str, dash: str = "", r: float = 2.6) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.1{dashed}"/>')


def _curve_path(top: float, height: float, most: float, stroke: str) -> str:
    """Ebbinghaus's formula of 1885 from 10 minutes to the end of the axis, as one line."""
    points = []
    for k in range(61):
        minutes = 10 ** (_LOG0 + (_LOG1 - _LOG0) * k / 60)
        points.append(f"{_lx(minutes):.1f},{_ly(curve(minutes), top, height, most):.1f}")
    return f'<polyline points="{" ".join(points)}" style="fill:none;stroke:{stroke};stroke-width:1.2"/>'


def _log_axes(top: float, height: float, most: float, grid: tuple, words: dict) -> list:
    """The axis of time in factors of ten with the seven delays, and the share from 0 to most with its grid."""
    ink2, line = "var(--ea-ink-2)", "var(--ea-line)"
    base = top + height
    parts = []
    for g in grid:
        y = _ly(g, top, height, most)
        parts.append(_line(_LX0, y, _LX1, y, line, 0.6 if g else 0.9))
        parts.append(_t(_LX0 - 4, y + 2.5, f"{round(g * 100)}%", 6.5, 400, ink2, "end"))
    for k, minutes in enumerate(DELAYS):
        x = _lx(minutes)
        parts.append(_line(x, base, x, base + 3, ink2, 0.9))
        if k in _TICKS:
            parts.append(_t(x, base + 11, words["delays"][k], 6.5, 400, ink2, "middle"))
    parts.append(_t((_LX0 + _LX1) / 2, base + 22, words["time"], 6.5, 400, ink2, "middle"))
    parts.append(_t(4, top - 7, words["share"], 6.5, 600, "var(--ea-ink)"))
    return parts


IDEA_TEXT = {
    "en": {
        "delays": ["20 min", "1 hour", "9 hours", "1 day", "2 days", "6 days", "31 days"],
        "time": "time since learning, in factors of ten",
        "share": "savings",
        "ebbinghaus": "Ebbinghaus",
        "dros": "replication, 2015",
        "formula": "formula of 1885",
        "alt": "The forgetting curve: savings against the time since learning, on an axis in factors of ten. Ebbinghaus's "
               "savings fall from 58% after 20 minutes to 44% after 1 hour, 34% after 1 day and 21% after 31 days. The "
               "replication of 2015 lies a little lower, from 47% to 4%. The formula of 1885 runs close to "
               "Ebbinghaus's points.",
    },
    "nl": {
        "delays": ["20 min", "1 uur", "9 uur", "1 dag", "2 dagen", "6 dagen", "31 dagen"],
        "time": "tijd sinds het leren, in factoren van tien",
        "share": "besparing",
        "ebbinghaus": "Ebbinghaus",
        "dros": "herhaling, 2015",
        "formula": "formule van 1885",
        "alt": "De vergeetcurve: de besparing tegen de tijd sinds het leren, op een as in factoren van tien. De besparing "
               "van Ebbinghaus daalt van 58% na 20 minuten naar 44% na 1 uur, 34% na 1 dag en 21% na 31 dagen. De "
               "herhaling van 2015 ligt iets lager, van 47% tot 4%. De formule van 1885 loopt dicht langs de punten "
               "van Ebbinghaus.",
    },
}


def _legend(x: float, y: float, words: dict) -> list:
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    return [_dot(x, y - 2.5, ink, ink), _t(x + 6, y, words["ebbinghaus"], 6.5, 400, ink),
            _dot(x, y + 8.5, "none", ink2), _t(x + 6, y + 11, words["dros"], 6.5, 400, ink2),
            _line(x - 4, y + 19.5, x + 3, y + 19.5, ink2, 1.2), _t(x + 6, y + 22, words["formula"], 6.5, 400, ink2)]


def idea_picture(lang: str) -> str:
    """Ebbinghaus's savings and those of the replication at the seven delays, with the formula of 1885; ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    top, height, most = 16.0, 104.0, 0.7
    parts = _log_axes(top, height, most, (0, 0.2, 0.4, 0.6), w)
    parts.append(_curve_path(top, height, most, ink2))
    for minutes, e, d in zip(DELAYS, EBBINGHAUS, DROS):
        parts.append(_dot(_lx(minutes), _ly(d, top, height, most), "none", ink2))
        parts.append(_dot(_lx(minutes), _ly(e, top, height, most), ink, ink))
    parts += _legend(236, top + 4, w)
    return _svg(top + height + 28, w["alt"], parts)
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
        "savings": {
            "title": "Your savings() on seven made-up relearning times",
            "intro": "Each dot is what your `savings` gives back for a first learning of 1000 seconds and one of the seven made-up relearning times, at the delay it belongs to. The line is Ebbinghaus's formula of 1885.",
            "none": "Your `savings` does not give back a number for each relearning time yet. The picture appears when it does.",
            "right": "Right: your savings are Ebbinghaus's, from 58% after 20 minutes to 21% after 31 days. Between which two delays do they fall the most?",
            "off": "At some delays, your savings differ from the course's, drawn dashed. Is the time saved divided by the time of the first learning?",
        },
        "recall": {
            "title": "Your recall() on a schedule of reviews",
            "intro": "The line is the chance to recall a word that your `recall` gives, every quarter of a day for 30 days. On each review day, the count starts again at 0 days, and the half-life doubles: 1 day, then 2, 4, 8 and 16 days. The review days are marked below the axis, and the dashed line is the same word without reviews.",
            "none": "Your `recall` does not give back a number for each day yet. The picture appears when it does.",
            "right": "Right: just before each review, the chance has dropped to 50%, and each gap is twice the one before: 1, 2, 4 and 8 days. Without reviews, the chance is close to 0 within a week. On which day would the next review come?",
            "off": "Your line differs from the course's, drawn dashed. Is the chance 100% right after a review, and 50% after one half-life?",
        },
        "delays": ["20 min", "1 hour", "9 hours", "1 day", "2 days", "6 days", "31 days"],
        "time": "time since learning, in factors of ten",
        "share": "savings",
        "chance": "chance to recall",
        "days": "days",
        "review": "review",
        "alone": "without reviews",
        "alt_savings": "Your savings at the seven delays: {rows}.",
        "alt_row": "{label}: {value}",
        "alt_recall": "Your chance to recall on the review days 0, 1, 3, 7 and 15, and a quarter of a day earlier: {rows}.",
    },
    "nl": {
        "savings": {
            "title": "Je savings() op zeven verzonnen tijden voor opnieuw leren",
            "intro": "Elke stip is wat je `savings` teruggeeft bij een eerste keer leren van 1000 seconden en één van de zeven verzonnen tijden voor opnieuw leren, bij de bijbehorende wachttijd. De lijn is de formule van Ebbinghaus uit 1885.",
            "none": "Je `savings` geeft nog geen getal terug voor elke tijd. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: je besparingen zijn de besparingen van Ebbinghaus, van 58% na 20 minuten tot 21% na 31 dagen. Tussen welke twee wachttijden daalt de besparing het meest?",
            "off": "Bij sommige wachttijden wijkt je besparing af van de besparing van de course, gestippeld getekend. Deel je de bespaarde tijd door de tijd van de eerste keer leren?",
        },
        "recall": {
            "title": "Je recall() op een schema van herhalingen",
            "intro": "De lijn is de kans om een woord terug te halen volgens je `recall`, elk kwart dag, 30 dagen lang. Op elke dag van herhaling begint de telling weer bij 0 dagen, en verdubbelt de halfwaardetijd: 1 dag, dan 2, 4, 8 en 16 dagen. Onder de as staan de dagen van herhaling, en de stippellijn is hetzelfde woord zonder herhalingen.",
            "none": "Je `recall` geeft nog geen getal terug voor elke dag. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: vlak voor elke herhaling is de kans gedaald tot 50%, en elk gat is twee keer zo groot als het vorige gat: 1, 2, 4 en 8 dagen. Zonder herhalingen ligt de kans binnen een week dicht bij 0. Op welke dag komt de volgende herhaling?",
            "off": "Je lijn wijkt af van de lijn van de course, gestippeld getekend. Is de kans 100% vlak na een herhaling, en 50% na één halfwaardetijd?",
        },
        "delays": ["20 min", "1 uur", "9 uur", "1 dag", "2 dagen", "6 dagen", "31 dagen"],
        "time": "tijd sinds het leren, in factoren van tien",
        "share": "besparing",
        "chance": "kans om terug te halen",
        "days": "dagen",
        "review": "herhaling",
        "alone": "zonder herhalingen",
        "alt_savings": "Je besparing bij de zeven wachttijden: {rows}.",
        "alt_row": "{label}: {value}",
        "alt_recall": "Je kans om terug te halen op de dagen van herhaling 0, 1, 3, 7 en 15, en een kwart dag eerder: {rows}.",
    },
}


def _number_ok(got) -> bool:
    return type(got) in (int, float) and math.isfinite(got)


def _close(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)


def _clip(v: float, low: float, high: float) -> float:
    return low if v < low else high if v > high else v


def _shown(v: float) -> str:
    return html.escape(f"{round(v, 3)}")


def savings_svg(got: list, words: dict, lang: str) -> tuple:
    """The learner's savings at the seven delays over the formula of 1885, with the course's dashed where one differs;
    True when one differs."""
    pred, loss, ink2 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)"
    top, height, most = 24.0, 104.0, 1.0
    parts = _log_axes(top, height, most, (0, 0.25, 0.5, 0.75, 1.0), words)
    parts.append(_curve_path(top, height, most, ink2))
    off = False
    rows = []
    for k, (minutes, again, mine) in enumerate(zip(DELAYS, AGAIN, got)):
        course = savings(FIRST, again)
        right = _close(mine, course)
        off = off or not right
        x = _lx(minutes)
        if not right:
            parts.append(_dot(x, _ly(course, top, height, most), "none", ink2, "2 1.5", 3.2))
        y = _ly(_clip(mine, -0.08, 1.04), top, height, most)
        color = pred if right else loss
        parts.append(_dot(x, y, color, color))
        rows.append(words["alt_row"].format(label=words["delays"][k], value=round(mine, 3)))
    return _svg(top + height + 28, words["alt_savings"].format(rows="; ".join(rows)), parts), off


def savings_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["savings"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = []
        for again in AGAIN:
            got = fn(FIRST, again)
            if not _number_ok(got):
                raise ValueError("not a number")
            out.append(got)
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = savings_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


_DX0, _DX1 = 40.0, 318.0   # the day axis of the schedule, from day 0 to END


def _dx(day: float) -> float:
    return _DX0 + day / END * (_DX1 - _DX0)


def _path(points: list, top: float, height: float, stroke: str, dash: str = "", width: float = 1.4) -> str:
    """A line through (day, chance) points, the jump at a review included."""
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    coords = " ".join(f"{_dx(d):.1f},{_ly(_clip(p, -0.05, 1.05), top, height, 1.0):.1f}" for d, p in points)
    return f'<polyline points="{coords}" style="fill:none;stroke:{stroke};stroke-width:{width}{dashed}"/>'


def recall_svg(got: list, words: dict, lang: str) -> tuple:
    """The learner's chance to recall on the schedule, the course's dashed when it differs, the same word without
    reviews dashed in gray, and the review days below the axis; True when the learner's line differs."""
    pred, loss, ink, ink2, ink3, line = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                         "var(--ea-ink-3)", "var(--ea-line)")
    top, height = 16.0, 100.0
    base = top + height
    course = schedule()
    off = any(not _close(p, q) for (_, p), (_, q) in zip(got, course))
    parts = []
    for g in (0, 0.5, 1.0):
        y = _ly(g, top, height, 1.0)
        parts.append(_line(_DX0, y, _DX1, y, line, 0.9 if g == 0 else 0.6, "3 2" if g == 0.5 else ""))
        parts.append(_t(_DX0 - 4, y + 2.5, f"{round(g * 100)}%", 6.5, 400, ink2, "end"))
    for day in range(0, END + 1, 5):
        parts.append(_t(_dx(day), base + 20, str(day), 6.5, 400, ink2, "middle"))
    for r in REVIEWS:
        x = _dx(r)
        parts.append(f'<polygon points="{x:.1f},{base + 3:.1f} {x - 3:.1f},{base + 9:.1f} {x + 3:.1f},{base + 9:.1f}" '
                     f'style="fill:{ink2}"/>')
    parts.append(_t((_DX0 + _DX1) / 2, base + 30, words["days"], 6.5, 400, ink2, "middle"))
    parts.append(_t(_dx(REVIEWS[-1]) + 5, base + 9, words["review"], 6.5, 400, ink2))
    parts.append(_t(4, top - 7, words["chance"], 6.5, 600, ink))
    alone = [(d, recall(d, 1)) for d, _ in course]
    parts.append(_path(alone, top, height, ink3, "2 2", 1.1))
    parts.append(_t(_dx(4), _ly(0.12, top, height, 1.0), words["alone"], 6.5, 400, ink2))
    if off:
        parts.append(_path(course, top, height, ink2, "3 2", 1.1))
    parts.append(_path(got, top, height, pred if not off else loss))
    marks = []
    for r in REVIEWS:
        k = int(r / STEP)
        marks.append(f"{r}: {round(got[k][1], 3)}")
        if k > 0:
            marks.append(f"{r - STEP}: {round(got[k - 1][1], 3)}")
    return _svg(base + 35, words["alt_recall"].format(rows="; ".join(marks)), parts), off


def recall_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["recall"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def checked(days, half_life):
        got = fn(days, half_life)
        if not _number_ok(got):
            raise ValueError("not a number")
        return got

    def run_():
        return schedule(checked)

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = recall_svg(got, words, lang)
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

# exercise 1: savings
_V_HEAD = ("def savings(first, second):\n"
           "    saved = first - second\n")


def _sv(fill: str) -> str:
    return _V_HEAD + f"    return {fill}\n"


_V_START = _sv("...")
_V = _sv("saved / first")
_V_SECOND = _sv("saved / second")
_V_LEFT = _sv("second / first")
_V_TIME = _sv("saved")
_V_ABS = _sv("abs(saved) / first")

# exercise 2: recall
_R_HEAD = ("def recall(days, half_life):\n"
           "    halvings = days / half_life\n")


def _rc(fill: str) -> str:
    return _R_HEAD + f"    return {fill}\n"


_R_START = _rc("...")
_R = _rc("2 ** -halvings")
_R_GROW = _rc("2 ** halvings")
_R_LINE = _rc("1 - halvings / 2")
_R_DAYS = _rc("2 ** -days")
_R_TIMES = _rc("0.5 * halvings")
_R_WHOLE = _rc("0.5 ** int(halvings)")

EXERCISES = {
    "savings": FunctionBox(
        name="savings",
        function="savings",
        start=_V_START,
        solution=_V,
        visible=[(25, 20), (1000, 418), (900, 900)],
        hidden=[(1000, 789), (60, 0), (40, 50), (1000, 663), (12, 3), (7, 7), (90, 30.5)],
        python_values=True,
        first=[_DOTS],
        picture=savings_picture,
        mistakes=[
            Mistake("second", wrong=_V_SECOND,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the time saved by the time of relearning. Savings are a share of which time?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt de bespaarde tijd door de tijd van het opnieuw leren. Van welke tijd is de besparing een deel?"),
            Mistake("left", wrong=_V_LEFT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `second / first` is the share of the time that relearning still took, not the share it saved. Which time goes above the line?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `second / first` is het deel van de tijd dat opnieuw leren nog kostte, niet het deel dat het bespaarde. Welke tijd staat boven de streep?"),
            Mistake("time", wrong=_V_TIME,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `saved` is the time saved, in seconds or minutes, and savings are a share from 0 to 1. What do you divide it by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `saved` is de bespaarde tijd, in seconden of minuten, en de besparing is een deel van 0 tot 1. Waardoor deel je de bespaarde tijd?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of the first learning time that relearning saved.",
                      "nl": "Vervang de `...` door het deel van de eerste leertijd dat opnieuw leren bespaarde."},
            "arguments": {"en": "The check calls `{call}`, with the time of the first learning and the time of relearning, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(first, second)`?",
                          "nl": "De check roept `{call}` aan, met de tijd van de eerste keer leren en de tijd van het opnieuw leren, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(first, second)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is the time saved divided by the time of the first learning?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Deel je de bespaarde tijd door de tijd van de eerste keer leren?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. By the definition, what are the savings when relearning takes longer than the first learning?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat is volgens de definitie de besparing als opnieuw leren langer duurt dan de eerste keer?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: between which two delays do your savings fall the most?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: tussen welke twee wachttijden daalt je besparing het meest?"},
        },
    ),
    "recall": FunctionBox(
        name="recall",
        function="recall",
        start=_R_START,
        solution=_R,
        visible=[(0, 5), (7, 7), (10, 5)],
        hidden=[(3, 6), (1, 1), (30, 7), (90, 30), (2.5, 10), (14, 2), (0.25, 1)],
        python_values=True,
        first=[_DOTS],
        picture=recall_picture,
        mistakes=[
            Mistake("grow", wrong=_R_GROW,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your chance grows with time, and a chance is never above 1. Which sign should the exponent have?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je kans groeit met de tijd, en een kans is nooit groter dan 1. Welk teken hoort de exponent te hebben?"),
            Mistake("line", wrong=_R_LINE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your chance falls in a straight line and reaches 0 after two half-lives. After two halvings, what is left of 1?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je kans daalt in een rechte lijn en is 0 na twee halfwaardetijden. Wat blijft er na twee keer halveren over van 1?"),
            Mistake("days", wrong=_R_DAYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your exponent uses `days` and leaves out the half-life, so every word halves every day. Which name counts the half-lives that have passed?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je exponent gebruikt `days` en laat de halfwaardetijd weg, dus halveert elk woord elke dag. Welke naam telt hoeveel halfwaardetijden voorbij zijn?"),
            Mistake("times", wrong=_R_TIMES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `0.5 * halvings` multiplies by one half once, and halving again and again is a power. Which operator raises a number to a power?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `0.5 * halvings` vermenigvuldigt één keer met een half, en steeds opnieuw halveren is een macht. Met welke operator verhef je een getal tot een macht?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the chance to recall after `halvings` halvings.",
                      "nl": "Vervang de `...` door de kans om terug te halen na `halvings` keer halveren."},
            "arguments": {"en": "The check calls `{call}`, with a number of days and a half-life in days, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(days, half_life)`?",
                          "nl": "De check roept `{call}` aan, met een aantal dagen en een halfwaardetijd in dagen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(days, half_life)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is the chance 1 right after practice, and does it halve with every half-life?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is de kans 1 vlak na het oefenen, en halveert de kans bij elke halfwaardetijd?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does the chance also fall between two half-lives, such as after half a half-life?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Daalt de kans ook tussen twee halfwaardetijden, zoals na een halve halfwaardetijd?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how low has the chance dropped just before each review?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe ver is de kans gedaald vlak voor elke herhaling?"},
        },
    ),
}

# The lesson is done when these are correct. "middle" is the choice question at the end.
REQUIRED = ["savings", "recall", "middle"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("savings", _V_START, "empty", None),
    ("savings", "", "empty", None),
    ("savings", _V, "correct", None),
    ("savings", _sv("(first - second) / first"), "correct", None),
    ("savings", _sv("1 - second / first"), "correct", None),
    ("savings", _V_SECOND, "wrong", "second"),
    ("savings", _V_LEFT, "wrong", "left"),
    ("savings", _V_TIME, "wrong", "time"),
    ("savings", _V_ABS, "almost", None),
    ("savings", _sv("saved / 2"), "wrong", None),
    ("savings", _sv("saved / frist"), "error", None),
    ("savings", _V.replace("def savings(first, second):", "def savings(first):"), "error", "arguments"),
    ("savings", _V.replace("    return saved / first\n", "    if first < 0:\n        return saved / first\n"), "wrong", "unreached"),
    ("savings", _V.replace("return ", "result = "), "wrong", "no-return"),
    ("savings", _V.replace("    return saved / first\n", "    print(saved / first)\n"), "wrong", "prints"),
    ("savings", _V.replace("    return saved / first\n", "    extra = ...\n    return saved / first\n"), "wrong", "dots-left"),
    ("savings", "x = 1\n", "wrong", "no-function"),
    ("recall", _R_START, "empty", None),
    ("recall", "", "empty", None),
    ("recall", _R, "correct", None),
    ("recall", _rc("0.5 ** halvings"), "correct", None),
    ("recall", _rc("1 / 2 ** halvings"), "correct", None),
    ("recall", _R_GROW, "wrong", "grow"),
    ("recall", _R_LINE, "wrong", "line"),
    ("recall", _R_DAYS, "wrong", "days"),
    ("recall", _R_TIMES, "wrong", "times"),
    ("recall", _R_WHOLE, "almost", None),
    ("recall", _rc("2 ** -halvings / 2"), "wrong", None),
    ("recall", _rc("2 ** -halving"), "error", None),
    ("recall", _R.replace("def recall(days, half_life):", "def recall(days):"), "error", "arguments"),
    ("recall", _R.replace("    return 2 ** -halvings\n", "    if days < 0:\n        return 2 ** -halvings\n"), "wrong", "unreached"),
    ("recall", _R.replace("return ", "result = "), "wrong", "no-return"),
    ("recall", _R.replace("    return 2 ** -halvings\n", "    print(2 ** -halvings)\n"), "wrong", "prints"),
    ("recall", _R.replace("    return 2 ** -halvings\n", "    extra = ...\n    return 2 ** -halvings\n"), "wrong", "dots-left"),
    ("recall", "x = 1\n", "wrong", "no-function"),
]
