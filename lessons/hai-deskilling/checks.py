# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-deskilling: drop gives how much a detection rate dropped from one period to the next, and
skill follows a made-up skill month by month, sliding toward a floor while a system does the task and climbing back
with practice.

Sources, read for this lesson:
- K. Budzyń, M. Romańczyk, D. Kitala and colleagues (20 authors, the last Y. Mori), "Endoscopist deskilling risk after
  exposure to artificial intelligence in colonoscopy: a multicentre, observational study", The Lancet
  Gastroenterology & Hepatology 10(10) (2025) 896-903, DOI 10.1016/S2468-1253(25)00133-5 (the abstract in the
  repository of the University of Warwick, the press release on EurekAlert, and the reports of ASCO Post, ACG and
  MDedge): "We conducted a retrospective, observational study at four endoscopy centres in Poland"; colonoscopies
  without AI in the 3 months before and the 3 months after AI came in, by 19 experienced endoscopists with over 2,000
  colonoscopies each; "The ADR of standard colonoscopy decreased significantly from 28·4% (226 of 795) before to 22·4%
  (145 of 648)" after exposure to AI, an absolute difference of -6.0 percentage points (95% CI -10.5 to -1.6,
  p=0.0089); the ADR with AI after it came in was 25.3% (186 of 734); "Continuous exposure to AI might reduce the ADR
  of standard non-AI assisted colonoscopy"; the authors as MDedge quotes them: "Clinicians should be aware that while
  AI can boost detection rates, prolonged reliance may subtly affect their performance" and "Monitoring one's own
  detection rates in both AI-assisted and non-AI-assisted procedures can help identify changes early."; their reply to
  letters, Lancet Gastroenterol Hepatol 10(12) (2025) 1061-1062, DOI 10.1016/S2468-1253(25)00288-2 (the PDF in the
  repository of TU Delft): "our study was designed to generate hypotheses rather than to provide definitive
  conclusions."; the letter of D. van de Sande and colleagues in the same pages proposes "scheduling deliberate
  AI-off practice" and "auditing with-AI and without-AI performance as separate indicators".
- S. M. Casner, R. W. Geven, M. P. Recker and J. W. Schooler, "The retention of manual flying skills in the automated
  cockpit", Human Factors 56(8) (2014) 1506-1516, DOI 10.1177/0018720814535628 (the full paper): 16 airline pilots in
  a Boeing 747-400 simulator, each tested once; "We found pilots' instrument scanning and manual control skills to be
  mostly intact, even when pilots reported that they were infrequently practiced."; "However, when pilots were asked
  to manually perform the cognitive tasks needed for manual flight (e.g., tracking the aircraft's position without the
  use of a map display, deciding which navigational steps come next, recognizing instrument system failures), we
  observed more frequent and significant problems."; performance on these tasks was linked to how often the pilots
  had task-unrelated thoughts while the automation flew; "all but 1 pilot followed the erroneous airspeed indicator to
  the point at which the stall warning system was triggered".
- Federal Aviation Administration, SAFO 13002, "Manual Flight Operations" (1/4/13) (the PDF of the FAA): "This SAFO
  encourages operators to promote manual flight operations when appropriate."; "However, continuous use of autoflight
  systems could lead to degradation of the pilot's ability to quickly recover the aircraft from an undesired state.";
  "Operational policies should be developed or reviewed to ensure there are appropriate opportunities for pilots to
  exercise manual flying skills, such as in non-RVSM airspace and during low workload conditions."
- L. Bainbridge, "Ironies of automation", Automatica 19(6) (1983) 775-779, DOI 10.1016/0005-1098(83)90046-8 (a scan of
  the paper): "Unfortunately, physical skills deteriorate when they are not used, particularly the refinements of gain
  and timing. This means that a formerly experienced operator who has been monitoring an automated process may now be
  an inexperienced one."; "One is that efficient retrieval of knowledge from longterm memory depends on frequency of
  use"; "Perhaps the final irony is that it is the most successful automated systems, with rare need for manual
  intervention, which may need the greatest investment in human operator training."
- H. Bastani, O. Bastani, A. Sungu, H. Ge, Ö. Kabakcı and R. Mariman, "Generative AI without guardrails can harm
  learning: evidence from high school mathematics", PNAS 122(26) (2025) e2422633122, DOI 10.1073/pnas.2422633122 (the
  abstract, and the reports of Knowledge at Wharton and PsyPost): "nearly a thousand high school math students";
  practice with the AI "significantly improves performance (48% improvement in grades for GPT Base and 127% for GPT
  Tutor)"; after access was taken away, "students actually perform worse than those who never had access (17%
  reduction in grades for GPT Base)"; GPT Tutor had "prompts designed to safeguard learning", which Wharton describes
  as "designed to guide students with hints rather than directly giving answers"; "These negative learning effects are
  largely mitigated by the safeguards in GPT Tutor"; "Without guardrails, students attempt to use GPT-4 as a "crutch"
  during practice problem sessions".
- K. Z. Gajos and L. Mamykina, "Do people engage cognitively with AI? Impact of AI assistance on incidental learning",
  IUI '22 (2022) 794-806, DOI 10.1145/3490099.3511138 (the abstract on arXiv): with a recommendation and an
  explanation, "they made better decisions than they did when they received no such help, but they did not learn.";
  with only an explanation and no recommendation, "This condition led to both more accurate decisions and learning
  gains."
- L. Dahmani and V. D. Bohbot, "Habitual use of GPS negatively impacts spatial memory during self-guided navigation",
  Scientific Reports (2020), DOI 10.1038/s41598-020-62877-0 (the abstract): 50 regular drivers; "people with greater
  lifetime GPS experience have worse spatial memory during self-guided navigation"; a correlational study.

The quick checks lean on the lesson hai-automation-bias: an omission error and a commission error, and the words of
R. Parasuraman and D. H. Manzey (2010) as that lesson quotes them: "Automation bias occurs in both naive and expert
participants" and the effects "emerge primarily when task load is high".

The four endoscopists of the picture of Exercise 1, their colonoscopies, and the skill model with its numbers are made
up. Learner text in the pictures goes through html.escape.
"""
import ast
import copy
import html
import math

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-deskilling"
LANGS = ("en", "nl")
# ======== the course's own drop and skill, the made-up endoscopists and the skill model ==================================

def drop(before, after):
    b = np.array(before)
    a = np.array(after)
    return b.mean() - a.mean()


def skill(practice, start, floor, forget, learn):
    s = start
    levels = []
    for p in practice:
        if p == 1:
            s = s + learn * (1 - s)
        else:
            s = floor + (s - floor) * (1 - forget)
        levels.append(s)
    return levels


# Budzyń and colleagues (2025): colonoscopies without AI with at least one adenoma found, out of all colonoscopies
# without AI, in the 3 months before AI came in and the 3 months after; and the colonoscopies with AI after.
BEFORE = (226, 795)
AFTER = (145, 648)
WITH_AI = (186, 734)

# The made-up endoscopists of the picture of Exercise 1: each did 20 colonoscopies before the AI came in and 16
# without AI after; FOUND has how many had an adenoma found. Endoscopist C finds fewer adenomas after, at the same
# rate.
ENDO_BEFORE, ENDO_AFTER = 20, 16
FOUND_BEFORE = [6, 7, 5, 6]
FOUND_AFTER = [4, 4, 4, 3]


def _ones(found: int, n: int) -> list:
    """A list of n colonoscopies: a 1 for each of the first `found`, a 0 for the others."""
    return [1] * found + [0] * (n - found)


ENDO = [(_ones(f, ENDO_BEFORE), _ones(g, ENDO_AFTER)) for f, g in zip(FOUND_BEFORE, FOUND_AFTER)]
ENDO_ALL = ([v for b, _ in ENDO for v in b], [v for _, a in ENDO for v in a])

# The made-up skill model of the pictures: start, floor, forget, learn (exact binary fractions), and the schedules of
# Exercise 2 over 24 months: never by hand, by hand one month in four, always by hand.
MODEL = (0.875, 0.25, 0.125, 0.375)
MONTHS = 24
SCHEDULES = [[0] * MONTHS, [0, 0, 0, 1] * (MONTHS // 4), [1] * MONTHS]

# The idea picture: 6 months by hand from a skill of 0.25, then 14 months in which the system does the task.
IDEA_PLAN = [1] * 6 + [0] * 14


def numbers() -> dict:
    """The numbers the text uses."""
    b, a = BEFORE[0] / BEFORE[1], AFTER[0] / AFTER[1]
    lines = [skill(p, *MODEL) for p in SCHEDULES]
    idea = skill(IDEA_PLAN, MODEL[1], *MODEL[1:])
    return {
        "before": round(b, 3),
        "after": round(a, 3),
        "with_ai": round(WITH_AI[0] / WITH_AI[1], 3),
        "drop": round(b - a, 2),
        "relative": round(1 - a / b, 2),
        "fewer_found": BEFORE[0] - AFTER[0],
        "fewer_done": BEFORE[1] - AFTER[1],
        "endo": [round(float(drop(x, y)), 4) for x, y in ENDO],
        "endo_all": round(float(drop(*ENDO_ALL)), 4),
        "never_year": round(lines[0][11], 2),
        "never_end": round(lines[0][-1], 2),
        "quarter_range": (round(min(lines[1][12:]), 2), round(max(lines[1][12:]), 2)),
        "always_end": round(lines[2][-1], 3),
        "idea_top": round(idea[5], 2),
        "idea_end": round(idea[-1], 2),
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
        "title": "deskilling",
        "caption": "a made-up skill, month by month",
        "skill": "skill",
        "floor": "floor",
        "hand": "by hand",
        "system": "the system does the task",
        "fails": "the system fails here,",
        "takes_over": "and the person takes over",
        "alt": "A made-up skill over 20 months. It climbs from the floor to {top} in 6 months of doing the task by "
               "hand, then slides back toward the floor during 14 months in which the system does the task. It is at "
               "{end} at the moment the system fails and the person has to take over.",
    },
    "nl": {
        "title": "deskilling",
        "caption": "een verzonnen vaardigheid, maand voor maand",
        "skill": "vaardigheid",
        "floor": "bodem",
        "hand": "met de hand",
        "system": "het systeem doet de taak",
        "fails": "hier faalt het systeem,",
        "takes_over": "en de persoon neemt het over",
        "alt": "Een verzonnen vaardigheid over 20 maanden. De vaardigheid klimt van de bodem naar {top} in 6 maanden "
               "met de hand werken, en zakt dan terug naar de bodem in 14 maanden waarin het systeem de taak doet. "
               "De vaardigheid staat op {end} op het moment dat het systeem faalt en de persoon het moet overnemen.",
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


def _path(points: list, color: str, width: float = 1.2) -> str:
    d = " ".join(f"{'M' if k == 0 else 'L'} {x:.1f} {y:.1f}" for k, (x, y) in enumerate(points))
    return f'<path d="{d}" style="fill:none;stroke:{color};stroke-width:{width}"/>'


def idea_picture(lang: str) -> str:
    """A made-up skill that climbs while a person works by hand, slides toward a floor while the system does the task,
    and is low at the moment the system fails (ink only)."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    start, floor = MODEL[1], MODEL[1]
    levels = [start] + skill(IDEA_PLAN, start, *MODEL[1:])

    def x_(m: float) -> float:
        return 44.0 + 11.0 * m

    def y_(v: float) -> float:
        return 132.0 - 88.0 * v

    parts = [_t(8, 14, w["title"], 8.5, 700, ink), _t(8, 26, w["caption"], 7, 600, ink2),
             _line(x_(0), y_(1), x_(0), y_(0), ink3), _line(x_(0), y_(0), x_(20), y_(0), ink3),
             _t(x_(0) - 4, y_(1) + 3, "1", 7, 600, ink2, "end"), _t(x_(0) - 4, y_(0) + 3, "0", 7, 600, ink2, "end"),
             _t(x_(0) - 4, y_(0.5) + 3, w["skill"], 7, 700, ink2, "end"),
             _line(x_(0), y_(floor), x_(20), y_(floor), ink3, 0.8),
             _t(x_(20) + 4, y_(floor) + 3, w["floor"], 7, 600, ink2),
             _line(x_(6), y_(1), x_(6), y_(0), ink3, 0.8),
             _t(x_(3), y_(0) + 11, w["hand"], 7, 700, ink2, "middle"),
             _t(x_(13), y_(0) + 11, w["system"], 7, 700, ink2, "middle")]
    parts.append(_path([(x_(m), y_(v)) for m, v in enumerate(levels)], ink, 1.4))
    top, end = levels[6], levels[-1]
    parts += [_circle(x_(6), y_(top), 2.6, ink), _t(x_(6) + 5, y_(top) + 3, _num(round(top, 2), lang), 7, 700, ink2),
              _circle(x_(20), y_(end), 3.2, "var(--ea-page)", ink),
              _t(x_(20) + 6, y_(end) - 26, w["fails"], 7, 600, ink2, "end"),
              _t(x_(20) + 6, y_(end) - 17, w["takes_over"], 7, 600, ink2, "end"),
              _line(x_(20), y_(end) - 13, x_(20), y_(end) - 5, ink2, 0.8),
              _t(x_(20) + 6, y_(end) + 3, _num(round(end, 2), lang), 7, 700, ink2)]
    alt = w["alt"].format(top=_num(round(top, 2), lang), end=_num(round(end, 2), lang))
    return _svg(150, alt, parts)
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


# ======== the pictures of the learner's own drop and skill ===============================================================

YOURS_TEXT = {
    "en": {
        "drop": {
            "title": "Your drop() for four made-up endoscopists",
            "intro": "Four made-up endoscopists each did 20 colonoscopies before an AI system came in, and 16 without "
                     "it after. A filled square is a colonoscopy with an adenoma found, an open square one without. "
                     "The bars show your `drop` for each endoscopist, and for all four together.",
            "none": "As soon as your `drop` gives a number for each endoscopist, the bars appear here.",
            "right": "Right: endoscopist C found 5 adenomas in 20 colonoscopies before and 4 in 16 after: one find "
                     "fewer, but the same rate, so the drop is 0. Over all four, the rate dropped by about 0.066. "
                     "Which endoscopist dropped the most?",
            "off": "Your bars differ from the course where a dashed outline sits beside them. Do you subtract the "
                   "share of colonoscopies with a find after from the share before?",
            "elsewhere": "For these four endoscopists, your `drop` gives the same as the course. The check tries "
                         "other cases too: what does the check say there?",
        },
        "skill": {
            "title": "Your skill() over 24 made-up months",
            "intro": "The same made-up skill under three plans: never by hand, by hand one month in four, and always "
                     "by hand. It starts at 0.875, with a floor of 0.25, `forget` at 0.125 and `learn` at 0.375. The "
                     "lines are your `skill` for each plan.",
            "none": "As soon as your `skill` gives a list with a number for each month, the lines appear here.",
            "right": "Right: never by hand, the skill slides from 0.875 to 0.38 in a year and ends close to the floor. "
                     "One month by hand in four keeps it between about 0.58 and 0.74. Where would each person stand "
                     "on the day the system fails?",
            "off": "Your lines differ from the course where a dashed circle sits beside them. In a month with the "
                   "system, does `s` move a share `forget` of the way down to `floor`?",
            "elsewhere": "For these three plans, your `skill` gives the same as the course. The check tries other "
                         "cases too: what does the check say there?",
        },
        "found": "adenoma found",
        "none_found": "none found",
        "before": "before: 20",
        "after": "after, no AI: 16",
        "drop_head": "drop",
        "names": ["A", "B", "C", "D"],
        "all": "all four",
        "all_note": "80 before, 64 after",
        "month": "month",
        "skill_axis": "skill",
        "floor": "floor",
        "plans": ["never by hand", "by hand 1 month in 4", "always by hand"],
        "alt_drop": "your drop per endoscopist: {values}",
        "alt_skill": "your skill after 24 months per plan: {values}",
    },
    "nl": {
        "drop": {
            "title": "Je drop() voor vier verzonnen endoscopisten",
            "intro": "Vier verzonnen endoscopisten deden elk 20 coloscopieën voordat er een AI-systeem kwam, en 16 "
                     "zonder AI daarna. Een gevuld vierkantje is een coloscopie met een gevonden adenoom, een open "
                     "vierkantje een coloscopie zonder. De balken tonen je `drop` per endoscopist, en voor alle vier "
                     "samen.",
            "none": "Zodra je `drop` voor elke endoscopist een getal geeft, verschijnen hier de balken.",
            "right": "Goed: endoscopist C vond 5 adenomen in 20 coloscopieën voor de AI en 4 in 16 erna: één vondst "
                     "minder, maar hetzelfde percentage, en de daling is 0. Over alle vier samen daalde het percentage "
                     "met ongeveer 0,066. Bij welke endoscopist daalde het percentage het meest?",
            "off": "Je balken wijken af van de course waar een gestippelde rand naast een balk staat. Trek je het "
                   "deel van de coloscopieën met een vondst na de komst van de AI af van het deel voor de komst van de AI?",
            "elsewhere": "Voor deze vier endoscopisten geeft je `drop` hetzelfde als de course. De check probeert ook "
                         "andere gevallen: wat zegt de check daar?",
        },
        "skill": {
            "title": "Je skill() over 24 verzonnen maanden",
            "intro": "Dezelfde verzonnen vaardigheid met drie plannen: nooit met de hand, één maand op de vier met de "
                     "hand, en altijd met de hand. De vaardigheid begint op 0,875, met een bodem van 0,25, `forget` "
                     "op 0,125 en `learn` op 0,375. De lijnen zijn je `skill` per plan.",
            "none": "Zodra je `skill` een lijst geeft met een getal voor elke maand, verschijnen hier de lijnen.",
            "right": "Goed: nooit met de hand zakt de vaardigheid in een jaar van 0,875 naar 0,38, en aan het eind zit "
                     "de vaardigheid vlak bij de bodem. Eén maand op de vier met de hand houdt de vaardigheid tussen "
                     "ongeveer 0,58 en 0,74. Waar staat elke persoon op de dag dat het systeem faalt?",
            "off": "Je lijnen wijken af van de course waar een gestippeld rondje naast een lijn staat. Schuift `s` in "
                   "een maand met het systeem een deel `forget` van de afstand omlaag naar `floor`?",
            "elsewhere": "Voor deze drie plannen geeft je `skill` hetzelfde als de course. De check probeert ook "
                         "andere gevallen: wat zegt de check daar?",
        },
        "found": "adenoom gevonden",
        "none_found": "niets gevonden",
        "before": "voor: 20",
        "after": "erna, zonder AI: 16",
        "drop_head": "daling",
        "names": ["A", "B", "C", "D"],
        "all": "alle vier",
        "all_note": "80 voor, 64 erna",
        "month": "maand",
        "skill_axis": "vaardigheid",
        "floor": "bodem",
        "plans": ["nooit met de hand", "met de hand 1 op 4", "altijd met de hand"],
        "alt_drop": "je drop per endoscopist: {values}",
        "alt_skill": "je skill na 24 maanden per plan: {values}",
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


def _checked_list(fn):
    """fn, stopping with an error when it does not give a list with a number for each month; the numbers as floats."""
    def run_(practice, *args):
        with np.errstate(all="ignore"):
            v = fn(list(practice), *args)
        if not isinstance(v, (list, tuple, np.ndarray)) or len(v) != len(practice) \
                or not all(_number(x) for x in v):
            raise ValueError("not a list of numbers")
        return [float(x) for x in v]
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


def _shown_number(v: float, lang: str, digits: int = 4) -> str:
    shown = _num(round(v, digits), lang)
    return _num(float(f"{v:.2g}"), lang) if len(shown) > 7 else shown


_DROP_ZERO, _DROP_SCALE = 222.0, 380.0


def _drop_x(v: float) -> float:
    return _DROP_ZERO + _DROP_SCALE * min(max(v, -0.12), 0.16)


def _drop_bar(y: float, mine: float, want: float, color: str, lang: str) -> list:
    """The learner's drop as a bar from the zero line, the course's dashed where it differs, and the number."""
    left, right = sorted((_DROP_ZERO, _drop_x(mine)))
    parts = [_rect(left, y, right - left, 8, color, "none", rx=1)]
    if abs(mine - want) > 1e-6:
        lo, hi = sorted((_DROP_ZERO, _drop_x(want)))
        parts.append(_rect(lo, y, hi - lo, 8, "none", "var(--ea-ink-2)", "2 1.5", rx=1))
    parts.append(_t(_drop_x(0.16) + 6, y + 7, _shown_number(mine, lang), 8, 700, color))
    return parts


def drop_svg(mine: list, want: list, lang: str) -> tuple:
    """For each made-up endoscopist, a row of squares before and after, and the learner's drop as a bar, the course's
    dashed where it differs; then the drop of all four together; True when anything differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    off = _differs(mine, want)
    color = loss if off else pred
    parts = [_rect(8, 4, 6, 6, ink2, "none", rx=1), _t(17, 10, words_["found"], 7, 600, ink2),
             _rect(96, 4, 6, 6, "none", ink3, rx=1), _t(105, 10, words_["none_found"], 7, 600, ink2),
             _t(_DROP_ZERO, 26, words_["drop_head"], 7, 700, ink2, "middle")]
    for k, (b, a) in enumerate(ENDO):
        y = 34.0 + k * 25.0
        parts.append(_t(8, y + 10, words_["names"][k], 7.5, 700, ink2))
        for row, (kind, cases) in enumerate((("before", b), ("after", a))):
            yy = y + row * 8
            for j, v in enumerate(cases):
                x = 22.0 + j * 6.4
                parts.append(_rect(x, yy, 4.6, 4.6, ink2 if v == 1 else "none", "none" if v == 1 else ink3, rx=0))
            if k == 0:
                parts.append(_t(22.0 + len(cases) * 6.4 + 3, yy + 5, words_[kind], 6.5, 600, ink2))
        parts += _drop_bar(y + 3, mine[k], want[k], color, lang)
    y = 34.0 + 4 * 25.0
    parts += [_t(8, y + 7, words_["all"], 7.5, 700, ink2), _t(60, y + 7, words_["all_note"], 7, 600, ink2)]
    parts += _drop_bar(y, mine[4], want[4], color, lang)
    parts.append(_line(_DROP_ZERO, 30, _DROP_ZERO, y + 12, ink3, 0.8))
    labels = words_["names"] + [words_["all"]]
    values = "; ".join(f"{label}: {_shown_number(v, lang)}" for label, v in zip(labels, mine))
    return _svg(y + 18, words_["alt_drop"].format(values=values), parts), off


def _month_x(m: float) -> float:
    return 40.0 + 8.0 * m


def _skill_y(v: float) -> float:
    return 126.0 - 100.0 * min(max(v, -0.08), 1.1)


def skill_svg(mine: list, want: list, lang: str) -> tuple:
    """The learner's skill month by month under the three plans, the course's dashed where it differs, the floor as a
    line; True when anything differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    off = any(_differs(m, w_) for m, w_ in zip(mine, want))
    color = loss if off else pred
    start, floor = MODEL[0], MODEL[1]
    parts = [_line(_month_x(0), _skill_y(1), _month_x(0), _skill_y(0), ink3),
             _line(_month_x(0), _skill_y(0), _month_x(MONTHS), _skill_y(0), ink3),
             _t(8, 14, words_["skill_axis"], 7, 700, ink2)]
    for v in (0, 0.5, 1):
        parts.append(_t(_month_x(0) - 4, _skill_y(v) + 3, _num(v, lang), 7, 600, ink2, "end"))
    for m in (0, 12, 24):
        parts.append(_t(_month_x(m), _skill_y(0) + 12, str(m), 7, 600, ink2, "middle"))
    parts += [_t(_month_x(MONTHS / 2), _skill_y(0) + 22, words_["month"], 7, 700, ink2, "middle"),
              _line(_month_x(0), _skill_y(floor), _month_x(MONTHS), _skill_y(floor), ink3, 0.8),
              _t(_month_x(0) + 4, _skill_y(floor) + 9, words_["floor"], 6.5, 600, ink2)]
    for line_, course, label in zip(mine, want, words_["plans"]):
        points = [(_month_x(0), _skill_y(start))] + [(_month_x(m + 1), _skill_y(v)) for m, v in enumerate(line_)]
        parts.append(_path(points, color))
        for m, (v, w_) in enumerate(zip(line_, course)):
            if abs(v - w_) > 1e-6:
                parts.append(_circle(_month_x(m + 1), _skill_y(w_), 2.6, "none", ink2, "2 1.5", 0.8))
        parts += [_circle(_month_x(MONTHS), _skill_y(line_[-1]), 2.0, color),
                  _t(_month_x(MONTHS) + 6, _skill_y(line_[-1]) + 3, label, 7, 600, color)]
    parts.append(_circle(_month_x(0), _skill_y(start), 2.0, ink2))
    values = "; ".join(f"{label}: {_shown_number(v[-1], lang, 2)}" for label, v in zip(words_["plans"], mine))
    return _svg(156, words_["alt_skill"].format(values=values), parts), off


def drop_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["drop"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [_checked(fn)(list(b), list(a)) for b, a in ENDO + [ENDO_ALL]])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [float(drop(b, a)) for b, a in ENDO + [ENDO_ALL]]
    svg, off = drop_svg(got, want, lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, drop))
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def skill_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["skill"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [_checked_list(fn)(p, *MODEL) for p in SCHEDULES])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [[float(v) for v in skill(p, *MODEL)] for p in SCHEDULES]
    svg, off = skill_svg(got, want, lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, skill))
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


# exercise 1: drop
def _dg(fill: str) -> str:
    return (_IMPORT + "def drop(before, after):\n    b = np.array(before)\n    a = np.array(after)\n"
            + f"    return {fill}\n")


_D_START = _dg("...")
_D = _dg("b.mean() - a.mean()")
_D_FLIP = _dg("a.mean() - b.mean()")
_D_RELATIVE = _dg("1 - a.mean() / b.mean()")
_D_COUNTS = _dg("b.sum() - a.sum()")
_D_RATIO = _dg("a.mean() / b.mean()")
_D_SAME_N = _dg("(b.sum() - a.sum()) / len(b)")


# exercise 2: skill
def _kg(fill: str) -> str:
    return ("def skill(practice, start, floor, forget, learn):\n    s = start\n    levels = []\n"
            "    for p in practice:\n        if p == 1:\n            s = s + learn * (1 - s)\n        else:\n"
            + f"            s = {fill}\n" + "        levels.append(s)\n    return levels\n")


_K_START = _kg("...")
_K = _kg("floor + (s - floor) * (1 - forget)")
_K_MINUS = _kg("s - forget")
_K_KEPT = _kg("floor + (s - floor) * forget")
_K_FLOOR = _kg("floor")
_K_START_AGAIN = _kg("start * (1 - forget)")
_K_ZERO = _kg("s * (1 - forget)")

_D_VISIBLE = [([1, 0, 1, 0], [1, 0, 0, 0]), ([1, 1, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 0, 0]),
              ([0, 1, 0, 0], [1, 1, 0, 0])]
_K_VISIBLE = [([0, 0, 1], 1.0, 0.0, 0.5, 0.5), ([0, 1, 0, 1], 1.0, 0.0, 0.25, 0.5), ([1, 0, 0], 0.5, 0.0, 0.5, 0.5)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "drop": FunctionBox(
        name="drop",
        function="drop",
        start=_D_START,
        solution=_D,
        visible=_D_VISIBLE,
        hidden=[([1, 1, 0, 0], [1, 0]), ([1, 0, 0, 0, 1], [0, 0, 1]), ([0, 0, 1, 1, 1, 0], [1, 1, 0, 1]),
                ([1] * BEFORE[0] + [0] * (BEFORE[1] - BEFORE[0]), [1] * AFTER[0] + [0] * (AFTER[1] - AFTER[0])),
                (list(ENDO_ALL[0]), list(ENDO_ALL[1]))],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=drop_picture,
        mistakes=[
            Mistake("flip", wrong=_D_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you take the rate before away from the "
                       "rate after, so a drop comes out below 0. Which rate comes first?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je trekt het eerste percentage af van het "
                       "tweede percentage, en zo komt een daling onder 0 uit. Welk percentage komt eerst?"),
            Mistake("relative", wrong=_D_RELATIVE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is the drop as a share of the rate "
                       "before. The question asks how far the rate itself went down: what is the difference between "
                       "the two rates?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: dat is de daling als deel van het "
                       "eerste percentage. De vraag is hoe ver het percentage zelf omlaag ging: wat is het "
                       "verschil tussen de twee percentages?"),
            Mistake("counts", wrong=_D_COUNTS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is how many finds fewer there "
                       "were, and that changes with the number of colonoscopies too. Which share of the colonoscopies "
                       "had a find?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zo veel vondsten minder waren er, en dat "
                       "hangt ook af van het aantal coloscopieën. Welk deel van de coloscopieën had een vondst?"),
            Mistake("ratio", wrong=_D_RATIO,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is the rate after as a multiple of "
                       "the rate before. How much lower is the rate after, as a difference?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: dat is het tweede percentage als veelvoud van "
                       "het eerste. Hoeveel lager is het tweede percentage, als verschil?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with how much the detection rate dropped: the share of colonoscopies "
                            "with a find before, minus the share after.",
                      "nl": "Vervang de `...` door hoeveel het percentage met een vondst daalde: het deel van de "
                            "coloscopieën met een vondst voor de komst van de AI, min het deel erna."},
            "arguments": _args_text("before, after", {"en": "two lists of 0s and 1s",
                                                       "nl": "twee lijsten met nullen en enen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Do you take the share of "
                            "colonoscopies with a find after away from the share before?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Trek je het deel van de coloscopieën "
                            "met een vondst na de komst van de AI af van het deel voor de komst van de AI?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, there are fewer colonoscopies after than before. Does each period "
                             "get divided by its own number of colonoscopies?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier zijn er na de komst van de AI minder coloscopieën dan eerst. Deel je elke "
                             "periode door het eigen aantal coloscopieën?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which endoscopist found fewer adenomas after, "
                              "at the same rate?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke endoscopist vond erna minder "
                              "adenomen, bij hetzelfde percentage?"},
        },
    ),
    "skill": FunctionBox(
        name="skill",
        function="skill",
        start=_K_START,
        solution=_K,
        visible=_K_VISIBLE,
        hidden=[([0], 1.0, 0.5, 0.5, 0.5), ([0, 0, 0], 0.75, 0.25, 0.5, 0.5), ([1, 0, 1, 0], 0.5, 0.5, 0.25, 0.25)]
        + [(list(p), *MODEL) for p in SCHEDULES],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=skill_picture,
        mistakes=[
            Mistake("minus", wrong=_K_MINUS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you take `forget` itself off the skill, "
                       "the same amount every month, so the skill can sink below `floor`. Which share of the distance "
                       "to `floor` should go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je haalt `forget` zelf van de vaardigheid "
                       "af, elke maand evenveel, en zo kan de vaardigheid onder `floor` zakken. Welk deel van de "
                       "afstand tot `floor` moet weg?"),
            Mistake("kept", wrong=_K_KEPT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you keep the share `forget` of the "
                       "distance above `floor`, and that is the share that should go. Which share is left?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je houdt het deel `forget` van de afstand "
                       "boven `floor` over, en juist dat deel moet weg. Welk deel blijft over?"),
            Mistake("floor", wrong=_K_FLOOR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the skill drops all the way to `floor` "
                       "in one month. How much of the distance to `floor` goes in a single month?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: de vaardigheid zakt in één maand helemaal "
                       "naar `floor`. Hoeveel van de afstand tot `floor` gaat er in één maand af?"),
            Mistake("start", wrong=_K_START_AGAIN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you start from `start` every month, so "
                       "the months before do not count. Which name holds the skill after the month before?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je begint elke maand opnieuw bij `start`, "
                       "en zo tellen de eerdere maanden niet mee. Welke naam bevat de vaardigheid na de vorige maand?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the skill after a month with the system: `s` slides a share "
                            "`forget` of the way down to `floor`.",
                      "nl": "Vervang de `...` door de vaardigheid na een maand met het systeem: `s` zakt een deel "
                            "`forget` van de afstand omlaag naar `floor`."},
            "arguments": _args_text("practice, start, floor, forget, learn",
                                    {"en": "a list of months and four numbers", "nl": "een lijst met maanden en vier "
                                                                                      "getallen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does `s` move a share `forget` of "
                            "the way from where it is down to `floor`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Schuift `s` een deel `forget` van de "
                            "afstand op, van waar `s` staat omlaag naar `floor`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, `floor` is above 0. Does your skill slide down to `floor`, or to 0?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier ligt `floor` boven 0. Zakt je vaardigheid naar `floor`, of "
                             "naar 0?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how high does the skill stay with one month by "
                              "hand in four?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe hoog blijft de vaardigheid met één "
                              "maand op de vier met de hand?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["drop", "skill", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("drop", _D_START, "empty", None),
    ("drop", "", "empty", None),
    ("drop", _D, "correct", None),
    ("drop", _dg("np.mean(b) - np.mean(a)"), "correct", None),
    ("drop", _dg("b.sum() / len(b) - a.sum() / len(a)"), "correct", None),
    ("drop", _dg("-(a.mean() - b.mean())"), "correct", None),
    ("drop", _D_FLIP, "wrong", "flip"),
    ("drop", _dg("np.mean(a) - np.mean(b)"), "wrong", "flip"),
    ("drop", _D_RELATIVE, "wrong", "relative"),
    ("drop", _dg("(b.mean() - a.mean()) / b.mean()"), "wrong", "relative"),
    ("drop", _D_COUNTS, "wrong", "counts"),
    ("drop", _dg("sum(before) - sum(after)"), "wrong", "counts"),
    ("drop", _D_RATIO, "wrong", "ratio"),
    ("drop", _D_SAME_N, "almost", None),
    ("drop", _dg("(b - a).mean()"), "error", None),
    ("drop", _dg("0"), "wrong", None),
    ("drop", _dg("b.mean() - a.mean())"), "error", None),
    ("drop", _D.replace("def drop(before, after):", "def drop(before):"), "error", "arguments"),
    ("drop", _D.replace("    return ", "    if len(before) == -1:\n        return "), "wrong", "unreached"),
    ("drop", _D.replace("return", "answer ="), "wrong", "no-return"),
    ("drop", _D.replace("    return ", "    print(b.mean())\n    answer = "), "wrong", "prints"),
    ("drop", _D.replace("    a = np.array(after)\n", "    a = np.array(after)\n    more = ...\n"), "wrong",
     "dots-left"),
    ("drop", "x = 1\n", "wrong", "no-function"),
    ("skill", _K_START, "empty", None),
    ("skill", "", "empty", None),
    ("skill", _K, "correct", None),
    ("skill", _kg("s + forget * (floor - s)"), "correct", None),
    ("skill", _kg("s - forget * (s - floor)"), "correct", None),
    ("skill", _kg("(1 - forget) * (s - floor) + floor"), "correct", None),
    ("skill", _K_MINUS, "wrong", "minus"),
    ("skill", _K_KEPT, "wrong", "kept"),
    ("skill", _kg("floor + forget * (s - floor)"), "wrong", "kept"),
    ("skill", _K_FLOOR, "wrong", "floor"),
    ("skill", _K_START_AGAIN, "wrong", "start"),
    ("skill", _kg("start - forget * start"), "wrong", "start"),
    ("skill", _K_ZERO, "almost", None),
    ("skill", _kg("s - forget * s"), "almost", None),
    ("skill", _kg("0"), "wrong", None),
    ("skill", _kg("floor + (s - floor) * (1 - forget))"), "error", None),
    ("skill", _K.replace("def skill(practice, start, floor, forget, learn):",
                         "def skill(practice, start, floor, forget):"), "error", "arguments"),
    ("skill", _K.replace("    return levels", "    if len(practice) == -1:\n        return levels"), "wrong",
     "unreached"),
    ("skill", _K.replace("    return levels", "    answer = levels"), "wrong", "no-return"),
    ("skill", _K.replace("    return levels", "    print(levels)\n    answer = levels"), "wrong", "prints"),
    ("skill", _K.replace("    levels = []\n", "    levels = []\n    more = ...\n"), "wrong", "dots-left"),
    ("skill", "x = 1\n", "wrong", "no-function"),
]
