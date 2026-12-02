# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-anthropomorphism: gap gives the mean rating given in the chat minus the mean rating given
by mail, and honest gives the share of rounds in which a coach's feedback is honest.

Sources, read for this lesson:
- Epley, Waytz and Cacioppo, "On seeing human: A three-factor theory of anthropomorphism", Psychological Review 114(4),
  864-886, 2007, DOI 10.1037/0033-295X.114.4.864, abstract read on synapsesocial.com: "Anthropomorphism describes the
  tendency to imbue the real or imagined behavior of nonhuman agents with humanlike characteristics, motivations,
  intentions, or emotions."; the three factors: "the accessibility and applicability of anthropocentric knowledge
  (elicited agent knowledge)", "the motivation to explain and understand the behavior of other agents (effectance
  motivation)" and "the desire for social contact and affiliation (sociality motivation)".
- Waytz, Morewedge, Epley, Monteleone, Gao and Cacioppo, "Making sense by making sentient: Effectance motivation
  increases anthropomorphism", Journal of Personality and Social Psychology 99(3), 410-435, 2010, DOI 10.1037/a0020240,
  read in full: "participants anthropomorphized the unpredictable gadgets."
- Epley, Akalis, Waytz and Cacioppo, "Creating social connection through inferential reproduction: Loneliness and
  perceived agency in gadgets, gods, and greyhounds", Psychological Science, 2008, DOI 10.1111/j.1467-9280.2008.02056.x,
  abstract read on psychologicalscience.org: people who lack connection "may try to compensate by creating a sense of
  human connection with nonhuman agents", by "anthropomorphizing nonhuman agents such as nonhuman animals and gadgets".
- Heider and Simmel, "An experimental study of apparent behavior", The American Journal of Psychology 57(2), 243-259,
  1944, read in full: 34 students in Experiment I were asked to "write down what happened in the picture."; "Only one S
  described the film almost entirely in geometrical terms." and "All other Ss interpreted the movements as actions of
  animate beings, in most cases of persons; in two cases of birds."
- Reeves and Nass, The Media Equation: How People Treat Computers, Television, and New Media Like Real People and
  Places, CSLI Publications and Cambridge University Press, 1996, front matter and chapters 1 and 2 read in an excerpt:
  "The media equation-media equal real life-applies to everyone" and "individuals' interactions with computers,
  television, and new media are fundamentally social and natural".
- Nass, Steuer and Tauber, "Computers are social actors", CHI '94, pages 72-78, DOI 10.1145/191666.191703, read in a
  scanned copy: "Five experiments provide evidence that individuals' interactions with computers are fundamentally
  social."; praise of a tutor from a different computer and voice was rated more friendly and more accurate than
  praise the tutor gave itself; "Computer self-reference using 'I' is not essential to generating this response."; and
  "subjects indicated in debriefing that norms of politeness do not apply to interactions with computers".
- Nass, Moon and Carney, "Are people polite to computers? Responses to computer-based interviewing systems", Journal
  of Applied Social Psychology 29(5), 1093-1109, 1999, DOI 10.1111/j.1559-1816.1999.tb00142.x, abstract read: in the
  first study (N = 30) with a text-based computer, "same-computer participants evaluated the computer more positively
  and more homogeneously" "than did either paper-and-pencil or different-computer participants", and "Study 2 (N = 30)
  replicated the results with voice-based computers". The full text and its means were not read, so the lesson gives
  no means for it.
- Nass and Moon, "Machines and mindlessness: Social responses to computers", Journal of Social Issues 56(1), 81-103,
  2000, DOI 10.1111/0022-4537.00153, abstract read: "individuals mindlessly apply social rules and expectations to
  computers."
- Fogg and Nass, "Silicon sycophants: the effects of computers that flatter", International Journal of Human-Computer
  Studies 46(5), 551-561, 1997, DOI 10.1006/ijhc.1996.0104, read in full: "Forty-one college undergraduates volunteered
  to participate in a computer experiment called the 'Animal Game'." with "12 rounds of the guessing game"; the sincere
  praise group was told the computer "would evaluate their work by comparing it with the work of hundreds of other
  previous participants in the game.", the flattery group that "these evaluations would be noncontingent; they would
  have nothing to do with their actual performance.", and the third group read only "Begin next round"; Table 1 gives
  the evaluation of the computer's performance as 4.4 after flattery, 4.4 after sincere praise and 2.5 after generic
  feedback; "Flattery works as well as sincere praise, probably because positive feedback (unlike negative feedback) is
  usually accepted without scrutiny."
- Weizenbaum, Computer Power and Human Reason: From Judgment to Calculation, W. H. Freeman, 1976, pages 6-7, read as
  quoted by Berry and Ciston on the ELIZA Archaeology blog (20 March 2024) and by Wikipedia, which agree: "What I had
  not realized is that extremely short exposures to a relatively simple computer program could induce powerful
  delusional thinking in quite normal people."
- Colombatto and Fleming, "Folk psychological attributions of consciousness to large language models", Neuroscience of
  Consciousness 2024(1), niae013, DOI 10.1093/nc/niae013, read on academic.oup.com: "We surveyed a sample of US
  residents (n = 300)."; "the majority (67%) attributed some possibility of phenomenal consciousness"; attributions rose
  with how often people used ChatGPT, "a linear increase from 'never' to 'more than once per day'".
- OpenAI, GPT-4o System Card, 8 August 2024, section "Anthropomorphization and emotional reliance", read on openai.com:
  testers used "language expressing shared bonds, such as "This is our last day together.""; "This risk may be
  heightened by the audio capabilities of GPT-4o, which facilitate more human-like interactions" (the page writes the
  hyphen of GPT-4o as a non-breaking hyphen); users "might form social relationships with the AI, reducing their need
  for human interaction".

The library chatbot with its 22 ratings, the quiz with its ten rounds and three coaches, the six answers of the worked
example and the student of Exercise 3 are made up by the course. Everything that comes from the learner's code and goes
into a picture is shown as numbers or passed through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-anthropomorphism"
LANGS = ("en", "nl")


# ======== the course's own functions and the made-up data ================================================================

def gap(answers):
    """The gap between the mean rating given in the chat itself and the mean rating given by mail afterwards, for a
    list of [rating, where] pairs; ratings given in other places are left out."""
    chat = [r for r, where in answers if where == "chat"]
    mail = [r for r, where in answers if where == "mail"]
    return sum(chat) / len(chat) - sum(mail) / len(mail)


def honest(rounds, bar):
    """The share of rounds in which the feedback is honest, for a list of [score, praised] pairs: praise after a score
    of at least bar, and no praise after a lower score."""
    count = 0
    for score, praised in rounds:
        if praised == (score >= bar):
            count = count + 1
    return count / len(rounds)


# A made-up chatbot of a made-up library, which helps people find a book. At the end of a conversation, 12 people rate
# it from 1 to 7 in the chat itself, and 10 other people rate it by mail, the day after.
CHAT = [6, 5, 7, 6, 5, 6, 7, 4, 5, 5, 4, 6]
MAIL = [5, 4, 6, 3, 5, 4, 6, 5, 4, 6]
ANSWERS = [[r, "chat"] for r in CHAT] + [[r, "mail"] for r in MAIL]
LOW, HIGH = 1, 7   # the scale of the ratings

# The worked example: six answers, three in the chat and three by mail.
EXAMPLE = [[6, "chat"], [4, "mail"], [7, "chat"], [5, "mail"], [5, "chat"], [3, "mail"]]

# A made-up quiz app with a coach that comments after each round. A made-up player plays ten rounds of ten questions,
# and the scores are the right answers of each round. Coach a praises a score of at least 6, coach b praises every
# round, and coach c never praises.
SCORES = [7, 4, 8, 5, 9, 3, 6, 5, 8, 4]
BAR = 6
COACHES = {"a": [s >= BAR for s in SCORES], "b": [True] * len(SCORES), "c": [False] * len(SCORES)}


def _rounds(k: str) -> list:
    return [[s, p] for s, p in zip(SCORES, COACHES[k])]


def _mean(values) -> float:
    return sum(values) / len(values)


def numbers() -> dict:
    """The numbers the text uses."""
    return {
        "chat": _mean(CHAT), "mail": _mean(MAIL), "gap": gap(ANSWERS), "people": (len(CHAT), len(MAIL)),
        "example": (_mean([r for r, w in EXAMPLE if w == "chat"]), _mean([r for r, w in EXAMPLE if w == "mail"]),
                    gap(EXAMPLE)),
        "good_rounds": sum(s >= BAR for s in SCORES),
        "honest": {k: honest(_rounds(k), BAR) for k in COACHES},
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
        "title": "Seeing a mind in a machine: three factors",
        "caption": "the three-factor theory of Epley, Waytz and Cacioppo (2007)",
        "factors": [
            (["what we know", "about people"], ["we explain the unknown", "with what we know best:", "people, ourselves"]),
            (["the wish to", "understand"], ["we want to predict", "and make sense of what", "happens around us"]),
            (["the wish for", "contact"], ["we want contact with", "others, the more so", "when we feel lonely"]),
        ],
        "result": "anthropomorphism",
        "result_2": "a human mind in something that is not human",
        "alt": "Three boxes in ink, each with an arrow to a fourth box below. The first: what we know about people; "
               "we explain the unknown with what we know best, people, ourselves. The second: the wish to understand; "
               "we want to predict and make sense of what happens around us. The third: the wish for contact; we want "
               "contact with others, the more so when we feel lonely. The box below: anthropomorphism, a human mind in "
               "something that is not human.",
    },
    "nl": {
        "title": "Een geest zien in een machine: drie factoren",
        "caption": "de drie-factorentheorie van Epley, Waytz en Cacioppo (2007)",
        "factors": [
            (["wat we van", "mensen weten"], ["we verklaren het onbekende", "met wat we het best kennen:", "mensen, onszelf"]),
            (["de wens om", "te begrijpen"], ["we willen voorspellen", "en snappen wat er", "om ons heen gebeurt"]),
            (["de wens om", "contact"], ["we willen contact met", "anderen, nog meer als", "we ons eenzaam voelen"]),
        ],
        "result": "antropomorfisme",
        "result_2": "een menselijke geest in iets wat geen mens is",
        "alt": "Drie vakken in inkt, elk met een pijl naar een vierde vak eronder. Het eerste: wat we van mensen weten; "
               "we verklaren het onbekende met wat we het best kennen, mensen, onszelf. Het tweede: de wens om te "
               "begrijpen; we willen voorspellen en snappen wat er om ons heen gebeurt. Het derde: de wens om contact; "
               "we willen contact met anderen, nog meer als we ons eenzaam voelen. Het vak eronder: antropomorfisme, "
               "een menselijke geest in iets wat geen mens is.",
    },
}


def _arrow(x1: float, y1: float, x2: float, y2: float, stroke: str, width: float = 1.1) -> list:
    """A line from (x1, y1) to (x2, y2) with a small head at the end."""
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy) or 1.0
    ux, uy = dx / n, dy / n
    px, py = -uy, ux
    head = [(x2, y2), (x2 - 5 * ux + 2.6 * px, y2 - 5 * uy + 2.6 * py), (x2 - 5 * ux - 2.6 * px, y2 - 5 * uy - 2.6 * py)]
    points = " ".join(f"{x:.1f},{y:.1f}" for x, y in head)
    return [_line(x1, y1, x2 - 4 * ux, y2 - 4 * uy, stroke, width),
            f'<polygon points="{points}" style="fill:{stroke}"/>']


def idea_picture(lang: str) -> str:
    """Epley's three factors, each an arrow to anthropomorphism: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2)]
    top, box_w, box_h = 32.0, 100.0, 62.0
    for i, (name, gloss) in enumerate(w["factors"]):
        x = 8 + i * (box_w + 7)
        parts.append(_rect(x, top, box_w, box_h, "none", ink3))
        parts += [_t(x + 6, top + 11 + 8 * j, line, 6.6, 700, ink) for j, line in enumerate(name)]
        parts += [_t(x + 6, top + 33 + 8 * j, line, 6.0, 500, ink2) for j, line in enumerate(gloss)]
        parts += _arrow(x + box_w / 2, top + box_h + 2, 165 + (i - 1) * 40, top + box_h + 26, ink3)
    y = top + box_h + 28
    parts += [_rect(80, y, 170, 28, "none", ink), _t(165, y + 12, w["result"], 6.8, 700, ink, "middle"),
              _t(165, y + 22, w["result_2"], 6.0, 500, ink2, "middle")]
    return _svg(y + 32, w["alt"], parts)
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



# ======== the pictures of the learner's own functions ====================================================================

YOURS_TEXT = {
    "en": {
        "gap": {
            "title": "Your gap() on the library chatbot",
            "intro": "The made-up ratings of a made-up library chatbot, from 1 to 7: 12 people rated it in the chat "
                     "itself, and 10 others by mail, the day after. Each dot is one rating. The arrow starts at the "
                     "mean by mail and is as long as the gap that your `gap` gives.",
            "none": "Your `gap` does not give a number for these answers yet, so there is nothing to draw.",
            "right": "Right: the arrow ends at the mean in the chat. The chatbot gets 5.5 in the chat and 4.8 by "
                     "mail, a gap of 0.7 on the same chatbot. Which of the two means would you report?",
            "flipped": "Your arrow points the wrong way: your gap is the mean by mail minus the mean in the chat. "
                       "Which mean comes first?",
            "sums": "Your gap is far too large: it subtracts the totals, and 12 people answered in the chat against "
                    "10 by mail. What turns a total into a mean?",
            "all": "Your gap is too small: your function divides both totals by all 22 answers. How many answers "
                   "belong to each place?",
            "size": "Your gap is too large: your function divides both totals by the 12 answers in the chat, and "
                    "only 10 came by mail. What should the total by mail be divided by?",
            "off": "Your gap differs from the gap of the course. What do you subtract from what?",
            "elsewhere": "Right for the library chatbot, but not on the other cases of the check. What does the "
                         "check say?",
        },
        "honest": {
            "title": "Your honest() on three coaches",
            "intro": "A made-up player plays ten rounds of a made-up quiz, and three made-up coaches comment on the "
                     "same rounds. A filled dot is praise, an open dot none. A ring marks a round that your `honest` "
                     "counts as honest, at a bar of 6, and a dashed ring a round that the course counts and yours "
                     "does not. The bar on the right is the share that your `honest` gives for all ten rounds.",
            "none": "Your `honest` does not give a number for each coach yet, so there is nothing to draw.",
            "right": "Right: coach A is honest in all 10 rounds, and coaches B and C each in 5 of them: B praises "
                     "five low scores, and C keeps quiet after five high ones. B and C tell you equally little about "
                     "how you did. Which of the two would most people like better?",
            "praise": "Your function counts the rounds with praise, so B gets 1 and C gets 0. When is a round without "
                      "praise honest as well?",
            "good": "Your function counts the high scores, so all three coaches get the same share. Where does the "
                    "coach's praise come into your count?",
            "only": "Your function counts only praise after a high score, so C gets 0. Is keeping quiet after a low "
                    "score honest?",
            "above": "The round with a score of exactly 6 counts the wrong way. Does a score of 6 reach a bar of 6?",
            "odd": "Some of your shares lie outside 0 to 1. What is the least and the most that a share can be?",
            "off": "Your shares differ from those of the course for some coaches. When is the feedback of one round "
                   "honest?",
            "elsewhere": "Right for the three coaches, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "chat": "in the chat", "mail": "by mail", "people": "{n} people", "mean": "mean {v}",
        "score": "score", "coaches": {"a": "A: praises from 6", "b": "B: always praises", "c": "C: never praises"},
        "yours": {"gap": "your gap()", "honest": "your honest()"},
        "course": "course",
        "alt_gap": "your gap gives {v} for the library chatbot",
        "alt_honest": "your honest gives: {rows}",
    },
    "nl": {
        "gap": {
            "title": "Je gap() op de chatbot van de bibliotheek",
            "intro": "De verzonnen cijfers voor een verzonnen chatbot van een bibliotheek, van 1 tot 7: 12 mensen "
                     "gaven een cijfer in de chat zelf, en 10 anderen per mail, een dag later. Elke stip is één "
                     "cijfer. De pijl begint bij het gemiddelde per mail en is zo lang als het verschil dat je `gap` "
                     "geeft.",
            "none": "Je `gap` geeft nog geen getal voor deze antwoorden, dus er is niets te tekenen.",
            "right": "Goed: de pijl eindigt bij het gemiddelde in de chat. De chatbot krijgt 5,5 in de chat en 4,8 "
                     "per mail, een verschil van 0,7 voor dezelfde chatbot. Welk van de twee gemiddelden zou je "
                     "rapporteren?",
            "flipped": "Je pijl wijst de verkeerde kant op: je verschil is het gemiddelde per mail min het "
                       "gemiddelde in de chat. Welk gemiddelde komt eerst?",
            "sums": "Je verschil is veel te groot: je functie trekt de totalen van elkaar af, en 12 mensen "
                    "antwoordden in de chat tegen 10 per mail. Wat maakt van een totaal een gemiddelde?",
            "all": "Je verschil is te klein: je functie deelt beide totalen door alle 22 antwoorden. Hoeveel "
                   "antwoorden horen bij elke plek?",
            "size": "Je verschil is te groot: je functie deelt beide totalen door de 12 antwoorden in de chat, terwijl "
                    "er per mail 10 kwamen. Waardoor moet het totaal per mail gedeeld worden?",
            "off": "Je verschil wijkt af van het verschil van de course. Wat trek je van wat af?",
            "elsewhere": "Goed voor de chatbot van de bibliotheek, maar niet bij de andere gevallen van de check. Wat "
                         "zegt de check?",
        },
        "honest": {
            "title": "Je honest() op drie coaches",
            "intro": "Een verzonnen speler speelt tien rondes van een verzonnen quiz, en drie verzonnen coaches geven "
                     "commentaar op dezelfde rondes. Een dichte stip is lof, een open stip geen lof. Een ring markeert een "
                     "ronde die je `honest` als oprecht telt, bij een grens van 6, en een gestippelde ring een ronde "
                     "die de course telt en je functie niet. De balk rechts is het deel dat je `honest` geeft voor "
                     "alle tien rondes.",
            "none": "Je `honest` geeft nog geen getal voor elke coach, dus er is niets te tekenen.",
            "right": "Goed: coach A is oprecht in alle 10 rondes, en coaches B en C elk in 5: B prijst vijf lage "
                     "scores, en C zwijgt na vijf hoge. B en C vertellen je even weinig over hoe je het deed. Welke "
                     "van de twee zouden de meeste mensen aardiger vinden?",
            "praise": "Je functie telt de rondes met lof, en B krijgt dan 1 en C 0. Wanneer is een ronde zonder lof "
                      "ook oprecht?",
            "good": "Je functie telt de hoge scores, en alle drie de coaches krijgen dan hetzelfde deel. Waar komt de "
                    "lof van de coach in je telling?",
            "only": "Je functie telt alleen lof na een hoge score, en C krijgt dan 0. Is zwijgen na een lage score "
                    "oprecht?",
            "above": "De ronde met een score van precies 6 telt verkeerd. Haalt een score van 6 een grens van 6?",
            "odd": "Sommige delen liggen buiten 0 tot 1. Wat is het kleinste en het grootste deel dat kan?",
            "off": "Je delen wijken voor sommige coaches af van de course. Wanneer is de feedback van één ronde "
                   "oprecht?",
            "elsewhere": "Goed voor de drie coaches, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "chat": "in de chat", "mail": "per mail", "people": "{n} mensen", "mean": "gemiddeld {v}",
        "score": "score", "coaches": {"a": "A: prijst vanaf 6", "b": "B: prijst altijd", "c": "C: prijst nooit"},
        "yours": {"gap": "je gap()", "honest": "je honest()"},
        "course": "course",
        "alt_gap": "je gap geeft {v} voor de chatbot van de bibliotheek",
        "alt_honest": "je honest geeft: {rows}",
    },
}


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _number(v) -> bool:
    return not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(v)


def _num(v: float, lang: str, digits: int = 2) -> str:
    """A number as the text writes it, rounded, without zeros at the end: 0.7, 5.5 and 1.0, with a decimal comma in
    Dutch."""
    if abs(v) >= 1e6:
        text_ = f"{v:.3g}"
    else:
        text_ = f"{round(v, digits):.{digits}f}".rstrip("0")
        text_ = text_ + "0" if text_.endswith(".") else text_
    return text_.replace(".", ",") if lang == "nl" else text_


def _near(a: float, b: float) -> bool:
    return abs(a - b) <= 1e-9 * max(1.0, abs(b))


def _ringed(text_svg: str) -> str:
    """A label with a ring of the page's color around its letters, so that it stays readable over a line."""
    return text_svg.replace(";fill:", ";paint-order:stroke;stroke:var(--ea-page);stroke-width:2.5px;fill:", 1)


def _dot(x: float, y: float, r: float, fill: str, stroke: str = "none") -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{fill};stroke:{stroke};stroke-width:1"/>'


_GX0, _GX1 = 96.0, 286.0   # where the scale from 1 to 7 starts and ends


def _gx(rating: float) -> float:
    return _GX0 + (_GX1 - _GX0) * (rating - LOW) / (HIGH - LOW)


def gap_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["gap"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(copy.deepcopy(ANSWERS)))
    if not _number(got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = gap(ANSWERS)
    off = not _near(got, want)
    chat_mean, mail_mean = _mean(CHAT), _mean(MAIL)
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    tone = loss if off else pred
    parts = [_t(322, 10, words_["yours"]["gap"], 6.3, 700, tone, "end")]
    for v in range(LOW, HIGH + 1):
        parts.append(_t(_gx(v), 22, str(v), 5.8, 600, ink2, "middle"))
    for key, values, base in (("chat", CHAT, 58.0), ("mail", MAIL, 100.0)):
        parts += [_t(8, base - 10, words_[key], 6.5, 700, ink),
                  _t(8, base - 2, words_["people"].format(n=len(values)), 5.8, 600, ink2),
                  _line(_GX0, base + 4, _GX1, base + 4, ink3, 0.6)]
        for v in range(LOW, HIGH + 1):
            for j in range(values.count(v)):
                parts.append(_dot(_gx(v), base - 6.5 * j, 2.6, ink2))
        mean_ = _mean(values)
        parts += [_line(_gx(mean_), base + 1, _gx(mean_), base - 26, ink, 1.1),
                  _t(_gx(mean_), base + 12, words_["mean"].format(v=_num(mean_, lang)), 5.8, 600, ink, "middle")]
    y = 124.0
    end = min(max(mail_mean + got, LOW - 0.3), HIGH + 0.3)
    parts += _arrow(_gx(mail_mean), y, _gx(end), y, tone, 1.6)
    right_side = _gx(end) >= _gx(mail_mean)
    parts.append(_ringed(_t(_gx(end) + (4 if right_side else -4), y + 2.5, f'{_num(got, lang)}', 6.5, 700, tone,
                            "start" if right_side else "end")))
    if off:
        y += 14
        parts += [_line(_gx(mail_mean), y, _gx(chat_mean), y, ink, 1.1, "2 1.5"),
                  _t(_gx(chat_mean) + 4, y + 2.5, f'{words_["course"]}: {_num(want, lang)}', 5.8, 600, ink2)]
    parts.insert(1, _line(_gx(mail_mean), 115, _gx(mail_mean), y + 4, ink3, 0.5))
    parts.insert(1, _line(_gx(chat_mean), 73, _gx(chat_mean), 124 - 5, ink3, 0.5))

    def like(make):
        return off and _near(got, make())

    sizes = (len(CHAT), len(MAIL))
    note = (_note(w["flipped"], _LOSS_UI) if like(lambda: mail_mean - chat_mean) else
            _note(w["sums"], _LOSS_UI) if like(lambda: sum(CHAT) - sum(MAIL)) else
            _note(w["all"], _LOSS_UI) if like(lambda: (sum(CHAT) - sum(MAIL)) / sum(sizes)) else
            _note(w["size"], _LOSS_UI) if like(lambda: (sum(CHAT) - sum(MAIL)) / sizes[0]) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, gap) else _note(w["right"]))
    alt = words_["alt_gap"].format(v=_num(got, lang))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


def _honest_with(rounds, bar, counts) -> float:
    """The share of rounds for which counts(score, praised, bar) holds: for a known mistake."""
    return sum(1 for s, p in rounds if counts(s, p, bar)) / len(rounds)


_RX, _RW = 80.0, 14.5   # where the rounds start, and how wide each round is
_HX, _HW = 234.0, 46.0  # where the bars of honest start, and how wide 1 is


def honest_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["honest"]
    fn = _fn(seen)

    def run_():
        found_ = {}
        for k in COACHES:
            rounds = _rounds(k)
            each = [fn(copy.deepcopy([r]), BAR) for r in rounds]
            total = fn(copy.deepcopy(rounds), BAR)
            if not all(_number(v) for v in each + [total]):
                raise ValueError("not a number")
            found_[k] = (each, total)
        return found_

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {k: honest(_rounds(k), BAR) for k in COACHES}
    off = any(not _near(got[k][1], want[k]) for k in COACHES)
    odd = any(v < -1e-9 or v > 1 + 1e-9 for k in COACHES for v in got[k][0] + [got[k][1]])
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["honest"], 6.3, 700, loss if off else pred, "end"),
             _t(8, 31, words_["score"], 6.3, 700, ink)]
    for i, s in enumerate(SCORES):
        x = _RX + i * _RW
        parts += [_rect(x + 1, 22, _RW - 2, 13, "none", ink3, rx=2),
                  _t(x + _RW / 2, 31.5, str(s), 6.5, 700 if s >= BAR else 400, ink if s >= BAR else ink2, "middle")]
    for v, label in ((0, "0"), (0.5, "0,5" if lang == "nl" else "0.5"), (1, "1")):
        parts.append(_t(_HX + _HW * v, 31, label, 5.8, 600, ink2, "middle"))
    y, rows = 40.0, []
    for k in COACHES:
        each, total = got[k]
        should = want[k]
        differs = not _near(total, should)
        parts.append(_t(8, y + 10, words_["coaches"][k], 6.3, 700, ink))
        for i, (s, p) in enumerate(_rounds(k)):
            x = _RX + i * _RW + _RW / 2
            counted = _near(each[i], 1.0)
            right_ = _near(each[i], honest([(s, p)], BAR))
            if counted:
                parts.append(_dot(x, y + 7.5, 5.6, "none", pred if right_ else loss))
            elif not right_:
                parts.append(_dot(x, y + 7.5, 5.6, "none", ink).replace("stroke-width:1", "stroke-width:1;stroke-dasharray:2 1.5"))
            parts.append(_dot(x, y + 7.5, 2.6, ink if p else "none", ink))
        tone = loss if differs else pred
        width = _HW * min(max(total, 0), 1.15)
        parts += [_rect(_HX, y + 3, width, 9, tone, rx=1),
                  _ringed(_t(_HX + width + 3, y + 10.4, _num(total, lang), 6.3, 700, tone))]
        if differs:
            parts += [_rect(_HX, y + 15, _HW * should, 7, "none", ink, "2 1.5", rx=1),
                      _ringed(_t(_HX + _HW * should + 3, y + 21.5, f'{words_["course"]}: {_num(should, lang)}', 5.8,
                                 600, ink2))]
        rows.append(f'{words_["coaches"][k]}: {_num(total, lang)}')
        y += 30 if differs else 20

    def like(counts):
        return off and all(_near(got[k][1], _honest_with(_rounds(k), BAR, counts)) for k in COACHES)

    note = (_note(w["praise"], _LOSS_UI) if like(lambda s, p, b: p) else
            _note(w["good"], _LOSS_UI) if like(lambda s, p, b: s >= b) else
            _note(w["only"], _LOSS_UI) if like(lambda s, p, b: p and s >= b) else
            _note(w["above"], _LOSS_UI) if like(lambda s, p, b: p == (s > b)) else
            _note(w["odd"], _LOSS_UI) if odd else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, honest) else _note(w["right"]))
    alt = words_["alt_honest"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])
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


# exercise 1: gap, the mean rating in the chat minus the mean rating by mail
def _gp(fill: str) -> str:
    return ('def gap(answers):\n    chat = [r for r, where in answers if where == "chat"]\n'
            f'    mail = [r for r, where in answers if where == "mail"]\n    return {fill}\n')


_GP_START = _gp("...")
_GP = _gp("sum(chat) / len(chat) - sum(mail) / len(mail)")
_GP_FLIPPED = _gp("sum(mail) / len(mail) - sum(chat) / len(chat)")
_GP_SUMS = _gp("sum(chat) - sum(mail)")
_GP_ALL = _gp("sum(chat) / len(answers) - sum(mail) / len(answers)")
_GP_SIZE = _gp("(sum(chat) - sum(mail)) / len(chat)")


# exercise 2: honest, the share of rounds with honest feedback
def _ho(fill: str) -> str:
    return ("def honest(rounds, bar):\n    count = 0\n    for score, praised in rounds:\n"
            f"        if {fill}:\n            count = count + 1\n    return count / len(rounds)\n")


_HO_START = _ho("...")
_HO = _ho("praised == (score >= bar)")
_HO_PRAISE = _ho("praised")
_HO_GOOD = _ho("score >= bar")
_HO_ONLY = _ho("praised and score >= bar")
_HO_ABOVE = _ho("praised == (score > bar)")

# In the visible cases of gap, as many people answer in the chat as by mail, so that dividing both totals by the size
# of one group gives the same; the hidden cases have groups of different sizes, among them the library chatbot, and
# answers given elsewhere.
# In the visible cases of honest, no score equals the bar, so that a score above the bar gives the same as a score of
# at least the bar; the hidden cases have scores at the bar, among them the three coaches of the picture.
_GP_VISIBLE = [([[6, "chat"], [4, "mail"]],), ([[7, "chat"], [5, "chat"], [6, "mail"], [4, "mail"]],),
               ([[3, "chat"], [3, "mail"], [5, "chat"], [5, "mail"]],)]
_HO_VISIBLE = [([[8, True], [3, False]], 6), ([[8, True], [3, True]], 6),
               ([[9, True], [7, True], [2, False], [4, True]], 6)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "gap": FunctionBox(
        name="gap",
        function="gap",
        start=_GP_START,
        solution=_GP,
        visible=_GP_VISIBLE,
        hidden=[(ANSWERS,), ([[5, "mail"], [7, "chat"], [6, "chat"], [2, "mail"], [4, "call"]],),
                ([[4, "chat"], [6, "mail"]],), ([[7, "chat"], [1, "mail"], [1, "mail"], [1, "mail"]],),
                ([[5, "chat"], [6, "chat"], [7, "chat"], [6, "mail"]],),
                ([[1, "call"], [4, "chat"], [5, "chat"], [3, "mail"], [2, "mail"], [7, "call"]],), (EXAMPLE,)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=gap_picture,
        mistakes=[
            Mistake("flipped", wrong=_GP_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your gap has the wrong sign. Which "
                       "mean comes first?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je verschil heeft het verkeerde teken. "
                       "Welk gemiddelde komt eerst?"),
            Mistake("sums", wrong=_GP_SUMS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function subtracts the totals. "
                       "What turns a total into a mean?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie trekt de totalen van elkaar "
                       "af. Wat maakt van een totaal een gemiddelde?"),
            Mistake("all", wrong=_GP_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides by the number of "
                       "all answers. How many answers belong to each place?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt door het aantal van alle "
                       "antwoorden. Hoeveel antwoorden horen bij elke plek?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the mean of `chat` minus the mean of `mail`.",
                      "nl": "Vervang de `...` door het gemiddelde van `chat` min het gemiddelde van `mail`."},
            "arguments": _args_text("answers", {"en": "a list of answers", "nl": "een lijst van antwoorden"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function subtract the "
                            "mean by mail from the mean in the chat?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Trekt je functie het gemiddelde per "
                            "mail af van het gemiddelde in de chat?"},
            "almost": {"en": "Right for the cases the check shows first, in which as many people answer in the chat "
                             "as by mail. But `{call}` gives `{got}`, and it should give `{want}`. Does each mean "
                             "divide by the size of its own group?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin evenveel mensen in de "
                             "chat antwoorden als per mail. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. "
                             "Deelt elk gemiddelde door de grootte van de eigen groep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: where does your arrow end?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar eindigt je pijl?"},
        },
    ),
    "honest": FunctionBox(
        name="honest",
        function="honest",
        start=_HO_START,
        solution=_HO,
        visible=_HO_VISIBLE,
        hidden=[(_rounds(k), BAR) for k in COACHES] + [
            ([[6, True], [5, False]], 6), ([[6, False], [10, True], [0, False]], 6), ([[3, True]], 5),
            ([[5, False], [5, True], [9, False]], 5), ([[10, True], [0, True], [10, False], [0, False]], 10)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=honest_picture,
        mistakes=[
            Mistake("praise", wrong=_HO_PRAISE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the rounds with "
                       "praise. When is a round without praise honest as well?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de rondes met lof. "
                       "Wanneer is een ronde zonder lof ook oprecht?"),
            Mistake("good", wrong=_HO_GOOD,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the rounds that "
                       "reach the bar. Where does `praised` come into your count?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de rondes die de grens "
                       "halen. Waar komt `praised` in je telling?"),
            Mistake("only", wrong=_HO_ONLY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts only praise after "
                       "a score that reaches the bar. Is keeping quiet after a lower score honest?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt alleen lof na een score "
                       "die de grens haalt. Is zwijgen na een lagere score oprecht?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with when the feedback of one round is honest.",
                      "nl": "Vervang de `...` door wanneer de feedback van één ronde oprecht is."},
            "arguments": _args_text("rounds, bar", {"en": "a list of rounds and a bar",
                                                    "nl": "een lijst van rondes en een grens"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your condition hold when "
                            "`praised` and whether `score` reaches `bar` are the same?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Klopt je voorwaarde als `praised` "
                            "en of `score` de grens `bar` haalt hetzelfde zijn?"},
            "almost": {"en": "Right for the cases the check shows first, in which no score equals the bar. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Does a score equal to `bar` reach "
                             "the bar?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen score gelijk is aan "
                             "de grens. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Haalt een score "
                             "gelijk aan `bar` de grens?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which coach is honest most often?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke coach is het vaakst oprecht?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["gap", "honest", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("gap", _GP_START, "empty", None),
    ("gap", "", "empty", None),
    ("gap", _GP, "correct", None),
    ("gap", _gp("sum(chat) / len(chat) - (sum(mail) / len(mail))"), "correct", None),
    ("gap", _gp("-(sum(mail) / len(mail) - sum(chat) / len(chat))"), "correct", None),
    ("gap", _gp("(sum(chat) * len(mail) - sum(mail) * len(chat)) / (len(chat) * len(mail))"), "correct", None),
    ("gap", _GP_FLIPPED, "wrong", "flipped"),
    ("gap", _gp("-(sum(chat) / len(chat) - sum(mail) / len(mail))"), "wrong", "flipped"),
    ("gap", _GP_SUMS, "wrong", "sums"),
    ("gap", _gp("(sum(chat) - sum(mail))"), "wrong", "sums"),
    ("gap", _GP_ALL, "wrong", "all"),
    ("gap", _gp("(sum(chat) - sum(mail)) / len(answers)"), "wrong", "all"),
    ("gap", _GP_SIZE, "almost", None),
    ("gap", _gp("sum(chat) / len(chat) - sum(mail) / len(chat)"), "almost", None),
    ("gap", _gp("sum(chat) / len(chat)"), "wrong", None),
    ("gap", _gp("sum(chat) / len(chat) - sum(mail) / len(mail"), "error", None),
    ("gap", _GP.replace("def gap(answers):", "def gap():"), "error", "arguments"),
    ("gap", _GP.replace("    return sum", "    if answers == -1:\n        return sum"), "wrong", "unreached"),
    ("gap", _GP.replace("    return sum", "    difference = sum"), "wrong", "no-return"),
    ("gap", _GP.replace("    return sum(chat) / len(chat) - sum(mail) / len(mail)\n",
                        "    print(sum(chat) / len(chat) - sum(mail) / len(mail))\n"), "wrong", "prints"),
    ("gap", _GP.replace("    return sum", "    more = ...\n    return sum"), "wrong", "dots-left"),
    ("gap", "x = 1\n", "wrong", "no-function"),
    ("honest", _HO_START, "empty", None),
    ("honest", "", "empty", None),
    ("honest", _HO, "correct", None),
    ("honest", _ho("(score >= bar) == praised"), "correct", None),
    ("honest", _ho("praised == (bar <= score)"), "correct", None),
    ("honest", _ho("(praised and score >= bar) or (not praised and score < bar)"), "correct", None),
    ("honest", _HO_PRAISE, "wrong", "praise"),
    ("honest", _ho("praised == True"), "wrong", "praise"),
    ("honest", _HO_GOOD, "wrong", "good"),
    ("honest", _ho("bar <= score"), "wrong", "good"),
    ("honest", _HO_ONLY, "wrong", "only"),
    ("honest", _ho("score >= bar and praised"), "wrong", "only"),
    ("honest", _HO_ABOVE, "almost", None),
    ("honest", _ho("(score > bar) == praised"), "almost", None),
    ("honest", _ho("praised != (score >= bar)"), "wrong", None),
    ("honest", _ho("praised == (score >= bar"), "error", None),
    ("honest", _HO.replace("def honest(rounds, bar):", "def honest(rounds):"), "error", "arguments"),
    ("honest", _HO.replace("    return count", "    if bar == -1:\n        return count"), "wrong", "unreached"),
    ("honest", _HO.replace("    return count / len(rounds)", "    share = count / len(rounds)"), "wrong",
     "no-return"),
    ("honest", _HO.replace("    return count / len(rounds)", "    print(count / len(rounds))"), "wrong", "prints"),
    ("honest", _HO.replace("    return count", "    more = ...\n    return count"), "wrong", "dots-left"),
    ("honest", "x = 1\n", "wrong", "no-function"),
]
