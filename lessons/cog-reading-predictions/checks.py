# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-reading-predictions: surprisals gives the surprisal of each word of a sentence after the
word before it, from a table of bigram counts, and stumble gives the word with the largest surprisal: where a bigram
model would expect a reader to stumble.

Sources, read for this lesson:
- Nathaniel J. Smith and Roger Levy, "The effect of word predictability on reading time is logarithmic", Cognition,
  Vol. 128 (2013), pp. 302-319, doi 10.1016/j.cognition.2013.02.013. Abstract: "finding that it is logarithmic over six
  orders of magnitude in estimated predictability." Results: "the relationship between word predictability and reading
  time is, in fact, logarithmic". Introduction: "which under the surprisal theory of incremental language processing
  is measured as log-probability". Eye tracking (Section 3.1): "records eye movements of 10 native speakers each
  reading 51,502 words of British newspaper text" (the Dundee corpus); self-paced reading (Section 3.2): "were measured
  for 35 UCSD undergraduate native speakers", on passages "drawn from the Brown corpus of American English". The
  probabilities (Section 3.3): "Interpolated modified Kneser–Ney trigram word probabilities" that "were estimated from
  the British National Corpus", and "our model relies primarily on local context for estimating predictabilities".
  The part of the paper read gives no number of milliseconds per unit of surprisal, so the lesson gives none.
- Cory Shain, Clara Meister, Tiago Pimentel, Ryan Cotterell and Roger Levy, "Large-scale evidence for logarithmic
  effects of word predictability on reading time", PNAS, Vol. 121, No. 10 (2024), e2307876121, doi
  10.1073/pnas.2307876121: "the surprisal (negative log probability, also known as Shannon information)"; "We analyze
  six reading datasets, estimate next-word probabilities with diverse statistical language models"; "six large-scale
  public English-language datasets with a combined total of over 2.2 million data points across three different
  reading modalities"; the models include "an n-gram model that predicts the next word from a table of counts of word
  sequences in a text corpus" and "three pre-trained deep neural network language models based on the transformer
  architecture" (GPT-2, GPT-J and GPT-3), and "The numerically best performing language model overall is GPT-2(-small)";
  "Results support a logarithmic effect of word predictability on processing difficulty"; "Thus, this position
  predicts a logarithmic effect of contextual predictability (or, equivalently, a linear effect of surprisal)". The
  paper measures surprisal in nats: "about four nats of surprisal (around 2% predictability)".
- English Wikipedia, "Garden-path sentence": "A garden-path sentence is a grammatically correct sentence that starts in
  such a way that a reader's" most likely interpretation will be incorrect; "the reader is lured into a parse that
  turns out to be a dead end or yields a clearly unintended meaning". On "The old man the boat.": "readers tend to
  interpret old as an adjective", "they are forced to re-analyze the sentence.", and the rewrite "Those who man the boat
  are old." On "The horse raced past the barn fell.": "This frequently used, classic example of a garden-path sentence
  is attributed to Thomas Bever." (Bever, 1970, in Cognition and Language Development, edited by R. Hayes); "Readers
  initially interpret raced as the main verb in the simple past"; "when they encounter fell, they are forced to
  re-analyze the sentence". Meseguer, Carreiras and Clifton (2002): "intensive eye movements are observed when people
  are recovering from a mild garden-path sentence."; and "the original misinterpretation of the sentence remains even
  after the re-analysis is done". "The complex houses married and single soldiers and their families" is "another
  commonly cited example".

The bigram counts are made up for this lesson: for each word, how often each next word followed it in a small made-up
text, 20 times for every word. Surprisals are in nats, with the natural log, as in Shain and colleagues. That a bigram
model puts the largest surprisal of "the old man the boat ." on the second "the" because "man" was rarely followed by
"the" in the counts is the lesson's own reading of its own counts. Every value a learner's code gives back is shown
through html.escape."""
import ast
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-reading-predictions"
LANGS = ("en", "nl")
# ======== the course's data and functions =================================================================================


class Counts(dict):
    """Bigram counts: a dict from a word to a dict of the words that followed it, with how often. It shows itself by its
    name, as the check writes the call."""

    def __init__(self, name: str, counts: dict):
        super().__init__(counts)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return Counts(self.name, {k: dict(v) for k, v in self.items()})


# Made-up counts for this lesson: in a small made-up text, each word was followed by another word 20 times, and these
# are the words that followed it. "." ends a sentence.
COUNTS = Counts("COUNTS", {
    "the": {"horse": 4, "dog": 4, "barn": 3, "old": 3, "man": 3, "boat": 3},
    "horse": {"ran": 8, "raced": 6, "saw": 4, "fell": 2},
    "raced": {"past": 9, "home": 6, ".": 5},
    "past": {"the": 18, "it": 2},
    "barn": {".": 16, "and": 3, "fell": 1},
    "fell": {".": 9, "over": 6, "down": 5},
    "old": {"man": 12, "horse": 4, "boat": 4},
    "man": {"saw": 8, "ran": 6, ".": 4, "the": 2},
    "boat": {".": 14, "and": 4, "sailed": 2},
    "dog": {"ran": 10, "saw": 6, ".": 4},
    "ran": {"past": 8, "home": 6, ".": 6},
    "saw": {"the": 16, "it": 4},
})

# The sentences of the lesson, as lists of words.
HORSE = ["the", "horse", "raced", "past", "the", "barn", "fell", "."]   # Bever's garden path
BARN = ["the", "horse", "raced", "past", "the", "barn", "."]            # the same start, and nothing goes wrong
OLD_MAN = ["the", "old", "man", "the", "boat", "."]                     # a garden path
OLD_HORSE = ["the", "old", "horse", "fell", "."]
SENTENCES = [HORSE, BARN, OLD_MAN, OLD_HORSE]


def surprisals(words, counts):
    out = []
    for i in range(1, len(words)):
        after = counts[words[i - 1]]
        total = sum(after.values())
        p = after[words[i]] / total
        out.append(-math.log(p))
    return out


def stumble(words, counts):
    s = surprisals(words, counts)
    best = 0
    for i in range(len(s)):
        if s[i] > s[best]:
            best = i
    return words[best + 1]


def numbers() -> dict:
    """The course's numbers that the text uses."""
    return {"horse": [round(x, 3) for x in surprisals(HORSE, COUNTS)],
            "barn": [round(x, 3) for x in surprisals(BARN, COUNTS)],
            "old_man": [round(x, 3) for x in surprisals(OLD_MAN, COUNTS)],
            "old_horse": [round(x, 3) for x in surprisals(OLD_HORSE, COUNTS)],
            "stumbles": [stumble(s, COUNTS) for s in SENTENCES],
            "steps": [round(-math.log(p), 3) for p in (0.1, 0.01, 0.001)],
            "totals": sorted({sum(v.values()) for v in COUNTS.values()})}
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:450px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "first": "first reading",
        "second": "second reading",
        "who": "who",
        "did": "what it did",
        "rest": "where",
        "lost": "no place for fell",
        "subject": "who: the horse that was raced past the barn",
        "alt": "Two readings of the sentence the horse raced past the barn fell. In the first reading, the horse is who, "
               "raced is what it did, and past the barn is where; then fell has no place. In the second reading, the "
               "horse raced past the barn is who, the horse that was raced past the barn, and fell is what it did.",
    },
    "nl": {
        "first": "eerste lezing",
        "second": "tweede lezing",
        "who": "wie",
        "did": "wat het deed",
        "rest": "waar",
        "lost": "geen plek voor fell",
        "subject": "wie: het langs de schuur gereden paard",
        "alt": "Twee lezingen van de zin the horse raced past the barn fell. Eerste lezing: the horse is wie, raced "
               "is wat het paard deed, en past the barn is waar; daarna heeft fell geen plek. Tweede lezing: the horse "
               "raced past the barn is wie, het paard dat langs de schuur werd gereden, en fell is wat het paard "
               "deed.",
    },
}

_CHAR = 5.6   # the width of one character of the sentence, in the code font of 9.3 px


def _word_x(words: list, x0: float) -> list:
    """The left edge of each word of a sentence, with one space between the words."""
    out, x = [], x0
    for w in words:
        out.append(x)
        x += (len(w) + 1) * _CHAR
    return out


def _brace(x1: float, x2: float, y: float, label: str, color: str, left: bool = False) -> list:
    """A bracket under the words from x1 to x2 with a label under it: in the middle, or from the left end for a long
    label that would otherwise run into the next one."""
    return [f'<path d="M {x1:.1f} {y - 3:.1f} L {x1:.1f} {y:.1f} L {x2:.1f} {y:.1f} L {x2:.1f} {y - 3:.1f}" '
            f'style="fill:none;stroke:{color};stroke-width:1"/>',
            _t(x1 if left else (x1 + x2) / 2, y + 9, label, 7, 400, color, "start" if left else "middle")]


def idea_picture(lang: str) -> str:
    """The two readings of Bever's garden path, in ink only: in the first, fell has no place."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    words = ["the", "horse", "raced", "past", "the", "barn", "fell"]
    x0 = 82.0
    xs = _word_x(words, x0)
    ends = [x + len(v) * _CHAR for x, v in zip(xs, words)]
    parts = []
    for row, (key, y) in enumerate((("first", 22.0), ("second", 74.0))):
        parts.append(_t(8, y, w[key], 7.5, 600, ink2))
        for k, word in enumerate(words):
            lost = row == 0 and word == "fell"
            parts.append(_t(xs[k], y, word, 9.3, 400 if not lost else 600, ink if not lost else ink2, "start", _MONO))
        if row == 0:
            parts += _brace(xs[0], ends[1], y + 6, w["who"], ink2)
            parts += _brace(xs[2], ends[2], y + 6, w["did"], ink2)
            parts += _brace(xs[3], ends[5], y + 6, w["rest"], ink2)
            parts.append(_rect(xs[6] - 2.5, y - 10, ends[6] - xs[6] + 5, 14, "none", ink3, "2 1.5", 2))
            parts.append(_t((xs[6] + ends[6]) / 2, y + 15, w["lost"], 7, 600, ink2, "middle"))
        else:
            parts += _brace(xs[0], ends[5], y + 6, w["subject"], ink2, left=True)
            parts += _brace(xs[6], ends[6], y + 6, w["did"], ink2)
    return _svg(100, w["alt"], parts)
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



YOURS_TEXT = {
    "en": {
        "surprisals": {
            "title": "Your surprisals() on two garden paths",
            "intro": "A bar for each word after the first: its surprisal in nats after the word before it, with the course's `COUNTS`. The tallest bar is where the bigram model is most surprised.",
            "none": "Once your `surprisals` gives back a list of numbers for each sentence, one for each word after the first, the bars appear here.",
            "right": "Right: in the first sentence, fell has the largest surprisal, 3.0, and in the second, the second the, 2.3. Is that where a reader stumbles too?",
            "off": "Some of your bars differ from the course's, drawn dashed. Is your `p` the count of this word in `after`, as a share of `total`?",
        },
        "stumble": {
            "title": "Your stumble() on four sentences",
            "intro": "Each line is a sentence; the word your `stumble` gives is drawn in color. Where your word differs from the course's, the course's word has a dashed box.",
            "none": "Once your `stumble` gives back a word of each sentence, the words appear here.",
            "right": "Right: fell, barn, the and fell. In the second sentence, nothing goes wrong, and still one word has the largest surprisal: 1.9, against 3.0 for fell. Does a reader stumble at every sentence?",
            "off": "Some of your words differ from the course's, drawn with a dashed box. Does your function keep the first word with the largest surprisal?",
        },
        "nats": "surprisal (nats)",
        "alt_surprisals": "Your surprisals of two sentences. {rows}",
        "alt_stumble": "Your stumble on four sentences: {rows}",
        "alt_row": "{label}: {value}",
    },
    "nl": {
        "surprisals": {
            "title": "Je surprisals() op twee garden-path sentences",
            "intro": "Een staaf voor elk woord na het eerste: de surprisal in nats na het vorige woord, met `COUNTS` van de course. De hoogste staaf is de plek waar het bigram-model het meest verrast is.",
            "none": "Zodra je `surprisals` voor elke zin een lijst getallen teruggeeft, één voor elk woord na het eerste, verschijnen hier de staven.",
            "right": "Goed: in de eerste zin heeft fell de grootste surprisal, 3,0, en in de tweede de tweede `the`, 2,3. Hapert een lezer ook daar?",
            "off": "Sommige staven wijken af van de course; de course staat gestippeld. Is je `p` de telling van dit woord in `after`, als deel van `total`?",
        },
        "stumble": {
            "title": "Je stumble() op vier zinnen",
            "intro": "Elke regel is een zin; het woord uit je `stumble` staat in kleur. Wijkt je woord af van de course, dan staat het woord van de course in een gestippeld kader.",
            "none": "Zodra je `stumble` voor elke zin een woord teruggeeft, verschijnen hier de woorden.",
            "right": "Goed: fell, barn, `the` en fell. In de tweede zin gaat niets mis, en toch heeft één woord de grootste surprisal: 1,9, tegen 3,0 voor fell. Hapert een lezer bij elke zin?",
            "off": "Sommige woorden wijken af van de course; de course staat in een gestippeld kader. Houdt je functie het eerste woord met de grootste surprisal?",
        },
        "nats": "surprisal (nats)",
        "alt_surprisals": "Je surprisals van twee zinnen. {rows}",
        "alt_stumble": "Je stumble op vier zinnen: {rows}",
        "alt_row": "{label}: {value}",
    },
}


def _number_ok(got) -> bool:
    return type(got) in (int, float) and math.isfinite(got)


def _close(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)


def _clip(v: float, low: float, high: float) -> float:
    return low if v < low else high if v > high else v


def _shown(v: float, lang: str, digits: int = 1) -> str:
    text_ = f"{round(v, digits)}"
    return text_.replace(".", ",") if lang == "nl" else text_


_BARS = (HORSE, OLD_MAN)
_TOP, _HIGH, _MOST, _BX0, _BX1 = 10.0, 54.0, 3.5, 34.0, 322.0   # a panel: top, height, most nats drawn, left, right


def surprisals_svg(got: list, words_: dict, lang: str) -> tuple:
    """A panel per sentence with a bar per word after the first; the learner's bars in color, the course's dashed
    where one differs; True when one differs."""
    pred, loss, ink2, line = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-line)"
    parts, rows, off = [], [], False
    panel = _HIGH + 34
    for p, sentence in enumerate(_BARS):
        top = _TOP + p * panel
        base = top + _HIGH

        def y_of(v, top_=top):
            return top_ + _HIGH * (1 - _clip(v, 0, _MOST) / _MOST)

        for g in (0, 1, 2, 3):
            parts.append(_line(_BX0 - 4, y_of(g), _BX1, y_of(g), line, 0.9 if g == 0 else 0.5, "" if g == 0 else "3 2"))
            parts.append(_t(_BX0 - 7, y_of(g) + 2.5, str(g), 6.5, 400, ink2, "end"))
        mine, course = got[p], surprisals(sentence, COUNTS)
        n = len(course)
        slot = (_BX1 - _BX0) / n
        for k in range(n):
            x = _BX0 + k * slot + slot * 0.2
            bw = slot * 0.6
            right = _close(mine[k], course[k])
            off = off or not right
            if not right:
                parts.append(_rect(x - 1.5, y_of(course[k]), bw + 3, base - y_of(course[k]), "none", ink2, "2 1.5", 1))
            color = pred if right else loss
            parts.append(_rect(x, y_of(mine[k]), bw, max(base - y_of(mine[k]), 0.8), color, "none", "", 1))
            parts.append(_t(x + bw / 2, base + 9, sentence[k + 1], 7, 600, ink2, "middle", _MONO))
        label = " ".join(sentence)
        rows.append(words_["alt_row"].format(label=label, value=", ".join(_shown(v, lang, 2) for v in mine)))
    parts.append(_t(4, _TOP + 2 * panel - 4, words_["nats"], 6.5, 400, ink2))
    return _svg(_TOP + 2 * panel, words_["alt_surprisals"].format(rows="; ".join(rows)), parts), off


def surprisals_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words_ = YOURS_TEXT[lang]["surprisals"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = []
        for sentence in _BARS:
            got = fn(list(sentence), COUNTS)
            if type(got) is not list or len(got) != len(sentence) - 1 or not all(_number_ok(v) for v in got):
                raise ValueError("not a list of numbers")
            out.append(got)
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = surprisals_svg(got, words_, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def _at(sentence: list, word) -> int:
    """Where a word of the sentence stands, after the first word; the last place for a word that comes twice, such as
    the second "the" of "the old man the boat"; -1 when the word is not in the sentence."""
    places = [k for k in range(1, len(sentence)) if sentence[k] == word]
    return places[-1] if places else -1


def stumble_svg(got: list, words_: dict, lang: str) -> tuple:
    """A line per sentence with the learner's word in color, and the course's word in a dashed box where they differ;
    True when one differs."""
    pred, loss, ink, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-3)"
    parts, rows, off = [], [], False
    for r, sentence in enumerate(SENTENCES):
        y = 16.0 + r * 22
        course = stumble(sentence, COUNTS)
        right = got[r] == course
        off = off or not right
        xs = _word_x(sentence, 12.0)
        mine_at, course_at = _at(sentence, got[r]), _at(sentence, course)
        for k, word in enumerate(sentence):
            if k == mine_at:
                color = pred if right else loss
                parts.append(_rect(xs[k] - 2, y - 10, len(word) * _CHAR + 4, 14, "none", color, "", 2))
                parts.append(_t(xs[k], y, word, 9.3, 700, color, "start", _MONO))
            else:
                parts.append(_t(xs[k], y, word, 9.3, 400, ink, "start", _MONO))
            if k == course_at and not right:
                parts.append(_rect(xs[k] - 4, y - 12, len(word) * _CHAR + 8, 18, "none", ink3, "2 1.5", 2))
        shown = got[r] if isinstance(got[r], str) else repr(got[r])
        rows.append(words_["alt_row"].format(label=" ".join(sentence), value=shown[:40]))
        if mine_at < 0:
            parts.append(_t(240, y, shown[:14], 8, 700, loss, "start", _MONO))
    return _svg(16 + 22 * len(SENTENCES) - 6, words_["alt_stumble"].format(rows="; ".join(rows)), parts), off


def stumble_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words_ = YOURS_TEXT[lang]["stumble"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = []
        for sentence in SENTENCES:
            got = fn(list(sentence), COUNTS)
            if type(got) is not str:
                raise ValueError("not a word")
            out.append(got)
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = stumble_svg(got, words_, lang)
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

# exercise 1: surprisals
_S_HEAD = ("import math\n"
           "\n"
           "\n"
           "def surprisals(words, counts):\n"
           "    out = []\n"
           "    for i in range(1, len(words)):\n"
           "        after = counts[words[i - 1]]\n"
           "        total = sum(after.values())\n")


def _sg(fill: str) -> str:
    return _S_HEAD + f"        p = {fill}\n        out.append(-math.log(p))\n    return out\n"


_S_START = _sg("...")
_S = _sg("after[words[i]] / total")
_S_FLIP = _sg("total / after[words[i]]")
_S_COUNT = _sg("after[words[i]]")
_S_EVEN = _sg("1 / len(after)")
_S_TWENTY = _sg("after[words[i]] / 20")

# small counts that the check shows, written out, and others with other totals
_SMALL = {"the": {"barn": 10, "dog": 10}, "barn": {"fell": 5, ".": 15}}
_OTHER = {"a": {"cat": 3, "dog": 1}, "cat": {"sat": 2, "ran": 1, ".": 1}, "sat": {".": 5}, "dog": {".": 2}}

# exercise 2: stumble, with the course's surprisals given
_T_HEAD = ("def stumble(words, counts):\n"
           "    s = surprisals(words, counts)\n"
           "    best = 0\n"
           "    for i in range(len(s)):\n")


def _tg(fill: str) -> str:
    return _T_HEAD + f"        if {fill}:\n            best = i\n    return words[best + 1]\n"


_T_START = _tg("...")
_T = _tg("s[i] > s[best]")
_T_LEAST = _tg("s[i] < s[best]")
_T_INDEX = _tg("s[i] > best")
_T_TIES = _tg("s[i] >= s[best]")

TIE = ["the", "man", "saw", "the", "boat", "."]   # man and boat have the same surprisal

EXERCISES = {
    "surprisals": FunctionBox(
        name="surprisals",
        function="surprisals",
        start=_S_START,
        solution=_S,
        names={"COUNTS": COUNTS},
        visible=[(["the", "barn", "fell"], _SMALL), (HORSE, COUNTS), (OLD_MAN, COUNTS)],
        hidden=[(BARN, COUNTS), (OLD_HORSE, COUNTS), (TIE, COUNTS), (["the"], COUNTS), ([], COUNTS),
                (["a", "cat", "sat", "."], _OTHER), (["a", "dog", "."], _OTHER), (["a", "cat", "ran"], _OTHER)],
        python_values=True,
        first=[_DOTS],
        picture=surprisals_picture,
        mistakes=[
            Mistake("flip", wrong=_S_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `p` is the total divided by the count, so it is 1 or more, and the surprisals come out 0 or below. Which of the two goes above the line?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `p` is het totaal gedeeld door de telling, dus 1 of meer, en de surprisals komen op 0 of lager uit. Welke van de twee komt boven de streep?"),
            Mistake("count", wrong=_S_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `p` is the count itself, and a probability is never above 1. Of which number is the count a share?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `p` is de telling zelf, en een kans is nooit groter dan 1. Van welk getal is de telling een deel?"),
            Mistake("even", wrong=_S_EVEN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `p` gives every word that ever followed the same chance, however often it came. Where do you find how often this word came after the word before?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `p` geeft elk woord dat ooit volgde dezelfde kans, hoe vaak het woord ook kwam. Waar vind je hoe vaak dit woord na het vorige woord kwam?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the probability of `words[i]` after the word before it.",
                      "nl": "Vervang de `...` door de kans op `words[i]` na het vorige woord."},
            "arguments": {"en": "The check calls `{call}`, with a list of words and the counts, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(words, counts)`?",
                          "nl": "De check roept `{call}` aan, met een lijst woorden en de tellingen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(words, counts)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your `p` the count of `words[i]` in `after`, divided by `total`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je `p` de telling van `words[i]` in `after`, gedeeld door `total`?"},
            "almost": {"en": "Right for the cases the check shows first, where every word was followed 20 times. But `{call}` gives `{got}`, and it should give `{want}`. Does your function work for counts with another total?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elk woord 20 keer gevolgd werd. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Werkt je functie ook voor tellingen met een ander totaal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return out`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return out`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: where is the bigram model most surprised in each sentence?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar is het bigram-model het meest verrast in elke zin?"},
        },
    ),
    "stumble": FunctionBox(
        name="stumble",
        function="stumble",
        start=_T_START,
        solution=_T,
        names={"surprisals": surprisals, "COUNTS": COUNTS},
        visible=[(HORSE, COUNTS), (BARN, COUNTS), (OLD_MAN, COUNTS)],
        hidden=[(OLD_HORSE, COUNTS), (TIE, COUNTS), (["the", "dog"], COUNTS), (["the", "barn", "fell"], _SMALL),
                (["a", "cat", "sat", "."], _OTHER), (["a", "dog", "."], _OTHER)],
        python_values=True,
        first=[_DOTS],
        picture=stumble_picture,
        mistakes=[
            Mistake("least", wrong=_T_LEAST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the word with the smallest surprisal, the easiest word to predict. Which word would make a reader stumble?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt het woord met de kleinste surprisal, het makkelijkst te voorspellen woord. Bij welk woord hapert een lezer?"),
            Mistake("index", wrong=_T_INDEX,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares a surprisal with `best`, which is a place in the list, not a surprisal. How do you get the surprisal at place `best`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt een surprisal met `best`, en dat is een plaats in de lijst, geen surprisal. Hoe krijg je de surprisal op plaats `best`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition under which place `i` becomes the new `best`.",
                      "nl": "Vervang de `...` door de voorwaarde waaronder plaats `i` de nieuwe `best` wordt."},
            "arguments": {"en": "The check calls `{call}`, with a list of words and the counts, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(words, counts)`?",
                          "nl": "De check roept `{call}` aan, met een lijst woorden en de tellingen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(words, counts)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does `best` move to place `i` only when the surprisal at `i` is larger than the surprisal at `best`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Gaat `best` alleen naar plaats `i` als de surprisal op `i` groter is dan de surprisal op `best`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. When two words have the same largest surprisal, does your function keep the first?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie het eerste woord als twee woorden dezelfde grootste surprisal hebben?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return words[best + 1]`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return words[best + 1]`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: in which sentences would a reader really stumble?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke zinnen zou een lezer echt haperen?"},
        },
    ),
}

# The lesson is done when these are correct. "steps" is the choice question at the end.
REQUIRED = ["surprisals", "stumble", "steps"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("surprisals", _S_START, "empty", None),
    ("surprisals", "", "empty", None),
    ("surprisals", _S, "correct", None),
    ("surprisals", _sg("after[words[i]] / sum(after.values())"), "correct", None),
    ("surprisals", _sg("counts[words[i - 1]][words[i]] / total"), "correct", None),
    ("surprisals", _S_FLIP, "wrong", "flip"),
    ("surprisals", _S_COUNT, "wrong", "count"),
    ("surprisals", _S_EVEN, "wrong", "even"),
    ("surprisals", _S_TWENTY, "almost", None),
    ("surprisals", _sg("after[words[i]] / 100"), "wrong", None),
    ("surprisals", _sg("after[word] / total"), "error", None),
    ("surprisals", _S.replace("def surprisals(words, counts):", "def surprisals(words):"), "error", "arguments"),
    ("surprisals", _S.replace("    return out\n", "    if len(words) < 0:\n        return out\n"), "wrong", "unreached"),
    ("surprisals", _S.replace("    return out\n", "    result = out\n"), "wrong", "no-return"),
    ("surprisals", _S.replace("    return out\n", "    print(out)\n"), "wrong", "prints"),
    ("surprisals", _S.replace("    return out\n", "    extra = ...\n    return out\n"), "wrong", "dots-left"),
    ("surprisals", "x = 1\n", "wrong", "no-function"),
    ("stumble", _T_START, "empty", None),
    ("stumble", "", "empty", None),
    ("stumble", _T, "correct", None),
    ("stumble", _tg("s[best] < s[i]"), "correct", None),
    ("stumble", _tg("s[i] - s[best] > 0"), "correct", None),
    ("stumble", _T_LEAST, "wrong", "least"),
    ("stumble", _T_INDEX, "wrong", "index"),
    ("stumble", _T_TIES, "almost", None),
    ("stumble", _tg("s[i] > 2"), "wrong", None),
    ("stumble", _tg("s[i] > s[bset]"), "error", None),
    ("stumble", _T.replace("def stumble(words, counts):", "def stumble(words):"), "error", "arguments"),
    ("stumble", _T.replace("    return words[best + 1]\n", "    if len(s) < 0:\n        return words[best + 1]\n"), "wrong", "unreached"),
    ("stumble", _T.replace("    return words[best + 1]\n", "    result = words[best + 1]\n"), "wrong", "no-return"),
    ("stumble", _T.replace("    return words[best + 1]\n", "    print(words[best + 1])\n"), "wrong", "prints"),
    ("stumble", _T.replace("    return words[best + 1]\n", "    extra = ...\n    return words[best + 1]\n"), "wrong", "dots-left"),
    ("stumble", "x = 1\n", "wrong", "no-function"),
]
