# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-human-ai-teams: team_answer gives the answer of a team of a person and an AI on one mail,
taking the AI's answer when the AI is sure enough, and kind says whether a team shows synergy or augmentation.

Sources, read for this lesson:
- J. C. R. Licklider, "Man-Computer Symbiosis", IRE Transactions on Human Factors in Electronics HFE-1 (March 1960)
  4-11 (the full text at groups.csail.mit.edu): "The fig tree is pollinated only by the insect Blastophaga
  grossorun."; symbiosis is a "living together in intimate association, or even close union, of two dissimilar
  organisms"; "The hope is that, in not too many years, human brains and computing machines will be coupled together
  very tightly,"; "Computing machines will do the routinizable work that must be done to prepare the way for insights
  and decisions."; people would set the goals, formulate the hypotheses, determine the criteria and perform the
  evaluations.
- D. C. Engelbart, "Augmenting Human Intellect: A Conceptual Framework", SRI Summary Report AFOSR-3223 (October
  1962), on dougengelbart.org: augmenting human intellect means increasing the capability of a person to approach a
  complex problem situation, to gain comprehension and to derive solutions, with "speedier solutions, better
  solutions, and the possibility of finding solutions to problems that before seemed insoluble."; "We do not speak of
  isolated clever tricks that help in particular situations."; the system that gets better is a human using
  language, artifacts and methodology, in which that human is trained (H-LAM/T).
- G. Kasparov, "The Chess Master and the Computer", The New York Review of Books (11 February 2010): the match of
  1998 in León, "Our advanced chess match ended in a 3–3 draw."; the freestyle tournament of Playchess.com in 2005:
  Hydra "was no match for a strong human player using a relatively weak laptop."; the winner was "a pair of amateur
  American chess players using three computers at the same time."; "Weak human + machine + better process was
  superior to a strong computer alone and, more remarkably, superior to a strong human + machine + inferior
  process." The History of Information (entry 4724): the match "was held in June 1998", Kasparov against Veselin
  Topalov, each with a chess program. ChessBase News (19 June 2005): "Steven Cramton, 1685 USCF and Zackary Stephen,
  1398 USCF"; "They used three computers for the event".
- The site of the Hybrid Intelligence program, and Z. Akata and others, "A Research Agenda for
  Hybrid Intelligence", IEEE Computer 53(8) (2020) 18-28: "We define hybrid intelligence (HI) as the combination of
  human and machine intelligence, augmenting human intellect and capabilities instead of replacing them". Leiden
  University (news of 30 August 2019): the program "receives 19 million euros", from the Gravitation program of the
  Dutch Research Council (NWO); "The consortium consists of six Dutch universities."; "Amsterdam (VU & UvA), Delft,
  Groningen, Leiden and Utrecht."; the Dutch news calls it a "symbiose tussen artificiële en menselijke intelligentie
  die onze menselijke intelligentie versterkt"; the project page: "2020 - 2029". University of Amsterdam (news): "The
  main applicant is Professor Frank van Harmelen (VU Amsterdam)."
- G. Bansal and others, "Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team
  Performance", CHI '21 (2021): "Can explanations help lead to complementary performance, where team accuracy is
  higher than either the human or the AI working solo?"; explanations "increased the chance that humans will accept
  the AI's recommendation, regardless of its correctness."
- M. Vaccaro, A. Almaatouq and T. Malone, "When combinations of humans and AI are useful: A systematic review and
  meta-analysis", Nature Human Behaviour 8 (2024) 2293-2303 (the preprint, arXiv 2405.06087v2): "These papers
  reported the results of 106 unique experiments"; studies "published between January 1, 2020 and June 30, 2023.";
  "on average, human-AI combinations performed significantly worse than the best of humans or AI alone"; better than
  humans alone; losses in decision tasks, "those in which participants decided between a finite set of options";
  "when humans outperformed AI alone, we found performance gains in the combination," "but when the AI outperformed
  humans alone we found losses."; people who do the task well "are also better at deciding in which cases to trust
  their own opinions"; synergy is "where the human-AI group performs better than both the human alone and the AI
  alone", augmentation "where the human-AI group performs better than the human alone".

The 20 mails, the answers of the AI and the person, and the confidence of the AI are made up. Learner text in the
pictures goes through html.escape.
"""
import ast
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-human-ai-teams"
LANGS = ("en", "nl")

# ======== the course's own team_answer, kind and the made-up mails ====================================================

def team_answer(ai, confidence, person, threshold):
    if confidence >= threshold:
        return ai
    return person


def kind(team, ai, person):
    if team > ai and team > person:
        return "synergy"
    if team > person:
        return "augmentation"
    return "neither"


# The made-up mails of both pictures, sorted by the confidence of the AI: (the right answer, the answer of the AI, the
# confidence of the AI in percent, the answer of the person). The AI gets 14 right, the person 13, and they get only
# one mail both wrong; the AI is wrong mostly where it is unsure.
MAILS = [
    ("ok", "spam", 52, "ok"), ("spam", "ok", 55, "spam"), ("ok", "ok", 58, "spam"), ("spam", "ok", 61, "spam"),
    ("ok", "ok", 64, "ok"), ("spam", "spam", 67, "spam"), ("ok", "spam", 70, "ok"), ("ok", "ok", 73, "spam"),
    ("spam", "ok", 76, "spam"), ("spam", "spam", 80, "ok"), ("ok", "ok", 82, "ok"), ("spam", "spam", 85, "ok"),
    ("ok", "ok", 87, "ok"), ("ok", "ok", 89, "spam"), ("spam", "ok", 91, "ok"), ("spam", "spam", 93, "spam"),
    ("ok", "ok", 95, "spam"), ("spam", "spam", 97, "spam"), ("ok", "ok", 98, "ok"), ("spam", "spam", 99, "spam"),
]
THRESHOLD = 80
THRESHOLDS = [50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100]


def right(answers: list) -> int:
    """How many of the answers, one per mail, are right."""
    return sum(1 for answer, mail in zip(answers, MAILS) if answer == mail[0])


def team_answers(threshold: int, fn=None) -> list:
    """The answers of the team on every mail at a threshold, by fn (the course's team_answer when None)."""
    fn = fn or team_answer
    return [fn(ai, confidence, person, threshold) for _, ai, confidence, person in MAILS]


def scores() -> list:
    """How many mails the team gets right at each threshold of THRESHOLDS."""
    return [right(team_answers(t)) for t in THRESHOLDS]


def numbers() -> dict:
    """The numbers the text uses."""
    ai = right([m[1] for m in MAILS])
    person = right([m[3] for m in MAILS])
    found = scores()
    kinds = [kind(s, ai, person) for s in found]
    return {
        "mails": len(MAILS),
        "ai": ai,
        "person": person,
        "both_wrong": sum(1 for truth, a, _, p in MAILS if a != truth and p != truth),
        "team": right(team_answers(THRESHOLD)),
        "team_above": right([team_answer(a, c, p, THRESHOLD) if c != THRESHOLD else p for _, a, c, p in MAILS]),
        "scores": found,
        "kinds": kinds,
        "synergy": [t for t, k in zip(THRESHOLDS, kinds) if k == "synergy"],
        "augmentation": [t for t, k in zip(THRESHOLDS, kinds) if k == "augmentation"],
        "neither": [t for t, k in zip(THRESHOLDS, kinds) if k == "neither"],
        "lowest": min(c for _, _, c, _ in MAILS),
        "highest": max(c for _, _, c, _ in MAILS),
        "below": sum(1 for _, _, c, _ in MAILS if c < THRESHOLD),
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



IDEA_TEXT = {
    "en": {
        "events": [
            ["Licklider:", "symbiosis of people", "and computers"],
            ["Engelbart:", "augmenting", "human intellect"],
            ["León: a person", "and a program", "on each side"],
            ["two amateurs", "with three", "computers win"],
            ["Dutch program", "on hybrid", "intelligence"],
            ["106 experiments:", "teams often", "do worse"],
        ],
        "alt": "A timeline from 1960 to 2024 with six events, at equal distances: 1960, Licklider writes about a "
               "symbiosis of people and computers; 1962, Engelbart about augmenting human intellect; 1998, a chess "
               "match in León with a person and a program on each side; 2005, two amateurs with three computers win "
               "a chess tournament; 2019, a Dutch program on hybrid intelligence; 2024, a review of 106 experiments "
               "finds that teams of a person and an AI often do worse than the better of the two alone.",
    },
    "nl": {
        "events": [
            ["Licklider:", "symbiose van mens", "en computer"],
            ["Engelbart:", "het menselijk", "verstand versterken"],
            ["León: mens en", "programma aan", "elke kant"],
            ["twee amateurs", "met drie", "computers winnen"],
            ["Nederlands", "programma over", "hybride intelligentie"],
            ["106 experimenten:", "teams doen", "het vaak slechter"],
        ],
        "alt": "Een tijdlijn van 1960 tot 2024 met zes gebeurtenissen, op gelijke afstanden: 1960, Licklider schrijft "
               "over een symbiose van mens en computer; 1962, Engelbart over het versterken van het menselijk "
               "verstand; 1998, een schaakpartij in León met een mens en een programma aan elke kant; 2005, twee "
               "amateurs met drie computers winnen een schaaktoernooi; 2019, een Nederlands programma over hybride "
               "intelligentie; 2024, een overzicht van 106 experimenten vindt dat teams van mens en AI het vaak "
               "slechter doen dan de betere van de twee alleen.",
    },
}
YEARS = [1960, 1962, 1998, 2005, 2019, 2024]


def idea_picture(lang: str) -> str:
    """A timeline of six steps from symbiosis to hybrid intelligence, at equal distances, labels above and below in
    turn (ink only)."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    axis = 72.0
    parts = [_line(20, axis, 310, axis, ink2, 1.0)]
    for k, (year, lines) in enumerate(zip(YEARS, w["events"])):
        x = 30.0 + k * 54.0
        anchor = "start" if k == 0 else "end" if k == len(YEARS) - 1 else "middle"
        nudge = -4.0 if k == 0 else 4.0 if k == len(YEARS) - 1 else 0.0
        parts.append(f'<circle cx="{x:.1f}" cy="{axis:.1f}" r="3" style="fill:{ink};stroke:none"/>')
        if k % 2 == 0:
            parts.append(_t(x + nudge, axis - 9, str(year), 7.5, 700, ink, anchor))
            for i, line in enumerate(reversed(lines)):
                parts.append(_t(x + nudge, axis - 20 - 9 * i, line, 7, 400, ink2, anchor))
        else:
            parts.append(_t(x + nudge, axis + 15, str(year), 7.5, 700, ink, anchor))
            for i, line in enumerate(lines):
                parts.append(_t(x + nudge, axis + 26 + 9 * i, line, 7, 400, ink2, anchor))
    return _svg(126, w["alt"], parts)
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


# ======== the pictures of the learner's own team_answer and kind ======================================================

YOURS_TEXT = {
    "en": {
        "team": {
            "title": "Your team_answer() on 20 made-up mails",
            "intro": "20 made-up mails, sorted by how sure the AI is of its answer, from 52 to 99 percent. A filled "
                     "square is a right answer, an empty one a wrong answer. The bottom row is your team, with a "
                     "threshold of 80.",
            "none": "As soon as your `team_answer` gives `\"spam\"` or `\"ok\"` for every mail, the squares appear "
                    "here.",
            "right": "Right: left of the line, the team follows the person, and from 80 on, the AI. That gives 17 of "
                     "20 right, more than the AI alone (14) and the person alone (13). Which mail does neither of "
                     "the two get right?",
            "off": "Your team differs from the course's where a dashed box stands around a square. Whose answer does "
                   "your team take there?",
            "elsewhere": "At a threshold of 80, your team takes the same answers as the course's. The check also tries "
                         "other thresholds and confidences: what does it say there?",
        },
        "kind": {
            "title": "Your kind() for 11 thresholds",
            "intro": "For each threshold from 50 to 100, the bar shows how many of the 20 mails the team gets right, "
                     "with the course's team_answer. The lines mark the AI alone (14) and the person alone (13). The "
                     "column on the right is what your `kind` says.",
            "none": "As soon as your `kind` gives a short text for every threshold, the labels appear here.",
            "right": "Right: from a threshold of 55 to 85, the team beats both: synergy. At 50, 90 and 95, it only "
                     "beats the person, and at 100, it is the person. Why does a threshold of 50 give the same score "
                     "as the AI alone?",
            "off": "Your labels differ from the course's, which stand in a dashed box beside them. Where do the bars "
                   "of those rows end, compared with the two lines?",
            "elsewhere": "For this team, in which the AI beats the person, your labels match the course's. The check "
                         "also tries teams in which the person beats the AI, and ties: what does it say there?",
        },
        "rows": ["confidence", "AI", "person", "your team"],
        "threshold": "threshold 80",
        "of": "{n}/20",
        "head": ["threshold", "right, of 20", "yours", "course"],
        "ai_line": "AI 14",
        "person_line": "person 13",
        "alt_team": "your team_answer at a threshold of 80 gets {n} of the 20 mails right",
        "alt_kind": "your labels for the thresholds 50 to 100: {values}",
    },
    "nl": {
        "team": {
            "title": "Je team_answer() op 20 verzonnen mails",
            "intro": "20 verzonnen mails, op volgorde van hoe zeker de AI van het antwoord is, van 52 tot 99 "
                     "procent. Een gevuld vakje is een goed antwoord, een leeg vakje een fout antwoord. De onderste "
                     "rij is je team, met een grens van 80.",
            "none": "Zodra je `team_answer` voor elke mail `\"spam\"` of `\"ok\"` geeft, verschijnen hier de vakjes.",
            "right": "Goed: links van de lijn volgt het team de mens, en vanaf 80 de AI. Zo zijn 17 van de 20 "
                     "antwoorden goed, meer dan bij de AI alleen (14) en de mens alleen (13). Welke mail krijgt geen "
                     "van beide goed?",
            "off": "Je team wijkt af van de course waar een gestippeld kader om een vakje staat. Van wie neemt je team "
                   "daar het antwoord over?",
            "elsewhere": "Bij een grens van 80 neemt je team dezelfde antwoorden als de course. De check probeert ook "
                         "andere grenzen en zekerheden: wat zegt de check daar?",
        },
        "kind": {
            "title": "Je kind() voor 11 grenzen",
            "intro": "Voor elke grens van 50 tot 100 toont de balk hoeveel van de 20 mails het team goed heeft, met de "
                     "team_answer van de course. De lijnen staan bij de AI alleen (14) en de mens alleen (13). De "
                     "kolom rechts is wat je `kind` zegt.",
            "none": "Zodra je `kind` voor elke grens een korte tekst geeft, verschijnen hier de labels.",
            "right": "Goed: bij een grens van 55 tot 85 verslaat het team beide: synergie. Bij 50, 90 en 95 verslaat "
                     "het team alleen de mens, en bij 100 is het team gewoon de mens. Waarom geeft een grens van 50 "
                     "dezelfde score als de AI alleen?",
            "off": "Je labels wijken af van de course, met de labels van de course in een gestippeld kader ernaast. "
                   "Waar eindigen de balken van deze rijen ten opzichte van de twee lijnen?",
            "elsewhere": "Je labels kloppen met de course voor dit team, waarin de AI de mens verslaat. De check "
                         "probeert ook teams waarin de mens de AI verslaat, en gelijke standen: wat zegt de check daar?",
        },
        "rows": ["zekerheid", "AI", "mens", "je team"],
        "threshold": "grens 80",
        "of": "{n}/20",
        "head": ["grens", "goed, van 20", "jij", "course"],
        "ai_line": "AI 14",
        "person_line": "mens 13",
        "alt_team": "je team_answer met een grens van 80 heeft {n} van de 20 mails goed",
        "alt_kind": "je labels voor de grenzen 50 tot 100: {values}",
    },
}
_ANSWERS = ("spam", "ok")


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found = _call(lambda: [fn(*c) for c in cases])
    return type(found) is not list or found != [course(*c) for c in cases]


def _verdict_note(w: dict, off: bool, elsewhere: bool) -> str:
    """The note under a picture: what differs in the picture, else what differs in the check, else why it is right."""
    if off:
        return _note(w["off"], _LOSS_UI)
    return _note(w["elsewhere"], _LOSS_UI) if elsewhere else _note(w["right"])


def team_svg(got: list, lang: str) -> tuple:
    """The 20 mails as columns, sorted by confidence: a bar for the confidence with the threshold across, then rows of
    squares for the AI, the person and the learner's team, filled where the answer is right, with a dashed box where
    the learner's team differs from the course's; True when an answer differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    course = team_answers(THRESHOLD)
    off = got != course
    fill = loss if off else pred
    x0, step, size = 50.0, 12.5, 9.0
    top, base = 14.0, 44.0

    def y_of(confidence):
        return base - (confidence - 50) / 50 * (base - top)

    parts = [_t(46, base - 2, words_["rows"][0], 6.5, 600, ink2, "end")]
    for k, (truth, ai, confidence, person) in enumerate(MAILS):
        x = x0 + k * step
        parts.append(_rect(x + 1, y_of(confidence), size - 2, base - y_of(confidence), ink3, "none", rx=0))
    parts.append(_line(x0 - 2, y_of(THRESHOLD), x0 + 20 * step, y_of(THRESHOLD), ink, 1.0))
    parts.append(_t(46, y_of(THRESHOLD) + 2.5, words_["threshold"], 6.5, 600, ink, "end"))
    rows = [([m[1] for m in MAILS], ink, None), ([m[3] for m in MAILS], ink, None), (got, fill, course)]
    for r, (answers, tint, want) in enumerate(rows):
        y = 52.0 + r * 14.0
        parts.append(_t(46, y + 7.5, words_["rows"][r + 1], 7, 600, ink2 if r < 2 else fill, "end"))
        for k, (answer, mail) in enumerate(zip(answers, MAILS)):
            x = x0 + k * step
            if answer == mail[0]:
                parts.append(_rect(x, y, size, size, tint, "none", rx=1))
            else:
                parts.append(_rect(x, y, size, size, "none", ink3 if r < 2 else tint, rx=1))
            if want is not None and answer != want[k]:
                parts.append(_rect(x - 1.5, y - 1.5, size + 3, size + 3, "none", ink2, "2 1.5", rx=1))
        parts.append(_t(x0 + 20 * step + 2, y + 7.5, words_["of"].format(n=right(answers)), 7, 600,
                        ink if r < 2 else fill))
    return _svg(98, words_["alt_team"].format(n=right(got)), parts), off


def _short(text_: str, n: int = 14) -> str:
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


def kind_svg(got: list, lang: str) -> tuple:
    """A row per threshold: a bar of how many mails the team gets right, lines at the AI alone and the person alone,
    the learner's label, and the course's label in a dashed box where they differ; True when a label differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    found = scores()
    course = [kind(s, 14, 13) for s in found]
    off = got != course
    stroke = loss if off else pred
    head = words_["head"]

    def x_of(score):
        return 40.0 + (score - 10) * 15.0

    top = 26.0
    parts = [_t(4, 20, head[0], 7, 700, ink2), _t(x_of(10), 20, head[1], 7, 700, ink2),
             _t(232, 20, head[2], 7, 700, ink2, "middle")]
    if off:
        parts.append(_t(297, 20, head[3], 7, 700, ink2, "middle"))
    for k, (t, score, mine, want) in enumerate(zip(THRESHOLDS, found, got, course)):
        y = top + k * 15
        parts.append(_t(30, y + 10, str(t), 7, 400, ink2, "end"))
        parts.append(_rect(x_of(10), y + 3, x_of(score) - x_of(10), 9, ink3, "none", rx=0))
        parts.append(_t(x_of(score) + 3, y + 10, str(score), 7, 600, ink, "start"))
        parts.append(_rect(202, y + 1.5, 60, 12, "none", stroke, rx=3))
        parts.append(_t(232, y + 10, _short(mine), 6.5, 600, stroke, "middle", _MONO))
        if mine != want:
            parts.append(_rect(267, y + 1.5, 60, 12, "none", ink2, "2 1.5", rx=3))
            parts.append(_t(297, y + 10, want, 6.5, 400, ink2, "middle", _MONO))
    bottom = top + len(THRESHOLDS) * 15
    for score, label, anchor in ((13, words_["person_line"], "end"), (14, words_["ai_line"], "start")):
        parts.append(_line(x_of(score), top, x_of(score), bottom, ink, 1.0))
        parts.append(_t(x_of(score) + (-2 if anchor == "end" else 2), 9, label, 7, 600, ink, anchor))
    values = "; ".join(f"{t}: {mine}" for t, mine in zip(THRESHOLDS, got))
    return _svg(bottom + 4, words_["alt_kind"].format(values=values), parts), off


def team_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["team"]
    fn = _fn(seen)

    def run_():
        found = team_answers(THRESHOLD, fn)
        if not all(type(v) is str and v in _ANSWERS for v in found):
            raise ValueError("not spam or ok")
        return found

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = team_svg(got, lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, team_answer))
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def kind_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["kind"]
    fn = _fn(seen)

    def run_():
        found = [fn(s, 14, 13) for s in scores()]
        if not all(type(v) is str and 0 < len(v) <= 40 for v in found):
            raise ValueError("not a short text")
        return found

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = kind_svg(got, lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, kind))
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
    """A value in a check message: a text in double quotes, as Python would accept it."""
    return check._as_code(v) if isinstance(v, (str, list)) else repr(v)


# exercise 1: team_answer
_T_END = ("        return ai\n"
          "    return person\n")


def _tg(fill: str) -> str:
    return "def team_answer(ai, confidence, person, threshold):\n" + f"    if {fill}:\n" + _T_END


_T_START = _tg("...")
_T = _tg("confidence >= threshold")
_T_FLIP = _tg("confidence < threshold")
_T_FIXED = _tg("confidence >= 80")
_T_ABOVE = _tg("confidence > threshold")

# exercise 2: kind
_K_END = ("        return \"synergy\"\n"
          "    if team > person:\n"
          "        return \"augmentation\"\n"
          "    return \"neither\"\n")


def _kg(fill: str) -> str:
    return "def kind(team, ai, person):\n" + f"    if {fill}:\n" + _K_END


_K_START = _kg("...")
_K = _kg("team > ai and team > person")
_K_OR = _kg("team > ai or team > person")
_K_AI = _kg("team > ai")
_K_PERSON = _kg("team > person")
_K_TIES = _kg("team >= ai and team >= person")

EXERCISES = {
    "team": FunctionBox(
        name="team",
        function="team_answer",
        start=_T_START,
        solution=_T,
        visible=[("spam", 90, "ok", 80), ("spam", 60, "ok", 80), ("ok", 75, "spam", 70)],
        hidden=[("spam", 80, "ok", 80), ("ok", 95, "ok", 90), ("ok", 50, "spam", 55), ("spam", 99, "ok", 100),
                ("ok", 70, "spam", 50), ("ok", 85, "spam", 85), ("spam", 65, "ok", 65)],
        show=_shown,
        first=[_DOTS],
        picture=team_picture,
        mistakes=[
            Mistake("flip", wrong=_T_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test follows the AI exactly when it "
                       "is unsure, and the person when the AI is sure. Which way should the comparison point?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test volgt de AI precies als de AI "
                       "onzeker is, en de mens als de AI zeker is. Welke kant moet de vergelijking op wijzen?"),
            Mistake("fixed", wrong=_T_FIXED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test compares the confidence with "
                       "80, whatever threshold the call gives. Which name holds the threshold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test vergelijkt de zekerheid met 80, "
                       "welke grens de aanroep ook meegeeft. Welke naam bevat de grens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that is `True` when the AI is at least as sure as the "
                            "threshold.",
                      "nl": "Vervang de `...` door een test: `True` als de AI minstens zo zeker is als de grens."},
            "arguments": {"en": "The check calls `{call}`, with two answers, a confidence and a threshold, and the "
                                "`def` line of your function has a different number of names between its "
                                "parentheses. Can you keep `(ai, confidence, person, threshold)`?",
                          "nl": "De check roept `{call}` aan, met twee antwoorden, een zekerheid en een grens, en de "
                                "`def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je "
                                "`(ai, confidence, person, threshold)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your team take the AI's answer "
                            "exactly when the AI is sure enough?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neemt je team het antwoord van de AI "
                            "precies over als de AI zeker genoeg is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the AI is exactly as sure as the threshold. Does the recipe count "
                             "the threshold itself?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier is de AI precies zo zeker als de grens. Telt het recept "
                             "de grens zelf mee?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Do both branches still end in a "
                                "`return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigen beide takken nog met een "
                                "`return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many mails does your team get right, and "
                              "how many do the AI and the person get right alone?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel mails heeft je team goed, en "
                              "hoeveel hebben de AI en de mens alleen goed?"},
        },
    ),
    "kind": FunctionBox(
        name="kind",
        function="kind",
        start=_K_START,
        solution=_K,
        visible=[(17, 14, 13), (15, 16, 13), (15, 13, 16)],
        hidden=[(14, 14, 13), (13, 14, 13), (16, 15, 16), (18, 14, 15), (12, 14, 13), (20, 20, 20), (16, 14, 13),
                (14, 13, 14)],
        show=_shown,
        first=[_DOTS],
        picture=kind_picture,
        mistakes=[
            Mistake("or", wrong=_K_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, beating one of the two is "
                       "enough for synergy. Should the team beat the AI and the person both?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` is het verslaan van één van de "
                       "twee genoeg voor synergie. Moet het team de AI en de mens allebei verslaan?"),
            Mistake("ai", wrong=_K_AI,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test only compares the team with "
                       "the AI, so a team that loses to the person still counts as synergy. Who else should the team "
                       "beat?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test vergelijkt het team alleen met de "
                       "AI, zodat een team dat slechter is dan de mens toch als synergie telt. Wie moet het team nog "
                       "meer verslaan?"),
            Mistake("person", wrong=_K_PERSON,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test only compares the team with "
                       "the person, so a team that loses to the AI still counts as synergy. Who else should the team "
                       "beat?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test vergelijkt het team alleen met de "
                       "mens, zodat een team dat slechter is dan de AI toch als synergie telt. Wie moet het team nog "
                       "meer verslaan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that is `True` when the team gets more mails right than "
                            "the AI, and more than the person.",
                      "nl": "Vervang de `...` door een test: `True` als het team meer mails goed heeft dan de AI, en "
                            "meer dan de mens."},
            "arguments": {"en": "The check calls `{call}`, with three numbers of right mails, and the `def` line of "
                                "your function has a different number of names between its parentheses. Can you "
                                "keep `(team, ai, person)`?",
                          "nl": "De check roept `{call}` aan, met drie aantallen goede mails, en de `def`-regel van je "
                                "functie heeft een ander aantal namen tussen de haakjes. Kun je `(team, ai, person)` "
                                "houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your first test ask whether "
                            "the team beats both the AI and the person?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je eerste test of het team de "
                            "AI en de mens allebei verslaat?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the team gets exactly as many right as one of the two. Is a tie "
                             "a win?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier heeft het team precies evenveel goed als één van de twee. "
                             "Is gelijkspel winst?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does every branch still end in a "
                                "`return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt elke tak nog met een `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: from which threshold to which does the team "
                              "beat both?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: van welke grens tot welke verslaat het "
                              "team beide?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["team", "kind", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("team", _T_START, "empty", None),
    ("team", "", "empty", None),
    ("team", _T, "correct", None),
    ("team", _tg("threshold <= confidence"), "correct", None),
    ("team", _tg("not confidence < threshold"), "correct", None),
    ("team", _T_FLIP, "wrong", "flip"),
    ("team", _tg("threshold > confidence"), "wrong", "flip"),
    ("team", _T_FIXED, "wrong", "fixed"),
    ("team", _T_ABOVE, "almost", None),
    ("team", _tg("threshold < confidence"), "almost", None),
    ("team", _tg("False"), "wrong", None),
    ("team", _tg("confidence >= threshold:"), "error", None),
    ("team", _T.replace("def team_answer(ai, confidence, person, threshold):", "def team_answer(ai, confidence):"),
     "error", "arguments"),
    ("team", _T.replace("    return person\n", "    if threshold == -1:\n        return person\n"),
     "wrong", "unreached"),
    ("team", _T.replace("return", "answer ="), "wrong", "no-return"),
    ("team", _T.replace("    return person\n", "    print(person)\n"), "wrong", "prints"),
    ("team", _T.replace("def team_answer(ai, confidence, person, threshold):\n",
                        "def team_answer(ai, confidence, person, threshold):\n    extra = ...\n"),
     "wrong", "dots-left"),
    ("team", "x = 1\n", "wrong", "no-function"),
    ("kind", _K_START, "empty", None),
    ("kind", "", "empty", None),
    ("kind", _K, "correct", None),
    ("kind", _kg("team > person and team > ai"), "correct", None),
    ("kind", _kg("ai < team and person < team"), "correct", None),
    ("kind", _kg("team > max(ai, person)"), "correct", None),
    ("kind", _K_OR, "wrong", "or"),
    ("kind", _K_AI, "wrong", "ai"),
    ("kind", _K_PERSON, "wrong", "person"),
    ("kind", _K_TIES, "almost", None),
    ("kind", _kg("team >= max(ai, person)"), "almost", None),
    ("kind", _kg("False"), "wrong", None),
    ("kind", _kg("team > ai and"), "error", None),
    ("kind", _K.replace("def kind(team, ai, person):", "def kind(team, ai):"), "error", "arguments"),
    ("kind", _K.replace('    return "neither"\n', ""), "wrong", "unreached"),
    ("kind", _K.replace("return", "answer ="), "wrong", "no-return"),
    ("kind", _K.replace('    return "neither"\n', '    print("neither")\n'), "wrong", "prints"),
    ("kind", _K.replace("def kind(team, ai, person):\n", "def kind(team, ai, person):\n    extra = ...\n"),
     "wrong", "dots-left"),
    ("kind", "x = 1\n", "wrong", "no-function"),
]
