# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-conversation-design: run plays one conversation with a made-up ticket bot, which asks again
after a turn that it does not understand and hands over to a person after the second miss, or at once when the person
asks for one, and options gives the known stations that begin with the same three letters as what the person typed,
for a repair that offers a choice.

Sources, read for this lesson:
- Ashktorab, Jain, Liao and Weisz, "Resilient Chatbots: Repair Strategy Preferences for Conversational Breakdowns",
  CHI 2019, DOI 10.1145/3290605.3300484, read in the PDF on mohitjaindr.github.io: "We conducted a scenario-based study
  to compare repair strategies with Mechanical Turk workers (N=203)." (p. 1); eight strategies (pp. 3-4): Top response,
  Repeat, Confirmation, Options, Defer, Keyword highlight explanation, Keyword confirmation explanation and
  Out-of-vocabulary explanation; "It is a common strategy for a chatbot to transfer a request it is unable to solve to a
  human agent." (p. 4); "the Options repair was unarguably the most favored strategy, preferred in pairwise comparisons
  over all other strategies" (p. 7); "Defer was outranked by all other repairs when the repair was successful", and it
  "ranked second when the repair was unsuccessful" (p. 7); participants "desire a human agent to be involved, even if
  the human agent is unable to resolve it immediately" (p. 7).
- Dingemanse, Roberts, Baranova, Blythe, Drew, Floyd, Gisladottir, Kendrick, Levinson, Manrique, Rossi and Enfield,
  "Universal Principles in the Repair of Communication Problems", PLoS ONE 10(9): e0136100, 2015,
  DOI 10.1371/journal.pone.0136100, read in the abstract (doaj.org): "In a sample of 12 languages of 8 language families
  of varied typological profiles"; "this system is frequently used (on average about once per 1.4 minutes in any
  language)"; "Unrelated languages share the same three functionally distinct types of repair initiator for signalling
  problems and use them in the same kinds of contexts."; "People prefer to choose the type that is the most specific
  possible, a principle that minimizes cost both for the sender being asked to fix the problem and for the dyad as a
  social unit."
- Dingemanse, Torreira and Enfield, "Is 'Huh?' a Universal Word? Conversational Infrastructure and the Convergent
  Evolution of Linguistic Items", PLoS ONE 8(11): e78273, 2013, DOI 10.1371/journal.pone.0078273, read in the abstract
  (doaj.org): "We investigate it in naturally occurring conversations in ten languages and present evidence and
  arguments for two distinct claims: that Huh? is universal, and that it is a word."; "Huh? is a universal word not
  because it is innate but because it is shaped by selective pressures in an interactional environment that all
  languages share: that of other-initiated repair."
- Stivers, Enfield, Brown, Englert, Hayashi, Heinemann, Hoymann, Rossano, de Ruiter, Yoon and Levinson, "Universals and
  cultural variation in turn-taking in conversation", PNAS 106(26): 10587-10592, 2009, DOI 10.1073/pnas.0903616106,
  read in the abstract (forms.mpi.nl): "Using a worldwide sample of 10 languages"; "all of the languages tested provide
  clear evidence for a general avoidance of overlapping talk and a minimization of silence between conversational
  turns"; "differences across the languages in the average gap between turns, within a range of 250 ms from the
  cross-language mean". Ed Yong wrote about the study in National Geographic, 19 June 2009: "the most rapid-fire
  conversationalists were the Japanese, with just 7 milliseconds between turns", and with Danish speakers, "the
  average delay was just half a second".
- "Handling Action's No Match errors in Dialogflow: Three strikes and you're out", Google Developers on Medium, 30
  October 2018 ("Posted by Kyo Lee, Technical Writer"): "we'll allow our conversational interface to give users three
  chances"; strike 1: "Rephrase the question in a condensed form and ask again."; strike 2: "Clarify the original
  question with added details to help the user formulate the answer.", "Consider including examples of acceptable
  utterances."; strike 3: "Terminate the conversation.", "it's best to end the conversation after three attempts";
  the prompts change "instead of repeating the same prompt at each turn".
- Braggaar, Verhagen, Martijn and Liebrecht, "Conversational repair strategies to cope with errors and breakdowns in
  customer service chatbot conversations", Conversations workshop on chatbot research, Oslo, November 2023, read in the
  abstract on the portal of Tilburg University: "a corpus study of real-life conversations (N=100) with a customer
  service chatbot"; "a follow-up online experiment (N=150)"; three repair strategies, "repeat, options, defer"; "the
  repair strategy defer most positively impacted perceptions of trust and brand attitude, followed by the strategy
  options, and lastly repeat."

The ticket bot with its stations, the chats and typed words, the worked example and the bank of Exercise 3 are made up
by the course; the numbers of the studies are theirs. The quick checks lean on hai-genai-patterns (approval steps) and
py-while (when a loop stops). The learner's text in the pictures goes through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-conversation-design"
LANGS = ("en", "nl")

# ======== the course's own functions and the made-up data ================================================================

def run(turns, known):
    """One conversation with a made-up ticket bot that asks for a station: after each turn of the person, the state
    of the bot, "ask" while it still asks, "book" once it understood a station, and "person" when it hands over to a
    person, after the second turn that it did not understand, or at once when the person types "person"."""
    state = "ask"
    misses = 0
    replies = []
    i = 0
    while state == "ask" and i < len(turns):
        said = turns[i]
        if said in known:
            state = "book"
        else:
            misses = misses + 1
            if misses == 2 or said == "person":
                state = "person"
        replies.append(state)
        i = i + 1
    return replies


def options(said, known):
    """The stations in known that begin with the same three letters as what the person typed: the choice that the bot
    offers in its repair."""
    close = []
    for word in known:
        if word[:3] == said[:3]:
            close.append(word)
    return close


# The 12 stations that the made-up ticket bot knows.
STATIONS = ["amsterdam", "amersfoort", "almere", "almelo", "utrecht", "zwolle", "zaandam", "zaandijk", "deventer",
            "delft", "den haag", "den helder"]

# Six made-up chats with the bot: what the person typed, turn by turn.
CHATS = {
    "a": ["utrecht"],
    "b": ["amsterdm", "amsterdam"],
    "c": ["zwole", "zwol", "zwolle"],
    "d": ["person"],
    "e": ["den hag", "person"],
    "f": ["almre"],
}

# Six made-up words that the bot did not understand, for the repair of Exercise 2.
TYPED = ["amsterdm", "almre", "zaandm", "den hag", "utrekt", "maastricht"]

# The worked example: a bot without a fallback, and a person who keeps trying.
EXAMPLE_TURNS = ["amsterdm", "amstrdam", "amsterdan", "amsterdam"]
EXAMPLE_KNOWN = ["amsterdam", "utrecht", "zwolle"]

# The numbers of the studies.
STUDY = {"people": 203, "strategies": 8, "languages_repair": 12, "families": 8, "minutes": 1.4, "languages_huh": 10,
         "languages_turns": 10, "range_ms": 250, "japanese_ms": 7, "danish_s": 0.5, "strikes": 3,
         "real_chats": 100, "experiment": 150}


def _example_misses():
    misses = 0
    i = 0
    while EXAMPLE_TURNS[i] not in EXAMPLE_KNOWN:
        misses = misses + 1
        i = i + 1
    return misses, EXAMPLE_TURNS[i]


def numbers() -> dict:
    """The numbers the text uses."""
    ends = {k: run(v, STATIONS)[-1] for k, v in CHATS.items()}
    offered = {w: options(w, STATIONS) for w in TYPED}
    return {
        "replies": {k: run(v, STATIONS) for k, v in CHATS.items()},
        "ends": ends,
        "booked": sum(1 for v in ends.values() if v == "book"),
        "handed": sum(1 for v in ends.values() if v == "person"),
        "waiting": sum(1 for v in ends.values() if v == "ask"),
        "offered": offered,
        "confirm": sum(1 for v in offered.values() if len(v) == 1),
        "choice": sum(1 for v in offered.values() if len(v) >= 2),
        "open": sum(1 for v in offered.values() if not v),
        "example": _example_misses(),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:580px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "title": "One question, written out",
        "caption": "conversation design for a made-up ticket bot",
        "kind": {"ask": "ask", "repair": "repair", "fallback": "fallback", "book": "book"},
        "says": {"ask": "To which station?", "repair": "Almere or Almelo?", "fallback": "A colleague takes over.",
                 "book": "Your ticket to Almere."},
        "understood": "understood",
        "miss1": "not understood (miss 1)",
        "miss2": "miss 2, or asks for a person",
        "alt": "A diagram in ink of one question of a made-up ticket bot. It starts with ask: To which station? An "
               "arrow, understood, goes to book: Your ticket to Almere. An arrow down, not understood (miss 1), goes "
               "to repair: Almere or Almelo? From repair, an arrow, understood, goes to book, and an arrow down, miss "
               "2, or asks for a person, goes to fallback: A colleague takes over.",
    },
    "nl": {
        "title": "Eén vraag, uitgeschreven",
        "caption": "gespreksontwerp voor een verzonnen kaartjesbot",
        "kind": {"ask": "vragen", "repair": "herstel", "fallback": "fallback", "book": "boeken"},
        "says": {"ask": "Naar welk station?", "repair": "Almere of Almelo?", "fallback": "Een collega neemt het over.",
                 "book": "Je kaartje naar Almere."},
        "understood": "begrepen",
        "miss1": "niet begrepen (misser 1)",
        "miss2": "misser 2, of vraagt om een mens",
        "alt": "Een schema in inkt van één vraag van een verzonnen kaartjesbot. Het begint bij vragen: Naar welk "
               "station? Bij begrepen gaat een pijl naar boeken: Je kaartje naar Almere. Bij niet begrepen (misser 1) gaat "
               "een pijl omlaag naar herstel: Almere of Almelo? Vanuit herstel gaat een pijl, begrepen, naar boeken, "
               "en een pijl omlaag, misser 2, of vraagt om een mens, naar fallback: Een collega neemt het over.",
    },
}


def _polygon(points: list, fill: str, stroke: str = "none") -> str:
    xy = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{xy}" style="fill:{fill};stroke:{stroke};stroke-width:1"/>'


def _arrow(x1: float, y1: float, x2: float, y2: float, tone: str) -> list:
    """A line from (x1, y1) to (x2, y2) with a small filled head at the end."""
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy) or 1.0
    ux, uy = dx / n, dy / n
    bx, by = x2 - 5 * ux, y2 - 5 * uy
    return [_line(x1, y1, bx, by, tone, 1.1),
            _polygon([(x2, y2), (bx - 2.6 * uy, by + 2.6 * ux), (bx + 2.6 * uy, by - 2.6 * ux)], tone)]


def _box(x: float, y: float, w: float, kind: str, says: str, strong: bool) -> list:
    ink, ink2, page, inset = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-page)", "var(--ea-inset)"
    return [_rect(x, y, w, 28, inset if strong else page, ink, rx=4), _t(x + 6, y + 10, kind, 6.3, 700, ink2),
            _t(x + 6, y + 22, says, 7.4, 600, ink)]


def idea_picture(lang: str) -> str:
    """In ink, with a made-up bot: one question written out, with its repair and its fallback."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    parts = [_t(8, 14, w["title"], 8.5, 700, ink), _t(8, 25, w["caption"], 6.5, 600, ink2)]
    parts += _box(10, 36, 150, w["kind"]["ask"], w["says"]["ask"], False)
    parts += _box(10, 92, 150, w["kind"]["repair"], w["says"]["repair"], False)
    parts += _box(10, 148, 150, w["kind"]["fallback"], w["says"]["fallback"], True)
    parts += _box(214, 64, 106, w["kind"]["book"], w["says"]["book"], True)
    parts += _arrow(160, 50, 212, 74, ink) + _arrow(160, 106, 212, 86, ink)
    parts += [_t(166, 46, w["understood"], 6.2, 600, ink2), _t(166, 115, w["understood"], 6.2, 600, ink2)]
    parts += _arrow(40, 64, 40, 91, ink) + _arrow(40, 120, 40, 147, ink)
    parts += [_t(46, 80, w["miss1"], 6.2, 600, ink2), _t(46, 136, w["miss2"], 6.2, 600, ink2)]
    return _svg(184, w["alt"], parts)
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


# ======== the pictures of the learner's own run and options ==============================================================

YOURS_TEXT = {
    "en": {
        "run": {
            "title": "Your run() for six made-up chats",
            "intro": "Six made-up chats with the ticket bot, which knows 12 stations. Each bubble is one turn of the "
                     "person, and under it the state that your `run` notes after that turn. A faded bubble is a turn "
                     "that the bot never got to, because the chat had already ended.",
            "none": "As soon as your `run` gives a list of states for each chat, the chats appear here.",
            "right": "Right: chats a and b end with a ticket, b after one repair. Chats c, d and e end with a person: c "
                     "after two misses, d and e because the person asked for one. In chat f, the bot still waits for an "
                     "answer. How long would chat c have gone on without a fallback?",
            "early": "In a chat with the dashed mark of the course, your bot hands over at the first miss, where the "
                     "course asks again. When should the bot hand over?",
            "late": "In a chat with the dashed mark of the course, your bot asks again after the second miss. How many "
                    "misses does your bot wait for?",
            "ignored": "In a chat in which the person types `person`, your bot asks again. What should the bot do at "
                       "once when someone asks for a person?",
            "odd": "Your `run` gives states that are not `ask`, `book` or `person`, or more states than turns. Does it "
                   "append `state` once after each turn?",
            "off": "Your states differ from the dashed marks of the course. Does your bot hand over after the second "
                   "miss, and when the person types `person`?",
            "elsewhere": "For these six chats, your `run` gives the same as the course. The check tries other chats "
                         "too: what does the check say there?",
        },
        "options": {
            "title": "Your options() for six typed words",
            "intro": "The ticket bot knows the 12 stations at the top. For six made-up words that it did not "
                     "understand, your `options` gives the stations to offer, and under each word is what the bot then "
                     "asks.",
            "none": "As soon as your `options` gives a list of stations for each word, the repairs appear here.",
            "right": "Right: 5 of the 6 words get a specific repair, two a question to confirm and three a choice of "
                     "two. Only maastricht, which the bot does not know, gets an open question. Which of these questions "
                     "would you answer fastest?",
            "exact": "Your `options` only offers a station that was typed exactly, so every repair is the open "
                     "question. Which stations begin like `amsterdm`?",
            "broad": "Your `options` offers more stations than the course, such as at `amsterdm`. How many letters "
                     "does your test compare?",
            "odd": "Your `options` gives names that are not stations of `known`, or a station twice. Does it add each "
                   "`word` at most once?",
            "off": "Your stations differ from the dashed ones of the course. Does your test compare the first three "
                   "letters of `word` and `said`?",
            "elsewhere": "For these six words, your `options` gives the same as the course. The check tries other "
                         "words too: what does the check say there?",
        },
        "chat": "chat {k}",
        "states": {"ask": "asks again", "book": "books", "person": "hands over"},
        "known": "the bot knows",
        "open": "bot: Which station do you mean?",
        "confirm": "bot: Did you mean {a}?",
        "choice": "bot: {a} or {b}?",
        "yours": {"run": "your run()", "options": "your options()"},
        "course": "course",
        "alt_run": "your run gives: {rows}",
        "alt_options": "your options gives: {rows}",
        "nothing": "nothing",
    },
    "nl": {
        "run": {
            "title": "Je run() voor zes verzonnen chats",
            "intro": "Zes verzonnen chats met de kaartjesbot. De bot kent 12 stations. Elke tekstballon is één beurt "
                     "van de reiziger, en daaronder staat de state die je `run` daarna noteert. Een vage "
                     "tekstballon is een beurt waar de bot nooit aan toe kwam, omdat de chat al voorbij was.",
            "none": "Zodra je `run` voor elke chat een lijst states geeft, verschijnen de chats hier.",
            "right": "Goed: chats a en b eindigen met een kaartje, b na één keer herstel. Chats c, d en e eindigen bij "
                     "een mens: c na twee missers, d en e omdat de reiziger erom vroeg. In chat f wacht de bot nog op "
                     "een antwoord. Hoe lang was chat c zonder fallback doorgegaan?",
            "early": "In een chat met het gestippelde vakje van de course draagt je bot over bij de eerste misser, "
                     "waar de course opnieuw vraagt. Wanneer moet de bot overdragen?",
            "late": "In een chat met het gestippelde vakje van de course vraagt je bot na de tweede misser opnieuw. Op "
                    "hoeveel missers wacht je bot?",
            "ignored": "In een chat waarin de reiziger `person` typt vraagt je bot opnieuw. Wat moet de bot meteen "
                       "doen als iemand om een mens vraagt?",
            "odd": "Je `run` geeft states anders dan `ask`, `book` of `person`, of meer states dan beurten. "
                   "Voegt je functie na elke beurt één keer `state` toe?",
            "off": "Je states wijken af van de gestippelde vakjes van de course. Draagt je bot over na de tweede "
                   "misser, en als de reiziger `person` typt?",
            "elsewhere": "Voor deze zes chats geeft je `run` hetzelfde als de course. De check probeert ook andere "
                         "chats: wat zegt de check daar?",
        },
        "options": {
            "title": "Je options() voor zes getypte woorden",
            "intro": "De kaartjesbot kent de 12 stations bovenaan. Je `options` geeft voor zes verzonnen woorden die de "
                     "bot niet begreep de stations om aan te bieden, en onder elk woord staat wat de bot dan vraagt.",
            "none": "Zodra je `options` voor elk woord een lijst stations geeft, verschijnt hier het herstel.",
            "right": "Goed: 5 van de 6 woorden krijgen een gericht herstel, twee een vraag ter bevestiging en drie een "
                     "keuze uit twee. Alleen maastricht krijgt een open vraag: de bot kent dat station niet. Welke "
                     "van deze vragen zou jij het snelst beantwoorden?",
            "exact": "Je `options` biedt alleen een station aan dat precies zo getypt is, en elk herstel wordt dan de "
                     "open vraag. Welke stations beginnen zoals `amsterdm`?",
            "broad": "Je `options` biedt meer stations aan dan de course, zoals bij `amsterdm`. Hoeveel letters "
                     "vergelijkt je test?",
            "odd": "Je `options` geeft namen van buiten `known`, of een station twee keer. Zet je functie elk "
                   "`word` hooguit één keer in de lijst?",
            "off": "Je stations wijken af van de gestippelde stations van de course. Vergelijkt je test de eerste drie "
                   "letters van `word` en `said`?",
            "elsewhere": "Voor deze zes woorden geeft je `options` hetzelfde als de course. De check probeert ook "
                         "andere woorden: wat zegt de check daar?",
        },
        "chat": "chat {k}",
        "states": {"ask": "vraagt opnieuw", "book": "boekt", "person": "draagt over"},
        "known": "de bot kent",
        "open": "bot: Welk station bedoel je?",
        "confirm": "bot: Bedoel je {a}?",
        "choice": "bot: {a} of {b}?",
        "yours": {"run": "je run()", "options": "je options()"},
        "course": "course",
        "alt_run": "je run geeft: {rows}",
        "alt_options": "je options geeft: {rows}",
        "nothing": "niets",
    },
}

_STATES = ("ask", "book", "person")


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _texts(fn, args_of):
    """fn(*args) for each key of args_of, stopping with an error when one is not a list of texts."""
    def run_():
        found_ = {}
        for key, args in args_of.items():
            v = fn(*copy.deepcopy(args))
            if not isinstance(v, (list, tuple)) or not all(isinstance(x, str) for x in v):
                raise ValueError("not a list of texts")
            found_[key] = list(v)
        return found_
    return run_


def _clip(text_: str, n: int) -> str:
    return text_ if len(text_) <= n else text_[: n - 1] + "…"


_SLOT_X, _SLOT_W = 50.0, 88.0   # where the turns of a chat start in the picture of Exercise 1, and how wide each is


def run_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["run"]
    fn = _fn(seen)
    args = {key: (turns, STATIONS) for key, turns in CHATS.items()}
    got = _STOPPED if fn is None else _call(_texts(fn, args))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {key: run(*a) for key, a in args.items()}
    odd = any(len(got[k]) > len(CHATS[k]) or any(s not in _STATES for s in got[k]) for k in CHATS)
    early = late = ignored = False
    for k, turns in CHATS.items():
        for j, (said, should) in enumerate(zip(turns, want[k])):
            mine = got[k][j] if j < len(got[k]) else None
            if mine == should:
                continue
            if said == "person" and should == "person":
                ignored = True
            elif should == "person":
                late = True
            elif mine == "person":
                early = True
    off = any(got[k] != want[k] for k in CHATS)
    pred, loss, ink, ink2, ink3, page = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                         "var(--ea-ink-3)", "var(--ea-page)")
    parts = [_t(322, 10, words_["yours"]["run"], 6.3, 700, loss if off else pred, "end")]
    y, rows = 18.0, []
    for k, turns in CHATS.items():
        mine, should = got[k], want[k]
        differs = mine != should
        parts.append(_t(8, y + 9.5, words_["chat"].format(k=k), 6.8, 700, ink))
        for j, said in enumerate(turns[:3]):
            x = _SLOT_X + (_SLOT_W + 4) * j
            reached = j < len(mine)
            tone = ink if reached else ink3
            parts += [_rect(x, y, _SLOT_W, 13, page, tone, rx=6),
                      _t(x + 6, y + 9.2, _clip(said, 18), 6.3, 600, tone, font=_MONO)]
            if reached:
                state = mine[j]
                good = j < len(should) and should[j] == state
                label = words_["states"].get(state, _clip(state, 14))
                parts += [_rect(x + 4, y + 16, _SLOT_W - 8, 10, pred if good else loss, rx=2),
                          _t(x + _SLOT_W / 2, y + 23.4, label, 6.0, 700, page, "middle")]
            if differs and j < len(should) and (j >= len(mine) or mine[j] != should[j]):
                parts += [_rect(x + 4.5, y + 29.5, _SLOT_W - 9, 9, "none", ink, "2 1.5", rx=2),
                          _t(x + _SLOT_W / 2, y + 36.2, f'{words_["course"]}: {words_["states"][should[j]]}', 5.6, 600,
                             ink2, "middle")]
        shown = [words_["states"].get(s, s) for s in mine]
        rows.append(f'{words_["chat"].format(k=k)}: {", ".join(shown) if shown else words_["nothing"]}')
        y += 44 if differs else 32
    alt = words_["alt_run"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["early"], _LOSS_UI) if early else
            _note(w["late"], _LOSS_UI) if late else _note(w["ignored"], _LOSS_UI) if ignored else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, run) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


def _station(name: str) -> str:
    return name.title()


def _ask_text(close: list, words_: dict) -> str:
    """What the bot asks with these stations on offer: an open question, a question to confirm, or a choice."""
    if not close:
        return words_["open"]
    if len(close) == 1:
        return words_["confirm"].format(a=_station(close[0]))
    head = ", ".join(_station(c) for c in close[:-1])
    return words_["choice"].format(a=head, b=_station(close[-1]))


_CHIP_W = 58.0   # the width of one offered station in the picture of Exercise 2


def options_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["options"]
    fn = _fn(seen)
    args = {word: (word, STATIONS) for word in TYPED}
    got = _STOPPED if fn is None else _call(_texts(fn, args))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {word: options(*a) for word, a in args.items()}
    odd = any(any(s not in STATIONS for s in got[k]) or len(set(got[k])) < len(got[k]) for k in TYPED)
    off = any(got[k] != want[k] for k in TYPED)
    exact = off and all(got[k] == [s for s in STATIONS if s == k] for k in TYPED)
    broad = off and all(set(want[k]) <= set(got[k]) for k in TYPED)
    pred, loss, ink, ink2, ink3, page = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                         "var(--ea-ink-3)", "var(--ea-page)")
    parts = [_t(322, 10, words_["yours"]["options"], 6.3, 700, loss if off else pred, "end"),
             _t(8, 10, words_["known"], 6.8, 700, ink)]
    for j, name in enumerate(STATIONS):
        x, y0 = 8 + 52.6 * (j % 6), 16 + 14 * (j // 6)
        parts += [_rect(x, y0, 49, 11, page, ink3, rx=2), _t(x + 24.5, y0 + 7.8, name, 5.8, 600, ink2, "middle")]
    y, rows = 52.0, []
    for word in TYPED:
        mine, should = got[word], want[word]
        differs = mine != should
        parts += [_rect(8, y, 64, 13, page, ink, rx=6), _t(14, y + 9.2, _clip(word, 13), 6.3, 600, ink, font=_MONO)]
        for j, name in enumerate(mine[:4]):
            x = 78 + (_CHIP_W + 3) * j
            if j == 3 and len(mine) > 4:
                parts.append(_t(x + 4, y + 9.2, f"+{len(mine) - 3}", 6.3, 700, loss))
                break
            good = name in should
            parts += [_rect(x, y + 1.5, _CHIP_W, 10, pred if good else loss, rx=2),
                      _t(x + _CHIP_W / 2, y + 8.9, _clip(name, 13), 6.0, 700, page, "middle")]
        parts.append(_t(14, y + 23, _ask_text(mine, words_), 6.4, 600, ink2))
        if differs:
            parts.append(_t(78, y + 36.5, words_["course"], 5.8, 600, ink2, "end"))
            for j, name in enumerate(should[:3]):
                x = 84 + (_CHIP_W + 3) * j
                parts += [_rect(x + 0.5, y + 29.5, _CHIP_W - 1, 9, "none", ink, "2 1.5", rx=2),
                          _t(x + _CHIP_W / 2, y + 36.2, name, 5.8, 600, ink2, "middle")]
            if not should:
                parts += [_rect(84.5, y + 29.5, _CHIP_W - 1, 9, "none", ink, "2 1.5", rx=2),
                          _t(84 + _CHIP_W / 2, y + 36.2, words_["nothing"], 5.8, 600, ink2, "middle")]
        rows.append(f'{word}: {", ".join(mine) if mine else words_["nothing"]}')
        y += 46 if differs else 32
    alt = words_["alt_options"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["exact"], _LOSS_UI) if exact else
            _note(w["broad"], _LOSS_UI) if broad else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, options) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])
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
    """A value in a check message: a list or text as the lesson writes code, and anything else as Python writes it."""
    if type(v) in (dict, list, str):
        return check._as_code(v)
    return check._as_python(v)


# exercise 1: run, one conversation with the made-up ticket bot
def _run(fill: str) -> str:
    return ('def run(turns, known):\n    state = "ask"\n    misses = 0\n    replies = []\n    i = 0\n'
            '    while state == "ask" and i < len(turns):\n        said = turns[i]\n        if said in known:\n'
            '            state = "book"\n        else:\n            misses = misses + 1\n'
            f'            if {fill}:\n                state = "person"\n        replies.append(state)\n'
            '        i = i + 1\n    return replies\n')


_RUN_START = _run("...")
_RUN = _run('misses == 2 or said == "person"')
_RUN_FIRST = _run("misses == 1")
_RUN_THREE = _run("misses == 3")
_RUN_ONLY_PERSON = _run('said == "person"')
_RUN_TWO = _run("misses == 2")


# exercise 2: options, the known stations that begin with the same three letters as what the person typed
def _opt(fill: str) -> str:
    return ("def options(said, known):\n    close = []\n    for word in known:\n"
            f"        if {fill}:\n            close.append(word)\n    return close\n")


_OPT_START = _opt("...")
_OPT = _opt("word[:3] == said[:3]")
_OPT_EXACT = _opt("word == said")
_OPT_FIRST = _opt("word[0] == said[0]")
_OPT_FLIPPED = _opt("word[:3] != said[:3]")
_OPT_TWO = _opt("word[:2] == said[:2]")
_OPT_INSIDE = _opt("said[:3] in word")

# In the visible cases of run, nobody types "person", so that a bot that only counts misses gives the same; the hidden
# cases have chats in which the person asks for a person. In the visible cases of options, the stations with the same
# first two letters as the typed word also share the third, and no station has the typed letters further in, so that
# two letters, or the three letters anywhere in the name, give the same; the hidden cases have amsterdam and
# amersfoort, delft and den haag, and "dam", which is inside amsterdam and zaandam.
_RUN_VISIBLE = [(["utrecht"], ["utrecht", "zwolle"]), (["utrect", "utrecht"], ["utrecht", "zwolle"]),
                (["zwole", "zwol", "zwolle"], ["utrecht", "zwolle"])]
_OPT_VISIBLE = [("almre", ["almere", "almelo", "zwolle"]), ("zwole", ["zaandam", "zwolle"]),
                ("maastricht", ["utrecht", "zwolle"])]


def _lit(value) -> str:
    """A value the way the lesson writes it in code: strings with double quotes, also inside a list."""
    if isinstance(value, str):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(value, tuple):
        return "(" + ", ".join(_lit(v) for v in value) + ("," if len(value) == 1 else "") + ")"
    if isinstance(value, list):
        return "[" + ", ".join(_lit(v) for v in value) + "]"
    return repr(value)


class ListBox(FunctionBox):
    """A FunctionBox whose messages write a call the way the lesson does: `run(["utrecht"], ["utrecht", "zwolle"])`."""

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
    "run": ListBox(
        name="run",
        function="run",
        start=_RUN_START,
        solution=_RUN,
        visible=_RUN_VISIBLE,
        hidden=[(turns, STATIONS) for turns in CHATS.values()] + [
            (["person"], ["utrecht"]), ([], STATIONS), (["a", "b", "c"], STATIONS), (["utrecht", "person"], STATIONS),
            (["zwole", "person", "zwolle"], STATIONS), (["person", "utrecht"], ["utrecht"])],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=run_picture,
        mistakes=[
            Mistake("first", wrong=_RUN_FIRST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your bot hands over at the first miss, "
                       "without a repair. How many misses should the bot wait for?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je bot draagt over bij de eerste misser, "
                       "zonder herstel. Op hoeveel missers moet de bot wachten?"),
            Mistake("three", wrong=_RUN_THREE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your bot asks again after the second "
                       "miss. When should it hand over?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je bot vraagt na de tweede misser opnieuw. "
                       "Wanneer moet de bot overdragen?"),
            Mistake("only-person", wrong=_RUN_ONLY_PERSON,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your bot only hands over when the person "
                       "types `\"person\"`. What should it do after two misses?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je bot draagt alleen over als de reiziger "
                       "`\"person\"` typt. Wat moet de bot doen na twee missers?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that the bot hands over to a person.",
                      "nl": "Vervang de `...` door de test dat de bot overdraagt aan een mens."},
            "arguments": _args_text("turns, known", {"en": "a list of turns and a list of stations",
                                                     "nl": "een lijst beurten en een lijst stations"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your bot hand over after the "
                            "second miss, and when the person types `\"person\"`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Draagt je bot over na de tweede "
                            "misser, en als de reiziger `\"person\"` typt?"},
            "almost": {"en": "Right for the cases the check shows first, in which nobody asks for a person. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. What should your bot do at once when "
                             "the person types `\"person\"`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin niemand om een mens "
                             "vraagt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat moet je bot meteen "
                             "doen als de reiziger `\"person\"` typt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which chats end with a person, and why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke chats eindigen bij een mens, en "
                              "waarom?"},
        },
    ),
    "options": ListBox(
        name="options",
        function="options",
        start=_OPT_START,
        solution=_OPT,
        visible=_OPT_VISIBLE,
        hidden=[(word, STATIONS) for word in TYPED] + [
            ("al", STATIONS), ("dam", STATIONS), ("den hag", ["den haag", "den helder", "delft"]),
            ("utrecht", STATIONS), ("amsterdm", ["amsterdam", "amersfoort"]), ("zwolle", [])],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=options_picture,
        mistakes=[
            Mistake("exact", wrong=_OPT_EXACT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function only offers a station that "
                       "was typed exactly. Which stations begin with the same letters as `said`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie biedt alleen een station aan dat "
                       "precies zo getypt is. Welke stations beginnen met dezelfde letters als `said`?"),
            Mistake("first", wrong=_OPT_FIRST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function offers every station with "
                       "the same first letter. How many letters should match?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie biedt elk station aan met "
                       "dezelfde eerste letter. Hoeveel letters moeten gelijk zijn?"),
            Mistake("flipped", wrong=_OPT_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function offers the stations that "
                       "begin differently. Which stations look like what the person typed?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie biedt juist de stations "
                       "met een ander begin aan. Welke stations lijken op wat de reiziger typte?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that a station begins like what the person typed.",
                      "nl": "Vervang de `...` door de test dat een station begint zoals wat de reiziger typte."},
            "arguments": _args_text("said, known", {"en": "a typed word and a list of stations",
                                                    "nl": "een getypt woord en een lijst stations"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function add each `word` "
                            "whose first three letters are those of `said`, and only those?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Voegt je functie elk `word` toe met "
                            "dezelfde eerste drie letters als `said`, en alleen zo'n `word`?"},
            "almost": {"en": "Right for the cases the check shows first, in which the stations that share two letters "
                             "with the typed word share three. But `{call}` gives `{got}`, and it should give `{want}`. "
                             "Does your test compare the first three letters of both?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de stations met twee "
                             "letters gelijk ook drie letters gelijk hebben. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Vergelijkt je test de eerste drie letters van allebei?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which typed word gets an open question, and "
                              "why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk getypt woord krijgt een open vraag, "
                              "en waarom?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["run", "options", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("run", _RUN_START, "empty", None),
    ("run", "", "empty", None),
    ("run", _RUN, "correct", None),
    ("run", _run('said == "person" or misses == 2'), "correct", None),
    ("run", _run('misses >= 2 or said == "person"'), "correct", None),
    ("run", _run('misses > 1 or said == "person"'), "correct", None),
    ("run", _RUN_FIRST, "wrong", "first"),
    ("run", _run("misses >= 1"), "wrong", "first"),
    ("run", _run('misses == 1 or said == "person"'), "wrong", "first"),
    ("run", _RUN_THREE, "wrong", "three"),
    ("run", _run("misses > 2"), "wrong", "three"),
    ("run", _RUN_ONLY_PERSON, "wrong", "only-person"),
    ("run", _run('"person" == said'), "wrong", "only-person"),
    ("run", _RUN_TWO, "almost", None),
    ("run", _run("misses >= 2"), "almost", None),
    ("run", _run("i == 5"), "wrong", None),
    ("run", _run('misses == 2 or said == "person")'), "error", None),
    ("run", _RUN.replace("def run(turns, known):", "def run(turns):"), "error", "arguments"),
    ("run", _RUN.replace("    return replies\n", "    if len(replies) == -1:\n        return replies\n"), "wrong",
     "unreached"),
    ("run", _RUN.replace("    return replies", "    answer = replies"), "wrong", "no-return"),
    ("run", _RUN.replace("    return replies", "    print(replies)"), "wrong", "prints"),
    ("run", _RUN.replace("    return replies", "    more = ...\n    return replies"), "wrong", "dots-left"),
    ("run", "x = 1\n", "wrong", "no-function"),
    ("options", _OPT_START, "empty", None),
    ("options", "", "empty", None),
    ("options", _OPT, "correct", None),
    ("options", _opt("said[:3] == word[:3]"), "correct", None),
    ("options", _opt("word[0:3] == said[0:3]"), "correct", None),
    ("options", _opt("word[:3] in [said[:3]]"), "correct", None),
    ("options", _OPT_EXACT, "wrong", "exact"),
    ("options", _opt("said == word"), "wrong", "exact"),
    ("options", _OPT_FIRST, "wrong", "first"),
    ("options", _opt("word[:1] == said[:1]"), "wrong", "first"),
    ("options", _OPT_FLIPPED, "wrong", "flipped"),
    ("options", _opt("said[:3] != word[:3]"), "wrong", "flipped"),
    ("options", _OPT_TWO, "almost", None),
    ("options", _OPT_INSIDE, "almost", None),
    ("options", _opt("len(word) == len(said)"), "wrong", None),
    ("options", _opt("word[:3] == said[:3])"), "error", None),
    ("options", _OPT.replace("def options(said, known):", "def options(said):"), "error", "arguments"),
    ("options", _OPT.replace("    return close\n", "    if len(close) == -1:\n        return close\n"), "wrong",
     "unreached"),
    ("options", _OPT.replace("    return close", "    answer = close"), "wrong", "no-return"),
    ("options", _OPT.replace("    return close", "    print(close)"), "wrong", "prints"),
    ("options", _OPT.replace("    return close", "    more = ...\n    return close"), "wrong", "dots-left"),
    ("options", "x = 1\n", "wrong", "no-function"),
]
