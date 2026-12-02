"""Checks of the lesson hai-human-evaluation: penalty adds up the weights of the errors of one translation, as MQM
does, and prefer turns the scores of one rater for two chatbots into a choice per question: A, B or a tie.

Sources, read for this lesson:
- Chris Callison-Burch, Cameron Fordyce, Philipp Koehn, Christof Monz and Josh Schroeder, "(Meta-) Evaluation of
  Machine Translation", Proceedings of the Second Workshop on Statistical Machine Translation (2007) 136-158, ACL
  Anthology W07-0718: "The most widely used methodology when manually evaluating MT is to assign values from two five
  point scales representing fluency and adequacy." Adequacy runs from "5 = All" to "1 = None", fluency from "5 =
  Flawless English" to "1 = Incomprehensible". A problem they name: the judges have no clear guidelines on how to
  assign values to translations, and "Because of this many judges either develop their own rules of thumb, or use the
  scales as relative rather than absolute." The ranking: "Because fluency and adequacy were
  seemingly difficult things for judges to agree on", the judges were asked: "Rank each whole sentence translation
  from Best to Worst relative to the other choices (ties are allowed)." Kappa, with chance at 1/5 for the scales and
  1/3 for ranking ("A > B, A = B, A < B"), between two judges (Table 5): fluency .250, adequacy .226, sentence ranking
  .373. "The K values for fluency and adequacy should give us pause about using these metrics in the future." "Even
  when we reassessed fluency and adequacy as relative ranks the agreements increased only minimally." (fluency .281,
  adequacy .307). Ranking "resulted in much higher inter-annotator agreement." Time: "The average amount of time that
  it took to assign fluency and adequacy to a single sentence was 26 seconds." "The average amount of time it took to
  rank a sentence in a set was 20 seconds." "This suggests that fluency and adequacy should be replaced with ranking
  tasks in future evaluation exercises."
- Markus Freitag, George Foster, David Grangier, Viresh Ratnakar, Qijun Tan and Wolfgang Macherey, "Experts, Errors,
  and Context: A Large-Scale Study of Human Evaluation for Machine Translation", Transactions of the ACL 9 (2021)
  1460-1474, doi:10.1162/tacl_a_00437: MQM by a pool of 6 professional translators, 3 ratings per segment, for
  English to German and Chinese to English. Table 4, "MQM error weighting": Major 5, Major Non-translation 25, Minor
  1, Minor Fluency/Punctuation 0.1, Neutral 0, "in which segment-level scores can range from 0 (perfect) to 25
  (worst)". "We fixed the weight on Minor errors at 1, and considered a range of Major weights from 1 to 10".
  Abstract: "a substantially different ranking of evaluated systems from the one established by the WMT crowd
  workers, exhibiting a clear preference for human over machine output." "All human translations are ranked first by
  both the pSQM and MQM evaluations for both language pairs."
- Chris van der Lee, Albert Gatt, Emiel van Miltenburg, Sander Wubben and Emiel Krahmer, "Best practices for the
  human evaluation of automatically generated text", Proceedings of INLG 2019, 355-368, doi:10.18653/v1/W19-8643:
  papers from "INLG (N=51) and ACL (N=38) in 2018"; "The 5-point Likert scale is the most popular option, but
  preference ratings are a close second" (14 and 10 papers); "We found a median of 4 annotators."; "Only 12.5% of
  the papers with a human evaluation reported inter-annotator agreement"; "In sum, we advise to use either
  multiple-item 7-point Likert scales, or a (continuous) ranking task."
- Jekaterina Novikova, Ondřej Dušek and Verena Rieser, "RankME: Reliable Human Ratings for Natural Language
  Generation", NAACL 2018, 72-78, doi:10.18653/v1/N18-2012: "RankME extends this idea by asking subjects to provide a
  relative ranking of all target sentences."; "We show that RankME significantly improves the reliability and
  consistency of human ratings compared to traditional evaluation methods."

The eight translations and their errors, the two raters and their scores, the worked example and the team of
Exercise 3 are made up by the course. Everything that comes from the learner's code and goes into a picture is shown
as numbers or fixed labels, or passed through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-human-evaluation"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def penalty(errors, weights):
    total = 0
    for kind, severity in errors:
        total = total + weights[severity]
    return total


def prefer(a, b):
    choices = []
    for i in range(len(a)):
        choice = "tie"
        if a[i] > b[i]:
            choice = "A"
        if a[i] < b[i]:
            choice = "B"
        choices.append(choice)
    return choices


# Made up by the course: two translation systems, A and B, translate the same four sentences, and an expert marks
# each error with its kind and its severity. System A makes more errors, all minor; system B makes fewer, but two of
# them change the meaning.
WEIGHTS = {"minor": 1, "major": 5}
ERRORS = {
    "A1": [("fluency", "minor"), ("style", "minor")],
    "A2": [("fluency", "minor")],
    "A3": [("fluency", "minor"), ("terminology", "minor"), ("style", "minor")],
    "A4": [("fluency", "minor")],
    "B1": [],
    "B2": [("accuracy", "major")],
    "B3": [("accuracy", "major")],
    "B4": [("fluency", "minor")],
}
KINDS = ("accuracy", "fluency", "terminology", "style")

# Made up by the course: two raters score the answers of two chatbots, A and B, to the same ten questions, from 1
# to 5. The second rater is stricter: almost every score is 1 lower. On question 7 the second rater gives both 3.
RATER_1 = {"A": [5, 4, 5, 3, 4, 5, 4, 3, 5, 4], "B": [4, 4, 3, 4, 5, 3, 3, 2, 4, 5]}
RATER_2 = {"A": [4, 3, 4, 2, 3, 4, 3, 2, 4, 3], "B": [3, 3, 2, 3, 4, 2, 3, 1, 3, 4]}
EXAMPLE = [("accuracy", "major"), ("fluency", "minor"), ("fluency", "minor")]


def agreement(a: list, b: list) -> float:
    """The share of places where two lists hold the same value."""
    return sum(x == y for x, y in zip(a, b)) / len(a)


def kappa(a: list, b: list) -> float:
    """Cohen's kappa of two raters over any labels: the agreement above chance, as a share of the room above it."""
    labels = sorted(set(a) | set(b), key=str)
    p_o = agreement(a, b)
    p_e = sum((a.count(x) / len(a)) * (b.count(x) / len(b)) for x in labels)
    return (p_o - p_e) / (1 - p_e)


def numbers() -> dict:
    """The numbers the lesson's text names."""
    pen = {k: penalty(e, WEIGHTS) for k, e in ERRORS.items()}
    one = prefer(RATER_1["A"], RATER_1["B"])
    two = prefer(RATER_2["A"], RATER_2["B"])
    scores_1, scores_2 = RATER_1["A"] + RATER_1["B"], RATER_2["A"] + RATER_2["B"]
    return {
        "penalty": pen,
        "errors": {s: sum(len(e) for k, e in ERRORS.items() if k[0] == s) for s in "AB"},
        "total": {s: sum(p for k, p in pen.items() if k[0] == s) for s in "AB"},
        "choices": (one, two),
        "wins": {s: (one.count(s), two.count(s)) for s in ("A", "B", "tie")},
        "same_scores": sum(x == y for x, y in zip(scores_1, scores_2)),
        "same_choices": sum(x == y for x, y in zip(one, two)),
        "kappa_scores": round(kappa(scores_1, scores_2), 2),
        "kappa_choices": round(kappa(one, two), 2),
        "example": penalty(EXAMPLE, WEIGHTS),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:590px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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


# ======== the picture of the idea =====================================================================================

IDEA_TEXT = {
    "en": {
        "title": "Three ways to ask people about an output",
        "caption": "the same kind of output, judged in three ways",
        "kinds": [("a score", "a number from 1 to 5"), ("marked errors", "the kind and severity of each"),
                  ("a choice", "the better of two, or a tie")],
        "marks": ("major", "minor"),
        "better": "better",
        "alt": "Three panels. A score: an output with five numbered circles under it, 1 to 5, and 4 filled. Marked "
               "errors: an output in which two words are boxed, a heavy box marked major and a light box marked "
               "minor. A choice: two outputs, A and B, side by side, with B outlined heavily and marked better.",
    },
    "nl": {
        "title": "Drie manieren om mensen naar een output te vragen",
        "caption": "dezelfde soort output, op drie manieren beoordeeld",
        "kinds": [("een score", "een getal van 1 tot 5"), ("gemarkeerde fouten", "de soort en de ernst van elke fout"),
                  ("een keuze", "de betere van twee, of gelijkspel")],
        "marks": ("major", "minor"),
        "better": "beter",
        "alt": "Drie vakken. Een score: een output met daaronder vijf genummerde rondjes, 1 tot 5, en 4 gevuld. "
               "Gemarkeerde fouten: een output waarin twee woorden omkaderd zijn, een zwaar kader met major en een "
               "licht kader met minor. Een keuze: twee outputs, A en B, naast elkaar, met B zwaar omlijnd en beter "
               "erbij.",
    },
}


def _words(x: float, y: float, lengths: list, stroke: str) -> list:
    """A line of text as short strokes, one for each word, 3 apart; the strokes and where each word starts."""
    parts, starts = [], []
    for n in lengths:
        starts.append(x)
        parts.append(_line(x, y, x + n, y, stroke, 2.2))
        x += n + 3
    return parts, starts


def idea_picture(lang: str) -> str:
    """A score, marked errors and a choice between two, each as a small panel of one output: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2)]
    top, bw = 34.0, 96.0
    lines = [[14, 20, 9, 22], [18, 12, 24, 10], [11, 26, 15]]
    for k, (name, gloss) in enumerate(w["kinds"]):
        x0 = 9 + k * 108
        if k < 2:
            parts.append(_rect(x0, top, bw, 36, "none", ink3, rx=3))
            starts = []
            for j, row in enumerate(lines):
                drawn, where = _words(x0 + 8, top + 9 + 9 * j, row, ink3)
                parts += drawn
                starts.append(where)
        if k == 0:
            for v in range(1, 6):
                cx = x0 + 14 + 17 * (v - 1)
                chosen = v == 4
                parts.append(f'<circle cx="{cx:.1f}" cy="{top + 50:.1f}" r="6.0" style="fill:'
                             f'{ink if chosen else "none"};stroke:{ink if chosen else ink3};stroke-width:1"/>')
                parts.append(_t(cx, top + 52.2, str(v), 6.0, 700, "var(--ea-page)" if chosen else ink2, "middle"))
        if k == 1:
            heavy = (starts[0][1] - 1.5, top + 4.5, 20 + 3, 9)
            light = (starts[2][2] - 1.5, top + 22.5, 15 + 3, 9)
            parts.append(_rect(*light, "none", ink2, rx=1))
            parts.append(f'<rect x="{heavy[0]:.1f}" y="{heavy[1]:.1f}" width="{heavy[2]:.1f}" height="{heavy[3]:.1f}" '
                         f'rx="1" style="fill:none;stroke:{ink};stroke-width:2"/>')
            parts += [_t(x0 + 8, top + 50, w["marks"][0], 6.0, 700, ink), _line(x0 + 30, top + 48, x0 + 40, top + 48,
                                                                               ink, 2),
                      _t(x0 + 52, top + 50, w["marks"][1], 6.0, 600, ink2), _line(x0 + 74, top + 48, x0 + 84,
                                                                                 top + 48, ink2, 1)]
        if k == 2:
            for j, letter in enumerate("AB"):
                bx = x0 + j * 50
                heavy = j == 1
                parts.append(f'<rect x="{bx:.1f}" y="{top:.1f}" width="46" height="36" rx="3" style="fill:none;'
                             f'stroke:{ink if heavy else ink3};stroke-width:{2 if heavy else 1.2}"/>')
                parts.append(_t(bx + 5, top + 9, letter, 6.4, 700, ink))
                for r, n in enumerate([30, 22, 26] if j else [26, 30, 18]):
                    parts.append(_line(bx + 5, top + 16 + 7 * r, bx + 5 + n, top + 16 + 7 * r, ink3, 2.2))
            parts.append(_t(x0 + 73, top + 50, w["better"], 6.2, 700, ink, "middle"))
        parts += [_t(x0 + bw / 2, top + 72, name, 6.8, 700, ink, "middle"),
                  _t(x0 + bw / 2, top + 81, gloss, 5.9, 500, ink2, "middle")]
    return _svg(top + 90, w["alt"], parts)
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


# ======== the pictures of the learner's own functions ====================================================================

YOURS_TEXT = {
    "en": {
        "penalty": {
            "title": "Your penalty() on eight translations",
            "intro": "Two made-up systems, A and B, translate the same four sentences, and an expert marks each "
                     "error: a short block is a minor error, a long block a major one. The bar is what your "
                     "`penalty` gives with the weights of MQM, 1 for minor and 5 for major. Lower is better.",
            "none": "Your `penalty` does not give a number of 0 or more for each translation yet, so there is "
                    "nothing to draw.",
            "right": "Right: system A makes 7 errors and B only 3, yet A's penalty adds up to 7 and B's to 11: two "
                     "errors of B change the meaning of a sentence. Would a count of errors put the same system "
                     "first?",
            "count": "Your `penalty` counts the errors, so B, with 3, looks better than A, with 7. Does a minor error "
                     "weigh as much as a major one?",
            "major": "Your `penalty` gives every error the weight of a major error, so A, with its many small "
                     "errors, looks worst. Which weight belongs to each error?",
            "off": "Some of your bars differ from the course's penalty, drawn as dashed marks. Which weight belongs "
                   "to each error?",
            "elsewhere": "Right for the eight translations, but not on the other cases of the check. What does the "
                         "check say?",
        },
        "prefer": {
            "title": "Your prefer() on the scores of two raters",
            "intro": "Two made-up raters score the answers of two chatbots, A and B, to the same ten questions, from "
                     "1 to 5. Under the scores of each rater are the choices of your `prefer`. The second rater is "
                     "stricter: almost every score is 1 lower.",
            "none": "Your `prefer` does not give a list of ten choices, each \"A\", \"B\" or \"tie\", yet, so there "
                    "is nothing to draw.",
            "right": "Right: only 1 of the 20 scores is the same for both raters, yet their choices are the same on 9 "
                     "of the 10 questions. Which would you trust more: the scores, or the choices?",
            "flipped": "Your `prefer` gives B where A scores higher, and a tie where B scores higher. When is B the "
                       "better one?",
            "swapped": "Your `prefer` gives B where both scores are the same, and a tie where B scores higher. When "
                       "is B the better one?",
            "always": "Your `prefer` gives B wherever the scores differ, even where A scores higher. When is B the "
                      "better one?",
            "ties": "Your `prefer` gives B where both scores are the same. Is a tie a win for B?",
            "off": "Some of your choices differ from the course's, drawn with a dashed outline and the course's "
                   "choice under it. When is B the better one?",
            "elsewhere": "Right for the two raters, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"penalty": "your penalty()", "prefer": "your prefer()"},
        "errors": "errors marked by an expert",
        "scale": "penalty",
        "total": "system {s}: {n} errors, your total {p}",
        "rater": "rater {k}",
        "question": "question",
        "same": "the same for both raters: {scores} of 20 scores, {choices} of 10 of your choices",
        "alt_penalty": "your penalty gives: {rows}",
        "alt_prefer": "your prefer gives: rater 1 {one}; rater 2 {two}",
    },
    "nl": {
        "penalty": {
            "title": "Je penalty() op acht vertalingen",
            "intro": "Twee verzonnen systemen, A en B, vertalen dezelfde vier zinnen, en een expert markeert elke "
                     "fout: een kort blok is een kleine fout (minor), een lang blok een ernstige (major). De balk is "
                     "wat je `penalty` geeft met de weights van MQM, 1 bij minor en 5 bij major. Lager is beter.",
            "none": "Je `penalty` geeft nog geen getal van 0 of meer bij elke vertaling, dus er is niets te tekenen.",
            "right": "Goed: systeem A maakt 7 fouten en B er 3, en toch komt A uit op 7 en B op 11: twee fouten "
                     "van B veranderen de betekenis van een zin. Zou een telling van fouten hetzelfde systeem "
                     "bovenaan zetten?",
            "count": "Je `penalty` telt de fouten, en zo lijkt B, met 3, beter dan A, met 7. Weegt een kleine fout "
                     "net zo zwaar als een ernstige?",
            "major": "Je `penalty` geeft elke fout de weight van een ernstige fout, en zo lijkt A, met de vele "
                     "kleine fouten, het slechtst. Welke weight hoort bij elke fout?",
            "off": "Sommige balken wijken af van de penalty van de course, getekend als gestippelde lijntjes. Welke "
                   "weight hoort bij elke fout?",
            "elsewhere": "Goed voor de acht vertalingen, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "prefer": {
            "title": "Je prefer() op de scores van twee beoordelaars",
            "intro": "Twee verzonnen beoordelaars geven de antwoorden van twee chatbots, A en B, op dezelfde tien "
                     "vragen een score van 1 tot 5. Onder de scores van elke beoordelaar staan de keuzes van je "
                     "`prefer`. De tweede beoordelaar is strenger: bijna elke score is 1 lager.",
            "none": "Je `prefer` geeft nog geen lijst van tien keuzes, elk \"A\", \"B\" of \"tie\", dus er is niets "
                    "te tekenen.",
            "right": "Goed: slechts 1 van de 20 scores is gelijk bij beide beoordelaars, en toch zijn de keuzes gelijk "
                     "bij 9 van de 10 vragen. Wat zou je meer vertrouwen: de scores, of de keuzes?",
            "flipped": "Je `prefer` geeft B waar A hoger scoort, en gelijkspel waar B hoger scoort. Wanneer is B de "
                       "betere?",
            "swapped": "Je `prefer` geeft B waar beide scores gelijk zijn, en gelijkspel waar B hoger scoort. Wanneer "
                       "is B de betere?",
            "always": "Je `prefer` geeft B overal waar de scores verschillen, ook waar A hoger scoort. Wanneer is B "
                      "de betere?",
            "ties": "Je `prefer` geeft B waar beide scores gelijk zijn. Is gelijkspel een winst voor B?",
            "off": "Sommige keuzes wijken af van de keuzes van de course, getekend met een gestreepte rand en de "
                   "keuze van de course eronder. Wanneer is B de betere?",
            "elsewhere": "Goed voor de twee beoordelaars, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "yours": {"penalty": "je penalty()", "prefer": "je prefer()"},
        "errors": "gemarkeerde fouten",
        "scale": "penalty",
        "total": "systeem {s}: {n} fouten, je totaal {p}",
        "rater": "beoordelaar {k}",
        "question": "vraag",
        "same": "gelijk bij beide beoordelaars: {scores} van de 20 scores, {choices} van de 10 keuzes van je functie",
        "alt_penalty": "je penalty geeft: {rows}",
        "alt_prefer": "je prefer geeft: beoordelaar 1 {one}; beoordelaar 2 {two}",
    },
}


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _num(x: float, lang: str) -> str:
    """A number as the lesson writes it: whole when it is whole, else with one decimal, a comma in Dutch."""
    text_ = f"{x:.0f}" if abs(x - round(x)) < 1e-9 else f"{x:.1f}"
    return text_.replace(".", ",") if lang == "nl" else text_


_B0, _B1, _BMAX = 120.0, 296.0, 15.0   # where a penalty of 0 and of 15 is drawn


def _bx(v: float) -> float:
    return _B0 + (_B1 - _B0) * min(max(v, 0.0), _BMAX) / _BMAX


def penalty_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["penalty"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(copy.deepcopy(e), dict(WEIGHTS)) for e in ERRORS.values()])
    if type(got) is not list or not all(type(v) in (int, float) and math.isfinite(v) and v >= 0 for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [penalty(e, WEIGHTS) for e in ERRORS.values()]
    differs = [abs(g - c) > 1e-6 for g, c in zip(got, want)]
    off = any(differs)
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["penalty"], 6.3, 700, loss if off else pred, "end"),
             _t(26, 24, words_["errors"], 5.9, 600, ink2), _t(_B0, 24, words_["scale"], 5.9, 600, ink2)]
    rows, y = [], 26.0
    for i, (name, errors) in enumerate(ERRORS.items()):
        y += 18 + (8 if i == 4 else 0)
        color = loss if differs[i] else pred
        parts.append(_t(8, y, name, 7.0, 700, ink))
        x = 26.0
        for kind, severity in errors:
            long_ = severity == "major"
            parts.append(_rect(x, y - 7, 30 if long_ else 6, 8, ink2 if long_ else "none", ink2, rx=1))
            x += (30 if long_ else 6) + 3
        parts.append(_rect(_B0, y - 7, _bx(got[i]) - _B0, 8, color, rx=1))
        parts.append(_t(min(_bx(got[i]), _B1) + 4, y - 0.5, _num(got[i], lang), 6.2, 700, color))
        if differs[i]:
            parts.append(_line(_bx(want[i]), y - 10, _bx(want[i]), y + 3, ink, 1.0, "2 1.5"))
        rows.append(f"{name} {_num(got[i], lang)}")
    y += 8
    parts.append(_line(_B0, y, _B1, y, ink3, 0.5))
    for v in range(0, 16, 5):
        parts.append(_t(_bx(v), y + 8, str(v), 5.6, 600, ink2, "middle"))
    for k, s in enumerate("AB"):
        n = sum(len(e) for name, e in ERRORS.items() if name[0] == s)
        p = sum(g for name, g in zip(ERRORS, got) if name[0] == s)
        bad = any(d for name, d in zip(ERRORS, differs) if name[0] == s)
        parts.append(_t(8, y + 22 + 10 * k, words_["total"].format(s=s, n=n, p=_num(p, lang)), 6.2, 700,
                        loss if bad else pred))

    def like(make):
        return off and all(abs(g - make(e)) < 1e-6 for g, e in zip(got, ERRORS.values()))

    note = (_note(w["count"], _LOSS_UI) if like(len) else
            _note(w["major"], _LOSS_UI) if like(lambda e: WEIGHTS["major"] * len(e)) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, penalty) else _note(w["right"]))
    alt = words_["alt_penalty"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 38, alt, parts) + note, alt=w["title"])


_C0, _CW = 86.0, 23.5   # where the column of question 1 is drawn, and how far apart the columns are
_CHOICES = ("A", "B", "tie")


def _chip(x: float, y: float, value: str, color: str, dash: str = "") -> list:
    """A choice as a small rounded box with its value."""
    return [_rect(x - 8, y - 7, 16, 10, "none", color, dash, rx=3), _t(x, y, value, 6.0, 700, color, "middle")]


def prefer_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["prefer"]
    fn = _fn(seen)
    raters = (RATER_1, RATER_2)
    got = _STOPPED if fn is None else _call(lambda: [fn(list(r["A"]), list(r["B"])) for r in raters])
    if (type(got) is not list or not all(type(g) is list and len(g) == 10 and all(type(c) is str and c in _CHOICES
                                                                                  for c in g) for g in got)):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [prefer(r["A"], r["B"]) for r in raters]
    off = got != want
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["prefer"], 6.3, 700, loss if off else pred, "end"),
             _t(8, 26, words_["question"], 5.9, 600, ink2)]
    for q in range(10):
        parts.append(_t(_C0 + _CW * q, 26, str(q + 1), 5.9, 600, ink2, "middle"))
    y = 30.0
    for k, r in enumerate(raters):
        y += 14
        parts += [_t(8, y, words_["rater"].format(k=k + 1), 6.4, 700, ink),
                  _line(8, y + 3, 322, y + 3, ink3, 0.5)]
        for s in "AB":
            y += 11
            parts.append(_t(_C0 - 22, y, s, 6.2, 700, ink2, "middle"))
            for q, v in enumerate(r[s]):
                parts.append(_t(_C0 + _CW * q, y, str(v), 6.4, 500, ink, "middle"))
        y += 15
        parts.append(_t(8, y, words_["yours"]["prefer"], 5.9, 600, loss if got[k] != want[k] else pred))
        for q, c in enumerate(got[k]):
            if c == want[k][q]:
                parts += _chip(_C0 + _CW * q, y, c, pred)
            else:
                parts += _chip(_C0 + _CW * q, y, c, loss)
                parts.append(_rect(_C0 + _CW * q - 10, y - 9, 20, 14, "none", ink, "2 1.5", rx=4))
                parts.append(_t(_C0 + _CW * q, y + 12, want[k][q], 5.6, 600, ink2, "middle"))
        y += 6 if got[k] == want[k] else 14
    scores = sum(a == b for s in "AB" for a, b in zip(RATER_1[s], RATER_2[s]))
    choices = sum(a == b for a, b in zip(got[0], got[1]))
    parts.append(_t(8, y + 14, words_["same"].format(scores=scores, choices=choices), 6.3, 700, loss if off else pred))

    def like(make):
        return off and got == [[make(a, b) for a, b in zip(r["A"], r["B"])] for r in raters]

    note = (_note(w["flipped"], _LOSS_UI) if like(lambda a, b: "B" if a > b else "tie") else
            _note(w["swapped"], _LOSS_UI) if like(lambda a, b: "A" if a > b else "B" if a == b else "tie") else
            _note(w["always"], _LOSS_UI) if like(lambda a, b: "tie" if a == b else "B") else
            _note(w["ties"], _LOSS_UI) if like(lambda a, b: "A" if a > b else "B") else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, prefer) else _note(w["right"]))
    alt = words_["alt_prefer"].format(one=", ".join(got[0]), two=", ".join(got[1]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 22, alt, parts) + note, alt=w["title"])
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

# ======== the exercises ===============================================================================================

def _shown(v) -> str:
    """A value in a check message: a list as the lesson writes code, and anything else as Python writes it."""
    if type(v) is list:
        return check._as_code(v)
    return check._as_python(v)


# exercise 1: penalty, the sum of the weights of the errors of one translation
def _pn(fill: str) -> str:
    return ("def penalty(errors, weights):\n    total = 0\n    for kind, severity in errors:\n"
            f"        total = total + {fill}\n    return total\n")


_PN_START = _pn("...")
_PN = _pn("weights[severity]")
_PN_COUNT = _pn("1")
_PN_MAJOR = _pn('weights["major"]')
_PN_FIXED = _pn('{"minor": 1, "major": 5}[severity]')


# exercise 2: prefer, for each question the better of two answers, or a tie
def _pf(fill: str) -> str:
    return ("def prefer(a, b):\n    choices = []\n    for i in range(len(a)):\n        choice = \"tie\"\n"
            "        if a[i] > b[i]:\n            choice = \"A\"\n"
            f"        if {fill}:\n            choice = \"B\"\n        choices.append(choice)\n    return choices\n")


_PF_START = _pf("...")
_PF = _pf("a[i] < b[i]")
_PF_FLIPPED = _pf("a[i] > b[i]")
_PF_SWAPPED = _pf("a[i] == b[i]")
_PF_ALWAYS = _pf("a[i] != b[i]")
_PF_TIES = _pf("a[i] <= b[i]")

# In the visible cases of penalty, the weights are always those of MQM, so that a function that writes the weights
# into its own code gives the same; the hidden cases have other weights, and the eight translations of the picture.
# The case with a neutral error comes last, so that such a function first gives a wrong number, not a KeyError.
# In the visible cases of prefer, no two scores are the same; the hidden cases have ties, and the two raters of the
# picture.
class _Errors(list):
    """A list of (kind, severity) pairs that a message writes the way the lesson's code does, with double quotes.
    The learner's code gets a plain copy."""

    def __repr__(self):
        return "[" + ", ".join(f'("{a}", "{b}")' for a, b in self) + "]"

    def __deepcopy__(self, memo):
        return list(self)


_MQM = {"minor": 1, "major": 5}
_PN_VISIBLE = [(_Errors([("accuracy", "major"), ("fluency", "minor")]), dict(_MQM)), (_Errors([]), dict(_MQM)),
               (_Errors([("fluency", "minor"), ("style", "minor"), ("terminology", "minor")]), dict(_MQM))]
_PF_VISIBLE = [([5, 2], [3, 4]), ([1, 4, 3], [2, 2, 5]), ([3], [1])]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _kind_key(e: BaseException) -> bool:
    """A KeyError on the kind of an error: the function looked up the kind in the weights."""
    return isinstance(e, KeyError) and len(e.args) == 1 and e.args[0] in KINDS


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "penalty": FunctionBox(
        name="penalty",
        function="penalty",
        start=_PN_START,
        solution=_PN,
        visible=_PN_VISIBLE,
        hidden=[(_Errors(e), dict(WEIGHTS)) for e in ERRORS.values()] + [
            (_Errors([("accuracy", "major"), ("accuracy", "major")]), dict(_MQM)),
            (_Errors([("accuracy", "major"), ("fluency", "minor")]), {"minor": 1, "major": 10}),
            (_Errors([("fluency", "minor"), ("fluency", "minor")]), {"minor": 0.5, "major": 5}),
            (_Errors([("terminology", "major"), ("style", "minor"), ("accuracy", "major")]), {"minor": 2, "major": 3}),
            (_Errors([("style", "neutral"), ("fluency", "minor")]), {"neutral": 0, "minor": 1, "major": 5})],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=penalty_picture,
        mistakes=[
            Mistake("count", wrong=_PN_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the errors, so a "
                       "major error weighs as much as a minor one. Where does the severity of each error come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de fouten, en zo weegt "
                       "een ernstige fout net zo zwaar als een kleine. Waar komt de ernst van elke fout in je "
                       "functie?"),
            Mistake("major", wrong=_PN_MAJOR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives every error the "
                       "weight of a major error. Which weight belongs to the severity of this error?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft elke fout de weight van "
                       "een ernstige fout. Welke weight hoort bij de ernst van deze fout?"),
            Mistake("kind", error=_kind_key,
                    en="With `{call}`, your function stops with a `KeyError`: it looks up the kind of an error in "
                       "`weights`, and `weights` holds a weight for each severity. Which of the two names in the "
                       "`for` line is the severity?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: je functie zoekt de soort van een fout op "
                       "in `weights`, en `weights` heeft een weight voor elke ernst. Welke van de twee namen in de "
                       "`for`-regel is de ernst?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the weight of this error.",
                      "nl": "Vervang de `...` door de weight van deze fout."},
            "arguments": _args_text("errors, weights", {"en": "a list of errors and the weights",
                                                         "nl": "een lijst van fouten en de weights"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function add, for each "
                            "error, the weight that `weights` gives its severity?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je functie bij elke fout de "
                            "weight uit `weights` voor de ernst van de fout op?"},
            "almost": {"en": "Right for the cases the check shows first, which all use the weights of MQM. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Does your function use the "
                             "`weights` it gets?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, allemaal met de weights van "
                             "MQM. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gebruikt je functie de "
                             "`weights` uit de aanroep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which system makes fewer errors, and which "
                              "has the lower penalty?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk systeem maakt minder fouten, en "
                              "welk systeem heeft de lagere penalty?"},
        },
    ),
    "prefer": FunctionBox(
        name="prefer",
        function="prefer",
        start=_PF_START,
        solution=_PF,
        visible=_PF_VISIBLE,
        hidden=[(list(RATER_1["A"]), list(RATER_1["B"])), (list(RATER_2["A"]), list(RATER_2["B"])),
                ([2, 4], [4, 4]), ([], []), ([3, 3, 1], [3, 2, 1]), ([1, 5, 2], [4, 5, 1]), ([0.5], [0.5])],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=prefer_picture,
        mistakes=[
            Mistake("flipped", wrong=_PF_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `\"B\"` when A "
                       "scores higher, since the second `if` asks the same as the first and changes the choice "
                       "again. When is B the better one?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft `\"B\"` als A hoger "
                       "scoort, want de tweede `if` vraagt hetzelfde als de eerste en verandert de keuze weer. "
                       "Wanneer is B de betere?"),
            Mistake("swapped", wrong=_PF_SWAPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `\"B\"` when both "
                       "scores are the same, and `\"tie\"` when B scores higher. When is B the better one?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft `\"B\"` als beide scores "
                       "gelijk zijn, en `\"tie\"` als B hoger scoort. Wanneer is B de betere?"),
            Mistake("always", wrong=_PF_ALWAYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `\"B\"` whenever the "
                       "scores differ, even when A scores higher. When is B the better one?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft `\"B\"` zodra de scores "
                       "verschillen, ook als A hoger scoort. Wanneer is B de betere?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: B scores higher than A on question `i`.",
                      "nl": "Vervang de `...` door een voorwaarde: B scoort bij vraag `i` hoger dan A."},
            "arguments": _args_text("a, b", {"en": "two lists of scores", "nl": "twee lijsten van scores"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give `\"B\"` "
                            "only when the score of B is higher than that of A?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie alleen `\"B\"` als de "
                            "score van B hoger is dan de score van A?"},
            "almost": {"en": "Right for the cases the check shows first, in which no two scores are the same. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. What should two equal scores "
                             "give?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen twee scores gelijk "
                             "zijn. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat moeten twee gelijke "
                             "scores geven?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: on how many questions do the two raters "
                              "choose the same, and how many of their scores are the same?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij hoeveel vragen kiezen de twee "
                              "beoordelaars hetzelfde, en hoeveel scores zijn gelijk?"},
        },
    ),
}

# The lesson is done when these are correct. "method" is the choice question at the end.
REQUIRED = ["penalty", "prefer", "method"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("penalty", _PN_START, "empty", None),
    ("penalty", "", "empty", None),
    ("penalty", _PN, "correct", None),
    ("penalty", _pn("weights.get(severity)"), "correct", None),
    ("penalty", _pn("weights[severity] * 1"), "correct", None),
    ("penalty", _PN_COUNT, "wrong", "count"),
    ("penalty", _pn("len([severity])"), "wrong", "count"),
    ("penalty", _PN_MAJOR, "wrong", "major"),
    ("penalty", _pn("weights['major']"), "wrong", "major"),
    ("penalty", _pn("weights[kind]"), "error", "kind"),
    ("penalty", _PN_FIXED, "almost", None),
    ("penalty", _pn("(5 if severity == \"major\" else 1)"), "almost", None),
    ("penalty", _pn("weights[\"minor\"] * 2"), "wrong", None),
    ("penalty", _pn("weights[severity"), "error", None),
    ("penalty", _PN.replace("def penalty(errors, weights):", "def penalty(errors):"), "error", "arguments"),
    ("penalty", _PN.replace("    return total", "    if total == -1:\n        return total"), "wrong", "unreached"),
    ("penalty", _PN.replace("    return total", "    found = total"), "wrong", "no-return"),
    ("penalty", _PN.replace("    return total", "    print(total)"), "wrong", "prints"),
    ("penalty", _PN.replace("    return total", "    more = ...\n    return total"), "wrong", "dots-left"),
    ("penalty", "x = 1\n", "wrong", "no-function"),
    ("prefer", _PF_START, "empty", None),
    ("prefer", "", "empty", None),
    ("prefer", _PF, "correct", None),
    ("prefer", _pf("b[i] > a[i]"), "correct", None),
    ("prefer", _pf("a[i] - b[i] < 0"), "correct", None),
    ("prefer", _PF_FLIPPED, "wrong", "flipped"),
    ("prefer", _pf("b[i] < a[i]"), "wrong", "flipped"),
    ("prefer", _PF_SWAPPED, "wrong", "swapped"),
    ("prefer", _pf("b[i] == a[i]"), "wrong", "swapped"),
    ("prefer", _PF_ALWAYS, "wrong", "always"),
    ("prefer", _pf("b[i] != a[i]"), "wrong", "always"),
    ("prefer", _PF_TIES, "almost", None),
    ("prefer", _pf("b[i] >= a[i]"), "almost", None),
    ("prefer", _pf("a[i] < 3"), "wrong", None),
    ("prefer", _pf("a[i] < b[i"), "error", None),
    ("prefer", _PF.replace("def prefer(a, b):", "def prefer(a):"), "error", "arguments"),
    ("prefer", _PF.replace("    return choices", "    if choices == -1:\n        return choices"), "wrong",
     "unreached"),
    ("prefer", _PF.replace("    return choices", "    found = choices"), "wrong", "no-return"),
    ("prefer", _PF.replace("    return choices", "    print(choices)"), "wrong", "prints"),
    ("prefer", _PF.replace("    return choices", "    more = ...\n    return choices"), "wrong", "dots-left"),
    ("prefer", "x = 1\n", "wrong", "no-function"),
]
