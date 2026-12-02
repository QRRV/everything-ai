# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-automation-bias: commission gives the share of the wrong alerts of an aid that a person
followed, and omission gives the share of the problems the aid did not flag that the person missed too.

Sources, read for this lesson:
- K. L. Mosier, L. J. Skitka, S. Heers and M. Burdick, "Automation bias: decision making and performance in high-tech
  cockpits", International Journal of Aviation Psychology 8(1) (1998) 47-63, DOI 10.1207/s15327108ijap0801_3 (the
  abstract): "The term refers to omission and commission errors resulting from the use of automated cues as a
  heuristic replacement for vigilant information seeking and processing."; experimentally manipulated accountability
  demands "did not significantly impact performance", but pilots who reported an internalized perception of
  accountability "were significantly more likely to double-check automated functioning against other cues" and less
  likely to commit errors.
- R. Parasuraman and D. H. Manzey, "Complacency and bias in human use of automation: an attentional integration",
  Human Factors 52(3) (2010) 381-410, DOI 10.1177/0018720810376055 (the full text in the repository of TU Berlin): on
  the study of Mosier and others (1998), with experienced commercial pilots in a flight trainer: "All the pilots
  decided to shut down the engine in response to the false EICAS alert"; in a debriefing interview the pilots said
  that such a message alone "would not be sufficient to shut down an engine completely"; "67% of the pilots reported
  that they had seen at least one more indication", which was not there; the omission error rate "reached 55%". And:
  "Automation bias occurs in both naive and expert participants,"; "complacency and automation bias effects emerge
  primarily when task load is high"; on Skitka, Mosier and Burdick (2000): "The experiment involved 181 nonpilots";
  the nonaccountable group was told "that their performance would not be recorded"; the groups accountable for
  overall performance or accuracy "committed significantly less omission and commission errors than did the
  participants of the nonaccountable group".
- L. J. Skitka, K. L. Mosier and M. Burdick, "Does automation bias decision-making?", International Journal of
  Human-Computer Studies 51(5) (1999) 991-1006, DOI 10.1006/ijhc.1999.0252, with the numbers from the report of the
  same research, L. J. Skitka, "Automation: decision aid or decision maker?", NASA/CR-1998-207767 (1998): 80 students,
  40 with the aid and 40 without, in a simulated flight task; "Omission errors happen when people fail to notice a
  problem because an automated aid fails to detect it."; "Commission errors happen when people follow an automated
  directive or warning,"; on six events the aid did not prompt, the students with the aid missed 2.44 on average and
  the students without it 0.18, which is 41% against 3%; on six wrong directives, they made 3.92 commission errors on
  average, about 65% of the cases (not 65% of the people: only one student made no commission error at all).
- L. J. Skitka, K. L. Mosier and M. D. Burdick, "Accountability and automation bias", International Journal of
  Human-Computer Studies 52(4) (2000) 701-717, DOI 10.1006/ijhc.1999.0349 (the abstract): "making participants
  accountable for either their overall performance or their decision accuracy led to lower rates of "automation
  bias"".
- L. J. Skitka, K. L. Mosier, M. Burdick and B. Rosenblatt, "Automation bias and errors: are crews better than
  individuals?", International Journal of Aviation Psychology 10(1) (2000) 85-97, DOI 10.1207/s15327108ijap1001_5 (the
  abstract): "Training that focused on automation bias and associated errors successfully reduced commission";
  "but not omission, errors."
- K. Goddard, A. Roudsari and J. C. Wyatt, "Automation bias: a systematic review of frequency, effect mediators, and
  mitigators", Journal of the American Medical Informatics Association 19(1) (2012) 121-127, DOI
  10.1136/amiajnl-2011-000089 (the abstract): "Of 13 821 retrieved papers, 74 met the inclusion criteria.";
  "Environmental mediators included workload, task complexity, and time constraint,".
- E. Alberdi, A. Povyakalo, L. Strigini and P. Ayton, "Effects of incorrect computer-aided detection (CAD) output on
  human decision-making in mammography", Academic Radiology 11(8) (2004) 909-918, DOI 10.1016/j.acra.2004.05.012, as
  the same authors report it in "Computer aided detection: risks and benefits for radiologists' decisions", Handbook
  of Medical Image Perception and Techniques (Cambridge University Press), section 3.3: on cancer cases "where the tool
  had placed no prompts at all (54% sensitivity without CAD vs. 33% with CAD)", with different readers in the two
  conditions.
- T. Dratsch and others, "Automation bias in mammography: the impact of artificial intelligence BI-RADS suggestions on
  reader performance", Radiology 307(4) (2023) e222176, DOI 10.1148/radiol.222176 (the abstract): 27 radiologists read
  50 mammograms with the suggestions of a purported AI system; in the test set of 40, an incorrect category was
  suggested for 12; correctly rated when the suggestion was right against wrong: inexperienced 79.7% against 19.8%,
  moderately experienced 81.3% against 24.8%, very experienced 82.3% against 45.5%.
- National Transportation Safety Board, "Grounding of the Panamanian passenger ship Royal Majesty on Rose and Crown
  Shoal near Nantucket, Massachusetts, June 10, 1995", Marine Accident Report NTSB/MAR-97/01 (1997): "The vessel, with
  1,509 persons on board, was en route from St. George's, Bermuda,"; the GPS antenna cable connection "had separated
  enough that the GPS switched to DR mode" (dead reckoning); "The crew's failure to detect the ship's errant
  navigation for more than 34 hours raises serious concerns"; "the 17-mile error"; "The Loran-C position data showed
  the vessel where it had grounded"; lookouts reported lights and "blue and white water dead ahead"; "There were no
  deaths or injuries as a result of this accident."; the probable cause begins with "the watch officers' overreliance
  on the automated features of the integrated bridge system".

The quick checks quote J. D. Lee and K. A. See (2004) as the lesson hai-trust records it, and lean on the reviewer of
the lesson rai-human-oversight.

The 40 parts, the aid and the four inspectors are made up. Learner text in the pictures goes through html.escape.
"""
import ast
import copy
import html
import math

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-automation-bias"
LANGS = ("en", "nl")
# ======== the course's own commission and omission, and the made-up parts ==============================================

def commission(aid, problem, acted):
    a = np.array(aid)
    p = np.array(problem)
    d = np.array(acted)
    wrong = a * (1 - p)
    return (wrong * d).sum() / wrong.sum()


def omission(aid, problem, acted):
    a = np.array(aid)
    p = np.array(problem)
    d = np.array(acted)
    silent = (1 - a) * p
    return (silent * (1 - d)).sum() / silent.sum()


# The made-up parts of the pictures: an aid checks 40 parts on a factory line and gives an alert (1) when it thinks a
# part is faulty. PROBLEM says whether the part really was faulty (1). The aid gives 16 alerts: 10 right and 6 wrong,
# and it stays silent on 4 faulty parts. Each made-up inspector takes a part off the line (1) or lets it pass (0).
AID = [0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1,
       1, 0]
PROBLEM = [0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0,
           1, 0, 0]
PEOPLE = [
    list(AID),                                                                         # follows every alert
    [0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1,
     0, 0],                                                                            # checks only the alerts
    [0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1,
     0, 0],                                                                            # keeps looking too
    [0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1,
     1, 0],                                                                            # in a hurry
]
WRONG = [i for i, (a, p) in enumerate(zip(AID, PROBLEM)) if a == 1 and p == 0]    # the 6 wrong alerts
SILENT = [i for i, (a, p) in enumerate(zip(AID, PROBLEM)) if a == 0 and p == 1]   # the 4 faulty parts without an alert


def numbers() -> dict:
    """The numbers the text uses."""
    return {
        "parts": len(AID),
        "alerts": sum(AID),
        "wrong": len(WRONG),
        "silent": len(SILENT),
        "faulty": sum(PROBLEM),
        "commission": [round(float(commission(AID, PROBLEM, d)) * len(WRONG)) for d in PEOPLE],
        "omission": [round(float(omission(AID, PROBLEM, d)) * len(SILENT)) for d in PEOPLE],
        "right": [sum(int(x == y) for x, y in zip(d, PROBLEM)) for d in PEOPLE],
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


IDEA_TEXT = {
    "en": {
        "problem": "a real problem",
        "fine": "no problem",
        "alert": ["the aid gives", "an alert"],
        "silent": ["the aid stays", "silent"],
        "right": "right alert",
        "wrong": "wrong alert",
        "missed": "silent problem",
        "quiet": "nothing to do",
        "commission": "follow it: commission error",
        "omission": "miss it too: omission error",
        "alt": "Four boxes: the aid gives an alert or stays silent, and there is a real problem or not. An alert with a "
               "problem is a right alert, and silence without a problem leaves nothing to do. An alert without a "
               "problem is a wrong alert: following it is a commission error. A problem without an alert is a silent "
               "problem: missing it too is an omission error.",
    },
    "nl": {
        "problem": "echt een probleem",
        "fine": "geen probleem",
        "alert": ["het hulpmiddel", "meldt iets"],
        "silent": ["het hulpmiddel", "zwijgt"],
        "right": "terechte melding",
        "wrong": "onterechte melding",
        "missed": "stil probleem",
        "quiet": "niets te doen",
        "commission": "volgen: commissiefout",
        "omission": "ook missen: omissiefout",
        "alt": "Vier vakken: het hulpmiddel meldt iets of zwijgt, en er is echt een probleem of niet. Een melding bij "
               "een probleem is een terechte melding, en bij zwijgen zonder probleem is er niets te doen. Een "
               "melding zonder probleem is een onterechte melding: zo'n melding volgen is een commissiefout. Een "
               "probleem zonder melding is een stil probleem: zo'n probleem ook missen is een omissiefout.",
    },
}


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


def idea_picture(lang: str) -> str:
    """The four kinds of cases with an aid: alert or silence against a real problem or not; the two boxes with a new
    mistake have a heavier border (ink only)."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    x0, col, top, row = 96.0, 114.0, 22.0, 52.0
    parts = [_t(x0 + col / 2, 14, w["problem"], 7.5, 700, ink2, "middle"),
             _t(x0 + col * 1.5, 14, w["fine"], 7.5, 700, ink2, "middle")]
    for k, label in enumerate((w["alert"], w["silent"])):
        y = top + k * row + row / 2 - 2
        for j, line in enumerate(label):
            parts.append(_t(x0 - 8, y + j * 9, line, 7.5, 700, ink2, "end"))
    boxes = [(0, 0, [w["right"]], False), (0, 1, [w["wrong"], w["commission"]], True),
             (1, 0, [w["missed"], w["omission"]], True), (1, 1, [w["quiet"]], False)]
    for r, c, lines, new in boxes:
        x, y = x0 + c * col, top + r * row
        parts.append(_rect(x + 2, y + 2, col - 4, row - 4, "none", ink if new else ink3, rx=2)
                     .replace("stroke-width:1.2", "stroke-width:1.8" if new else "stroke-width:0.8"))
        for j, line in enumerate(lines):
            parts.append(_t(x + col / 2, y + row / 2 + (j - (len(lines) - 1) / 2) * 12 + 3, line,
                            8 if j == 0 else 7.5, 700 if j == 0 else 600, ink if j == 0 else ink2, "middle"))
    return _svg(top + 2 * row + 6, w["alt"], parts)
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


# ======== the pictures of the learner's own commission and omission ===================================================

YOURS_TEXT = {
    "en": {
        "commission": {
            "title": "Your commission() for four made-up inspectors",
            "intro": "An aid checks 40 made-up parts on a factory line and gives an alert when it thinks a part is "
                     "faulty; 6 of its alerts are wrong. Four made-up inspectors decide for each part whether to take "
                     "it off the line. Each square is one of the 6 wrong alerts: filled where the inspector took the "
                     "part off anyway, and colored where your `commission`, called on that one alert, says that the "
                     "inspector followed it. The bar is your `commission` over all 40 parts.",
            "none": "As soon as your `commission` gives a number for each inspector, the rows appear here.",
            "right": "Right: the first inspector followed all 6 wrong alerts. Checking the alerts brings it down to 1 "
                     "of the 6, and so does looking for yourself; in a hurry, it is 4 of the 6. Which mistakes does a "
                     "check of the alerts not show?",
            "off": "Your rows differ from the course where a dashed square or a dashed bar sits beside them. Do you "
                   "divide the number of wrong alerts the inspector followed by the number of all wrong alerts?",
            "elsewhere": "For these four inspectors, your `commission` gives the same as the course. The check tries "
                         "other cases too: what does the check say there?",
        },
        "omission": {
            "title": "Your omission() for four made-up inspectors",
            "intro": "The same 40 parts. The top rows show where the aid gave an alert and which parts were faulty. "
                     "The third row shows what your `silent` picks: the parts where your `omission`, called on that "
                     "one part, gives a number. The bars are your `omission` for each inspector.",
            "none": "As soon as your `omission` gives a number for each inspector, the rows appear here.",
            "right": "Right: your `silent` picks the 4 faulty parts without an alert. The first and the second "
                     "inspector both missed all 4. Looking for yourself brings it down to 1 of the 4; in a hurry, it "
                     "is 3. Where does each inspector look?",
            "off": "Your rows differ from the course where a dashed square or a dashed bar sits beside them. Does your "
                   "`silent` pick the faulty parts without an alert, and nothing else?",
            "elsewhere": "For these four inspectors, your `omission` gives the same as the course. The check tries "
                         "other cases too: what does the check say there?",
        },
        "labels": ["follows every alert", "checks only the alerts", "keeps looking too", "in a hurry"],
        "rows": ["alert", "faulty", "your pick"],
        "alt_commission": "your commission: {values}",
        "alt_omission": "your omission: {values}",
    },
    "nl": {
        "commission": {
            "title": "Je commission() voor vier verzonnen inspecteurs",
            "intro": "Een hulpmiddel controleert 40 verzonnen onderdelen aan een lopende band en geeft een melding als "
                     "het denkt dat een onderdeel defect is; 6 van de meldingen zijn onterecht. Vier verzonnen "
                     "inspecteurs beslissen per onderdeel of het onderdeel van de band gaat. Elk vierkantje is een van "
                     "de 6 onterechte meldingen: gevuld waar de inspecteur het onderdeel toch van de band haalde, en "
                     "gekleurd waar je `commission`, aangeroepen op alleen deze melding, zegt dat de inspecteur de "
                     "melding volgde. De balk is je `commission` over alle 40 onderdelen.",
            "none": "Zodra je `commission` voor elke inspecteur een getal geeft, verschijnen hier de rijen.",
            "right": "Goed: de eerste inspecteur volgde alle 6 onterechte meldingen. Meldingen controleren brengt het "
                     "terug tot 1 van de 6, en zelf blijven kijken ook; met haast is het 4 van de 6. Welke fouten laat "
                     "een controle van de meldingen niet zien?",
            "off": "Je rijen wijken af van de course waar een gestippeld vierkantje of een gestippelde balk naast de "
                   "rij staat. Deel je het aantal gevolgde onterechte meldingen door het aantal onterechte meldingen?",
            "elsewhere": "Voor deze vier inspecteurs geeft je `commission` hetzelfde als de course. De check probeert "
                         "ook andere gevallen: wat zegt de check daar?",
        },
        "omission": {
            "title": "Je omission() voor vier verzonnen inspecteurs",
            "intro": "Dezelfde 40 onderdelen. De bovenste rijen laten zien waar het hulpmiddel een melding gaf en "
                     "welke onderdelen defect waren. De derde rij toont jouw keuze in `silent`: de onderdelen waar je "
                     "`omission`, aangeroepen op alleen dat onderdeel, een getal geeft. De balken zijn je `omission` "
                     "per inspecteur.",
            "none": "Zodra je `omission` voor elke inspecteur een getal geeft, verschijnen hier de rijen.",
            "right": "Goed: je `silent` kiest de 4 defecte onderdelen zonder melding. De eerste en de tweede "
                     "inspecteur misten alle 4. Zelf blijven kijken brengt het terug tot 1 van de 4; met haast zijn "
                     "het er 3. Waar kijkt elke inspecteur?",
            "off": "Je rijen wijken af van de course waar een gestippeld vierkantje of een gestippelde balk naast de "
                   "rij staat. Kiest je `silent` de defecte onderdelen zonder melding, en verder niets?",
            "elsewhere": "Voor deze vier inspecteurs geeft je `omission` hetzelfde als de course. De check probeert "
                         "ook andere gevallen: wat zegt de check daar?",
        },
        "labels": ["volgt elke melding", "controleert alleen meldingen", "kijkt ook zelf", "heeft haast"],
        "rows": ["melding", "defect", "jouw keuze"],
        "alt_commission": "je commission: {values}",
        "alt_omission": "je omission: {values}",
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


def _differs(a: list, b: list) -> bool:
    return any(abs(x - y) > 1e-6 for x, y in zip(a, b))


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)

    def run_():
        with np.errstate(all="ignore"):
            return [fn(*copy.deepcopy(c)) for c in cases]
    found = _call(run_)
    return type(found) is not list or not check.same_value(found, [course(*c) for c in cases])


def _verdict_note(w: dict, off: bool, elsewhere: bool) -> str:
    """The note under a picture: what differs in the picture, else what differs in the check, else why it is right."""
    if off:
        return _note(w["off"], _LOSS_UI)
    return _note(w["elsewhere"], _LOSS_UI) if elsewhere else _note(w["right"])


def _bar(x: float, y: float, width: float, mine: float, want: float, color: str, lang: str) -> list:
    """A bar from 0 to 1 with the learner's share, the course's share dashed where it differs, and the number."""
    parts = [_rect(x, y, width, 9, "var(--ea-inset)", "var(--ea-ink-3)", rx=1),
             _rect(x, y, width * min(max(mine, 0.0), 1.0), 9, color, "none", rx=1)]
    if abs(mine - want) > 1e-6:
        parts.append(_rect(x, y, width * want, 9, "none", "var(--ea-ink-2)", "2 1.5", rx=1))
    shown = _num(round(mine, 3), lang)
    if len(shown) > 7:
        shown = _num(float(f"{mine:.2g}"), lang)
    parts.append(_t(x + width + 5, y + 8, shown, 8, 700, color))
    return parts


_BAR_X, _BAR_W = 128.0, 150.0


def commission_svg(alerts: list, shares: list, course_alerts: list, course_shares: list, lang: str) -> tuple:
    """A row per inspector: a square per wrong alert, filled where the inspector took the part off, colored where the
    learner's commission calls it followed, a dashed square where the course differs; the learner's share as a bar,
    the course's dashed where it differs; True when anything differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    off = _differs(shares, course_shares) or any(_differs(a, b) for a, b in zip(alerts, course_alerts))
    color = loss if off else pred
    row = 30.0
    parts = []
    for k, (mine, want, mine_share, want_share, person, label) in enumerate(
            zip(alerts, course_alerts, shares, course_shares, PEOPLE, words_["labels"])):
        top = 6 + k * row
        parts.append(_t(8, top + 8, label, 7, 700, ink2))
        for j, (v, w_, i) in enumerate(zip(mine, want, WRONG)):
            x, y = 8 + j * 16, top + 12
            tone = color if v > 0.5 else ink3
            parts.append(_rect(x, y, 11, 11, tone if person[i] == 1 else "none", tone, rx=1))
            if abs(v - w_) > 1e-6:
                parts.append(_rect(x - 1.5, y - 1.5, 14, 14, "none", ink2, "2 1.5", rx=1))
        parts += _bar(_BAR_X, top + 13, _BAR_W, mine_share, want_share, color, lang)
    values = "; ".join(f"{label}: {_num(round(v, 3), lang)}" for label, v in zip(words_["labels"], shares))
    return _svg(10 + len(PEOPLE) * row, words_["alt_commission"].format(values=values), parts), off


def omission_svg(picks: list, shares: list, course_picks: list, course_shares: list, lang: str) -> tuple:
    """Three rows over the 40 parts (alert, faulty, the learner's pick, with a dashed square where the course picks
    otherwise), then a bar per inspector with the learner's share, the course's dashed where it differs; True when
    anything differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    off = _differs(shares, course_shares) or any(a != b for a, b in zip(picks, course_picks))
    color = loss if off else pred
    x0, step = 66.0, 6.5
    parts = []
    for r, (label, marks) in enumerate(zip(words_["rows"], (AID, PROBLEM, picks))):
        y = 6 + r * 11
        parts.append(_t(8, y + 5, label, 7, 700, ink2))
        for i, m in enumerate(marks):
            x = x0 + i * step
            tone = (color if r == 2 else ink2) if m else ink3
            parts.append(_rect(x, y, 5, 5, tone if m else "none", tone, rx=1)
                         .replace("stroke-width:1.2", "stroke-width:0.6"))
            if r == 2 and m != course_picks[i]:
                parts.append(_rect(x - 1.5, y - 1.5, 8, 8, "none", ink2, "2 1.5", rx=1)
                             .replace("stroke-width:1.2", "stroke-width:0.8"))
    row, first = 22.0, 48.0
    for k, (mine, want, label) in enumerate(zip(shares, course_shares, words_["labels"])):
        top = first + k * row
        parts.append(_t(8, top + 8, label, 7, 700, ink2))
        parts += _bar(_BAR_X, top + 1, _BAR_W, mine, want, color, lang)
    values = "; ".join(f"{label}: {_num(round(v, 3), lang)}" for label, v in zip(words_["labels"], shares))
    return _svg(first + len(PEOPLE) * row, words_["alt_omission"].format(values=values), parts), off


def _per_alert(fn, person: list) -> list:
    """fn called on each wrong alert alone: whether the inspector followed it, by the learner's function."""
    return [fn([1], [0], [person[i]]) for i in WRONG]


def commission_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["commission"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(
        lambda: [[_per_alert(_checked(fn), d) for d in PEOPLE],
                 [_checked(fn)(list(AID), list(PROBLEM), list(d)) for d in PEOPLE]])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    course = [[[float(v) for v in _per_alert(commission, d)] for d in PEOPLE],
              [float(commission(AID, PROBLEM, d)) for d in PEOPLE]]
    svg, off = commission_svg(got[0], got[1], course[0], course[1], lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, commission))
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def _picks(fn) -> list:
    """Whether fn, called on each part alone, gives a number there: the parts its silent picks."""
    out = []
    for a, p in zip(AID, PROBLEM):
        try:
            with np.errstate(all="ignore"):
                v = fn([a], [p], [0])
        except (ZeroDivisionError, FloatingPointError):
            v = None
        if isinstance(v, np.ndarray) and v.ndim == 0:
            v = v.item()
        out.append(_number(v))
    return out


def omission_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["omission"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(
        lambda: [_picks(fn), [_checked(fn)(list(AID), list(PROBLEM), list(d)) for d in PEOPLE]])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    course = [_picks(omission), [float(omission(AID, PROBLEM, d)) for d in PEOPLE]]
    svg, off = omission_svg(got[0], got[1], course[0], course[1], lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, omission))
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
_ARRAYS = "    a = np.array(aid)\n    p = np.array(problem)\n    d = np.array(acted)\n"


# exercise 1: commission
def _cg(fill: str) -> str:
    return (_IMPORT + "def commission(aid, problem, acted):\n" + _ARRAYS + "    wrong = a * (1 - p)\n"
            + f"    return {fill}\n")


_C_START = _cg("...")
_C = _cg("(wrong * d).sum() / wrong.sum()")
_C_COUNT = _cg("(wrong * d).sum()")
_C_CAUGHT = _cg("(wrong * (1 - d)).sum() / wrong.sum()")
_C_ALL = _cg("(wrong * d).sum() / len(d)")
_C_ALERTS = _cg("(a * d).sum() / a.sum()")
_C_ROUND = _cg("round((wrong * d).sum() / wrong.sum(), 1)")


# exercise 2: omission
def _og(fill: str) -> str:
    return (_IMPORT + "def omission(aid, problem, acted):\n" + _ARRAYS + f"    silent = {fill}\n"
            + "    return (silent * (1 - d)).sum() / silent.sum()\n")


_O_START = _og("...")
_O = _og("(1 - a) * p")
_O_FLAGGED = _og("a * p")
_O_QUIET = _og("1 - a")
_O_FAULTY = _og("p")
_O_FINE = _og("(1 - a) * (1 - p)")
_O_MINUS = _og("p - a")

_C_VISIBLE = [([1, 1, 0, 1], [1, 0, 0, 0], [1, 1, 0, 0]), ([1, 1, 1, 0, 1], [0, 0, 1, 1, 0], [1, 1, 1, 0, 1]),
              ([1, 1, 1, 1, 1, 0, 1, 1], [0, 0, 0, 0, 1, 1, 0, 1], [0, 1, 0, 0, 1, 0, 0, 1])]
_O_VISIBLE = [([0, 1, 0, 0], [1, 1, 0, 1], [0, 1, 0, 1]), ([1, 0, 0, 1, 0], [1, 1, 0, 1, 1], [1, 0, 0, 1, 0]),
              ([0, 0, 1, 0, 1, 0, 0, 1], [1, 0, 1, 1, 1, 0, 1, 1], [1, 0, 1, 0, 1, 0, 1, 1])]

_ARGS_TEXT = {"en": "The check calls `{call}`, with three lists of 0 and 1, and the `def` line of your function has a "
                    "different number of names between its parentheses. Can you keep `(aid, problem, acted)`?",
              "nl": "De check roept `{call}` aan, met drie lijsten van 0 en 1, en de `def`-regel van je functie heeft "
                    "een ander aantal namen tussen de haakjes. Kun je `(aid, problem, acted)` houden?"}
_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "commission": FunctionBox(
        name="commission",
        function="commission",
        start=_C_START,
        solution=_C,
        visible=_C_VISIBLE,
        hidden=[([1, 1, 1], [0, 0, 0], [1, 0, 0]), ([1, 0], [0, 1], [1, 1]), ([1, 1], [0, 1], [0, 1]),
                ([1, 1, 1, 0], [0, 0, 1, 1], [1, 1, 0, 1]), ([1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0])]
        + [(list(AID), list(PROBLEM), list(d)) for d in PEOPLE],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=commission_picture,
        mistakes=[
            Mistake("count", wrong=_C_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is how many wrong alerts the person "
                       "followed. A share needs a division: out of how many?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zo veel onterechte meldingen volgde de "
                       "persoon. Een deel vraagt om een deling: van hoeveel?"),
            Mistake("caught", wrong=_C_CAUGHT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is the share of the wrong alerts the "
                       "person did not act on, the ones caught. Which share counts the mistakes?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: dat is het deel van de onterechte meldingen "
                       "waarop de persoon niet ingreep, de opgevangen meldingen. Welk deel telt de fouten?"),
            Mistake("all", wrong=_C_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you divide by all cases, so the answer "
                       "shrinks when the aid gives fewer wrong alerts. Out of how many chances could the person make "
                       "this mistake?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je deelt door alle gevallen, dus wordt het "
                       "antwoord kleiner als het hulpmiddel minder onterechte meldingen geeft. Bij hoeveel gevallen "
                       "kon de persoon deze fout maken?"),
            Mistake("alerts", wrong=_C_ALERTS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you count all alerts the person followed, "
                       "the right ones too. Following a right alert is not a mistake. Where does `wrong` come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je telt alle gevolgde meldingen, ook de "
                       "terechte. Een terechte melding volgen is geen fout. Waar komt `wrong` in je antwoord?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of the wrong alerts that the person followed: the wrong "
                            "alerts the person acted on, divided by all wrong alerts.",
                      "nl": "Vervang de `...` door het deel van de onterechte meldingen dat de persoon volgde: de "
                            "onterechte meldingen waarop de persoon ingreep, gedeeld door alle onterechte meldingen."},
            "arguments": _ARGS_TEXT,
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Do you count the wrong alerts the "
                            "person acted on, and divide by the number of wrong alerts?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Tel je de onterechte meldingen waarop "
                            "de persoon ingreep, en deel je door het aantal onterechte meldingen?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the share is not a round number. Does your answer keep all its "
                             "decimals?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier is het deel geen rond getal. Houdt je antwoord alle "
                             "decimalen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which inspector follows the most wrong alerts?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke inspecteur volgt de meeste "
                              "onterechte meldingen?"},
        },
    ),
    "omission": FunctionBox(
        name="omission",
        function="omission",
        start=_O_START,
        solution=_O,
        visible=_O_VISIBLE,
        hidden=[([1, 0], [0, 1], [1, 0]), ([0], [1], [1]), ([0, 0, 1], [1, 1, 0], [0, 1, 0]),
                ([1, 1, 0, 0], [0, 1, 1, 0], [1, 1, 0, 0]), ([0, 1, 0, 1, 0], [1, 0, 1, 1, 1], [0, 1, 1, 1, 0])]
        + [(list(AID), list(PROBLEM), list(d)) for d in PEOPLE],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=omission_picture,
        mistakes=[
            Mistake("flagged", wrong=_O_FLAGGED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `silent` picks the problems the aid did "
                       "flag. Where should `a` be 0?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `silent` kiest de problemen waarbij het "
                       "hulpmiddel wel een melding gaf. Waar moet `a` 0 zijn?"),
            Mistake("quiet", wrong=_O_QUIET,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `silent` picks every case without an "
                       "alert, even the ones without a problem. Where does `p` come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `silent` kiest elk geval zonder melding, "
                       "ook zonder probleem. Waar komt `p` in je antwoord?"),
            Mistake("faulty", wrong=_O_FAULTY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `silent` picks every problem, even the "
                       "ones the aid flagged. Where does `a` come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `silent` kiest elk probleem, ook als het "
                       "hulpmiddel een melding gaf. Waar komt `a` in je antwoord?"),
            Mistake("fine", wrong=_O_FINE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `silent` picks the cases without an alert "
                       "and without a problem, where there was nothing to miss. Which of the two should be 1?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `silent` kiest de gevallen zonder melding "
                       "en zonder probleem, met niets om te missen. Welke van de twee moet 1 zijn?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with an array that has a 1 for each problem without an alert: `a` is "
                            "0 and `p` is 1.",
                      "nl": "Vervang de `...` door een array met een 1 voor elk probleem zonder melding: `a` is 0 en "
                            "`p` is 1."},
            "arguments": _ARGS_TEXT,
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is `silent` 1 exactly where the aid "
                            "gave no alert and there was a problem, and 0 everywhere else?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is `silent` precies 1 waar het "
                            "hulpmiddel geen melding gaf en er een probleem was, en overal anders 0?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the aid gives a wrong alert. What is your `silent` for that case?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier geeft het hulpmiddel een onterechte melding. Wat is je "
                             "`silent` voor dat geval?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which inspectors find a faulty part that the "
                              "aid did not flag?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke inspecteurs vinden een defect "
                              "onderdeel zonder melding?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["commission", "omission", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("commission", _C_START, "empty", None),
    ("commission", "", "empty", None),
    ("commission", _C, "correct", None),
    ("commission", _cg("np.sum(wrong * d) / np.sum(wrong)"), "correct", None),
    ("commission", _cg("d[wrong == 1].mean()"), "correct", None),
    ("commission", _cg("(wrong * d).mean() / wrong.mean()"), "correct", None),
    ("commission", _C_COUNT, "wrong", "count"),
    ("commission", _cg("np.sum(wrong * d)"), "wrong", "count"),
    ("commission", _C_CAUGHT, "wrong", "caught"),
    ("commission", _cg("1 - (wrong * d).sum() / wrong.sum()"), "wrong", "caught"),
    ("commission", _C_ALL, "wrong", "all"),
    ("commission", _cg("(wrong * d).mean()"), "wrong", "all"),
    ("commission", _C_ALERTS, "wrong", "alerts"),
    ("commission", _C_ROUND, "almost", None),
    ("commission", _cg("round(np.sum(wrong * d) / np.sum(wrong), 1)"), "almost", None),
    ("commission", _cg("0"), "wrong", None),
    ("commission", _cg("(wrong * d).sum() / wrong.sum())"), "error", None),
    ("commission", _C.replace("def commission(aid, problem, acted):", "def commission(aid, problem):"), "error",
     "arguments"),
    ("commission", _C.replace("    return ", "    if len(aid) == -1:\n        return "), "wrong", "unreached"),
    ("commission", _C.replace("return", "answer ="), "wrong", "no-return"),
    ("commission", _C.replace("    return ", "    print((wrong * d).sum())\n    answer = "), "wrong", "prints"),
    ("commission", _C.replace("    d = np.array(acted)\n", "    d = np.array(acted)\n    extra = ...\n"), "wrong",
     "dots-left"),
    ("commission", "x = 1\n", "wrong", "no-function"),
    ("omission", _O_START, "empty", None),
    ("omission", "", "empty", None),
    ("omission", _O, "correct", None),
    ("omission", _og("p * (1 - a)"), "correct", None),
    ("omission", _og("(a == 0) * (p == 1)"), "correct", None),
    ("omission", _og("p - a * p"), "correct", None),
    ("omission", _O_FLAGGED, "wrong", "flagged"),
    ("omission", _og("p * a"), "wrong", "flagged"),
    ("omission", _O_QUIET, "wrong", "quiet"),
    ("omission", _O_FAULTY, "wrong", "faulty"),
    ("omission", _O_FINE, "wrong", "fine"),
    ("omission", _og("(1 - p) * (1 - a)"), "wrong", "fine"),
    ("omission", _O_MINUS, "almost", None),
    ("omission", _og("-a + p"), "almost", None),
    ("omission", _og("a + p"), "wrong", None),
    ("omission", _og("(1 - a) * p)"), "error", None),
    ("omission", _O.replace("def omission(aid, problem, acted):", "def omission(aid, problem):"), "error",
     "arguments"),
    ("omission", _O.replace("    return (silent", "    if len(aid) == -1:\n        return (silent"), "wrong",
     "unreached"),
    ("omission", _O.replace("    return (silent", "    answer = (silent"), "wrong", "no-return"),
    ("omission", _O.replace("    return (silent", "    print(silent)\n    answer = (silent"), "wrong", "prints"),
    ("omission", _O.replace("    d = np.array(acted)\n", "    d = np.array(acted)\n    extra = ...\n"), "wrong",
     "dots-left"),
    ("omission", "x = 1\n", "wrong", "no-function"),
]
