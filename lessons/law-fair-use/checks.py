"""Checks of the lesson law-fair-use: runs gives every run of n words in a row of a text; shared counts how many runs of
n words of an output are also in a source text; longest_run gives the length of the longest run of words that an output
and a source have in common, as a measure of how much the output copies word for word.

Sources, read on 2 December 2026. This lesson is not legal advice, and the rulings can still change on appeal.
- 17 U.S.C. § 107, as published on govinfo (United States Code, 2024 edition). A fair use, "for purposes such as
  criticism, comment, news reporting, teaching (including multiple copies for classroom use), scholarship, or research,
  is not an infringement of copyright." The four factors: "the purpose and character of the use, including whether such
  use is of a commercial nature or is for nonprofit educational purposes;", "the nature of the copyrighted work;", "the
  amount and substantiality of the portion used in relation to the copyrighted work as a whole; and" and "the effect of
  the use upon the potential market for or value of the copyrighted work."
- Bartz v. Anthropic, No. C 24-05417 WHA, United States District Court for the Northern District of California, Order
  on Fair Use, filed on 23 June 2025, Judge William Alsup (the order on govinfo, and the summary of White & Case of 9
  July 2025). The authors Andrea Bartz, Charles Graeber and Kirk Wallace Johnson sued over books used to train Claude.
  The order: "the use of the books at issue to train Claude and its precursors was exceedingly transformative", and
  scanning print books that Anthropic bought was fair use too: "Anthropic purchased its print copies fair and square."
  But "Anthropic had no entitlement to use pirated copies for its central library." and "Creating a permanent,
  general-purpose library was not itself a fair use excusing Anthropic's piracy." The library held 196,640 books of
  Books3, at least five million copies from LibGen and at least two million from PiLiMi: "Anthropic thereby pirated over
  seven million copies of books". About outputs: "Authors do not allege that any infringing copy of their works was or
  would ever be provided to users". The settlement, as reported by the Authors Guild (21 July 2026) and Polsinelli (31
  July 2026): final approval on 20 July 2026 by Judge Araceli Martínez-Olguín, 1.5 billion dollars for about 482,000
  works, about 3,000 dollars per work; Anthropic must destroy the files from LibGen and PiLiMi; and "Claims based on AI
  outputs are not released, and neither are any claims of any kind about future conduct."
- Kadrey v. Meta, No. 23-cv-03417, United States District Court for the Northern District of California, 25 June 2025,
  Judge Vince Chhabria, as summarized by the US Copyright Office in its Fair Use Index, and by White & Case and
  Polsinelli. Meta downloaded books from "shadow libraries" and trained Llama on them; the use was "highly
  transformative", and "Llama did not output a meaningful amount of Plaintiffs’ works in response to user prompts." The
  holding: "absent evidence of market dilution, “on balance” the factors favored fair use and Meta was entitled to
  summary judgment." Harm to the market by a flood of similar works was "potentially cognizable and “highly relevant”"
  but "insufficiently pleaded in this case." White & Case: the judge wrote that Judge Alsup was "blowing off the most
  important factor in the fair use analysis", the effect on the market. Polsinelli: in March 2026, the authors were
  allowed to add a claim about sharing the books through BitTorrent while downloading them, and that part of the case
  goes on.
- Thomson Reuters v. ROSS Intelligence, Court of Appeals for the Third Circuit, decision of 29 September 2026, as
  reported by LawNext (read for the lesson law-copyright-lawsuits), for the quick check: the court called it "no more
  than an ordinary copyright case", and "ROSS's AI was not a generative AI, meaning it would not create any new
  expression;".

SOURCE is a short text made up by the course, and OUTPUTS are five outputs made up by the course as if a model gave
them for SOURCE: no model wrote them. The texts are lowercase and without punctuation, so that `.split()` gives the
words. The pictures show the learner's text with html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-fair-use"
LANGS = ("en", "nl")

# a short text made up by the course, lowercase and without punctuation
SOURCE = ("the old lighthouse keeper climbed the stairs every night to light the lamp and every night the ships passed "
          "safely along the rocky coast until a winter storm broke the glass and the light went out")

# five outputs made up by the course as if a model gave them: no model wrote them
OUTPUTS = [
    "the old lighthouse keeper climbed the stairs every night to light the lamp for the sailors",
    "the ships passed safely along the coast at night",
    "a quiet keeper climbed the stairs every night to light the lamp",
    "waves rolled over sandy beaches",
    "the ships passed the ships passed safely",
]


def runs(text, n):
    words = text.split()
    return [words[i:i + n] for i in range(len(words) - n + 1)]


def shared(output, source, n):
    return len([run for run in runs(output, n) if run in runs(source, n)])


def longest_run(output, source):
    n = 0
    while shared(output, source, n + 1) > 0:
        n = n + 1
    return n


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "source_words": len(SOURCE.split()),
        "output_words": [len(o.split()) for o in OUTPUTS],
        "runs_2": len(runs(SOURCE, 2)),
        "runs_5": len(runs(SOURCE, 5)),
        "shared_3": [shared(o, SOURCE, 3) for o in OUTPUTS],
        "shared_5": [shared(o, SOURCE, 5) for o in OUTPUTS],
        "longest": [longest_run(o, SOURCE) for o in OUTPUTS],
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


# ======== the picture of the idea =====================================================================================

IDEA_TEXT = {
    "en": {
        "title": "Fair use: four factors, two judges",
        "caption": "in the US, as of 2 December 2026",
        "bands": [("The four factors (17 U.S.C. § 107)", [
                      "1  the purpose and character of the use",
                      "2  the nature of the copyrighted work",
                      "3  how much is used, compared with the whole work",
                      "4  the effect on the market for the original"]),
                  ("Bartz v. Anthropic (23 June 2025)", [
                      "training Claude on books: fair use",
                      "scanning print books it bought: fair use",
                      "keeping pirated copies in a library: not fair use"]),
                  ("Kadrey v. Meta (25 June 2025)", [
                      "training Llama on books: fair use",
                      "no evidence of harm to the market for the books",
                      "Llama gave back no meaningful amount of them"]),
                  ("Output that copies", [
                      "at issue in neither ruling: a claim of its own",
                      "measured here by the longest run of words copied"])],
        "alt": "Fair use: four factors, two judges, in the US, as of 2 December 2026. The four factors, 17 U.S.C. "
               "section 107: 1, the purpose and character of the use; 2, the nature of the copyrighted work; 3, how "
               "much is used, compared with the whole work; 4, the effect on the market for the original. Bartz v. "
               "Anthropic, 23 June 2025: training Claude on books, fair use; scanning print books it bought, fair "
               "use; keeping pirated copies in a library, not fair use. Kadrey v. Meta, 25 June 2025: training Llama "
               "on books, fair use; no evidence of harm to the market for the books; Llama gave back no meaningful "
               "amount of them. Output that copies: at issue in neither ruling, a claim of its own; measured here by "
               "the longest run of words copied.",
    },
    "nl": {
        "title": "Fair use: vier factoren, twee rechters",
        "caption": "in de VS, stand op 2 december 2026",
        "bands": [("De vier factoren (17 U.S.C. § 107)", [
                      "1  het doel en de aard van het gebruik",
                      "2  de aard van het beschermde werk",
                      "3  hoeveel er gebruikt is, tegenover het hele werk",
                      "4  het effect op de markt voor het origineel"]),
                  ("Bartz tegen Anthropic (23 juni 2025)", [
                      "Claude trainen op boeken: fair use",
                      "zelf gekochte boeken scannen: fair use",
                      "illegaal gedownloade kopieën bewaren: geen fair use"]),
                  ("Kadrey tegen Meta (25 juni 2025)", [
                      "Llama trainen op boeken: fair use",
                      "geen bewijs van schade aan de markt voor de boeken",
                      "Llama gaf geen betekenisvol deel van de boeken terug"]),
                  ("Output die kopieert", [
                      "in geen van beide uitspraken aan de orde: een eigen claim",
                      "hier gemeten met de langste gekopieerde reeks woorden"])],
        "alt": "Fair use: vier factoren, twee rechters, in de VS, stand op 2 december 2026. De vier factoren, 17 "
               "U.S.C. sectie 107: 1, het doel en de aard van het gebruik; 2, de aard van het beschermde werk; 3, "
               "hoeveel er gebruikt is, tegenover het hele werk; 4, het effect op de markt voor het origineel. Bartz "
               "tegen Anthropic, 23 juni 2025: Claude trainen op boeken, fair use; zelf gekochte boeken scannen, fair "
               "use; illegaal gedownloade kopieën bewaren, geen fair use. Kadrey tegen Meta, 25 juni 2025: Llama "
               "trainen op boeken, fair use; geen bewijs van schade aan de markt voor de boeken; Llama gaf geen "
               "betekenisvol deel van de boeken terug. Output die kopieert: in geen van beide uitspraken aan de orde, "
               "een eigen claim; hier gemeten met de langste gekopieerde reeks woorden.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """The four factors of fair use, and how two judges weighed training on books in June 2025. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top = _BTOP
    for head, lines in w["bands"]:
        h = _band_height(lines)
        parts += [_rect(8, top, 314, h, "var(--ea-page)", ink3, rx=4), _t(16, top + 15, head, 10, 700, ink)]
        for j, line in enumerate(lines):
            parts.append(_t(16, top + 28 + 11 * j, line, 9, 500, ink2))
        top += h + _BGAP
    return _svg(top, w["alt"], parts)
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
        "runs": {
            "title": "Your runs on one sentence",
            "intro": "The eight words of a sentence from `C.SOURCE`, each with its place, and under them each run of 3 "
                     "words that your `runs` gives, at the place where the run starts.",
            "none": "Here come the runs, once `runs(text, n)` gives back a list with a list of words for each run.",
            "right": "Right: 8 words give 6 runs of 3 words, 8 − 3 + 1, and each run starts one word further on.",
            "off": "The runs with a dashed line differ from what the course gives: run number `i` holds the 3 words "
                   "from place `i` on.",
            "short": "Your last runs have fewer than 3 words: your `range` goes on too far. At which place does the "
                     "last full run start?",
            "missing": "Your function misses runs at the end: the last run starts at place 5, with `the rocky coast`. "
                       "How far should your `range` go?",
            "elsewhere": "Right for this sentence with runs of 3 words, but not for the other cases of the check. Does "
                         "your `range` use `n`, and not a fixed number?",
        },
        "shared": {
            "title": "Your shared on the five outputs",
            "intro": "A row for each output of `C.OUTPUTS`: the track holds all its runs of 3 words, and the bar the "
                     "runs that are in `C.SOURCE` too, by your `shared`.",
            "none": "Here comes a bar for each output, once `shared(output, source, n)` gives back a number.",
            "right": "Right: the first output shares 11 of its 14 runs of 3 words with the source, the second 4 of 7, "
                     "and the fourth none. The last one repeats `the ships passed`, and that run counts twice.",
            "off": "The bars with a dashed line differ from what the course gives: count the runs of the output that "
                   "are in the source too.",
            "all": "Your bars fill the whole track: your function counts every run of the output, copied or not. How "
                   "do you keep only the runs that are in the source?",
            "reverse": "Your count for the last output is 2, and it should be 3: the output repeats `the ships "
                       "passed`, and each place counts. Does your function go through the runs of the output, and not "
                       "those of the source?",
            "elsewhere": "Right for these five outputs with runs of 3 words, but not for the other cases of the check. "
                         "Does your function use `n`, and not a fixed number?",
        },
        "longest_run": {
            "title": "Your longest_run on the five outputs",
            "intro": "Each output of `C.OUTPUTS`, with your `longest_run` in the box. The words with a wash are a run "
                     "of that length that the output shares with `C.SOURCE`.",
            "none": "Here come the outputs with your numbers, once `longest_run(output, source)` gives back a whole "
                    "number.",
            "right": "Right: the first output copies 13 words in a row, and the third 10, after two words of its own. "
                     "The fourth output copies nothing.",
            "off": "The boxes with a dashed line differ from what the course gives: how many words in a row does the "
                   "output share with the source at most?",
            "one_more": "Each of your numbers is one more than the course's: your `while` checks `n`, while the next "
                        "round needs a shared run of `n + 1` words.",
            "start": "Your function only looks at the start of an output: the third output starts with `a quiet`, and "
                     "then copies 10 words. Does your `while` use `shared`?",
            "elsewhere": "Right for these five outputs, but not for the other cases of the check. Does your `while` "
                         "use `output` and `source`, and not a fixed number?",
        },
        "yours": {"runs": "yours: runs(text, 3)", "shared": "yours: shared(output, C.SOURCE, 3)",
                  "longest_run": "yours: longest run"},
        "output": "output {k}",
        "of": "{n} of {m}",
        "missing": "missing",
        "counts": "{n} runs",
        "alt": {"runs": "Your runs on one sentence, with runs of 3 words: {rows}.",
                "shared": "Your shared on the five outputs, with runs of 3 words: {rows}.",
                "longest_run": "Your longest_run on the five outputs: {rows}."},
    },
    "nl": {
        "runs": {
            "title": "Je runs op één zin",
            "intro": "De acht woorden van een zin uit `C.SOURCE`, elk met een plaatsnummer, en daaronder elke reeks "
                     "van 3 woorden uit je `runs`, op de plaats waar de reeks begint.",
            "none": "Hier komen de reeksen, zodra `runs(text, n)` een lijst teruggeeft met voor elke reeks een lijst "
                    "woorden.",
            "right": "Goed: 8 woorden geven 6 reeksen van 3 woorden, 8 − 3 + 1, en elke reeks begint één woord "
                     "verder.",
            "off": "De reeksen met een stippellijn wijken af van wat de course geeft: reeks nummer `i` bevat de 3 "
                   "woorden vanaf plaats `i`.",
            "short": "Je laatste reeksen hebben minder dan 3 woorden: je `range` gaat te ver door. Op welke plaats "
                     "begint de laatste volle reeks?",
            "missing": "Je functie mist reeksen aan het eind: de laatste reeks begint op plaats 5, met `the rocky "
                       "coast`. Hoe ver hoort je `range` te gaan?",
            "elsewhere": "Goed voor deze zin met reeksen van 3 woorden, maar niet voor de andere gevallen van de check. "
                         "Gebruikt je `range` de naam `n`, en geen vast getal?",
        },
        "shared": {
            "title": "Je shared op de vijf outputs",
            "intro": "Een rij voor elke output van `C.OUTPUTS`: de baan bevat alle reeksen van 3 woorden van de "
                     "output, en de balk de reeksen uit je `shared` met een plek in `C.SOURCE`.",
            "none": "Hier komt een balk voor elke output, zodra `shared(output, source, n)` een getal teruggeeft.",
            "right": "Goed: de eerste output deelt 11 van de 14 reeksen van 3 woorden met de bron, de tweede 4 van de "
                     "7, en de vierde geen enkele. De laatste herhaalt `the ships passed`, en deze reeks telt twee "
                     "keer.",
            "off": "De balken met een stippellijn wijken af van wat de course geeft: tel de reeksen van de output met "
                   "een plek in de bron.",
            "all": "Je balken vullen de hele baan: je functie telt elke reeks van de output, gekopieerd of niet. Hoe "
                   "houd je alleen de reeksen over met een plek in de bron?",
            "reverse": "Je telling voor de laatste output is 2, en het moet 3 zijn: de output herhaalt `the ships "
                       "passed`, en elke plaats telt. Loopt je functie door de reeksen van de output, en niet door de "
                       "reeksen van de bron?",
            "elsewhere": "Goed voor deze vijf outputs met reeksen van 3 woorden, maar niet voor de andere gevallen van "
                         "de check. Gebruikt je functie de naam `n`, en geen vast getal?",
        },
        "longest_run": {
            "title": "Je longest_run op de vijf outputs",
            "intro": "Elke output van `C.OUTPUTS`, met je `longest_run` in het vakje. De gekleurde woorden vormen een "
                     "reeks van deze lengte, gedeeld met `C.SOURCE`.",
            "none": "Hier komen de outputs met je getallen, zodra `longest_run(output, source)` een geheel getal "
                    "teruggeeft.",
            "right": "Goed: de eerste output kopieert 13 woorden op een rij, en de derde 10, na twee eigen woorden. De "
                     "vierde output kopieert niets.",
            "off": "De vakjes met een stippellijn wijken af van wat de course geeft: hoeveel woorden op een rij deelt "
                   "de output ten hoogste met de bron?",
            "one_more": "Elk getal van je functie is één te groot: je `while` controleert `n`, en de volgende ronde "
                        "vraagt om een gedeelde reeks van `n + 1` woorden.",
            "start": "Je functie kijkt alleen naar het begin van een output: de derde output begint met `a quiet`, en "
                     "kopieert daarna 10 woorden. Gebruikt je `while` de functie `shared`?",
            "elsewhere": "Goed voor deze vijf outputs, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "`while` de namen `output` en `source`, en geen vast getal?",
        },
        "yours": {"runs": "jouw antwoord: runs(text, 3)", "shared": "jouw antwoord: shared(output, C.SOURCE, 3)",
                  "longest_run": "jouw antwoord: langste reeks"},
        "output": "output {k}",
        "of": "{n} van {m}",
        "missing": "ontbreekt",
        "counts": "{n} reeksen",
        "alt": {"runs": "Je runs op één zin, met reeksen van 3 woorden: {rows}.",
                "shared": "Je shared op de vijf outputs, met reeksen van 3 woorden: {rows}.",
                "longest_run": "Je longest_run op de vijf outputs: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
PICTURE_TEXT = "the ships passed safely along the rocky coast"   # a sentence of SOURCE, for the picture of runs
PICTURE_N = 3                                                   # the run length in the pictures of runs and shared


def _as_runs(v):
    """A list of runs as a list of lists of words, or None when it is not one: a run may be a list or a tuple."""
    if not isinstance(v, list) or not all(isinstance(r, (list, tuple)) for r in v):
        return None
    return [list(r) for r in v]


def _same_runs(a, b) -> bool:
    """The same runs, in the same order, whether a run is a list or a tuple; anything else compares as a value."""
    ra, rb = _as_runs(a), _as_runs(b)
    if ra is None or rb is None:
        return check.same_value(a, b)
    return ra == rb


def _whole(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def _elsewhere(seen, fn, course, compare) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(compare(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


_CW = 5.7   # the width of one character of the code font at 9.5 px


def _word_boxes(words: list, x0: float, gap: float = 5.0, pad: float = 3.0) -> list:
    """(x, width) of each word in a row of words set in the code font at 9.5 px."""
    out, x = [], x0
    for word in words:
        w = len(word) * _CW + 2 * pad
        out.append((x, w))
        x += w + gap
    return out


def runs_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["runs"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(PICTURE_TEXT, PICTURE_N))
    mine = _as_runs(got)
    if mine is None or not all(all(isinstance(x, str) for x in r) for r in mine):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    words = PICTURE_TEXT.split()
    want = runs(PICTURE_TEXT, PICTURE_N)
    pred, loss, ink, ink2, ink3 = _COLORS
    boxes = _word_boxes(words, 10.0)
    parts = []
    for i, (word, (x, bw)) in enumerate(zip(words, boxes)):
        parts += [_rect(x, 22, bw, 15, "var(--ea-page)", ink3, rx=2),
                  _t(x + bw / 2, 33, word, 9.5, 600, ink, "middle", _MONO),
                  _t(x + bw / 2, 47, str(i), 8, 500, ink2, "middle")]
    off = mine != want
    y = 56.0
    alt_rows = []
    for k, run_ in enumerate(mine[:12]):
        right_ = k < len(want) and run_ == want[k]
        x = boxes[min(k, len(boxes) - 1)][0] if k < len(boxes) else boxes[-1][0]
        text_ = " ".join(run_) if run_ else "[]"
        bw = max(len(text_) * _CW + 6, 14)
        bw = min(bw, 322 - x)
        parts.append(_rect(x, y, bw, 14, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                           pred if right_ else loss, rx=2))
        if not right_:
            parts.append(_rect(x - 2, y - 2, bw + 4, 18, "none", ink, "2 1.5", rx=3))
        parts.append(_t(x + 3, y + 10.5, text_, 9.5, 600, pred if right_ else loss, "start", _MONO))
        alt_rows.append(text_)
        y += 18
    parts.insert(0, _t(322, 11, words_["yours"]["runs"], 10.5, 700, loss if off else pred, "end"))
    parts.append(_t(322, y + 10, words_["counts"].format(n=len(mine)), 10, 700, loss if off else pred, "end"))
    y += 16
    if off:
        if len(mine) > len(want) and mine[:len(want)] == want:
            note = _note(w["short"], _LOSS_UI)
        elif len(mine) < len(want) and want[:len(mine)] == mine:
            note = _note(w["missing"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, runs, _same_runs):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["runs"].format(rows=", ".join(alt_rows) or "[]")
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


def _short(text_: str, size: int = 34) -> str:
    """The start of a text, cut at a word, with … when it goes on."""
    if len(text_) <= size:
        return text_
    return text_[:size].rsplit(" ", 1)[0] + " …"


_SX, _SW = 10.0, 196.0   # the track of each bar in the picture of shared: its left side and its widest width


def shared_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["shared"]
    fn = _fn(seen)
    got = [] if fn is not None else None
    for o in OUTPUTS:
        if got is None:
            break
        v = _call(lambda o=o: fn(o, SOURCE, PICTURE_N))
        got = got + [v] if _whole(v) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [shared(o, SOURCE, PICTURE_N) for o in OUTPUTS]
    totals = [len(runs(o, PICTURE_N)) for o in OUTPUTS]
    widest = max(totals)
    off = got != want
    parts, alt_rows = [], []
    y = 22.0
    for k, (o, mine, total) in enumerate(zip(OUTPUTS, got, totals)):
        right_ = mine == want[k]
        label = words_["output"].format(k=k + 1)
        parts += [_t(10, y + 9, label, 9, 700, ink), _t(62, y + 9, _short(o, 44), 9, 500, ink2, "start", _MONO)]
        track = _SW * total / widest
        parts.append(_rect(_SX, y + 14, track, 10, "none", ink3, rx=2))
        bar = track * max(0, min(mine, total)) / max(total, 1)
        parts.append(_rect(_SX, y + 14, bar, 10, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                           pred if right_ else loss, rx=2))
        if not right_:
            parts.append(_rect(_SX - 2.5, y + 11.5, _SW + 5, 15, "none", ink, "2 1.5", rx=3))
        shown = words_["of"].format(n=mine, m=total)
        parts.append(_t(322, y + 22, shown, 9.5, 700, pred if right_ else loss, "end"))
        alt_rows.append(f"{label}: {shown}")
        y += 34
    parts.insert(0, _t(322, 11, words_["yours"]["shared"], 10.5, 700, loss if off else pred, "end"))
    if off:
        reverse = [len([r for r in runs(SOURCE, PICTURE_N) if r in runs(o, PICTURE_N)]) for o in OUTPUTS]
        if got == totals:
            note = _note(w["all"], _LOSS_UI)
        elif got == reverse:
            note = _note(w["reverse"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, shared, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["shared"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


def _found_at(words: list, size: int) -> int | None:
    """The first place in words where a run of size words starts that SOURCE has too, or None."""
    if size < 1 or size > len(words):
        return None
    source_runs = runs(SOURCE, size)
    return next((i for i in range(len(words) - size + 1) if words[i:i + size] in source_runs), None)


def _lines(words: list, width: float) -> list:
    """The words over lines of at most width, as lists of (place, word, x)."""
    lines, line, x = [], [], 0.0
    for i, word in enumerate(words):
        w = len(word) * _CW
        if line and x + w > width:
            lines.append(line)
            line, x = [], 0.0
        line.append((i, word, x))
        x += w + _CW
    return lines + [line] if line else lines


def longest_run_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["longest_run"]
    fn = _fn(seen)
    got = [] if fn is not None else None
    for o in OUTPUTS:
        if got is None:
            break
        v = _call(lambda o=o: fn(o, SOURCE))
        got = got + [v] if _whole(v) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [longest_run(o, SOURCE) for o in OUTPUTS]
    off = got != want
    parts, alt_rows = [], []
    y = 22.0
    for k, (o, mine) in enumerate(zip(OUTPUTS, got)):
        right_ = mine == want[k]
        words = o.split()
        at = _found_at(words, mine)
        lit = set(range(at, at + mine)) if at is not None else set()
        lines = _lines(words, 236)
        parts.append(_t(10, y + 9, words_["output"].format(k=k + 1), 9, 700, ink))
        for j, line in enumerate(lines):
            ly = y + 14 + 14 * j
            places = {i for i, _, _ in line}
            wash = "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)"
            for i, word, x in line:
                if i in lit:   # the wash runs on over the space when the next word on this line is lit too
                    space = _CW if i + 1 in lit and i + 1 in places else 0
                    parts.append(_rect(10 + x - 1.5, ly, len(word) * _CW + 3 + space, 12, wash, "none", rx=1))
                parts.append(_t(10 + x, ly + 9.5, word, 9.5, 500, ink, "start", _MONO))
        parts += _row_box(282, y + 12, 40, 16, right_, str(mine))
        alt_rows.append(f"{words_['output'].format(k=k + 1)}: {mine}")
        y += 18 + 14 * len(lines) + 6
    parts.insert(0, _t(322, 11, words_["yours"]["longest_run"], 10.5, 700, loss if off else pred, "end"))
    if off:
        start = [_start_run(o) for o in OUTPUTS]
        if got == [x + 1 for x in want]:
            note = _note(w["one_more"], _LOSS_UI)
        elif got == start:
            note = _note(w["start"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, longest_run, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["longest_run"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


def _start_run(output: str) -> int:
    """How many words from the start of output SOURCE has in a row: what a function gives that only looks at the
    start."""
    words, n = output.split(), 0
    while n < len(words) and words[:n + 1] in runs(SOURCE, n + 1):
        n += 1
    return n


def _row_box(x: float, y: float, w: float, h: float, right_: bool, text_: str) -> list:
    """The learner's number in a small box: in the color of the learner's answer when it is the course's, in the color
    of a mistake with a dashed box around it when it is not."""
    pred, loss, ink = _COLORS[:3]
    out = [_rect(x, y, w, h, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)", pred if right_ else loss,
                 rx=2)]
    if not right_:
        out.append(_rect(x - 2.5, y - 2.5, w + 5, h + 5, "none", ink, "2 1.5", rx=3))
    out.append(_t(x + w / 2, y + h / 2 + 3.6, text_, 10, 700, pred if right_ else loss, "middle"))
    return out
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

class Named:
    """A text of the lesson's, written in the check's messages by its name, such as C.SOURCE; the learner's function
    gets the text itself."""

    def __init__(self, text_: str, name: str):
        self.text, self.name = text_, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.text


_SRC = Named(SOURCE, "C.SOURCE")
_OUT = [Named(o, f"C.OUTPUTS[{k}]") for k, o in enumerate(OUTPUTS)]


# exercise 1: runs, every run of n words in a row
def _rn(fill: str) -> str:
    return f"def runs(text, n):\n    words = text.split()\n    return {fill}\n"


_RN_START = _rn("...")
_RN = _rn("[words[i:i + n] for i in range(len(words) - n + 1)]")
_RN_RETURN = "    return [words[i:i + n] for i in range(len(words) - n + 1)]\n"
_RN_TWO = _rn("[words[i:i + n] for i in range(len(words) - 1)]")
_RN_TAIL = _rn("[words[i:i + n] for i in range(len(words))]")
_RN_LAST = _rn("[words[i:i + n] for i in range(len(words) - n)]")
_RN_END = _rn("[words[i:n] for i in range(len(words) - n + 1)]")
_RN_LETTERS = _rn("[text[i:i + n] for i in range(len(text) - n + 1)]")
_RN_WORDS = _rn("[words[i] for i in range(len(words) - n + 1)]")


# exercise 2: shared, how many runs of n words of the output are in the source too
def _sh(fill: str) -> str:
    return f"def shared(output, source, n):\n    return {fill}\n"


_SH_START = _sh("...")
_SH = _sh("len([run for run in runs(output, n) if run in runs(source, n)])")
_SH_RETURN = "    return len([run for run in runs(output, n) if run in runs(source, n)])\n"
_SH_REVERSED = _sh("len([run for run in runs(source, n) if run in runs(output, n)])")
_SH_ALL = _sh("len(runs(output, n))")
_SH_LIST = _sh("[run for run in runs(output, n) if run in runs(source, n)]")
_SH_NOT = _sh("len([run for run in runs(output, n) if run not in runs(source, n)])")
_SH_FIXED = _sh("len([run for run in runs(output, 3) if run in runs(source, 3)])")
_SH_WORDS = _sh("len([word for word in output.split() if word in source.split()])")


# exercise 3: longest_run, the length of the longest run of words that the output and the source share
def _lr(fill: str) -> str:
    return f"def longest_run(output, source):\n    n = 0\n    while {fill}:\n        n = n + 1\n    return n\n"


_LR_START = _lr("...")
_LR = _lr("shared(output, source, n + 1) > 0")
_LR_WHILE = "    while shared(output, source, n + 1) > 0:\n"
_LR_START_ONLY = _lr("output.split()[:n + 1] in runs(source, n + 1)")
_LR_ONE_MORE = _lr("shared(output, source, n) > 0")
_LR_TWO = _lr("shared(output, source, n + 1) > 1")

# In the visible cases of runs, every run has 2 words, so that a range up to len(words) - 1 gives the same; the hidden
# cases have runs of 1, 3, 4 and 5 words. In the visible cases of shared, no shared run is twice in the output or in
# the source, so that going through the runs of the source gives the same; the hidden cases have an output that
# repeats a run, and runs of 1 word, where "the" is in the source seven times. In the visible cases of longest_run, both
# outputs start with the words they copy, so that only looking at the start of the output gives the same; the hidden
# cases have an output that copies from its third word on, and one that repeats a run before it copies the longest.


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "runs": FunctionBox(
        name="runs",
        function="runs",
        start=_RN_START,
        solution=_RN,
        visible=[("every night the ships", 2), ("light the lamp", 2)],
        hidden=[("every night the ships", 3), ("light the lamp", 1), ("light the lamp", 3), ("light the lamp", 4),
                (_SRC, 5)],
        compare=_same_runs,
        first=[_DOTS],
        picture=runs_picture,
        mistakes=[
            Mistake("tail", wrong=_RN_TAIL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your last runs have fewer than `n` words, "
                       "since your `range` goes on to the last word. At which place does the last run of `n` words "
                       "start?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je laatste reeksen hebben minder dan `n` "
                       "woorden, want je `range` gaat door tot het laatste woord. Op welke plaats begint de laatste "
                       "reeks van `n` woorden?"),
            Mistake("last", wrong=_RN_LAST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function misses the last run. A text "
                       "of 4 words has 3 runs of 2 words: how many runs of `n` words does a text of `len(words)` words "
                       "have?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie mist de laatste reeks. Een tekst "
                       "van 4 woorden heeft 3 reeksen van 2 woorden: hoeveel reeksen van `n` woorden heeft een tekst "
                       "van `len(words)` woorden?"),
            Mistake("slice-end", wrong=_RN_END,
                    en="`{call}` gives `{got}`, and it should give `{want}`: each slice of yours stops at place `n`, "
                       "so the runs get shorter. A run from place `i` on stops `n` places further: where is that?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elke slice van je functie stopt bij plaats "
                       "`n`, en zo worden de reeksen steeds korter. Een reeks vanaf plaats `i` stopt `n` plaatsen "
                       "verder: waar is dat?"),
            Mistake("letters", wrong=_RN_LETTERS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function cuts the text into letters. "
                       "The words are in `words`: can you slice that list?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie knipt de tekst in letters. De "
                       "woorden staan in `words`: kun je deze lijst slicen?"),
            Mistake("words", wrong=_RN_WORDS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives one word for each "
                       "place, and a run is a list of `n` words. Which slice gives the `n` words from place `i` on?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft één woord per plaats, en "
                       "een reeks is een lijst van `n` woorden. Welke slice geeft de `n` woorden vanaf plaats `i`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a list that holds, for each place `i`, the `n` words of `words` "
                            "from place `i` on.",
                      "nl": "Vervang de `...` door een lijst met voor elke plaats `i` de `n` woorden van `words` vanaf "
                            "plaats `i`."},
            "arguments": _args_text("text, n", {"en": "a text and a number", "nl": "een tekst en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give, for each "
                            "place where a run of `n` words fits, the `n` words from that place on?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie voor elke plaats waar "
                            "een reeks van `n` woorden past de `n` woorden vanaf deze plaats?"},
            "almost": {"en": "Right for the cases the check shows first, with runs of 2 words. But `{call}` gives "
                             "`{got}`, and it should give `{want}`. Does your `range` use `n`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met reeksen van 2 woorden. Maar "
                             "`{call}` geeft `{got}`, en het moet `{want}` zijn. Gebruikt je `range` de naam `n`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many runs of 3 words do 8 words give?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel reeksen van 3 woorden geven 8 "
                              "woorden?"},
        },
    ),
    "shared": FunctionBox(
        name="shared",
        function="shared",
        start=_SH_START,
        solution=_SH,
        visible=[(_OUT[0], _SRC, 3), (_OUT[1], _SRC, 2)],
        hidden=[(_OUT[4], _SRC, 3), (_OUT[0], _SRC, 1), (_OUT[2], _SRC, 5), (_OUT[3], _SRC, 2),
                ("light the lamp", "the lamp and the light", 2)],
        names={"runs": runs},
        first=[_DOTS],
        picture=shared_picture,
        mistakes=[
            Mistake("all", wrong=_SH_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts every run of the "
                       "output, copied or not. How do you keep only the runs that are in the runs of `source` too?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt elke reeks van de output, "
                       "gekopieerd of niet. Hoe houd je alleen de reeksen over met een plek in de reeksen van "
                       "`source`?"),
            Mistake("list", wrong=_SH_LIST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the shared runs "
                       "themselves, and the check asks how many there are. Which function counts the items of a list?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de gedeelde reeksen zelf, "
                       "en de check vraagt hoeveel het er zijn. Welke functie telt de items van een lijst?"),
            Mistake("not-in", wrong=_SH_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the runs that are "
                       "not in the source, the opposite of the copied ones. What do you write after `if run`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de reeksen zonder plek in "
                       "de bron, het omgekeerde van de gekopieerde reeksen. Wat schrijf je na `if run`?"),
            Mistake("fixed", wrong=_SH_FIXED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function always takes runs of 3 "
                       "words. The check gives the length in `n`: how do you use it?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie neemt altijd reeksen van 3 "
                       "woorden. De check geeft de lengte mee in `n`: hoe gebruik je deze lengte?"),
            Mistake("words", wrong=_SH_WORDS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts shared words one at "
                       "a time, and the check asks for runs of `n` words. Which function of Exercise 1 gives them?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt gedeelde woorden een voor "
                       "een, en de check vraagt om reeksen van `n` woorden. Welke functie uit Oefening 1 geeft deze "
                       "reeksen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the number of runs of `n` words of `output` that are in the runs "
                            "of `n` words of `source` too.",
                      "nl": "Vervang de `...` door het aantal reeksen van `n` woorden van `output` met een plek in de "
                            "reeksen van `n` woorden van `source`."},
            "arguments": _args_text("output, source, n", {"en": "two texts and a number",
                                                          "nl": "twee teksten en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function count the runs of "
                            "`n` words of `output` that are in the runs of `source` too?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je functie de reeksen van `n` "
                            "woorden van `output` met een plek in de reeksen van `source`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no run is there twice. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. Each place in the output where a copied run "
                             "starts counts: which text does your function go through?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen reeks twee keer "
                             "voorkomt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Elke plaats in de "
                             "output waar een gekopieerde reeks begint telt: door welke tekst loopt je functie?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many runs of 3 words does the first output "
                              "share with the source?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel reeksen van 3 woorden deelt de "
                              "eerste output met de bron?"},
        },
    ),
    "longest_run": FunctionBox(
        name="longest_run",
        function="longest_run",
        start=_LR_START,
        solution=_LR,
        visible=[(_OUT[0], _SRC), (_OUT[1], _SRC)],
        hidden=[(_OUT[2], _SRC), (_OUT[3], _SRC), (_OUT[4], _SRC), ("light the lamp", "the lamp and the light"),
                (_SRC, _OUT[0])],
        names={"runs": runs, "shared": shared},
        first=[_DOTS],
        picture=longest_run_picture,
        mistakes=[
            Mistake("one-more", wrong=_LR_ONE_MORE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: one too many. Your `while` checks runs of "
                       "`n` words, which are shared already. Which length should the next round check?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: één te veel. Je `while` controleert "
                       "reeksen van `n` woorden, en deze reeksen zijn al gedeeld. Welke lengte hoort de volgende ronde "
                       "te controleren?"),
            Mistake("more-than-one", wrong=_LR_TWO,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `while` stops as soon as only one "
                       "shared run is left, and one shared run is enough. What do you compare the count with?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `while` stopt zodra er nog één gedeelde "
                       "reeks over is, en één gedeelde reeks is genoeg. Waarmee vergelijk je het aantal?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` as long as `output` and `source` share "
                            "a run of `n + 1` words.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is zolang `output` en `source` een reeks "
                            "van `n + 1` woorden delen."},
            "arguments": _args_text("output, source", {"en": "two texts", "nl": "twee teksten"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your `while` go on as long as "
                            "a run of `n + 1` words is shared?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Gaat je `while` door zolang er een "
                            "reeks van `n + 1` woorden gedeeld is?"},
            "almost": {"en": "Right for the cases the check shows first, in which the output starts with the words it "
                             "copies. But `{call}` gives `{got}`, and it should give `{want}`. A copy can start in the "
                             "middle of an output: does your `while` use `shared`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de output begint met de "
                             "gekopieerde woorden. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Een kopie "
                             "kan midden in een output beginnen: gebruikt je `while` de functie `shared`?"},
            "slow": {"en": "Your function is still not done after a few seconds: the condition of your `while` stays "
                           "`True`. Does it ask whether a run of `n + 1` words is shared, so that it turns `False` "
                           "once `n` is as long as the longest shared run?",
                     "nl": "Je functie is na een paar seconden nog niet klaar: de voorwaarde van je `while` blijft "
                           "`True`. Vraagt de voorwaarde of een reeks van `n + 1` woorden gedeeld is, zodat de "
                           "voorwaarde `False` wordt zodra `n` even lang is als de langste gedeelde reeks?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many words in a row does the third output "
                              "copy?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel woorden op een rij kopieert de "
                              "derde output?"},
        },
    ),
}

REQUIRED = ["runs", "shared", "longest_run", "basis"]

CASES = [
    ("runs", _RN_START, "empty", None),
    ("runs", "", "empty", None),
    ("runs", _RN, "correct", None),
    ("runs", _rn("[tuple(words[i:i + n]) for i in range(len(words) - n + 1)]"), "correct", None),
    ("runs", _rn("[words[i:i + n] for i in range(len(words)) if i + n <= len(words)]"), "correct", None),
    ("runs", _rn("[words[i - n:i] for i in range(n, len(words) + 1)]"), "correct", None),
    ("runs", _RN_TWO, "almost", None),
    ("runs", _RN_TAIL, "wrong", "tail"),
    ("runs", _RN_LAST, "wrong", "last"),
    ("runs", _RN_END, "wrong", "slice-end"),
    ("runs", _RN_LETTERS, "wrong", "letters"),
    ("runs", _RN_WORDS, "wrong", "words"),
    ("runs", _rn("words"), "wrong", None),
    ("runs", _rn("[words[i:i + n] for i in range(len(words) - n + 1)"), "error", None),
    ("runs", _RN.replace("def runs(text, n):", "def runs(text):"), "error", "arguments"),
    ("runs", _RN.replace(_RN_RETURN, "    if len(words) == -1:\n    " + _RN_RETURN), "wrong", "unreached"),
    ("runs", _RN.replace("return ", "answer = "), "wrong", "no-return"),
    ("runs", _RN.replace(_RN_RETURN, "    print([words[i:i + n] for i in range(len(words) - n + 1)])\n"), "wrong",
     "prints"),
    ("runs", _RN + "    more = ...\n", "wrong", "dots-left"),
    ("runs", "x = 1\n", "wrong", "no-function"),
    ("shared", _SH_START, "empty", None),
    ("shared", "", "empty", None),
    ("shared", _SH, "correct", None),
    ("shared", _sh("len([i for i in range(len(runs(output, n))) if runs(output, n)[i] in runs(source, n)])"),
     "correct", None),
    ("shared", _sh("sum([1 for run in runs(output, n) if run in runs(source, n)])"), "correct", None),
    ("shared", _SH_REVERSED, "almost", None),
    ("shared", _SH_ALL, "wrong", "all"),
    ("shared", _SH_LIST, "wrong", "list"),
    ("shared", _SH_NOT, "wrong", "not-in"),
    ("shared", _SH_FIXED, "wrong", "fixed"),
    ("shared", _SH_WORDS, "wrong", "words"),
    ("shared", _sh("len(runs(source, n))"), "wrong", None),
    ("shared", _sh("len([run for run in runs(output, n) if run in runs(source, n)]"), "error", None),
    ("shared", _SH.replace("def shared(output, source, n):", "def shared(output, source):"), "error", "arguments"),
    ("shared", _SH.replace(_SH_RETURN, "    if n == -1:\n    " + _SH_RETURN), "wrong", "unreached"),
    ("shared", _SH.replace("return ", "answer = "), "wrong", "no-return"),
    ("shared", _SH.replace(_SH_RETURN, "    print(len([run for run in runs(output, n) if run in runs(source, n)]))\n"),
     "wrong", "prints"),
    ("shared", _SH + "    more = ...\n", "wrong", "dots-left"),
    ("shared", "x = 1\n", "wrong", "no-function"),
    ("longest_run", _LR_START, "empty", None),
    ("longest_run", "", "empty", None),
    ("longest_run", _LR, "correct", None),
    ("longest_run", _lr("shared(source, output, n + 1) > 0"), "correct", None),
    ("longest_run", _lr("shared(output, source, n + 1) >= 1"), "correct", None),
    ("longest_run", _lr("shared(output, source, n + 1) != 0"), "correct", None),
    ("longest_run", _LR_START_ONLY, "almost", None),
    ("longest_run", _LR_ONE_MORE, "wrong", "one-more"),
    ("longest_run", _LR_TWO, "wrong", "more-than-one"),
    ("longest_run", _lr("n < 3"), "wrong", None),
    ("longest_run", _lr("shared(output, source, n + 1) == 0"), "wrong", None),
    ("longest_run", _lr("shared(output, source, 1) > 0"), "slow", None),
    ("longest_run", _lr("shared(output, source, n + 1 > 0"), "error", None),
    ("longest_run", _LR.replace("def longest_run(output, source):", "def longest_run(output):"), "error",
     "arguments"),
    ("longest_run", _LR.replace("    return n\n", "    if n == -1:\n        return n\n"), "wrong", "unreached"),
    ("longest_run", _LR.replace("    return n\n", "    answer = n\n"), "wrong", "no-return"),
    ("longest_run", _LR.replace("    return n\n", "    print(n)\n"), "wrong", "prints"),
    ("longest_run", _LR + "    more = ...\n", "wrong", "dots-left"),
    ("longest_run", "x = 1\n", "wrong", "no-function"),
]
