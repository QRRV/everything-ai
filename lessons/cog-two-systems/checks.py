# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson cog-two-systems: the course's own `ball_price` and `shares`, the exercises with their known
mistakes, the idea picture of System 1 and System 2 on the bat-and-ball question, and the pictures of the ball and the
bat that the learner's price gives and of the learner's shares for people and three language models.

Sources, read on 30 November 2026. Daniel Kahneman, "Maps of Bounded Rationality: Psychology for Behavioral
Economics", American Economic Review, Vol. 93, No. 5 (December 2003), pp. 1449-1475, a revised version of the Nobel
lecture of 8 December 2002: the bat and the ball cost 1.10 dollars in total and the bat costs 1 dollar more than the
ball (printed with dollar signs); "Almost everyone reports an initial tendency to answer "10 cents"", because the sum
separates naturally into 1 dollar and 10 cents, "and 10 cents is about the right magnitude"; "Frederick found that many
intelligent people yield to this immediate impulse": "50 percent (47/93) of a group of Princeton students and 56 percent
(164/293) of students at the University of Michigan gave the wrong answer."; "The surprisingly high rate of errors in
this easy problem illustrates how lightly the output of effortless associative thinking is monitored: people are not
accustomed to thinking hard, and are often content to trust a plausible judgment that quickly comes to mind."; "But
the monitoring is normally lax, and allows many intuitive judgments to be expressed, including some that are
erroneous."; System 1 and System 2, "for which Stanovich and West (2000) proposed the neutral labels"; "The operations
of System 1 are fast, automatic, effortless, associative, and often emotionally charged; they are also governed by
habit, and are therefore difficult to control or modify."; "The operations of System 2 are slower, serial, effortful,
and deliberately controlled; they are also relatively flexible and potentially rule-governed."
Shane Frederick, "Cognitive Reflection and Decision Making", Journal of Economic Perspectives, Vol. 19, No. 4 (2005),
pp. 25-42: a three-item "Cognitive Reflection Test" (CRT), measuring "the ability or disposition to reflect on a
question and resist reporting the first response that comes to mind." (abstract, via EconPapers); the machines item:
"If it takes 5 machines 5 minutes to make 5 widgets, how long would it take 100 machines to make 100 widgets?"; the
lily pads: "Every day, the patch doubles in size. If it takes 48 days for the patch to cover the entire lake, how long
would it take for the patch to cover half of the lake?" (the wording of the items via the UBC SJDM DMIDI page).
Keela S. Thomson and Daniel M. Oppenheimer, "Investigating an alternate form of the cognitive reflection test",
Judgment and Decision Making, Vol. 11, No. 1 (January 2016), pp. 99-113: "In our sample, 72% of subjects reported
prior exposure to at least one of the CRT questions."; "Subjects who reported prior exposure answered significantly
more CRT questions correctly (M = 1.90, N = 144) than those who did not (M = 1.29, N = 56)".
Thilo Hagendorff, Sarah Fabi and Michal Kosinski, "Human-like intuitive behavior and reasoning biases emerged in large
language models but disappeared in ChatGPT", Nature Computational Science, Vol. 3 (October 2023), pp. 833-838:
"System 1 processes are fast, automatic and instinctual."; "System 2 processes, on the other hand, are deliberate and
require conscious effort."; the cave item: "Given that it takes 60 days for the entire cave to be filled with bats,"
... "how many days would it take for the cave to be half-filled with bats?", right 59 days, intuitive 30 days; study 1:
"The fraction of correct responses was equal to 59% for ChatGPT-3.5 and 96% for ChatGPT-4." "This is much higher than
the 5% of tasks solved correctly by GPT-3-davinci-003" "or 38% achieved by humans"; intuitive responses "15% for
ChatGPT-3.5 and 0% for ChatGPT-4 versus 80% for GPT-3-davinci-003" and "55% for humans"; study 2, with "Let's use
algebra to solve this problem": "boosting the fraction of correct responses from 5% to 28%", "intuitive responses
dropped from 80% to 29%"; for ChatGPT-4 kept from a chain of thought, the correct share "fell from 95% to 88%";
"current-day LLMs lack the built-in cognitive infrastructure necessary to internally engage in system 2 processes.";
"we do not mean to equate artificial intelligence (AI) and human cognitive processes."; "Moreover, these tasks (as
well as their solutions) were likely present in the LLMs' training data."
The answers of the picture of shares are made up for this lesson, 100 per group, with the shares of right and
intuitive answers of study 1; the rest are other answers. Every value a learner's code gives back is shown through
html.escape."""
import ast
import html
import math
from numbers import Real

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-two-systems"
LANGS = ("en", "nl")

# ======== the course's own functions ======================================================================================

# The problems of the picture of ball_price, in cents: (together, how much more the bat costs). The first is the bat
# and the ball of Frederick and Kahneman, 1.10 dollars together with the bat 1 dollar more.
PROBLEMS = [(110, 100), (300, 200), (60, 20)]

# The groups of the picture of shares: Hagendorff, Fabi and Kosinski (2023), study 1, the percentages of right and of
# intuitive answers over their reflection tasks. The answers are made up: 100 answers to the cave question per group
# (60 days to fill the cave, so 59 days to fill half; 30 days is the intuitive answer), with these shares, and other
# answers for the rest.
GROUPS = [("people", 38, 55), ("GPT-3", 5, 80), ("ChatGPT-3.5", 59, 15), ("ChatGPT-4", 96, 0)]
CAVE_RIGHT = 59
CAVE_INTUITIVE = 30
OTHER_ANSWERS = [60, 45, 58, 31, 40, 29, 50, 20]


def _answers(n_right: int, n_intuitive: int) -> list:
    """100 answers to the cave question: n_right right, n_intuitive intuitive, the rest other, mixed together."""
    pool = [CAVE_RIGHT] * n_right + [CAVE_INTUITIVE] * n_intuitive
    pool = pool + [OTHER_ANSWERS[k % len(OTHER_ANSWERS)] for k in range(100 - len(pool))]
    return [pool[(k * 37) % 100] for k in range(100)]


ANSWERS = {name: _answers(r, i) for name, r, i in GROUPS}


def ball_price(total, more):
    """The price of the ball, when ball and bat cost total together and the bat costs more than the ball."""
    return (total - more) / 2


def shares(answers, right, intuitive):
    """The shares of right answers, of intuitive answers, and of the other answers."""
    n_right = 0
    n_intuitive = 0
    for answer in answers:
        if answer == right:
            n_right = n_right + 1
        if answer == intuitive:
            n_intuitive = n_intuitive + 1
    n = len(answers)
    return [n_right / n, n_intuitive / n, (n - n_right - n_intuitive) / n]


def numbers() -> dict:
    """The numbers the texts of the lesson name."""
    return {
        # the bat and the ball in cents: the intuitive 10 against the right 5
        "ball": ball_price(110, 100), "bat": ball_price(110, 100) + 100,
        "intuitive_bat": 10 + 100, "intuitive_sum": 10 + (10 + 100), "intuitive_diff": (10 + 100) - 10,
        "right_sum": 5 + (5 + 100), "right_diff": (5 + 100) - 5,
        # the cave and the lily pads: half of a doubling thing is one day before full
        "cave": 60 - 1, "lake": 48 - 1,
        # the exercises and the pictures
        "ball_110": ball_price(110, 100), "ball_300": ball_price(300, 200),
        "shares_5": shares([59, 30, 30, 59, 45], 59, 30),
        "shares_10": shares([30, 59, 30, 30, 1, 30, 59, 30, 60, 30], 59, 30),
        "groups": {name: shares(ANSWERS[name], CAVE_RIGHT, CAVE_INTUITIVE) for name, _, _ in GROUPS},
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



# the idea picture: the bat-and-ball question, the first answer of System 1, and the check of System 2
IDEA_TEXT = {
    "en": {
        "question": "ball + bat = 110 cents, and the bat costs 100 cents more",
        "one": "System 1",
        "one_how": "fast, automatic, effortless",
        "one_answer": "ball = 10",
        "one_note": "comes to mind at once",
        "two": "System 2",
        "two_how": "slower, serial, effortful",
        "check": "bat = 110, together 120",
        "fails": "not 110: try again",
        "two_answer": "ball = 5",
        "two_note": "bat = 105, together 110",
        "low": "System 2 checks lightly, so the 10 often gets through",
        "alt": "The bat-and-ball question in cents: ball and bat cost 110 together, and the bat costs 100 more. Left, "
               "System 1, fast, automatic and effortless, gives ball = 10 at once. Right, System 2, slower, serial "
               "and effortful, checks it: the bat is then 110, and together 120, not 110. Worked out, the ball is 5: "
               "the bat 105, together 110. System 2 checks lightly, so the 10 often gets through.",
    },
    "nl": {
        "question": "bal + knuppel = 110 cent, en de knuppel kost 100 cent meer",
        "one": "System 1",
        "one_how": "snel, automatisch, zonder moeite",
        "one_answer": "bal = 10",
        "one_note": "komt meteen op",
        "two": "System 2",
        "two_how": "langzamer, stap voor stap, kost moeite",
        "check": "knuppel = 110, samen 120",
        "fails": "niet 110: opnieuw",
        "two_answer": "bal = 5",
        "two_note": "knuppel = 105, samen 110",
        "low": "System 2 controleert licht, en de 10 glipt vaak door",
        "alt": "De vraag over de knuppel en de bal in centen: bal en knuppel kosten samen 110, en de knuppel kost 100 "
               "meer. Links System 1, snel, automatisch en zonder moeite, met meteen bal = 10. Rechts System 2, "
               "langzamer, stap voor stap en met moeite, met de controle: de knuppel is dan 110, en samen 120, niet "
               "110. Uitgerekend is de bal 5: de knuppel 105, samen 110. System 2 controleert licht, en de 10 glipt "
               "vaak door.",
    },
}


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, loss = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-loss-text)"
    parts = [_t(165, 12, w["question"], 8, 600, ink2, "middle")]
    # left: System 1 and its first answer
    parts.append(_rect(6, 22, 148, 104, "none", ink2))
    parts.append(_t(14, 38, w["one"], 9, 600, ink))
    parts.append(_t(14, 52, w["one_how"], 7.5, 400, ink2))
    parts.append(_t(80, 84, w["one_answer"], 13, 600, loss, "middle"))
    parts.append(_t(80, 100, w["one_note"], 7.5, 400, ink2, "middle"))
    # the first answer goes to System 2
    parts.append(_line(154, 80, 170, 80, ink2))
    parts.append(f'<polygon points="176,80 169,76.5 169,83.5" style="fill:{ink2}"/>')
    # right: System 2 checks the first answer, and works out the right one
    parts.append(_rect(176, 22, 148, 104, "none", ink))
    parts.append(_t(184, 38, w["two"], 9, 600, ink))
    parts.append(_t(184, 52, w["two_how"], 7.5, 400, ink2))
    parts.append(_t(184, 68, w["check"], 7.5, 400, ink))
    parts.append(_t(184, 80, w["fails"], 7.5, 600, loss))
    parts.append(_t(250, 102, w["two_answer"], 13, 600, ink, "middle"))
    parts.append(_t(250, 117, w["two_note"], 7.5, 400, ink2, "middle"))
    parts.append(_t(165, 144, w["low"], 7.5, 400, ink2, "middle"))
    return _svg(152, w["alt"], parts)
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
        "price": {
            "title": "Your ball_price() and the bat it gives",
            "intro": "Each row is one question, in cents: what ball and bat cost together, and how much more the bat costs. The filled part is your `ball_price`, the outlined part the bat that follows from it, your ball plus the difference. The dashed line is what the two should cost together.",
            "none": "Your `ball_price` does not give back a number for each of the three questions yet. The picture appears when it does.",
            "right": "Right: in each row, ball and bat end exactly on the dashed line, and the bat costs exactly the difference more. Which of the three would System 1 get wrong, and with what answer?",
            "off": "In a purple row, ball and bat together miss the dashed line. Does your `ball_price` give a ball for which ball plus bat makes `total`, with the bat `more` above the ball?",
        },
        "shares": {
            "title": "Your shares() for people and three language models",
            "intro": "Each bar is 100 made-up answers to the cave question (60 days to fill the cave, so how many to fill half?), with the shares of right and intuitive answers that Hagendorff, Fabi and Kosinski found in 2023 over all their tasks. Your `shares` gives the three parts; the third part is the other answers.",
            "none": "Your `shares` does not give back a list of three numbers for each group yet. The picture appears when it does.",
            "right": "Right: each bar adds up to 1. GPT-3 gave the intuitive 30 days more often than people did, and ChatGPT-4 almost never did. Did ChatGPT-4 think it through, or had it seen questions like these before?",
            "off": "A bar with a purple edge does not add up to 1, or differs from the course, whose parts the dashed outline shows. Does your third share count the answers that are neither right nor intuitive, as a share of all answers?",
        },
        "together": "together",
        "more": "bat {more} more",
        "too_much": "+{gap} too much",
        "too_little": "{gap} short",
        "legend_price": ["your ball", "the bat"],
        "groups": ["people", "GPT-3", "ChatGPT-3.5", "ChatGPT-4"],
        "legend_shares": ["right (59 days)", "intuitive (30 days)", "other"],
        "sum": "sum {total}",
        "alt_price": "Three questions in cents with your ball_price: {rows}.",
        "alt_row": "{total} together and the bat {more} more gives a ball of {ball}, and ball and bat {sum}",
        "alt_shares": "Your shares for 100 made-up answers per group: {rows}.",
        "alt_group": "{name} {parts}",
    },
    "nl": {
        "price": {
            "title": "Je ball_price() en de knuppel die eruit volgt",
            "intro": "Elke rij is één vraag, in centen: wat bal en knuppel samen kosten, en hoeveel meer de knuppel kost. Het gevulde deel is je `ball_price`, het omlijnde deel de knuppel die eruit volgt, je bal plus het verschil. De stippellijn is wat de twee samen moeten kosten.",
            "none": "Je `ball_price` geeft nog geen getal terug voor elk van de drie vragen. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: in elke rij eindigen bal en knuppel precies op de stippellijn, en de knuppel kost precies het verschil meer. Welke van de drie zou System 1 fout doen, en met welk antwoord?",
            "off": "In een paarse rij komen bal en knuppel samen niet uit op de stippellijn. Geeft je `ball_price` een bal waarbij bal plus knuppel samen `total` is, met de knuppel `more` boven de bal?",
        },
        "shares": {
            "title": "Je shares() voor mensen en drie language models",
            "intro": "Elke staaf is 100 verzonnen antwoorden op de vraag over de grot (in 60 dagen is de grot vol, in hoeveel dagen half?), met het deel goede en intuïtieve antwoorden dat Hagendorff, Fabi en Kosinski in 2023 vonden over alle taken uit het onderzoek. Je `shares` geeft de drie delen; het derde deel is de rest van de antwoorden.",
            "none": "Je `shares` geeft nog geen lijst van drie getallen terug voor elke groep. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: elke staaf telt op tot 1. GPT-3 gaf het intuïtieve antwoord van 30 dagen vaker dan mensen, en ChatGPT-4 bijna nooit. Dacht ChatGPT-4 het door, of had het model zulke vragen al eerder gezien?",
            "off": "Een staaf met een paarse rand telt niet op tot 1, of wijkt af van de course, met de delen van de course als stippelrand. Telt je derde deel de antwoorden die goed noch intuïtief zijn, als deel van alle antwoorden?",
        },
        "together": "samen",
        "more": "knuppel {more} meer",
        "too_much": "+{gap} te veel",
        "too_little": "{gap} te weinig",
        "legend_price": ["je bal", "de knuppel"],
        "groups": ["mensen", "GPT-3", "ChatGPT-3.5", "ChatGPT-4"],
        "legend_shares": ["goed (59 dagen)", "intuïtief (30 dagen)", "rest"],
        "sum": "totaal {total}",
        "alt_price": "Drie vragen in centen met je ball_price: {rows}.",
        "alt_row": "samen {total} en de knuppel {more} meer geeft een bal van {ball}, en bal en knuppel samen {sum}",
        "alt_shares": "Je shares voor 100 verzonnen antwoorden per groep: {rows}.",
        "alt_group": "{name} {parts}",
    },
}


def _real(x) -> bool:
    """A number, int or float or a numpy number, and not a bool."""
    return isinstance(x, Real) and not isinstance(x, bool) and math.isfinite(float(x))


def _number(got) -> float:
    if not _real(got):
        raise TypeError("not a number")
    return float(got)


def _short(x: float, lang: str) -> str:
    """5, 2.5 and 0.38, with a decimal comma in Dutch."""
    text_ = f"{x:.2f}".rstrip("0").rstrip(".") if abs(x) < 1e6 else f"{x:.3g}"
    text_ = "0" if text_ == "-0" else text_
    return text_.replace(".", ",") if lang == "nl" else text_


# the bars of ball_price: 0 cents at _PX0, the price together at _PX1; more than _PMAX times that is cut off
_PX0, _PX1, _PMAX = 12.0, 232.0, 1.36


def price_svg(got: list, words: dict, lang: str) -> tuple:
    """One bar per question: the learner's ball, the bat it gives, and the price together; True when it differs."""
    want = [ball_price(t, m) for t, m in PROBLEMS]
    off = any(abs(g - v) > 1e-9 for g, v in zip(got, want))
    ink2, pred, loss = "var(--ea-ink-2)", "var(--ea-pred)", "var(--ea-loss)"
    parts = []
    for k, ((total, more), ball) in enumerate(zip(PROBLEMS, got)):
        top = 12 + 52 * k
        scale = (_PX1 - _PX0) / total
        bat = ball + more
        end = ball + bat
        wrong = abs(ball - ball_price(total, more)) > 1e-9

        def x_of(v: float) -> float:
            v = 0.0 if v < 0 else (_PMAX * total if v > _PMAX * total else v)
            return _PX0 + scale * v

        parts.append(_t(_PX0, top + 8, f"{total} {words['together']}, {words['more'].format(more=more)}", 7.5, 600,
                        "var(--ea-loss-text)" if wrong else "var(--ea-ink)"))
        y = top + 14
        parts.append(_rect(x_of(0), y, x_of(ball) - x_of(0), 14, pred, rx=1.5))
        parts.append(_rect(x_of(ball), y, x_of(end) - x_of(ball), 14, "none", pred, rx=1.5))
        if wrong and end > total:
            parts.append(_rect(x_of(total), y - 2, x_of(end) - x_of(total), 18, "var(--ea-loss-wash)", loss, rx=1.5))
            gap = words["too_much"].format(gap=_short(end - total, lang))
        elif wrong:
            parts.append(_rect(x_of(end), y - 2, x_of(total) - x_of(end), 18, "var(--ea-loss-wash)", loss, "3 2", 1.5))
            gap = words["too_little"].format(gap=_short(total - end, lang))
        else:
            gap = ""
        parts.append(_line(x_of(total), y - 6, x_of(total), y + 20, "var(--ea-ink)", 1.2, "3 2"))
        parts.append(_t(x_of(total) + 3, y - 1, str(total), 7, 600, "var(--ea-ink)"))
        if end > _PMAX * total:
            parts.append(_t(x_of(end) + 2, y + 11, "→", 9, 600, loss))
        label = f"{words['legend_price'][0]} {_short(ball, lang)} + {words['legend_price'][1]} {_short(bat, lang)}"
        parts.append(_t(_PX0, y + 28, label, 7, 400, ink2))
        if gap:
            parts.append(_t(318, y + 28, gap, 7, 600, "var(--ea-loss-text)", "end"))
    rows = "; ".join(words["alt_row"].format(total=t, more=m, ball=_short(b, lang), sum=_short(b + b + m, lang))
                     for (t, m), b in zip(PROBLEMS, got))
    return _svg(12 + 52 * len(PROBLEMS), words["alt_price"].format(rows=rows), parts), off


def price_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["price"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [_number(fn(t, m)) for t, m in PROBLEMS])
    if type(got) is not list or any(abs(g) > 1e9 for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = price_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


# the bars of shares: share 0 at _SX0, share 1 at _SX1; a bar longer than _SMAX is cut off
_SX0, _SX1, _SMAX = 80.0, 292.0, 1.1


def _sx(share: float) -> float:
    share = 0.0 if share < 0 else (_SMAX if share > _SMAX else share)
    return _SX0 + (_SX1 - _SX0) * share


def shares_svg(got: dict, words: dict, lang: str) -> tuple:
    """One stacked bar per group, the third part from the learner; True when it differs from the course."""
    off = False
    ink2 = "var(--ea-ink-2)"
    fills = ["var(--ea-data)", "var(--ea-loss)", "var(--ea-loss-wash)"]
    parts = []
    # the legend
    x = _SX0
    for label, fill in zip(words["legend_shares"], fills):
        parts.append(_rect(x, 4, 9, 9, fill, "var(--ea-loss)" if fill == fills[2] else "none", rx=1.5))
        parts.append(_t(x + 13, 12, label, 7.5, 400, ink2))
        x += 24 + 3.6 * len(label)
    for k, ((name, _, _), label) in enumerate(zip(GROUPS, words["groups"])):
        y = 26 + 30 * k
        mine = got[name]
        want = shares(ANSWERS[name], CAVE_RIGHT, CAVE_INTUITIVE)
        differs = any(abs(a - b) > 1e-9 for a, b in zip(mine, want))
        off = off or differs
        parts.append(_t(_SX0 - 6, y + 11, label, 7.5, 600, "var(--ea-ink)", "end"))
        start = 0.0
        for part, fill in zip(mine, fills):
            stroke = "var(--ea-loss)" if fill == fills[2] else "none"
            if part > 0:
                parts.append(_rect(_sx(start), y, _sx(start + part) - _sx(start), 15, fill, stroke, rx=1))
            if part >= 0.08 and fill != fills[2]:
                color = "var(--ea-page)"
                parts.append(_t((_sx(start) + _sx(start + part)) / 2, y + 10.5, f"{round(part * 100)}%", 7, 600,
                                color, "middle"))
            start = start + (part if part > 0 else 0)
        if differs:
            parts.append(_rect(_sx(want[0] + want[1]), y - 2, _sx(1) - _sx(want[0] + want[1]), 19, "none", ink2,
                               "3 2", 1))
            parts.append(_rect(_sx(0) - 1, y - 2, _sx(start) - _sx(0) + 2, 19, "none", "var(--ea-loss)", rx=1))
        total = mine[0] + mine[1] + mine[2]
        if abs(total - 1) > 1e-9:
            parts.append(_t(318, y + 26, words["sum"].format(total=_short(total, lang)), 7, 600,
                            "var(--ea-loss-text)", "end"))
    parts.append(_line(_sx(1), 22, _sx(1), 26 + 30 * len(GROUPS) - 10, ink2, 1, "2 2"))
    for v in (0, 0.5, 1):
        parts.append(_t(_sx(v), 26 + 30 * len(GROUPS) + 9, f"{round(v * 100)}%", 7, 400, ink2, "middle"))
    rows = "; ".join(words["alt_group"].format(name=label, parts=", ".join(_short(p, lang) for p in got[name]))
                     for (name, _, _), label in zip(GROUPS, words["groups"]))
    return _svg(26 + 30 * len(GROUPS) + 14, words["alt_shares"].format(rows=rows), parts), off


def shares_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["shares"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = {}
        for name, _, _ in GROUPS:
            got = fn(list(ANSWERS[name]), CAVE_RIGHT, CAVE_INTUITIVE)
            if type(got) not in (list, tuple) or len(got) != 3:
                raise TypeError("not three shares")
            out[name] = [_number(x) for x in got]
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict or any(abs(x) > 1e9 for v in got.values() for x in v):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = shares_svg(got, words, lang)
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

# exercise 1: ball_price
def _bp(fill: str) -> str:
    return "def ball_price(total, more):\n" + f"    return {fill}\n"


_B_START = _bp("...")
_B = _bp("(total - more) / 2")
_B_INTUITIVE = _bp("total - more")
_B_BAT = _bp("(total + more) / 2")
_B_HALF = _bp("total / 2")

# exercise 2: shares
_S_HEAD = ("def shares(answers, right, intuitive):\n"
           "    n_right = 0\n"
           "    n_intuitive = 0\n"
           "    for answer in answers:\n"
           "        if answer == right:\n"
           "            n_right = n_right + 1\n"
           "        if answer == intuitive:\n"
           "            n_intuitive = n_intuitive + 1\n"
           "    n = len(answers)\n")


def _sh(fill: str) -> str:
    return _S_HEAD + f"    return [n_right / n, n_intuitive / n, {fill}]\n"


_S_START = _sh("...")
_S = _sh("(n - n_right - n_intuitive) / n")
_S_COUNT = _sh("n - n_right - n_intuitive")
_S_MIXED = _sh("1 - n_right - n_intuitive")
_S_SUM = _sh("(n_right + n_intuitive) / n")

EXERCISES = {
    "price": FunctionBox(
        name="price",
        function="ball_price",
        start=_B_START,
        solution=_B,
        visible=[(110, 100), (300, 200)],
        hidden=[(105, 100), (100, 100), (1000, 100), (110, 0), (60, 20), (7, 1)],
        python_values=True,
        first=[_DOTS],
        picture=price_picture,
        mistakes=[
            Mistake("intuitive", wrong=_B_INTUITIVE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is the answer that comes to mind first. With that ball, the bat costs `more` above it, and ball and bat together cost more than `total`. Did you check both facts?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: dat is het antwoord dat als eerste opkomt. Met deze bal kost de knuppel `more` meer, en kosten bal en knuppel samen meer dan `total`. Heb je beide feiten gecontroleerd?"),
            Mistake("bat", wrong=_B_BAT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is the price of the bat, not of the ball. Which of the two is the cheaper one?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: dat is de prijs van de knuppel, niet van de bal. Welke van de twee is de goedkoopste?"),
            Mistake("half", wrong=_B_HALF,
                    en="`{call}` gives `{got}`, and it should give `{want}`: half of `total` is what each would cost if ball and bat cost the same. Where does the difference `more` go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: de helft van `total` kost elk als bal en knuppel even duur zijn. Waar blijft het verschil `more`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the price of the ball, worked out from the two facts of the question.",
                      "nl": "Vervang de `...` door de prijs van de bal, uitgerekend uit de twee feiten van de vraag."},
            "arguments": {"en": "The check calls `{call}`, with the price together and the difference, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(total, more)`?",
                          "nl": "De check roept `{call}` aan, met de prijs samen en het verschil, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(total, more)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. With your ball, do ball and bat cost `total` together, with the bat `more` above the ball?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Kosten bal en knuppel met jouw bal samen `total`, met de knuppel `more` boven de bal?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Do you round the price, while the check wants it exactly, even half a cent?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Rond je de prijs af, terwijl de check de prijs precies wil, tot op een halve cent?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does the line still start with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which part of each bar is the difference between ball and bat?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk deel van elke staaf is het verschil tussen bal en knuppel?"},
        },
    ),
    "shares": FunctionBox(
        name="shares",
        function="shares",
        start=_S_START,
        solution=_S,
        visible=[([59, 30, 30, 59, 45], 59, 30), ([30, 59, 30, 30, 1, 30, 59, 30, 60, 30], 59, 30)],
        hidden=[([59], 59, 30), ([30, 30, 30], 59, 30), ([1, 2, 3], 59, 30), ([59, 30, 7], 59, 30),
                ([5, 10, 10, 5, 7, 7, 1], 5, 10), ([47, 24, 24, 47, 47, 12], 47, 24)],
        python_values=True,
        first=[_DOTS],
        picture=shares_picture,
        mistakes=[
            Mistake("count", wrong=_S_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your third number says how many other answers there are, not which share. By what do you divide?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je derde getal zegt hoeveel andere antwoorden er zijn, niet welk deel. Door welk getal deel je?"),
            Mistake("mixed", wrong=_S_MIXED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you take two counts away from 1, while 1 is all answers as a share. Do you take away counts or shares?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je haalt twee tellingen van 1 af, terwijl 1 alle antwoorden als deel is. Haal je tellingen af of delen?"),
            Mistake("sum", wrong=_S_SUM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is the share of the right and the intuitive answers together. Which answers are left over?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: dat is het deel goede en intuïtieve antwoorden samen. Welke antwoorden blijven over?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of the answers that are neither right nor intuitive.",
                      "nl": "Vervang de `...` door het deel van de antwoorden dat goed noch intuïtief is."},
            "arguments": {"en": "The check calls `{call}`, with a list of answers, the right answer and the intuitive answer, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(answers, right, intuitive)`?",
                          "nl": "De check roept `{call}` aan, met een lijst antwoorden, het goede antwoord en het intuïtieve antwoord, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(answers, right, intuitive)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your third share count the answers that are neither right nor intuitive, divided by all answers?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je derde deel de antwoorden die goed noch intuïtief zijn, gedeeld door alle antwoorden?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Do you round the share, while the check wants it exactly?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Rond je het deel af, terwijl de check het precies wil?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does the last line still start with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which group gave the intuitive answer most often?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke groep gaf het vaakst het intuïtieve antwoord?"},
        },
    ),
}

# The lesson is done when these are correct. "system" is the choice question at the end.
REQUIRED = ["price", "shares", "system"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("price", _B_START, "empty", None),
    ("price", "", "empty", None),
    ("price", _B, "correct", None),
    ("price", _bp("total / 2 - more / 2"), "correct", None),
    ("price", _bp("(total - more) * 0.5"), "correct", None),
    ("price", _bp("0.5 * (total - more)"), "correct", None),
    ("price", _B_INTUITIVE, "wrong", "intuitive"),
    ("price", _B_BAT, "wrong", "bat"),
    ("price", _B_HALF, "wrong", "half"),
    ("price", _bp("round((total - more) / 2)"), "almost", None),
    ("price", _bp("total / more"), "wrong", None),
    ("price", _bp("(total - mroe) / 2"), "error", None),
    ("price", _B.replace("def ball_price(total, more):", "def ball_price(total):"), "error", "arguments"),
    ("price", _B.replace("    return (total - more) / 2\n", "    if total < -100:\n        return (total - more) / 2\n"), "wrong", "unreached"),
    ("price", _B.replace("    return (total - more) / 2\n", "    result = (total - more) / 2\n"), "wrong", "no-return"),
    ("price", _B.replace("    return (total - more) / 2\n", "    print((total - more) / 2)\n"), "wrong", "prints"),
    ("price", _B.replace("    return (total - more) / 2\n", "    extra = ...\n    return (total - more) / 2\n"), "wrong", "dots-left"),
    ("price", "x = 1\n", "wrong", "no-function"),
    ("shares", _S_START, "empty", None),
    ("shares", "", "empty", None),
    ("shares", _S, "correct", None),
    ("shares", _sh("1 - n_right / n - n_intuitive / n"), "correct", None),
    ("shares", _sh("(n - (n_right + n_intuitive)) / n"), "correct", None),
    ("shares", _sh("(len(answers) - n_right - n_intuitive) / n"), "correct", None),
    ("shares", _S_COUNT, "wrong", "count"),
    ("shares", _S_MIXED, "wrong", "mixed"),
    ("shares", _S_SUM, "wrong", "sum"),
    ("shares", _sh("round((n - n_right - n_intuitive) / n, 1)"), "almost", None),
    ("shares", _sh("n_right / n"), "wrong", None),
    ("shares", _sh("(n - n_rigth - n_intuitive) / n"), "error", None),
    ("shares", _S.replace("def shares(answers, right, intuitive):", "def shares(answers, right):"), "error", "arguments"),
    ("shares", _S.replace("    return [", "    if n < -100:\n        return ["), "wrong", "unreached"),
    ("shares", _S.replace("    return [", "    result = ["), "wrong", "no-return"),
    ("shares", _S.replace("    return [n_right / n, n_intuitive / n, (n - n_right - n_intuitive) / n]\n",
                          "    print([n_right / n, n_intuitive / n, (n - n_right - n_intuitive) / n])\n"), "wrong", "prints"),
    ("shares", _S.replace("    return [", "    extra = ...\n    return ["), "wrong", "dots-left"),
    ("shares", "x = 1\n", "wrong", "no-function"),
]
