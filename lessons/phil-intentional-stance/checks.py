# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-intentional-stance: intentionality is the aboutness of minds, and Dennett's intentional
stance predicts a system by treating it as if it has beliefs and desires, next to the physical stance and the design
stance. The course describes five systems, a thermostat, a chess program, a commuter, a chatbot and a broken thermostat,
by a desire and beliefs about which action leads where, written in by hand, and by what each did. The worked example
prints the chess program's desire and beliefs; the learner writes predict, which gives the action that by the beliefs
leads to the desire, and hits, which counts how often a prediction came true. The pictures show four systems with what
the learner's predict gives, and the five systems with what the learner's hits counts. And a choice: what do good
predictions show about whether a neighbor and a chatbot really have beliefs? The problem of other minds.

Sources, read on 30 November 2026. Stanford Encyclopedia of Philosophy: P. Jacob, "Intentionality" (first published
7 August 2003, revised 7 February 2023): "In philosophy, intentionality is the power of minds and mental states to be
about, to represent, or to stand for, things"; F. Brentano (1874), "Psychology from an Empirical Standpoint": "the
intentional (or mental) inexistence of an object"; "Brentano held that intentionality is the hallmark of the mental.";
the thesis that "all and only mental states exhibit intentionality"; the distinction between original and derived
intentionality (J. Haugeland 1981, J. Searle 1980, 1983, 1992), and that Dennett doubts a sharp line between them
(summarized, not quoted). D. C. Dennett, "Intentional Systems", The Journal of Philosophy 68 (4), 25 February 1971,
87-106: an intentional system is "a system whose behavior can be (at least sometimes) explained and predicted by
relying on ascriptions to the system of beliefs and desires."; from the design stance "we make predictions solely from
knowledge or assumptions about the system's functional design"; from the physical stance "our predictions are based on
the actual physical state of the particular object."; "this third stance, with its assumption of rationality, is the
Intentional stance"; to be taken "Whenever we have reason to suppose the assumption of optimal design is warranted, and
doubt the practicality of prediction from the design or physical stance."; "Lingering doubts about whether the
chess-playing computer really has beliefs and desires are misplaced"; "the definition of Intentional systems I have
given does not say that Intentional systems really have beliefs and desires."; "The decision to adopt the strategy is
pragmatic, and is not intrinsically right or wrong." A. Avramides, "Other Minds" (first published 2 May 2019, revised
19 December 2023): "how do I know (or how can I justify the belief) that other beings exist who have thoughts,
feelings and other mental attributes?"; J. S. Mill (1865 [1872]), the argument from analogy: "they have bodies like me,
which I know in my own case, to be the antecedent condition of feelings."; the objection that "in the case of other
minds the conclusion is logically uncheckable." The five systems, their beliefs, desires and actions are the course's
own example. Every value a learner's code gives back is shown through html.escape."""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-intentional-stance"
LANGS = ("en", "nl")

# ======== the five systems ================================================================================================

# Each system: what it wants, what it believes about which action leads where, and what it did. The beliefs and the
# desire are what someone taking the intentional stance ascribes to the system; the course writes them in by hand. The
# broken thermostat has the same beliefs and desire as the thermostat, and a loose wire keeps its heating off.
SYSTEMS = [
    {"name": "thermostat", "desire": "warmer",
     "beliefs": [{"action": "heat off", "leads_to": "cooler"}, {"action": "heat on", "leads_to": "warmer"}],
     "did": "heat on"},
    {"name": "chess program", "desire": "win",
     "beliefs": [{"action": "push pawn", "leads_to": "draw"}, {"action": "take queen", "leads_to": "win"}],
     "did": "take queen"},
    {"name": "commuter", "desire": "stay dry",
     "beliefs": [{"action": "take umbrella", "leads_to": "stay dry"}, {"action": "take bike", "leads_to": "be early"}],
     "did": "take umbrella"},
    {"name": "chatbot", "desire": "help",
     "beliefs": [{"action": "small talk", "leads_to": "chat"}, {"action": "answer", "leads_to": "help"}],
     "did": "answer"},
    {"name": "broken thermostat", "desire": "warmer",
     "beliefs": [{"action": "heat off", "leads_to": "cooler"}, {"action": "heat on", "leads_to": "warmer"}],
     "did": "heat off"},
]
THERMOSTAT, CHESS, COMMUTER, CHATBOT, BROKEN = SYSTEMS
SHOWN = [THERMOSTAT, CHESS, COMMUTER, CHATBOT]   # the four systems of the picture of predict


def predict(beliefs, desire):
    for belief in beliefs:
        if belief["leads_to"] == desire:
            return belief["action"]
    return "nothing"


def hits(predicted, did):
    count = 0
    for name in did:
        if predicted[name] == did[name]:
            count = count + 1
    return count


PREDICTED = {s["name"]: predict(s["beliefs"], s["desire"]) for s in SYSTEMS}   # made with the course's predict
DID = {s["name"]: s["did"] for s in SYSTEMS}


def numbers() -> dict:
    return {"systems": len(SYSTEMS),
            "predicted": [predict(s["beliefs"], s["desire"]) for s in SHOWN],
            "hits": hits(PREDICTED, DID),
            "each": [hits({s["name"]: PREDICTED[s["name"]]}, {s["name"]: s["did"]}) for s in SYSTEMS]}


# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:430px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "top": "three ways to predict a chess program's move",
        "stances": [["physical stance", "look at the currents in its chip", "works, far too much work"],
                    ["design stance", "read the code it was built from", "works, too much work"],
                    ["intentional stance", "it wants to win and knows the board", "predicts: take queen"]],
        "alt": "Three ways to predict a chess program's move. The physical stance looks at the currents in its chip: it works, and it is far too much work. The design stance reads the code it was built from: it works, and it is too much work. The intentional stance assumes it wants to win and knows the board, and predicts that it takes the queen.",
    },
    "nl": {
        "top": "drie manieren om een schaakzet te voorspellen",
        "stances": [["physical stance", "kijk naar de stroompjes in de chip", "kan, veel te veel werk"],
                    ["design stance", "lees de code waarmee het gebouwd is", "kan, te veel werk"],
                    ["intentional stance", "het wil winnen en kent het bord", "voorspelt: take queen"]],
        "alt": "Drie manieren om de zet van een schaakprogramma te voorspellen. De physical stance kijkt naar de stroompjes in de chip: dat kan, en het is veel te veel werk. De design stance leest de code waarmee het programma gebouwd is: dat kan, en het is te veel werk. De intentional stance neemt aan dat het programma wil winnen en het bord kent, en voorspelt dat het de koningin slaat.",
    },
}


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    parts = [_t(165, 14, w["top"], 10.5, 600, "var(--ea-ink)", "middle")]
    for k, (name, look, verdict) in enumerate(w["stances"]):
        y = 24 + k * 50
        last = k == len(w["stances"]) - 1
        parts += [_rect(4, y, 322, 44, "var(--ea-inset)", "var(--ea-ink)" if last else "var(--ea-line)"),
                  _t(12, y + 18, name, 10.5, 600, "var(--ea-ink)"),
                  _t(12, y + 33, look, 8.5, 400, "var(--ea-ink-2)"),
                  _t(318, y + 26, verdict, 9, 600 if last else 400, "var(--ea-ink)" if last else "var(--ea-ink-2)", "end")]
    return _svg(24 + 3 * 50, w["alt"], parts)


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


def _texted(fn):
    """The learner's predict, made to give back a text or stop."""
    def mine(beliefs, desire):
        got = fn(copy.deepcopy(beliefs), desire)
        if type(got) is not str:
            raise TypeError("not a text")
        return got
    return mine


def _counted(fn):
    """The learner's hits, made to give back a whole number or stop."""
    def mine(predicted, did):
        got = fn(dict(predicted), dict(did))
        if type(got) is not int:
            raise TypeError("not a whole number")
        return got
    return mine


YOURS_TEXT = {
    "en": {
        "predict": {
            "title": "What your predict expects of four systems",
            "intro": "Four of the course's systems, each with its desire and its beliefs: an action, and what the system believes that action leads to. On the right, what your `predict` gives for each.",
            "none": "Your `predict` does not give back a text yet, such as `\"heat on\"`. The picture appears when it does.",
            "right": "Right: for each system, your `predict` picks the action that, by its beliefs, leads to what it wants. The same few lines predict a thermostat, a chess program, a commuter and a chatbot, whatever each is made of.",
            "off": "A purple prediction differs from the course. Does your `predict` give the action of the first belief that leads to the desire?",
        },
        "hits": {
            "title": "What your hits counts",
            "intro": "The five systems with what the intentional stance predicts, `PREDICTED`, and what each did, `DID`. On the right, what your `hits` gives for each system on its own, and below, for all five together.",
            "none": "Your `hits` does not give back a whole number yet, such as `4`. The picture appears when it does.",
            "right": "Right: four hits out of five. The stance worked for the thermostat, the chess program, the commuter and the chatbot. It missed the broken thermostat, where a loose wire keeps the heating off: only the physical stance finds that. And no hit shows whether a system really has beliefs.",
            "off": "A purple number differs from the course. Does your `hits` add one for each name where the prediction and the action are the same?",
        },
        "heads": ["system and desire", "beliefs: action → result", "yours"],
        "wants": "wants:",
        "cols": ["system", "predicted", "did", "yours"],
        "all": "all five together",
        "names": {"thermostat": "thermostat", "chess program": "chess program", "commuter": "commuter",
                  "chatbot": "chatbot", "broken thermostat": "broken thermostat"},
        "alt_predict": "Four systems with their desire, their beliefs and what your predict gives: {rows}.",
        "alt_hits": "Five systems with what was predicted, what each did and what your hits gives: {rows}; all five together: {total}.",
    },
    "nl": {
        "predict": {
            "title": "Wat je predict van vier systemen verwacht",
            "intro": "Vier systemen van de course, elk met een verlangen en overtuigingen: een handeling, en waar de handeling volgens het systeem toe leidt. Rechts wat je `predict` voor elk systeem geeft.",
            "none": "Je `predict` geeft nog geen tekst terug, zoals `\"heat on\"`. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: voor elk systeem kiest je `predict` de handeling die volgens de overtuigingen leidt tot wat het systeem wil. Dezelfde paar regels voorspellen een thermostaat, een schaakprogramma, een forens en een chatbot, waar elk ook van gemaakt is.",
            "off": "Een paarse voorspelling verschilt van de course. Geeft je `predict` de handeling van de eerste overtuiging die tot het verlangen leidt?",
        },
        "hits": {
            "title": "Wat je hits telt",
            "intro": "De vijf systemen met wat de intentional stance voorspelt, `PREDICTED`, en wat elk systeem deed, `DID`. Rechts wat je `hits` voor elk systeem apart geeft, en onderaan voor alle vijf samen.",
            "none": "Je `hits` geeft nog geen heel getal terug, zoals `4`. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: vier treffers van de vijf. De stance werkte voor de thermostaat, het schaakprogramma, de forens en de chatbot. De stance miste bij de kapotte thermostaat, waar een losse draad de verwarming uit houdt: alleen de physical stance vindt dat. En geen treffer laat zien of een systeem echt overtuigingen heeft.",
            "off": "Een paars getal verschilt van de course. Telt je `hits` er één bij voor elke naam waar de voorspelling en de handeling gelijk zijn?",
        },
        "heads": ["systeem en verlangen", "overtuigingen: handeling → gevolg", "jouw code"],
        "wants": "wil:",
        "cols": ["systeem", "voorspeld", "deed", "jouw code"],
        "all": "alle vijf samen",
        "names": {"thermostat": "thermostaat", "chess program": "schaakprogramma", "commuter": "forens",
                  "chatbot": "chatbot", "broken thermostat": "kapotte thermostaat"},
        "alt_predict": "Vier systemen met het verlangen, de overtuigingen en wat je predict geeft: {rows}.",
        "alt_hits": "Vijf systemen met wat voorspeld was, wat elk systeem deed en wat je hits geeft: {rows}; alle vijf samen: {total}.",
    },
}


def _short(text_: str, n: int = 13) -> str:
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


def _chip(cx: float, y: float, width: float, label: str, differs: bool) -> list:
    return [_rect(cx - width / 2, y, width, 18, "var(--ea-data-wash)", "var(--ea-loss)" if differs else "var(--ea-data)",
                  "3 2" if differs else ""),
            _t(cx, y + 12.5, label, 8.5, 400, "var(--ea-loss-text)" if differs else "var(--ea-data-text)", "middle", _MONO)]


def predict_svg(said: list, w: dict) -> tuple:
    """For each system of SHOWN, its desire and beliefs, and what the learner's predict gives; a prediction that differs
    from the course's is purple. Gives the svg and the number of predictions that differ."""
    parts = [_t(8, 12, w["heads"][0], 8.5, 600, "var(--ea-ink-2)"), _t(112, 12, w["heads"][1], 8.5, 600, "var(--ea-ink-2)"),
             _t(284, 12, w["heads"][2], 8.5, 600, "var(--ea-ink-2)", "middle")]
    off, rows = 0, []
    for k, (system, got) in enumerate(zip(SHOWN, said)):
        y = 20 + k * 40
        parts.append(_line(4, y, 326, y, "var(--ea-line)", 1))
        name = w["names"][system["name"]]
        parts += [_t(8, y + 15, name, 10, 600, "var(--ea-ink)"),
                  _t(8, y + 29, w["wants"], 8.5, 400, "var(--ea-ink-2)"),
                  _t(8 + 4.6 * len(w["wants"]) + 4, y + 29, system["desire"], 8.5, 400, "var(--ea-ink)", "start", _MONO)]
        for j, belief in enumerate(system["beliefs"]):
            parts.append(_t(112, y + 15 + 14 * j, f'{belief["action"]} → {belief["leads_to"]}', 8, 400, "var(--ea-ink)",
                            "start", _MONO))
        differs = got != predict(system["beliefs"], system["desire"])
        off += differs
        parts += _chip(284, y + 11, 78, _short(got), differs)
        rows.append(f'{name} {got}')
    return _svg(20 + len(SHOWN) * 40 + 4, w["alt_predict"].format(rows="; ".join(rows)), parts), off


_X = [8.0, 116.0, 200.0, 296.0]   # where the four columns of the picture of hits begin; the last is a center


def hits_svg(each: list, total: int, w: dict) -> tuple:
    """The five systems with what was predicted and what each did, the learner's hits for each one on its own and for
    all five together; a number that differs from the course's is purple. Gives the svg and the number that differ."""
    parts = [_t(x, 12, head, 8.5, 600, "var(--ea-ink-2)", "middle" if k == 3 else "start")
             for k, (x, head) in enumerate(zip(_X, w["cols"]))]
    off, rows = 0, []
    for k, (system, got) in enumerate(zip(SYSTEMS, each)):
        y = 18 + k * 22
        parts.append(_line(4, y, 326, y, "var(--ea-line)", 1))
        name = w["names"][system["name"]]
        mine = PREDICTED[system["name"]]
        parts += [_t(_X[0], y + 14.5, name, 9, 600, "var(--ea-ink)"),
                  _t(_X[1], y + 14.5, mine, 8.5, 400, "var(--ea-ink)", "start", _MONO),
                  _t(_X[2], y + 14.5, system["did"], 8.5, 400, "var(--ea-ink)", "start", _MONO)]
        differs = got != hits({system["name"]: mine}, {system["name"]: system["did"]})
        off += differs
        parts += _chip(_X[3], y + 2, 34, _short(str(got), 5), differs)
        rows.append(f'{name} {mine} {system["did"]} {got}')
    y = 18 + len(SYSTEMS) * 22
    differs = total != hits(PREDICTED, DID)
    off += differs
    parts += [_line(4, y, 326, y, "var(--ea-ink-2)", 1.2), _t(_X[0], y + 15.5, w["all"], 9, 600, "var(--ea-ink)")]
    parts += _chip(_X[3], y + 4, 34, _short(str(total), 5), differs)
    alt = w["alt_hits"].format(rows="; ".join(rows), total=total)
    return _svg(y + 26, alt, parts), off


def predict_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["predict"], YOURS_TEXT[lang]
    fn = _fn(seen)
    said = _STOPPED if fn is None else _call(lambda: [_texted(fn)(s["beliefs"], s["desire"]) for s in SHOWN])
    if type(said) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = predict_svg(said, words)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def hits_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["hits"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: ([_counted(fn)({s["name"]: PREDICTED[s["name"]]}, {s["name"]: s["did"]})
                                                      for s in SYSTEMS], _counted(fn)(PREDICTED, DID)))
    if type(got) is not tuple:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = hits_svg(got[0], got[1], words)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


# ======== the exercises ===================================================================================================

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

# exercise 1: predict
_P_HEAD = ("def predict(beliefs, desire):\n"
           "    for belief in beliefs:\n")
_P_TAIL = ('            return belief["action"]\n'
           '    return "nothing"\n')


def _pr(fill: str) -> str:
    return _P_HEAD + f"        if {fill}:\n" + _P_TAIL


_P_START = _pr("...")
_P = _pr('belief["leads_to"] == desire')
_P_FLIP = _pr('belief["leads_to"] != desire')
_P_ACTION = _pr('belief["action"] == desire')
_P_WHOLE = _pr("belief == desire")

# exercise 2: hits
_H_HEAD = ("def hits(predicted, did):\n"
           "    count = 0\n"
           "    for name in did:\n")
_H_TAIL = ("            count = count + 1\n"
           "    return count\n")


def _hi(fill: str) -> str:
    return _H_HEAD + f"        if {fill}:\n" + _H_TAIL


_H_START = _hi("...")
_H = _hi("predicted[name] == did[name]")
_H_FLIP = _hi("predicted[name] != did[name]")
_H_ALL = _hi("True")
_H_WHOLE = _hi("predicted == did")


class Named(list):
    """A list of the lesson's, written in the check's messages by its name."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return [copy.deepcopy(x, memo) for x in self]


class NamedDict(dict):
    """A dictionary of the lesson's, written in the check's messages by its name."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


def _beliefs(system: dict, name: str) -> Named:
    return Named(system["beliefs"], f'{name}["beliefs"]')


_TH, _CH = _beliefs(THERMOSTAT, "THERMOSTAT"), _beliefs(CHESS, "CHESS")
_CO, _CB = _beliefs(COMMUTER, "COMMUTER"), _beliefs(CHATBOT, "CHATBOT")
_PREDICTED, _DID = NamedDict(PREDICTED, "PREDICTED"), NamedDict(DID, "DID")
_FOUR = ["thermostat", "chess program", "commuter", "chatbot"]

EXERCISES = {
    "predict": FunctionBox(
        name="predict",
        function="predict",
        start=_P_START,
        solution=_P,
        visible=[(_TH, "warmer"), (_CH, "win")],
        hidden=[(_CB, "help"), (_CO, "stay dry"), (_CO, "be early"), (_TH, "cooler"), (_TH, "win"), ([], "win"),
                (_CH, "draw"), (_CB, "chat"),
                ([{"action": "clean", "leads_to": "dust gone"}, {"action": "charge", "leads_to": "clean"}], "clean"),
                ([{"action": "take bus", "leads_to": "be early"}, {"action": "take bike", "leads_to": "be early"}],
                 "be early")],
        first=[_DOTS],
        picture=predict_picture,
        mistakes=[
            Mistake("flip", wrong=_P_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your `predict` gives the action of a belief that does not lead to the desire. Which belief fits what the system wants?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `predict` geeft de handeling van een overtuiging die niet tot het verlangen leidt. Welke overtuiging past bij wat het systeem wil?"),
            Mistake("action", wrong=_P_ACTION,
                    en="`{call}` gives {got}, and it should give {want}: your `predict` compares the action itself with the desire. Which value of the belief says where the action leads?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `predict` vergelijkt de handeling zelf met het verlangen. Welke waarde van de overtuiging zegt waar de handeling toe leidt?"),
            Mistake("whole", wrong=_P_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: your `predict` compares the whole belief, a dictionary, with the desire, a text, and the two are never equal. Which value of the belief should equal the desire?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `predict` vergelijkt de hele overtuiging, een dictionary, met het verlangen, een tekst, en de twee zijn nooit gelijk. Welke waarde van de overtuiging moet gelijk zijn aan het verlangen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for this belief: what its action leads to is the desire.",
                      "nl": "Vervang de `...` door de voorwaarde voor deze overtuiging: de handeling leidt tot het verlangen."},
            "arguments": {"en": "The check calls `{call}`, with a list of beliefs and a desire, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(beliefs, desire)`?",
                          "nl": "De check roept `{call}` aan, met een lijst overtuigingen en een verlangen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(beliefs, desire)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `predict` give the action of the first belief that leads to the desire?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je `predict` de handeling van de eerste overtuiging die tot het verlangen leidt?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for every system and every desire?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elk systeem en elk verlangen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return \"nothing\"`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return \"nothing\"`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: what does your `predict` need to know about each system, and what does it never look at?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wat moet je `predict` van elk systeem weten, en waar kijkt je `predict` nooit naar?"},
        },
    ),
    "hits": FunctionBox(
        name="hits",
        function="hits",
        start=_H_START,
        solution=_H,
        visible=[(_PREDICTED, _DID), (_DID, _DID)],
        hidden=[(_PREDICTED, _PREDICTED), ({}, {}), ({"chatbot": "answer"}, {"chatbot": "small talk"}),
                ({"chatbot": "answer"}, {"chatbot": "answer"}),
                ({n: PREDICTED[n] for n in _FOUR}, {n: DID[n] for n in _FOUR}),
                ({"thermostat": "heat off", "chess program": "push pawn", "commuter": "take umbrella"},
                 {"thermostat": "heat on", "chess program": "take queen", "commuter": "take umbrella"}),
                (_DID, _PREDICTED)],
        first=[_DOTS],
        picture=hits_picture,
        mistakes=[
            Mistake("flip", wrong=_H_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your `hits` counts the systems that did not do what was predicted: the misses. What should it count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `hits` telt de systemen die niet deden wat voorspeld was: de missers. Wat moet je `hits` tellen?"),
            Mistake("all", wrong=_H_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your `hits` counts every system, the ones with a wrong prediction included. When is it a hit?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `hits` telt elk systeem, ook de systemen waar de voorspelling niet klopte. Wanneer is het een treffer?"),
            Mistake("whole", wrong=_H_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: your `hits` compares the two whole dictionaries, so one difference makes every system a miss. Which two values should it compare for each `name`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `hits` vergelijkt de twee hele dictionaries, dus maakt één verschil van elk systeem een misser. Welke twee waarden moet je `hits` voor elke `name` vergelijken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a hit: for this name, the prediction and the action are the same.",
                      "nl": "Vervang de `...` door de voorwaarde voor een treffer: voor deze naam zijn de voorspelling en de handeling gelijk."},
            "arguments": {"en": "The check calls `{call}`, with two dictionaries, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(predicted, did)`?",
                          "nl": "De check roept `{call}` aan, met twee dictionaries, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(predicted, did)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `hits` add one for each name where the prediction and the action are the same?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt je `hits` er één bij voor elke naam waar de voorspelling en de handeling gelijk zijn?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for dictionaries of any size?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij dictionaries van elke grootte?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return count`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return count`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: where did the intentional stance miss, and which stance explains what happened there?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar miste de intentional stance, en welke stance verklaart wat daar gebeurde?"},
        },
    ),
}

# The lesson is done when these are correct. "minds" is the choice question at the end.
REQUIRED = ["predict", "hits", "minds"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("predict", _P_START, "empty", None),
    ("predict", "", "empty", None),
    ("predict", _P, "correct", None),
    ("predict", _pr('desire == belief["leads_to"]'), "correct", None),
    ("predict", _pr('not belief["leads_to"] != desire'), "correct", None),
    ("predict", _pr('belief.get("leads_to") == desire'), "correct", None),
    ("predict", _P_FLIP, "wrong", "flip"),
    ("predict", _P_ACTION, "wrong", "action"),
    ("predict", _P_WHOLE, "wrong", "whole"),
    ("predict", _pr('belief["leads_to"] == "win"'), "wrong", None),
    ("predict", _pr('belief["leads_to"] == desire and desire != "help"'), "almost", None),
    ("predict", _pr('belief["leads"] == desire'), "error", None),
    ("predict", _P.replace("def predict(beliefs, desire):", "def predict(beliefs):"), "error", "arguments"),
    ("predict", _P.replace('    return "nothing"\n', '    if desire == 0:\n        return "nothing"\n'), "wrong", "unreached"),
    ("predict", _P.replace('return belief["action"]', 'result = belief["action"]').replace('return "nothing"', 'result = "nothing"'),
     "wrong", "no-return"),
    ("predict", _P.replace('return belief["action"]', 'print(belief["action"])').replace('    return "nothing"\n', ""),
     "wrong", "prints"),
    ("predict", _P.replace('    return "nothing"\n', '    extra = ...\n    return "nothing"\n'), "wrong", "dots-left"),
    ("predict", "x = 1\n", "wrong", "no-function"),
    ("hits", _H_START, "empty", None),
    ("hits", "", "empty", None),
    ("hits", _H, "correct", None),
    ("hits", _hi("did[name] == predicted[name]"), "correct", None),
    ("hits", _hi("not predicted[name] != did[name]"), "correct", None),
    ("hits", _hi("predicted.get(name) == did[name]"), "correct", None),
    ("hits", _H_FLIP, "wrong", "flip"),
    ("hits", _H_ALL, "wrong", "all"),
    ("hits", _H_WHOLE, "wrong", "whole"),
    ("hits", _hi('predicted[name] == did["chatbot"]'), "wrong", None),
    ("hits", _hi("predicted[name] == did[name] and len(did) > 1"), "almost", None),
    ("hits", _hi("predicted[nam] == did[name]"), "error", None),
    ("hits", _H.replace("def hits(predicted, did):", "def hits(predicted):"), "error", "arguments"),
    ("hits", _H.replace("    return count\n", "    if count == -1:\n        return count\n"), "wrong", "unreached"),
    ("hits", _H.replace("    return count\n", "    result = count\n"), "wrong", "no-return"),
    ("hits", _H.replace("    return count\n", "    print(count)\n"), "wrong", "prints"),
    ("hits", _H.replace("    return count\n", "    extra = ...\n    return count\n"), "wrong", "dots-left"),
    ("hits", "x = 1\n", "wrong", "no-function"),
]
