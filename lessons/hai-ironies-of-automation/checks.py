# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-ironies-of-automation: left_over gives the mean difficulty of the tasks that a system
leaves to a person, the tasks harder than the hardest it can do itself, and in_time gives the share of drivers who
take back control from a car that drives itself within the time the car gives them.

Sources, read for this lesson:
- L. Bainbridge, "Ironies of automation", Automatica 19(6) (1983) 775-779, DOI 10.1016/0005-1098(83)90046-8 (a
  brief paper, presented at a conference of IFAC, IFIP, IFORS and IEA in Baden-Baden in September 1982): automation
  may "expand rather than eliminate problems with the human operator" (abstract); "Irony: combination of
  circumstances, the result of which is the direct opposite of what might be expected."; "the irony that the more
  advanced a control system is, so the more crucial may be the contribution of the human operator." (p. 775); the
  designer leaves "the operator to do the tasks which the designer cannot think how to automate", so that the
  operator "can be left with an arbitrary collection of tasks" (p. 776); "physical skills deteriorate when they are
  not used"; on monitoring, that it is "impossible for even a highly motivated human being to maintain effective
  visual attention" to a source of information on which very little happens "for more than about half an hour"; "no
  way in which the human operator can check in real-time that the computer is following its rules correctly"; "The
  human monitor has been given an impossible task." (p. 777); "Manual operators may come into the control room
  quarter to half an hour before they are due to take over control."; as remedies, to "allow the operator to use
  hands-on control for a short period in each shift", and "If this suggestion is laughable then simulator practice
  must be provided."; the conclusion: "humans working without time-pressure can be impressive problem solvers. The
  difficulty remains that they are less effective when under time pressure."
- A. Eriksson and N. A. Stanton, "Takeover time in highly automated vehicles: noncritical transitions to and from
  manual control", Human Factors 59(4) (2017) 689-705, DOI 10.1177/0018720816685832, read through its record at
  eprints.soton.ac.uk (403717), the news item of the University of Southampton (January 2017) and the press release
  on EurekAlert (648712): 26 drivers, aged 20 to 52, in a driving simulator at 70 mph, with and without reading a
  newspaper, asked at random intervals of 30 to 45 seconds to take back control; "drivers needed between 1.9 and
  25.7 seconds to take control from automation"; "significantly longer control transition times were found between
  driving with and without secondary tasks", with "larger variance, and slower responses to requests to resume
  control"; "intra- and inter-individual differences need to be accommodated"; Eriksson in the press release: "Such
  a large range reflects a variety of driver behavior and environmental conditions."; too short a lead time, "for
  example seven seconds", "could prevent drivers from responding optimally"; the focus "shouldn't just be on the
  average time" but "rather on the range of resumption times".
- N. B. Sarter and D. D. Woods, Cognitive Engineering in Aerospace Application: Pilot Interaction with Cockpit
  Automation, NASA Contractor Report 177617 (August 1993), whose Part I appeared in the International Journal of
  Aviation Psychology 2(4) (1992) 303-321: automation "may remove the pilot from the loop decreasing system
  awareness" (p. 10); "Automatic mode changes can occur automatically when a target value is reached" (p. 13); the
  survey of Boeing 757 pilots by E. L. Wiener (1989), which was not read itself, as the report sums it up (p. 14):
  "they are still being surprised by the automation (~ 55% of the pilots)", and they "do not understand all of the
  FMS modes and features (~ 20% of the pilots)".
- A. Andre and A. Degani, "Do you know what mode you're in? An analysis of mode error in everyday things", in M.
  Mouloua and J. M. Koonce (eds.), Human-Automation Interaction: Research and Practice, Lawrence Erlbaum (1997)
  19-28: "Mode awareness refers to the operator's knowledge and understanding of the current and future status and
  behavior of the system, given a particular mode."; on a car whose cruise control was on, "there was no indication
  in this type of car that the cruise control was on and engaged".

The quick checks lean on the lesson hai-levels-of-automation (level 6, where a suggestion that nobody looks at in time
goes ahead, and the elevator, high on both of Shneiderman's axes). The lesson hai-deskilling already quotes
Bainbridge on skills that fade and Casner and colleagues (2014) on pilots, so this lesson names it and goes on to
watching, modes and taking over.

The 20 tasks with their difficulty and the takeover times of the 26 drivers are made up; only the shortest and the
longest time, 1.9 and 25.7 seconds, are those of Eriksson and Stanton. Learner text in the pictures goes through
html.escape.
"""
import ast
import copy
import html
import math
import warnings

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-ironies-of-automation"
LANGS = ("en", "nl")


# ======== the course's own functions, the made-up tasks and the made-up drivers ==========================================

def left_over(difficulty, limit):
    d = np.array(difficulty)
    return d[d > limit].mean()


def in_time(times, lead):
    t = np.array(times)
    return (t <= lead).mean()


# 20 made-up tasks, each with a difficulty from 1 to 10. A system that can do every task up to a limit, the limit
# included, leaves the harder ones to the person.
DIFFICULTY = [2, 7, 1, 4, 9, 3, 5, 2, 8, 6, 1, 4, 10, 3, 6, 2, 7, 5, 9, 3]
LIMIT = 6                 # the limit the picture of Exercise 1 marks
LIMITS = list(range(1, 10))  # the limits along the bottom of that picture: at 9, only the hardest task is left

# 26 made-up takeover times in seconds, as many drivers as in the study of Eriksson and Stanton (2017), from their
# shortest time, 1.9 seconds, to their longest, 25.7 seconds; the times in between are made up.
TIMES = [1.9, 2.3, 2.6, 2.8, 3.0, 3.1, 3.4, 3.6, 3.9, 4.2, 4.4, 4.8, 5.1, 5.5, 6.0, 6.4, 7.0, 7.7, 8.5, 9.6, 10.8,
         12.5, 14.9, 17.6, 21.3, 25.7]
LEAD = 7                  # the lead time the picture of Exercise 2 marks, the seven seconds of Eriksson's example
LEADS = list(range(27))   # the lead times along the bottom of that picture, 0 to 26 seconds


def numbers() -> dict:
    """The numbers the text uses."""
    d = np.array(DIFFICULTY)
    t = np.array(TIMES)
    mean_time = round(float(t.mean()), 1)
    return {
        "tasks": len(DIFFICULTY),
        "all_mean": round(float(d.mean()), 2),
        "left": int((d > LIMIT).sum()),
        "left_mean": round(float(left_over(DIFFICULTY, LIMIT)), 2),
        "last": (int((d > LIMITS[-1]).sum()), float(left_over(DIFFICULTY, LIMITS[-1]))),
        "drivers": len(TIMES),
        "shortest": min(TIMES),
        "longest": max(TIMES),
        "mean_time": mean_time,
        "in_time_lead": int((t <= LEAD).sum()),
        "in_time_mean": int((t <= mean_time).sum()),
        "late_mean": int((t > mean_time).sum()),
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
        "left": "what is left to the person",
        "left_caption": "after Bainbridge (1983)",
        "before": "before: the person does every task",
        "after": "after: the system does the tasks it can",
        "system": "the system",
        "person": "the person",
        "watch": "and the person watches, and takes over when the system gives up",
        "tasks": "ten tasks, from easy to hard",
        "takeover": "a takeover request",
        "takeover_caption": "Eriksson and Stanton (2017)",
        "request": "takeover request",
        "range": "26 drivers took 1.9 to 25.7 seconds",
        "lead": "a lead time of 7 seconds",
        "seconds": "seconds after the request",
        "alt": "Two diagrams. What is left to the person, after Bainbridge (1983): ten tasks from easy to hard; before "
               "automation, the person does every task; after, the system does the {0} easiest and the person the "
               "{1} hardest, and the person watches and takes over when the system gives up. A takeover request, "
               "after Eriksson and Stanton (2017): on a line of seconds after the request, the 26 drivers took 1.9 "
               "to 25.7 seconds, and a lead time of 7 seconds is marked.",
    },
    "nl": {
        "left": "wat de mens overhoudt",
        "left_caption": "naar Bainbridge (1983)",
        "before": "vooraf: de mens doet elke taak",
        "after": "daarna: het systeem doet de taken die het kan",
        "system": "het systeem",
        "person": "de mens",
        "watch": "en de mens kijkt mee, en neemt het over als het systeem opgeeft",
        "tasks": "tien taken, van makkelijk tot moeilijk",
        "takeover": "een overnameverzoek",
        "takeover_caption": "Eriksson en Stanton (2017)",
        "request": "overnameverzoek",
        "range": "26 bestuurders deden 1,9 tot 25,7 seconden",
        "lead": "7 seconden beschikbaar",
        "seconds": "seconden na het verzoek",
        "alt": "Twee schema's. Wat de mens overhoudt, naar Bainbridge (1983): tien taken van makkelijk tot moeilijk; "
               "zonder automatisering doet de mens elke taak; daarna doet het systeem de {0} makkelijkste en de mens "
               "de {1} moeilijkste, en de mens kijkt mee en neemt het over als het systeem opgeeft. Een "
               "overnameverzoek, naar Eriksson en Stanton (2017): op een lijn van seconden na het verzoek deden de 26 "
               "bestuurders 1,9 tot 25,7 seconden over de overname, en een beschikbare tijd van 7 seconden is "
               "gemarkeerd.",
    },
}

# The ten tasks of the idea picture have the difficulties 1 to 10; the system does the ones up to IDEA_LIMIT.
IDEA_LIMIT = 7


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
    size = 4.0 + width
    bx, by = x2 - ux * size, y2 - uy * size
    px, py = -uy * size * 0.5, ux * size * 0.5
    return [_line(x1, y1, bx + ux * 0.5, by + uy * 0.5, color, width),
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
            f'style="fill:{color};stroke:none"/>']


_T0, _TS = 30.0, 11.0   # the line of seconds in the idea picture: where 0 is, and how wide one second is


def idea_picture(lang: str) -> str:
    """Two diagrams in ink: ten tasks from easy to hard, all done by the person before automation and only the
    hardest after, and the takeover times of Eriksson and Stanton on a line of seconds, with a lead time of 7
    seconds."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3, page = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-page)"
    parts = [_t(8, 14, w["left"], 8.5, 700, ink), _t(8, 25, w["left_caption"], 6.5, 600, ink2)]
    for row, (base, label) in enumerate(((72.0, w["before"]), (128.0, w["after"]))):
        parts.append(_t(8, base - 38, label, 6.8, 600, ink2))
        for k in range(10):
            x, h = 60.0 + 22.0 * k, 3.0 * (k + 1)
            mine = row == 0 or k + 1 > IDEA_LIMIT
            parts.append(_rect(x, base - h, 14, h, ink if mine else page, "none" if mine else ink3, rx=1))
    parts += [_t(60.0 + 22.0 * (IDEA_LIMIT - 1) / 2 + 7, 139, w["system"], 6.5, 600, ink2, "middle"),
              _t(60.0 + 22.0 * (IDEA_LIMIT + 1) + 7, 139, w["person"], 6.5, 700, ink, "middle"),
              _t(60, 150, w["watch"], 6.5, 600, ink2), _t(274, 84, w["tasks"], 6.3, 600, ink3, "end")]
    parts += [_t(8, 178, w["takeover"], 8.5, 700, ink), _t(8, 189, w["takeover_caption"], 6.5, 600, ink2)]
    axis = 238.0
    parts.append(_t(8, 202, w["request"], 6.5, 600, ink2))
    parts += _arrow(_T0, 206, _T0, axis - 2, ink, 1.0)
    parts.append(_t(_T0 + 1.9 * _TS, 216, w["range"], 6.5, 600, ink2))
    parts.append(_rect(_T0 + 1.9 * _TS, 221, (25.7 - 1.9) * _TS, 7, ink, "none", rx=1))
    parts.append(_line(_T0, axis, _T0 + 26.5 * _TS, axis, ink3, 0.8))
    for s in range(0, 30, 5):
        parts += [_line(_T0 + s * _TS, axis, _T0 + s * _TS, axis + 3, ink3, 0.8),
                  _t(_T0 + s * _TS, axis + 11, str(s), 6.3, 600, ink2, "middle")]
    parts += [_line(_T0 + 7 * _TS, 230, _T0 + 7 * _TS, axis + 14, ink, 1.0),
              _t(_T0 + 7 * _TS + 3, axis + 20, w["lead"], 6.5, 700, ink),
              _t(_T0 + 26.5 * _TS, axis + 30, w["seconds"], 6.3, 600, ink3, "end")]
    return _svg(276, w["alt"].format(IDEA_LIMIT, 10 - IDEA_LIMIT), parts)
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


# ======== the pictures of the learner's own left_over and in_time ========================================================

YOURS_TEXT = {
    "en": {
        "left_over": {
            "title": "Your left_over() on 20 tasks",
            "intro": "20 made-up tasks, each with a difficulty from 1 to 10. A system that can do every task up to a "
                     "limit leaves the harder ones to the person. On top, the bars of the tasks at a limit of 6: "
                     "hollow for the system, filled for the person, with a line at what your `left_over` gives. "
                     "Below, what your `left_over` gives at each limit from 1 to 9, over the number of tasks left.",
            "none": "As soon as your `left_over` gives one number for each limit from 1 to 9, the tasks appear here.",
            "right": "Right: at a limit of 6, the person is left with 6 of the 20 tasks, with a mean difficulty of "
                     "8.33, against 4.85 for all 20. At a limit of 9, a single task is left, the hardest, with a "
                     "difficulty of 10. The more the system can do, the fewer and the harder the tasks of the person: "
                     "how much practice does the person get with them?",
            "off": "Your line differs from the dashed line of the course. Does your `left_over` take the mean of "
                   "only the tasks harder than `limit`, in whatever order they come?",
            "elsewhere": "For these 20 tasks, your `left_over` gives the same as the course. The check tries other "
                         "cases too: what does the check say there?",
        },
        "in_time": {
            "title": "Your in_time() for 26 drivers",
            "intro": "26 made-up takeover times, from 1.9 to 25.7 seconds, the shortest and the longest time of "
                     "Eriksson and Stanton (2017). Each dot is a driver, and the line marks the average. Below, what "
                     "your `in_time` gives for each lead time from 0 to 26 seconds.",
            "none": "As soon as your `in_time` gives one number for each lead time from 0 to 26 seconds, the drivers "
                    "appear here.",
            "right": "Right: with a lead time of 7 seconds, 17 of the 26 drivers take over in time, a share of 0.65. A "
                     "lead time at the average, 7.6 seconds, still leaves 9 drivers too late, and only 26 seconds is "
                     "enough for all of them. Which lead time would you choose, and what should the car do when a "
                     "driver is too late?",
            "off": "Your line differs from the dashed line of the course. Does your `in_time` give the share of "
                   "drivers whose time is at most `lead`, the lead time itself included?",
            "odd": "Your line leaves the range from 0 to 1, at the top or the bottom of the chart. A share runs from 0 "
                   "to 1: does your `in_time` divide by the number of drivers?",
            "elsewhere": "For these 26 drivers, your `in_time` gives the same as the course. The check tries other "
                         "cases too: what does the check say there?",
        },
        "limit": "limit 6",
        "yours": {"left_over": "your left_over()", "in_time": "your in_time()"},
        "course": "course",
        "limits": "limit: the hardest task the system does",
        "mean": "mean difficulty left",
        "count": "tasks",
        "seconds": "takeover time in seconds",
        "lead": "lead time in seconds",
        "share": "share in time",
        "average": "average",
        "at_lead": "in time at 7 seconds",
        "at_mean": "in time at the average",
        "for_all": "lead time for all",
        "never": "none",
        "alt_left": "your left_over gives {mine} at a limit of 6, where 6 of the 20 tasks are left; at a limit of 1, "
                    "it gives {first}, and at 9, {last}",
        "alt_time": "your in_time gives {lead} at a lead time of 7 seconds and {mean} at the average, 7.6 seconds",
    },
    "nl": {
        "left_over": {
            "title": "Je left_over() voor 20 taken",
            "intro": "20 verzonnen taken, elk met een moeilijkheid van 1 tot 10. Een systeem kan elke taak tot een "
                     "grens doen, en laat de moeilijkere taken aan de mens over. Bovenaan de balken van de taken bij "
                     "een grens van 6: hol voor het systeem, gevuld voor de mens, met een lijn bij wat je `left_over` "
                     "geeft. Daaronder wat je `left_over` geeft bij elke grens van 1 tot 9, boven het aantal taken "
                     "dat overblijft.",
            "none": "Zodra je `left_over` voor elke grens van 1 tot 9 één getal geeft, verschijnen de taken hier.",
            "right": "Goed: bij een grens van 6 houdt de mens 6 van de 20 taken over, met een gemiddelde moeilijkheid "
                     "van 8,33, tegen 4,85 voor alle 20. Bij een grens van 9 blijft één taak over, de moeilijkste, "
                     "met een moeilijkheid van 10. Hoe meer het systeem kan, hoe minder en hoe moeilijker de taken "
                     "van de mens: hoeveel oefening krijgt de mens met deze taken?",
            "off": "Je lijn wijkt af van de gestippelde lijn van de course. Neemt je `left_over` het gemiddelde van "
                   "alleen de taken boven `limit`, in welke volgorde de taken ook staan?",
            "elsewhere": "Voor deze 20 taken geeft je `left_over` hetzelfde als de course. De check probeert ook "
                         "andere gevallen: wat zegt de check daar?",
        },
        "in_time": {
            "title": "Je in_time() voor 26 bestuurders",
            "intro": "26 verzonnen overnametijden, van 1,9 tot 25,7 seconden, de kortste en de langste tijd van "
                     "Eriksson en Stanton (2017). Elke stip is een bestuurder, en de lijn markeert het gemiddelde. "
                     "Daaronder wat je `in_time` geeft voor elke beschikbare tijd van 0 tot 26 seconden.",
            "none": "Zodra je `in_time` voor elke beschikbare tijd van 0 tot 26 seconden één getal geeft, "
                    "verschijnen de bestuurders hier.",
            "right": "Goed: met 7 seconden de tijd nemen 17 van de 26 bestuurders het op tijd over, een deel van "
                     "0,65. Bij de gemiddelde tijd van 7,6 seconden zijn nog steeds 9 bestuurders te laat, en pas 26 "
                     "seconden is genoeg voor iedereen. Hoeveel tijd zou jij geven, en wat moet de auto doen als een "
                     "bestuurder te laat is?",
            "off": "Je lijn wijkt af van de gestippelde lijn van de course. Geeft je `in_time` het deel van de "
                   "bestuurders met een tijd van hooguit `lead`, de beschikbare tijd zelf meegeteld?",
            "odd": "Je lijn komt buiten het bereik van 0 tot 1, boven of onder in de grafiek. Een deel loopt van 0 "
                   "tot 1: deelt je `in_time` door het aantal bestuurders?",
            "elsewhere": "Voor deze 26 bestuurders geeft je `in_time` hetzelfde als de course. De check probeert ook "
                         "andere gevallen: wat zegt de check daar?",
        },
        "limit": "grens 6",
        "yours": {"left_over": "je left_over()", "in_time": "je in_time()"},
        "course": "course",
        "limits": "grens: de moeilijkste taak van het systeem",
        "mean": "gemiddelde moeilijkheid over",
        "count": "taken",
        "seconds": "overnametijd in seconden",
        "lead": "beschikbare tijd in seconden",
        "share": "deel op tijd",
        "average": "gemiddelde",
        "at_lead": "op tijd bij 7 seconden",
        "at_mean": "op tijd bij het gemiddelde",
        "for_all": "tijd voor iedereen",
        "never": "geen",
        "alt_left": "je left_over geeft {mine} bij een grens van 6, waar 6 van de 20 taken overblijven; bij een "
                    "grens van 1 geeft je left_over {first}, en bij 9 {last}",
        "alt_time": "je in_time geeft {lead} bij 7 seconden de tijd en {mean} bij het gemiddelde, 7,6 seconden",
    },
}


def _number(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_)) \
        and math.isfinite(float(v))


def _values(fn, data, points):
    """fn(data, p) for each point, stopping with an error when one is not a single finite number; the values as a
    list of floats."""
    def run_():
        found = []
        with np.errstate(all="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            for p in points:
                v = fn(copy.deepcopy(data), p)
                if isinstance(v, np.ndarray) and v.ndim == 0:
                    v = v[()]
                if not _number(v):
                    raise ValueError("not one number")
                found.append(float(v))
        return found
    return run_


def _differs(a: list, b: list) -> bool:
    return any(abs(x - y) > 1e-6 * max(1.0, abs(y)) for x, y in zip(a, b))


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)

    def run_():
        with np.errstate(all="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return [fn(*copy.deepcopy(c)) for c in cases]
    found = _call(run_)
    want = [course(*c) for c in cases]
    return type(found) is not list or not check.same_value(found, want)


def _clamp(v: float, low: float, high: float) -> float:
    return min(max(v, low), high)


def _path(points: list, color: str, dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    d = " ".join(f"{'M' if k == 0 else 'L'}{x:.1f},{y:.1f}" for k, (x, y) in enumerate(points))
    return f'<path d="{d}" style="fill:none;stroke:{color};stroke-width:1.4{dashed}"/>'


def _short(v: float, lang: str) -> str:
    """A value in the picture: rounded to 2 decimals, and a huge one with an exponent."""
    if abs(v) >= 1e4:
        return _num(float(f"{v:.2g}"), lang)
    return _num(round(v, 2) + 0.0, lang)


_TASK_X0, _TASK_DX, _TASK_BASE, _TASK_UNIT = 40.0, 14.0, 72.0, 5.0
_LIM_X0, _LIM_DX, _LIM_BASE, _LIM_UNIT = 40.0, 33.0, 176.0, 6.0


def left_over_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["left_over"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(_values(fn, list(DIFFICULTY), [LIMIT] + LIMITS))
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [float(left_over(DIFFICULTY, p)) for p in [LIMIT] + LIMITS]
    off = _differs(got, want)
    pred, loss, ink, ink2, ink3, page = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                         "var(--ea-ink-3)", "var(--ea-page)")
    color = loss if off else pred
    parts = []
    for i, d in enumerate(DIFFICULTY):
        x, h = _TASK_X0 + _TASK_DX * i, _TASK_UNIT * d
        mine = d > LIMIT
        parts.append(_rect(x, _TASK_BASE - h, 9, h, ink if mine else page, "none" if mine else ink3, rx=1))
    right_end = _TASK_X0 + _TASK_DX * len(DIFFICULTY)
    parts += [_line(_TASK_X0 - 6, _TASK_BASE, right_end, _TASK_BASE, ink3, 0.6),
              _line(_TASK_X0 - 6, _TASK_BASE - _TASK_UNIT * LIMIT, right_end, _TASK_BASE - _TASK_UNIT * LIMIT, ink3,
                    0.6),
              _t(_TASK_X0 - 8, _TASK_BASE - _TASK_UNIT * LIMIT + 2.5, words_["limit"], 6.3, 600, ink2, "end")]
    y_mine = _clamp(_TASK_BASE - _TASK_UNIT * got[0], 8, _TASK_BASE + 4)
    parts += [_line(_TASK_X0 - 6, y_mine, right_end, y_mine, color, 1.6),
              _t(right_end, y_mine - 3, _short(got[0], lang), 7, 700, color, "end")]
    if off:
        y_want = _TASK_BASE - _TASK_UNIT * want[0]
        parts.append(_line(_TASK_X0 - 6, y_want, right_end, y_want, ink2, 1.2, "2 1.5"))
    # below: the learner's mean at each limit, over the number of tasks left
    top = _LIM_BASE - _LIM_UNIT * 10
    parts += [_line(_LIM_X0 - 6, _LIM_BASE, _LIM_X0 + _LIM_DX * (len(LIMITS) - 1) + 10, _LIM_BASE, ink3, 0.6),
              _line(_LIM_X0 - 6, top, _LIM_X0 - 6, _LIM_BASE, ink3, 0.6),
              _t(_LIM_X0 - 9, top + 3, "10", 6.3, 600, ink2, "end"), _t(_LIM_X0 - 9, _LIM_BASE + 2, "0", 6.3, 600,
                                                                        ink2, "end"),
              _t(_LIM_X0 - 6, top - 8, words_["mean"], 6.5, 700, ink2),
              _t(_LIM_X0 - 9, _LIM_BASE + 20, words_["count"], 6.3, 600, ink3, "end"),
              _t(_LIM_X0 + _LIM_DX * (len(LIMITS) - 1) / 2, _LIM_BASE + 32, words_["limits"], 6.5, 600, ink2, "middle")]
    for k, p in enumerate(LIMITS):
        x = _LIM_X0 + _LIM_DX * k
        left = sum(1 for d in DIFFICULTY if d > p)
        parts += [_rect(x - 5, _LIM_BASE - 1.2 * left, 10, 1.2 * left, ink3, "none", rx=1),
                  _t(x, _LIM_BASE + 10, str(p), 6.3, 600, ink2, "middle"),
                  _t(x, _LIM_BASE + 20, str(left), 6.3, 600, ink3, "middle")]
    mine = [(_LIM_X0 + _LIM_DX * k, _clamp(_LIM_BASE - _LIM_UNIT * v, top - 4, _LIM_BASE + 4))
            for k, v in enumerate(got[1:])]
    if off:
        parts.append(_path([(_LIM_X0 + _LIM_DX * k, _LIM_BASE - _LIM_UNIT * v) for k, v in enumerate(want[1:])],
                           ink2, "2 1.5"))
    parts.append(_path(mine, color))
    parts += [_circle(x, y, 2.4, color) for x, y in mine]
    parts.append(_t(_LIM_X0 + _LIM_DX * (len(LIMITS) - 1) - 4, min(y_ for _, y_ in mine[-3:]) - 6, words_["yours"]["left_over"], 6.3, 700, color, "end"))
    if off:
        parts.append(_t(_LIM_X0 + _LIM_DX * (len(LIMITS) - 1) - 4, _LIM_BASE - _LIM_UNIT * want[-1] + 12, words_["course"], 6.3, 600,
                        ink2, "end"))
    alt = words_["alt_left"].format(mine=_short(got[0], lang), first=_short(got[1], lang), last=_short(got[-1], lang))
    note = (_note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, left_over) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(_LIM_BASE + 40, alt, parts) + note, alt=w["title"])


_DOT_X0, _DOT_S = 30.0, 11.0
_SH_BASE, _SH_H = 176.0, 80.0


def in_time_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["in_time"]
    fn = _fn(seen)
    mean_time = round(float(np.mean(TIMES)), 1)
    points = LEADS + [mean_time]
    got = _STOPPED if fn is None else _call(_values(fn, list(TIMES), points))
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [float(in_time(TIMES, p)) for p in points]
    off = _differs(got, want)
    odd = any(v < -1e-9 or v > 1 + 1e-9 for v in got)
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    color = loss if off else pred
    parts = []
    for i, t in enumerate(TIMES):
        parts.append(_circle(_DOT_X0 + _DOT_S * t, 14 + 7 * (i % 3), 2.4, ink))
    x_mean = _DOT_X0 + _DOT_S * mean_time
    parts += [_line(x_mean, 6, x_mean, 36, ink2, 1.0),
              _t(x_mean + 3, 44, f"{words_['average']} {_num(mean_time, lang)}", 6.3, 700, ink2),
              _line(_DOT_X0, 50, _DOT_X0 + _DOT_S * 26, 50, ink3, 0.6)]
    for s in range(0, 30, 5):
        parts += [_line(_DOT_X0 + _DOT_S * s, 50, _DOT_X0 + _DOT_S * s, 53, ink3, 0.6),
                  _t(_DOT_X0 + _DOT_S * s, 61, str(s), 6.3, 600, ink2, "middle")]
    parts.append(_t(_DOT_X0 + _DOT_S * 13, 72, words_["seconds"], 6.5, 600, ink2, "middle"))
    # below: the learner's share at each lead time
    top = _SH_BASE - _SH_H
    parts += [_line(_DOT_X0, _SH_BASE, _DOT_X0 + _DOT_S * 26, _SH_BASE, ink3, 0.6),
              _line(_DOT_X0, top, _DOT_X0 + _DOT_S * 26, top, ink3, 0.4),
              _t(_DOT_X0 - 3, top + 2.5, "1", 6.3, 600, ink2, "end"),
              _t(_DOT_X0 - 3, _SH_BASE + 2.5, "0", 6.3, 600, ink2, "end"),
              _t(_DOT_X0, top - 6, words_["share"], 6.5, 700, ink2),
              _line(x_mean, top, x_mean, _SH_BASE, ink3, 0.6)]
    for s in range(0, 30, 5):
        parts.append(_t(_DOT_X0 + _DOT_S * s, _SH_BASE + 10, str(s), 6.3, 600, ink2, "middle"))
    parts.append(_t(_DOT_X0 + _DOT_S * 13, _SH_BASE + 21, words_["lead"], 6.5, 600, ink2, "middle"))
    if off:
        parts.append(_path([(_DOT_X0 + _DOT_S * p, _SH_BASE - _SH_H * v) for p, v in zip(LEADS, want)], ink2,
                           "2 1.5"))
    mine = [(_DOT_X0 + _DOT_S * p, _clamp(_SH_BASE - _SH_H * v, top - 3, _SH_BASE + 4)) for p, v in zip(LEADS, got)]
    parts.append(_path(mine, color))
    parts += [_circle(x, y, 1.6, color) for x, y in mine]
    # the learner's share at 7 seconds and at the average, and the first lead time at which every driver is in time
    full = next((p for p, v in zip(LEADS, got) if abs(v - 1) < 1e-9), None)
    y = _SH_BASE + 40
    for k, (value, label) in enumerate(((_short(got[LEADS.index(LEAD)], lang), words_["at_lead"]),
                                        (_short(got[-1], lang), words_["at_mean"]),
                                        (str(full) if full is not None else words_["never"], words_["for_all"]))):
        x = 60.0 + 105.0 * k
        parts += [_t(x, y, value, 12, 700, color, "middle"), _t(x, y + 11, label, 6.8, 600, ink2, "middle")]
    alt = words_["alt_time"].format(lead=_short(got[LEADS.index(LEAD)], lang), mean=_short(got[-1], lang))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, in_time) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 18, alt, parts) + note, alt=w["title"])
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
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    x = float(x)
    if not math.isfinite(x) or abs(x) >= 1e6:
        return f"{x:.3g}"
    return repr(round(x, 4) + 0.0)


def _shown(v) -> str:
    """A value in a check message: numbers as Python shows them, and an array as a list."""
    if isinstance(v, (list, tuple, np.ndarray)) and np.ndim(v) > 0:
        return "[" + ", ".join(_shown(x) for x in v) + "]"
    if isinstance(v, np.ndarray):
        v = v[()]
    if _number(v) or isinstance(v, (float, np.floating)):
        return _plain_number(v)
    return check._as_python(v)


_IMPORT = "import numpy as np\n\n\n"


# exercise 1: left_over, what the system leaves to the person
def _lo(fill: str) -> str:
    return _IMPORT + "def left_over(difficulty, limit):\n    d = np.array(difficulty)\n" + f"    return {fill}\n"


_L_START = _lo("...")
_L = _lo("d[d > limit].mean()")
_L_DONE = _lo("d[d <= limit].mean()")
_L_ALL = _lo("d.mean()")
_L_FROM = _lo("d[d >= limit].mean()")
_L_COUNT = _lo("len(d[d > limit])")
_L_SHARE = _lo("(d > limit).mean()")
_L_PLACE = _lo("d[limit:].mean()")


# exercise 2: in_time, the drivers who take over in time
def _it(fill: str) -> str:
    return _IMPORT + "def in_time(times, lead):\n    t = np.array(times)\n" + f"    return {fill}\n"


_T_START = _it("...")
_T = _it("(t <= lead).mean()")
_T_LATE = _it("(t > lead).mean()")
_T_COUNT = _it("(t <= lead).sum()")
_T_MEAN = _it("t.mean() <= lead")
_T_PERCENT = _it("(t <= lead).mean() * 100")
_T_EACH = _it("t <= lead")
_T_BEFORE = _it("(t < lead).mean()")

# In every visible case of left_over, the difficulties run 1, 2, 3 and on, so that the tasks after place `limit` are
# the tasks harder than `limit`; a hidden case holds them in another order. In every visible case of in_time, no
# driver takes exactly the lead time; a hidden case has one who does.
_L_VISIBLE = [([1, 2, 3, 4, 5, 6], 3), ([1, 2, 3, 4], 1), ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 7)]
_T_VISIBLE = [([2.0, 3.5, 9.0, 4.0], 5), ([1.9, 25.7], 7), ([3.1, 6.4, 7.7, 12.5, 2.6], 10)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "left_over": FunctionBox(
        name="left_over",
        function="left_over",
        start=_L_START,
        solution=_L,
        visible=_L_VISIBLE,
        hidden=[([3, 8, 5, 9], 5), ([7, 2, 9, 4], 5), ([2, 7, 1, 4, 9], 4), (list(DIFFICULTY), LIMIT),
                (list(DIFFICULTY), 0)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=left_over_picture,
        mistakes=[
            Mistake("done", wrong=_L_DONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function takes the mean of the "
                       "tasks the system does itself. Which tasks are left to the person?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie neemt het gemiddelde van de "
                       "taken die het systeem zelf doet. Welke taken blijven over voor de mens?"),
            Mistake("all", wrong=_L_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function takes the mean of all "
                       "tasks, as if the system did none. Which tasks does the system do itself?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie neemt het gemiddelde van alle "
                       "taken, alsof het systeem niets deed. Welke taken doet het systeem zelf?"),
            Mistake("from", wrong=_L_FROM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts a task with a "
                       "difficulty of exactly `limit` as the person's. The system does every task up to `limit`, the "
                       "limit included: which comparison leaves that task out?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie rekent een taak met een "
                       "moeilijkheid van precies `limit` tot de taken van de mens. Het systeem doet elke taak tot en "
                       "met `limit`: welke vergelijking laat deze taak weg?"),
            Mistake("count", wrong=_L_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the tasks that are "
                       "left. What is their mean difficulty?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de taken die overblijven. "
                       "Wat is de gemiddelde moeilijkheid van deze taken?"),
            Mistake("share", wrong=_L_SHARE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the share of the "
                       "tasks that are left. What is the mean of their difficulty?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het deel van de taken dat "
                       "overblijft. Wat is de gemiddelde moeilijkheid van de taken die overblijven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the mean difficulty of the tasks harder than `limit`.",
                      "nl": "Vervang de `...` door de gemiddelde moeilijkheid van de taken boven `limit`."},
            "arguments": _args_text("difficulty, limit",
                                    {"en": "the difficulty of each task and the limit of the system",
                                     "nl": "de moeilijkheid van elke taak en de grens van het systeem"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep only the "
                            "values of `d` above `limit`, and give their mean?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie alleen de waarden van "
                            "`d` boven `limit` over, en geeft je functie het gemiddelde van deze waarden?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the tasks are not in order of difficulty. Does your function keep "
                             "the tasks after place `limit`, or the tasks harder than `limit`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier staan de taken niet op volgorde van moeilijkheid. Houdt je "
                             "functie de taken na plaats `limit` over, of de taken boven `limit`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: what happens to the tasks of the person as "
                              "the limit rises?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wat gebeurt er met de taken van de mens "
                              "als de grens stijgt?"},
        },
    ),
    "in_time": FunctionBox(
        name="in_time",
        function="in_time",
        start=_T_START,
        solution=_T,
        visible=_T_VISIBLE,
        hidden=[([7.0, 3.0, 9.5, 5.2], 7), ([8.0, 9.5], 7), ([1.9, 2.3, 4.0], 4.0), (list(TIMES), LEAD),
                (list(TIMES), 26)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=in_time_picture,
        mistakes=[
            Mistake("late", wrong=_T_LATE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the share of drivers "
                       "who are too late. Which drivers take over in time?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het deel van de "
                       "bestuurders dat te laat is. Welke bestuurders nemen het op tijd over?"),
            Mistake("count", wrong=_T_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the drivers in "
                       "time. Which share of all drivers is that?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de bestuurders die op tijd "
                       "zijn. Welk deel van alle bestuurders is dat?"),
            Mistake("mean", wrong=_T_MEAN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function asks whether the average "
                       "driver is in time. How many of the drivers are in time, as a share?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt of de gemiddelde "
                       "bestuurder op tijd is. Welk deel van de bestuurders is op tijd?"),
            Mistake("percent", wrong=_T_PERCENT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives a percentage. Can it "
                       "give the share as a number from 0 to 1?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een percentage. Kan je "
                       "functie het deel geven als een getal van 0 tot 1?"),
            Mistake("each", wrong=_T_EACH,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function says for each driver "
                       "whether the driver is in time. Which single number gives the share of `True`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zegt voor elke bestuurder of de "
                       "bestuurder op tijd is. Welk getal geeft het deel met `True`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of drivers whose takeover time is at most `lead`.",
                      "nl": "Vervang de `...` door het deel van de bestuurders met een overnametijd van hooguit "
                            "`lead`."},
            "arguments": _args_text("times, lead",
                                    {"en": "the takeover time of each driver and the lead time",
                                     "nl": "de overnametijd van elke bestuurder en de beschikbare tijd"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give the share "
                            "of the values of `t` that are at most `lead`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie het deel van de "
                            "waarden van `t` van hooguit `lead`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, a driver takes exactly `lead` seconds. Is that driver in time?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier doet een bestuurder precies `lead` seconden over de "
                             "overname. Is deze bestuurder op tijd?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how long a lead time does every driver need?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel tijd heeft elke bestuurder nodig?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["left_over", "in_time", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("left_over", _L_START, "empty", None),
    ("left_over", "", "empty", None),
    ("left_over", _L, "correct", None),
    ("left_over", _lo("np.mean(d[d > limit])"), "correct", None),
    ("left_over", _lo("d[limit < d].mean()"), "correct", None),
    ("left_over", _lo("d[d > limit].sum() / (d > limit).sum()"), "correct", None),
    ("left_over", _lo("np.mean([x for x in d if x > limit])"), "correct", None),
    ("left_over", _L_DONE, "wrong", "done"),
    ("left_over", _lo("np.mean(d[d <= limit])"), "wrong", "done"),
    ("left_over", _L_ALL, "wrong", "all"),
    ("left_over", _lo("np.mean(d)"), "wrong", "all"),
    ("left_over", _L_FROM, "wrong", "from"),
    ("left_over", _lo("d[d > limit - 1].mean()"), "wrong", "from"),
    ("left_over", _L_COUNT, "wrong", "count"),
    ("left_over", _lo("(d > limit).sum()"), "wrong", "count"),
    ("left_over", _L_SHARE, "wrong", "share"),
    ("left_over", _lo("np.mean(d > limit)"), "wrong", "share"),
    ("left_over", _L_PLACE, "almost", None),
    ("left_over", _lo("np.mean(d[limit:])"), "almost", None),
    ("left_over", _lo("d[d > limit].max()"), "wrong", None),
    ("left_over", _lo("d[d > limit].mean())"), "error", None),
    ("left_over", _L.replace("def left_over(difficulty, limit):", "def left_over(difficulty):"), "error",
     "arguments"),
    ("left_over", _L.replace("    return ", "    if len(d) == -1:\n        return "), "wrong", "unreached"),
    ("left_over", _L.replace("    return", "    answer ="), "wrong", "no-return"),
    ("left_over", _L.replace("    return ", "    print(d)\n    answer = "), "wrong", "prints"),
    ("left_over", _L.replace("    d = np.array(difficulty)\n", "    d = np.array(difficulty)\n    more = ...\n"),
     "wrong", "dots-left"),
    ("left_over", "x = 1\n", "wrong", "no-function"),
    ("in_time", _T_START, "empty", None),
    ("in_time", "", "empty", None),
    ("in_time", _T, "correct", None),
    ("in_time", _it("np.mean(t <= lead)"), "correct", None),
    ("in_time", _it("(t <= lead).sum() / len(t)"), "correct", None),
    ("in_time", _it("1 - (t > lead).mean()"), "correct", None),
    ("in_time", _it("np.mean([x <= lead for x in t])"), "correct", None),
    ("in_time", _T_LATE, "wrong", "late"),
    ("in_time", _it("np.mean(t > lead)"), "wrong", "late"),
    ("in_time", _T_COUNT, "wrong", "count"),
    ("in_time", _it("len(t[t <= lead])"), "wrong", "count"),
    ("in_time", _T_MEAN, "wrong", "mean"),
    ("in_time", _it("np.mean(t) <= lead"), "wrong", "mean"),
    ("in_time", _T_PERCENT, "wrong", "percent"),
    ("in_time", _it("100 * np.mean(t <= lead)"), "wrong", "percent"),
    ("in_time", _T_EACH, "wrong", "each"),
    ("in_time", _it("lead >= t"), "wrong", "each"),
    ("in_time", _T_BEFORE, "almost", None),
    ("in_time", _it("np.mean(t < lead)"), "almost", None),
    ("in_time", _it("t[t <= lead].mean()"), "wrong", None),
    ("in_time", _it("(t <= lead).mean())"), "error", None),
    ("in_time", _T.replace("def in_time(times, lead):", "def in_time(times):"), "error", "arguments"),
    ("in_time", _T.replace("    return ", "    if len(t) == -1:\n        return "), "wrong", "unreached"),
    ("in_time", _T.replace("    return", "    answer ="), "wrong", "no-return"),
    ("in_time", _T.replace("    return ", "    print(t)\n    answer = "), "wrong", "prints"),
    ("in_time", _T.replace("    t = np.array(times)\n", "    t = np.array(times)\n    more = ...\n"), "wrong",
     "dots-left"),
    ("in_time", "x = 1\n", "wrong", "no-function"),
]
