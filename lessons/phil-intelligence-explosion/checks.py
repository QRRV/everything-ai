# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-intelligence-explosion: I. J. Good's intelligence explosion (1965), Vinge's technological
singularity (1993), Bostrom's three kinds of superintelligence and three takeoff speeds (2014), and the question on
which the answer turns: does each improvement make the next one easier or harder? The course's model of
self-improvement: each step adds a tenth of the level to the power of the returns. The learner writes takeoff, which
counts the steps from level 1 to a limit with a while loop, and months, which turns a steady doubling time into the
months to a goal with log2. The pictures show the learner's takeoff for five kinds of returns, to 1,000 and on to a
million, and the learner's months for three tasks and two doubling times. And a choice: two experts who agree that AI
will help improve AI and disagree on years or days.

Sources, read on 30 November 2026. I. J. Good, "Speculations Concerning the First Ultraintelligent Machine", in F. L.
Alt and M. Rubinoff (eds.), Advances in Computers vol. 6, Academic Press, pp. 31-88; the volume is dated 1965 and came
out in 1966. p. 33: "Let an ultraintelligent machine be defined as a machine that can far surpass all the intellectual
activities of any man however clever. Since the design of machines is one of these intellectual activities, an
ultraintelligent machine could design even better machines; there would then unquestionably be an "intelligence
explosion," and the intelligence of man would be left far behind [...]. Thus the first ultraintelligent machine is the
last invention that man need ever make, provided that the machine is docile enough to tell us how to keep it under
control." p. 78: "more probable than not that, within the twentieth century," such a machine would be built.
S. Ulam, "John von Neumann, 1903-1957", Bulletin of the AMS 64 (3, part 2), 1958, as quoted by Vinge: "One
conversation centered on the ever accelerating progress of technology and changes in the mode of human life, which
gives the appearance of approaching some essential singularity in the history of the race beyond which human affairs,
as we know them, could not continue." V. Vinge, "The Coming Technological Singularity: How to Survive in the
Post-Human Era", VISION-21 Symposium, NASA Lewis Research Center and Ohio Aerospace Institute, 30-31 March 1993:
"Within thirty years, we will have the technological means to create superhuman intelligence. Shortly after, the human
era will be ended."; "I'll be surprised if this event occurs before 2005 or after 2030."; "It is a point where our
models must be discarded and a new reality rules."; "an exponential runaway beyond any hope of control". N. Bostrom,
"Superintelligence: Paths, Dangers, Strategies", Oxford University Press, 2014, read through others (K. Grace's
reading group, 2014; M. Brundage's review in Futures, 2015; L. Trazzi and R. Yampolskiy, arXiv 1808.03644): speed
superintelligence, which "can do all that a human intellect can do, but much faster", collective superintelligence and
quality superintelligence; a slow takeoff over decades or centuries, a moderate one over months or years, a fast one
over minutes, hours or days; the rate of change in intelligence as optimization power divided by recalcitrance (p. 65).
R. Kurzweil, singularity.com: "I set the date for the Singularity [...] as 2045."; "The Singularity Is Nearer"
(2024): a Turing test "would be passed by 2029", predicted in 1999 and repeated in 2005. D. J. Chalmers, "The
Singularity: A Philosophical Analysis", Journal of Consciousness Studies 17 (2010) 7-65: AI, AI+ and AI++, each
"absent defeaters"; a "proportionality thesis": increases in intelligence "always lead to proportionate increases in
the capacity to design intelligent systems"; "diminishing returns: perhaps beyond a certain point, a 10% increase in
intelligence yields only a 5% increase at the next generation, which yields only a 2.5% increase at the next
generation, and so on"; diminishing returns "pose perhaps the most serious structural obstacle". T. Walsh, "The
Singularity May Never Be Near", arXiv 1602.06462, 20 February 2016: six arguments, among them the fast thinking dog
("a faster thinking dog is still unlikely to play chess") and diminishing returns, where a system "will never get
beyond doubling its overall intelligence". METR, "Measuring AI Ability to Complete Long Tasks", arXiv 2503.14499, 18
March 2025: "current frontier AI models such as Claude 3.7 Sonnet have a 50% time horizon of around 50 minutes.
Furthermore, frontier AI time horizon has been doubling approximately every seven months since 2019, though the trend
may have accelerated in 2024." METR, "Time Horizon 1.1", 29 January 2026: a doubling time of 196 days over the whole
period, 131 days since 2023 and 89 days since 2024. metr.org/time-horizons, last updated 8 September 2026 and no longer
updated: "Measurements above 16 hrs are unreliable with our current task suite." D. Kokotajlo and E. Lifland, AI 2027
"Takeoff Forecast", April 2025: "Our median forecast for the time from the superhuman coder milestone (achieved in Mar
2027) to artificial superintelligence is ~1 year, with wide error margins."; a disclaimer added in December 2025 says
the forecast "relies substantially on intuitive judgment, and involves high levels of uncertainty". The model of
self-improvement, its tenth and its returns, and the tasks of a day, a week and a month are the course's own. Every
value a learner's code gives back is shown through html.escape."""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-intelligence-explosion"
LANGS = ("en", "nl")

RETURNS = [0, 0.5, 1, 1.5, 2]   # the returns of the pictures: none, shrinking, constant, growing, growing faster
LIMIT = 1000                    # from level 1 to 1000 times as capable
FAR = 10 ** 6                   # and on to a million times
CURVES = [0.5, 1, 1.5, 2]       # the returns drawn in the idea picture
STEPS_SHOWN = 80                # its steps
NOW = 1                         # a task of one hour
GOALS = {"day": 8, "week": 40, "month": 167}   # hours of work: a working day, a working week, a working month
DOUBLINGS = [7, 4]              # months per doubling of the time horizon, METR 2025


def takeoff(returns, limit):
    level = 1
    steps = 0
    while level < limit and steps < 1000:
        level = level + 0.1 * level ** returns
        steps = steps + 1
    return steps


def months(now, goal, doubling):
    times = goal / now
    return doubling * math.log2(times)


def path(returns, steps: int = STEPS_SHOWN, top: float = LIMIT) -> list:
    """The level after each step, from step 0, up to `steps` steps or until it passes `top`."""
    level, out = 1.0, [1.0]
    while len(out) <= steps and level < top:
        level = level + 0.1 * level ** returns
        out.append(level)
    return out


def numbers() -> dict:
    return {"steps": [takeoff(r, LIMIT) for r in RETURNS],
            "far": [takeoff(r, FAR) for r in RETURNS],
            "months": {d: [round(months(NOW, h, d), 1) for h in GOALS.values()] for d in DOUBLINGS}}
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


def _num(x, lang: str, digits: int = 1) -> str:
    """A number as the lesson writes it: 51.7, in Dutch 51,7; a whole number without decimals; 1,000 or 1.000."""
    if not math.isfinite(x) or abs(x) >= 1e9:
        return f"{x:.3g}"
    if float(x).is_integer():
        text_ = f"{int(x):,}"
        return text_.replace(",", ".") if lang == "nl" else text_
    text_ = f"{x:.{digits}f}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _short(text_: str, n: int) -> str:
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


# the idea picture: the level after each step, on a log scale, for four kinds of returns
_PX0, _PX1, _PY0, _PY1 = 40.0, 250.0, 24.0, 164.0   # the plot: left, right, top, bottom


def _px(step: float) -> float:
    return _PX0 + (_PX1 - _PX0) * step / STEPS_SHOWN


def _py(level: float) -> float:
    return _PY1 - (_PY1 - _PY0) * math.log10(max(level, 1.0)) / 3


IDEA_TEXT = {
    "en": {
        "axis_x": "steps",
        "axis_y": "level",
        "kinds": {0.5: "0.5 shrinking", 1: "1", 1.5: "1.5", 2: "2"},
        "legend": "Each line: the returns. Above 1, the line shoots up.",
        "alt": "The level of a system after each step of improvement, from 1 to 1,000 on a log scale, over 80 steps, for four kinds of returns. With returns 0.5 the line bends down and is still below 30 after 80 steps. With returns 1 it is a straight line on the log scale and reaches 1,000 after 73 steps. With returns 1.5 it shoots up and passes 1,000 after 24 steps, with returns 2 after 15 steps.",
    },
    "nl": {
        "axis_x": "stappen",
        "axis_y": "niveau",
        "kinds": {0.5: "0,5 afnemend", 1: "1", 1.5: "1,5", 2: "2"},
        "legend": "Bij elke lijn: de meeropbrengst. Boven 1 schiet de lijn omhoog.",
        "alt": "Het niveau van een systeem na elke stap van verbetering, van 1 tot 1.000 op een logaritmische schaal, over 80 stappen, voor vier soorten meeropbrengst. Bij meeropbrengst 0,5 buigt de lijn af en blijft na 80 stappen onder 30. Bij meeropbrengst 1 is het een rechte lijn op de logaritmische schaal, en na 73 stappen haalt de lijn 1.000. Bij meeropbrengst 1,5 schiet de lijn omhoog en komt na 24 stappen voorbij 1.000, bij meeropbrengst 2 na 15 stappen.",
    },
}

_STYLE = {0.5: ("var(--ea-ink-3)", 1.4, "4 3"), 1: ("var(--ea-ink-2)", 1.4, ""), 1.5: ("var(--ea-ink)", 1.4, ""),
          2: ("var(--ea-ink)", 2.2, "")}


def idea_picture(lang: str) -> str:
    """The level after each step for returns 0.5, 1, 1.5 and 2, on a log scale: a curve that bends down, a straight
    line, and two that shoot up. A curve stops where it passes 1,000."""
    w = IDEA_TEXT[_lang(lang)]
    parts = []
    for level in (1, 10, 100, 1000):
        y = _py(level)
        parts += [_line(_PX0, y, _PX1, y, "var(--ea-line)", 0.8), _t(_PX0 - 4, y + 3, _num(level, lang), 8, 400,
                                                                       "var(--ea-ink-2)", "end")]
    for step in (0, 20, 40, 60, 80):
        parts.append(_t(_px(step), _PY1 + 12, str(step), 8, 400, "var(--ea-ink-2)", "middle"))
    parts += [_line(_PX0, _PY0, _PX0, _PY1, "var(--ea-axis)", 1), _line(_PX0, _PY1, _PX1, _PY1, "var(--ea-axis)", 1),
              _t((_PX0 + _PX1) / 2, _PY1 + 25, w["axis_x"], 8.5, 600, "var(--ea-ink-2)", "middle"),
              _t(8, _PY0 - 10, w["axis_y"], 8.5, 600, "var(--ea-ink-2)")]
    for r in CURVES:
        levels = path(r)
        points = [(_px(k), _py(min(v, LIMIT))) for k, v in enumerate(levels)]
        color, width, dash = _STYLE[r]
        parts.append(_poly(points, color, width, dash))
        x, y = points[-1]
        if levels[-1] >= LIMIT:
            parts.append(_t(x, _PY0 - 4, w["kinds"][r], 8, 600, "var(--ea-ink)", "middle"))
        else:
            parts.append(_t(x + 4, y + 3, w["kinds"][r], 8, 600, "var(--ea-ink)"))
    parts.append(_t(8, _PY1 + 40, w["legend"], 8, 400, "var(--ea-ink-2)"))
    return _svg(_PY1 + 48, w["alt"], parts)


def _poly(points: list, stroke: str, width: float, dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    text_ = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{text_}" style="fill:none;stroke:{stroke};stroke-width:{width}{dashed}"/>'


YOURS_TEXT = {
    "en": {
        "takeoff": {
            "title": "Your takeoff() for five kinds of returns",
            "intro": "Each row is one kind of returns. The thick bar: the steps your `takeoff` needs from level 1 to 1,000; the thin bar under it: on to a million. The scale is logarithmic, and the loop stops at 1,000 steps.",
            "none": "Your `takeoff` does not give back a number of steps yet. The picture appears when it does.",
            "right": "Right: with returns below 1, the road to 1,000 is long, and with returns 0 it is not reached in 1,000 steps. With returns above 1, the step from 1,000 to a million takes only a few more steps: that is the explosion.",
            "off": "A purple bar differs from the course. Does each step of your `takeoff` add a tenth of `level ** returns` to the level?",
        },
        "months": {
            "title": "Your months() for three tasks",
            "intro": "From a task of one hour to a task of a working day (8 hours), a working week (40 hours) and a working month (167 hours): the months your `months` gives. The thick bar: a doubling every 7 months; the thin bar under it: every 4 months.",
            "none": "Your `months` does not give back a number yet. The picture appears when it does.",
            "right": "Right: each doubling takes the same time, so a task 167 times as long takes about 7.4 doublings. A shorter doubling time brings every goal closer, but it stays a steady climb: each doubling takes the same months, not fewer and fewer.",
            "off": "A purple bar differs from the course. Does your `months` multiply the doubling time by the number of doublings, the log2 of `times`?",
        },
        "kinds": {0: "0 none", 0.5: "0.5 shrinking", 1: "1 constant", 1.5: "1.5 growing", 2: "2 growing"},
        "head": ["returns", "steps"],
        "goals": {"day": "a day", "week": "a week", "month": "a month"},
        "head_months": ["task", "months"],
        "alt_takeoff": "Steps your takeoff gives for five kinds of returns, to 1,000 and to a million: {rows}.",
        "alt_months": "Months your months gives from a task of one hour to a day, a week and a month of work, at a doubling every 7 and every 4 months: {rows}.",
    },
    "nl": {
        "takeoff": {
            "title": "Jouw takeoff() bij vijf soorten meeropbrengst",
            "intro": "Elke rij is één soort meeropbrengst. De dikke balk: de stappen die je `takeoff` nodig heeft van niveau 1 tot 1.000; de dunne balk eronder: verder tot een miljoen. De schaal is logaritmisch, en de loop stopt bij 1.000 stappen.",
            "none": "Je `takeoff` geeft nog geen aantal stappen terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: met meeropbrengst onder 1 is de weg naar 1.000 lang, en met meeropbrengst 0 haalt het systeem 1.000 niet in 1.000 stappen. Met meeropbrengst boven 1 zijn er voor de stap van 1.000 naar een miljoen nog weinig stappen nodig: dat is de explosie.",
            "off": "Een paarse balk verschilt van de course. Telt elke stap van je `takeoff` een tiende van `level ** returns` op bij het niveau?",
        },
        "months": {
            "title": "Jouw months() voor drie taken",
            "intro": "Van een taak van een uur naar een taak van een werkdag (8 uur), een werkweek (40 uur) en een werkmaand (167 uur): de maanden die je `months` geeft. De dikke balk: een verdubbeling elke 7 maanden; de dunne balk eronder: elke 4 maanden.",
            "none": "Je `months` geeft nog geen getal terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: elke verdubbeling kost dezelfde tijd, en voor een taak van 167 keer zo lang zijn ongeveer 7,4 verdubbelingen nodig. Een kortere verdubbelingstijd brengt elk doel dichterbij, maar het blijft een gelijkmatige klim: elke verdubbeling kost evenveel maanden, niet steeds minder.",
            "off": "Een paarse balk verschilt van de course. Vermenigvuldigt je `months` de verdubbelingstijd met het aantal verdubbelingen, de log2 van `times`?",
        },
        "kinds": {0: "0 geen", 0.5: "0,5 afnemend", 1: "1 gelijk", 1.5: "1,5 stijgend", 2: "2 stijgend"},
        "head": ["meeropbrengst", "stappen"],
        "goals": {"day": "een dag", "week": "een week", "month": "een maand"},
        "head_months": ["taak", "maanden"],
        "alt_takeoff": "Stappen die je takeoff geeft bij vijf soorten meeropbrengst, tot 1.000 en tot een miljoen: {rows}.",
        "alt_months": "Maanden die je months geeft van een taak van een uur naar een dag, een week en een maand werk, bij een verdubbeling elke 7 en elke 4 maanden: {rows}.",
    },
}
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




def _number(got) -> float:
    """A value of the learner's made into a float, or an error: a bool or a text is not a number."""
    if type(got) is bool or not isinstance(got, (int, float)):
        raise TypeError("not a number")
    return float(got)


def _counted(fn):
    """The learner's takeoff, made to give back a number or stop."""
    def mine(returns, limit):
        return _number(fn(returns, limit))
    return mine


def _monthly(fn):
    """The learner's months, made to give back a number or stop."""
    def mine(now, goal, doubling):
        return _number(fn(now, goal, doubling))
    return mine


def _same(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)


# the pictures: a row per case, with a thick bar and a thin one under it, and the number after each bar
_BX0, _BW = 96.0, 200.0   # where the bars begin, and their full width


def _log_x(steps: float) -> float:
    """Steps on a log scale from 1 to 1,000."""
    if not math.isfinite(steps):
        return _BX0 + _BW
    return _BX0 + _BW * math.log10(min(max(steps, 1.0), 1000.0)) / 3


_MAX_MONTHS = 60


def _month_x(value: float) -> float:
    """Months on a straight scale from 0 to 60."""
    if not math.isfinite(value):
        return _BX0 + _BW
    return _BX0 + _BW * min(max(value, 0.0), _MAX_MONTHS) / _MAX_MONTHS


def _pair(y: float, values: list, wants: list, place, lang: str) -> tuple:
    """A thick bar and a thin bar under it, with their numbers; a bar that differs from the course is dashed in
    purple. Gives the parts, the number of bars that differ, and the numbers as text."""
    parts, off, texts = [], 0, []
    for value, want, dy, height, size, fill in ((values[0], wants[0], 0, 9, 8, "var(--ea-inset)"),
                                                (values[1], wants[1], 13, 4, 7, "var(--ea-ink-3)")):
        bad = not _same(value, want)
        off += bad
        end = place(value)
        parts.append(_rect(_BX0, y + dy, end - _BX0, height, "var(--ea-page)" if bad else fill,
                           "var(--ea-loss)" if bad else ("var(--ea-ink-2)" if height > 5 else "none"),
                           "3 2" if bad else "", rx=1))
        parts.append(_t(end + 4, y + (8 if height > 5 else 18.5), _num(value, lang), size, 600 if bad else 400,
                        "var(--ea-loss-text)" if bad else "var(--ea-ink)"))
        texts.append(_num(value, lang))
    return parts, off, texts


def takeoff_svg(got: dict, w: dict, lang: str) -> tuple:
    """For each kind of returns: the learner's steps to 1,000 as a thick bar and on to a million as a thin bar, on a
    log scale. Gives the svg and the number of bars that differ."""
    course = numbers()
    parts = [_t(8, 12, w["head"][0], 8.5, 600, "var(--ea-ink-2)"), _t(_BX0, 12, w["head"][1], 8.5, 600, "var(--ea-ink-2)")]
    top, pitch = 22.0, 28.0
    bottom = top + pitch * len(RETURNS)
    for steps in (1, 10, 100, 1000):
        x = _log_x(steps)
        parts += [_line(x, top - 4, x, bottom - 4, "var(--ea-line)", 0.8),
                  _t(x, bottom + 6, _num(steps, lang), 7.5, 400, "var(--ea-ink-2)", "middle")]
    off, rows = 0, []
    for k, r in enumerate(RETURNS):
        y = top + k * pitch
        parts.append(_t(8, y + 11, w["kinds"][r], 8, 600 if r > 1 else 400, "var(--ea-ink)"))
        bars, bad, texts = _pair(y, [got["steps"][k], got["far"][k]], [course["steps"][k], course["far"][k]], _log_x,
                                 lang)
        parts += bars
        off += bad
        rows.append(f'{w["kinds"][r]}: {texts[0]}, {texts[1]}')
    return _svg(bottom + 12, w["alt_takeoff"].format(rows="; ".join(rows)), parts), off


def months_svg(got: dict, w: dict, lang: str) -> tuple:
    """For each task: the learner's months at a doubling every 7 months as a thick bar and every 4 months as a thin
    bar, from 0 to 60 months. Gives the svg and the number of bars that differ."""
    parts = [_t(8, 12, w["head_months"][0], 8.5, 600, "var(--ea-ink-2)"),
             _t(_BX0, 12, w["head_months"][1], 8.5, 600, "var(--ea-ink-2)")]
    top, pitch = 22.0, 28.0
    bottom = top + pitch * len(GOALS)
    for m in range(0, _MAX_MONTHS + 1, 12):
        x = _month_x(m)
        parts += [_line(x, top - 4, x, bottom - 4, "var(--ea-line)", 0.8),
                  _t(x, bottom + 6, str(m), 7.5, 400, "var(--ea-ink-2)", "middle")]
    off, rows = 0, []
    for j, (goal, hours) in enumerate(GOALS.items()):
        y = top + j * pitch
        parts.append(_t(8, y + 11, w["goals"][goal], 8, 400, "var(--ea-ink)"))
        bars, bad, texts = _pair(y, [got[d][j] for d in DOUBLINGS], [months(NOW, hours, d) for d in DOUBLINGS],
                                 _month_x, lang)
        parts += bars
        off += bad
        rows.append(f'{w["goals"][goal]}: {texts[0]}, {texts[1]}')
    return _svg(bottom + 12, w["alt_months"].format(rows="; ".join(rows)), parts), off


def takeoff_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["takeoff"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(
        lambda: {"steps": [_counted(fn)(r, LIMIT) for r in RETURNS], "far": [_counted(fn)(r, FAR) for r in RETURNS]})
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = takeoff_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def months_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["months"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(
        lambda: {d: [_monthly(fn)(NOW, h, d) for h in GOALS.values()] for d in DOUBLINGS})
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = months_svg(got, words, lang)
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


# exercise 1: takeoff
_T_HEAD = ("def takeoff(returns, limit):\n"
           "    level = 1\n"
           "    steps = 0\n"
           "    while level < limit and steps < 1000:\n")
_T_TAIL = ("        steps = steps + 1\n"
           "    return steps\n")


def _ta(fill: str) -> str:
    return _T_HEAD + f"        level = {fill}\n" + _T_TAIL


_T_START = _ta("...")
_T = _ta("level + 0.1 * level ** returns")
_T_FIXED = _ta("level + 0.1")
_T_CONSTANT = _ta("level + 0.1 * level")
_T_BRACKETS = _ta("level + (0.1 * level) ** returns")
_T_REPLACE = _ta("0.1 * level ** returns")

# exercise 2: months
_M_HEAD = ("import math\n"
           "\n"
           "\n"
           "def months(now, goal, doubling):\n"
           "    times = goal / now\n")


def _mo(fill: str) -> str:
    return _M_HEAD + f"    return {fill}\n"


_M_START = _mo("...")
_M = _mo("doubling * math.log2(times)")
_M_NATURAL = _mo("doubling * math.log(times)")
_M_LINEAR = _mo("doubling * times")
_M_INVERTED = _mo("math.log2(times) / doubling")
_M_GOAL = _mo("doubling * math.log2(goal)")

EXERCISES = {
    "takeoff": FunctionBox(
        name="takeoff",
        function="takeoff",
        start=_T_START,
        solution=_T,
        visible=[(1, 1000), (2, 1000)],
        hidden=[(0.5, 1000), (0, 1000), (1.5, 1000), (1, 10), (2, 10 ** 6), (3, 100), (1, 1), (0.5, 10), (1, 10 ** 6),
                (1.5, 10 ** 6), (0, 10)],
        python_values=True,
        first=[_DOTS],
        picture=takeoff_picture,
        mistakes=[
            Mistake("fixed", wrong=_T_FIXED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: each step of your `takeoff` adds the same 0.1, whatever the level and the returns. How does `returns` come into the new level?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elke stap van je `takeoff` telt dezelfde 0,1 op, wat het niveau en de meeropbrengst ook zijn. Hoe komt `returns` in het nieuwe niveau?"),
            Mistake("constant", wrong=_T_CONSTANT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `takeoff` grows by a tenth of the level each step, whatever `returns` is, so every kind of returns behaves like returns 1. Where does `returns` go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `takeoff` groeit elke stap met een tiende van het niveau, wat `returns` ook is, en zo gedraagt elke soort meeropbrengst zich als meeropbrengst 1. Waar hoort `returns`?"),
            Mistake("brackets", wrong=_T_BRACKETS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `takeoff` raises the tenth of the level to the power, and not the level alone. Which part should `** returns` work on?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `takeoff` verheft een tiende van het niveau tot de macht, en niet het niveau zelf. Op welk deel hoort `** returns` te werken?"),
            Mistake("replace", wrong=_T_REPLACE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your new level is only the improvement, so the level the system already had is lost each step. What should the improvement be added to?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je nieuwe niveau is alleen de verbetering, en zo raakt het systeem elke stap het niveau kwijt dat het al had. Waar hoort de verbetering bij opgeteld te worden?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the new level: the old `level` plus a tenth of `level` to the power `returns`.",
                      "nl": "Vervang de `...` door het nieuwe niveau: het oude `level` plus een tiende van `level` tot de macht `returns`."},
            "arguments": {"en": "The check calls `{call}`, with the returns and the limit, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(returns, limit)`?",
                          "nl": "De check roept `{call}` aan, met de meeropbrengst en de grens, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(returns, limit)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does each step add a tenth of `level` to the power `returns` to the level?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt elke stap een tiende van `level` tot de macht `returns` op bij het niveau?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your `takeoff` work for returns that are not a whole number, such as 0.5?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Werkt je `takeoff` ook voor een meeropbrengst die geen heel getal is, zoals 0,5?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return steps`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return steps`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many more steps does returns 2 need to go from 1,000 to a million?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel stappen extra heeft meeropbrengst 2 nodig om van 1.000 naar een miljoen te gaan?"},
        },
    ),
    "months": FunctionBox(
        name="months",
        function="months",
        start=_M_START,
        solution=_M,
        visible=[(1, 16, 7), (2, 8, 7)],
        hidden=[(1, 167, 7), (1, 167, 4), (1, 1, 7), (10, 5, 7), (0.5, 40, 3), (1, 40, 7)],
        python_values=True,
        first=[_DOTS],
        picture=months_picture,
        mistakes=[
            Mistake("natural", wrong=_M_NATURAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `math.log` counts how many times you multiply by e, about 2.7, and not by 2. Which logarithm counts doublings?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `math.log` telt hoe vaak je met e vermenigvuldigt, ongeveer 2,7, en niet met 2. Welke logaritme telt verdubbelingen?"),
            Mistake("linear", wrong=_M_LINEAR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `months` takes one doubling time for each time longer, as if the length grew by the same amount each period. How many doublings make a task `times` as long?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `months` rekent één verdubbelingstijd voor elke keer langer, alsof de lengte elke periode met hetzelfde stuk groeit. Hoeveel verdubbelingen maken een taak `times` keer zo lang?"),
            Mistake("inverted", wrong=_M_INVERTED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `months` divides by the doubling time, so a slower doubling gives fewer months. Should a longer `doubling` give more months or fewer?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `months` deelt door de verdubbelingstijd, en een tragere verdubbeling geeft dan minder maanden. Hoort een langere `doubling` meer maanden te geven of minder?"),
            Mistake("goal", wrong=_M_GOAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `months` counts the doublings from a task of one hour, whatever `now` is. Which number says how many times as long the goal is as now?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `months` telt de verdubbelingen vanaf een taak van een uur, wat `now` ook is. Welk getal zegt hoeveel keer zo lang het doel is als nu?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the months: the `doubling` time times the number of doublings in `times`.",
                      "nl": "Vervang de `...` door de maanden: de verdubbelingstijd `doubling` keer het aantal verdubbelingen in `times`."},
            "arguments": {"en": "The check calls `{call}`, with the hours now, the hours of the goal and the doubling time, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(now, goal, doubling)`?",
                          "nl": "De check roept `{call}` aan, met de uren nu, de uren van het doel en de verdubbelingstijd, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(now, goal, doubling)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your `months` multiply `doubling` by the number of doublings that make `times`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vermenigvuldigt je `months` de `doubling` met het aantal verdubbelingen dat `times` oplevert?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your `months` work when `times` is not a power of 2, such as 167?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Werkt je `months` ook als `times` geen macht van 2 is, zoals 167?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its last line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel van je functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many months does a working month take at a doubling time of 4 months?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel maanden kost een werkmaand bij een verdubbelingstijd van 4 maanden?"},
        },
    ),
}

# The lesson is done when these are correct. "returns" is the choice question at the end.
REQUIRED = ["takeoff", "months", "returns"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("takeoff", _T_START, "empty", None),
    ("takeoff", "", "empty", None),
    ("takeoff", _T, "correct", None),
    ("takeoff", _ta("level + level ** returns / 10"), "correct", None),
    ("takeoff", _ta("level + 0.1 * (level ** returns)"), "correct", None),
    ("takeoff", _ta("level ** returns * 0.1 + level"), "correct", None),
    ("takeoff", _T_FIXED, "wrong", "fixed"),
    ("takeoff", _T_CONSTANT, "wrong", "constant"),
    ("takeoff", _T_BRACKETS, "wrong", "brackets"),
    ("takeoff", _T_REPLACE, "wrong", "replace"),
    ("takeoff", _ta("level + 0.1 * level ** int(returns)"), "almost", None),
    ("takeoff", _ta("level * 2"), "wrong", None),
    ("takeoff", _ta("level + 0.1 * levels ** returns"), "error", None),
    ("takeoff", _T.replace("def takeoff(returns, limit):", "def takeoff(returns):"), "error", "arguments"),
    ("takeoff", _T.replace("    return steps\n", "    if steps == -1:\n        return steps\n"), "wrong", "unreached"),
    ("takeoff", _T.replace("    return steps\n", "    result = steps\n"), "wrong", "no-return"),
    ("takeoff", _T.replace("    return steps\n", "    print(steps)\n"), "wrong", "prints"),
    ("takeoff", _T.replace("    return steps\n", "    extra = ...\n    return steps\n"), "wrong", "dots-left"),
    ("takeoff", "x = 1\n", "wrong", "no-function"),
    ("months", _M_START, "empty", None),
    ("months", "", "empty", None),
    ("months", _M, "correct", None),
    ("months", _mo("math.log2(times) * doubling"), "correct", None),
    ("months", _mo("doubling * math.log(times, 2)"), "correct", None),
    ("months", _mo("doubling * math.log(times) / math.log(2)"), "correct", None),
    ("months", _M_NATURAL, "wrong", "natural"),
    ("months", _M_LINEAR, "wrong", "linear"),
    ("months", _M_INVERTED, "wrong", "inverted"),
    ("months", _M_GOAL, "wrong", "goal"),
    ("months", _mo("doubling * int(math.log2(times))"), "almost", None),
    ("months", _mo("doubling + math.log2(times)"), "wrong", None),
    ("months", _mo("doubling * math.log2(time)"), "error", None),
    ("months", _M.replace("def months(now, goal, doubling):", "def months(now, goal):"), "error", "arguments"),
    ("months", _M.replace("    return doubling * math.log2(times)\n",
                          "    if times == -1:\n        return doubling * math.log2(times)\n"), "wrong", "unreached"),
    ("months", _M.replace("    return doubling * math.log2(times)\n", "    result = doubling * math.log2(times)\n"),
     "wrong", "no-return"),
    ("months", _M.replace("    return doubling * math.log2(times)\n", "    print(doubling * math.log2(times))\n"),
     "wrong", "prints"),
    ("months", _M.replace("    return doubling * math.log2(times)\n",
                          "    extra = ...\n    return doubling * math.log2(times)\n"), "wrong", "dots-left"),
    ("months", "x = 1\n", "wrong", "no-function"),
]
