# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-imitation-game: Turing's imitation game. Turing (Mind, 1950) set the question "Can
machines think?" aside as too meaningless and put a game in its place: an interrogator questions two hidden players in
writing and must tell them apart; then a machine takes the part of one of them. Turing predicted that in about fifty
years an average interrogator would not have more than 70 percent chance of making the right identification after
five minutes of questioning, and answered nine objections. The learner counts the outcome of a made-up contest of 36
rounds: share_right, the judges' share of right picks, and share_after, the share for one length of chat, so that the
learner sees that this machine stays below Turing's bar after five minutes and not after ten. The pictures show the
game, the 36 rounds with the learner's share between guessing and Turing's bar, and the learner's share for each
length of chat. And a choice: which of the nine objections a sentence about a chatbot is closest to.

Sources, read on 29 November 2026: the opening of Turing's paper, section 1, "The Imitation Game" (a copy on a course
page of the University of Maryland, Baltimore County): "I propose to consider the question, "Can machines think?"", the
game with a man (A), a woman (B) and an interrogator (C), typewritten answers and a teleprinter, and "What will happen
when a machine takes the part of A in this game?"; the Stanford Encyclopedia of Philosophy, "The Turing Test" (winter
2005 edition): "too meaningless", the prediction with "a storage capacity of about 10^9" and "70 percent chance",
the prediction about the use of words at the end of the century, the nine objections by name, Lady Lovelace's
"The Analytical Engine has no pretensions to originate anything.", and Descartes' "Discourse on the Method" with
"they could never use words, or put together signs, as we do in order to declare our thoughts to others". The contest
of 36 rounds is the course's own. Every value a learner's code gives back is shown through html.escape."""
import ast
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-imitation-game"
LANGS = ("en", "nl")

# ======== the contest =====================================================================================================

# A contest made up by the course: 36 rounds. In each round, a judge chats by typing with a person and a machine for
# 2, 5 or 10 minutes, then says which one is the machine. "right" is True when the judge picked the machine.
MINUTES = [2, 5, 10]
_PICKS = {
    2: [True, False, True, False, False, True, True, False, True, False, True, False],    # 6 of 12: like guessing
    5: [False, True, True, True, False, True, True, False, True, True, False, True],      # 8 of 12
    10: [True, True, True, False, True, True, True, True, False, True, True, True],       # 10 of 12
}
ROUNDS = [{"minutes": m, "right": _PICKS[m][k]} for k in range(12) for m in MINUTES]   # in the order played
RIGHTS = [one["right"] for one in ROUNDS]
SAMPLE = ROUNDS[:6]          # the rounds of the worked example
GUESSING = 0.5               # a judge who only guesses picks right half the time
TURING_BAR = 0.7             # Turing: not more than 70 percent chance after five minutes


def share_right(rights):
    """The share of rounds in which the judge picked right."""
    right = 0
    for was_right in rights:
        if was_right:
            right = right + 1
    return right / len(rights)


def share_after(rounds, minutes):
    """The share of right picks among the rounds that lasted `minutes` minutes."""
    right = 0
    total = 0
    for one in rounds:
        if one["minutes"] == minutes:
            total = total + 1
            if one["right"]:
                right = right + 1
    return right / total


def reaches_bar(share) -> bool:
    """Turing's prediction holds when the judges pick right no more than 70 percent of the time."""
    return share <= TURING_BAR


def numbers() -> dict:
    after = [share_after(ROUNDS, m) for m in MINUTES]
    return {"rounds": len(ROUNDS), "right": sum(RIGHTS), "fooled": len(RIGHTS) - sum(RIGHTS),
            "share": share_right(RIGHTS), "after": after, "reaches": [reaches_bar(s) for s in after],
            "per_minutes": [sum(1 for one in ROUNDS if one["minutes"] == m) for m in MINUTES],
            "right_per_minutes": [sum(1 for one in ROUNDS if one["minutes"] == m and one["right"]) for m in MINUTES],
            "sample_right": sum(one["right"] for one in SAMPLE), "sample_share": share_right([o["right"] for o in SAMPLE]),
            "sample_minutes": [one["minutes"] for one in SAMPLE]}


# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size}px;'
            f'font-weight:{weight};fill:{fill}">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none", dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="2" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2{dashed}"/>')


def _dot(x: float, y: float, r: float, fill: str, stroke: str = "var(--ea-page)", width: float = 1.2) -> str:
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}"/>')


def _num(x: float, lang: str) -> str:
    """A share as the texts write it: 0.5, 0.67, 1; in Dutch with a decimal comma."""
    out = str(int(x)) if x == int(x) else f"{x:.2f}".rstrip("0")
    return out.replace(".", ",") if lang == "nl" else out


IDEA_TEXT = {
    "en": {
        "judge": "judge (C)", "question": "Which is the machine?", "typed": "typed", "unseen": "out of sight",
        "a": "A: machine", "b": "B: person", "guess": "guessing", "bar": "Turing's bar",
        "axis": "share of rounds in which the judge picks right",
        "alt": "On the left, the judge, C, who asks which of the two hidden players is the machine. The judge's questions and their answers go back and forth as typed text. Out of sight, on the right, sit A, the machine, and B, a person. Below, a scale from 0 to 1 for the share of rounds in which the judge picks right: a dot at 0.5, what guessing gives, and a dashed line at 0.7, Turing's bar.",
    },
    "nl": {
        "judge": "beoordelaar (C)", "question": "Welke is de machine?", "typed": "getypt", "unseen": "uit het zicht",
        "a": "A: machine", "b": "B: mens", "guess": "gokken", "bar": "grens van Turing",
        "axis": "aandeel rondes waarin de beoordelaar goed kiest",
        "alt": "Links de beoordelaar, C: de beoordelaar vraagt welke van de twee verborgen spelers de machine is. De vragen van de beoordelaar en de antwoorden gaan heen en weer als getypte tekst. Uit het zicht, rechts, zitten A, de machine, en B, een mens. Onderaan een schaal van 0 tot 1 voor het aandeel rondes waarin de beoordelaar goed kiest: een stip bij 0,5, wat gokken oplevert, en een gestippelde lijn bij 0,7, de grens van Turing.",
    },
}

# the scale from 0 to 1 that the idea and the first picture share
_S0, _S1 = 30, 300


def _sx(share: float) -> float:
    return _S0 + (_S1 - _S0) * min(max(share, 0), 1)


def _scale(lang: str, y: float, labels: dict) -> list:
    """The scale of shares at height y: ticks with their numbers, guessing and Turing's bar above."""
    parts = [_line(_S0, y, _S1, y, "var(--ea-ink-3)", 1)]
    for v in (0, GUESSING, TURING_BAR, 1):
        parts += [_line(_sx(v), y - 3, _sx(v), y + 3, "var(--ea-ink-3)", 1),
                  _t(_sx(v), y + 14, _num(v, lang), 10, 400, "var(--ea-ink-2)", "middle")]
    parts += [_dot(_sx(GUESSING), y, 3.5, "var(--ea-ink-2)", "var(--ea-ink-2)", 1),
              _t(_sx(GUESSING) - 6, y - 12, labels["guess"], 10, 400, "var(--ea-ink-2)", "end"),
              _line(_sx(TURING_BAR), y - 24, _sx(TURING_BAR), y + 4, "var(--ea-ink)", 1.4, "4 3"),
              _t(_sx(TURING_BAR) + 5, y - 15, labels["bar"], 10, 600, "var(--ea-ink)")]
    return parts


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    parts = [_rect(8, 34, 100, 34, "var(--ea-inset)", "var(--ea-ink-3)"),
             _t(58, 55, w["judge"], 11, 600, "var(--ea-ink)", "middle"),
             _t(8, 88, w["question"], 10, 400, "var(--ea-ink-2)"),
             _line(160, 18, 160, 104, "var(--ea-ink-3)", 1.5, "4 3"),
             _t(160, 12, w["unseen"], 9.5, 400, "var(--ea-ink-2)", "middle"),
             _rect(196, 26, 126, 30, "var(--ea-inset)", "var(--ea-ink-3)"),
             _t(259, 45, w["a"], 11, 600, "var(--ea-ink)", "middle"),
             _rect(196, 70, 126, 30, "var(--ea-inset)", "var(--ea-ink-3)"),
             _t(259, 89, w["b"], 11, 600, "var(--ea-ink)", "middle"),
             _line(108, 51, 196, 41, "var(--ea-ink-2)", 1.2),
             _line(108, 51, 196, 85, "var(--ea-ink-2)", 1.2),
             _t(112, 40, w["typed"], 9.5, 400, "var(--ea-ink-2)")]
    parts += _scale(lang, 152, w)
    parts.append(_t(165, 184, w["axis"], 10, 400, "var(--ea-ink-2)", "middle"))
    return _svg(192, w["alt"], parts)


# ======== what the learner's function makes ==============================================================================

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


def _number(x) -> bool:
    """A number the picture can place: an int or a float up to a million, not True or False, not nan."""
    return isinstance(x, (int, float)) and not isinstance(x, bool) and x == x and abs(x) <= 1e6


def _same(a: float, b: float) -> bool:
    return abs(a - b) <= 1e-9


YOURS_TEXT = {
    "en": {
        "share_right": {
            "title": "Your count of the contest",
            "intro": "The 36 rounds of the contest, a row for each length of chat: a full dot where the judge picked the machine, a purple ring where the judge was fooled. Below, the scale from 0 to 1 with the share your `share_right` gives for the whole log.",
            "none": "Your `share_right` does not give back a number yet: the picture appears when it does.",
            "right": "Your share is {s}: the judges picked right in {n} of the 36 rounds and were fooled in {f}. That is below Turing's bar of 0.7, and well above the 0.5 of guessing.",
            "off": "The purple mark differs from the course's share. Do you divide the number of right picks by the number of rounds?",
            "yours": "yours: {s}", "judge_right": "judge right", "fooled": "judge fooled", "row": "{m} min",
            "guess": "guessing", "bar": "Turing's bar",
            "alt": "Thirty-six dots in three rows, one row each for chats of 2, 5 and 10 minutes: a full dot for a round in which the judge picked the machine, a purple ring for a round in which the judge was fooled. Below, a scale from 0 to 1 with guessing at 0.5, Turing's bar at 0.7, and a mark at the share your function gives.",
        },
        "share_after": {
            "title": "Your share per length of chat",
            "intro": "A bar for each length of chat, as high as the share your `share_after` gives for the rounds of that length. The dashed lines are guessing, at 0.5, and Turing's bar, at 0.7.",
            "none": "Your `share_after` does not give back a number for every length yet: the picture appears when it does.",
            "right": "After 2 minutes, the judges do no better than guessing: {a}. After 5 minutes, {b}: just below Turing's bar, so this made-up machine reaches it. After 10 minutes, {c}: with more time, the judges catch the machine more often.",
            "off": "A purple bar differs from the course's share. Do you count only the rounds that lasted exactly `minutes` minutes?",
            "guess": "guessing 0.5", "bar": "Turing's bar 0.7", "row": "{m} min",
            "alt": "Three bars, for chats of 2, 5 and 10 minutes, each as high as the share of right picks your function gives for that length, on a scale from 0 to 1. Dashed lines mark guessing at 0.5 and Turing's bar at 0.7; a purple bar differs from the course's share.",
        },
    },
    "nl": {
        "share_right": {
            "title": "Jouw telling van de wedstrijd",
            "intro": "De 36 rondes van de wedstrijd, een rij voor elke lengte van het gesprek: een volle stip waar de beoordelaar de machine aanwees, een paarse ring waar de beoordelaar werd beetgenomen. Daaronder de schaal van 0 tot 1 met het aandeel dat je `share_right` voor het hele logboek geeft.",
            "none": "Je `share_right` geeft nog geen getal terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je aandeel is {s}: de beoordelaars kozen goed in {n} van de 36 rondes en werden {f} keer beetgenomen. Dat ligt onder de grens van Turing, 0,7, en ruim boven de 0,5 van gokken.",
            "off": "De paarse streep verschilt van het aandeel van de course. Deel je het aantal goede keuzes door het aantal rondes?",
            "yours": "jij: {s}", "judge_right": "goed gekozen", "fooled": "beetgenomen", "row": "{m} min",
            "guess": "gokken", "bar": "grens van Turing",
            "alt": "Zesendertig stippen in drie rijen, een rij voor gesprekken van 2, 5 en 10 minuten: een volle stip voor een ronde waarin de beoordelaar de machine aanwees, een paarse ring voor een ronde waarin de beoordelaar werd beetgenomen. Daaronder een schaal van 0 tot 1 met gokken bij 0,5, de grens van Turing bij 0,7 en een streep bij het aandeel dat je functie geeft.",
        },
        "share_after": {
            "title": "Jouw aandeel per lengte van het gesprek",
            "intro": "Een balk voor elke lengte van het gesprek, zo hoog als het aandeel dat je `share_after` geeft voor de rondes van deze lengte. De gestippelde lijnen zijn gokken, bij 0,5, en de grens van Turing, bij 0,7.",
            "none": "Je `share_after` geeft nog niet voor elke lengte een getal terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Na 2 minuten doen de beoordelaars het niet beter dan gokken: {a}. Na 5 minuten {b}: net onder de grens van Turing, dus haalt deze verzonnen machine de grens. Na 10 minuten {c}: met meer tijd betrappen de beoordelaars de machine vaker.",
            "off": "Een paarse balk verschilt van het aandeel van de course. Tel je alleen de rondes die precies `minutes` minuten duurden?",
            "guess": "gokken 0,5", "bar": "grens van Turing 0,7", "row": "{m} min",
            "alt": "Drie balken, voor gesprekken van 2, 5 en 10 minuten, elk zo hoog als het aandeel goede keuzes dat je functie voor deze lengte geeft, op een schaal van 0 tot 1. Gestippelde lijnen geven gokken bij 0,5 en de grens van Turing bij 0,7 aan; een paarse balk verschilt van het aandeel van de course.",
        },
    },
}

# the grid of rounds: a row for each length of chat, 12 rounds in each
_G_X0, _G_DX, _G_Y0, _G_DY = 56, 22, 18, 22
_SCALE_Y = 136


def share_right_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["share_right"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(list(RIGHTS)))
    if got is _STOPPED or not _number(got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    f = numbers()
    same = _same(got, f["share"])
    parts = []
    for row, m in enumerate(MINUTES):
        y = _G_Y0 + row * _G_DY
        parts.append(_t(4, y + 4, w["row"].format(m=m), 10, 400, "var(--ea-ink-2)"))
        for k, picked in enumerate(_PICKS[m]):
            x = _G_X0 + k * _G_DX
            parts.append(_dot(x, y, 5, "var(--ea-ink)", "var(--ea-ink)", 1) if picked
                         else _dot(x, y, 5, "none", "var(--ea-loss)", 1.4))
    legend_y = _G_Y0 + len(MINUTES) * _G_DY + 2
    parts += [_dot(_G_X0, legend_y, 4, "var(--ea-ink)", "var(--ea-ink)", 1),
              _t(_G_X0 + 9, legend_y + 4, w["judge_right"], 10, 400, "var(--ea-ink-2)"),
              _dot(_G_X0 + 120, legend_y, 4, "none", "var(--ea-loss)", 1.4),
              _t(_G_X0 + 129, legend_y + 4, w["fooled"], 10, 400, "var(--ea-ink-2)")]
    parts += _scale(lang, _SCALE_Y, w)
    x = _sx(got)
    color, text_color = ("var(--ea-ink)", "var(--ea-ink)") if same else ("var(--ea-loss)", "var(--ea-loss-text)")
    label_x = min(max(x, 40), 290)
    parts += [_line(x, _SCALE_Y - 9, x, _SCALE_Y + 5, color, 2.6),
              _t(label_x, _SCALE_Y + 30, w["yours"].format(s=_num(got, lang)), 10, 600, text_color, "middle")]
    svg = _svg(_SCALE_Y + 38, w["alt"], parts)
    if same:
        said = _note(w["right"].format(s=_num(got, lang), n=f["right"], f=f["fooled"]))
    else:
        said = _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# the bars: a share of 0 at the baseline, 1 at the top
_B_BASE, _B_TOP = 150, 40
_B_X = {2: 150, 5: 220, 10: 290}
_B_W = 36


def _by(share: float) -> float:
    return _B_BASE - (_B_BASE - _B_TOP) * min(max(share, 0), 1.1)


def share_after_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["share_after"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn([dict(one) for one in ROUNDS], m) for m in MINUTES])
    if type(got) is not list or not all(_number(v) for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    f = numbers()
    parts = [_line(4, _by(GUESSING), 326, _by(GUESSING), "var(--ea-ink-3)", 1, "3 3"),
             _t(4, _by(GUESSING) - 4, w["guess"], 10, 400, "var(--ea-ink-2)"),
             _line(4, _by(TURING_BAR), 326, _by(TURING_BAR), "var(--ea-ink)", 1.2, "4 3"),
             _t(4, _by(TURING_BAR) - 4, w["bar"], 10, 600, "var(--ea-ink)")]
    for m, v, want in zip(MINUTES, got, f["after"]):
        same = _same(v, want)
        top = _by(v)
        parts += [_rect(_B_X[m] - _B_W / 2, top, _B_W, _B_BASE - top, "var(--ea-ink-3)" if same else "var(--ea-loss)"),
                  _t(_B_X[m], _B_BASE + 30, _num(v, lang), 11, 600, "var(--ea-ink)" if same else "var(--ea-loss-text)",
                     "middle"),
                  _t(_B_X[m], _B_BASE + 14, w["row"].format(m=m), 10, 600 if m == 5 else 400,
                     "var(--ea-ink)" if m == 5 else "var(--ea-ink-2)", "middle")]
    parts.append(_line(4, _B_BASE, 326, _B_BASE, "var(--ea-ink-3)", 1))
    svg = _svg(_B_BASE + 38, w["alt"], parts)
    if all(_same(v, want) for v, want in zip(got, f["after"])):
        said = _note(w["right"].format(a=_num(got[0], lang), b=_num(got[1], lang), c=_num(got[2], lang)))
    else:
        said = _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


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

# exercise 1: share_right
_R_HEAD = ("def share_right(rights):\n"
           "    right = 0\n"
           "    for was_right in rights:\n"
           "        if was_right:\n"
           "            right = right + 1\n")


def _r(fill: str) -> str:
    return _R_HEAD + f"    return {fill}\n"


_R_START = _r("...")
_R = _r("right / len(rights)")
_R_COUNT = _r("right")
_R_FLIPPED = _r("len(rights) / right")
_R_FOOLED = _r("(len(rights) - right) / len(rights)")

# the rounds the check shows first in exercise 2
SHOWN_ROUNDS = [{"minutes": 5, "right": True}, {"minutes": 2, "right": False}, {"minutes": 5, "right": False}]

# exercise 2: share_after
_A_HEAD = ("def share_after(rounds, minutes):\n"
           "    right = 0\n"
           "    total = 0\n"
           "    for one in rounds:\n")
_A_TAIL = ("            total = total + 1\n"
           "            if one[\"right\"]:\n"
           "                right = right + 1\n"
           "    return right / total\n")


def _a(fill: str) -> str:
    return _A_HEAD + f"        if {fill}:\n" + _A_TAIL


_A_START = _a("...")
_A = _a('one["minutes"] == minutes')
_A_RIGHT = _a('one["right"]')
_A_UP_TO = _a('one["minutes"] <= minutes')
_A_AT_LEAST = _a('one["minutes"] >= minutes')


def _rounds(*pairs) -> list:
    return [{"minutes": m, "right": r} for m, r in pairs]


EXERCISES = {
    "share_right": FunctionBox(
        name="share_right",
        function="share_right",
        start=_R_START,
        solution=_R,
        visible=[([True, True, False, True],), ([True, False],)],
        hidden=[(list(RIGHTS),)] + [(list(_PICKS[m]),) for m in MINUTES]
               + [([False, False, False],), ([True],), ([False, True, True],)],
        first=[_DOTS],
        picture=share_right_picture,
        mistakes=[
            Mistake("count", wrong=_R_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: you give back in how many rounds the judge picked right. A share is out of all the rounds: what do you divide by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft terug in hoeveel rondes de beoordelaar goed koos. Een aandeel is op alle rondes samen: door welk getal deel je?"),
            Mistake("flipped", wrong=_R_FLIPPED,
                    en="`{call}` gives {got}, and it should give {want}: a share lies between 0 and 1, and yours is larger than 1. Which number goes on top of the division, and which one below?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een aandeel ligt tussen 0 en 1, en het jouwe is groter dan 1. Welk getal staat boven de deelstreep, en welk getal eronder?"),
            Mistake("fooled", wrong=_R_FOOLED,
                    en="`{call}` gives {got}, and it should give {want}: you count the rounds in which the judge was fooled. Which rounds does the share of right picks count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de rondes waarin de beoordelaar werd beetgenomen. Welke rondes telt het aandeel goede keuzes?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the judge's share of right picks: a number from 0 to 1, made from `right` and the number of rounds.",
                      "nl": "Vervang de `...` door het aandeel goede keuzes van de beoordelaar: een getal van 0 tot 1, gemaakt van `right` en het aantal rondes."},
            "arguments": {"en": "The check calls `{call}`, with one list, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rights)`?",
                          "nl": "De check roept `{call}` aan, met één lijst, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rights)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you divide the number of right picks by the number of rounds?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deel je het aantal goede keuzes door het aantal rondes?"},
            "almost": {"en": "Right for the two lists the check shows first. But `{call}` gives {got}, and it should give {want}. Does your share hold for any number of rounds?",
                       "nl": "Goed voor de twee lijsten die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je aandeel bij elk aantal rondes?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: where does the share of the whole log lie, between guessing and Turing's bar?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar ligt het aandeel van het hele logboek, tussen gokken en de grens van Turing?"},
        },
    ),
    "share_after": FunctionBox(
        name="share_after",
        function="share_after",
        start=_A_START,
        solution=_A,
        visible=[([dict(one) for one in SHOWN_ROUNDS], 5), ([dict(one) for one in SHOWN_ROUNDS], 2)],
        hidden=[([dict(one) for one in ROUNDS], m) for m in MINUTES]
               + [(_rounds((5, False), (2, True)), 5), (_rounds((20, True), (10, False)), 10), (_rounds((5, True)), 5)],
        first=[_DOTS],
        picture=share_after_picture,
        mistakes=[
            Mistake("right", wrong=_A_RIGHT,
                    en="`{call}` gives {got}, and it should give {want}: you keep the rounds in which the judge picked right, so every round you count is a right one. Which rounds belong in the count: the right ones, or the ones that lasted `minutes` minutes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt de rondes waarin de beoordelaar goed koos, dus is elke ronde die je telt goed. Welke rondes horen bij de telling: de goede, of de rondes die `minutes` minuten duurden?"),
            Mistake("up-to", wrong=_A_UP_TO,
                    en="`{call}` gives {got}, and it should give {want}: you count the shorter chats too. Should a round of 2 minutes count when you ask for 5?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de kortere gesprekken mee. Hoort een ronde van 2 minuten erbij als je om 5 vraagt?"),
            Mistake("at-least", wrong=_A_AT_LEAST,
                    en="`{call}` gives {got}, and it should give {want}: you count the longer chats too. Should a round of 5 minutes count when you ask for 2?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de langere gesprekken mee. Hoort een ronde van 5 minuten erbij als je om 2 vraagt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a round that lasted `minutes` minutes: `one[\"minutes\"]` compared with `minutes`.",
                      "nl": "Vervang de `...` door de voorwaarde voor een ronde die `minutes` minuten duurde: `one[\"minutes\"]` vergeleken met `minutes`."},
            "arguments": {"en": "The check calls `{call}`, with a list of rounds and a number of minutes, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rounds, minutes)`?",
                          "nl": "De check roept `{call}` aan, met een lijst rondes en een aantal minuten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rounds, minutes)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you count only the rounds in which `one[\"minutes\"]` is the same as `minutes`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je alleen de rondes waarin `one[\"minutes\"]` gelijk is aan `minutes`?"},
            "almost": {"en": "Right for the rounds the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition keep out the rounds of every other length?",
                       "nl": "Goed voor de rondes die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Houdt je voorwaarde de rondes van elke andere lengte buiten?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return right / total`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return right / total`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: after how many minutes does the machine stay below Turing's bar, and when do the judges catch it more often?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: na hoeveel minuten blijft de machine onder de grens van Turing, en wanneer betrappen de beoordelaars de machine vaker?"},
        },
    ),
}

# The lesson is done when these are correct. "objection" is the choice question at the end.
REQUIRED = ["share_right", "share_after", "objection"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("share_right", _R_START, "empty", None),
    ("share_right", "", "empty", None),
    ("share_right", _R, "correct", None),
    ("share_right", _r("right / len(rights) * 1.0"), "correct", None),
    ("share_right", _r("1 - (len(rights) - right) / len(rights)"), "correct", None),
    ("share_right", _R_COUNT, "wrong", "count"),
    ("share_right", _R_FLIPPED, "wrong", "flipped"),
    ("share_right", _R_FOOLED, "wrong", "fooled"),
    ("share_right", _r("right / 2"), "wrong", None),
    ("share_right", _r("round(right / len(rights), 2)"), "almost", None),
    ("share_right", _r("right / len(right)"), "error", None),
    ("share_right", _R.replace("def share_right(rights):", "def share_right(rights, minutes):"), "error", "arguments"),
    ("share_right", _R.replace("    return ", "    if right > 99:\n        return "), "wrong", "unreached"),
    ("share_right", _R.replace("    return ", "    share = "), "wrong", "no-return"),
    ("share_right", _r("print(right / len(rights))"), "wrong", "prints"),
    ("share_right", _R.replace("    return ", "    extra = ...\n    return "), "wrong", "dots-left"),
    ("share_right", "x = 1\n", "wrong", "no-function"),
    ("share_after", _A_START, "empty", None),
    ("share_after", "", "empty", None),
    ("share_after", _A, "correct", None),
    ("share_after", _a('minutes == one["minutes"]'), "correct", None),
    ("share_after", _a('one["minutes"] == minutes and True'), "correct", None),
    ("share_after", _A_RIGHT, "wrong", "right"),
    ("share_after", _A_UP_TO, "wrong", "up-to"),
    ("share_after", _A_AT_LEAST, "wrong", "at-least"),
    ("share_after", _a('one["minutes"] != minutes'), "wrong", None),
    ("share_after", _a('one["minutes"] == minutes or one["minutes"] > 10'), "almost", None),
    ("share_after", _a('one["minute"] == minutes'), "error", None),
    ("share_after", _A.replace("def share_after(rounds, minutes):", "def share_after(rounds):"), "error", "arguments"),
    ("share_after", _A.replace("    return right / total\n", "    if total > 99:\n        return right / total\n"),
     "wrong", "unreached"),
    ("share_after", _A.replace("    return right / total\n", "    share = right / total\n"), "wrong", "no-return"),
    ("share_after", _A.replace("    return right / total\n", "    print(right / total)\n"), "wrong", "prints"),
    ("share_after", _A.replace("    return right / total\n", "    extra = ...\n    return right / total\n"),
     "wrong", "dots-left"),
    ("share_after", "x = 1\n", "wrong", "no-function"),
]
