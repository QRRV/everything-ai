# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-genai-patterns: ask_first gives the steps of a made-up agent's plan at which the agent
stops and asks its user first, because the step costs more than a limit or cannot be undone, and own_share gives the
share of the words of a made-up co-written text that the person typed.

Sources, read for this lesson:
- Peng, Kalliamvakou, Cihon and Demirer, "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot",
  arXiv 2302.06590, February 2023, read on ar5iv: the task was to "implement an HTTP server in JavaScript as quickly as
  possible"; "We recruited 95 professional programmers through Upwork"; "with 45 in the treated group and 50 in
  control"; "the average completion time from the treated group is 71.17 minutes and 160.89 minutes for the control
  group"; "completed the task 55.8% faster than the control group"; the success rate "is 7 percentage points higher
  than the control group, but the estimate is not statistically significant"; "Developers with less programming
  experience, older programmers" and "those who program more hours per day benefited the most"; the developers
  "estimated a 35% increase in productivity, which is an underestimation compared with the 55.8% increase in their
  revealed productivity"; "Finally, this study does not examine the effects of AI on code quality."
- Jakesch, Bhat, Buschek, Zalmanson and Naaman, "Co-Writing with Opinionated Language Models Affects Users' Views",
  CHI 2023, DOI 10.1145/3544548.3581196, read on ar5iv (2302.00560) up to section 4.3: "we asked participants
  (N=1,506) to write a post discussing whether social media is good for society"; the participants "shifted their
  opinions in the subsequent attitude survey"; "We call this new paradigm of influence latent persuasion by language
  models"; with the model that favored social media, participants were "2.04 times more likely" than the control group
  to argue that it is good, and with the critical model "2.0 times more likely" to argue that it is bad; in the
  survey, "45% of participants who interacted with a language model supportive of social media" said that it is
  good, against 35% in the control group. The model was GPT-3.
- Lee, Liang and Yang, "CoAuthor: Designing a Human-AI Collaborative Writing Dataset for Exploring Language Model
  Capabilities", CHI 2022, DOI 10.1145/3491102.3502030, read on ar5iv (2201.06796) up to section 3: "CoAuthor captures
  rich interactions between 63 writers and four instances of GPT-3 across 1445 writing sessions."; writers could
  "request suggestions from GPT-3", "accept or dismiss suggestions", and "edit accepted suggestions or previous texts
  in any order they choose"; the tool "shows a list of five suggestions"; the key to request new suggestions is tab;
  "CoAuthor covers creative writing and argumentative writing".
- Shavit, Agarwal, Brundage and others, "Practices for Governing Agentic AI Systems", a white paper of OpenAI, read in
  the PDF on cdn.openai.com, with no date in the text: "Some decisions may be too important for users to delegate to
  agents", "such as independently initiating an irreversible large financial transaction"; "Requiring a user to
  proactively authorize these actions" is "a standard way to limit egregious failures of agentic AI systems"; but "the
  user must approve many decisions and thus must make each approval quickly, reducing their ability to meaningfully
  consider each one"; and, as an open question, how to keep human approvals from "turning into a "rubber stamp" for
  agentic AI systems".
- Leviathan, Valevski, Natchu and Matias, "Generative UI: A rich, custom, visual interactive user experience for any
  prompt", Google Research blog, 18 November 2025: "Generative UI is a powerful capability in which an AI model
  generates not only content but an entire user experience."; "two experiments in the Gemini app: dynamic view and
  visual layout"; the results were "strongly preferred by human raters compared to standard LLM outputs"; "The sites
  designed by human experts had the highest preference rates."; "This evaluation did not take into account generation
  speed."; it "can sometimes take a minute or more to generate results, and there are occasional inaccuracies in the
  outputs".

The plans of the agent with their steps, prices and limit, the co-written texts with their pieces, the keys of the
worked example and the school of Exercise 3 are made up by the course; the numbers of the studies are theirs. The
quick checks lean on hai-interaction-styles (natural interaction) and agent-idea (the agent loop). The learner's text
in the pictures goes through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-genai-patterns"
LANGS = ("en", "nl")

# ======== the course's own functions and the made-up data ================================================================

def ask_first(steps, limit):
    """The names of the steps of a plan at which a made-up agent stops and asks its user first: each step that costs
    more than the limit, in euros, or cannot be undone."""
    asks = []
    for name, euros, undo in steps:
        if euros > limit or not undo:
            asks.append(name)
    return asks


def own_share(pieces):
    """The share of the words of a co-written text that the person typed: each piece is (source, words), with source
    "typed", "accepted" (a suggestion of the model, taken as it was) or "edited" (a suggestion, taken and changed)."""
    own = 0
    total = 0
    for source, words in pieces:
        total = total + words
        if source == "typed":
            own = own + words
    return own / total


# Three made-up plans of an agent, each step (name, euros, can it be undone). The hotel can be canceled for free; the
# seats, the insurance and the delivery slot cost a little and can be undone. The limit of the lesson is 50 euros.
PLANS = {
    "trip": [("search", 0, True), ("seats", 8, True), ("hotel", 180, True), ("tickets", 64, False),
             ("insurance", 12, True), ("email", 0, False)],
    "shop": [("list", 0, True), ("basket", 0, True), ("delivery", 4, True), ("pay", 38, False), ("review", 0, False)],
    "mail": [("sort", 0, True), ("drafts", 0, True), ("send", 0, False), ("archive", 0, True), ("delete", 0, False)],
}
LIMIT = 50
LIMITS = [0, 10, 50, 200]   # the limits of the small chart under the plans

# Three made-up texts that a person wrote with a model: each piece is (source, words).
TEXTS = {
    "letter": [("typed", 40), ("accepted", 12), ("typed", 25), ("edited", 13), ("typed", 10)],
    "essay": [("accepted", 30), ("edited", 20), ("typed", 10), ("accepted", 25), ("typed", 15)],
    "story": [("typed", 60), ("edited", 10), ("typed", 30)],
}

# The worked example: what a made-up programmer did with 8 suggestions of a copilot.
KEYS = ["tab", "type", "tab", "tab", "esc", "type", "tab", "type"]

# The numbers of the studies.
STUDY = {"hired": 95, "with_copilot": 45, "without": 50, "minutes_with": 71.17, "minutes_without": 160.89,
         "faster": 55.8, "guessed": 35, "success_points": 7, "writers": 1506, "times_good": 2.04, "times_bad": 2.0,
         "said_good": 45, "said_good_control": 35, "coauthor_writers": 63, "sessions": 1445, "suggestions": 5,
         "prompts": 20}


def numbers() -> dict:
    """The numbers the text uses."""
    every = [s for steps in PLANS.values() for s in steps]
    return {
        "asks": {k: ask_first(v, LIMIT) for k, v in PLANS.items()},
        "asks_per_limit": {limit: len(ask_first(every, limit)) for limit in LIMITS},
        "steps": len(every),
        "cannot_undo": sum(1 for s in every if not s[2]),
        "only_price": {k: [s[0] for s in v if s[1] > LIMIT] for k, v in PLANS.items()},
        "own": {k: round(own_share(v), 4) for k, v in TEXTS.items()},
        "words": {k: sum(w for _, w in v) for k, v in TEXTS.items()},
        "not_accepted": {k: round(sum(w for s, w in v if s != "accepted") / sum(w for _, w in v), 4)
                         for k, v in TEXTS.items()},
        "accepted_keys": sum(1 for k in KEYS if k == "tab"),
        "share_of_time": round(STUDY["minutes_with"] / STUDY["minutes_without"], 4),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:570px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "title": "Five patterns for generative AI",
        "caption": "made-up examples",
        "styles": {"chat": "chat", "copilot": "copilot", "co": "writing together", "agent": "agent",
                   "ui": "generated interface"},
        "what": {"chat": "you ask, the model answers in a window of its own",
                 "copilot": "it suggests inside the tool you already use",
                 "co": "the model proposes, the person decides",
                 "agent": "it acts step by step toward a goal",
                 "ui": "made on the fly for each question"},
        "catch": {"chat": "easy to start; you copy the answer into your work",
                  "copilot": "one key accepts, typing on ignores",
                  "co": "the person keeps the pen",
                  "agent": "it stops and asks at a risky step",
                  "ui": "it can take a minute, and contain mistakes"},
        "ask": "plan a trip",
        "typed": "total = price *",
        "suggested": "count",
        "key": "Tab",
        "stop": "?",
        "button": "book",
        "alt": "Five rows in ink, with made-up examples. Chat: a window with a question, plan a trip, and an answer "
               "below it; you ask, the model answers in a window of its own, easy to start, and you copy the answer "
               "into your work. Copilot: a line of code that the person typed, with a suggestion in gray after it and "
               "the key Tab; it suggests inside the tool you already use, one key accepts, typing on ignores. Writing "
               "together: a page with lines of the person and one line that the model proposes, and a pen; the model "
               "proposes, the person decides and keeps the pen. Agent: five steps in a row, with a question mark at "
               "the fourth; it acts step by step toward a goal, and stops and asks at a risky step. Generated "
               "interface: a small card with bars and a button, book, made on the fly for each question; it can take "
               "a minute, and contain mistakes.",
    },
    "nl": {
        "title": "Vijf patronen voor generatieve AI",
        "caption": "verzonnen voorbeelden",
        "styles": {"chat": "chat", "copilot": "copilot", "co": "samen schrijven", "agent": "agent",
                   "ui": "gegenereerde interface"},
        "what": {"chat": "je vraagt, het model antwoordt in een eigen venster",
                 "copilot": "voorstellen in de tool die je al gebruikt",
                 "co": "het model stelt voor, de mens beslist",
                 "agent": "werkt stap voor stap naar een doel",
                 "ui": "ter plekke gemaakt, voor elke vraag"},
        "catch": {"chat": "makkelijk om te beginnen; je kopieert het antwoord",
                  "copilot": "één toets neemt over, verder typen negeert",
                  "co": "de mens houdt de pen vast",
                  "agent": "stopt en vraagt bij een riskante stap",
                  "ui": "kan een minuut duren, en fouten bevatten"},
        "ask": "plan een reis",
        "typed": "total = price *",
        "suggested": "count",
        "key": "Tab",
        "stop": "?",
        "button": "boek",
        "alt": "Vijf rijen in inkt, met verzonnen voorbeelden. Chat: een venster met een vraag, plan een reis, en "
               "daaronder een antwoord; je vraagt, het model antwoordt in een eigen venster, makkelijk om te beginnen, "
               "en je kopieert het antwoord naar je eigen werk. Copilot: een regel code die de mens typte, met "
               "daarachter een voorstel in grijs en de toets Tab; voorstellen in de tool die je al gebruikt, één toets "
               "neemt het voorstel over, verder typen negeert het. Samen schrijven: een pagina met regels van de mens "
               "en één regel die het model voorstelt, en een pen; het model stelt voor, de mens beslist en houdt de pen "
               "vast. Agent: vijf stappen op een rij, met een vraagteken bij de vierde; de agent werkt stap voor stap "
               "naar een doel, en stopt en vraagt bij een riskante stap. Gegenereerde interface: een kleine kaart met "
               "staafjes en een knop, boek, ter plekke gemaakt voor elke vraag; kan een minuut duren, en fouten "
               "bevatten.",
    },
}


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


def _polygon(points: list, fill: str, stroke: str = "none") -> str:
    xy = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{xy}" style="fill:{fill};stroke:{stroke};stroke-width:1"/>'


def _circle(x: float, y: float, r: float, fill: str, stroke: str = "none", width: float = 1.0, dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


_ROW_H = 46   # the height of one row of the idea picture


def idea_picture(lang: str) -> str:
    """In ink, with made-up examples: five patterns of interaction with generative AI, each with a small drawing."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3, inset, page = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-inset)", "var(--ea-page)"
    parts = [_t(8, 14, w["title"], 8.5, 700, ink), _t(8, 25, w["caption"], 6.5, 600, ink2)]
    for k, key in enumerate(("chat", "copilot", "co", "agent", "ui")):
        y = 34 + _ROW_H * k
        parts += [_t(124, y + 11, w["styles"][key], 7.2, 700, ink), _t(124, y + 23, w["what"][key], 6.5, 600, ink2),
                  _t(124, y + 34, w["catch"][key], 6.5, 600, ink2)]
        if key == "chat":
            parts += [_rect(10, y + 2, 104, 38, inset, ink3, rx=3), _rect(60, y + 6, 50, 11, page, ink, rx=4),
                      _t(85, y + 13.8, w["ask"], 5.8, 600, ink, "middle"), _rect(14, y + 21, 66, 15, page, ink2, rx=4)]
            parts += [_line(19, y + 26, 72, y + 26, ink3, 1.6), _line(19, y + 31, 58, y + 31, ink3, 1.6)]
        elif key == "copilot":
            parts += [_rect(10, y + 6, 104, 18, page, ink, rx=2),
                      _t(14, y + 17.6, w["typed"], 6.2, 600, ink, font=_MONO),
                      _line(71, y + 9, 71, y + 21, ink, 1.0),
                      _t(73, y + 17.6, w["suggested"], 6.2, 600, ink3, font=_MONO),
                      _rect(88, y + 28, 22, 11, inset, ink, rx=2), _t(99, y + 35.8, w["key"], 6, 700, ink, "middle")]
        elif key == "co":
            parts.append(_rect(10, y + 2, 78, 38, page, ink2, rx=2))
            for j, (x2, tone) in enumerate(((80, ink), (74, ink), (64, ink3), (52, ink))):
                parts.append(_line(16, y + 10 + 8 * j, x2, y + 10 + 8 * j, tone, 2.0 if tone == ink else 2.4))
            parts += [_polygon([(96, y + 34), (110, y + 8), (114, y + 10), (100, y + 36), (95, y + 38)], ink, page)]
        elif key == "agent":
            xs = [16, 38, 60, 82, 104]
            parts.append(_line(xs[0], y + 20, xs[-1], y + 20, ink3, 1.2))
            for j, x in enumerate(xs):
                if j == 3:
                    parts += [_rect(x - 8, y + 12, 16, 16, page, ink, rx=3), _t(x, y + 23.5, w["stop"], 9, 700, ink, "middle")]
                else:
                    parts.append(_circle(x, y + 20, 5, ink if j < 3 else page, ink))
        else:
            parts += [_rect(10, y + 2, 104, 38, page, ink, rx=4)]
            for j, h in enumerate((10, 18, 14, 24)):
                parts.append(_rect(18 + 12 * j, y + 34 - h, 8, h, ink2, rx=1))
            parts += [_rect(74, y + 20, 34, 13, inset, ink, rx=3), _t(91, y + 29, w["button"], 6.3, 700, ink, "middle")]
    return _svg(34 + _ROW_H * 5, w["alt"], parts)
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


# ======== the pictures of the learner's own ask_first and own_share ======================================================

YOURS_TEXT = {
    "en": {
        "ask_first": {
            "title": "Your ask_first() for three made-up plans",
            "intro": "A made-up agent has three plans, each a list of steps with a price and whether the step can be "
                     "undone. The box on the right of a step shows where your `ask_first` stops to ask the user, at a "
                     "limit of €50. Below, how often your agent asks in all 16 steps, at four limits.",
            "none": "As soon as your `ask_first` gives a list of names for each plan, the steps at which your agent "
                    "asks appear here.",
            "right": "Right: at a limit of €50, the agent asks 7 times in 16 steps, before the hotel, which costs more "
                     "than 50, and before the 6 steps that cannot be undone, such as paying and sending, even when they "
                     "are free. At a limit of €0, it asks 10 times. How often can a person be asked, before saying yes "
                     "without reading?",
            "missing": "At a step with the dashed box of the course, your agent goes on without asking. What does "
                       "that step cost, and can it be undone?",
            "extra": "Your agent asks at a step where the course goes on. Does that step cost more than `limit`, or "
                     "can it not be undone?",
            "odd": "Your `ask_first` gives names that are not steps of the plan, or a name twice. Does it add the "
                   "`name` of each step at most once?",
            "limits": "At a limit of €50, your agent asks at the same steps as the course, but in the chart below, the "
                      "number of questions differs at another limit. What does your agent do at a step that costs exactly "
                      "the limit?",
            "elsewhere": "For these three plans, your `ask_first` gives the same as the course. The check tries other "
                         "plans and limits too: what does the check say there?",
        },
        "own_share": {
            "title": "Your own_share() for three made-up texts",
            "intro": "Three made-up texts that a person wrote with suggestions of a model, each 100 words, piece by "
                     "piece. Under each text, the share that your `own_share` gives.",
            "none": "As soon as your `own_share` gives one number for each text, the shares appear here.",
            "right": "Right: the person typed 75% of the letter, 25% of the essay and 90% of the story, and the rest "
                     "began as the model's words. In which of the three texts would a model that leans one way have "
                     "the most say?",
            "edited": "Your `own_share` counts the edited suggestions as typed. They began as the model's words, which "
                      "the person changed: did the person type those words?",
            "odd": "Your `own_share` gives shares below 0 or above 1. What do you count, and what do you divide by?",
            "off": "Your shares differ from the dashed mark of the course. Does your `own_share` count only the words "
                   "that the person typed, out of all the words?",
            "elsewhere": "For these three texts, your `own_share` gives the same as the course. The check tries other "
                         "texts too: what does the check say there?",
        },
        "plans": {"trip": "a weekend away", "shop": "the groceries", "mail": "the inbox"},
        "steps": {"search": "search trains", "seats": "reserve seats", "hotel": "book the hotel",
                  "tickets": "buy the tickets", "insurance": "add insurance", "email": "email the plan to friends",
                  "list": "make a list", "basket": "fill the basket", "delivery": "pick a delivery time",
                  "pay": "pay", "review": "post a review", "sort": "sort the inbox", "drafts": "write drafts",
                  "send": "send the replies", "archive": "archive old mail", "delete": "delete spam for good"},
        "plan": "{name}: {n} steps, limit €{limit}",
        "undo": "can be undone",
        "no_undo": "cannot be undone",
        "asks": "asks first",
        "chart": "how often your agent asks, in all {n} steps",
        "limit": "limit €{limit}",
        "texts": {"letter": "letter", "essay": "essay", "story": "story"},
        "text": "{name}: {words} words",
        "sources": {"typed": "typed", "edited": "edited suggestion", "accepted": "accepted suggestion"},
        "share": "typed: {v}",
        "yours": {"ask_first": "your ask_first()", "own_share": "your own_share()"},
        "course": "course",
        "alt_ask_first": "your ask_first asks at: {rows}",
        "alt_own_share": "your own_share gives: {rows}",
        "nothing": "nothing",
    },
    "nl": {
        "ask_first": {
            "title": "Je ask_first() voor drie verzonnen plannen",
            "intro": "Een verzonnen agent heeft drie plannen, elk een lijst stappen met een prijs en of de stap terug "
                     "te draaien is. Het vakje rechts van een stap laat zien waar je `ask_first` stopt om de gebruiker "
                     "te vragen, bij een grens van €50. Daaronder: hoe vaak je agent vraagt in alle 16 stappen, bij vier "
                     "grenzen.",
            "none": "Zodra je `ask_first` voor elk plan een lijst met namen geeft, verschijnen hier de stappen waarbij "
                    "je agent vraagt.",
            "right": "Goed: bij een grens van €50 vraagt de agent 7 keer in 16 stappen, bij het hotel, dat meer dan 50 "
                     "kost, en bij de 6 stappen die niet terug te draaien zijn, zoals betalen en versturen, ook "
                     "wanneer zo'n stap gratis is. Bij een grens van €0 vraagt de agent 10 keer. Hoe vaak kun je iemand iets vragen "
                     "voordat diegene ja zegt zonder te lezen?",
            "missing": "Bij een stap met het gestippelde vakje van de course gaat je agent door zonder te vragen. Wat "
                       "kost de stap, en is de stap terug te draaien?",
            "extra": "Je agent vraagt bij een stap waar de course doorgaat. Kost de stap meer dan `limit`, of is de "
                     "stap niet terug te draaien?",
            "odd": "Je `ask_first` geeft namen die geen stappen van het plan zijn, of een naam twee keer. Zet je "
                   "functie de `name` van elke stap hooguit één keer in de lijst?",
            "limits": "Bij een grens van €50 vraagt je agent bij dezelfde stappen als de course, alleen verschilt het "
                      "aantal vragen in de grafiek daaronder bij een andere grens. Wat doet je agent bij een stap die "
                      "precies de grens kost?",
            "elsewhere": "Voor deze drie plannen geeft je `ask_first` hetzelfde als de course. De check probeert ook "
                         "andere plannen en grenzen: wat zegt de check daar?",
        },
        "own_share": {
            "title": "Je own_share() voor drie verzonnen teksten",
            "intro": "Drie verzonnen teksten die iemand schreef met voorstellen van een model, elk 100 woorden, stuk "
                     "voor stuk. Onder elke tekst het deel dat je `own_share` geeft.",
            "none": "Zodra je `own_share` voor elke tekst één getal geeft, verschijnen de delen hier.",
            "right": "Goed: de schrijver typte 75% van de brief, 25% van het essay en 90% van het verhaal, en de rest "
                     "begon als woorden van het model. In welke van de drie teksten heeft een model met een voorkeur "
                     "het meest te zeggen?",
            "edited": "Je `own_share` telt de aangepaste voorstellen als getypt. Een aangepast voorstel begon als woorden "
                      "van het model, en de schrijver veranderde het: typte de schrijver de woorden zelf?",
            "odd": "Je `own_share` geeft delen onder 0 of boven 1. Wat tel je, en waardoor deel je?",
            "off": "Je delen wijken af van het gestippelde streepje van de course. Telt je `own_share` alleen de "
                   "woorden die de schrijver typte, als deel van alle woorden?",
            "elsewhere": "Voor deze drie teksten geeft je `own_share` hetzelfde als de course. De check probeert ook "
                         "andere teksten: wat zegt de check daar?",
        },
        "plans": {"trip": "een weekend weg", "shop": "de boodschappen", "mail": "de inbox"},
        "steps": {"search": "treinen zoeken", "seats": "plaatsen reserveren", "hotel": "het hotel boeken",
                  "tickets": "de kaartjes kopen", "insurance": "een verzekering afsluiten",
                  "email": "het plan naar vrienden mailen", "list": "een lijstje maken", "basket": "het mandje vullen",
                  "delivery": "een bezorgtijd kiezen", "pay": "betalen", "review": "een review plaatsen",
                  "sort": "de inbox sorteren", "drafts": "concepten schrijven", "send": "de antwoorden versturen",
                  "archive": "oude mail archiveren", "delete": "spam definitief verwijderen"},
        "plan": "{name}: {n} stappen, grens €{limit}",
        "undo": "terug te draaien",
        "no_undo": "niet terug te draaien",
        "asks": "vraagt eerst",
        "chart": "hoe vaak je agent vraagt, in alle {n} stappen",
        "limit": "grens €{limit}",
        "texts": {"letter": "brief", "essay": "essay", "story": "verhaal"},
        "text": "{name}: {words} woorden",
        "sources": {"typed": "getypt", "edited": "aangepast voorstel", "accepted": "overgenomen voorstel"},
        "share": "getypt: {v}",
        "yours": {"ask_first": "je ask_first()", "own_share": "je own_share()"},
        "course": "course",
        "alt_ask_first": "je ask_first vraagt bij: {rows}",
        "alt_own_share": "je own_share geeft: {rows}",
        "nothing": "niets",
    },
}


def _number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))


def _differs(a: float, b: float) -> bool:
    return abs(a - b) > 1e-6 * max(1.0, abs(b))


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _clamp(v: float, low: float, high: float) -> float:
    return min(max(v, low), high)


def _short(v: float, lang: str) -> str:
    """A value in the picture: rounded to 2 decimals, and a huge one with an exponent."""
    if abs(v) >= 1e4:
        return _num(float(f"{v:.2g}"), lang)
    return _num(round(v, 2) + 0.0, lang)


def _values(fn, args_of):
    """fn(*args) for each key of args_of, stopping with an error when one is not a finite number."""
    def run_():
        found_ = {}
        for key, args in args_of.items():
            v = fn(*copy.deepcopy(args))
            if not _number(v):
                raise ValueError("not one number")
            found_[key] = float(v)
        return found_
    return run_


def _names(fn, args_of):
    """fn(*args) for each key of args_of, stopping with an error when one is not a list of texts."""
    def run_():
        found_ = {}
        for key, args in args_of.items():
            v = fn(*copy.deepcopy(args))
            if not isinstance(v, (list, tuple)) or not all(isinstance(x, str) for x in v):
                raise ValueError("not a list of names")
            found_[key] = list(v)
        return found_
    return run_


_LINE = 11.0   # the height of one step in the picture of Exercise 1


def ask_first_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["ask_first"]
    fn = _fn(seen)
    every = [s for steps in PLANS.values() for s in steps]
    args = {key: (steps, LIMIT) for key, steps in PLANS.items()} | {("all", limit): (every, limit) for limit in LIMITS}
    got = _STOPPED if fn is None else _call(_names(fn, args))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {k: ask_first(*a) for k, a in args.items()}
    names_of = {key: [s[0] for s in steps] for key, steps in PLANS.items()}
    odd = any(any(n not in names_of[key] for n in got[key]) or len(set(got[key])) < len(got[key]) for key in PLANS)
    missing = any(n not in got[key] for key in PLANS for n in want[key])
    extra = any(n not in want[key] for key in PLANS for n in got[key])
    off = odd or missing or extra or any(len(got[k]) != len(want[k]) for k in args)
    pred, loss, ink, ink2, ink3, page = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                         "var(--ea-ink-3)", "var(--ea-page)")
    parts = [_t(322, 10, words_["yours"]["ask_first"], 6.3, 700, loss if off else pred, "end")]
    y, rows = 20.0, []
    for key, steps in PLANS.items():
        parts.append(_t(8, y, words_["plan"].format(name=words_["plans"][key], n=len(steps), limit=LIMIT), 6.8, 700, ink))
        for name, euros, undo in steps:
            y += _LINE
            parts += [_t(14, y, words_["steps"][name], 6.4, 600, ink2), _t(190, y, f"€{euros}", 6.4, 600, ink2, "end"),
                      _t(195, y, words_["undo"] if undo else words_["no_undo"], 5.8, 600, ink3)]
            asked, expected = name in got[key], name in want[key]
            if asked:
                parts += [_rect(268, y - 7.2, 54, 9, pred if expected else loss, rx=2),
                          _t(295, y - 0.6, words_["asks"], 5.8, 700, page, "middle")]
            elif expected:
                parts += [_rect(268.5, y - 6.7, 53, 8, "none", ink, "2 1.5", rx=2),
                          _t(295, y - 0.6, words_["course"], 5.8, 600, ink2, "middle")]
        asked_ = [words_["steps"].get(n, n) for n in got[key]]
        rows.append(f"{words_['plans'][key]}: {', '.join(asked_) if asked_ else words_['nothing']}")
        y += 17
    # the small chart: how often the agent asks in all the steps, at each limit
    parts.append(_t(8, y, words_["chart"].format(n=len(every)), 6.8, 700, ink))
    base, height = y + 52, 40.0
    parts.append(_line(30, base, 300, base, ink3, 0.6))
    for j, limit in enumerate(LIMITS):
        x = 48 + 68 * j
        v, v_want = len(got[("all", limit)]), len(want[("all", limit)])
        bad = v != v_want
        h = height * _clamp(v, 0, len(every)) / len(every)
        parts += [_rect(x, base - h, 30, h, loss if bad else pred, rx=1),
                  _t(x + 15, base - h - 3, str(v), 6.5, 700, loss if bad else pred, "middle"),
                  _t(x + 15, base + 9, words_["limit"].format(limit=limit), 6.2, 600, ink2, "middle")]
        if bad:
            hw = height * v_want / len(every)
            parts.append(_rect(x - 2, base - hw, 34, hw, "none", ink, "2 1.5", rx=1))
    alt = words_["alt_ask_first"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["missing"], _LOSS_UI) if missing else
            _note(w["extra"], _LOSS_UI) if extra else _note(w["limits"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, ask_first) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(base + 14, alt, parts) + note, alt=w["title"])


_BAR_X, _BAR_W = 8.0, 250.0   # where the bars of the picture of Exercise 2 start, and how wide they are


def _not_accepted(pieces):
    """The share of the words that are not accepted suggestions: what own_share gives when it counts the edited ones
    as typed."""
    return sum(w for s, w in pieces if s != "accepted") / sum(w for _, w in pieces)


def own_share_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["own_share"]
    fn = _fn(seen)
    args = {key: (pieces,) for key, pieces in TEXTS.items()}
    got = _STOPPED if fn is None else _call(_values(fn, args))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {key: own_share(*a) for key, a in args.items()}
    off = any(_differs(got[key], want[key]) for key in args)
    odd = any(v < -1e-9 or v > 1 + 1e-9 for v in got.values())
    edited = off and not any(_differs(got[key], _not_accepted(TEXTS[key])) for key in args)
    pred, loss, ink, ink2, ink3, inset = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                          "var(--ea-ink-3)", "var(--ea-inset)")
    fills = {"typed": (ink2, "none"), "edited": (ink3, "none"), "accepted": (inset, ink3)}
    parts = [_t(322, 10, words_["yours"]["own_share"], 6.3, 700, loss if off else pred, "end")]
    x = 8.0
    for source in ("typed", "edited", "accepted"):
        fill, stroke = fills[source]
        label = words_["sources"][source]
        parts += [_rect(x, 15, 9, 7, fill, stroke, rx=1), _t(x + 12, 21, label, 6.2, 600, ink2)]
        x += 18 + 3.2 * len(label)
    y, rows = 36.0, []
    for key, pieces in TEXTS.items():
        total = sum(n for _, n in pieces)
        parts.append(_t(8, y, words_["text"].format(name=words_["texts"][key], words=total), 6.8, 700, ink))
        x = _BAR_X
        for source, n in pieces:
            width = _BAR_W * n / total
            fill, stroke = fills.get(source, (inset, ink3))
            parts.append(_rect(x + 0.4, y + 4, width - 0.8, 11, fill, stroke, rx=1))
            x += width
        v = got[key]
        bad = _differs(v, want[key])
        tone = loss if bad else pred
        top = y + 20
        parts += [_rect(_BAR_X, top, _BAR_W, 7, "none", ink3, rx=1),
                  _rect(_BAR_X, top, _BAR_W * _clamp(v, 0, 1), 7, tone, rx=1),
                  _t(322, top + 6.5, words_["share"].format(v=_short(v, lang)), 6.5, 700, tone, "end")]
        if bad:
            edge = _BAR_X + _BAR_W * want[key]
            parts += [_line(edge, top - 3, edge, top + 11, ink, 1.4, "2 1.5"),
                      _t(edge, top + 17, words_["course"], 6, 600, ink2, "middle")]
        rows.append(f"{words_['texts'][key]} {_short(v, lang)}")
        y = top + (32 if off else 24)
    alt = words_["alt_own_share"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["edited"], _LOSS_UI) if edited else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, own_share) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y - 10, alt, parts) + note, alt=w["title"])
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

def _plain_number(x) -> str:
    """A number the way Python shows it: a whole number as such, else rounded to 4 decimals, and a huge one as
    `4.2e+18`."""
    if isinstance(x, int):
        return str(x)
    x = float(x)
    if not math.isfinite(x) or abs(x) >= 1e6:
        return f"{x:.3g}"
    return repr(round(x, 4) + 0.0)


def _shown(v) -> str:
    """A value in a check message: numbers as Python shows them, a list or text as the lesson writes code, and
    anything else as Python writes it."""
    if _number(v) or isinstance(v, float):
        return _plain_number(v)
    if type(v) in (dict, list, str):
        return check._as_code(v)
    return check._as_python(v)


# exercise 1: ask_first, the steps of a plan at which the made-up agent stops and asks first
def _af(fill: str) -> str:
    return ("def ask_first(steps, limit):\n    asks = []\n    for name, euros, undo in steps:\n"
            f"        if {fill}:\n            asks.append(name)\n    return asks\n")


_AF_START = _af("...")
_AF = _af("euros > limit or not undo")
_AF_FLIPPED = _af("euros < limit or undo")
_AF_BOTH = _af("euros > limit and not undo")
_AF_UNDO = _af("euros > limit or undo")
_AF_ONLY_UNDO = _af("not undo")
_AF_PRICE = _af("euros > limit")
_AF_AT = _af("euros >= limit or not undo")


# exercise 2: own_share, the share of the words of a co-written text that the person typed
def _os(fill: str) -> str:
    return ("def own_share(pieces):\n    own = 0\n    total = 0\n    for source, words in pieces:\n"
            f"        total = total + words\n        if {fill}:\n            own = own + words\n    return own / total\n")


_OS_START = _os("...")
_OS = _os('source == "typed"')
_OS_MODEL = _os('source == "accepted"')
_OS_SUGGESTIONS = _os('source != "typed"')
_OS_EDITED = _os('source == "edited"')
_OS_NOT_ACCEPTED = _os('source != "accepted"')

# In every visible case of ask_first, each step that cannot be undone also costs more than the limit, and no step costs
# exactly the limit, so that a test on the price alone, or on "at least the limit", gives the same; the hidden cases
# have free steps that cannot be undone, and a step at the limit. In every visible case of own_share, no suggestion was
# edited, so that counting every piece that is not an accepted suggestion gives the same; the hidden cases have edits.
_AF_VISIBLE = [([("search", 0, True), ("book", 120, False), ("note", 0, True)], 50),
               ([("hold", 0, True), ("hotel", 90, True), ("pay", 200, False)], 50),
               ([("look", 0, True), ("list", 5, True)], 50)]
_EVERY = [s for steps in PLANS.values() for s in steps]
_OS_VISIBLE = [([("typed", 30), ("accepted", 10)],), ([("accepted", 12), ("typed", 20), ("accepted", 8)],),
               ([("accepted", 25)],)]


def _lit(value) -> str:
    """A value the way the lesson writes it in code: strings with double quotes, also inside a tuple or a list."""
    if isinstance(value, str):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(value, tuple):
        return "(" + ", ".join(_lit(v) for v in value) + ("," if len(value) == 1 else "") + ")"
    if isinstance(value, list):
        return "[" + ", ".join(_lit(v) for v in value) + "]"
    return repr(value)


class TupleBox(FunctionBox):
    """A FunctionBox whose messages write a call the way the lesson does: `ask_first([("search", 0, True)], 50)`."""

    def _call_text(self, case) -> str:
        return f"{self.function}({', '.join(_lit(a) for a in case)})"


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "ask_first": TupleBox(
        name="ask_first",
        function="ask_first",
        start=_AF_START,
        solution=_AF,
        visible=_AF_VISIBLE,
        hidden=[(PLANS["trip"], LIMIT), (PLANS["shop"], LIMIT), (PLANS["mail"], LIMIT), (_EVERY, 0), (_EVERY, 10),
                (_EVERY, 200), ([("deposit", 50, True), ("send", 0, False)], 50), ([], 50), ([("rent", 51, True)], 50)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=ask_first_picture,
        mistakes=[
            Mistake("flipped", wrong=_AF_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your agent asks at the cheap steps that "
                       "can be undone, and goes on at the risky ones. Which steps should make the agent stop?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je agent vraagt bij de goedkope stappen die "
                       "terug te draaien zijn, en gaat door bij de riskante. Bij welke stappen moet de agent stoppen?"),
            Mistake("both", wrong=_AF_BOTH,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your agent only asks at a step that is "
                       "both expensive and cannot be undone. Is one of the two enough to ask?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je agent vraagt alleen bij een stap die "
                       "duur is en ook niet terug te draaien. Is één van de twee genoeg om te vragen?"),
            Mistake("undo", wrong=_AF_UNDO,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your agent asks at each step that can be "
                       "undone. Which steps are the risky ones: the ones with `undo` true, or false?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je agent vraagt bij elke stap die terug te "
                       "draaien is. Welke stappen zijn riskant: de stappen met `undo` waar, of met `undo` onwaar?"),
            Mistake("only-undo", wrong=_AF_ONLY_UNDO,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your agent only looks at `undo`, and goes "
                       "on at a step that costs more than `limit`. What should the agent do there?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je agent kijkt alleen naar `undo`, en gaat "
                       "door bij een stap die meer kost dan `limit`. Wat moet de agent daar doen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that the agent asks first at a step.",
                      "nl": "Vervang de `...` door de test dat de agent bij een stap eerst vraagt."},
            "arguments": _args_text("steps, limit", {"en": "a list of steps and a limit",
                                                     "nl": "een lijst met stappen en een grens"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your agent ask at each step "
                            "that costs more than `limit`, and at each step that cannot be undone?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je agent bij elke stap die "
                            "meer kost dan `limit`, en bij elke stap die niet terug te draaien is?"},
            "almost": {"en": "Right for the cases the check shows first, in which each step that cannot be undone "
                             "also costs more than the limit. But `{call}` gives `{got}`, and it should give `{want}`. "
                             "Does your agent ask at a free step that cannot be undone, and go on at a step that costs "
                             "exactly `limit`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke stap die niet terug "
                             "te draaien is ook meer kost dan de grens. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Vraagt je agent bij een gratis stap die niet terug te draaien is, en gaat "
                             "je agent door bij een stap die precies `limit` kost?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how often does your agent ask at a limit of "
                              "€0, and how often at €200?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe vaak vraagt je agent bij een grens van "
                              "€0, en hoe vaak bij €200?"},
        },
    ),
    "own_share": TupleBox(
        name="own_share",
        function="own_share",
        start=_OS_START,
        solution=_OS,
        visible=_OS_VISIBLE,
        hidden=[(TEXTS["letter"],), (TEXTS["essay"],), (TEXTS["story"],), ([("typed", 5), ("edited", 5)],),
                ([("edited", 40), ("typed", 10), ("accepted", 50)],), ([("typed", 7)],),
                ([("edited", 9), ("accepted", 3)],)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=own_share_picture,
        mistakes=[
            Mistake("model", wrong=_OS_MODEL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the words of the "
                       "suggestions that the person accepted. Whose words are those?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de woorden van de "
                       "voorstellen die de schrijver overnam. Wie schreef de woorden van een overgenomen voorstel?"),
            Mistake("suggestions", wrong=_OS_SUGGESTIONS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts every piece that "
                       "began as a suggestion, accepted or edited. Which pieces did the person type?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt elk stuk dat begon als "
                       "voorstel, overgenomen of aangepast. Welke stukken typte de schrijver zelf?"),
            Mistake("edited", wrong=_OS_EDITED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function only counts the edited "
                       "suggestions. Which `source` do the words have that the person typed?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt alleen de aangepaste "
                       "voorstellen. Welke `source` hebben de woorden die de schrijver zelf typte?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that the person typed a piece.",
                      "nl": "Vervang de `...` door de test dat de schrijver een stuk zelf typte."},
            "arguments": _args_text("pieces", {"en": "a list of pieces", "nl": "een lijst met stukken"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function add the `words` "
                            "of each typed piece to `own`, and only those?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je functie de `words` van elk "
                            "getypt stuk op bij `own`, en alleen van de getypte stukken?"},
            "almost": {"en": "Right for the cases the check shows first, in which the person edited no suggestion. "
                             "But `{call}` gives `{got}`, and it should give `{want}`. An edited suggestion began as "
                             "the model's words: does your test count it as typed?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de schrijver geen "
                             "voorstel aanpaste. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Een "
                             "aangepast voorstel begon als woorden van het model: telt je test dat stuk als getypt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which of the three texts did the person type "
                              "the most of?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: van welke van de drie teksten typte de "
                              "schrijver het meeste zelf?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["ask_first", "own_share", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("ask_first", _AF_START, "empty", None),
    ("ask_first", "", "empty", None),
    ("ask_first", _AF, "correct", None),
    ("ask_first", _af("not undo or euros > limit"), "correct", None),
    ("ask_first", _af("limit < euros or undo == False"), "correct", None),
    ("ask_first", _af("not (euros <= limit and undo)"), "correct", None),
    ("ask_first", _AF_FLIPPED, "wrong", "flipped"),
    ("ask_first", _af("undo or euros < limit"), "wrong", "flipped"),
    ("ask_first", _AF_BOTH, "wrong", "both"),
    ("ask_first", _af("not undo and euros > limit"), "wrong", "both"),
    ("ask_first", _AF_UNDO, "wrong", "undo"),
    ("ask_first", _af("undo or euros > limit"), "wrong", "undo"),
    ("ask_first", _AF_ONLY_UNDO, "wrong", "only-undo"),
    ("ask_first", _af("undo == False"), "wrong", "only-undo"),
    ("ask_first", _AF_PRICE, "almost", None),
    ("ask_first", _AF_AT, "almost", None),
    ("ask_first", _af("euros > 0"), "wrong", None),
    ("ask_first", _af("euros > limit or not undo)"), "error", None),
    ("ask_first", _AF.replace("def ask_first(steps, limit):", "def ask_first(steps):"), "error", "arguments"),
    ("ask_first", _AF.replace("    return asks\n", "    if len(asks) == -1:\n        return asks\n"), "wrong",
     "unreached"),
    ("ask_first", _AF.replace("    return asks", "    answer = asks"), "wrong", "no-return"),
    ("ask_first", _AF.replace("    return asks", "    print(asks)"), "wrong", "prints"),
    ("ask_first", _AF.replace("    return asks", "    more = ...\n    return asks"), "wrong", "dots-left"),
    ("ask_first", "x = 1\n", "wrong", "no-function"),
    ("own_share", _OS_START, "empty", None),
    ("own_share", "", "empty", None),
    ("own_share", _OS, "correct", None),
    ("own_share", _os('"typed" == source'), "correct", None),
    ("own_share", _os('source in ["typed"]'), "correct", None),
    ("own_share", _os('source != "accepted" and source != "edited"'), "correct", None),
    ("own_share", _OS_MODEL, "wrong", "model"),
    ("own_share", _os('"accepted" == source'), "wrong", "model"),
    ("own_share", _OS_SUGGESTIONS, "wrong", "suggestions"),
    ("own_share", _os('source == "accepted" or source == "edited"'), "wrong", "suggestions"),
    ("own_share", _OS_EDITED, "wrong", "edited"),
    ("own_share", _os('"edited" == source'), "wrong", "edited"),
    ("own_share", _OS_NOT_ACCEPTED, "almost", None),
    ("own_share", _os('source == "typed" or source == "edited"'), "almost", None),
    ("own_share", _os("words > 10"), "wrong", None),
    ("own_share", _os('source == "typed")'), "error", None),
    ("own_share", _OS.replace("def own_share(pieces):", "def own_share():"), "error", "arguments"),
    ("own_share", _OS.replace("    return own / total\n", "    if own == -1:\n        return own / total\n"), "wrong",
     "unreached"),
    ("own_share", _OS.replace("    return own / total", "    share = own / total"), "wrong", "no-return"),
    ("own_share", _OS.replace("    return own / total", "    print(own / total)"), "wrong", "prints"),
    ("own_share", _OS.replace("    return own / total", "    more = ...\n    return own / total"), "wrong",
     "dots-left"),
    ("own_share", "x = 1\n", "wrong", "no-function"),
]
