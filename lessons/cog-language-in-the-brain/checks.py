# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-language-in-the-brain: single says whether one patient shows a single dissociation, ability
x impaired and ability y not, and double says whether a group of patients shows a double dissociation of x and y: one
patient with x impaired and y not, and one with y impaired and x not.

Sources, read for this lesson:
- English Wikipedia, "Dissociation (neuropsychology)": single dissociation, "This is done by demonstrating that a lesion
  to brain structure A disrupts function X but not function Y."; a single dissociation "provides limited and
  potentially misleading information, whereas a double dissociation can conclusively demonstrate" that two functions
  are localized in different areas; "a term that was introduced by Hans-Lukas Teuber in 1955"; "Broca's patients could
  no longer speak but could understand language" and "Wernicke's patients could no longer understand language but
  could produce jumbled speech"; "Although the neurophysiology of language is now known to be more complicated than
  described by Broca or Wernicke".
- English Wikipedia, "Expressive aphasia": "characterized by partial loss of the ability to produce language", "although
  comprehension generally remains intact"; "A person with expressive aphasia will exhibit effortful speech."; "Speech
  generally includes important content words but leaves out function words"; "It is caused by acquired damage to the
  frontal regions of the brain, such as Broca's area."
- English Wikipedia, "Receptive aphasia": "Patients with Wernicke's aphasia often have fluent speech", "but the content
  may lack meaning or include incorrect or made-up words"; "Patients diagnosed with Wernicke's aphasia can show severe
  language comprehension deficits"; "Wernicke's aphasia is most commonly caused by a lesion in the posterior superior
  temporal gyrus".
- English Wikipedia, "Broca's area": "Language processing has been linked to Broca's area since Pierre Paul Broca
  reported impairments in two patients."; Leborgne was "almost completely unable to produce any words or phrases" and,
  asked a question, could only say the syllable "tan" again and again; after Leborgne's death, a lesion was found on
  the surface of the left frontal lobe; "Lelong was another patient of Broca's."; in 2007, the preserved brains of both
  were reinspected with high-resolution MRI (Dronkers, Plaisant, Iba-Zizen and Cabanis, Brain, Vol. 130, No. 5 (2007),
  pp. 1432-1441): "other areas besides Broca's area may also have contributed to the patients' reduced productive
  speech."; "Lesions to Broca's area alone do not result in Broca's aphasia, nor do Broca's aphasic patients
  necessarily have lesions in Broca's area." The year of Broca's reports was not checked, so the lesson gives none.
- English Wikipedia, "Carl Wernicke" (1848-1905): "While studying with Meynert in 1874, Wernicke published Der
  Aphasische Symptomencomplex."; sensory aphasia as "fluent but disordered speech, impaired understanding of speech, and
  impaired silent reading"; "However, the location of damage determined which aphasia a patient developed."
- Evelina Fedorenko, Michael K. Behr and Nancy Kanwisher, "Functional specificity for high-level linguistic processing
  in the human brain", PNAS, Vol. 108, No. 39 (2011), pp. 16428-16433, doi 10.1073/pnas.1112937108: fMRI found the
  language regions in each participant, then tested arithmetic, working memory, cognitive control and music; "We find
  little or no response in language regions to these nonlinguistic functions."; "most of the key cortical regions
  engaged in high-level linguistic processing are not engaged by mental arithmetic"; "These data support a clear
  distinction between language and other cognitive processes"; "Forty-eight right-handed participants"; from the
  introduction: "The neuropsychological literature features striking dissociations between deficits in linguistic and
  nonlinguistic abilities".
- Evelina Fedorenko, Anna A. Ivanova and Tamar I. Regev, "The language network as a natural kind within the broader
  landscape of the human brain", Nature Reviews Neuroscience (2024), doi 10.1038/s41583-024-00802-4: "we describe the
  'core' language network, which includes left-hemisphere frontal and temporal areas"; "independent of input and
  output modalities, causally important for language and language-selective"; the systems of knowledge and reasoning
  "are sometimes engaged during language use but are not language-selective".
- Martin Schrimpf and colleagues, "The neural architecture of language: Integrative modeling converges on predictive
  processing", PNAS, Vol. 118, No. 45 (2021), e2105646118, doi 10.1073/pnas.2105646118: "we examined the relationships
  between 43 diverse state-of-the-art ANN language models"; "Models that perform better at predicting the next word in
  a sequence also better predict brain measurements"; "strongly correlated with model accuracy on the next-word
  prediction task (but not other language tasks)"; the best model, GPT2-xl, predicts two of the datasets "at close to
  100% of the noise ceiling".

The patients A to E, their scores on speaking, understanding and arithmetic, and the cutoff of 70 are made up for this
lesson; so is the dissociation of language and arithmetic in their scores. Every value a learner's code gives back is
shown through html.escape."""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-language-in-the-brain"
LANGS = ("en", "nl")
# ======== the course's data and functions =================================================================================


class Named(dict):
    """A dict that shows itself by its name, as the check writes the call: PATIENTS, or PATIENTS["A"]."""

    def __init__(self, name: str, items: dict):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return Named(self.name, {k: copy.deepcopy(v, memo) for k, v in self.items()})


CUTOFF = 70   # a score below 70 counts as impaired

# Made-up scores of five made-up patients, out of 100, on tests of speaking, understanding and arithmetic.
_SCORES = {"A": {"speak": 22, "understand": 88, "math": 90},
           "B": {"speak": 84, "understand": 30, "math": 86},
           "C": {"speak": 35, "understand": 40, "math": 92},
           "D": {"speak": 45, "understand": 86, "math": 38},
           "E": {"speak": 91, "understand": 89, "math": 94}}
PATIENTS = Named("PATIENTS", {k: Named(f'PATIENTS["{k}"]', v) for k, v in _SCORES.items()})
TASKS = ["speak", "understand", "math"]


def single(scores, x, y):
    hurt_x = scores[x] < CUTOFF
    hurt_y = scores[y] < CUTOFF
    return hurt_x and not hurt_y


def double(patients, x, y):
    one_way = False
    other_way = False
    for scores in patients.values():
        if single(scores, x, y):
            one_way = True
        if single(scores, y, x):
            other_way = True
    return one_way and other_way


def numbers() -> dict:
    """The course's numbers that the text uses."""
    return {"single_su": [k for k, v in PATIENTS.items() if single(v, "speak", "understand")],
            "single_us": [k for k, v in PATIENTS.items() if single(v, "understand", "speak")],
            "double": {f"{x}-{y}": double(PATIENTS, x, y) for x in TASKS for y in TASKS if x != y}}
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
        "speak": "speaking",
        "understand": "understanding",
        "impaired": "impaired",
        "alt": "Made-up scores of two patients, out of 100. A scores 22 on speaking and 88 on understanding; B scores 84 "
               "on speaking and 30 on understanding. A score below 70 counts as impaired: speaking in A, understanding "
               "in B. The two lines cross.",
    },
    "nl": {
        "speak": "spreken",
        "understand": "begrijpen",
        "impaired": "aangetast",
        "alt": "Verzonnen scores van twee patiënten, op 100. A scoort 22 op spreken en 88 op begrijpen; B scoort 84 op "
               "spreken en 30 op begrijpen. Een score onder 70 telt als aangetast: het spreken bij A, het begrijpen bij "
               "B. De twee lijnen kruisen elkaar.",
    },
}

_IX0, _IX1, _IY0, _IY100 = 110.0, 230.0, 110.0, 14.0   # the idea picture: the two tasks, and where 0 and 100 are


def _iy(v: float) -> float:
    return _IY0 + (_IY100 - _IY0) * v / 100


def idea_picture(lang: str) -> str:
    """Two made-up patients whose lines cross: a double dissociation of speaking and understanding, in ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3, line = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-line)"
    parts = [_rect(70, _iy(CUTOFF), 200, _iy(0) - _iy(CUTOFF), "var(--ea-inset)", "none", "", 0),
             _t(74, _iy(0) - 5, w["impaired"], 7, 400, ink2)]
    for v in (0, 100):
        parts.append(_line(70, _iy(v), 270, _iy(v), line, 0.8))
        parts.append(_t(64, _iy(v) + 2.5, str(v), 7, 400, ink2, "end"))
    parts.append(_line(70, _iy(CUTOFF), 270, _iy(CUTOFF), ink3, 1, "3 2"))
    parts.append(_t(64, _iy(CUTOFF) + 2.5, str(CUTOFF), 7, 400, ink2, "end"))
    for x, key in ((_IX0, "speak"), (_IX1, "understand")):
        parts.append(_t(x, _iy(0) + 13, w[key], 8, 600, ink2, "middle"))
    for name, color in (("A", ink), ("B", ink2)):
        s = _SCORES[name]
        y1, y2 = _iy(s["speak"]), _iy(s["understand"])
        parts.append(_line(_IX0, y1, _IX1, y2, color, 1.6))
        for x, y in ((_IX0, y1), (_IX1, y2)):
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" style="fill:{color}"/>')
        parts.append(_t(_IX0 - 8, y1 + 3, name, 8.5, 700, color, "end"))
        parts.append(_t(_IX1 + 8, y2 + 3, name, 8.5, 700, color))
    return _svg(130, w["alt"], parts)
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
        "single": {
            "title": "Your single() on five patients",
            "intro": "Each row is a patient of the made-up `PATIENTS`, with a bar for each score; a bar that ends left of the dashed line, below 70, is impaired. The two columns on the right are what your `single` gives for the patient.",
            "none": "Once your `single` gives back `True` or `False` for each patient, the answers appear here.",
            "right": "Right: A and D have speaking impaired and understanding not, and B the other way round. Which two patients together make a double dissociation?",
            "off": "Some of your answers differ from the course's, drawn in a dashed box. Is your answer `True` only when `hurt_x` is `True` and `hurt_y` is `False`?",
        },
        "double": {
            "title": "Your double() on every pair of abilities",
            "intro": "Each cell is what your `double` gives for `PATIENTS`, with the ability of the row as `x` and the ability of the column as `y`.",
            "none": "Once your `double` gives back `True` or `False` for each pair, the answers appear here.",
            "right": "Right: speaking and understanding are doubly dissociated, by A and B, and so are understanding and arithmetic, by B and D. For speaking and arithmetic, only one way shows: A has speaking impaired and arithmetic not. Which patient would you still need?",
            "off": "Some of your answers differ from the course's, drawn in a dashed box. Does `other_way` become `True` for a patient with `y` impaired and `x` not?",
        },
        "alt_single": "Your single on five patients: {rows}",
        "alt_double": "Your double on each pair of abilities: {rows}",
        "alt_row": "{label}: {value}",
    },
    "nl": {
        "single": {
            "title": "Je single() op vijf patiënten",
            "intro": "Elke rij is een patiënt uit de verzonnen `PATIENTS`, met een staaf voor elke score; een staaf links van de gestippelde streep, onder 70, is aangetast. De twee kolommen rechts geven wat je `single` voor de patiënt teruggeeft.",
            "none": "Zodra je `single` voor elke patiënt `True` of `False` teruggeeft, verschijnen hier de antwoorden.",
            "right": "Goed: bij A en D is het spreken aangetast en het begrijpen niet, en bij B is het andersom. Welke twee patiënten samen vormen een dubbele dissociatie?",
            "off": "Sommige antwoorden wijken af van de course; de course staat in een gestippeld kader. Is je antwoord alleen `True` als `hurt_x` `True` is en `hurt_y` `False`?",
        },
        "double": {
            "title": "Je double() op elk paar vermogens",
            "intro": "Elk vak geeft wat je `double` voor `PATIENTS` teruggeeft, met het vermogen van de rij als `x` en het vermogen van de kolom als `y`.",
            "none": "Zodra je `double` voor elk paar `True` of `False` teruggeeft, verschijnen hier de antwoorden.",
            "right": "Goed: spreken en begrijpen zijn dubbel gedissocieerd, door A en B, en begrijpen en rekenen ook, door B en D. Voor spreken en rekenen is er slechts één richting: bij A is het spreken aangetast en het rekenen niet. Welke patiënt heb je nog nodig?",
            "off": "Sommige antwoorden wijken af van de course; de course staat in een gestippeld kader. Wordt `other_way` `True` voor een patiënt met `y` aangetast en `x` niet?",
        },
        "alt_single": "Je single op vijf patiënten: {rows}",
        "alt_double": "Je double op elk paar vermogens: {rows}",
        "alt_row": "{label}: {value}",
    },
}


def _answer(x: float, y: float, got, want) -> list:
    """The learner's answer at (x, y), in color; where it differs, in the loss color with the course's answer beside it
    in a dashed box."""
    if got is want:
        return [_t(x, y, repr(got), 8, 700, "var(--ea-pred)", "middle", _MONO)]
    return [_t(x - 14, y, repr(got), 8, 700, "var(--ea-loss-text)", "middle", _MONO),
            _rect(x + 2, y - 9, 26, 12, "none", "var(--ea-ink-3)", "2 1.5", 2),
            _t(x + 15, y, repr(want), 7, 400, "var(--ea-ink-2)", "middle", _MONO)]


_COL, _SCALE, _PAIRS = 58.0, 0.4, (("speak", "understand"), ("understand", "speak"))


def single_svg(got: dict, words_: dict) -> tuple:
    """A row per patient with a bar per score, and the learner's single for the two pairs; True when one differs."""
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts, rows, off = [], [], False
    parts.append(_t(262, 9, "single(scores, x, y)", 7, 400, ink2, "middle", _MONO))
    for c, (x, y) in enumerate(_PAIRS):
        parts.append(_t(230 + 64 * c, 19, f"{x},", 7, 400, ink2, "middle", _MONO))
        parts.append(_t(230 + 64 * c, 27, y, 7, 400, ink2, "middle", _MONO))
    for k, task in enumerate(TASKS):
        x0 = 22 + k * _COL
        parts.append(_t(x0, 27, task, 7.5, 600, ink2, "start", _MONO))
        parts.append(_line(x0 + CUTOFF * _SCALE, 31, x0 + CUTOFF * _SCALE, 119, ink3, 1, "3 2"))
    for r, name in enumerate(PATIENTS):
        y = 42 + r * 18
        scores = PATIENTS[name]
        parts.append(_t(8, y, name, 8.5, 700, ink))
        for k, task in enumerate(TASKS):
            x0 = 22 + k * _COL
            hurt = scores[task] < CUTOFF
            parts.append(_rect(x0, y - 7, scores[task] * _SCALE, 8, ink2 if hurt else "var(--ea-line)", "none", "", 1))
            parts.append(_t(x0 + 100 * _SCALE + 2.5, y, str(scores[task]), 6.5, 400, ink2))
        values = []
        for c, (x, y_) in enumerate(_PAIRS):
            want = single(scores, x, y_)
            off = off or got[name][c] is not want
            parts += _answer(230 + 64 * c, y, got[name][c], want)
            values.append(repr(got[name][c]))
        rows.append(words_["alt_row"].format(label=name, value=", ".join(values)))
    return _svg(124, words_["alt_single"].format(rows="; ".join(rows)), parts), off


def single_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words_ = YOURS_TEXT[lang]["single"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = {name: [fn(copy.deepcopy(PATIENTS[name]), x, y) for x, y in _PAIRS] for name in PATIENTS}
        if not all(type(v) is bool for row in out.values() for v in row):
            raise ValueError("not True or False")
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = single_svg(got, words_)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def double_svg(got: dict, words_: dict) -> tuple:
    """A cell per pair of abilities with the learner's double; True when one differs."""
    ink2, ink3 = "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts, rows, off = [], [], False
    xs = {task: 140 + 65 * k for k, task in enumerate(TASKS)}
    parts.append(_t(8, 14, "x ↓   y →", 7.5, 400, ink2))
    for task in TASKS:
        parts.append(_t(xs[task], 14, task, 8, 600, ink2, "middle", _MONO))
    for r, x in enumerate(TASKS):
        y = 36 + r * 22
        parts.append(_t(96, y, x, 8, 600, ink2, "end", _MONO))
        for task in TASKS:
            if task == x:
                parts.append(_t(xs[task], y, "—", 8, 400, ink3, "middle"))
                continue
            want = double(PATIENTS, x, task)
            off = off or got[(x, task)] is not want
            parts += _answer(xs[task], y, got[(x, task)], want)
            rows.append(words_["alt_row"].format(label=f"{x}, {task}", value=repr(got[(x, task)])))
    return _svg(90, words_["alt_double"].format(rows="; ".join(rows)), parts), off


def double_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words_ = YOURS_TEXT[lang]["double"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = {(x, y): fn(copy.deepcopy(PATIENTS), x, y) for x in TASKS for y in TASKS if x != y}
        if not all(type(v) is bool for v in out.values()):
            raise ValueError("not True or False")
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = double_svg(got, words_)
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

# exercise 1: single
_S_HEAD = ("def single(scores, x, y):\n"
           "    hurt_x = scores[x] < CUTOFF\n"
           "    hurt_y = scores[y] < CUTOFF\n")


def _sg(fill: str) -> str:
    return _S_HEAD + f"    return {fill}\n"


_S_START = _sg("...")
_S = _sg("hurt_x and not hurt_y")
_S_ONLY = _sg("hurt_x")
_S_FLIP = _sg("hurt_y and not hurt_x")
_S_BOTH = _sg("hurt_x and hurt_y")
_S_EITHER = _sg("hurt_x != hurt_y")

_PA, _PB, _PC, _PD, _PE = (PATIENTS[k] for k in "ABCDE")

# exercise 2: double, with the course's single given
_D_HEAD = ("def double(patients, x, y):\n"
           "    one_way = False\n"
           "    other_way = False\n"
           "    for scores in patients.values():\n"
           "        if single(scores, x, y):\n"
           "            one_way = True\n")


def _dg(fill: str) -> str:
    return _D_HEAD + f"        if {fill}:\n            other_way = True\n    return one_way and other_way\n"


_D_START = _dg("...")
_D = _dg("single(scores, y, x)")
_D_SAME = _dg("single(scores, x, y)")
_D_NOT = _dg("not single(scores, x, y)")
_D_SELF = _dg("single(scores, x, x)")
_D_Y = _dg("scores[y] < CUTOFF")

_FEW = {"A": _PA, "E": _PE}   # one way only

EXERCISES = {
    "single": FunctionBox(
        name="single",
        function="single",
        start=_S_START,
        solution=_S,
        names={"CUTOFF": CUTOFF, "PATIENTS": PATIENTS},
        visible=[(_PA, "speak", "understand"), (_PC, "speak", "understand"), (_PE, "speak", "understand")],
        hidden=[(_PB, "speak", "understand"), (_PB, "understand", "speak"), (_PA, "understand", "speak"),
                (_PA, "speak", "math"), (_PD, "math", "understand"), (_PD, "math", "speak"),
                ({"speak": 70, "understand": 69}, "speak", "understand"),
                ({"speak": 69, "understand": 70}, "speak", "understand")],
        python_values=True,
        first=[_DOTS],
        picture=single_picture,
        mistakes=[
            Mistake("only", wrong=_S_ONLY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `True` whenever `x` is impaired, even when `y` is impaired too. Does such a patient show that the two can be harmed apart?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft `True` zodra `x` aangetast is, ook als `y` aangetast is. Laat zo'n patiënt zien dat de twee los van elkaar schade oplopen?"),
            Mistake("flip", wrong=_S_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `True` for the reverse pattern, `y` impaired and `x` not. Which of the two should be impaired?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft `True` voor het omgekeerde patroon, `y` aangetast en `x` niet. Welke van de twee hoort aangetast te zijn?"),
            Mistake("both", wrong=_S_BOTH,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `True` when both abilities are impaired. Which of the two should stay intact?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft `True` als beide vermogens aangetast zijn. Welke van de twee hoort intact te blijven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what `single` gives back: whether `x` is impaired and `y` is not.",
                      "nl": "Vervang de `...` door wat `single` teruggeeft: of `x` aangetast is en `y` niet."},
            "arguments": {"en": "The check calls `{call}`, with the scores of a patient and two abilities, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(scores, x, y)`?",
                          "nl": "De check roept `{call}` aan, met de scores van een patiënt en twee vermogens, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(scores, x, y)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your answer `True` only when `hurt_x` is `True` and `hurt_y` is `False`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je antwoord alleen `True` als `hurt_x` `True` is en `hurt_y` `False`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your function give `True` when `y` is impaired and `x` is not?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie `True` als `y` aangetast is en `x` niet?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with a `return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met een regel met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which patients show speaking and understanding harmed apart?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke patiënten lopen spreken en begrijpen los van elkaar schade op?"},
        },
    ),
    "double": FunctionBox(
        name="double",
        function="double",
        start=_D_START,
        solution=_D,
        names={"single": single, "CUTOFF": CUTOFF, "PATIENTS": PATIENTS},
        visible=[(PATIENTS, "speak", "understand"), (_FEW, "speak", "understand"), (PATIENTS, "understand", "math")],
        hidden=[(PATIENTS, "speak", "math"), (PATIENTS, "math", "speak"), (PATIENTS, "understand", "speak"),
                (PATIENTS, "math", "understand"), (PATIENTS, "speak", "speak"), ({"A": _PA}, "speak", "understand"),
                ({"A": _PA, "C": _PC}, "speak", "understand"), ({"B": _PB, "D": _PD}, "understand", "math"),
                ({}, "speak", "understand")],
        python_values=True,
        first=[_DOTS],
        picture=double_picture,
        mistakes=[
            Mistake("same", wrong=_D_SAME,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `other_way` looks for the same pattern as `one_way`, `x` impaired and `y` not. Which pattern is the other way?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `other_way` zoekt hetzelfde patroon als `one_way`, `x` aangetast en `y` niet. Welk patroon is de andere richting?"),
            Mistake("negated", wrong=_D_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `other_way` becomes `True` for any patient without the first pattern, such as a patient with nothing impaired. Which pattern should the other patient show?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `other_way` wordt `True` voor elke patiënt zonder het eerste patroon, zoals een patiënt bij wie niets aangetast is. Welk patroon hoort de andere patiënt te tonen?"),
            Mistake("self", wrong=_D_SELF,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `other_way` compares an ability with itself, and an ability cannot be impaired and intact at once, so `other_way` stays `False`. Which two abilities should the other way compare?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `other_way` vergelijkt een vermogen met zichzelf, en een vermogen kan niet tegelijk aangetast en intact zijn, dus blijft `other_way` `False`. Welke twee vermogens hoort de andere richting te vergelijken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition under which a patient shows the other way.",
                      "nl": "Vervang de `...` door de voorwaarde waaronder een patiënt de andere richting toont."},
            "arguments": {"en": "The check calls `{call}`, with a dict of patients and two abilities, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(patients, x, y)`?",
                          "nl": "De check roept `{call}` aan, met een dict van patiënten en twee vermogens, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(patients, x, y)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does `other_way` become `True` for a patient with `y` impaired and `x` not?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Wordt `other_way` `True` voor een patiënt met `y` aangetast en `x` niet?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your condition check that `x` is intact in that patient too?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Kijkt je voorwaarde ook of `x` bij de patiënt intact is?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return one_way and other_way`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return one_way and other_way`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which pairs of abilities are doubly dissociated in the five patients?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke paren vermogens zijn bij de vijf patiënten dubbel gedissocieerd?"},
        },
    ),
}

# The lesson is done when these are correct. "predict" is the choice question at the end.
REQUIRED = ["single", "double", "predict"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("single", _S_START, "empty", None),
    ("single", "", "empty", None),
    ("single", _S, "correct", None),
    ("single", _sg("not hurt_y and hurt_x"), "correct", None),
    ("single", _sg("scores[x] < CUTOFF and scores[y] >= CUTOFF"), "correct", None),
    ("single", _S_ONLY, "wrong", "only"),
    ("single", _S_FLIP, "wrong", "flip"),
    ("single", _S_BOTH, "wrong", "both"),
    ("single", _S_EITHER, "almost", None),
    ("single", _sg("not hurt_y"), "wrong", None),
    ("single", _sg("hurt_x and not hurt_z"), "error", None),
    ("single", _S.replace("def single(scores, x, y):", "def single(scores, x):"), "error", "arguments"),
    ("single", _S.replace("    return hurt_x and not hurt_y\n", "    if x == y:\n        return hurt_x and not hurt_y\n"), "wrong", "unreached"),
    ("single", _S.replace("    return hurt_x and not hurt_y\n", "    result = hurt_x and not hurt_y\n"), "wrong", "no-return"),
    ("single", _S.replace("    return hurt_x and not hurt_y\n", "    print(hurt_x and not hurt_y)\n"), "wrong", "prints"),
    ("single", _S.replace("    return hurt_x and not hurt_y\n", "    extra = ...\n    return hurt_x and not hurt_y\n"), "wrong", "dots-left"),
    ("single", "x = 1\n", "wrong", "no-function"),
    ("double", _D_START, "empty", None),
    ("double", "", "empty", None),
    ("double", _D, "correct", None),
    ("double", _dg("single(scores, y, x) == True"), "correct", None),
    ("double", _dg("scores[y] < CUTOFF and scores[x] >= CUTOFF"), "correct", None),
    ("double", _D_SAME, "wrong", "same"),
    ("double", _D_NOT, "wrong", "negated"),
    ("double", _D_SELF, "wrong", "self"),
    ("double", _D_Y, "almost", None),
    ("double", _dg("scores[x] > 90"), "wrong", None),
    ("double", _dg("single(score, y, x)"), "error", None),
    ("double", _D.replace("def double(patients, x, y):", "def double(patients, x):"), "error", "arguments"),
    ("double", _D.replace("    return one_way and other_way\n", "    if x == y:\n        return one_way and other_way\n"), "wrong", "unreached"),
    ("double", _D.replace("    return one_way and other_way\n", "    result = one_way and other_way\n"), "wrong", "no-return"),
    ("double", _D.replace("    return one_way and other_way\n", "    print(one_way and other_way)\n"), "wrong", "prints"),
    ("double", _D.replace("    return one_way and other_way\n", "    extra = ...\n    return one_way and other_way\n"), "wrong", "dots-left"),
    ("double", "x = 1\n", "wrong", "no-function"),
]
