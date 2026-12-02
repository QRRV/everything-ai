# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson cog-memory-systems: the course's chunk, recode and span, the exercises with their known
mistakes, the idea picture of the memory systems, and the pictures of the learner's chunk on a row of binary digits and
a phone number, and of the learner's span on three made-up digit-span tests.

Sources, read on 30 November 2026. Nelson Cowan, "The magical number 4 in short-term memory: A reconsideration of
mental storage capacity", Behavioral and Brain Sciences, Vol. 24, No. 1 (2001), pp. 87-114, discussion pp. 114-185:
"Miller (1956) summarized evidence that people can remember about seven chunks in short-term memory (STM) tasks.";
"However, that number was meant more as a rough estimate and a rhetorical device than as a real capacity limit.";
"Others have since suggested that there is a more precise capacity limit, but that it is only three to five chunks.";
"A single, central capacity limit averaging about four chunks is implicated along with other, noncapacity-limited
sources."
The English Wikipedia article "The Magical Number Seven, Plus or Minus Two", on George A. Miller's article of that
name, Psychological Review, Vol. 63, No. 2 (1956), pp. 81-97: "Miller observed that the memory span of young adults
is approximately seven items."; the memory span is "the longest list of items (e.g., digits, letters, words) that a
person can repeat back in the correct order on 50% of trials immediately after the presentation."; "binary digits
have 1 bit each; decimal digits have 3.32 bits each; words have about 10 bits each."; "Miller concluded that memory
span is not limited in terms of bits but rather in terms of chunks."; "A chunk is the largest meaningful unit in the
presented material that the person recognizes"
The demonstration page "Partial Report" of Hanover College, on George Sperling, "The information available in brief
visual presentations", Psychological Monographs: General and Applied, Vol. 74, No. 11 (Whole No. 498) (1960), pp.
1-29: grids of letters shown for 50 ms ("3 x 3 or 4 x 4 are common"); asked for every letter, people recall "between
4-6 items in a single glance"; with a cue for one row right after the grid, the letters available were "from 8 (for 3 x 3
arrays) to 10 (for 4 x 4)"; as the cue comes later, the letters available fall to what a single glance
gives by about 500 ms.
Alan Baddeley, "The episodic buffer: a new component of working memory?", Trends in Cognitive Sciences, Vol. 4, No.
11 (2000), pp. 417-422: "In 1974, Baddeley and Hitch proposed a three-component model of working memory."; the model
had an attentional control system, the central executive, with two subsidiary systems, the phonological loop and the
visuospatial sketchpad; "a fourth component to the model, the episodic buffer, is proposed."
Endel Tulving, "Episodic memory: From mind to brain", Annual Review of Psychology, Vol. 53 (2002), pp. 1-25: "Episodic
memory is a neurocognitive (brain/mind) system, uniquely different from other memory systems, that enables human
beings to remember past experiences."; "The early formulation of the distinction between episodic and semantic memory
(Tulving 1972) centered on different kinds and sources of to-be-remembered information (personally experienced events
versus general facts)."
Endel Tulving and Daniel L. Schacter, "Priming and human memory systems", Science, Vol. 247, No. 4940 (1990), pp.
301-306 (PubMed 2296719): "Priming is a nonconscious form of human memory, which is concerned with perceptual
identification of words and objects and which has only recently been recognized as separate from other forms of
memory or memory systems."
Theodore R. Sumers, Shunyu Yao, Karthik Narasimhan and Thomas L. Griffiths, "Cognitive Architectures for Language
Agents", Transactions on Machine Learning Research (02/2024), arXiv 2309.02427 v3: "we draw on the rich history of
cognitive science and symbolic artificial intelligence"; "These include short-term working memory and several
long-term memories: episodic, semantic, and procedural."; "Working memory maintains active and readily available
information as symbolic variables for the current decision cycle"; "Episodic memory stores experience from earlier
decision cycles."; "Semantic memory stores an agent’s knowledge about the world and itself."; procedural memory is
"implicit knowledge stored in the LLM weights" and "explicit knowledge written in the agent’s code."
The 18 binary digits, the phone number and the three digit-span tests are made up for this lesson; recoding the binary
digits into octal digits is the lesson's own example of chunking. Every value a learner's code gives back is shown
through html.escape."""
import ast
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-memory-systems"
LANGS = ("en", "nl")

# ======== the course's functions ==========================================================================================

BITS = "101000100111001110"   # 18 binary digits, made up for this lesson
PHONE = "0612345678"          # a made-up Dutch mobile number
CODE = {"000": "0", "001": "1", "010": "2", "011": "3", "100": "4", "101": "5", "110": "6", "111": "7"}
MILLER, COWAN = 7, 4          # the span of about seven items (Miller) and the limit of about four chunks (Cowan)
ROWS = [(BITS, 1), (BITS, 2), (BITS, 3), (BITS, 6), (PHONE, 2)]   # what the picture of chunk cuts, and in what size


def chunk(text, size):
    """The string text in pieces of size characters; the last piece may be shorter."""
    pieces = []
    start = 0
    while start < len(text):
        pieces.append(text[start:start + size])
        start = start + size
    return pieces


def recode(bits):
    """Binary digits as octal digits: every three binary digits become one digit from 0 to 7."""
    return "".join(CODE[piece] for piece in chunk(bits, 3))


# Three made-up digit-span tests: for each list length, the share of 4 lists that came back right, in order.
PEOPLE = {
    "A": {4: 1.0, 5: 1.0, 6: 0.75, 7: 0.5, 8: 0.25},
    "B": {3: 1.0, 4: 0.75, 5: 0.25, 6: 0.0},
    "C": {4: 1.0, 5: 0.5, 6: 0.5, 7: 0.25},
}


def span(results):
    """The longest list length with a share of at least 50% right, or 0 when no length reaches it."""
    longest = 0
    for length in results:
        if results[length] >= 0.5:
            longest = length
    return longest


def numbers() -> dict:
    """The numbers the lesson's text gives: the chunks of each row, the octal digits, and the three spans."""
    return {"rows": [len(chunk(text_, size)) for text_, size in ROWS], "octal": recode(BITS), "bits": len(BITS),
            "spans": {p: span(results) for p, results in PEOPLE.items()}}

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


# the idea picture: three stores, and the four kinds of long-term memory of this lesson
IDEA_TEXT = {
    "en": {
        "sensory": "sensory memory",
        "sensory_1": "8 to 10 letters of a grid",
        "sensory_2": "gone in about half a second",
        "working": "working memory",
        "working_1": "about 4 chunks",
        "working_2": "while you use them",
        "long": "long-term memory",
        "long_1": "from minutes",
        "long_2": "to a lifetime",
        "episodic": "episodic",
        "episodic_1": "events you lived",
        "semantic": "semantic",
        "semantic_1": "facts and meanings",
        "procedural": "procedural",
        "procedural_1": "skills",
        "priming": "priming",
        "priming_1": "without noticing",
        "alt": "Three stores from left to right. Sensory memory holds 8 to 10 letters of a grid, gone in about half a "
               "second. Working memory holds about 4 chunks while you use them. Long-term memory keeps things from "
               "minutes to a lifetime, and has four kinds: episodic, events you lived; semantic, facts and meanings; "
               "procedural, skills; and priming, without noticing.",
    },
    "nl": {
        "sensory": "sensorisch geheugen",
        "sensory_1": "8 tot 10 letters van een raster",
        "sensory_2": "ongeveer een halve seconde",
        "working": "werkgeheugen",
        "working_1": "ongeveer 4 chunks",
        "working_2": "zolang je ermee werkt",
        "long": "langetermijngeheugen",
        "long_1": "van minuten",
        "long_2": "tot een leven lang",
        "episodic": "episodisch",
        "episodic_1": "wat je meemaakte",
        "semantic": "semantisch",
        "semantic_1": "feiten en betekenissen",
        "procedural": "procedureel",
        "procedural_1": "vaardigheden",
        "priming": "priming",
        "priming_1": "zonder het te merken",
        "alt": "Drie opslagen van links naar rechts. Het sensorisch geheugen houdt 8 tot 10 letters van een raster vast, "
               "weg na ongeveer een halve seconde. Het werkgeheugen houdt ongeveer 4 chunks vast zolang je ermee werkt. "
               "Het langetermijngeheugen bewaart dingen van minuten tot een leven lang, in vier soorten: episodisch, wat "
               "je meemaakte; semantisch, feiten en betekenissen; procedureel, vaardigheden; en priming, zonder het te "
               "merken.",
    },
}


def _store(x: float, y: float, w: float, h: float, title: str, lines: list) -> list:
    parts = [_rect(x, y, w, h, "var(--ea-inset)", "var(--ea-ink-2)"),
             _t(x + w / 2, y + 14, title, 7.5, 600, "var(--ea-ink)", "middle")]
    for k, line in enumerate(lines):
        parts.append(_t(x + w / 2, y + 27 + 11 * k, line, 6.5, 400, "var(--ea-ink-2)", "middle"))
    return parts


def idea_picture(lang: str) -> str:
    """Sensory memory, working memory and long-term memory, with the four kinds of long-term memory below."""
    w = IDEA_TEXT[_lang(lang)]
    ink2 = "var(--ea-ink-2)"
    parts = []
    xs, bw, top, bh = [6.0, 117.0, 228.0], 96.0, 8.0, 52.0
    for x, key in zip(xs, ("sensory", "working", "long")):
        parts += _store(x, top, bw, bh, w[key], [w[key + "_1"], w[key + "_2"]])
    # arrows: from sensory to working, and both ways between working and long-term
    parts.append(_line(xs[0] + bw + 1, top + 22, xs[1] - 4, top + 22, ink2, 1.2))
    parts.append(f'<polygon points="{xs[1] - 1:.1f},{top + 22:.1f} {xs[1] - 6:.1f},{top + 19:.1f} {xs[1] - 6:.1f},'
                 f'{top + 25:.1f}" style="fill:{ink2}"/>')
    for y, (a, b) in ((top + 18, (xs[1] + bw + 1, xs[2] - 4)), (top + 30, (xs[2] - 1, xs[1] + bw + 4))):
        parts.append(_line(a, y, b, y, ink2, 1.2))
        tip = b + 3 if b > a else b - 3
        back = tip - 5 if b > a else tip + 5
        parts.append(f'<polygon points="{tip:.1f},{y:.1f} {back:.1f},{y - 3:.1f} {back:.1f},{y + 3:.1f}" '
                     f'style="fill:{ink2}"/>')
    # the four kinds of long-term memory
    kinds = ("episodic", "semantic", "procedural", "priming")
    kx, kw, ky, kh = [6.0, 87.0, 168.0, 249.0], 75.0, 96.0, 34.0
    mid = xs[2] + bw / 2
    parts.append(_line(mid, top + bh, mid, ky - 14, ink2, 1.0))
    parts.append(_line(kx[0] + kw / 2, ky - 14, kx[3] + kw / 2, ky - 14, ink2, 1.0))
    for x, key in zip(kx, kinds):
        parts.append(_line(x + kw / 2, ky - 14, x + kw / 2, ky, ink2, 1.0))
        parts += [_rect(x, ky, kw, kh, "none", "var(--ea-ink-2)"),
                  _t(x + kw / 2, ky + 14, w[key], 7.5, 600, "var(--ea-ink)", "middle"),
                  _t(x + kw / 2, ky + 26, w[key + "_1"], 6.5, 400, ink2, "middle")]
    return _svg(ky + kh + 6, w["alt"], parts)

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
        "chunk": {
            "title": "Your chunk() on 18 binary digits and a phone number",
            "intro": "Each box is one piece that your `chunk` gives back. The 18 binary digits are cut into pieces of 1, 2, 3 and 6 digits, the phone number into pairs. On the right is the number of chunks; Miller's span is about 7 items, and Cowan's limit about 4 chunks.",
            "none": "Your `chunk` does not give back a list of strings for each row yet. The picture appears when it does.",
            "right": "Right: in pieces of 3, the 18 binary digits become 6 chunks, and each chunk one octal digit, 504716. Six digits fit in a span of about seven, and eighteen do not. Would you rather remember the pieces of 2 or the octal digits?",
            "off": "In some rows, your pieces differ from the course's, drawn dashed below them. Does each piece begin where the one before it ended, with `size` characters?",
        },
        "span": {
            "title": "Your span() on three made-up digit-span tests",
            "intro": "Each bar is the share of the 4 lists of that length that a made-up person repeated correctly in order. The dashed line is 50%, and the mark above the bars is the span that your `span` gives back.",
            "none": "Your `span` does not give back a whole number for each person yet. The picture appears when it does.",
            "right": "Right: the span is the longest length at which at least half of the lists came back right. Person B stops at 4 and person A reaches 7. Is a span of 7 digits a span of 7 chunks?",
            "off": "For at least one person, your span differs from the course's, the dashed mark. Does a share of exactly 0.5 count as half of the lists right?",
        },
        "digits": "size {n}",
        "phone": "phone, size 2",
        "chunks": "{n} chunks",
        "octal": "as octal digits",
        "course": "course",
        "limits": "Miller: about 7 items. Cowan: about 4 chunks.",
        "person": "person {p}",
        "length": "list length",
        "yours": "span {v}",
        "alt_chunk": "Your chunk: {rows}.",
        "alt_row": "{label}: {n} chunks, {pieces}",
        "alt_span": "Your span for three made-up people: {rows}.",
        "alt_person": "person {p}, span {v}",
    },
    "nl": {
        "chunk": {
            "title": "Je chunk() op 18 binaire cijfers en een telefoonnummer",
            "intro": "Elk vakje is één stuk dat je `chunk` teruggeeft. De 18 binaire cijfers worden geknipt in stukken van 1, 2, 3 en 6 cijfers, het telefoonnummer in paren. Rechts staat het aantal chunks; de spanne van Miller is ongeveer 7 items, en de grens van Cowan ongeveer 4 chunks.",
            "none": "Je `chunk` geeft nog geen lijst met strings terug voor elke rij. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: in stukken van 3 worden de 18 binaire cijfers 6 chunks, en elke chunk één octaal cijfer, 504716. Zes cijfers passen in een spanne van ongeveer zeven, en achttien niet. Onthoud je liever de stukken van 2 of de octale cijfers?",
            "off": "In sommige rijen wijken je stukken af van de stukken van de course, gestippeld eronder. Begint elk stuk waar het vorige ophield, met `size` tekens?",
        },
        "span": {
            "title": "Je span() bij drie verzonnen tests van de cijferspanne",
            "intro": "Elke balk is het deel van de 4 lijsten van deze lengte dat een verzonnen persoon goed en in de juiste volgorde herhaalde. De stippellijn is 50%, en het merkteken boven de balken is de spanne uit je `span`.",
            "none": "Je `span` geeft nog geen heel getal terug voor elke persoon. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: de spanne is de langste lengte waarbij minstens de helft van de lijsten goed terugkwam. Persoon B blijft op 4 en persoon A haalt 7. Is een spanne van 7 cijfers een spanne van 7 chunks?",
            "off": "Bij minstens één persoon wijkt je spanne af van de spanne van de course, het gestippelde merkteken. Telt een deel van precies 0,5 als de helft van de lijsten goed?",
        },
        "digits": "grootte {n}",
        "phone": "telefoon, grootte 2",
        "chunks": "{n} chunks",
        "octal": "als octale cijfers",
        "course": "course",
        "limits": "Miller: ongeveer 7 items. Cowan: ongeveer 4 chunks.",
        "person": "persoon {p}",
        "length": "lengte van de lijst",
        "yours": "spanne {v}",
        "alt_chunk": "Je chunk: {rows}.",
        "alt_row": "{label}: {n} chunks, {pieces}",
        "alt_span": "Je span bij drie verzonnen personen: {rows}.",
        "alt_person": "persoon {p}, spanne {v}",
    },
}

_CX0, _CW = 74.0, 11.0   # where the boxes of chunk begin, and the width of one character


def _pieces_ok(got) -> bool:
    return (type(got) is list and len(got) <= 40 and all(type(p) is str and len(p) <= 40 for p in got)
            and len("".join(got)) <= 60)


def _cw(pieces: list) -> float:
    """The width of one character in a row: a row longer than 18 characters is drawn narrower to fit."""
    return _CW * 18 / max(18.0, sum(max(len(p), 0.4) for p in pieces))


def _boxes(y: float, pieces: list, color: str, dash: str, text_color: str) -> list:
    """A box per piece, as wide as its characters, with the piece inside when it fits."""
    parts = []
    cw = _cw(pieces)
    x = _CX0
    for piece in pieces:
        w = max(cw * len(piece) - 2, 2.0)
        parts.append(_rect(x, y, w, 13, "none", color, dash, 2))
        if piece and cw >= 8:
            parts.append(_t(x + w / 2, y + 9.5, piece, 7, 600 if not dash else 400, text_color, "middle", _MONO))
        x = x + max(cw * len(piece), cw * 0.4)
    return parts


def chunk_svg(got: list, words: dict, lang: str) -> tuple:
    """The learner's pieces of each row, the number of chunks, the octal digits under the pieces of 3, and the
    course's pieces dashed under a row that differs; True when a row differs."""
    pred, ink, ink2, loss = "var(--ea-pred)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-loss-text)"
    parts, alt_rows = [], []
    off = False
    y = 6.0
    for (text_, size), pieces in zip(ROWS, got):
        label = words["digits"].format(n=size) if text_ == BITS else words["phone"]
        right = pieces == chunk(text_, size)
        off = off or not right
        parts.append(_t(10, y + 9.5, label, 7, 400, ink))
        parts += _boxes(y, pieces, pred if right else loss, "", pred if right else loss)
        parts.append(_t(326, y + 9.5, words["chunks"].format(n=len(pieces)), 7, 600, ink if right else loss, "end"))
        alt_rows.append(words["alt_row"].format(label=label, n=len(pieces), pieces=" ".join(pieces)))
        y += 17
        if not right:
            parts.append(_t(10, y + 9.5, words["course"], 6.5, 400, ink2))
            parts += _boxes(y, chunk(text_, size), ink2, "2 2", ink2)
            y += 17
        elif (text_, size) == (BITS, 3):
            parts.append(_t(10, y + 8, words["octal"], 6.5, 400, ink2))
            x = _CX0
            for piece in pieces:
                parts.append(_t(x + _CW * 1.5 - 1, y + 8, CODE[piece], 7.5, 600, pred, "middle", _MONO))
                x = x + _CW * 3
            y += 14
    parts.append(_t(10, y + 9, words["limits"], 7, 600, ink))
    return _svg(y + 15, words["alt_chunk"].format(rows="; ".join(alt_rows)), parts), off


def chunk_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["chunk"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = []
        for text_, size in ROWS:
            got = fn(text_, size)
            if not _pieces_ok(got):
                raise ValueError("not a short list of strings")
            out.append(list(got))
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = chunk_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


_SX0, _SDX, _SLEN = 66.0, 36.0, (3, 4, 5, 6, 7, 8, 9)   # the columns of the span picture: list lengths 3 to 9


def _sx(length: int) -> float:
    return _SX0 + _SDX * (length - _SLEN[0]) + _SDX / 2


def _mark(x: float, y: float, color: str, dashed: bool) -> str:
    """A small triangle that points down at a column: filled for the learner's span, dashed for the course's."""
    fill, dash = ("none", ";stroke-dasharray:2 1") if dashed else (color, "")
    return (f'<polygon points="{x - 5:.1f},{y:.1f} {x + 5:.1f},{y:.1f} {x:.1f},{y + 6:.1f}" '
            f'style="fill:{fill};stroke:{color};stroke-width:1{dash}"/>')


def span_svg(got: dict, words: dict, lang: str) -> tuple:
    """For each made-up person, the share right per list length as bars, a dashed line at 50% and a mark at the
    learner's span, with the course's span dashed when it differs; True when one differs."""
    pred, ink, ink2, ink3, line = "var(--ea-pred)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-line)"
    parts, alt_rows = [], []
    off = False
    y = 8.0
    h = 34.0
    for p, results in PEOPLE.items():
        mine, course = got[p], span(results)
        off = off or mine != course
        parts.append(_t(10, y + 12, words["person"].format(p=p), 7.5, 600, ink))
        parts.append(_t(10, y + 24, words["yours"].format(v=mine), 7, 600, pred if mine == course else "var(--ea-loss-text)"))
        base = y + 8 + h
        for length in _SLEN:
            share = results.get(length)
            if share is not None:
                parts.append(_rect(_sx(length) - 9, base - h * share, 18, max(h * share, 0.8), ink3, "none", "", 1))
        parts.append(_line(_SX0, base - h / 2, _SX0 + _SDX * len(_SLEN), base - h / 2, ink2, 0.8, "3 2"))
        parts.append(_line(_SX0, base, _SX0 + _SDX * len(_SLEN), base, line, 0.8))
        if mine != course:
            parts.append(_mark(_sx(course), y, ink2, True))
        if _SLEN[0] <= mine <= _SLEN[-1]:
            parts.append(_mark(_sx(mine), y, pred if mine == course else "var(--ea-loss-text)", False))
        alt_rows.append(words["alt_person"].format(p=p, v=mine))
        y = base + 12
    for length in _SLEN:
        parts.append(_t(_sx(length), y, str(length), 7, 400, ink2, "middle"))
    parts.append(_t(_SX0 + _SDX * len(_SLEN) / 2, y + 11, words["length"], 7, 400, ink2, "middle"))
    return _svg(y + 16, words["alt_span"].format(rows="; ".join(alt_rows)), parts), off


def span_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["span"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = {}
        for p, results in PEOPLE.items():
            got = fn(dict(results))
            if type(got) is not int or not 0 <= got <= 20:
                raise ValueError("not a whole number from 0 to 20")
            out[p] = got
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = span_svg(got, words, lang)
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

# exercise 1: chunk
_C_HEAD = ("def chunk(text, size):\n"
           "    pieces = []\n"
           "    start = 0\n"
           "    while start < len(text):\n")
_C_TAIL = ("        start = start + size\n"
           "    return pieces\n")


def _ch(fill: str) -> str:
    return _C_HEAD + f"        pieces.append({fill})\n" + _C_TAIL


_C_START = _ch("...")
_C = _ch("text[start:start + size]")
_C_FIXED = _ch("text[start:size]")
_C_SHORT = _ch("text[start:start + size - 1]")
_C_ONE = _ch("text[start]")
_C_LONG = _ch("text[start:start + size + 1]")
_C_LAST = _C.replace("while start < len(text):", "while start < len(text) - 1:")

# exercise 2: span
_S_HEAD = ("def span(results):\n"
           "    longest = 0\n"
           "    for length in results:\n")
_S_TAIL = ("            longest = length\n"
           "    return longest\n")


def _sp(fill: str) -> str:
    return _S_HEAD + f"        if {fill}:\n" + _S_TAIL


_S_START = _sp("...")
_S = _sp("results[length] >= 0.5")
_S_STRICT = _sp("results[length] > 0.5")
_S_ALL = _sp("results[length] == 1.0")
_S_FLIP = _sp("results[length] < 0.5")
_S_PERCENT = _sp("results[length] >= 50")
_S_BREAK = _S.replace("            longest = length\n", "            longest = length\n        else:\n            break\n")

EXERCISES = {
    "chunk": FunctionBox(
        name="chunk",
        function="chunk",
        start=_C_START,
        solution=_C,
        visible=[("0612345678", 2), ("101000100111001110", 3), ("ABCDEFGH", 3)],
        hidden=[("ABCDEFG", 3), ("A", 5), ("", 3), ("123456", 1), ("123456", 6), ("1234567", 2),
                ("de kat zit", 4), ("0201234567", 10)],
        python_values=True,
        first=[_DOTS],
        picture=chunk_picture,
        mistakes=[
            Mistake("fixed", wrong=_C_FIXED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: every piece of yours ends at place `size`, so after the first piece, the pieces are empty. Where should a piece that begins at `start` end?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elk stuk van je functie eindigt op plaats `size`, dus na het eerste stuk zijn de stukken leeg. Waar moet een stuk eindigen dat op `start` begint?"),
            Mistake("short", wrong=_C_SHORT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: each piece is one character too short, since the place after the colon is not included. How many characters should a piece have?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elk stuk is één teken te kort, omdat de plaats na de dubbele punt niet meedoet. Hoeveel tekens hoort een stuk te hebben?"),
            Mistake("one", wrong=_C_ONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `text[start]` is one character, not a piece of `size` characters. How do you take several characters at once?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `text[start]` is één teken, geen stuk van `size` tekens. Hoe pak je meerdere tekens tegelijk?"),
            Mistake("long", wrong=_C_LONG,
                    en="`{call}` gives `{got}`, and it should give `{want}`: each piece is one character too long, so neighboring pieces overlap. Where does the next piece begin?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elk stuk is één teken te lang, dus overlappen stukken naast elkaar. Waar begint het volgende stuk?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the piece that begins at `start`.",
                      "nl": "Vervang de `...` door het stuk dat op `start` begint."},
            "arguments": {"en": "The check calls `{call}`, with a string and a size, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(text, size)`?",
                          "nl": "De check roept `{call}` aan, met een string en een grootte, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(text, size)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does each piece begin at `start` and hold `size` characters?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Begint elk stuk op `start`, met `size` tekens?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your loop also take the last character, when it is a piece on its own?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Pakt je loop ook het laatste teken, als dat teken een stuk op zich is?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return pieces`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return pieces`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: in pieces of which size do the 18 binary digits fit in a span of about seven?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in stukken van welke grootte passen de 18 binaire cijfers in een spanne van ongeveer zeven?"},
        },
    ),
    "span": FunctionBox(
        name="span",
        function="span",
        start=_S_START,
        solution=_S,
        visible=[(PEOPLE["A"],), (PEOPLE["B"],), (PEOPLE["C"],)],
        hidden=[({3: 1.0, 4: 0.25, 5: 0.5},), ({3: 0.25, 4: 0.0},), ({},), ({2: 0.5},),
                ({5: 0.75, 6: 1.0, 7: 0.5, 8: 0.5, 9: 0.0},),
                ({3: 1.0, 4: 1.0, 5: 1.0, 6: 1.0, 7: 1.0, 8: 1.0, 9: 1.0, 10: 0.5, 11: 0.0},)],
        python_values=True,
        first=[_DOTS],
        picture=span_picture,
        mistakes=[
            Mistake("strict", wrong=_S_STRICT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test leaves out a share of exactly 0.5, and half of the lists right counts for the span. Which comparison is true for 0.5 itself?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test laat een deel van precies 0,5 weg, en de helft van de lijsten goed telt mee voor de spanne. Welke vergelijking is waar voor 0,5 zelf?"),
            Mistake("all", wrong=_S_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test counts only the lengths with every list right, and the span asks for at least half. Which share is the lowest that still counts?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test telt alleen de lengtes met elke lijst goed, en de spanne vraagt minstens de helft. Welk deel is het laagste dat nog meetelt?"),
            Mistake("flip", wrong=_S_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test counts the lengths at which fewer than half of the lists came back right. Which way round should the comparison go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test telt de lengtes waarbij minder dan de helft van de lijsten goed terugkwam. Welke kant hoort de vergelijking op te gaan?"),
            Mistake("percent", wrong=_S_PERCENT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the shares in `results` go from 0 to 1, not from 0 to 100. Which number stands for half?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: de delen in `results` lopen van 0 tot 1, niet van 0 tot 100. Welk getal staat voor de helft?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test of the share: when does a length count for the span?",
                      "nl": "Vervang de `...` door de test van het deel: wanneer telt een lengte mee voor de spanne?"},
            "arguments": {"en": "The check calls `{call}`, with the results of one test, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(results)`?",
                          "nl": "De check roept `{call}` aan, met de uitkomsten van één test, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(results)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does a length count when at least half of its lists came back right?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt een lengte mee als minstens de helft van de lijsten goed terugkwam?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your loop look at every length, also after one that went badly?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Bekijkt je loop elke lengte, ook na een slechte lengte?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return longest`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return longest`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which made-up person has a span under Miller's seven?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke verzonnen persoon heeft een spanne onder de zeven van Miller?"},
        },
    ),
}

# The lesson is done when these are correct. "agent" is the choice question at the end.
REQUIRED = ["chunk", "span", "agent"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("chunk", _C_START, "empty", None),
    ("chunk", "", "empty", None),
    ("chunk", _C, "correct", None),
    ("chunk", _ch("text[start:size + start]"), "correct", None),
    ("chunk", _ch("text[start:][:size]"), "correct", None),
    ("chunk", _C_FIXED, "wrong", "fixed"),
    ("chunk", _C_SHORT, "wrong", "short"),
    ("chunk", _C_ONE, "wrong", "one"),
    ("chunk", _C_LONG, "wrong", "long"),
    ("chunk", _C_LAST, "almost", None),
    ("chunk", _ch("text[size:start + size]"), "wrong", None),
    ("chunk", _ch("text[start:start + sise]"), "error", None),
    ("chunk", _C.replace("def chunk(text, size):", "def chunk(text):"), "error", "arguments"),
    ("chunk", _C.replace("    return pieces\n", "    if len(text) < 0:\n        return pieces\n"), "wrong", "unreached"),
    ("chunk", _C.replace("return ", "result = "), "wrong", "no-return"),
    ("chunk", _C.replace("    return pieces\n", "    print(pieces)\n"), "wrong", "prints"),
    ("chunk", _C.replace("    return pieces\n", "    extra = ...\n    return pieces\n"), "wrong", "dots-left"),
    ("chunk", "x = 1\n", "wrong", "no-function"),
    ("span", _S_START, "empty", None),
    ("span", "", "empty", None),
    ("span", _S, "correct", None),
    ("span", _sp("0.5 <= results[length]"), "correct", None),
    ("span", _sp("results[length] * 2 >= 1"), "correct", None),
    ("span", _S_STRICT, "wrong", "strict"),
    ("span", _S_ALL, "wrong", "all"),
    ("span", _S_FLIP, "wrong", "flip"),
    ("span", _S_PERCENT, "wrong", "percent"),
    ("span", _S_BREAK, "almost", None),
    ("span", _sp("results[length] >= 0.25"), "wrong", None),
    ("span", _sp("result[length] >= 0.5"), "error", None),
    ("span", _S.replace("def span(results):", "def span(results, trials):"), "error", "arguments"),
    ("span", _S.replace("    return longest\n", "    if len(results) < 0:\n        return longest\n"), "wrong", "unreached"),
    ("span", _S.replace("return ", "result = "), "wrong", "no-return"),
    ("span", _S.replace("    return longest\n", "    print(longest)\n"), "wrong", "prints"),
    ("span", _S.replace("    return longest\n", "    extra = ...\n    return longest\n"), "wrong", "dots-left"),
    ("span", "x = 1\n", "wrong", "no-function"),
]
