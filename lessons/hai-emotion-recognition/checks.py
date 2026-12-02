# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-emotion-recognition: count counts how often the words of each emotion in a word list appear
in a text, and raised gives the minutes in which the heart beats more than 20 beats above its resting rate.

Sources, read for this lesson:
- Picard, Affective Computing, MIT Press 1997, Introduction, p. 3, read on a PDF of the introduction hosted for a
  course at the University of Waterloo: "In this book I will lay a foundation and construct a framework for what I
  call "affective computing," computing that relates to, arises from, or deliberately influences emotions." The
  abstract of MIT Media Lab Perceptual Computing Section Technical Report No. 321 uses the same words.
- Picard, Vyzas and Healey, "Toward machine emotional intelligence: Analysis of affective physiological state", IEEE
  Transactions on Pattern Analysis and Machine Intelligence 23(10), 1175-1191, 2001, DOI 10.1109/34.954607, abstract
  read on the MIT Media Lab report page (TR 536): "collect a large set of data from a subject trying to elicit and
  experience each of eight emotional states" "daily, over multiple weeks."; "81% recognition accuracy on eight classes
  of emotion, including neutral"; "the features of different emotions on the same day tend to cluster more tightly
  than do the features of the same emotion on different days." The MIT Affective Computing data page (Eight-Emotion
  Sentics Data): "The four physiological signals are: blood volume pulse, electromyogram, respiration and skin
  conductance."; "The eight states (from the Clynes sentograph protocol) are: neutral, anger, hate, grief, love,
  romantic love, joy, and reverence."; "taken once a day, in a session lasting around 25 minutes, for over twenty days
  of recordings." With eight classes, a random guess is right one time in eight: the course's arithmetic.
- Mohammad and Turney, "Crowdsourcing a word-emotion association lexicon", Computational Intelligence 29(3), 436-465,
  2013, and the page of the NRC Emotion Lexicon on saifmohammad.com: "The NRC Emotion Lexicon is a list of English
  words and their associations with eight basic emotions (anger, fear, anticipation, trust, surprise, sadness, joy,
  and disgust) and two sentiments (negative and positive)."; "The annotations were manually done by crowdsourcing.";
  "14,182 unigrams (words)"; "The lexicon mentioned in this page can be used freely for non-commercial research and
  educational purposes."; "Do not redistribute the data." The lesson ships none of it, and uses a word list of its own.
- Pennebaker, Booth and Francis, the manual of LIWC2007, read on a PDF hosted by Texas Tech University: "It can only
  count words that are in its dictionaries."
- Demszky, Movshovitz-Attias, Ko, Cowen, Nemade and Ravi, "GoEmotions: A Dataset of Fine-Grained Emotions", ACL 2020,
  4040-4054, DOI 10.18653/v1/2020.acl-main.372, read on arXiv: "58k English Reddit comments, labeled for 27 emotion
  categories or Neutral"; 58,009 examples and 82 raters; "We assigned three raters to each example."; "All raters are
  native English speakers from India."; "Most of the examples (83%) have a single emotion label and have at least two
  raters agreeing on a single label (94%)."
- Troiano, Padó and Klinger, "Crowdsourcing and Validating Event-focused Emotion Corpora for German and English", ACL
  2019, 4005-4011, DOI 10.18653/v1/P19-1391, read on arXiv: writers were asked "to produce a textual description of an
  event in which they felt that emotion."; "The task was to choose the emotion the original author most likely felt
  during the described event."; "Each description was judged by 5 annotators."; 1001 English descriptions; "half of
  the descriptions show perfect intersubjective validity (=5): 505 for German, 499 for English"; in Table 2, at least
  three of the five readers chose the writer's emotion for 782 English texts, and at least one for 927.
- Regulation (EU) 2024/1689, the AI Act, read on EUR-Lex and on the AI Act Service Desk of the European Commission
  (consolidated text of 27 July 2026; the amending Regulation (EU) 2026/1744 leaves point (f) as it was): Article
  5(1)(f) prohibits "the placing on the market, the putting into service for this specific purpose, or the use of AI
  systems to infer emotions of a natural person in the areas of workplace and education institutions, except where the
  use of the AI system is intended to be put in place or into the market for medical or safety reasons;". Article
  3(39): "'emotion recognition system' means an AI system for the purpose of identifying or inferring emotions or
  intentions of natural persons on the basis of their biometric data;". Article 113(a): Chapters I and II apply from 2
  February 2025. Recital 44: "There are serious concerns about the scientific basis of AI systems aiming to identify or
  infer emotions, particularly as expression of emotions vary considerably across cultures and situations, and even
  within a single individual." and "That prohibition should not cover AI systems placed on the market strictly for
  medical or safety reasons, such as systems intended for therapeutical use." The Commission's guidelines on prohibited
  AI practices, C(2025) 884 final, 4 February 2025, were read only in summaries: the Future of Privacy Forum (24 March
  2026) writes that "inferring emotions from a written text does not fall within the scope of the prohibition", and CMS
  (10 February 2025) lists "AI systems inferring emotions from written text and not based on biometric data" among what
  falls outside it. Checked on 1 December 2026; this is not legal advice.

The word list of twelve words, the six messages to the chat of a web shop, the half hour of heart rate with its
resting rate of 65, the margin of 20 beats, the sentence of the worked example and the systems of Exercise 3 are made
up by the course. Everything that comes from the learner's code and goes into a picture is shown as numbers or passed
through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-emotion-recognition"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def count(text, words):
    counts = {}
    for word in text.split():
        clean = word.lower().strip(".,!?")
        if clean in words:
            emotion = words[clean]
            counts[emotion] = counts.get(emotion, 0) + 1
    return counts


def raised(beats, rest):
    minutes = []
    for i in range(len(beats)):
        if beats[i] > rest + 20:
            minutes.append(i)
    return minutes


# a made-up word list: twelve words, each with the emotion it stands for
WORDS = {"happy": "joy", "glad": "joy", "love": "joy",
         "angry": "anger", "hate": "anger", "furious": "anger",
         "afraid": "fear", "scared": "fear", "worried": "fear",
         "sad": "sadness", "lonely": "sadness", "cry": "sadness"}
# six made-up messages to a shop's chat
MESSAGES = ["Happy birthday! I love it.",
            "I am not happy with this order.",
            "I hate waiting. So angry!",
            "Scared? No, I am glad it worked.",
            "I could cry, best day ever!",
            "Worried about the exam, and a bit lonely."]
# the messages where the word list is wrong: a negation, a question that says no, and tears of joy
TRICKY = [1, 3, 4]
# a made-up half hour of heart rate, one number a minute, and the resting rate of the same person
REST = 65
MARGIN = 20
DAY = [66, 64, 67, 65, 92, 104, 110, 98, 80, 72, 68, 66, 65, 101, 96, 88, 75, 69, 66, 67, 66, 64, 87, 93, 90, 86,
       85, 70, 67, 66]
# what happened in that half hour: the first and last minute of each moment
EVENTS = {"stairs": (4, 7), "fright": (13, 15), "sad": (18, 18), "news": (22, 25)}
EXAMPLE = "So happy, so glad!"


def numbers() -> dict:
    """The numbers the lesson's text names."""
    per = [count(m, WORDS) for m in MESSAGES]
    total = {}
    for c in per:
        for k, v in c.items():
            total[k] = total.get(k, 0) + v
    up = raised(DAY, REST)
    return {
        "per": per,
        "total": total,
        "found": sum(total.values()),
        "raised": up,
        "stretches": [[i for i in up if a <= i <= b] for a, b in EVENTS.values()],
        "at_bar": [i for i, b in enumerate(DAY) if b == REST + MARGIN],
        "example": [(w, w.lower(), w.strip(".,!?")) for w in EXAMPLE.split()],
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:600px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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




# ======== the picture of the idea =====================================================================================

IDEA_TEXT = {
    "en": {
        "title": "Emotion recognition: signals in, a guess out",
        "caption": "the inputs never hold what the person really feels",
        "sources": [("text", "words in a message"), ("voice", "pitch and loudness"), ("body", "heart rate and skin")],
        "system": ("emotion", "recognition"),
        "out": ("a guess:", "angry?"),
        "alt": "Three boxes on the left, text with words in a message, voice with pitch and loudness, and body with "
               "heart rate and skin, each have an arrow to a box in the middle, emotion recognition. An arrow goes "
               "from there to a box on the right: a guess, angry?",
    },
    "nl": {
        "title": "Emotieherkenning: signalen erin, een gok eruit",
        "caption": "de invoer bevat nooit wat iemand echt voelt",
        "sources": [("tekst", "woorden in een bericht"), ("stem", "toonhoogte en volume"),
                    ("lichaam", "hartslag en huid")],
        "system": ("emotie-", "herkenning"),
        "out": ("een gok:", "boos?"),
        "alt": "Drie vakken links, tekst met woorden in een bericht, stem met toonhoogte en volume, en lichaam met "
               "hartslag en huid, hebben elk een pijl naar een vak in het midden, emotieherkenning. Van daar gaat een "
               "pijl naar een vak rechts: een gok, boos?",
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
    """Three kinds of signal, each an arrow to emotion recognition, and an arrow from there to a guess: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2)]
    top, box_w, box_h, gap = 34.0, 98.0, 34.0, 6.0
    mid_y = top + 1.5 * box_h + gap
    for i, (name, gloss) in enumerate(w["sources"]):
        y = top + i * (box_h + gap)
        parts += [_rect(8, y, box_w, box_h, "none", ink3), _t(14, y + 14, name, 6.8, 700, ink),
                  _t(14, y + 25, gloss, 6.0, 500, ink2)]
        parts += _arrow(8 + box_w + 2, y + box_h / 2, 140, mid_y, ink3)
    parts += [_rect(140, mid_y - 20, 80, 40, "none", ink),
              _t(180, mid_y - 3, w["system"][0], 6.8, 700, ink, "middle"),
              _t(180, mid_y + 8, w["system"][1], 6.8, 700, ink, "middle")]
    parts += _arrow(222, mid_y, 240, mid_y, ink3)
    parts += [_rect(240, mid_y - 20, 82, 40, "none", ink3),
              _t(281, mid_y - 3, w["out"][0], 6.2, 500, ink2, "middle"),
              _t(281, mid_y + 9, w["out"][1], 7.0, 700, ink, "middle")]
    return _svg(top + 3 * box_h + 2 * gap + 8, w["alt"], parts)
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
        "count": {
            "title": "Your count() on six messages",
            "intro": "Six made-up messages to the chat of a web shop, and a made-up word list of twelve words. The "
                     "bold words are in the list. On the right is what your `count` gives for each message.",
            "none": "Your `count` does not give a dictionary of whole numbers for each message yet, so there is "
                    "nothing to draw.",
            "right": "Right: the word list finds 10 emotion words in six messages. But message 2 is not happy, "
                     "message 4 is not scared, and message 5 cries for joy. Would a reader give these counts?",
            "nothing": "Your `count` finds no word in any message, so `clean` is never one of the words of the list. "
                       "Do you call the methods on `word`, with brackets?",
            "case": "Your `count` misses `Happy`, `Scared` and `Worried`: words with a capital. What makes `Happy` the "
                    "same word as `happy`?",
            "punct": "Your `count` misses every word with a comma or a mark at its end, such as `angry!` and `cry,`. "
                     "What takes the punctuation off a word?",
            "some": "Your `count` takes off the full stop, but misses `angry!`, `Scared?` and `cry,`. Which characters "
                    "should go?",
            "off": "Some of your counts differ from the course's counts, written below them. Which words of the "
                   "message are in the list?",
            "elsewhere": "Right for the six messages, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "raised": {
            "title": "Your raised() on half an hour of heart rate",
            "intro": "A made-up half hour of heart rate, one number a minute, of someone whose heart beats 65 times "
                     "a minute at rest. The line at 85 is the resting rate plus 20. Each dot is a minute that your "
                     "`raised` gives, and below is what happened in that half hour.",
            "none": "Your `raised` does not give a list of minutes from 0 to 29 yet, so there is nothing to draw.",
            "right": "Right: 11 minutes in three stretches, for the stairs, a fright and good news. The sad news at "
                     "minute 18 does not raise the heart rate at all. Could the heart rate alone tell the fright "
                     "from the good news?",
            "equal": "Your `raised` also gives minute 26, where the heart beats exactly 85: 20 above the rest, and "
                     "not more. Is 85 more than 85?",
            "fixed": "Your `raised` gives every minute: it compares each heart rate with 20. Where does the resting "
                     "rate come in?",
            "rest": "Your `raised` gives every minute above 65, even one beat above it. How far above the resting "
                    "rate should the heart rate be?",
            "index": "Your `raised` gives no minute at all: it compares the number of the minute, and not the heart "
                     "rate. Where is the heart rate of minute `i`?",
            "off": "Some of your minutes differ from the course's minutes, drawn as dashed rings. Which minutes lie "
                   "above the line?",
            "elsewhere": "Right for the half hour, but not on the other cases of the check. What does the check say?",
        },
        "reader": {1: "a reader: not happy at all", 3: "a reader: not scared", 4: "a reader: tears of joy"},
        "events": {"stairs": "stairs", "fright": "a fright", "sad": "sad news", "news": "good news"},
        "nothing": "nothing",
        "rest": "rest 65",
        "bar": "rest + 20",
        "minute": "minute",
        "yours": {"count": "your count()", "raised": "your raised()"},
        "course": "course",
        "alt_count": "your count gives: {rows}",
        "alt_raised": "your raised gives the minutes: {rows}",
    },
    "nl": {
        "count": {
            "title": "Je count() op zes berichten",
            "intro": "Zes verzonnen berichten aan de chat van een webwinkel, en een verzonnen woordenlijst van twaalf "
                     "woorden. De vette woorden staan in de lijst. Rechts staat wat je `count` bij elk bericht geeft.",
            "none": "Je `count` geeft nog geen dictionary van gehele getallen bij elk bericht, dus er is niets te "
                    "tekenen.",
            "right": "Goed: de woordenlijst vindt 10 emotiewoorden in zes berichten. Maar bericht 2 is niet blij, "
                     "bericht 4 is niet bang, en bericht 5 huilt van geluk. Zou een lezer deze tellingen geven?",
            "nothing": "Je `count` vindt in geen enkel bericht een woord, dus `clean` is nooit een van de woorden van "
                       "de lijst. Roep je de methods aan op `word`, met haakjes?",
            "case": "Je `count` mist `Happy`, `Scared` en `Worried`: woorden met een hoofdletter. Wat maakt `Happy` "
                    "hetzelfde woord als `happy`?",
            "punct": "Je `count` mist elk woord met een komma of een teken aan het eind, zoals `angry!` en `cry,`. "
                     "Wat haalt de leestekens van een woord af?",
            "some": "Je `count` haalt de punt eraf, maar mist `angry!`, `Scared?` en `cry,`. Welke tekens moeten "
                    "eraf?",
            "off": "Sommige tellingen wijken af van de tellingen van de course, telkens eronder. Welke woorden van "
                   "het bericht staan in de lijst?",
            "elsewhere": "Goed voor de zes berichten, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "raised": {
            "title": "Je raised() op een halfuur hartslag",
            "intro": "Een verzonnen halfuur hartslag, één getal per minuut, van iemand met een hartslag van 65 per "
                     "minuut in rust. De lijn bij 85 is de rusthartslag plus 20. Elke stip is een minuut die je "
                     "`raised` geeft, en onderaan staat wat er in dat halfuur gebeurde.",
            "none": "Je `raised` geeft nog geen lijst van minuten van 0 tot 29, dus er is niets te tekenen.",
            "right": "Goed: 11 minuten in drie stukken, bij de trap, een schrik en goed nieuws. Het verdrietige "
                     "nieuws in minuut 18 verhoogt de hartslag helemaal niet. Kan de hartslag alleen de schrik "
                     "onderscheiden van het goede nieuws?",
            "equal": "Je `raised` geeft ook minuut 26, waarin het hart precies 85 keer slaat: 20 boven de rust, en "
                     "niet meer. Is 85 meer dan 85?",
            "fixed": "Je `raised` geeft elke minuut: je functie vergelijkt elke hartslag met 20. Waar komt de "
                     "rusthartslag in je vergelijking?",
            "rest": "Je `raised` geeft elke minuut boven 65, zelfs één slag erboven. Hoe ver boven de rusthartslag "
                    "moet de hartslag zijn?",
            "index": "Je `raised` geeft geen enkele minuut: je functie vergelijkt het nummer van de minuut, en niet "
                     "de hartslag. Waar staat de hartslag van minuut `i`?",
            "off": "Sommige minuten wijken af van de minuten van de course, getekend als gestippelde ringen. Welke "
                   "minuten liggen boven de lijn?",
            "elsewhere": "Goed voor het halfuur, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "reader": {1: "een lezer: helemaal niet blij", 3: "een lezer: niet bang", 4: "een lezer: tranen van geluk"},
        "events": {"stairs": "trap", "fright": "schrik", "sad": "verdrietig nieuws", "news": "goed nieuws"},
        "nothing": "niets",
        "rest": "rust 65",
        "bar": "rust + 20",
        "minute": "minuut",
        "yours": {"count": "je count()", "raised": "je raised()"},
        "course": "course",
        "alt_count": "je count geeft: {rows}",
        "alt_raised": "je raised geeft de minuten: {rows}",
    },
}


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _whole(v) -> bool:
    return type(v) is int


def _ringed(text_svg: str) -> str:
    """A label with a ring of the page's color around its letters, so that it stays readable over a line."""
    return text_svg.replace(";fill:", ";paint-order:stroke;stroke:var(--ea-page);stroke-width:2.5px;fill:", 1)


def _dot(x: float, y: float, r: float, fill: str, stroke: str = "none") -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{fill};stroke:{stroke};stroke-width:1"/>'


def _counts_text(counts: dict, lang: str) -> str:
    """A count as the picture writes it: joy 2, and nothing for an empty one; at most 34 characters."""
    if not counts:
        return YOURS_TEXT[lang]["nothing"]
    text_ = ", ".join(f"{k} {counts[k]}" for k in sorted(counts, key=str))
    return text_ if len(text_) <= 34 else text_[:33] + "…"


def _message(x: float, y: float, message: str) -> str:
    """A message with the words of the word list in bold ink, and the other words in the second ink."""
    spans = []
    for word in message.split():
        found = word.lower().strip(".,!?") in WORDS
        style = "font-weight:700;fill:var(--ea-ink)" if found else "font-weight:400;fill:var(--ea-ink-2)"
        spans.append(f'<tspan style="{style}">{html.escape(word)}</tspan>')
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="start" style="font-size:6.6px">'
            + " ".join(spans) + "</text>")


def count_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["count"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(m, dict(WORDS)) for m in MESSAGES])
    if type(got) is not list or not all(type(c) is dict and all(_whole(v) and v >= 0 for v in c.values())
                                        for c in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [count(m, WORDS) for m in MESSAGES]
    differs = [g != c for g, c in zip(got, want)]
    off = any(differs)
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(322, 10, words_["yours"]["count"], 6.3, 700, loss if off else pred, "end")]
    rows = []
    for i, m in enumerate(MESSAGES):
        y = 26 + 28 * i
        parts += [_t(8, y, f"{i + 1}", 6.0, 700, ink3), _message(18, y, m)]
        if i in words_["reader"]:
            parts.append(_t(18, y + 9, words_["reader"][i], 5.6, 500, ink3))
        parts.append(_t(322, y, _counts_text(got[i], lang), 6.4, 700, loss if differs[i] else pred, "end"))
        if differs[i]:
            parts.append(_t(322, y + 9, f'{words_["course"]}: {_counts_text(want[i], lang)}', 5.8, 500, ink2, "end"))
        rows.append(f"{i + 1}: {_counts_text(got[i], lang)}")

    def like(make):
        return off and got == [count_with(m, make) for m in MESSAGES]

    note = (_note(w["nothing"], _LOSS_UI) if off and not any(got) else
            _note(w["case"], _LOSS_UI) if like(lambda word: word.strip(".,!?")) else
            _note(w["punct"], _LOSS_UI) if like(lambda word: word.lower()) else
            _note(w["some"], _LOSS_UI) if like(lambda word: word.lower().strip(".")) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, count) else _note(w["right"]))
    alt = words_["alt_count"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(26 + 28 * len(MESSAGES) - 6, alt, parts) + note,
                        alt=w["title"])


def count_with(message: str, clean) -> dict:
    """The count of a message with another way to clean a word: for a known mistake."""
    counts = {}
    for word in message.split():
        if clean(word) in WORDS:
            counts[WORDS[clean(word)]] = counts.get(WORDS[clean(word)], 0) + 1
    return counts


_X0, _X1, _Y0, _Y1 = 34.0, 318.0, 128.0, 34.0   # where minute 0 and 29, and 56 and 114 beats, are drawn
_LOW, _HIGH = 56.0, 114.0


def _mx(i: float) -> float:
    return _X0 + (_X1 - _X0) * i / (len(DAY) - 1)


def _by(b: float) -> float:
    return _Y0 - (_Y0 - _Y1) * (min(max(b, _LOW), _HIGH) - _LOW) / (_HIGH - _LOW)


def raised_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["raised"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(list(DAY), REST))
    if type(got) is not list or not all(_whole(i) and 0 <= i < len(DAY) for i in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = raised(DAY, REST)
    mine = sorted(set(got))
    off = mine != want
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["raised"], 6.3, 700, loss if off else pred, "end")]
    for b in (60, 80, 100):
        parts.append(_t(_X0 - 5, _by(b) + 2.2, str(b), 5.8, 600, ink2, "end"))
    for i in (0, 10, 20):
        parts.append(_t(_mx(i), _Y0 + 9, str(i), 5.8, 600, ink2, "middle"))
    parts += [_t(_X1, _Y0 + 9, words_["minute"], 5.8, 600, ink2, "end"),
              _line(_X0, _Y0, _X1, _Y0, ink3, 0.5),
              _line(_X0, _by(REST), _X1, _by(REST), ink3, 0.5),
              _line(_X0, _by(REST + MARGIN), _X1, _by(REST + MARGIN), ink3, 0.9),
              _ringed(_t(_X0 + 2, _by(REST) + 7.5, words_["rest"], 5.8, 600, ink2)),
              _ringed(_t(_X0 + 2, _by(REST + MARGIN) - 3, words_["bar"], 5.8, 600, ink2))]
    points = " ".join(f"{_mx(i):.1f},{_by(b):.1f}" for i, b in enumerate(DAY))
    parts.append(f'<polyline points="{points}" style="fill:none;stroke:var(--ea-ink-2);stroke-width:1.1"/>')
    for i in want:
        if i not in mine:
            parts.append(_dot(_mx(i), _by(DAY[i]), 4.2, "none", ink).replace(
                "stroke-width:1", "stroke-width:1;stroke-dasharray:2 1.5"))
    for i in mine:
        parts.append(_dot(_mx(i), _by(DAY[i]), 2.6, pred if i in want else loss))
    y = _Y0 + 20
    for k, (a, b) in EVENTS.items():
        row = y + (10 if k == "sad" else 0)
        parts += [_line(_mx(a), y - 5, _mx(b), y - 5, ink, 1.2), _line(_mx(a), y - 7, _mx(a), y - 3, ink, 1.0),
                  _line(_mx(b), y - 7, _mx(b), y - 3, ink, 1.0),
                  _t((_mx(a) + _mx(b)) / 2, row + 4, words_["events"][k], 6.0, 600, ink, "middle")]
    every = set(range(len(DAY)))

    def like(make):
        return off and mine == [i for i in sorted(every) if make(i, DAY[i])]

    note = (_note(w["equal"], _LOSS_UI) if like(lambda i, b: b >= REST + MARGIN) else
            _note(w["fixed"], _LOSS_UI) if like(lambda i, b: b > MARGIN) else
            _note(w["rest"], _LOSS_UI) if like(lambda i, b: b > REST) else
            _note(w["index"], _LOSS_UI) if off and not mine else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, raised) else _note(w["right"]))
    alt = words_["alt_raised"].format(rows=", ".join(str(i) for i in mine) or "-")
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 18, alt, parts) + note, alt=w["title"])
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

# ======== the exercises ===============================================================================================

def _shown(v) -> str:
    """A value in a check message: a list, dict or text as the lesson writes code, and anything else as Python writes
    it."""
    if type(v) in (dict, list, str):
        return check._as_code(v)
    return check._as_python(v)


# exercise 1: count, how often each emotion's words appear in a text
def _ct(fill: str) -> str:
    return ("def count(text, words):\n    counts = {}\n    for word in text.split():\n"
            f"        clean = {fill}\n        if clean in words:\n            emotion = words[clean]\n"
            "            counts[emotion] = counts.get(emotion, 0) + 1\n    return counts\n")


_CT_START = _ct("...")
_CT = _ct('word.lower().strip(".,!?")')
_CT_CASE = _ct('word.strip(".,!?")')
_CT_PUNCT = _ct("word.lower()")
_CT_SOME = _ct('word.lower().strip(".")')
_CT_BRACKETS = _ct("word.lower")


# exercise 2: raised, the minutes in which the heart beats more than 20 beats above its resting rate
def _rs(fill: str) -> str:
    return ("def raised(beats, rest):\n    minutes = []\n    for i in range(len(beats)):\n"
            f"        if {fill}:\n            minutes.append(i)\n    return minutes\n")


_RS_START = _rs("...")
_RS = _rs("beats[i] > rest + 20")
_RS_EQUAL = _rs("beats[i] >= rest + 20")
_RS_FIXED = _rs("beats[i] > 20")
_RS_REST = _rs("beats[i] > rest")
_RS_INDEX = _rs("i > rest + 20")

# In the visible cases of count, every word is in lower case, so that a function that leaves the capitals gives the
# same; the hidden cases have capitals, question marks, and the six messages of the picture.
# In the visible cases of raised, no heart rate lies exactly 20 above the resting rate; the hidden cases have such
# minutes, among them minute 26 of the half hour of the picture.
_CT_VISIBLE = [("so happy, so glad!", {"happy": "joy", "glad": "joy"}),
               ("i hate it. so angry, so sad.", {"hate": "anger", "angry": "anger", "sad": "sadness"}),
               ("not scared at all", {"scared": "fear"})]
_RS_VISIBLE = [([70, 95, 88, 100], 70), ([60, 60, 85], 60), ([75, 80], 75)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "count": FunctionBox(
        name="count",
        function="count",
        start=_CT_START,
        solution=_CT,
        visible=_CT_VISIBLE,
        hidden=[(m, dict(WORDS)) for m in MESSAGES] + [
            ("", dict(WORDS)), ("calm and fine", dict(WORDS)), ("Sad, so sad.", {"sad": "sadness"}),
            ("HATE? hate!", {"hate": "anger"}), ("Glad. Glad, glad?", {"glad": "joy", "sad": "sadness"})],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=count_picture,
        mistakes=[
            Mistake("punct", wrong=_CT_PUNCT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function misses every word with a "
                       "comma or a mark at its end. What takes the punctuation off a word?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie mist elk woord met een komma of "
                       "een teken aan het eind. Wat haalt de leestekens van een woord af?"),
            Mistake("some", wrong=_CT_SOME,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function takes off the full stop, "
                       "but misses words that end in a comma, a question mark or an exclamation mark. Which "
                       "characters should go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie haalt de punt eraf, maar mist "
                       "woorden die eindigen op een komma, een vraagteken of een uitroepteken. Welke tekens moeten "
                       "eraf?"),
            Mistake("brackets", wrong=_CT_BRACKETS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function finds no word at all, "
                       "so `clean` is never one of the words of the list. Do you call the methods on `word`, with "
                       "brackets?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vindt helemaal geen woord, "
                       "dus `clean` is nooit een van de woorden van de lijst. Roep je de methods aan op `word`, met "
                       "haakjes?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the word as the word list writes it: in lower case, without "
                            "punctuation at its ends.",
                      "nl": "Vervang de `...` door het woord zoals de woordenlijst het schrijft: in kleine letters, "
                            "zonder leestekens aan de uiteinden."},
            "arguments": _args_text("text, words", {"en": "a text and a word list",
                                                    "nl": "een tekst en een woordenlijst"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is `clean` one word, in lower case, "
                            "without `.,!?` at its ends?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is `clean` één woord, in kleine "
                            "letters, zonder `.,!?` aan de uiteinden?"},
            "almost": {"en": "Right for the cases the check shows first, in which every word is in lower case. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. What makes Happy the same word as "
                             "happy?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elk woord in kleine "
                             "letters staat. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat maakt "
                             "`Happy` hetzelfde woord als `happy`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which counts would a reader not give?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke tellingen zou een lezer niet "
                              "geven?"},
        },
    ),
    "raised": FunctionBox(
        name="raised",
        function="raised",
        start=_RS_START,
        solution=_RS,
        visible=_RS_VISIBLE,
        hidden=[(list(DAY), REST), ([65, 90, 80], 65), ([90, 91], 70), ([], 60), ([120, 50, 121], 100),
                ([85, 85, 86], 65)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=raised_picture,
        mistakes=[
            Mistake("fixed", wrong=_RS_FIXED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares each heart rate "
                       "with 20, so every minute counts. Where does the resting rate come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt elke hartslag met "
                       "20, en zo telt elke minuut. Waar komt de rusthartslag in je vergelijking?"),
            Mistake("rest", wrong=_RS_REST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts every minute above "
                       "the resting rate, even one beat above it. How far above the resting rate should it be?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt elke minuut boven de "
                       "rusthartslag, zelfs één slag erboven. Hoe ver boven de rusthartslag moet de hartslag zijn?"),
            Mistake("index", wrong=_RS_INDEX,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares the number of "
                       "the minute, `i`, and not the heart rate in that minute. Where is the heart rate of minute "
                       "`i`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt het nummer van de "
                       "minuut, `i`, en niet de hartslag. Waar staat de hartslag van minuut `i`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a comparison: the heart rate in minute `i` lies more than 20 "
                            "above `rest`.",
                      "nl": "Vervang de `...` door een vergelijking: de hartslag in minuut `i` ligt meer dan 20 "
                            "boven `rest`."},
            "arguments": _args_text("beats, rest", {"en": "a list of heart rates and a resting rate",
                                                    "nl": "een lijst van hartslagen en een rusthartslag"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Do you compare `beats[i]` with the "
                            "resting rate plus 20?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vergelijk je `beats[i]` met de "
                            "rusthartslag plus 20?"},
            "almost": {"en": "Right for the cases the check shows first, in which no heart rate lies exactly 20 "
                             "above the resting rate. But `{call}` gives `{got}`, and it should give `{want}`. Does "
                             "a heart rate of exactly 20 above count as more than 20 above?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen hartslag precies "
                             "20 boven de rusthartslag ligt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. "
                             "Telt een hartslag van precies 20 erboven als meer dan 20 erboven?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which raised minutes were an emotion?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke verhoogde minuten waren een "
                              "emotie?"},
        },
    ),
}

# The lesson is done when these are correct. "ban" is the choice question at the end.
REQUIRED = ["count", "raised", "ban"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("count", _CT_START, "empty", None),
    ("count", "", "empty", None),
    ("count", _CT, "correct", None),
    ("count", _ct('word.strip(".,!?").lower()'), "correct", None),
    ("count", _ct('word.lower().strip("?!,.")'), "correct", None),
    ("count", _ct('word.lower().strip(".").strip(",").strip("!").strip("?")'), "correct", None),
    ("count", _CT_PUNCT, "wrong", "punct"),
    ("count", _ct("word.lower().strip()"), "wrong", "punct"),
    ("count", _CT_SOME, "wrong", "some"),
    ("count", _ct('word.strip(".").lower()'), "wrong", "some"),
    ("count", _CT_BRACKETS, "wrong", "brackets"),
    ("count", _ct("text.lower()"), "wrong", "brackets"),
    ("count", _CT_CASE, "almost", None),
    ("count", _ct('word.strip("!?.,")'), "almost", None),
    ("count", _ct('word.upper().strip(".,!?")'), "wrong", "brackets"),
    ("count", _ct('word.lower().strip(",")'), "wrong", None),
    ("count", _ct('word.lower().strip(".,!?"'), "error", None),
    ("count", _CT.replace("def count(text, words):", "def count(text):"), "error", "arguments"),
    ("count", _CT.replace("    return counts", "    if counts == -1:\n        return counts"), "wrong", "unreached"),
    ("count", _CT.replace("    return counts", "    found = counts"), "wrong", "no-return"),
    ("count", _CT.replace("    return counts", "    print(counts)"), "wrong", "prints"),
    ("count", _CT.replace("    return counts", "    more = ...\n    return counts"), "wrong", "dots-left"),
    ("count", "x = 1\n", "wrong", "no-function"),
    ("raised", _RS_START, "empty", None),
    ("raised", "", "empty", None),
    ("raised", _RS, "correct", None),
    ("raised", _rs("beats[i] - rest > 20"), "correct", None),
    ("raised", _rs("rest + 20 < beats[i]"), "correct", None),
    ("raised", _rs("beats[i] >= rest + 21"), "correct", None),
    ("raised", _RS_FIXED, "wrong", "fixed"),
    ("raised", _rs("beats[i] > 20.0"), "wrong", "fixed"),
    ("raised", _RS_REST, "wrong", "rest"),
    ("raised", _rs("beats[i] - rest > 0"), "wrong", "rest"),
    ("raised", _RS_INDEX, "wrong", "index"),
    ("raised", _rs("i - rest > 20"), "wrong", "index"),
    ("raised", _RS_EQUAL, "almost", None),
    ("raised", _rs("beats[i] - rest >= 20"), "almost", None),
    ("raised", _rs("beats[i] < rest + 20"), "wrong", None),
    ("raised", _rs("beats[i] > rest + 20)"), "error", None),
    ("raised", _RS.replace("def raised(beats, rest):", "def raised(beats):"), "error", "arguments"),
    ("raised", _RS.replace("    return minutes", "    if minutes == -1:\n        return minutes"), "wrong",
     "unreached"),
    ("raised", _RS.replace("    return minutes", "    found = minutes"), "wrong", "no-return"),
    ("raised", _RS.replace("    return minutes", "    print(minutes)"), "wrong", "prints"),
    ("raised", _RS.replace("    return minutes", "    more = ...\n    return minutes"), "wrong", "dots-left"),
    ("raised", "x = 1\n", "wrong", "no-function"),
]
