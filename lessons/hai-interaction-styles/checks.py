# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-interaction-styles: asking_price gives the price that a made-up selling agent asks in a
week, one step lower each week but never below the floor that its user set, and found gives the share of the commands
of a made-up voice assistant that a household discovered by talking to it.

Sources, read for this lesson:
- B. Shneiderman, "Direct Manipulation: A Step Beyond Programming Languages", Computer (IEEE), August 1983, from page
  57, read in a copy on cl.cam.ac.uk: "The central ideas seemed to be visibility of the object of interest; rapid,
  reversible, incremental actions;" and "replacement of complex command language syntax by direct manipulation of the
  object of interest"; on page 64 the ideas: "Continuous representation of the object of interest.", "Physical actions
  (movement and selection by mouse, joystick, touch screen, etc.)" "or labeled button presses instead of complex
  syntax" and "Rapid, incremental, reversible operations whose impact on the object of interest is immediately
  visible."; "Users gain confidence and mastery because they initiate an action, feel in control, and can predict
  system responses."; display editors against line editors: "the overall performance time of display editors is only
  half that of line-oriented editors"; the Xerox Star: "Users can drag a document icon and
  drop it into a printer icon to generate a hardcopy printout."; "Since Visicalc simulates an accountant's worksheet, it
  is easy for novices to comprehend."
- B. Shneiderman and P. Maes, the debate on direct manipulation and interface agents, interactions (ACM), november +
  december 1997, pages 42 to 56 read in the copy on cs.umd.edu (Shn-Maes-v4n6-1997.pdf), no DOI printed: held at "IUI
  97 (Intelligent User Interfaces conference - January 6–9, 1997)" and "again at CHI 97 in Atlanta (March 22–27,
  1997)"; the introduction on page 42: Maes "believes direct manipulation will have to give way to some form of
  delegation—namely software agents." and "Direct manipulation affords the user control and predictability in their
  interfaces."; Shneiderman: "Our goal is to create environments where users comprehend the display, where they feel in control", "I believe that this
  strategy reduces errors and encourages exploration.", "I am concerned about the anthropomorphic representation: it
  misleads the designers, it deceives the users;", "it reduces user control, and undermines users'
  responsibility—which I think is central.", "users want to have the feeling they did the job—not some magical
  agent.", "I would concede half a point and say that we now see two levels" and "the user interface level, which
  users want to be predictable and controllable, as Pattie has stated"; Maes: "a software agent is personalized.", "A
  software agent knows the individual user's habits, preferences, and interests.", "They keep running, and they
  can run autonomously while the user goes about and does other things.", "agent software can act on your behalf
  while you are doing other things", "whenever workload or information load gets too high, there is a point
  where a person has to delegate.", "Kasbah is another set of agents that buy and sell on behalf of users.", "It's
  basically a marketplace where you can create an agent who will buy or sell a second hand book or a second hand music
  CD for you.", in the example the user tells the agent to ask 12 dollars at first, to go as low as 9, "You have two
  months to sell this CD." and "You should be really tough and only change the price all the way at the end, near when
  the 2 months are over.", "That agent will represent you in that marketplace, negotiating on your behalf with other
  people or other agents who may be interested in buying that CD from you.", "We have already done tests with 200
  people.", "users must be able to turn over control of tasks to agents but users must never feel out of control",
  "They are actually complementary metaphors." and "typically you also need a very good application interface because
  an agent is not a substitute for an interface" and "the true challenge lies is in designing the right
  user-agent interface". The text does not say how the agent lowers its price; the steady
  agent of Exercise 1 is the course's own.
- D. A. Norman, "Natural User Interfaces Are Not Natural", interactions 17 (3), 2010, read in the author's version on
  jnd.org: "Most gestures are neither natural nor easy to learn or remember.", "The important design rule of a GUI is
  visibility", "a pure gestural system makes it difficult to discover the set of possibilities", "Because gestures are
  ephemeral, they do not leave behind any record of their path", "Even the simple headshake is puzzling when cultures
  intermix.", "means of providing feedback, explicit hints as to possible actions, and guides" and "Are natural user
  interfaces natural? No. But they will be useful."
- E. Luger and A. Sellen, "'Like Having a Really bad PA': The Gulf between User Expectation and Experience of
  Conversational Agents", Proceedings of CHI 2016, only the abstract read, on microsoft.com: "This paper reports the
  findings of interviews with 14 users of CAs" and "We find user expectations dramatically out of step with the
  operation of the systems, particularly in terms of known machine intelligence, system capability and goals."

The items and prices, the voice assistant with its 12 commands, the households and what they said, and the photo app
are made up by the course; the numbers of the studies are theirs. The quick checks lean on hai-mental-models (the gulf
of execution, and the system image). The learner's text in the pictures goes through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-interaction-styles"
LANGS = ("en", "nl")

# ======== the course's own functions and the made-up data ================================================================

def asking_price(start, step, floor, week):
    """The price that the made-up selling agent asks in a week: one step lower each week from the start price, but
    never below the floor that its user set."""
    return max(floor, start - step * week)


def found(tries, commands):
    """The share of the commands of a voice assistant that a household discovered: each command said at least once,
    out of all the commands."""
    used = []
    for said in tries:
        if said in commands and said not in used:
            used.append(said)
    return len(used) / len(commands)


# Three made-up things that a made-up selling agent sells for its user: the start price, the step down each week and
# the floor, in euros. The agent works for 8 weeks, about two months.
ITEMS = {"cd": (12, 0.5, 9), "book": (20, 2, 13), "lamp": (35, 4, 24)}
WEEKS = 8

# The 12 commands of a made-up voice assistant, and what three made-up households said to it in their first week.
COMMANDS = ["timer", "weather", "alarm", "news", "music", "lights", "volume", "shopping list", "reminder", "calendar",
            "translate", "route"]
HOUSEHOLDS = {
    "a": ["what can you do", "timer", "play some jazz", "music", "timer", "weather", "timer", "turn it down", "music",
          "weather"],
    "b": ["hello", "set an alarm", "alarm", "news", "alarm", "alarm", "lights off", "lights", "alarm", "news",
          "timer"],
    "c": ["timer", "timer", "timer", "weather", "what else can you do", "help", "timer", "timer"],
}

# The numbers of the studies.
STUDY = {"interviewed": 14, "kasbah_tests": 200, "ask": 12, "lowest": 9, "months": 2, "debate": 1997, "paper": 1983,
         "half": 0.5}

# The worked example: the tough agent of the example in the debate, which keeps the start price until the last week.
TOUGH = (12, 9, 8)


def numbers() -> dict:
    """The numbers the text uses."""
    start, floor, weeks = TOUGH
    return {
        "prices": {k: [asking_price(*v, w) for w in range(WEEKS + 1)] for k, v in ITEMS.items()},
        "floor_week": {k: next(w for w in range(WEEKS + 1) if asking_price(*v, w) == v[2]) for k, v in ITEMS.items()},
        "no_floor": {k: v[0] - v[1] * WEEKS for k, v in ITEMS.items()},
        "found": {k: round(found(t, COMMANDS), 4) for k, t in HOUSEHOLDS.items()},
        "distinct": {k: round(found(t, COMMANDS) * len(COMMANDS)) for k, t in HOUSEHOLDS.items()},
        "understood": {k: sum(1 for s in t if s in COMMANDS) for k, t in HOUSEHOLDS.items()},
        "tries": {k: len(t) for k, t in HOUSEHOLDS.items()},
        "tough": [start if w < weeks - 1 else floor for w in range(weeks + 1)],
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:560px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "title": "Three styles of interaction",
        "caption": "made-up examples",
        "styles": {"point": "pointing: direct manipulation", "talk": "talking: natural interaction",
                   "delegate": "delegating: an interface agent"},
        "what": {"point": "you act on what you see", "talk": "you say what you want",
                 "delegate": "you set the goal and the limits"},
        "catch": {"point": "small steps, visible at once, with undo", "talk": "easy to start, the options stay hidden",
                  "delegate": "it acts while you do other things"},
        "said": "set a timer",
        "reply": "timer for 10 min",
        "agent": "agent",
        "price": "€12 … €9",
        "alt": "Three rows in ink, with made-up examples. Pointing, direct manipulation: a slider with its handle under a "
               "pointer, you act on what you see, in small steps that are visible at once and can be undone. Talking, "
               "natural interaction: a bubble saying set a timer and an answer, timer for 10 min, easy to start while "
               "the options stay hidden. Delegating, an interface agent: a box for the agent with lines to three "
               "things it sells, from 12 to 9 euros, you set the goal and the limits and it acts while you do other "
               "things.",
    },
    "nl": {
        "title": "Drie stijlen van interactie",
        "caption": "verzonnen voorbeelden",
        "styles": {"point": "aanwijzen: directe manipulatie", "talk": "praten: natuurlijke interactie",
                   "delegate": "uitbesteden: een interface-agent"},
        "what": {"point": "je werkt op wat je ziet", "talk": "je zegt wat je wilt",
                 "delegate": "je kiest het doel en de grenzen"},
        "catch": {"point": "kleine stappen, meteen zichtbaar, terug te draaien", "talk": "makkelijk om te beginnen, de opties "
                  "blijven verborgen", "delegate": "de agent werkt terwijl jij iets anders doet"},
        "said": "zet een timer",
        "reply": "timer van 10 min",
        "agent": "agent",
        "price": "€12 … €9",
        "alt": "Drie rijen in inkt, met verzonnen voorbeelden. Aanwijzen, directe manipulatie: een schuif met het handvat "
               "onder een aanwijzer, je werkt op wat je ziet, in kleine stappen die meteen zichtbaar zijn en ongedaan "
               "kunnen worden gemaakt. Praten, natuurlijke interactie: een ballon met zet een timer en een antwoord, "
               "timer van 10 min, makkelijk om te beginnen terwijl de opties verborgen blijven. Uitbesteden, een "
               "interface-agent: een vak voor de agent met lijnen naar drie dingen die de agent verkoopt, van 12 naar "
               "9 euro, jij kiest het doel en de grenzen en de agent werkt terwijl jij iets anders doet.",
    },
}


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


def _polygon(points: list, fill: str, stroke: str = "none") -> str:
    xy = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{xy}" style="fill:{fill};stroke:{stroke};stroke-width:1"/>'


def idea_picture(lang: str) -> str:
    """In ink, with made-up examples: the three styles of interaction, each with a small drawing."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3, inset, page = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-inset)", "var(--ea-page)"
    parts = [_t(8, 14, w["title"], 8.5, 700, ink), _t(8, 25, w["caption"], 6.5, 600, ink2)]
    for k, key in enumerate(("point", "talk", "delegate")):
        y = 36 + 52 * k
        parts += [_t(128, y + 12, w["styles"][key], 7.2, 700, ink), _t(128, y + 25, w["what"][key], 6.5, 600, ink2),
                  _t(128, y + 36, w["catch"][key], 6.5, 600, ink2)]
        if key == "point":
            # a slider: its track, the part up to the handle, the handle, and a pointer on it
            parts += [_line(14, y + 24, 112, y + 24, ink3, 1.4), _line(14, y + 24, 62, y + 24, ink, 3),
                      _rect(58, y + 15, 9, 18, page, ink, rx=2),
                      _polygon([(64, y + 27), (64, y + 40), (67.5, y + 36.5), (70.5, y + 42), (72.5, y + 41),
                                (69.5, y + 35.5), (74, y + 35)], ink, page)]
        elif key == "talk":
            parts += [_rect(10, y + 6, 62, 15, inset, ink, rx=5), _t(41, y + 16.2, w["said"], 6.3, 600, ink, "middle"),
                      _rect(40, y + 26, 74, 15, page, ink2, rx=5),
                      _t(77, y + 36.2, w["reply"], 6.3, 600, ink2, "middle")]
        else:
            parts += [_rect(10, y + 14, 34, 18, inset, ink, rx=3), _t(27, y + 26, w["agent"], 6.5, 700, ink, "middle")]
            for j, yy in enumerate((y + 6, y + 18, y + 30)):
                parts += [_line(44, y + 23, 70, yy + 5, ink2, 1.0), _rect(70, yy, 44, 10, page, ink2, rx=2)]
            parts.append(_t(92, y + 26, w["price"], 6, 700, ink, "middle"))
    return _svg(36 + 52 * 3 - 6, w["alt"], parts)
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


# ======== the pictures of the learner's own asking_price and found ======================================================

YOURS_TEXT = {
    "en": {
        "asking_price": {
            "title": "Your asking_price() for three made-up things",
            "intro": "A made-up selling agent sells three things for its user, for 8 weeks. Each row shows the price "
                     "that your `asking_price` gives in each week, and the floor that the user set as a thin line.",
            "none": "As soon as your `asking_price` gives one number for each week, the prices appear here.",
            "right": "Right: the CD reaches its floor of €9 in week 6, the book its €13 in week 4, and the lamp its €24 "
                     "in week 3, and after that the agent holds. The user set the start, the step and the floor once, "
                     "and the agent did the rest. What would the user want to see, to keep feeling in control?",
            "below": "In some weeks, your agent asks less than the floor, the thin line, which the user set as the "
                     "lowest price. Which of the two should the agent ask then: its lowered price or the floor?",
            "odd": "Your `asking_price` gives prices above the start price or below 0. Does your agent go down one "
                   "`step` a week, from `start`?",
            "off": "Your prices differ from the dashed line of the course. Does your agent start at `start` in week 0, "
                   "and go down one `step` each week, until the floor?",
            "elsewhere": "For these three things, your `asking_price` gives the same as the course. The check tries "
                         "other prices and weeks too: what does the check say there?",
        },
        "found": {
            "title": "Your found() for three made-up households",
            "intro": "What three made-up households said to a made-up voice assistant in their first week: a filled "
                     "dot for each try that the assistant understood, an open one for each try it did not. Below, "
                     "the 12 commands of the assistant: your `found` fills that share of them.",
            "none": "As soon as your `found` gives one number for each household, the commands fill here.",
            "right": "Right: household a found 3 of the 12 commands, b 4 and c 2, although each tried 8 to 11 times. "
                     "Nothing on a voice assistant shows the other commands. What could the assistant do to show "
                     "them?",
            "odd": "Your `found` gives shares below 0 or above 1, or shares that do not match a whole number of the "
                   "12 commands. What do you count, and what do you divide by?",
            "off": "Your squares differ from the dashed mark of the course. Does your `found` count each command once, "
                   "however often a household says it?",
            "elsewhere": "For these three households, your `found` gives the same as the course. The check tries other "
                         "tries and commands too: what does the check say there?",
        },
        "items": {"cd": "CD", "book": "book", "lamp": "lamp"},
        "item": "{name}: from €{start}, €{down} down a week",
        "floor": "floor €{floor}",
        "last": "week 8: €{v}",
        "week": "week",
        "household": "household {name}: {n} tries",
        "count": "{k} of 12 commands · {v}",
        "yours": {"asking_price": "your asking_price()", "found": "your found()"},
        "course": "course",
        "alt_asking_price": "your asking_price gives: {rows}",
        "alt_found": "your found gives: {rows}",
    },
    "nl": {
        "asking_price": {
            "title": "Je asking_price() voor drie verzonnen spullen",
            "intro": "Een verzonnen verkoopagent verkoopt drie spullen voor de gebruiker, 8 weken lang. Elke rij toont de "
                     "prijs die je `asking_price` in elke week geeft, en als dunne lijn de bodem die de gebruiker koos.",
            "none": "Zodra je `asking_price` voor elke week één getal geeft, verschijnen de prijzen hier.",
            "right": "Goed: de cd bereikt de bodem van €9 in week 6, het boek de €13 in week 4, en de lamp de €24 in "
                     "week 3, en daarna houdt de agent de prijs vast. De gebruiker koos één keer de start, de stap en de "
                     "bodem, en de agent deed de rest. Wat zou de gebruiker willen zien om de controle te houden?",
            "below": "In sommige weken vraagt je agent minder dan de bodem: de dunne lijn, de laagste prijs die de "
                     "gebruiker koos. Welke van de twee moet de agent dan vragen: de verlaagde prijs of de bodem?",
            "odd": "Je `asking_price` geeft prijzen boven de startprijs of onder 0. Gaat je agent elke week één `step` "
                   "omlaag, vanaf `start`?",
            "off": "Je prijzen wijken af van de gestippelde lijn van de course. Begint je agent in week 0 bij `start`, en "
                   "gaat de agent elke week één `step` omlaag, tot de bodem?",
            "elsewhere": "Voor deze drie spullen geeft je `asking_price` hetzelfde als de course. De check probeert ook "
                         "andere prijzen en weken: wat zegt de check daar?",
        },
        "found": {
            "title": "Je found() voor drie verzonnen huishoudens",
            "intro": "Wat drie verzonnen huishoudens in de eerste week tegen een verzonnen spraakassistent zeiden: een "
                     "gevulde stip voor elke poging die de assistent begreep, een open stip voor elke poging die de "
                     "assistent niet begreep. Daaronder de 12 commando's van de assistent: je `found` vult zo'n "
                     "deel ervan.",
            "none": "Zodra je `found` voor elk huishouden één getal geeft, vullen de commando's zich hier.",
            "right": "Goed: huishouden a vond 3 van de 12 commando's, b 4 en c 2, terwijl elk huishouden het 8 tot 11 "
                     "keer probeerde. Niets op een spraakassistent laat de andere commando's zien. Wat zou de assistent "
                     "kunnen doen om de andere commando's te laten zien?",
            "odd": "Je `found` geeft delen onder 0 of boven 1, of delen die geen heel aantal van de 12 commando's zijn. "
                   "Wat tel je, en waardoor deel je?",
            "off": "Je vierkantjes wijken af van het gestippelde streepje van de course. Telt je `found` elk commando "
                   "één keer, hoe vaak een huishouden het commando ook zegt?",
            "elsewhere": "Voor deze drie huishoudens geeft je `found` hetzelfde als de course. De check probeert ook "
                         "andere pogingen en commando's: wat zegt de check daar?",
        },
        "items": {"cd": "cd", "book": "boek", "lamp": "lamp"},
        "item": "{name}: vanaf €{start}, €{down} omlaag per week",
        "floor": "bodem €{floor}",
        "last": "week 8: €{v}",
        "week": "week",
        "household": "huishouden {name}: {n} pogingen",
        "count": "{k} van de 12 commando's · {v}",
        "yours": {"asking_price": "je asking_price()", "found": "je found()"},
        "course": "course",
        "alt_asking_price": "je asking_price geeft: {rows}",
        "alt_found": "je found geeft: {rows}",
    },
}


def _number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))


def _differs(a: float, b: float) -> bool:
    return abs(a - b) > 1e-6 * max(1.0, abs(b))


def _whole(v: float) -> bool:
    return abs(v - round(v)) < 1e-6


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _money(v: float, lang: str) -> str:
    """A price in euros as the picture writes it: 12, or 11.50 with two decimals, with a decimal comma in Dutch."""
    if abs(v) >= 1e4 or _whole(v):
        return _short(v, lang)
    text_ = f"{v:.2f}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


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


_WX0, _WSTEP = 40.0, 30.0   # where week 0 lies in the picture of Exercise 1, and the width of one week
_ROW = 60                    # the height of one row of that picture


def _week_x(w: float) -> float:
    return _WX0 + _WSTEP * w


def asking_price_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["asking_price"]
    fn = _fn(seen)
    args = {(key, week): (*v, week) for key, v in ITEMS.items() for week in range(WEEKS + 1)}
    got = _STOPPED if fn is None else _call(_values(fn, args))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {k: asking_price(*a) for k, a in args.items()}
    off = any(_differs(got[k], want[k]) for k in args)
    odd = any(v > ITEMS[k[0]][0] + 1e-9 or v < -1e-9 for k, v in got.items())
    below = any(v < ITEMS[k[0]][2] - 1e-9 for k, v in got.items())
    pred, loss, ink, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(322, 10, words_["yours"]["asking_price"], 6.3, 700, loss if off else pred, "end")]
    rows = []
    for r, (key, (start, step, floor)) in enumerate(ITEMS.items()):
        top = 18 + _ROW * r
        base, height = top + 50, 36.0
        low, high = floor - 0.5 * (start - floor), start + 0.25 * (start - floor)

        def y_of(v, low=low, high=high, base=base, height=height):
            return base - height * (_clamp(v, low, high) - low) / max(high - low, 1e-9)

        bad = any(_differs(got[(key, wk)], want[(key, wk)]) for wk in range(WEEKS + 1))
        tone = loss if bad else pred
        name = words_["items"][key]
        parts.append(_t(8, top + 8, words_["item"].format(name=name, start=_money(start, lang), down=_money(step, lang)),
                        6.5, 700, ink2))
        parts += [_line(_week_x(0), y_of(floor), _week_x(WEEKS), y_of(floor), ink3, 0.8),
                  _t(_week_x(WEEKS) + 4, y_of(floor) + 2.2, words_["floor"].format(floor=_money(floor, lang)), 6, 600, ink2)]
        if bad:
            for wk in range(WEEKS):
                parts.append(_line(_week_x(wk), y_of(want[(key, wk)]), _week_x(wk + 1), y_of(want[(key, wk + 1)]),
                                   ink, 1.1, "2 1.5"))
            parts.append(_t(_week_x(0) - 4, y_of(start) + 2.2, words_["course"], 6, 600, ink2, "end"))
        for wk in range(WEEKS):
            parts.append(_line(_week_x(wk), y_of(got[(key, wk)]), _week_x(wk + 1), y_of(got[(key, wk + 1)]), tone, 1.2))
        for wk in range(WEEKS + 1):
            v = got[(key, wk)]
            wrong = _differs(v, want[(key, wk)])
            parts.append(f'<circle cx="{_week_x(wk):.1f}" cy="{y_of(v):.1f}" r="2.4" '
                         f'style="fill:{loss if wrong else pred};stroke:none"/>')
        last = _money(got[(key, WEEKS)], lang)
        parts.append(_t(322, top + 8, words_["last"].format(v=last), 6.5, 700, tone, "end"))
        rows.append(f"{name} {last}")
    axis = 18 + _ROW * len(ITEMS) - 2
    parts.append(_line(_week_x(0), axis, _week_x(WEEKS), axis, ink3, 0.6))
    for wk in range(WEEKS + 1):
        parts.append(_t(_week_x(wk), axis + 9, str(wk), 6.3, 600, ink2, "middle"))
    parts.append(_t(_week_x(0) - 6, axis + 9, words_["week"], 6.3, 600, ink2, "end"))
    alt = words_["alt_asking_price"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["below"], _LOSS_UI) if below else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, asking_price) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(axis + 14, alt, parts) + note, alt=w["title"])


_SQ, _SQ_STEP = 8.5, 11.0   # the squares of the picture of Exercise 2: size and step


def found_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["found"]
    fn = _fn(seen)
    args = {key: (tries, COMMANDS) for key, tries in HOUSEHOLDS.items()}
    got = _STOPPED if fn is None else _call(_values(fn, args))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {key: found(*a) for key, a in args.items()}
    n = len(COMMANDS)
    off = any(_differs(got[key], want[key]) for key in args)
    odd = any(v < -1e-9 or v > 1 + 1e-9 or not _whole(v * n) for v in got.values())
    pred, loss, ink2, ink3, page = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-page)"
    parts = [_t(322, 10, words_["yours"]["found"], 6.3, 700, loss if off else pred, "end")]
    y, rows = 22.0, []
    for key, tries in HOUSEHOLDS.items():
        v = got[key]
        bad = _differs(v, want[key])
        tone = loss if bad else pred
        parts.append(_t(8, y, words_["household"].format(name=key, n=len(tries)), 6.5, 700, ink2))
        for j, said in enumerate(tries):
            x = 8 + j * 10
            parts.append(f'<circle cx="{x + 3.5:.1f}" cy="{y + 8.5:.1f}" r="3.2" '
                         f'style="fill:{ink2 if said in COMMANDS else page};stroke:{ink2};stroke-width:1"/>')
        top = y + 18
        filled = _clamp(v * n, 0, n)
        for j in range(n):
            x = 8 + j * _SQ_STEP
            parts.append(_rect(x + 0.5, top + 0.5, _SQ - 1, _SQ - 1, page, ink3, rx=1))
            share_ = _clamp(filled - j, 0, 1)
            if share_ > 1e-9:
                parts.append(_rect(x, top, _SQ * share_, _SQ, tone, rx=1))
        k_text = _short(v * n, lang)
        parts.append(_t(8 + n * _SQ_STEP + 6, top + 7, words_["count"].format(k=k_text, v=_short(v, lang)), 6.5, 700,
                        tone))
        if bad:
            k = round(want[key] * n)
            edge = 8 + k * _SQ_STEP - 1.2 if k > 0 else 8 - 1.2
            parts.append(_line(edge, top - 4, edge, top + _SQ + 4, "var(--ea-ink)", 1.4, "2 1.5"))
            parts.append(_t(edge, top + _SQ + 10, words_["course"], 6, 600, ink2, "middle"))
        rows.append(f"{key} {_short(v, lang)}")
        y = top + (33 if off else 26)
    alt = words_["alt_found"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, found) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y - 8, alt, parts) + note, alt=w["title"])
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


# exercise 1: asking_price, the price of the made-up selling agent in a week
def _ad(fill: str) -> str:
    return f"def asking_price(start, step, floor, week):\n    price = {fill}\n    return price\n"


_A_START = _ad("...")
_A = _ad("max(floor, start - step * week)")
_A_MIN = _ad("min(floor, start - step * week)")
_A_UP = _ad("max(floor, start + step * week)")
_A_ONCE = _ad("max(floor, start - step)")
_A_NO_FLOOR = _ad("start - step * week")
_A_NINE = _ad("max(9, start - step * week)")


# exercise 2: found, the share of the commands that a household discovered
def _fd(fill: str) -> str:
    return (f"def found(tries, commands):\n    used = []\n    for said in tries:\n        if {fill}:\n"
            "            used.append(said)\n    return len(used) / len(commands)\n")


_F_START = _fd("...")
_F = _fd("said in commands and said not in used")
_F_FAILED = _fd("said not in commands")
_F_EVERY = _fd("said not in used")
_F_NEVER = _fd("said in used")
_F_REPEAT = _fd("said in commands")

# In every visible case of asking_price, the price stays above the floor, so that leaving out the floor, or a floor of
# 9, gives the same; the hidden cases reach the floor, with floors other than 9. In every visible case of found, no
# household says a command twice, so that counting every understood try gives the same; the hidden cases repeat.
_A_VISIBLE = [(12, 0.5, 9, 2), (12, 0.5, 9, 4), (20, 2, 13, 3)]
_SHORT = ["timer", "weather", "alarm", "news"]
_F_VISIBLE = [(["timer", "play jazz", "weather"], _SHORT), (["news", "radio", "alarm", "lights", "timer"], _SHORT),
              (["what can you do", "help"], _SHORT)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "asking_price": FunctionBox(
        name="asking_price",
        function="asking_price",
        start=_A_START,
        solution=_A,
        visible=_A_VISIBLE,
        hidden=[(*ITEMS["cd"], WEEKS), (*ITEMS["book"], WEEKS), (*ITEMS["lamp"], WEEKS), (12, 0.5, 9, 6),
                (35, 4, 24, 2), (35, 4, 24, 0), (10, 1, 10, 3), (20, 2, 13, 5)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=asking_price_picture,
        mistakes=[
            Mistake("min", wrong=_A_MIN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your agent asks the floor, or less, from "
                       "the very first week. In week 0, what should the agent ask?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je agent vraagt vanaf de allereerste week de "
                       "bodem, of minder. Wat moet de agent in week 0 vragen?"),
            Mistake("up", wrong=_A_UP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your agent raises its price each week. "
                       "Which way should a selling agent move its price, to find a buyer?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je agent verhoogt de prijs elke week. Welke "
                       "kant moet een verkoopagent de prijs op bewegen om een koper te vinden?"),
            Mistake("once", wrong=_A_ONCE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your agent goes down one step and stays "
                       "there, whatever the week. How many steps lower is the price in `week` 4?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je agent gaat één stap omlaag en blijft "
                       "daar, welke week het ook is. Hoeveel stappen lager is de prijs in `week` 4?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the price that the agent asks.",
                      "nl": "Vervang de `...` door de prijs die de agent vraagt."},
            "arguments": _args_text("start, step, floor, week", {"en": "a start price, a step, a floor and a week",
                                                                 "nl": "een startprijs, een stap, een bodem en een week"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your agent start at `start`, go "
                            "down one `step` each `week`, and never ask less than `floor`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Begint je agent bij `start`, gaat de "
                            "agent elke `week` één `step` omlaag, en vraagt de agent nooit minder dan `floor`?"},
            "almost": {"en": "Right for the cases the check shows first, in which the price never reaches the floor. "
                             "But `{call}` gives `{got}`, and it should give `{want}`. The user set a lowest price: "
                             "does your agent keep to that floor, whatever it is?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de prijs nooit de bodem "
                             "bereikt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. De gebruiker koos een "
                             "laagste prijs: houdt je agent zich aan de bodem, welke bodem het ook is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which week does each thing reach its floor?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welke week bereikt elk ding de bodem?"},
        },
    ),
    "found": FunctionBox(
        name="found",
        function="found",
        start=_F_START,
        solution=_F,
        visible=_F_VISIBLE,
        hidden=[(HOUSEHOLDS["a"], COMMANDS), (HOUSEHOLDS["b"], COMMANDS), (HOUSEHOLDS["c"], COMMANDS),
                (["timer", "timer", "weather"], _SHORT), (["alarm", "alarm", "alarm", "alarm", "alarm"], ["alarm"]),
                ([], ["timer", "news"]), (["news", "weather", "timer", "alarm"], _SHORT),
                (["help", "help", "news"], _SHORT)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=found_picture,
        mistakes=[
            Mistake("failed", wrong=_F_FAILED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the tries that the "
                       "assistant did not understand. Which tries show that the household found a command?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de pogingen die de assistent "
                       "niet begreep. Welke pogingen laten zien dat het huishouden een commando vond?"),
            Mistake("every", wrong=_F_EVERY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts every new try, even "
                       "the ones that the assistant did not understand. Is each thing a household says a command?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt elke nieuwe poging, ook de "
                       "pogingen die de assistent niet begreep. Is alles wat een huishouden zegt een commando?"),
            Mistake("never", wrong=_F_NEVER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function only counts what is already "
                       "in `used`, and `used` starts empty. Which tries should go into `used`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt alleen wat al in `used` "
                       "staat, en `used` begint leeg. Welke pogingen moeten in `used` komen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that a try is a command that the household had not found "
                            "yet.",
                      "nl": "Vervang de `...` door de test dat een poging een commando is dat het huishouden nog niet "
                            "had gevonden."},
            "arguments": _args_text("tries, commands", {"en": "a list of tries and a list of commands",
                                                        "nl": "een lijst met pogingen en een lijst met commando's"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function add each command "
                            "that the household said to `used`, once?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Zet je functie elk commando dat het "
                            "huishouden zei één keer in `used`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no household says a command twice. "
                             "But `{call}` gives `{got}`, and it should give `{want}`. A household that says timer "
                             "three times has found one command: does your test count it once?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen huishouden een "
                             "commando twee keer zegt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Een "
                             "huishouden dat drie keer timer zegt heeft één commando gevonden: telt je test dat "
                             "commando één keer?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the 12 commands did the households "
                              "find together?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de 12 commando's vonden de "
                              "huishoudens samen?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["asking_price", "found", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("asking_price", _A_START, "empty", None),
    ("asking_price", "", "empty", None),
    ("asking_price", _A, "correct", None),
    ("asking_price", _ad("max(start - step * week, floor)"), "correct", None),
    ("asking_price", _ad("max(floor, start - week * step)"), "correct", None),
    ("asking_price", _ad("start - step * week if start - step * week > floor else floor"), "correct", None),
    ("asking_price", _A_MIN, "wrong", "min"),
    ("asking_price", _ad("min(start - step * week, floor)"), "wrong", "min"),
    ("asking_price", _A_UP, "wrong", "up"),
    ("asking_price", _ad("max(start + step * week, floor)"), "wrong", "up"),
    ("asking_price", _A_ONCE, "wrong", "once"),
    ("asking_price", _ad("max(start - step, floor)"), "wrong", "once"),
    ("asking_price", _A_NO_FLOOR, "almost", None),
    ("asking_price", _A_NINE, "almost", None),
    ("asking_price", _ad("max(floor, start - step * week) + 1"), "wrong", None),
    ("asking_price", _ad("max(floor, start - step * week))"), "error", None),
    ("asking_price", _A.replace("def asking_price(start, step, floor, week):", "def asking_price(start, step):"),
     "error", "arguments"),
    ("asking_price", _A.replace("    return price\n", "    if price == -1:\n        return price\n"), "wrong", "unreached"),
    ("asking_price", _A.replace("    return price", "    answer = price"), "wrong", "no-return"),
    ("asking_price", _A.replace("    return price", "    print(price)"), "wrong", "prints"),
    ("asking_price", _A.replace("    return price", "    more = ...\n    return price"), "wrong", "dots-left"),
    ("asking_price", "x = 1\n", "wrong", "no-function"),
    ("found", _F_START, "empty", None),
    ("found", "", "empty", None),
    ("found", _F, "correct", None),
    ("found", _fd("said not in used and said in commands"), "correct", None),
    ("found", _fd("not (said in used or said not in commands)"), "correct", None),
    ("found", _F_FAILED, "wrong", "failed"),
    ("found", _fd("not said in commands"), "wrong", "failed"),
    ("found", _F_EVERY, "wrong", "every"),
    ("found", _fd("not said in used"), "wrong", "every"),
    ("found", _F_NEVER, "wrong", "never"),
    ("found", _fd("said in used and said in commands"), "wrong", "never"),
    ("found", _F_REPEAT, "almost", None),
    ("found", _fd("said in tries"), "wrong", None),
    ("found", _fd("said in commands)"), "error", None),
    ("found", _F.replace("def found(tries, commands):", "def found(tries):"), "error", "arguments"),
    ("found", _F.replace("    return len(used)", "    if len(used) == -1:\n        return len(used)"), "wrong",
     "unreached"),
    ("found", _F.replace("    return len(used) / len(commands)", "    share = len(used) / len(commands)"), "wrong",
     "no-return"),
    ("found", _F.replace("    return len(used) / len(commands)", "    print(len(used) / len(commands))"), "wrong",
     "prints"),
    ("found", _F.replace("    return len(used)", "    more = ...\n    return len(used)"), "wrong", "dots-left"),
    ("found", "x = 1\n", "wrong", "no-function"),
]
