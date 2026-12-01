# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-emotion-theories: place moves a rating of valence and arousal, each from 1 to 9, to a point
on a plane from -1 to 1, and nearest gives the emotion word whose point lies closest to a new point.

Sources, read for this lesson:
- Ekman, "An argument for basic emotions", Cognition and Emotion 6(3-4), 169-200, 1992, DOI 10.1080/02699939208411068,
  read on a PDF of the article hosted by a lab at UCLA: "Most of my presentation will describe nine characteristics of
  the emotions of anger, fear, sadness, enjoyment, disgust, and surprise."; "There is robust, consistent evidence of a
  distinctive, universal facial expression for anger, fear, enjoyment, sadness, and disgust."; "The evidence for a
  unique facial expression for surprise and contempt is not as firm."; on the word basic: "emotions evolved for their
  adaptive value in dealing with fundamental life-tasks."
- Ekman and Friesen, "Constants across cultures in the face and emotion", Journal of Personality and Social Psychology
  17(2), 124-129, 1971, DOI 10.1037/h0030377: only the reference was read; the lesson describes the study in Ekman's
  own later words. Ekman, "Facial expression and emotion", American Psychologist, April 1993, 384-392, read on a PDF
  hosted by the same lab: "We (Ekman & Friesen, 1971) extended the findings to a preliterate culture in New Guinea,
  whose members could not have learned the meaning of expressions from exposure to media depictions of emotion."
  Ekman, Cross-Cultural Communication Through Nonverbal Behavior, final technical report AFOSR-TR-72-0478, 1972, read on
  apps.dtic.mil: "The same muscular movements are related to the same emotions for all mankind."
- Russell, "A circumplex model of affect", Journal of Personality and Social Psychology 39(6), 1161-1178, 1980, DOI
  10.1037/h0077714, read on a scan: 28 emotion words; "affective concepts fall in a circle in the following order:
  pleasure (0°), excitement (45°), arousal (90°), distress (135°), displeasure (180°), depression (225°), sleepiness
  (270°), and relaxation (315°)."; "The horizontal (east-west) dimension in this spatial metaphor is the
  pleasure-displeasure dimension, and the vertical (north-south) dimension is arousal-sleep."; "Figure 2 shows that all
  28 terms fell meaningfully along the circle."
- Warriner, Kuperman and Brysbaert, "Norms of valence, arousal, and dominance for 13,915 English lemmas", Behavior
  Research Methods 45(4), 1191-1207, 2013, DOI 10.3758/s13428-012-0314-x, read on the authors' post-print: "valence
  (the pleasantness of a stimulus), arousal (the intensity of emotion provoked by a stimulus)"; 13,915 words; "A total
  of 1,827 responders contributed to this final data set"; the scale runs from 1 to 9. The lesson uses none of their
  data: no license for it was found.
- Barrett, "The theory of constructed emotion: an active inference account of interoception and categorization",
  Social Cognitive and Affective Neuroscience 12(1), 1-23, 2017, DOI 10.1093/scan/nsw154, abstract read on a library
  record: "The answer is a brain-based, computational account called the theory of constructed emotion." Barrett in an
  interview in the APS Observer, "Sharing a Shift in Emotion Science", 31 March 2017: "Scowls in anger, pouts in
  sadness, widened eyes in fear, and so on, are stereotypes that were stipulated by scientists, not discovered by
  them." Barrett's own site, on the book How Emotions Are Made (2017): "emotion is constructed in the moment, by core
  systems that interact across the whole brain, aided by a lifetime of learning."
- Gendron, Roberson, van der Vyver and Barrett, "Perceptions of emotion from facial expressions are not culturally
  universal: Evidence from a remote culture", Emotion 14(2), 251-262, 2014, DOI 10.1037/a0036052, read on the PDF on
  the lab's site: 54 Himba of Namibia and 67 people in the United States in the final sample sorted 36 photographs of
  posed faces; "Without cues to emotion concepts, Himba participants did not show the presumed "universal" pattern,
  whereas U.S. participants produced a pattern with presumed universal features."; "Our findings indicate that
  perceptions of emotion are not universal, but depend on cultural and conceptual contexts."
- Barrett, Adolphs, Marsella, Martinez and Pollak, "Emotional expressions reconsidered: Challenges to inferring emotion
  from human facial movements", Psychological Science in the Public Interest 20(1), 1-68, 2019, DOI
  10.1177/1529100619832930, abstract read on CaltechAUTHORS and the text on the lab's PDF: "a given configuration of
  facial movements, such as a scowl, often communicates something other than an emotional state."; over six emotion
  categories, the hypothesized face was seen in .22 of emotional events on average (.11 to .35 per category); the
  hypothesized facial configurations "are not made reliably or specifically enough to use them to infer a person's
  emotional state." The press release of the Association for Psychological Science, 18 July 2019, read on
  psych.wisc.edu, quotes Barrett: "People scowl when angry, on average, approximately 25 percent of the time, but they
  move their faces in other meaningful ways when angry," and the authors: "It is not possible to confidently infer
  happiness from a smile, anger from a scowl or sadness from a frown," (both sentences go on).

The ratings of the seven emotion words, the mood diary with its five entries, the three words of the worked example and
the app of Exercise 3 are made up by the course. Everything that comes from the learner's code and goes into a picture
is shown as numbers or passed through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-emotion-theories"
LANGS = ("en", "nl")


# ======== the course's functions and the made-up data =====================================================================

def place(rating):
    valence = rating[0]
    arousal = rating[1]
    return [(valence - 5) / 4, (arousal - 5) / 4]


def nearest(point, spots):
    best = ""
    best_d = 99
    for word, x, y in spots:
        d = ((point[0] - x) ** 2 + (point[1] - y) ** 2) ** 0.5
        if d < best_d:
            best = word
            best_d = d
    return best


LOW, MIDDLE, HIGH = 1, 5, 9
# the made-up ratings of seven emotion words by a made-up panel: [valence, arousal], each from 1 to 9
WORDS = {"excited": [8, 8], "happy": [8, 6], "calm": [7, 2], "tired": [4, 1], "sad": [2, 3], "angry": [2, 8],
         "afraid": [2, 7]}
# a made-up mood diary: on five days, someone rates how they feel, [valence, arousal], each from 1 to 9
ENTRIES = {"mon": [7, 8], "tue": [6, 3], "wed": [2, 2], "thu": [3, 7], "fri": [2, 9]}
# the three made-up words of the worked example
EXAMPLE = [["excited", 8, 8], ["calm", 7, 2], ["sad", 2, 3]]


def _spots() -> list:
    """The seven words as nearest takes them: [word, x, y] on the plane from -1 to 1."""
    return [[w] + place(r) for w, r in WORDS.items()]


def _distance(a, b) -> float:
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


def numbers() -> dict:
    """The numbers the lesson's text names."""
    spots = _spots()
    thu = place(ENTRIES["thu"])
    return {
        "places": {w: place(r) for w, r in WORDS.items()},
        "entries": {k: nearest(place(r), spots) for k, r in ENTRIES.items()},
        "thu": {w: round(_distance(thu, place(WORDS[w])), 2) for w in ("afraid", "angry")},
        "fri": round(_distance(place(ENTRIES["fri"]), place(WORDS["angry"])), 2),
        "angry_afraid": _distance(place(WORDS["angry"]), place(WORDS["afraid"])),
        "example": [(v - MIDDLE, a - MIDDLE) for _, v, a in EXAMPLE],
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
        "title": "Russell's circle of emotion words (1980)",
        "caption": "28 words fell on a circle around two dimensions",
        "anchors": ["pleasure", "excitement", "arousal", "distress", "displeasure", "depression", "sleepiness",
                    "relaxation"],
        "across": "across: pleasure-displeasure, now called valence",
        "up": "up: arousal-sleep, now called arousal",
        "alt": "A circle in ink with a horizontal and a vertical axis through its center, and eight words around it, "
               "45 degrees apart: pleasure on the right, then counterclockwise excitement, arousal at the top, "
               "distress, displeasure on the left, depression, sleepiness at the bottom, and relaxation. Across: "
               "pleasure-displeasure, now called valence. Up: arousal-sleep, now called arousal.",
    },
    "nl": {
        "title": "De cirkel van emotiewoorden van Russell (1980)",
        "caption": "28 woorden vielen op een cirkel rond twee dimensies",
        "anchors": ["plezier", "opwinding", "arousal", "onrust", "onlust", "neerslachtigheid", "slaperigheid",
                    "ontspanning"],
        "across": "horizontaal: plezier-onlust, nu valentie genoemd",
        "up": "verticaal: arousal-slaap, nu arousal genoemd",
        "alt": "Een cirkel in inkt met een horizontale en een verticale as door het midden, en acht woorden eromheen, "
               "45 graden uit elkaar: plezier rechts, dan tegen de klok in opwinding, arousal bovenaan, onrust, "
               "onlust links, neerslachtigheid, slaperigheid onderaan, en ontspanning. Horizontaal: plezier-onlust, "
               "nu valentie genoemd. Verticaal: arousal-slaap, nu arousal genoemd.",
    },
}


def idea_picture(lang: str) -> str:
    """Russell's circle: eight words 45 degrees apart around two axes, ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    cx, cy, r = 165.0, 104.0, 56.0
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2),
             _line(cx - r - 12, cy, cx + r + 12, cy, ink3, 0.6), _line(cx, cy - r - 12, cx, cy + r + 12, ink3, 0.6),
             f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" style="fill:none;stroke:var(--ea-ink-2);stroke-width:1"/>']
    for k, label in enumerate(w["anchors"]):
        a = math.radians(45 * k)
        x, y = cx + r * math.cos(a), cy - r * math.sin(a)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" style="fill:{ink};stroke:none;stroke-width:1"/>')
        lx, ly = cx + (r + 7) * math.cos(a), cy - (r + 7) * math.sin(a) + 2.4
        anchor = "start" if math.cos(a) > 0.3 else "end" if math.cos(a) < -0.3 else "middle"
        if anchor == "middle":
            ly = cy - r - 6 if math.sin(a) > 0 else cy + r + 11
        parts.append(_ringed(_t(lx, ly, label, 6.5, 700, ink, anchor)))
    y = cy + r + 26
    parts += [_t(8, y, w["across"], 6.2, 500, ink2), _t(8, y + 10, w["up"], 6.2, 500, ink2)]
    return _svg(y + 14, w["alt"], parts)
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
        "place": {
            "title": "Your place() on seven emotion words",
            "intro": "The made-up ratings of seven emotion words by a made-up panel, each from 1 to 9: how pleasant "
                     "the word is, its valence, and how activated, its arousal. Each dot is where your `place` puts "
                     "a word on the plane from -1 to 1.",
            "none": "Your `place` does not give two numbers for each word yet, so there is nothing to draw.",
            "right": "Right: pleasant words lie on the right, and activated words at the top. Angry and afraid lie "
                     "close together at the top left, a quarter apart. What, besides these two numbers, tells anger "
                     "from fear?",
            "swapped": "Your valence and arousal have changed places, so calm lands at the top left, among the "
                       "unpleasant words. Which number of `rating` is the valence?",
            "nine": "Your points all lie at the top right: your function divides by 9, so 5, the middle of the "
                    "scale, lands at 0.56. Where should the middle end up?",
            "shift": "Your points lie far outside the plane: your function subtracts 5 but does not divide, so a "
                     "rating of 9 becomes 4. What turns 4 into 1?",
            "start": "Your points all lie at the top right: your function moves 1 to 0 and 9 to 1, so 5, the middle "
                     "of the scale, lands at 0.5. Where should the middle end up?",
            "flipped": "Your plane is mirrored: happy lands at the bottom left, among the unpleasant and calm words. "
                       "Which side of 5 is pleasant?",
            "odd": "Some of your points lie outside the plane from -1 to 1. What should a rating of 1 and a rating "
                   "of 9 become?",
            "off": "Some of your points differ from the course's points, drawn as dashed rings. What do you subtract, "
                   "and what do you divide by?",
            "elsewhere": "Right for the seven words, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "nearest": {
            "title": "Your nearest() on a mood diary",
            "intro": "A made-up mood diary: on five days, someone rates how they feel from 1 to 9, for valence and "
                     "for arousal. Each square is an entry on the plane, and the line goes to the word that your "
                     "`nearest` gives for it, out of the seven words of Exercise 1.",
            "none": "Your `nearest` does not give one of the seven words for each entry yet, so there is nothing to "
                    "draw.",
            "right": "Right: each entry gets the word nearest to it. Thursday lands on afraid and Friday on angry, "
                     "two words a quarter apart on the plane. Would two numbers in a diary tell you which of the two "
                     "someone felt?",
            "valence": "Your distance looks only at the valence, so Monday gets calm: as pleasant as Monday, but far "
                       "less activated. Where does the second number come in?",
            "arousal": "Your distance looks only at the arousal, so Wednesday gets calm: as calm as Wednesday, but "
                       "far more pleasant. Where does the first number come in?",
            "plain": "Your distances can be negative, so every entry gets excited, the word at the top right. What "
                     "makes each difference count, whichever way it goes?",
            "off": "Some of your lines end at a different word from the course's line, which is dashed. How far is "
                   "an entry from each word?",
            "elsewhere": "Right for the five entries, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "valence": "valence", "arousal": "arousal",
        "days": {"mon": "Mon", "tue": "Tue", "wed": "Wed", "thu": "Thu", "fri": "Fri"},
        "yours": {"place": "your place()", "nearest": "your nearest()"},
        "course": "course",
        "alt_place": "your place puts: {rows}",
        "alt_nearest": "your nearest gives: {rows}",
    },
    "nl": {
        "place": {
            "title": "Je place() op zeven emotiewoorden",
            "intro": "De verzonnen cijfers van een verzonnen panel voor zeven emotiewoorden, elk van 1 tot 9: hoe "
                     "prettig het woord is, de valentie, en hoe geactiveerd, de arousal. Elke stip is de plek waar je "
                     "`place` een woord op het vlak van -1 tot 1 zet.",
            "none": "Je `place` geeft nog geen twee getallen voor elk woord, dus er is niets te tekenen.",
            "right": "Goed: prettige woorden liggen rechts, en geactiveerde woorden bovenaan. `angry` en `afraid` liggen "
                     "linksboven dicht bij elkaar, een kwart uit elkaar. Wat onderscheidt boosheid van angst, behalve "
                     "deze twee getallen?",
            "swapped": "Je valentie en arousal hebben van plaats gewisseld, en `calm` komt zo linksboven terecht, tussen "
                       "de onprettige woorden. Welk getal van `rating` is de valentie?",
            "nine": "Je punten liggen allemaal rechtsboven: je functie deelt door 9, en 5, het midden van de "
                    "schaal, komt zo op 0,56. Waar hoort het midden te komen?",
            "shift": "Je punten liggen ver buiten het vlak: je functie trekt 5 af en deelt niet, en een cijfer 9 "
                     "wordt zo 4. Wat maakt van 4 een 1?",
            "start": "Je punten liggen allemaal rechtsboven: je functie zet 1 op 0 en 9 op 1, en 5, het midden van "
                     "de schaal, komt zo op 0,5. Waar hoort het midden te komen?",
            "flipped": "Je vlak is gespiegeld: `happy` komt linksonder terecht, tussen de onprettige en kalme woorden. "
                       "Welke kant van 5 is prettig?",
            "odd": "Sommige punten liggen buiten het vlak van -1 tot 1. Wat moeten een cijfer 1 en een cijfer 9 "
                   "worden?",
            "off": "Sommige punten wijken af van de punten van de course, getekend als gestippelde ringen. Wat trek "
                   "je af, en waardoor deel je?",
            "elsewhere": "Goed voor de zeven woorden, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "nearest": {
            "title": "Je nearest() op een stemmingsdagboek",
            "intro": "Een verzonnen stemmingsdagboek: op vijf dagen geeft iemand van 1 tot 9 aan hoe de dag voelt, "
                     "voor valentie en voor arousal. Elk vierkantje is een dag op het vlak, en de lijn gaat naar het "
                     "woord dat je `nearest` daarbij geeft, uit de zeven woorden van Oefening 1.",
            "none": "Je `nearest` geeft nog niet bij elke dag een van de zeven woorden, dus er is niets te tekenen.",
            "right": "Goed: elke dag krijgt het woord dat het dichtst bij ligt. Donderdag komt op `afraid` en vrijdag "
                     "op `angry`, twee woorden die een kwart uit elkaar liggen. Vertellen twee getallen in een dagboek "
                     "welke van de twee iemand voelde?",
            "valence": "Je afstand kijkt alleen naar de valentie, en maandag krijgt zo `calm`: even prettig als "
                       "maandag, maar veel minder geactiveerd. Waar komt het tweede getal in je afstand?",
            "arousal": "Je afstand kijkt alleen naar de arousal, en woensdag krijgt zo `calm`: even kalm als woensdag, "
                       "maar veel prettiger. Waar komt het eerste getal in je afstand?",
            "plain": "Je afstanden kunnen negatief zijn, en elke dag krijgt zo `excited`, het woord rechtsboven. Wat "
                     "laat elk verschil meetellen, welke kant het verschil ook op gaat?",
            "off": "Sommige lijnen eindigen bij een ander woord dan de gestippelde lijn van de course. Hoe ver ligt "
                   "een dag van elk woord?",
            "elsewhere": "Goed voor de vijf dagen, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "valence": "valentie", "arousal": "arousal",
        "days": {"mon": "ma", "tue": "di", "wed": "wo", "thu": "do", "fri": "vr"},
        "yours": {"place": "je place()", "nearest": "je nearest()"},
        "course": "course",
        "alt_place": "je place zet: {rows}",
        "alt_nearest": "je nearest geeft: {rows}",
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
    """A number as the text writes it, rounded, without zeros at the end: 0.75, 0.5 and 1.0, with a decimal comma in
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


_CX, _CY, _U = 185.0, 120.0, 85.0   # the middle of the plane, and how many points 1 is
_EDGE = 1.25                         # how far outside the plane a point is still drawn


def _px(x: float) -> float:
    return _CX + _U * min(max(x, -_EDGE), _EDGE)


def _py(y: float) -> float:
    return _CY - _U * min(max(y, -_EDGE), _EDGE)


def _plane(words_: dict, tone: str, label: str) -> list:
    """The plane from -1 to 1 with its middle lines, the numbers on its edges and the names of its axes."""
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(322, 10, label, 6.3, 700, tone, "end"),
             _rect(_CX - _U, _CY - _U, 2 * _U, 2 * _U, "none", ink3, rx=0),
             _line(_CX - _U, _CY, _CX + _U, _CY, ink3, 0.5), _line(_CX, _CY - _U, _CX, _CY + _U, ink3, 0.5)]
    for v in (-1, 0, 1):
        parts += [_t(_px(v), _CY + _U + 11, str(v), 5.8, 600, ink2, "middle"),
                  _t(_CX - _U - 5, _py(v) + 2.2, str(v), 5.8, 600, ink2, "end")]
    parts += [_t(_CX + _U + 5, _CY + 2.4, words_["valence"], 6.5, 700, ink),
              _t(_CX, _CY - _U - 5, words_["arousal"], 6.5, 700, ink, "middle")]
    return parts


_SIDES = {"right": (5, 2.3, "start"), "left": (-5, 2.3, "end"), "above": (0, -5.5, "middle"),
          "below": (0, 9.5, "middle")}


def _label(x: float, y: float, text_: str, size: float, weight: int, fill: str, others: list, sides: list) -> str:
    """A word beside its mark, on the first of sides where it covers none of the other marks."""
    width = len(text_) * size * 0.56

    def free(side):
        dx, dy, anchor = _SIDES[side]
        x0 = x + dx if anchor == "start" else x + dx - width if anchor == "end" else x - width / 2
        y0 = y + dy - size * 0.75
        return all(not (x0 - 4 < ox < x0 + width + 4 and y0 - 4 < oy < y0 + size + 3) for ox, oy in others
                   if (ox, oy) != (x, y))

    side = next((s for s in sides if free(s)), sides[0])
    dx, dy, anchor = _SIDES[side]
    return _ringed(_t(x + dx, y + dy, text_, size, weight, fill, anchor))


def _sides(x: float, toward: float = None) -> list:
    """Where to try a label: away from the line to `toward` when there is one, else outward from the middle."""
    if toward is not None and abs(toward - x) > 1:
        first = "left" if toward > x else "right"
    elif toward is not None:
        first = "right"
    else:
        first = "right" if x >= _CX else "left"
    return [first, "left" if first == "right" else "right", "above", "below"]


def _pair(v) -> bool:
    return type(v) in (list, tuple) and len(v) == 2 and all(_number(n) for n in v)


def place_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["place"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: {k: fn(copy.deepcopy(r)) for k, r in WORDS.items()})
    if type(got) is not dict or not all(_pair(v) for v in got.values()):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {k: place(r) for k, r in WORDS.items()}
    differs = {k: not (_near(got[k][0], want[k][0]) and _near(got[k][1], want[k][1])) for k in WORDS}
    off = any(differs.values())
    odd = any(abs(n) > 1 + 1e-9 for v in got.values() for n in v)
    pred, loss, ink = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)"
    parts = _plane(words_, loss if off else pred, words_["yours"]["place"])
    for k in WORDS:
        if differs[k]:
            x, y = _px(want[k][0]), _py(want[k][1])
            parts.append(_dot(x, y, 4.6, "none", ink).replace("stroke-width:1", "stroke-width:1;stroke-dasharray:2 1.5"))
    rows = []
    others = [(_px(got[k][0]), _py(got[k][1])) for k in WORDS] + [
        (_px(want[k][0]), _py(want[k][1])) for k in WORDS if differs[k]]
    for k in WORDS:
        x, y = _px(got[k][0]), _py(got[k][1])
        tone = loss if differs[k] else pred
        parts += [_dot(x, y, 3.0, tone), _label(x, y, k, 6.3, 700, tone, others, _sides(x))]
        rows.append(f"{k} {_num(got[k][0], lang)}, {_num(got[k][1], lang)}")

    def like(make):
        return off and all(_near(got[k][i], make(r)[i]) for k, r in WORDS.items() for i in (0, 1))

    note = (_note(w["swapped"], _LOSS_UI) if like(lambda r: [(r[1] - 5) / 4, (r[0] - 5) / 4]) else
            _note(w["nine"], _LOSS_UI) if like(lambda r: [r[0] / 9, r[1] / 9]) else
            _note(w["shift"], _LOSS_UI) if like(lambda r: [r[0] - 5, r[1] - 5]) else
            _note(w["start"], _LOSS_UI) if like(lambda r: [(r[0] - 1) / 8, (r[1] - 1) / 8]) else
            _note(w["flipped"], _LOSS_UI) if like(lambda r: [(5 - r[0]) / 4, (5 - r[1]) / 4]) else
            _note(w["odd"], _LOSS_UI) if odd else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, place) else _note(w["right"]))
    alt = words_["alt_place"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(_CY + _U + 16, alt, parts) + note, alt=w["title"])


def _nearest_with(point, spots, d) -> str:
    """The word that a distance d(point, x, y) puts nearest: for a known mistake."""
    best, best_d = "", 99
    for word, x, y in spots:
        if d(point, x, y) < best_d:
            best, best_d = word, d(point, x, y)
    return best


def nearest_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["nearest"]
    fn = _fn(seen)
    spots = _spots()
    got = _STOPPED if fn is None else _call(lambda: {k: fn(place(r), copy.deepcopy(spots))
                                                     for k, r in ENTRIES.items()})
    if type(got) is not dict or not all(type(v) is str and v in WORDS for v in got.values()):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {k: nearest(place(r), spots) for k, r in ENTRIES.items()}
    off = any(got[k] != want[k] for k in ENTRIES)
    pred, loss, ink, ink2 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)"
    parts = _plane(words_, loss if off else pred, words_["yours"]["nearest"])
    lines, marks, rows = [], [], []
    others = [(_px(place(r)[0]), _py(place(r)[1])) for r in list(ENTRIES.values()) + list(WORDS.values())]
    for k, r in ENTRIES.items():
        x, y = _px(place(r)[0]), _py(place(r)[1])
        tone = loss if got[k] != want[k] else pred
        gx, gy = _px(place(WORDS[got[k]])[0]), _py(place(WORDS[got[k]])[1])
        lines.append(_line(x, y, gx, gy, tone, 1.4))
        if got[k] != want[k]:
            cx, cy = _px(place(WORDS[want[k]])[0]), _py(place(WORDS[want[k]])[1])
            lines.append(_line(x, y, cx, cy, ink, 1.0, "2 1.5"))
        marks += [_rect(x - 2.8, y - 2.8, 5.6, 5.6, tone, rx=1),
                  _label(x, y, words_["days"][k], 6.0, 700, tone, others, _sides(x, gx))]
        rows.append(f'{words_["days"][k]} {got[k]}')
    for word, r in WORDS.items():
        x, y = _px(place(r)[0]), _py(place(r)[1])
        marks += [_dot(x, y, 2.6, ink2), _label(x, y, word, 6.0, 600, ink2, others, _sides(x))]
    parts += lines + marks

    def like(d):
        return off and all(got[k] == _nearest_with(place(r), spots, d) for k, r in ENTRIES.items())

    note = (_note(w["valence"], _LOSS_UI) if like(lambda p, x, y: abs(p[0] - x)) else
            _note(w["arousal"], _LOSS_UI) if like(lambda p, x, y: abs(p[1] - y)) else
            _note(w["plain"], _LOSS_UI) if like(lambda p, x, y: (p[0] - x) + (p[1] - y)) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, nearest) else _note(w["right"]))
    alt = words_["alt_nearest"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(_CY + _U + 16, alt, parts) + note, alt=w["title"])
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


# exercise 1: place, a rating of valence and arousal from 1 to 9 as a point on the plane from -1 to 1
def _pl(fill: str) -> str:
    return f"def place(rating):\n    valence = rating[0]\n    arousal = rating[1]\n    return {fill}\n"


_PL_START = _pl("...")
_PL = _pl("[(valence - 5) / 4, (arousal - 5) / 4]")
_PL_SWAPPED = _pl("[(arousal - 5) / 4, (valence - 5) / 4]")
_PL_NINE = _pl("[valence / 9, arousal / 9]")
_PL_SHIFT = _pl("[valence - 5, arousal - 5]")
_PL_START_ONE = _pl("[(valence - 1) / 8, (arousal - 1) / 8]")
_PL_FLIPPED = _pl("[(5 - valence) / 4, (5 - arousal) / 4]")


# exercise 2: nearest, the word whose point lies closest to a new point
def _nr(fill: str) -> str:
    return ('def nearest(point, spots):\n    best = ""\n    best_d = 99\n    for word, x, y in spots:\n'
            f"        d = {fill}\n        if d < best_d:\n            best = word\n            best_d = d\n"
            "    return best\n")


_NR_START = _nr("...")
_NR = _nr("((point[0] - x) ** 2 + (point[1] - y) ** 2) ** 0.5")
_NR_VALENCE = _nr("abs(point[0] - x)")
_NR_AROUSAL = _nr("abs(point[1] - y)")
_NR_PLAIN = _nr("(point[0] - x) + (point[1] - y)")
_NR_CITY = _nr("abs(point[0] - x) + abs(point[1] - y)")

# In the visible cases of place, valence and arousal are the same, so that a function that swaps them gives the same;
# the hidden cases have different numbers, among them the seven words of the picture.
# In the visible cases of nearest, adding up the two differences picks the same word as the straight line; the hidden
# cases have one where it does not, and the five entries of the mood diary of the picture.
_PL_VISIBLE = [([9, 9],), ([5, 5],), ([3, 3],)]
_NR_VISIBLE = [([0.5, 0.25], [["excited", 0.75, 0.75], ["happy", 0.75, 0.25]]),
               ([-0.5, 0.5], [["sad", -0.75, -0.5], ["angry", -0.75, 0.75], ["calm", 0.5, -0.75]]),
               ([0.25, -0.5], [["sad", -0.75, -0.5], ["calm", 0.5, -0.75]])]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "place": FunctionBox(
        name="place",
        function="place",
        start=_PL_START,
        solution=_PL,
        visible=_PL_VISIBLE,
        hidden=[(r,) for r in WORDS.values()] + [([1, 9],), ([6, 2],), ([1, 1],)] + [(r,) for r in ENTRIES.values()],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=place_picture,
        mistakes=[
            Mistake("nine", wrong=_PL_NINE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the ratings by 9. "
                       "Where should 5, the middle of the scale, end up?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt de cijfers door 9. Waar "
                       "hoort 5, het midden van de schaal, te komen?"),
            Mistake("shift", wrong=_PL_SHIFT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function subtracts the middle but "
                       "does not divide. What turns 4 into 1?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie trekt het midden af en deelt "
                       "niet. Wat maakt van 4 een 1?"),
            Mistake("start", wrong=_PL_START_ONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function moves 1 to 0 and 9 to 1. "
                       "Where should 1, the lowest rating, end up?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zet 1 op 0 en 9 op 1. Waar "
                       "hoort 1, het laagste cijfer, te komen?"),
            Mistake("flipped", wrong=_PL_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your plane is mirrored, so a high rating "
                       "becomes negative. Which side of 5 should become positive?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je vlak is gespiegeld, en een hoog cijfer "
                       "wordt zo negatief. Welke kant van 5 hoort positief te worden?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a list of two numbers: the valence and the arousal, each moved to "
                            "the plane from -1 to 1.",
                      "nl": "Vervang de `...` door een lijst van twee getallen: de valentie en de arousal, elk "
                            "verplaatst naar het vlak van -1 tot 1."},
            "arguments": _args_text("rating", {"en": "a list of two ratings", "nl": "een lijst van twee cijfers"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does a rating of 5 become 0, and a "
                            "rating of 9 become 1?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Wordt een cijfer 5 een 0, en een "
                            "cijfer 9 een 1?"},
            "almost": {"en": "Right for the cases the check shows first, in which valence and arousal are the same. "
                             "But `{call}` gives `{got}`, and it should give `{want}`. Which number of `rating` comes "
                             "first in your list?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin valentie en arousal "
                             "gelijk zijn. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Welk getal van "
                             "`rating` staat vooraan in je lijst?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which two words lie closest together?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke twee woorden liggen het dichtst bij "
                              "elkaar?"},
        },
    ),
    "nearest": FunctionBox(
        name="nearest",
        function="nearest",
        start=_NR_START,
        solution=_NR,
        visible=_NR_VISIBLE,
        hidden=[(place(r), _spots()) for r in ENTRIES.values()] + [
            ([0.0, 0.0], [["happy", 0.5, 0.5], ["calm", 0.8, 0.0]]),
            ([0.0, 0.0], [["calm", 0.3, -0.4], ["tired", 0.0, -0.6]]),
            ([1.0, 1.0], [["excited", 0.75, 0.75]]), ([-1.0, -1.0], _spots()),
            ([0.6, -0.1], [["afraid", -0.75, 0.5], ["happy", 0.75, 0.25], ["calm", 0.5, -0.75]])],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=nearest_picture,
        mistakes=[
            Mistake("valence", wrong=_NR_VALENCE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your distance looks only at the first "
                       "number, the valence. Where does the second number come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je afstand kijkt alleen naar het eerste "
                       "getal, de valentie. Waar komt het tweede getal in je afstand?"),
            Mistake("arousal", wrong=_NR_AROUSAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your distance looks only at the second "
                       "number, the arousal. Where does the first number come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je afstand kijkt alleen naar het tweede "
                       "getal, de arousal. Waar komt het eerste getal in je afstand?"),
            Mistake("plain", wrong=_NR_PLAIN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your distance can be negative, so the "
                       "word furthest up and to the right wins. What makes each difference count, whichever way it "
                       "goes?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je afstand kan negatief zijn, en het woord "
                       "het verst naar rechtsboven wint zo. Wat laat elk verschil meetellen, welke kant het verschil "
                       "ook op gaat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the distance between `point` and the point `x`, `y` of the word.",
                      "nl": "Vervang de `...` door de afstand tussen `point` en het punt `x`, `y` van het woord."},
            "arguments": _args_text("point, spots", {"en": "a point and a list of words, each with a point",
                                                     "nl": "een punt en een lijst van woorden, elk met een punt"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does `d` grow with the difference "
                            "in both numbers, whichever way the difference goes?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Groeit `d` met het verschil in "
                            "beide getallen, welke kant het verschil ook op gaat?"},
            "almost": {"en": "Right for the cases the check shows first, in which adding up the two differences "
                             "picks the same word as the straight line between the points. But `{call}` gives "
                             "`{got}`, and it should give `{want}`. How long is the straight line from `point` to "
                             "`x`, `y`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de twee verschillen "
                             "optellen hetzelfde woord kiest als de rechte lijn tussen de punten. Maar `{call}` geeft "
                             "`{got}`, en het moet `{want}` zijn. Hoe lang is de rechte lijn van `point` naar `x`, "
                             "`y`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which two days land on words close together?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke twee dagen komen uit op woorden "
                              "dicht bij elkaar?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["place", "nearest", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("place", _PL_START, "empty", None),
    ("place", "", "empty", None),
    ("place", _PL, "correct", None),
    ("place", _pl("[valence / 4 - 1.25, arousal / 4 - 1.25]"), "correct", None),
    ("place", _pl("[(valence - 5) * 0.25, (arousal - 5) * 0.25]"), "correct", None),
    ("place", _pl("[(valence - 1) / 4 - 1, (arousal - 1) / 4 - 1]"), "correct", None),
    ("place", _PL_NINE, "wrong", "nine"),
    ("place", _pl("[valence * 1 / 9, arousal * 1 / 9]"), "wrong", "nine"),
    ("place", _PL_SHIFT, "wrong", "shift"),
    ("place", _pl("[valence - 5.0, arousal - 5.0]"), "wrong", "shift"),
    ("place", _PL_START_ONE, "wrong", "start"),
    ("place", _pl("[(valence - 1) * 0.125, (arousal - 1) * 0.125]"), "wrong", "start"),
    ("place", _PL_FLIPPED, "wrong", "flipped"),
    ("place", _pl("[-(valence - 5) / 4, -(arousal - 5) / 4]"), "wrong", "flipped"),
    ("place", _PL_SWAPPED, "almost", None),
    ("place", _pl("[(rating[1] - 5) / 4, (rating[0] - 5) / 4]"), "almost", None),
    ("place", _pl("[(valence - 5) / 4, (valence - 5) / 4]"), "almost", None),
    ("place", _pl("[(valence - 5) / 5, (arousal - 5) / 5]"), "wrong", None),
    ("place", _pl("[(valence - 5) / 4, (arousal - 5) / 4"), "error", None),
    ("place", _PL.replace("def place(rating):", "def place():"), "error", "arguments"),
    ("place", _PL.replace("    return [", "    if valence == -1:\n        return ["), "wrong", "unreached"),
    ("place", _PL.replace("    return [", "    point = ["), "wrong", "no-return"),
    ("place", _PL.replace("    return [(valence - 5) / 4, (arousal - 5) / 4]\n",
                          "    print([(valence - 5) / 4, (arousal - 5) / 4])\n"), "wrong", "prints"),
    ("place", _PL.replace("    return [", "    more = ...\n    return ["), "wrong", "dots-left"),
    ("place", "x = 1\n", "wrong", "no-function"),
    ("nearest", _NR_START, "empty", None),
    ("nearest", "", "empty", None),
    ("nearest", _NR, "correct", None),
    ("nearest", _nr("((x - point[0]) ** 2 + (y - point[1]) ** 2) ** 0.5"), "correct", None),
    ("nearest", _nr("(point[0] - x) ** 2 + (point[1] - y) ** 2"), "correct", None),
    ("nearest", _nr("abs(point[0] - x) ** 2 + abs(point[1] - y) ** 2"), "correct", None),
    ("nearest", _NR_VALENCE, "wrong", "valence"),
    ("nearest", _nr("abs(x - point[0])"), "wrong", "valence"),
    ("nearest", _NR_AROUSAL, "wrong", "arousal"),
    ("nearest", _nr("(point[1] - y) ** 2"), "wrong", "arousal"),
    ("nearest", _NR_PLAIN, "wrong", "plain"),
    ("nearest", _nr("point[0] - x + point[1] - y"), "wrong", "plain"),
    ("nearest", _NR_CITY, "almost", None),
    ("nearest", _nr("abs(x - point[0]) + abs(y - point[1])"), "almost", None),
    ("nearest", _nr("-(((point[0] - x) ** 2 + (point[1] - y) ** 2) ** 0.5)"), "wrong", None),
    ("nearest", _nr("((point[0] - x) ** 2 + (point[1] - y) ** 2) ** 0.5)"), "error", None),
    ("nearest", _NR.replace("def nearest(point, spots):", "def nearest(point):"), "error", "arguments"),
    ("nearest", _NR.replace("    return best", "    if best_d == -1:\n        return best"), "wrong", "unreached"),
    ("nearest", _NR.replace("    return best", "    found = best"), "wrong", "no-return"),
    ("nearest", _NR.replace("    return best", "    print(best)"), "wrong", "prints"),
    ("nearest", _NR.replace("    return best", "    more = ...\n    return best"), "wrong", "dots-left"),
    ("nearest", "x = 1\n", "wrong", "no-function"),
]
