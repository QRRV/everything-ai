# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-mixed-initiative: expected gives the expected value of one option of a helper, from the
chance that the person wants help and the value of the option when the person does and does not want it, and mode
gives what the helper does, act, ask or nothing, from that chance and the two thresholds that the person sets.

Sources, read for this lesson:
- E. Horvitz, "Principles of Mixed-Initiative User Interfaces", Proceedings of CHI '99, ACM (1999) 159-166, DOI
  10.1145/302979.303030, read in the copy at erichorvitz.com: the paper looks at ways "where we assume that
  intelligent services and users may often collaborate efficiently to achieve the user's goals"; among the
  "Critical factors for the effective integration of automated services with direct manipulation interfaces" are
  "Considering uncertainty about a user's goals.", "Considering the status of a user's attention in the timing of
  services.", "Inferring ideal action in light of costs, benefits, and uncertainties.", "Employing dialog to resolve
  key uncertainties.", "Allowing efficient direct invocation and termination." and "Continuing to learn by
  observing."; the system LookOut, on top of Microsoft Outlook, "attempts to assist users with reviewing their
  calendar and with composing appointments", and "assigns probabilities of user intention by employing an SVM text
  classification", trained on "approximately 1000 messages"; "Depending on the inferred probability—and on an
  assessment of the expected costs and benefits of action", it does nothing, asks or acts; "At this threshold
  probability, referred to as p*, the expected value of action and inaction are equal."; values on "a zero to one
  scale"; a dialog with a user who does not have the goal is "typically" worth more than an action the user does not
  want; "Automated activity occurring before a user is ready or open for the service can be distracting." The paper
  gives no numbers for the thresholds.
- P. Scerri, D. V. Pynadath and M. Tambe, "Towards Adjustable Autonomy for the Real World", Journal of Artificial
  Intelligence Research 17 (2002) 171-228, DOI 10.1613/jair.1037, read in its copy on arXiv (1106.4573): "With AA, an
  entity need not make all decisions autonomously."; "a user may fail to respond."; "Currently, Friday can perform
  several tasks for its user.", such as moving a meeting when its user runs late and ordering meals, in use "for over
  six months"; one Friday "delayed a meeting almost 50 times, each time by 5 minutes."; another "incorrectly
  cancelled a meeting with the division director".

The quick checks lean on the lessons hai-in-the-loop (out of the loop when a decision leaves no time to stop it) and
prob-expectation (an expected value). The values from 0 to 1 of the three options, the thresholds of the three persons
and the 20 emails are made up; Horvitz gives none. Learner text in the pictures goes through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-mixed-initiative"
LANGS = ("en", "nl")
# ======== the course's own functions and the made-up data ================================================================

def expected(p, wanted, unwanted):
    """The expected value of one option of a helper, when the person wants help with chance `p`, and the option is
    worth `wanted` when the person wants help and `unwanted` when not."""
    return p * wanted + (1 - p) * unwanted


def mode(p, ask_from, act_from):
    """What a helper does, given the chance `p` that the person wants help: it acts from the threshold `act_from` on,
    asks from the threshold `ask_from` on, and otherwise does nothing; the person sets both thresholds."""
    if p >= act_from:
        return "act"
    if p >= ask_from:
        return "ask"
    return "nothing"


# The three options of a made-up helper that reads an email and can add an appointment to the calendar, each with its
# value from 0 to 1 when the person wants the appointment and when not.
OPTIONS = {"nothing": (0.4, 1.0), "ask": (0.8, 0.6), "act": (1.0, 0.0)}
GRID = [k / 100 for k in range(101)]   # the chances p that the pictures try

# Three made-up persons, each with the thresholds ask_from and act_from of the helper.
PERSONS = [("careful", 0.4, 0.95), ("course", 0.5, 0.75), ("bold", 0.3, 0.6)]

# The chances that the person wants an appointment, for 20 made-up emails of one day.
EMAILS = [0.02, 0.05, 0.08, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.45,
          0.5, 0.55, 0.6, 0.65, 0.7, 0.8, 0.85, 0.9, 0.95, 0.98]


def tipping(a: str, b: str) -> float:
    """The chance p at which the options a and b have the same expected value."""
    (aw, au), (bw, bu) = OPTIONS[a], OPTIONS[b]
    return (bu - au) / ((aw - au) - (bw - bu))


def best(p: float) -> str:
    """The option with the highest expected value at p; on a tie, the option that does more."""
    top, found = "nothing", -1.0
    for key, (w, u) in OPTIONS.items():
        v = expected(p, w, u)
        if v >= found - 1e-9:
            top, found = key, v
    return top


def numbers() -> dict:
    """The numbers the text uses."""
    return {
        "at_06": {k: round(expected(0.6, w, u), 4) for k, (w, u) in OPTIONS.items()},
        "ask_from": round(tipping("nothing", "ask"), 4),
        "act_from": round(tipping("ask", "act"), 4),
        "act_alone": round(tipping("nothing", "act"), 4),
        "counts": {key: {m: [mode(p, a, b) for p in EMAILS].count(m) for m in ("act", "ask", "nothing")}
                   for key, a, b in PERSONS},
        "value": {key: round(sum(expected(p, *OPTIONS[mode(p, a, b)]) for p in EMAILS) / len(EMAILS), 3)
                  for key, a, b in PERSONS},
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
        "title": "act, ask or do nothing",
        "caption": "after Horvitz (1999), with the thresholds of this lesson",
        "email": "an email:",
        "quote": "“Meet on Tuesday at 3?”",
        "helper": "the helper estimates p,",
        "chance": "the chance that you want an appointment",
        "axis": "p, from 0 to 1",
        "nothing": "do nothing",
        "ask": "ask",
        "act": "act",
        "quiet": "stays quiet",
        "asks": "asks first",
        "acts": "adds it itself",
        "move": "the person can move both thresholds",
        "alt": "A helper reads an email that asks to meet on Tuesday at 3, and estimates p, the chance that you want an "
               "appointment. Along p from 0 to 1, after Horvitz (1999): below 0.5 the helper does nothing and stays "
               "quiet, from 0.5 to 0.75 it asks first, and from 0.75 it adds the appointment itself. The person can "
               "move both thresholds.",
    },
    "nl": {
        "title": "handelen, vragen of niets doen",
        "caption": "naar Horvitz (1999), met de drempels van deze les",
        "email": "een e-mail:",
        "quote": "“Dinsdag om 3 uur afspreken?”",
        "helper": "de assistent schat p,",
        "chance": "de kans dat je een afspraak wilt",
        "axis": "p, van 0 tot 1",
        "nothing": "niets doen",
        "ask": "vragen",
        "act": "handelen",
        "quiet": "blijft stil",
        "asks": "vraagt eerst",
        "acts": "zet de afspraak zelf",
        "move": "de mens kan beide drempels verschuiven",
        "alt": "Een assistent leest een e-mail met de vraag om dinsdag om 3 uur af te spreken, en schat p, de kans dat "
               "je een afspraak wilt. Langs p van 0 tot 1, naar Horvitz (1999): onder 0,5 doet de assistent niets en "
               "blijft de assistent stil, van 0,5 tot 0,75 vraagt de assistent eerst, en vanaf 0,75 zet de assistent "
               "de afspraak zelf in de agenda. De mens kan beide drempels verschuiven.",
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
    size = 4.0 + width
    bx, by = x2 - ux * size, y2 - uy * size
    px, py = -uy * size * 0.5, ux * size * 0.5
    return [_line(x1, y1, bx + ux * 0.5, by + uy * 0.5, color, width),
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
            f'style="fill:{color};stroke:none"/>']


_IDEA_X0, _IDEA_X1 = 14.0, 316.0   # where p = 0 and p = 1 lie in the picture of the idea


def _idea_x(p: float) -> float:
    return _IDEA_X0 + (_IDEA_X1 - _IDEA_X0) * p


def idea_picture(lang: str) -> str:
    """In ink, after Horvitz (1999): a helper reads an email and estimates p, the chance that the person wants an
    appointment; along p, it does nothing below the first threshold, asks between the two, and acts above the second;
    the person can move both."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3, page, inset = ("var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-page)",
                                    "var(--ea-inset)")
    low, high = tipping("nothing", "ask"), tipping("ask", "act")
    parts = [_t(8, 14, w["title"], 8.5, 700, ink), _t(8, 25, w["caption"], 6.5, 600, ink2)]
    # the email and the helper
    parts += [_rect(14, 36, 122, 28, page, ink, rx=3), _t(20, 46, w["email"], 6.3, 600, ink2),
              _t(20, 57, w["quote"], 7, 700, ink)]
    parts += _arrow(138, 50, 172, 50, ink, 1.1)
    parts += [_rect(174, 36, 142, 28, inset, ink, rx=3), _t(180, 46, w["helper"], 6.5, 700, ink),
              _t(180, 57, w["chance"], 6, 600, ink2)]
    # the three zones along p
    y = 86.0
    parts.append(_t(_IDEA_X0, y - 6, w["axis"], 6.5, 700, ink2))
    zones = [("nothing", 0.0, low, page, ink), ("ask", low, high, inset, ink), ("act", high, 1.0, ink, page)]
    for key, a, b, fill, text_color in zones:
        parts += [_rect(_idea_x(a), y, _idea_x(b) - _idea_x(a), 20, fill, ink, rx=0),
                  _t((_idea_x(a) + _idea_x(b)) / 2, y + 13, w[key], 7, 700, text_color, "middle")]
    for p in (0.0, low, high, 1.0):
        parts += [_line(_idea_x(p), y + 20, _idea_x(p), y + 24, ink, 1.0),
                  _t(_idea_x(p), y + 32, _num(p, lang), 6.5, 700, ink, "middle")]
    for key, a, b in (("quiet", 0.0, low), ("asks", low, high), ("acts", high, 1.0)):
        parts.append(_t((_idea_x(a) + _idea_x(b)) / 2, y + 45, w[key], 6.5, 600, ink2, "middle"))
    # the person can move both thresholds
    for p in (low, high):
        parts += _arrow(_idea_x(p) - 2, y + 58, _idea_x(p) - 16, y + 58, ink3, 1.0)
        parts += _arrow(_idea_x(p) + 2, y + 58, _idea_x(p) + 16, y + 58, ink3, 1.0)
    parts.append(_t((_idea_x(low) + _idea_x(high)) / 2, y + 72, w["move"], 6.5, 600, ink2, "middle"))
    return _svg(y + 82, w["alt"], parts)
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


# ======== the pictures of the learner's own expected and mode ============================================================

YOURS_TEXT = {
    "en": {
        "expected": {
            "title": "Your expected() for the three options of a helper",
            "intro": "A made-up helper reads an email, and can do nothing, ask, or add an appointment itself. Each "
                     "line is what your `expected` gives for one option, with its two values from The idea, for "
                     "each chance `p` from 0 to 1 that the person wants the appointment. The band below shows which "
                     "option your lines put on top.",
            "none": "As soon as your `expected` gives one number for each `p` from 0 to 1, the lines appear here.",
            "right": "Right: below p = 0.5, doing nothing is worth the most; from 0.5 to 0.75, asking; from 0.75 on, "
                     "acting. Where the helper is unsure, a question is worth more than a guess. Which line would "
                     "move up if an appointment you did not want bothered you less?",
            "off": "Your lines differ from the dashed lines of the course. Does your `expected` weigh `wanted` with "
                   "`p`, the chance that the person wants help, and `unwanted` with `1 - p`, and add the two?",
            "odd": "Your lines leave the range from 0 to 1, at the top or the bottom of the chart. Each value runs "
                   "from 0 to 1, so an average of the two does as well: what does your `expected` do with "
                   "`unwanted`?",
            "elsewhere": "For these options, your `expected` gives the same as the course. The check tries other "
                         "cases too: what does the check say there?",
        },
        "mode": {
            "title": "Your mode() for three persons and 20 emails",
            "intro": "Three made-up persons each set the two thresholds of the helper. Each band shows what your "
                     "`mode` makes the helper do for each `p` from 0 to 1. The dots above it are 20 made-up emails of "
                     "one day, and the counts say how often the helper acts and asks for them.",
            "none": "As soon as your `mode` gives a text for each `p` from 0 to 1, the bands appear here.",
            "right": "Right: out of 20 emails, the careful person gets 9 questions and 2 actions, the thresholds of "
                     "the course give 5 questions and 5 actions, and the bold person gets 5 questions and 8 actions. "
                     "With the values of the course, its own thresholds give the most on average; a person who minds "
                     "an unwanted appointment more has other values, and so other thresholds. Which would you set for "
                     "your own calendar?",
            "off": "Your bands differ from the dashed bands of the course. Does your `mode` give \"act\" when `p` "
                   "is at least `act_from`, the threshold of this person, a `p` of exactly `act_from` included?",
            "odd": "Your `mode` gives something other than \"act\", \"ask\" or \"nothing\" for some values of `p`. "
                   "Which three texts may it give?",
            "elsewhere": "For these persons, your `mode` gives the same as the course. The check tries other cases "
                         "too: what does the check say there?",
        },
        "options": {"nothing": "do nothing", "ask": "ask", "act": "act"},
        "value": "expected value",
        "axis": "p, the chance that the person wants help",
        "yours": {"expected": "your expected()", "mode": "your mode()"},
        "course": "course",
        "persons": {"careful": "careful person", "course": "the course", "bold": "bold person"},
        "row": "{name}: asks from {ask}, acts from {act}",
        "counts": "acts {act} · asks {ask} · nothing {nothing}",
        "alt_expected": "your expected gives at p = 0.6: {nothing} for doing nothing, {ask} for asking and {act} for "
                        "acting",
        "alt_mode": "your mode gives for 20 emails: {rows}",
    },
    "nl": {
        "expected": {
            "title": "Je expected() voor de drie keuzes van een assistent",
            "intro": "Een verzonnen assistent leest een e-mail, en kan niets doen, vragen, of zelf een afspraak "
                     "zetten. Elke lijn is wat je `expected` geeft voor één keuze, met de twee waarden uit Het idee, "
                     "voor elke kans `p` van 0 tot 1 dat de mens de afspraak wil. De band eronder laat zien welke "
                     "keuze je lijnen bovenaan zetten.",
            "none": "Zodra je `expected` voor elke `p` van 0 tot 1 één getal geeft, verschijnen de lijnen hier.",
            "right": "Goed: onder p = 0,5 is niets doen het meest waard; van 0,5 tot 0,75 vragen; vanaf 0,75 "
                     "handelen. Bij twijfel is een vraag meer waard dan een gok. Welke lijn zou omhoog gaan als een "
                     "ongewenste afspraak je minder stoorde?",
            "off": "Je lijnen wijken af van de gestippelde lijnen van de course. Weegt je `expected` `wanted` met "
                   "`p`, de kans dat de mens hulp wil, en `unwanted` met `1 - p`, en telt je `expected` de twee op?",
            "odd": "Je lijnen komen buiten het bereik van 0 tot 1, boven of onder in de grafiek. Elke waarde loopt "
                   "van 0 tot 1, en een gemiddelde van de twee dus ook: wat doet je `expected` met `unwanted`?",
            "elsewhere": "Voor deze keuzes geeft je `expected` hetzelfde als de course. De check probeert ook andere "
                         "gevallen: wat zegt de check daar?",
        },
        "mode": {
            "title": "Je mode() voor drie mensen en 20 e-mails",
            "intro": "Drie verzonnen mensen stellen elk de twee drempels van de assistent in. Elke band laat zien "
                     "wat je `mode` de assistent laat doen bij elke `p` van 0 tot 1. De stippen erboven zijn 20 "
                     "verzonnen e-mails van één dag, en de tellingen zeggen hoe vaak de assistent bij deze e-mails "
                     "handelt en vraagt.",
            "none": "Zodra je `mode` voor elke `p` van 0 tot 1 een tekst geeft, verschijnen de banden hier.",
            "right": "Goed: van de 20 e-mails krijgt de voorzichtige mens 9 vragen en 2 handelingen, de drempels "
                     "van de course geven 5 vragen en 5 handelingen, en de gedurfde mens krijgt 5 vragen en 8 "
                     "handelingen. Met de waarden van de course leveren de eigen drempels van de course gemiddeld "
                     "het meest op; een mens met meer last van een ongewenste afspraak heeft andere waarden, en "
                     "dus andere drempels. Welke drempels zou jij kiezen voor je eigen agenda?",
            "off": "Je banden wijken af van de gestippelde banden van de course. Geeft je `mode` \"act\" als `p` "
                   "minstens `act_from` is, de drempel van deze mens, een `p` van precies `act_from` meegeteld?",
            "odd": "Je `mode` geeft bij sommige waarden van `p` iets anders dan \"act\", \"ask\" of \"nothing\". "
                   "Welke drie teksten mag je `mode` geven?",
            "elsewhere": "Voor deze mensen geeft je `mode` hetzelfde als de course. De check probeert ook andere "
                         "gevallen: wat zegt de check daar?",
        },
        "options": {"nothing": "niets doen", "ask": "vragen", "act": "handelen"},
        "value": "verwachtingswaarde",
        "axis": "p, de kans dat de mens hulp wil",
        "yours": {"expected": "je expected()", "mode": "je mode()"},
        "course": "course",
        "persons": {"careful": "voorzichtige mens", "course": "de course", "bold": "gedurfde mens"},
        "row": "{name}: vraagt vanaf {ask}, handelt vanaf {act}",
        "counts": "handelt {act} · vraagt {ask} · niets {nothing}",
        "alt_expected": "je expected geeft bij p = 0,6: {nothing} voor niets doen, {ask} voor vragen en {act} voor "
                        "handelen",
        "alt_mode": "je mode geeft voor 20 e-mails: {rows}",
    },
}


def _number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))


def _expected_values(fn):
    """fn(p, wanted, unwanted) for each option and each p of GRID, stopping with an error when one is not a single
    finite number; a dict of lists of floats."""
    def run_():
        found = {}
        for key, (w, u) in OPTIONS.items():
            row = []
            for p in GRID:
                v = fn(p, w, u)
                if not _number(v):
                    raise ValueError("not one number")
                row.append(float(v))
            found[key] = row
        return found
    return run_


def _mode_values(fn):
    """fn(p, ask_from, act_from) for each person and each p of GRID and of EMAILS, stopping with an error when one is
    not a text; a dict of (the list over GRID, the list over EMAILS)."""
    def run_():
        found = {}
        for key, a, b in PERSONS:
            rows = []
            for ps in (GRID, EMAILS):
                row = []
                for p in ps:
                    v = fn(p, a, b)
                    if not isinstance(v, str):
                        raise ValueError("not a text")
                    row.append(v)
                rows.append(row)
            found[key] = tuple(rows)
        return found
    return run_


def _differs(a: list, b: list) -> bool:
    return any(abs(x - y) > 1e-6 * max(1.0, abs(y)) for x, y in zip(a, b))


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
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


def _runs(values: list) -> list:
    """The runs of equal values along GRID: (value, first index, last index)."""
    found = []
    for k, v in enumerate(values):
        if found and found[-1][0] == v:
            found[-1][2] = k
        else:
            found.append([v, k, k])
    return [tuple(r) for r in found]


def _on_top(rows: dict) -> list:
    """For each p of GRID, the option whose value in rows is the highest; on a tie, the option that does more."""
    found = []
    for k in range(len(GRID)):
        top, high = "nothing", -math.inf
        for key in OPTIONS:
            if rows[key][k] >= high - 1e-9:
                top, high = key, rows[key][k]
        found.append(top)
    return found


_CH_X0, _CH_X1, _CH_TOP, _CH_BASE = 40.0, 272.0, 22.0, 142.0   # the chart of Exercise 1
_BAND_X0, _BAND_X1 = 40.0, 300.0                                  # the bands of Exercise 2


def _ch_x(p: float) -> float:
    return _CH_X0 + (_CH_X1 - _CH_X0) * p


def _ch_y(v: float) -> float:
    return _CH_BASE - (_CH_BASE - _CH_TOP) * v


def _band(x0: float, x1: float, y: float, h: float, keys: list, color: str, labels: dict, dash: str = "") -> list:
    """A band along GRID from x0 to x1: a box for each run of equal answers, filled by how much the helper does."""
    parts = []
    step = (x1 - x0) / (len(GRID) - 1)
    for key, a, b in _runs(keys):
        left = x0 if a == 0 else x0 + step * (a - 0.5)
        right = x1 if b == len(GRID) - 1 else x0 + step * (b + 0.5)
        if dash:
            parts.append(_rect(left, y, right - left, h, "none", "var(--ea-ink-2)", dash, rx=0))
            continue
        known = key in ("nothing", "ask", "act")
        fill = {"act": color, "ask": "var(--ea-inset)"}.get(key, "var(--ea-page)") if known else "var(--ea-page)"
        parts.append(_rect(left, y, right - left, h, fill, color, rx=0))
        label = labels.get(key, key if known else key[:6] + ("…" if len(key) > 6 else ""))
        if len(label) * h * 0.33 < right - left - 4:
            ink = "var(--ea-page)" if key == "act" else color
            parts.append(_t((left + right) / 2, y + h * 0.72, label, h * 0.58, 700, ink, "middle",
                            "" if key in labels else _MONO))
    return parts


def expected_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["expected"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(_expected_values(fn))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {key: [expected(p, wv, uv) for p in GRID] for key, (wv, uv) in OPTIONS.items()}
    off = any(_differs(got[key], want[key]) for key in OPTIONS)
    odd = any(v < -1e-9 or v > 1 + 1e-9 for row in got.values() for v in row)
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    color = loss if off else pred
    parts = [_t(_CH_X0, _CH_TOP - 10, words_["value"], 6.5, 700, ink2),
             _line(_CH_X0, _CH_BASE, _CH_X1, _CH_BASE, ink3, 0.6), _line(_CH_X0, _CH_TOP, _CH_X1, _CH_TOP, ink3, 0.4),
             _t(_CH_X0 - 3, _CH_TOP + 2.5, "1", 6.3, 600, ink2, "end"),
             _t(_CH_X0 - 3, _CH_BASE + 2.5, "0", 6.3, 600, ink2, "end")]
    if off:
        for key in OPTIONS:
            parts.append(_path([(_ch_x(p), _ch_y(v)) for p, v in zip(GRID, want[key])], ink2, "2 1.5"))
    ends = []
    for key in OPTIONS:
        line_ = [(_ch_x(p), _clamp(_ch_y(v), _CH_TOP - 4, _CH_BASE + 4)) for p, v in zip(GRID, got[key])]
        parts.append(_path(line_, color))
        ends.append([line_[-1][1], key])
    # the names of the options at the right end of the lines, pushed apart where they would overlap
    ends.sort()
    for k in range(1, len(ends)):
        ends[k][0] = max(ends[k][0], ends[k - 1][0] + 9)
    for y_, key in ends:
        parts.append(_t(_CH_X1 + 4, y_ + 2.5, words_["options"][key], 6.5, 700, color))
    if off:
        parts.append(_t(_ch_x(0.2), _ch_y(want["act"][20]) + 10, words_["course"], 6.3, 600, ink2, "middle"))
    # the band of the option on top, with the chances where it changes
    band_y = _CH_BASE + 8
    keys = _on_top(got)
    parts += _band(_CH_X0, _CH_X1, band_y, 13, keys, color, words_["options"])
    for key, a, b in _runs(keys)[1:]:
        parts.append(_t(_ch_x(GRID[a]), band_y + 23, _num(GRID[a], lang), 6.3, 700, color, "middle"))
    for p in (0.0, 1.0):
        parts.append(_t(_ch_x(p), band_y + 23, _num(p, lang), 6.3, 600, ink2, "middle"))
    parts.append(_t((_CH_X0 + _CH_X1) / 2, band_y + 35, words_["axis"], 6.5, 600, ink2, "middle"))
    parts.append(_t(_CH_X1, _CH_TOP - 10, words_["yours"]["expected"], 6.3, 700, color, "end"))
    at = GRID.index(0.6)
    alt = words_["alt_expected"].format(**{key: _short(got[key][at], lang) for key in OPTIONS})
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, expected) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(band_y + 44, alt, parts) + note, alt=w["title"])


def _band_x(p: float) -> float:
    return _BAND_X0 + (_BAND_X1 - _BAND_X0) * p


def mode_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["mode"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(_mode_values(fn))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {key: [mode(p, a, b) for p in GRID] for key, a, b in PERSONS}
    known = all(v in ("act", "ask", "nothing") for rows in got.values() for row in rows for v in row)
    off = any(got[key][0] != want[key] for key, *_ in PERSONS)
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    color = loss if off else pred
    parts, rows = [], []
    y = 12.0
    for key, a, b in PERSONS:
        grid_, emails = got[key]
        bad = grid_ != want[key]
        parts.append(_t(8, y, words_["row"].format(name=words_["persons"][key], ask=_num(a, lang),
                                                   act=_num(b, lang)), 6.5, 700, ink2))
        parts += [_circle(_band_x(p), y + 8, 1.6, ink) for p in EMAILS]
        parts += _band(_BAND_X0, _BAND_X1, y + 12, 12, grid_, loss if bad else pred, {})
        if bad:
            parts += _band(_BAND_X0, _BAND_X1, y + 27, 6, want[key], ink2, {}, "2 1.5")
            parts.append(_t(_BAND_X1 + 4, y + 32, words_["course"], 6.3, 600, ink2))
        counts = {m: emails.count(m) for m in ("act", "ask", "nothing")}
        below = y + (44 if bad else 35)
        parts.append(_t(_BAND_X1, below, words_["counts"].format(**counts), 6.5, 600, loss if bad else ink2, "end"))
        rows.append(f"{words_['persons'][key]} " + words_["counts"].format(**counts))
        y = below + 12
    axis = y + 2
    parts.append(_line(_BAND_X0, axis, _BAND_X1, axis, ink3, 0.6))
    for p in (0, 0.25, 0.5, 0.75, 1):
        parts += [_line(_band_x(p), axis, _band_x(p), axis + 3, ink3, 0.6),
                  _t(_band_x(p), axis + 11, _num(p, lang), 6.3, 600, ink2, "middle")]
    parts.append(_t((_BAND_X0 + _BAND_X1) / 2, axis + 22, words_["axis"], 6.5, 600, ink2, "middle"))
    parts.append(_t(_BAND_X1, 12, words_["yours"]["mode"], 6.3, 700, color, "end"))
    alt = words_["alt_mode"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if not known else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, mode) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(axis + 30, alt, parts) + note, alt=w["title"])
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
    """A value in a check message: numbers as Python shows them, and anything else as Python writes it."""
    if _number(v) or isinstance(v, float):
        return _plain_number(v)
    return check._as_python(v)


# exercise 1: expected, the expected value of one option of the helper
def _ed(fill: str) -> str:
    return f"def expected(p, wanted, unwanted):\n    return {fill}\n"


_E_START = _ed("...")
_E = _ed("p * wanted + (1 - p) * unwanted")
_E_ONLY = _ed("p * wanted")
_E_MINUS = _ed("p * wanted - (1 - p) * unwanted")
_E_SUM = _ed("wanted + unwanted")
_E_BEST = _ed("max(wanted, unwanted)")
_E_AVERAGE = _ed("(wanted + unwanted) / 2")
_E_SWAP = _ed("(1 - p) * wanted + p * unwanted")


# exercise 2: mode, what the helper does with the thresholds of the person
def _md(fill: str) -> str:
    return (f"def mode(p, ask_from, act_from):\n    if {fill}:\n" + '        return "act"\n    if p >= ask_from:\n'
            '        return "ask"\n    return "nothing"\n')


_M_START = _md("...")
_M = _md("p >= act_from")
_M_ASK = _md("p >= ask_from")
_M_REVERSE = _md("p <= act_from")
_M_ABOVE = _md("p > act_from")
_M_FIXED = _md("p >= 0.75")

# In every visible case of expected, p is 0.5, so that the plain average of the two values, and the two chances the
# wrong way around, give the same; the hidden cases have other values of p. Every visible case of mode has the
# thresholds of the course, and none has a p of exactly act_from; the hidden cases have both.
_E_VISIBLE = [(0.5, 1.0, 0.0), (0.5, 0.8, 0.6), (0.5, 0.4, 1.0)]
_M_VISIBLE = [(0.9, 0.5, 0.75), (0.6, 0.5, 0.75), (0.3, 0.5, 0.75)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "expected": FunctionBox(
        name="expected",
        function="expected",
        start=_E_START,
        solution=_E,
        visible=_E_VISIBLE,
        hidden=[(0.9, 1.0, 0.0), (0.25, 0.4, 1.0), (0.6, 0.8, 0.6), (0.0, 0.8, 0.6), (1.0, 0.4, 1.0),
                (0.75, 0.8, 0.6), (0.3, 0.2, 0.9)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=expected_picture,
        mistakes=[
            Mistake("only-wanted", wrong=_E_ONLY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts only the case in "
                       "which the person wants help. What is the option worth when the person does not, and how "
                       "likely is that?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt alleen het geval waarin de "
                       "mens hulp wil. Wat is de keuze waard als de mens geen hulp wil, en hoe groot is de kans "
                       "daarop?"),
            Mistake("minus", wrong=_E_MINUS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function subtracts the second case. "
                       "`unwanted` is a value from 0 to 1 too, not a cost: what do you do with the values of an "
                       "expected value?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie trekt het tweede geval af. "
                       "`unwanted` is ook een waarde van 0 tot 1, geen kosten: wat doe je met de waarden van een "
                       "verwachtingswaarde?"),
            Mistake("sum", wrong=_E_SUM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds the two values "
                       "without their chances. How much does each case count when the person wants help with "
                       "chance `p`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de twee waarden op zonder "
                       "de kansen erbij. Hoeveel telt elk geval mee als de mens met kans `p` hulp wil?"),
            Mistake("best", wrong=_E_BEST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the better of the two "
                       "values, as if that case always happens. How often does each case happen?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de beste van de twee "
                       "waarden, alsof dat geval altijd gebeurt. Hoe vaak gebeurt elk geval?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the expected value of the option.",
                      "nl": "Vervang de `...` door de verwachtingswaarde van de keuze."},
            "arguments": _args_text("p, wanted, unwanted",
                                    {"en": "the chance that the person wants help, and the values of the option when "
                                           "the person does and does not want it",
                                     "nl": "de kans dat de mens hulp wil, en de waarden van de keuze als de mens hulp "
                                           "wil en als de mens geen hulp wil"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function weigh each value "
                            "with its chance, `p` for `wanted` and `1 - p` for `unwanted`, and add the two?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Weegt je functie elke waarde met de "
                            "eigen kans, `p` voor `wanted` en `1 - p` voor `unwanted`, en telt je functie de twee "
                            "op?"},
            "almost": {"en": "Right for the cases the check shows first, in which `p` is 0.5. But `{call}` gives "
                             "`{got}`, and it should give `{want}`. At 0.5, the two chances are equal: does your "
                             "function weigh `wanted` with `p` and `unwanted` with `1 - p` when they differ?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin `p` 0,5 is. Maar "
                             "`{call}` geeft `{got}`, en het moet `{want}` zijn. Bij 0,5 zijn de twee kansen gelijk: "
                             "weegt je functie `wanted` met `p` en `unwanted` met `1 - p` als de kansen verschillen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: from which `p` on is asking worth more than "
                              "doing nothing?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: vanaf welke `p` is vragen meer waard dan "
                              "niets doen?"},
        },
    ),
    "mode": FunctionBox(
        name="mode",
        function="mode",
        start=_M_START,
        solution=_M,
        visible=_M_VISIBLE,
        hidden=[(0.75, 0.5, 0.75), (0.9, 0.4, 0.95), (0.6, 0.3, 0.6), (0.5, 0.5, 0.75), (0.2, 0.3, 0.6),
                (0.95, 0.4, 0.95), (0.0, 0.0, 0.2), (1.0, 0.4, 0.95)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=mode_picture,
        mistakes=[
            Mistake("ask-first", wrong=_M_ASK,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your helper acts as soon as it may ask, "
                       "and so it never asks. Which threshold says when it may act by itself?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je assistent handelt zodra de assistent "
                       "mag vragen, en vraagt dus nooit. Welke drempel zegt wanneer de assistent zelf mag "
                       "handelen?"),
            Mistake("reverse", wrong=_M_REVERSE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your helper acts when it is less sure, "
                       "and asks when it is more sure. When should it act by itself?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je assistent handelt als de assistent "
                       "minder zeker is, en vraagt als de assistent zekerder is. Wanneer moet de assistent zelf "
                       "handelen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a `p` at which the helper may act by itself.",
                      "nl": "Vervang de `...` door de test of `p` groot genoeg is om de assistent zelf te laten "
                            "handelen."},
            "arguments": _args_text("p, ask_from, act_from",
                                    {"en": "the chance that the person wants help, and the two thresholds of the "
                                           "person",
                                     "nl": "de kans dat de mens hulp wil, en de twee drempels van de mens"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your test in the first `if` "
                            "compare `p` with `act_from`, so that the helper acts once it is sure enough?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vergelijkt de test in de eerste `if` "
                            "`p` met `act_from`, zodat de assistent handelt zodra de assistent zeker genoeg is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`. Does your test use `act_from`, the threshold that this person set, and "
                             "does a `p` of exactly `act_from` count?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn. Gebruikt je test `act_from`, de drempel van deze mens, en telt "
                             "een `p` van precies `act_from` mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which person gets the most questions?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke mens krijgt de meeste vragen?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["expected", "mode", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("expected", _E_START, "empty", None),
    ("expected", "", "empty", None),
    ("expected", _E, "correct", None),
    ("expected", _ed("(1 - p) * unwanted + p * wanted"), "correct", None),
    ("expected", _ed("unwanted + p * (wanted - unwanted)"), "correct", None),
    ("expected", _ed("p * wanted + unwanted - p * unwanted"), "correct", None),
    ("expected", _ed("wanted * p + unwanted * (1 - p)"), "correct", None),
    ("expected", _E_ONLY, "wrong", "only-wanted"),
    ("expected", _ed("wanted * p"), "wrong", "only-wanted"),
    ("expected", _E_MINUS, "wrong", "minus"),
    ("expected", _ed("p * wanted - unwanted * (1 - p)"), "wrong", "minus"),
    ("expected", _E_SUM, "wrong", "sum"),
    ("expected", _ed("unwanted + wanted"), "wrong", "sum"),
    ("expected", _E_BEST, "wrong", "best"),
    ("expected", _ed("max(unwanted, wanted)"), "wrong", "best"),
    ("expected", _E_AVERAGE, "almost", None),
    ("expected", _ed("0.5 * wanted + 0.5 * unwanted"), "almost", None),
    ("expected", _E_SWAP, "almost", None),
    ("expected", _ed("p * wanted * unwanted"), "wrong", None),
    ("expected", _ed("p * wanted + (1 - p) * unwanted)"), "error", None),
    ("expected", _E.replace("def expected(p, wanted, unwanted):", "def expected(p, wanted):"), "error",
     "arguments"),
    ("expected", _E.replace("    return ", "    if p == -1:\n        return "), "wrong", "unreached"),
    ("expected", _E.replace("    return", "    answer ="), "wrong", "no-return"),
    ("expected", _E.replace("    return ", "    print(p)\n    answer = "), "wrong", "prints"),
    ("expected", _E.replace("    return", "    more = ...\n    return"), "wrong", "dots-left"),
    ("expected", "x = 1\n", "wrong", "no-function"),
    ("mode", _M_START, "empty", None),
    ("mode", "", "empty", None),
    ("mode", _M, "correct", None),
    ("mode", _md("act_from <= p"), "correct", None),
    ("mode", _md("not p < act_from"), "correct", None),
    ("mode", _md("p - act_from >= 0"), "correct", None),
    ("mode", _M_ASK, "wrong", "ask-first"),
    ("mode", _md("ask_from <= p"), "wrong", "ask-first"),
    ("mode", _M_REVERSE, "wrong", "reverse"),
    ("mode", _md("act_from >= p"), "wrong", "reverse"),
    ("mode", _M_ABOVE, "almost", None),
    ("mode", _md("act_from < p"), "almost", None),
    ("mode", _M_FIXED, "almost", None),
    ("mode", _md("True"), "wrong", None),
    ("mode", _md("p >= act_from)"), "error", None),
    ("mode", _M.replace("def mode(p, ask_from, act_from):", "def mode(p, ask_from):"), "error", "arguments"),
    ("mode", _M.replace('    return "nothing"\n', '    answer = "nothing"\n'), "wrong", "unreached"),
    ("mode", _M.replace('return "', 'answer = "'), "wrong", "no-return"),
    ("mode", _M.replace('return "', 'print(p)\n        answer = "').replace(
        '    print(p)\n        answer = "nothing"', '    print(p)\n    answer = "nothing"'), "wrong", "prints"),
    ("mode", _M.replace("    if p >= ask_from:\n", "    more = ...\n    if p >= ask_from:\n"), "wrong", "dots-left"),
    ("mode", "x = 1\n", "wrong", "no-function"),
]
