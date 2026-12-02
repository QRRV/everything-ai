# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson cog-fast-frugal: the course's own take-the-best, tallying and model that weighs all cues on
the 32 largest Dutch municipalities, the course's tree of Green and Mehr, the exercises with their known mistakes, the
idea pictures of take-the-best on Breda and Haarlem and of the tree, and the pictures of the learner's take_the_best on
all pairs and on new municipalities, and of the learner's tree for the 8 kinds of patient.

Sources, read on 30 November 2026. Gerd Gigerenzer and Daniel G. Goldstein, "Reasoning the fast and frugal way: Models
of bounded rationality", Psychological Review, Vol. 103, No. 4 (1996), pp. 650-669: "Which city has a larger
population? (a) Hamburg (b) Cologne."; "The environment was the set of all cities in Germany with more than 100,000
inhabitants (83 cities after German reunification), with population as the target variable."; all "3,403 city pairs.";
Table 1, the validity of the cues: national capital 1.00, soccer team .87, university .71; the policy "take the best,
ignore the rest."; step 4, "If the cue discriminates, then stop searching for cue values."; step 5, "If no cue
discriminates, then choose randomly."; "To our surprise, the Take The Best algorithm drew as many correct inferences as
any of the other algorithms, and more than some."; Table 2, the average share of right inferences: Take The Best .658,
regression .657, tallying .656; "Simon (1956, 1982) argued that information-processing systems typically need to
satisfice rather than optimize."; "Let us stress that Simon's notion of bounded rationality has two sides, one
cognitive and one ecological."
Gerd Gigerenzer and Henry Brighton, "Homo Heuristicus: Why Biased Minds Make Better Inferences", Topics in Cognitive
Science, Vol. 1 (2009), pp. 107-143, doi 10.1111/j.1756-8765.2008.01006.x: "Heuristics are efficient cognitive
processes that ignore information."; the study of ecological rationality "examines in which environments a given
strategy succeeds or fails, and why"; "The rationality of heuristics is therefore ecological, not logical."; the 20
studies of Czerlinski and colleagues (1999), in which "the model was fitted to one half of the data and tested on the
other half"; "Averaged across all data sets, tallying achieved a higher predictive accuracy than multiple
regression."; "Regression tended to overfit the data."; take-the-best "looks up, on average, only 2.4 cues";
"inferences relying on one good reason were more accurate than both multiple regression and tallying."; "the term
less-is-more does not mean that the less information one uses, the better the performance."
L. Green and D. R. Mehr, "What alters physicians' decisions to admit to the coronary care unit?", The Journal of Family
Practice, Vol. 45, No. 3 (1997), pp. 219-226 (PubMed 9300001): a 100-bed rural community hospital, 292 patients with
suspected acute ischemic heart disease; "\"Take the best\" is positive if the patient has: (1) ST segment changes, or
(2) a chief complaint of chest pain" "plus any one other factor."; "Teaching simple decision-making strategies might
effectively reduce unnecessary CCU utilization."; "Explicit probability calculation was not necessary in order to
change decision-making." The rule as a tree with three questions follows the English Wikipedia article "Fast-and-frugal
trees", which says: "A characteristic property of fast-and-frugal trees is that, for each question, there is at least
one possible answer that leads to an exit."
The 32 municipalities, their numbers of inhabitants on 1 January 2025 (Statistics Netherlands, CBS, table 03759ned) and
their four cues: data/dutch-municipalities-2025.csv, with its sources in data/README.md. The validities, the shares of
right choices, the 200 splits into two halves of 16 and the cues looked up per pair are the lesson's own computation.
Every value a learner's code gives back is shown through html.escape."""
import ast
import csv
import html
import random

import numpy as np

from everything_ai import check, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-fast-frugal"
LANGS = ("en", "nl")

# ======== the course's own functions ======================================================================================

# The 32 municipalities above 100,000 inhabitants on 1 January 2025 (CBS), with four cues, each 1 for yes and 0 for no,
# in the order of their validity: data/README.md says where each comes from.
DATA_FILE = paths.ROOT / "data" / "dutch-municipalities-2025.csv"
CUES = ["national_capital", "eredivisie", "university", "provincial_capital"]


def _read_towns() -> list:
    """(name, inhabitants, cue values) per municipality, from the most inhabitants to the fewest."""
    with open(DATA_FILE, encoding="utf-8", newline="") as f:
        return [(r["municipality"], int(r["population"]), [int(r[c]) for c in CUES]) for r in csv.DictReader(f)]


TOWNS = _read_towns()


def take_the_best(a, b):
    """Take-the-best on two lists of cue values in the order of validity: "a", "b", or "guess" when no cue differs."""
    for i in range(len(a)):
        if a[i] > b[i]:
            return "a"
        if b[i] > a[i]:
            return "b"
    return "guess"


def tally(a, b):
    """Tallying: the town with more positive cues, or "guess" when the counts are equal."""
    if sum(a) > sum(b):
        return "a"
    if sum(b) > sum(a):
        return "b"
    return "guess"


def validity(towns: list, cue: int) -> tuple:
    """(right, wrong) of a cue over all pairs of towns in which it differs: right when the town with the cue has more
    inhabitants."""
    right = wrong = 0
    for k, (_, people_a, cues_a) in enumerate(towns):
        for _, people_b, cues_b in towns[k + 1:]:
            if cues_a[cue] != cues_b[cue]:
                if (cues_a[cue] > cues_b[cue]) == (people_a > people_b):
                    right += 1
                else:
                    wrong += 1
    return right, wrong


def order_of(towns: list) -> list:
    """The cues from the highest validity on these towns to the lowest; a cue that never differs goes last."""
    def score(cue: int) -> float:
        right, wrong = validity(towns, cue)
        return right / (right + wrong) if right + wrong else -1.0
    return sorted(range(len(CUES)), key=lambda cue: -score(cue))


def fit_weights(towns: list) -> np.ndarray:
    """The model that weighs all cues: least squares of the inhabitants on the cues and a constant, as in the multiple
    regression of Gigerenzer and Goldstein (1996)."""
    x = np.array([[1.0, *cues] for _, _, cues in towns])
    y = np.array([float(people) for _, people, _ in towns])
    return np.linalg.lstsq(x, y, rcond=None)[0]


def weighed(weights: np.ndarray):
    """A decide function for the fitted model: the town with the higher predicted number of inhabitants."""
    def decide(a, b):
        guess_a = weights[0] + float(np.dot(weights[1:], a))
        guess_b = weights[0] + float(np.dot(weights[1:], b))
        if guess_a > guess_b + 1e-6:
            return "a"
        if guess_b > guess_a + 1e-6:
            return "b"
        return "guess"
    return decide


# The halves of the "new towns" test: 200 random ways of splitting the 32 municipalities in two groups of 16, fixed by
# the seed. Each model is fitted on the first group (the weights, and the order of take-the-best) and tested on the
# second.
SPLIT_SEED, SPLIT_COUNT = 41, 200


def _splits() -> list:
    rng = random.Random(SPLIT_SEED)
    out = []
    for _ in range(SPLIT_COUNT):
        idx = list(range(len(TOWNS)))
        rng.shuffle(idx)
        out.append(([TOWNS[i] for i in sorted(idx[:16])], [TOWNS[i] for i in sorted(idx[16:])]))
    return out


SPLITS = _splits()


def _points(decide, towns: list, order: list) -> tuple:
    """(points, pairs): every ordered pair of different towns, 1 point for the right town, half a point for a guess."""
    points = 0.0
    pairs = 0
    for k, (_, people_a, cues_a) in enumerate(towns):
        for m, (_, people_b, cues_b) in enumerate(towns):
            if k == m:
                continue
            got = decide([cues_a[c] for c in order], [cues_b[c] for c in order])
            if got not in ("a", "b", "guess"):
                raise ValueError("not a, b or guess")
            if got == "guess":
                points += 0.5
            elif (got == "a") == (people_a > people_b):
                points += 1.0
            pairs += 1
    return points, pairs


def accuracy_all(decide) -> float:
    """The share of right choices over all pairs of the 32 towns, with the cues in the order of their validity."""
    points, pairs = _points(decide, TOWNS, list(range(len(CUES))))
    return points / pairs


def accuracy_new(decide=None, model: str = "ttb") -> float:
    """The share of right choices on the second group of every split, fitted on the first: take-the-best with the
    order of the first group (decide is the learner's or the course's), tallying, or the fitted weights."""
    points = 0.0
    pairs = 0
    for fit, test in SPLITS:
        if model == "weights":
            got = _points(weighed(fit_weights(fit)), test, list(range(len(CUES))))
        elif model == "tally":
            got = _points(tally, test, list(range(len(CUES))))
        else:
            got = _points(decide, test, order_of(fit))
        points += got[0]
        pairs += got[1]
    return points / pairs


class _Watched(list):
    """A list of cue values that remembers which places were read."""

    def __init__(self, values, seen: set):
        super().__init__(values)
        self._seen = seen

    def __getitem__(self, i):
        if isinstance(i, int):
            self._seen.add(i % len(self))
        else:
            self._seen.update(range(len(self))[i])
        return super().__getitem__(i)

    def __iter__(self):
        self._seen.update(range(len(self)))
        return super().__iter__()


def looked_up(decide) -> float:
    """How many of the 4 cues decide reads per pair, on average over all ordered pairs of the 32 towns."""
    total = 0
    pairs = 0
    for k, (_, _, cues_a) in enumerate(TOWNS):
        for m, (_, _, cues_b) in enumerate(TOWNS):
            if k != m:
                seen = set()
                decide(_Watched(cues_a, seen), _Watched(cues_b, seen))
                total += len(seen)
                pairs += 1
    return total / pairs


_NUMBERS = {}


def numbers() -> dict:
    """The numbers the texts of the lesson name, computed once."""
    if not _NUMBERS:
        _NUMBERS.update(_numbers())
    return _NUMBERS


def _numbers() -> dict:
    valid = {}
    for k, cue in enumerate(CUES):
        right, wrong = validity(TOWNS, k)
        valid[cue] = [right, wrong, round(100 * right / (right + wrong), 1)]
    return {
        "towns": len(TOWNS), "pairs": len(TOWNS) * (len(TOWNS) - 1) // 2, "validity": valid,
        "all": {"ttb": round(100 * accuracy_all(take_the_best), 1), "tally": round(100 * accuracy_all(tally), 1),
                "weights": round(100 * accuracy_all(weighed(fit_weights(TOWNS))), 1)},
        "new": {"ttb": round(100 * accuracy_new(take_the_best), 1), "tally": round(100 * accuracy_new(model="tally"), 1),
                "weights": round(100 * accuracy_new(model="weights"), 1)},
        "looked": round(looked_up(take_the_best), 2),
    }


def place(st, pain, other):
    """The rule of Green and Mehr (1997) as a fast-and-frugal tree: ST changes, then chest pain as the main complaint,
    then any one other factor; each is 1 for yes and 0 for no."""
    if st == 1:
        return "ccu"
    if pain == 0:
        return "bed"
    if other == 1:
        return "ccu"
    return "bed"


PATIENTS = [(st, pain, other) for st in (0, 1) for pain in (0, 1) for other in (0, 1)]   # the 8 kinds of patient

# The pair of the worked example and the first idea picture: Breda and Haarlem.
PAIR = ("Breda", "Haarlem")


def town(name: str) -> tuple:
    return next(t for t in TOWNS if t[0] == name)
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


# the idea pictures: take-the-best on Breda and Haarlem, and the tree of Green and Mehr
CUE_WORDS = {
    "en": {"national_capital": "national capital", "eredivisie": "club in the Eredivisie", "university": "university",
           "provincial_capital": "provincial capital"},
    "nl": {"national_capital": "hoofdstad van het land", "eredivisie": "club in de Eredivisie",
           "university": "universiteit", "provincial_capital": "provinciehoofdstad"},
}

IDEA_TEXT = {
    "en": {
        "cue": "cue",
        "validity": "validity",
        "same": "the same: look at the next cue",
        "differs": "differs: stop",
        "skipped": "not looked up",
        "choice": "Take-the-best chooses {a}.",
        "check": "{a}: {pa} inhabitants, {b}: {pb}. Right.",
        "tally": "Counting: one cue each, so it would guess.",
        "alt": "Take-the-best on {a} and {b}. The cues from the highest validity to the lowest: national capital, "
               "{v0}, neither has it; club in the Eredivisie, {v1}, {a} has one and {b} does not, so take-the-best "
               "stops and chooses {a}; university and provincial capital are not looked up. {a} has {pa} inhabitants "
               "and {b} {pb}, so the choice is right. Counting the cues gives one each, and would guess.",
    },
    "nl": {
        "cue": "aanwijzing",
        "validity": "validiteit",
        "same": "gelijk: kijk naar de volgende",
        "differs": "verschilt: stop",
        "skipped": "niet bekeken",
        "choice": "Take-the-best kiest {a}.",
        "check": "{a}: {pa} inwoners, {b}: {pb}. Goed.",
        "tally": "Tellen: elk één aanwijzing, dus zou het gokken.",
        "alt": "Take-the-best bij {a} en {b}. De aanwijzingen van de hoogste validiteit naar de laagste: hoofdstad van "
               "het land, {v0}, geen van beide; club in de Eredivisie, {v1}, {a} heeft er een en {b} niet, dus stopt "
               "take-the-best en kiest {a}; universiteit en provinciehoofdstad worden niet bekeken. {a} heeft {pa} "
               "inwoners en {b} {pb}, dus is de keuze goed. Het tellen van de aanwijzingen geeft elk één, en zou gokken.",
    },
}

TREE_TEXT = {
    "en": {
        "q1": "ST changes on the ECG?",
        "q2": "chest pain the main complaint?",
        "q3": "any one other factor?",
        "ccu": "coronary care unit",
        "bed": "regular bed",
        "yes": "yes",
        "no": "no",
        "alt": "The rule of Green and Mehr as a fast-and-frugal tree. First question: ST changes on the ECG? Yes: "
               "the coronary care unit. No: the second question, is chest pain the main complaint? No: a regular bed. "
               "Yes: the third question, any one other factor? Yes: the coronary care unit; no: a regular bed. Every "
               "question has an exit.",
    },
    "nl": {
        "q1": "ST-veranderingen op het ECG?",
        "q2": "pijn op de borst de hoofdklacht?",
        "q3": "nog één andere factor?",
        "ccu": "hartbewaking (CCU)",
        "bed": "gewoon bed",
        "yes": "ja",
        "no": "nee",
        "alt": "De regel van Green en Mehr als fast-and-frugal tree. Eerste vraag: ST-veranderingen op het ECG? Ja: de "
               "hartbewaking. Nee: de tweede vraag, is pijn op de borst de hoofdklacht? Nee: een gewoon bed. Ja: de "
               "derde vraag, nog één andere factor? Ja: de hartbewaking; nee: een gewoon bed. Elke vraag heeft een "
               "uitgang.",
    },
}


def _num(x: float, lang: str, digits: int = 0) -> str:
    """188,779 and 77.3 in English, 188.779 and 77,3 in Dutch."""
    text_ = f"{x:,.{digits}f}"
    return text_.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else text_


def _pct(x: float, lang: str) -> str:
    return _num(x, lang, 1) + "%"


def _dot(x: float, y: float, filled: bool, color: str = "var(--ea-ink)", r: float = 4.5) -> str:
    if filled:
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{color}"/>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 0.6:.1f}" style="fill:none;stroke:{color};stroke-width:1.2"/>'


def idea_picture(lang: str) -> str:
    """Take-the-best on Breda and Haarlem: the first cue is the same, the second differs, the last two are skipped."""
    lang = _lang(lang)
    w, cw = IDEA_TEXT[lang], CUE_WORDS[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    (a, pa, ca), (b, pb, cb) = town(PAIR[0]), town(PAIR[1])
    valid = numbers()["validity"]
    xa, xb, xv = 236.0, 296.0, 180.0
    parts = [_t(10, 14, w["cue"], 7.5, 600, ink2), _t(xv, 14, w["validity"], 7.5, 600, ink2, "middle"),
             _t(xa, 14, a, 7.5, 600, ink2, "middle"), _t(xb, 14, b, 7.5, 600, ink2, "middle")]
    stop = next(k for k in range(len(CUES)) if ca[k] != cb[k])
    for k, cue in enumerate(CUES):
        y = 34 + 27 * k
        looked = k <= stop
        color = ink if looked else ink3
        if k == stop:
            parts.append(_rect(4, y - 11, 318, 24, "none", ink, "", 4))
        parts.append(_t(10, y, cw[cue], 7.5, 600 if k == stop else 400, color))
        note = w["same"] if k < stop else (w["differs"] if k == stop else w["skipped"])
        parts.append(_t(10, y + 9, note, 6.5, 600 if k == stop else 400, ink2 if looked else ink3))
        parts.append(_t(xv, y + 2, _pct(valid[cue][2], lang), 7.5, 400, color, "middle"))
        parts.append(_dot(xa, y - 1, ca[k] == 1, color))
        parts.append(_dot(xb, y - 1, cb[k] == 1, color))
    yb = 34 + 27 * len(CUES) + 4
    parts.append(_line(10, yb - 8, 320, yb - 8, "var(--ea-line)", 1))
    parts.append(_t(10, yb + 4, w["choice"].format(a=a), 8, 600, ink))
    parts.append(_t(10, yb + 18, w["check"].format(a=a, b=b, pa=_num(pa, lang), pb=_num(pb, lang)), 7.5, 400, ink))
    parts.append(_t(10, yb + 31, w["tally"], 7.5, 400, ink2))
    alt = w["alt"].format(a=a, b=b, pa=_num(pa, lang), pb=_num(pb, lang),
                          v0=_pct(valid[CUES[0]][2], lang), v1=_pct(valid[CUES[1]][2], lang))
    return _svg(yb + 38, alt, parts)


def _box(x: float, y: float, w: float, h: float, text_: str, bold: bool = False) -> list:
    return [_rect(x, y, w, h, "var(--ea-inset)" if not bold else "none", "var(--ea-ink-2)" if not bold else "var(--ea-ink)"),
            _t(x + w / 2, y + h / 2 + 3, text_, 7.5, 600 if bold else 400, "var(--ea-ink)", "middle")]


def tree_picture(lang: str) -> str:
    """The rule of Green and Mehr as a fast-and-frugal tree: three questions, each with an exit."""
    lang = _lang(lang)
    w = TREE_TEXT[lang]
    ink2 = "var(--ea-ink-2)"
    qx, qw, qh, ex, ew = 8.0, 168.0, 24.0, 218.0, 104.0
    ys = [8.0, 58.0, 108.0]
    parts = []
    exits = [("yes", "ccu"), ("no", "bed"), ("yes", "ccu")]
    for k, y in enumerate(ys):
        parts += _box(qx, y, qw, qh, w[f"q{k + 1}"])
        answer, where = exits[k]
        parts.append(_line(qx + qw, y + qh / 2, ex, y + qh / 2, ink2, 1.2))
        parts.append(_t((qx + qw + ex) / 2, y + qh / 2 - 4, w[answer], 7, 400, ink2, "middle"))
        parts += _box(ex, y + 1, ew, qh - 2, w[where], True)
        down = "no" if k == 0 else ("yes" if k == 1 else "no")
        y_end = ys[k + 1] if k < 2 else 158.0
        parts.append(_line(qx + qw / 2, y + qh, qx + qw / 2, y_end, ink2, 1.2))
        parts.append(_t(qx + qw / 2 + 6, (y + qh + y_end) / 2 + 3, w[down], 7, 400, ink2))
    parts += _box(qx + qw / 2 - ew / 2, 158.0, ew, qh - 2, w["bed"], True)
    return _svg(186, w["alt"], parts)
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
        "ttb": {
            "title": "Your take_the_best() on the 32 municipalities",
            "intro": "Each bar is the share of pairs of municipalities in which a method chooses the one with more inhabitants; a guess counts as half right, and a coin gets 50%. At the top, every pair of the 32; below, the methods are fitted on 16 municipalities and tested on the other 16, in 200 random splits. The last row counts the cues your `take_the_best` looks up per pair.",
            "none": "Your `take_the_best` does not give back \"a\", \"b\" or \"guess\" for each pair yet. The picture appears when it does.",
            "right": "Right: on all 32 municipalities, weighing all cues is best by a hair, but on new municipalities it drops below your take-the-best, which looks up fewer than 3 of the 4 cues. Simple counting does best of all on new municipalities. Why would fitting more numbers make the predictions worse?",
            "off": "In some pairs, your `take_the_best` chooses otherwise than take-the-best; the dashed outline is the course's. Does it stop at the first cue that differs, and go on when the two values are equal?",
        },
        "place": {
            "title": "Your place() for the 8 kinds of patient",
            "intro": "Each column is a kind of patient: a filled dot is yes, an open dot no. The row below says where your `place` sends that patient.",
            "none": "Your `place` does not give back \"ccu\" or \"bed\" for each kind of patient yet. The picture appears when it does.",
            "right": "Right: every patient with ST changes goes to the coronary care unit, and of the others only those with chest pain and another factor. Three questions, each with an exit, and no sum. Which question decides for most kinds of patient?",
            "off": "A place in purple differs from the tree of Green and Mehr, in the row below it. Does each question of your tree have its own exit?",
        },
        "all": "all 32 municipalities",
        "new": "new municipalities: fitted on 16, tested on the other 16",
        "yours": "your take_the_best",
        "tally": "counting",
        "weights": "weighing all cues",
        "coin": "coin",
        "looked": "cues looked up per pair: yours {v} of 4; counting and weighing 4 of 4",
        "cues": ["ST changes", "chest pain", "other factor"],
        "your_row": "your place()",
        "tree_row": "the tree",
        "ccu": "CCU",
        "bed": "bed",
        "sent": "to the coronary care unit: {n} of 8 kinds of patient",
        "alt_ttb": "Your take_the_best on all pairs of the 32 municipalities: {mine_all}, counting {tally_all}, weighing all cues {weights_all}. On new municipalities: {mine_new}, counting {tally_new}, weighing all cues {weights_new}. Cues looked up per pair: {looked} of 4.",
        "alt_place": "Your place for the 8 kinds of patient: {rows}. {sent}.",
        "alt_patient": "ST {st}, chest pain {pain}, other factor {other}: {got}",
    },
    "nl": {
        "ttb": {
            "title": "Je take_the_best() bij de 32 gemeenten",
            "intro": "Elke balk is het deel van de paren gemeenten waarin een methode de gemeente met meer inwoners kiest; een gok telt als half goed, en een munt haalt 50%. Bovenaan elk paar van de 32; daaronder worden de methodes afgesteld op 16 gemeenten en getest op de andere 16, bij 200 willekeurige splitsingen. De laatste regel telt de aanwijzingen die je `take_the_best` per paar bekijkt.",
            "none": "Je `take_the_best` geeft nog niet \"a\", \"b\" of \"guess\" terug voor elk paar. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: bij alle 32 gemeenten is het wegen van alle aanwijzingen net iets beter, maar bij nieuwe gemeenten zakt het onder je take-the-best, terwijl je take-the-best minder dan 3 van de 4 aanwijzingen bekijkt. Gewoon tellen doet het bij nieuwe gemeenten het best van allemaal. Waarom zouden meer afgestelde getallen de voorspellingen slechter maken?",
            "off": "In sommige paren kiest je `take_the_best` anders dan take-the-best; de stippellijn hoort bij de course. Stopt je functie bij de eerste aanwijzing die verschilt, en gaat de functie door als de twee waarden gelijk zijn?",
        },
        "place": {
            "title": "Je place() voor de 8 soorten patiënten",
            "intro": "Elke kolom is een soort patiënt: een gevulde stip is ja, een open stip nee. De rij eronder zegt waar je `place` de patiënt heen stuurt.",
            "none": "Je `place` geeft nog niet \"ccu\" of \"bed\" terug voor elke soort patiënt. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: elke patiënt met ST-veranderingen gaat naar de hartbewaking, en van de anderen alleen wie pijn op de borst heeft en nog een andere factor. Drie vragen, elk met een uitgang, en geen optelling. Welke vraag beslist voor de meeste soorten patiënten?",
            "off": "Een paarse plek wijkt af van de boom van Green en Mehr, in de rij eronder. Heeft elke vraag van je boom een eigen uitgang?",
        },
        "all": "alle 32 gemeenten",
        "new": "nieuwe gemeenten: afgesteld op 16, getest op de andere 16",
        "yours": "je take_the_best",
        "tally": "tellen",
        "weights": "alle aanwijzingen wegen",
        "coin": "munt",
        "looked": "aanwijzingen bekeken per paar: jij {v} van 4; tellen en wegen 4 van 4",
        "cues": ["ST-verandering", "pijn op de borst", "andere factor"],
        "your_row": "je place()",
        "tree_row": "de boom",
        "ccu": "CCU",
        "bed": "bed",
        "sent": "naar de hartbewaking: {n} van de 8 soorten patiënten",
        "alt_ttb": "Je take_the_best bij alle paren van de 32 gemeenten: {mine_all}, tellen {tally_all}, alle aanwijzingen wegen {weights_all}. Bij nieuwe gemeenten: {mine_new}, tellen {tally_new}, alle aanwijzingen wegen {weights_new}. Aanwijzingen bekeken per paar: {looked} van 4.",
        "alt_place": "Je place voor de 8 soorten patiënten: {rows}. {sent}.",
        "alt_patient": "ST {st}, pijn op de borst {pain}, andere factor {other}: {got}",
    },
}

# the bars: from 40% at _BX0 to 80% at _BX1; a share below 40% gives no bar, only its number
_BX0, _BX1, _BLOW, _BHIGH = 118.0, 292.0, 40.0, 80.0


def _bx(share: float) -> float:
    return _BX0 + (_BX1 - _BX0) * (min(max(share, _BLOW), _BHIGH) - _BLOW) / (_BHIGH - _BLOW)


class _Choice:
    """The learner's function as a decide function: its answer, which must be "a", "b" or "guess"."""

    def __init__(self, fn):
        self.fn = fn

    def __call__(self, a, b):
        got = self.fn(a, b)
        if type(got) is not str or got not in ("a", "b", "guess"):
            raise ValueError("not a, b or guess")
        return got


def ttb_svg(got: dict, words: dict, lang: str) -> tuple:
    """The bars of the learner's take-the-best, counting and weighing all cues, on all pairs and on new
    municipalities; True when the learner's choices differ from the course's take-the-best."""
    ink, ink2, ink3, pred, line = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-pred)", "var(--ea-line)"
    course = numbers()
    off = got["differ"] > 0
    parts = []
    y = 14.0
    for group in ("all", "new"):
        parts.append(_t(10, y, words[group], 7.5, 600, ink2))
        top = y + 6
        for k, (key, value) in enumerate((("yours", got[group]), ("tally", course[group]["tally"]),
                                          ("weights", course[group]["weights"]))):
            yy = top + 15 * k
            color = pred if key == "yours" else (ink3 if key == "tally" else ink2)
            parts.append(_t(10, yy + 8, words[key], 7.5, 600 if key == "yours" else 400, pred if key == "yours" else ink))
            parts.append(_rect(_BX0, yy, _bx(value) - _BX0, 10, color, "none", "", 2))
            end = _bx(value)
            if key == "yours" and off:
                parts.append(_rect(_BX0, yy, _bx(course[group]["ttb"]) - _BX0, 10, "none", ink2, "3 2", 2))
                end = max(end, _bx(course[group]["ttb"]))
            parts.append(_t(end + 4, yy + 8, _pct(value, lang), 7.5, 600, ink))
        coin = _bx(50)
        parts.append(_line(coin, top - 3, coin, top + 43, line, 1, "2 2"))
        y = top + 58
    parts.append(_t(_bx(50), y - 8, words["coin"], 6.5, 400, ink2, "middle"))
    looked = words["looked"].format(v=_num(got["looked"], lang, 2))
    parts.append(_t(10, y + 8, looked, 7.5, 600, ink))
    alt = words["alt_ttb"].format(
        mine_all=_pct(got["all"], lang), tally_all=_pct(course["all"]["tally"], lang),
        weights_all=_pct(course["all"]["weights"], lang), mine_new=_pct(got["new"], lang),
        tally_new=_pct(course["new"]["tally"], lang), weights_new=_pct(course["new"]["weights"], lang),
        looked=_num(got["looked"], lang, 2))
    return _svg(y + 14, alt, parts), off


def _differ(decide) -> int:
    """In how many ordered pairs of the 32 municipalities decide chooses otherwise than the course's take-the-best."""
    n = 0
    for k, (_, _, cues_a) in enumerate(TOWNS):
        for m, (_, _, cues_b) in enumerate(TOWNS):
            if k != m and decide(list(cues_a), list(cues_b)) != take_the_best(cues_a, cues_b):
                n += 1
    return n


def ttb_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["ttb"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        decide = _Choice(fn)
        return {"all": round(100 * accuracy_all(decide), 1), "new": round(100 * accuracy_new(decide), 1),
                "looked": looked_up(decide), "differ": _differ(decide)}

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = ttb_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def place_svg(got: dict, words: dict, lang: str) -> tuple:
    """The 8 kinds of patient with where the learner's place sends each, and the tree's place below when one differs;
    True when one differs."""
    ink, ink2, pred, loss = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-pred)", "var(--ea-loss-text)"
    off = any(got[p] != place(*p) for p in PATIENTS)
    x0, dx = 124.0, 27.0
    parts = []
    for r, label in enumerate(words["cues"]):
        y = 14 + 16 * r
        parts.append(_t(10, y + 3, label, 7.5, 400, ink))
        for k, p in enumerate(PATIENTS):
            parts.append(_dot(x0 + dx * k, y, p[r] == 1, ink2, 4))
    y = 14 + 16 * len(words["cues"]) + 6
    parts.append(_line(10, y - 9, 320, y - 9, "var(--ea-line)", 1))
    parts.append(_t(10, y + 3, words["your_row"], 7.5, 600, pred))
    for k, p in enumerate(PATIENTS):
        wrong = got[p] != place(*p)
        parts.append(_t(x0 + dx * k, y + 3, words[got[p]], 7.5, 600, loss if wrong else pred, "middle"))
    if off:
        y += 15
        parts.append(_t(10, y + 3, words["tree_row"], 7.5, 400, ink2))
        for k, p in enumerate(PATIENTS):
            parts.append(_t(x0 + dx * k, y + 3, words[place(*p)], 7.5, 400, ink2, "middle"))
    sent = words["sent"].format(n=sum(got[p] == "ccu" for p in PATIENTS))
    parts.append(_t(10, y + 20, sent, 7.5, 600, ink))
    rows = "; ".join(words["alt_patient"].format(st=p[0], pain=p[1], other=p[2], got=words[got[p]]) for p in PATIENTS)
    alt = words["alt_place"].format(rows=rows, sent=sent[0].upper() + sent[1:])
    return _svg(y + 27, alt, parts), off


def place_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["place"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = {}
        for p in PATIENTS:
            got = fn(*p)
            if type(got) is not str or got not in ("ccu", "bed"):
                raise ValueError("not ccu or bed")
            out[p] = got
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = place_svg(got, words, lang)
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

# exercise 1: take_the_best
_T_HEAD = ("def take_the_best(a, b):\n"
           "    for i in range(len(a)):\n"
           "        if a[i] > b[i]:\n"
           "            return \"a\"\n")
_T_TAIL = ("            return \"b\"\n"
           "    return \"guess\"\n")


def _tb(fill: str) -> str:
    return _T_HEAD + f"        if {fill}:\n" + _T_TAIL


_T_START = _tb("...")
_T = _tb("b[i] > a[i]")
_T_ALWAYS = _tb("b[i] >= a[i]")
_T_BOTH = _tb("b[i] == 1")
_T_NEITHER = _tb("a[i] == 0")
_T_FOUR = _T.replace("range(len(a))", "range(4)")

# exercise 2: place
_P_HEAD = ("def place(st, pain, other):\n"
           "    if st == 1:\n"
           "        return \"ccu\"\n")
_P_TAIL = ("        return \"bed\"\n"
           "    if other == 1:\n"
           "        return \"ccu\"\n")


def _pl(fill: str, last: str = "    return \"bed\"\n") -> str:
    return _P_HEAD + f"    if {fill}:\n" + _P_TAIL + last


_P_START = _pl("...")
_P = _pl("pain == 0")
_P_FLIP = _pl("pain == 1")
_P_ST = _pl("st == 0")
_P_BOTH = _pl("pain == 0 and other == 0")

EXERCISES = {
    "ttb": FunctionBox(
        name="ttb",
        function="take_the_best",
        start=_T_START,
        solution=_T,
        visible=[([0, 0, 0, 1], [0, 1, 0, 0]), ([0, 1, 1, 0], [0, 1, 0, 1]), ([0, 1, 1, 1], [0, 1, 1, 1])],
        hidden=[([0, 0, 0, 0, 1], [0, 0, 0, 0, 0]), ([1, 1, 0, 0], [1, 0, 1, 0]), ([0, 0, 1, 0], [0, 0, 0, 1]),
                ([0, 0, 0, 0], [1, 0, 0, 0]), ([1, 0, 1, 0], [1, 1, 0, 0]), ([0, 0, 0, 0], [0, 0, 0, 0]),
                ([1, 1, 1, 1], [0, 1, 1, 1]), ([0, 1, 0, 1, 0, 0], [0, 1, 0, 1, 0, 1]), ([0, 0], [0, 0])],
        python_values=True,
        first=[_DOTS],
        picture=ttb_picture,
        mistakes=[
            Mistake("always", wrong=_T_ALWAYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function stops at the first cue and chooses `b`, even when the two values are equal. When both municipalities have the same value, which cue should take-the-best look at?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stopt bij de eerste aanwijzing en kiest `b`, ook als de twee waarden gelijk zijn. Naar welke aanwijzing moet take-the-best kijken als beide gemeenten dezelfde waarde hebben?"),
            Mistake("both", wrong=_T_BOTH,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function stops when both municipalities have the cue. A cue that both have cannot tell them apart. Which comparison says that `b` has the cue and `a` does not?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stopt als beide gemeenten de aanwijzing hebben. Beide hebben de aanwijzing, dus zegt de aanwijzing niets over het verschil. Welke vergelijking zegt dat `b` de aanwijzing heeft en `a` niet?"),
            Mistake("neither", wrong=_T_NEITHER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function stops when `a` lacks the cue, even when `b` lacks it too. A cue that neither has cannot tell them apart. When should the function stop for `b`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stopt als `a` de aanwijzing mist, ook als `b` de aanwijzing mist. Geen van beide heeft de aanwijzing, dus zegt de aanwijzing niets over het verschil. Wanneer moet de functie stoppen voor `b`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that stops for `b`.",
                      "nl": "Vervang de `...` door de test die stopt voor `b`."},
            "arguments": {"en": "The check calls `{call}`, with the cue values of two municipalities, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(a, b)`?",
                          "nl": "De check roept `{call}` aan, met de aanwijzingen van twee gemeenten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(a, b)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function choose `b` only when `b` has the cue and `a` does not?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Kiest je functie `b` alleen als `b` de aanwijzing heeft en `a` niet?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your loop go through every cue of the lists, however many there are?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gaat je loop langs elke aanwijzing van de lijsten, hoeveel het er ook zijn?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does each way through it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt elke weg door de functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: on new municipalities, which does better, your take-the-best or weighing all cues?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wat doet het beter bij nieuwe gemeenten, je take-the-best of alle aanwijzingen wegen?"},
        },
    ),
    "place": FunctionBox(
        name="place",
        function="place",
        start=_P_START,
        solution=_P,
        visible=[(1, 0, 0), (0, 1, 1), (0, 1, 0)],
        hidden=[(0, 0, 1), (0, 0, 0), (1, 1, 1), (1, 0, 1), (1, 1, 0)],
        python_values=True,
        first=[_DOTS],
        picture=place_picture,
        mistakes=[
            Mistake("flip", wrong=_P_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your tree sends patients with chest pain to a regular bed. Which answer to the second question leads to the exit?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je boom stuurt patiënten met pijn op de borst naar een gewoon bed. Welk antwoord op de tweede vraag leidt naar de uitgang?"),
            Mistake("st", wrong=_P_ST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: at the second question, `st` is always 0, since the first question has already sent every patient with ST changes away. Which question does the tree ask second?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: bij de tweede vraag is `st` altijd 0, omdat de eerste vraag elke patiënt met ST-veranderingen al heeft weggestuurd. Welke vraag stelt de boom als tweede?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition of the second exit: when does a patient go to a regular bed at once?",
                      "nl": "Vervang de `...` door de voorwaarde van de tweede uitgang: wanneer gaat een patiënt meteen naar een gewoon bed?"},
            "arguments": {"en": "The check calls `{call}`, with three values of 0 or 1, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(st, pain, other)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden van 0 of 1, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(st, pain, other)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does a patient without ST changes and without chest pain go to a regular bed?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Gaat een patiënt zonder ST-veranderingen en zonder pijn op de borst naar een gewoon bed?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does a patient without chest pain go to a regular bed, whatever the other factors?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gaat een patiënt zonder pijn op de borst naar een gewoon bed, wat de andere factoren ook zijn?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does each way through it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt elke weg door de functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the 8 kinds of patient does your tree send to the coronary care unit?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de 8 soorten patiënten stuurt je boom naar de hartbewaking?"},
        },
    ),
}

# The lesson is done when these are correct. "where" is the choice question at the end.
REQUIRED = ["ttb", "place", "where"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("ttb", _T_START, "empty", None),
    ("ttb", "", "empty", None),
    ("ttb", _T, "correct", None),
    ("ttb", _tb("a[i] < b[i]"), "correct", None),
    ("ttb", _tb("b[i] != a[i]"), "correct", None),
    ("ttb", _tb("b[i] == 1 and a[i] == 0"), "correct", None),
    ("ttb", _T_ALWAYS, "wrong", "always"),
    ("ttb", _T_BOTH, "wrong", "both"),
    ("ttb", _T_NEITHER, "wrong", "neither"),
    ("ttb", _T_FOUR, "almost", None),
    ("ttb", _tb("a[i] > b[i]"), "wrong", None),
    ("ttb", _tb("b[i] > a[j]"), "error", None),
    ("ttb", _T.replace("def take_the_best(a, b):", "def take_the_best(a):"), "error", "arguments"),
    ("ttb", _T.replace("    return \"guess\"\n", "    if len(a) < 0:\n        return \"guess\"\n"), "wrong", "unreached"),
    ("ttb", _T.replace("return ", "result = "), "wrong", "no-return"),
    ("ttb", _T.replace("    return \"guess\"\n", "    print(\"guess\")\n"), "wrong", "prints"),
    ("ttb", _T.replace("    return \"guess\"\n", "    extra = ...\n    return \"guess\"\n"), "wrong", "dots-left"),
    ("ttb", "x = 1\n", "wrong", "no-function"),
    ("place", _P_START, "empty", None),
    ("place", "", "empty", None),
    ("place", _P, "correct", None),
    ("place", _pl("pain < 1"), "correct", None),
    ("place", _pl("pain != 1"), "correct", None),
    ("place", _pl("pain == 0 and st == 0"), "correct", None),
    ("place", _P_FLIP, "wrong", "flip"),
    ("place", _P_ST, "wrong", "st"),
    ("place", _P_BOTH, "almost", None),
    ("place", _P.replace("\"ccu\"", "\"CCU\""), "wrong", None),
    ("place", _pl("pian == 0"), "error", None),
    ("place", _P.replace("def place(st, pain, other):", "def place(st, pain):"), "error", "arguments"),
    ("place", _pl("pain == 0", "    if st < 0:\n        return \"bed\"\n"), "wrong", "unreached"),
    ("place", _P.replace("return ", "result = "), "wrong", "no-return"),
    ("place", _pl("pain == 0", "    print(\"bed\")\n"), "wrong", "prints"),
    ("place", _pl("pain == 0", "    extra = ...\n    return \"bed\"\n"), "wrong", "dots-left"),
    ("place", "x = 1\n", "wrong", "no-function"),
]
