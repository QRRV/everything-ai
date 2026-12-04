# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-creative-tool: tilt makes a generative work, a grid of squares whose tilt grows row by
row by a rule, with the share of each square picked by chance from a seed; walk gives the frames of a walk from one
small work to another; and respond plays, for each event of the sky, the next of the sounds a composer wrote for it.

Sources, read on 4 December 2026.
- Philip Galanter, What is Generative Art? Complexity Theory as a Context for Art Theory, 2003,
  https://www.mat.ucsb.edu/~g.legrady/academic/courses/21s255/r/galanter.pdf: "Generative art refers to any art
  practice where the artist uses a system", such as rules, a computer program or a machine, set into motion "with
  some degree of autonomy"; "The key element in generative
  art is then the system to which the artist cedes partial or total subsequent control."; "Generative art refers to a
  way to create art rather than an art style."
- Wikipedia, Georg Nees, https://en.wikipedia.org/wiki/Georg_Nees: in February 1965 Nees showed computer graphics,
  made with the Zuse Graphomat Z64 plotter; "The exhibition, titled computer graphik took place at the public premises
  of the "Study Gallery of Stuttgart College"."
- Whitney Museum of American Art, Harold Cohen: AARON, Feb 3 to May 19, 2024, https://whitney.org/press/harold-cohen-aaron:
  "Conceived in the late 1960s by Harold Cohen at the University of California San Diego"; "software that drives
  plotting and painting machines"; the museum would "highlight its drawing process live in the galleries for the first
  time since the 1990s."; Cohen worked on AARON until the death of Cohen in 2016.
- Wikipedia, Generative music, https://en.wikipedia.org/wiki/Generative_music: Brian Eno, 2001, "Generative music is
  more like gardening; you plant a seed, and it grows different every time you plant."; Generative Music 1, published in
  1996 with SSEYO Koan Software.
- Microsoft, Susanna Ray, 13 May 2019,
  https://news.microsoft.com/source/features/work-life/artist-uses-ai-trained-to-create-an-ever-changing-musical-score-shaped-by-the-skies-above-a-nyc-hotel/:
  Julianna Barwick's score for the Sister City hotel in New York; "A camera sends live images to a Microsoft Azure
  computer vision tool, which assigns tags such as "clouds" or "sun.""; "Barwick composed five movements within an
  overall soundscape"; "for example, 60 different musical options a day for every time an airplane passes above."; the
  score never repeats.
- Scientific American, interview by Deni Ellis Béchard,
  https://www.scientificamerican.com/article/experimental-composer-holly-herndon-built-an-ai-voice-clone-that-anyone-can/:
  Holly Herndon made Holly+ around 2021, a model of the voice of Herndon; "We worked with Voctro Labs to train a voice
  model that works in real time so people can sing using my voice."
- MoMA, Refik Anadol, Unsupervised — Machine Hallucinations — MoMA, 2021–2023, https://www.moma.org/collection/works/442077:
  "Custom hardware and software (color, sound, generative algorithm with artificial intelligence)".
- MoMA, Refik Anadol: Unsupervised, introductory text by Michelle Kuo and Paola Antonelli,
  https://press.moma.org/wp-content/uploads/2022/11/221103_RefikAnadol_IntroText_Final.pdf: "The artist trained a
  sophisticated machine learning model to interpret the publicly available data of MoMA's collection."; the work
  takes in "changes in light, movement, acoustics, and the weather" of the Museum's lobby.
- The Art Newspaper, Anna Brady, 5 March 2025, https://www.theartnewspaper.com/2025/03/05/christies-augmented-intelligence-sale:
  Christie's sale Augmented Intelligence, online from 20 February to 5 March 2025, with works from the 1960s to now;
  "In all, 28 of the Augmented Intelligence sale's 34 lots found buyers"; with fees, it totalled 728,784 US dollars;
  the top lot, Refik Anadol's Machine Hallucinations - ISS Dreams - A (2021), made 277,200 US dollars; an open letter
  of 8 February 2025 with almost 6,500 signatures asked Christie's to cancel the sale, as many of the models had learned
  from the work of artists "without permission or payment".
- ArtDaily, https://artdaily.com/news/178852/Augmented-Intelligence-totals--728-784-at-Christie-s: "37% of
  registrants were completely new to Christie’s, and 48% of bidders were Millennials and Gen Z."
- MoMA, Michelle Elligott, Becoming Modern: A Selected Chronology,
  https://press.moma.org/wp-content/uploads/2019/10/6_MoMA_Chronology_CopyRoom_Final.pdf: 1935, "The Film Library is
  established, with John E. Abbott as director and Iris Barry as curator."; 1940, "The Department of Photography is
  founded, with Beaumont Newhall as curator."

The grid, the two small works, the day of the sky and its sounds are made up for the lesson, not given by the
sources. The values of the learner in the pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-creative-tool"
LANGS = ("en", "nl")

# The course's own generative work: a grid of squares whose tilt grows row by row, with chance from a seed.
ROWS, COLS = 8, 12   # the grid of the pictures
STEP = 4             # degrees of extra disorder for each row
SEED = 1965          # the seed of the pictures, after the year of Georg Nees's exhibition in Stuttgart
# Two small works of 3 by 3 squares, each a value from 0 (blank) to 8 (darkest), read row by row: a plus and a ring.
PLUS = [0, 8, 0, 8, 8, 8, 0, 8, 0]
RING = [8, 8, 8, 8, 0, 8, 8, 8, 8]
FRAMES = 5           # the frames of a walk from one work to the other
# A made-up day of the sky above a hotel, as a computer vision tool might tag it, and the sounds a composer wrote
# for each tag.
SKY = ["sun", "plane", "clouds", "plane", "plane", "sun", "plane", "clouds", "sun", "plane"]
SOUNDS = {"sun": ["sun 1", "sun 2"], "clouds": ["clouds 1", "clouds 2"], "plane": ["plane 1", "plane 2", "plane 3"]}
PLANE_OPTIONS = 60   # the musical options a day for a passing airplane in Julianna Barwick's score (Microsoft, 2019)
# Christie's Augmented Intelligence sale, 20 February to 5 March 2025 (The Art Newspaper, ArtDaily)
LOTS, SOLD = 34, 28
TOTAL = 728784       # US dollars, with fees
TOP_LOT = 277200     # US dollars, Refik Anadol's Machine Hallucinations - ISS Dreams - A
NEW_BIDDERS = 37     # percent of the registrants new to Christie's
YOUNG_BIDDERS = 48   # percent of the bidders Millennials and Gen Z
LETTER = 6500        # almost this many signatures under the open letter that asked to cancel the sale


def tilt(rows, cols, step, seed):
    rng = np.random.default_rng(seed)
    chance = rng.uniform(-1, 1, (rows, cols))
    angles = np.zeros((rows, cols))
    for r in range(rows):
        angles[r] = chance[r] * r * step
    return angles


def walk(a, b, steps):
    a = np.array(a, dtype=float)
    b = np.array(b, dtype=float)
    frames = []
    for i in range(steps):
        t = i / (steps - 1)
        frames.append((1 - t) * a + t * b)
    return np.array(frames)


def respond(events, options):
    used = {}
    score = []
    for event in events:
        n = used.get(event, 0)
        choices = options[event]
        score.append(choices[n % len(choices)])
        used[event] = n + 1
    return score


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    grid = tilt(ROWS, COLS, STEP, SEED)
    largest = np.abs(tilt(4, 3, 10, SEED)).max(axis=1)
    frames = walk(PLUS, RING, FRAMES)
    played = respond(SKY, SOUNDS)
    planes = respond(["plane"] * (PLANE_OPTIONS + 1), {"plane": [f"plane {k}" for k in range(1, PLANE_OPTIONS + 1)]})
    return {
        "most_tilt": round(float(np.abs(grid).max()), 1),                  # the largest tilt in the picture's grid
        "limit_tilt": STEP * (ROWS - 1),                                   # 28 degrees at most in the last row
        "largest": [round(float(x), 1) for x in largest],                  # the example: the largest tilt per row
        "middle": frames[FRAMES // 2].tolist(),                            # halfway from the plus to the ring
        "played": played,
        "planes_repeat": planes[-1] == planes[0],                          # the 61st airplane hears the first again
        "sold_share": round(100 * SOLD / LOTS, 1),                         # 82.4% of the lots found a buyer
        "top_share": round(100 * TOP_LOT / TOTAL, 1),                      # 38.0% of the total in one lot
        "film_to_photo": 1940 - 1935,
        "nees_to_sale": 2025 - 1965,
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
        "title": "Rules, chance and new art forms",
        "grid": ("The course's work: each row tilts 4 degrees more,", "and the seed 1965 picks each square's share."),
        "timeline": "New media that became art, and AI in art",
        "events": (("1935", "MoMA founds its Film Library"),
                   ("1940", "MoMA founds its Department of Photography"),
                   ("1965", "Georg Nees shows computer graphics in Stuttgart"),
                   ("1960s", "Harold Cohen starts AARON, drawing software"),
                   ("1996", "Brian Eno, Generative Music 1"),
                   ("2019", "A hotel score that follows the sky (Barwick)"),
                   ("2021", "Holly+: anyone can sing with Herndon's voice"),
                   ("2021–23", "Refik Anadol, Unsupervised, for MoMA"),
                   ("2025", "Christie's sells 28 of 34 lots of AI art")),
        "source": ("MoMA, Wikipedia, Whitney, Microsoft, Scientific American,",
                   "The Art Newspaper; read on 4 December 2026."),
        "alt": "A grid of 6 by 12 squares whose tilt grows row by row, made by the course's tilt with the seed 1965. "
               "Under it a timeline: MoMA's Film Library in 1935 and Department of Photography in 1940, Georg Nees's "
               "computer graphics in 1965, Harold Cohen's AARON from the late 1960s, Brian Eno's Generative Music 1 "
               "in 1996, a hotel score that follows the sky in 2019, Holly+ in 2021, Refik Anadol's Unsupervised at "
               "MoMA, and Christie's sale of AI art in 2025, where 28 of 34 lots sold.",
    },
    "nl": {
        "title": "Regels, toeval en nieuwe kunstvormen",
        "grid": ("Het werk van de course: elke rij kantelt 4 graden meer,", "en de seed 1965 kiest het deel van elk "
                                                                         "vierkant."),
        "timeline": "Nieuwe media die kunst werden, en AI in de kunst",
        "events": (("1935", "Het MoMA begint een filmarchief"),
                   ("1940", "Het MoMA begint een afdeling fotografie"),
                   ("1965", "Georg Nees toont computergrafiek in Stuttgart"),
                   ("jaren 60", "Harold Cohen begint AARON, tekensoftware"),
                   ("1996", "Brian Eno, Generative Music 1"),
                   ("2019", "Hotelmuziek volgens de lucht (Barwick)"),
                   ("2021", "Holly+: iedereen zingt met de stem van Herndon"),
                   ("2021–23", "Refik Anadol, Unsupervised, voor het MoMA"),
                   ("2025", "Christie's verkoopt 28 van 34 kavels AI-kunst")),
        "source": ("MoMA, Wikipedia, Whitney, Microsoft, Scientific American,",
                   "The Art Newspaper; gelezen op 4 december 2026."),
        "alt": "Een rooster van 6 bij 12 vierkanten met een kanteling die rij na rij groeit, gemaakt met de tilt van "
               "de course en de seed 1965. Daaronder een tijdlijn: het filmarchief van het MoMA in 1935 en de "
               "afdeling fotografie in 1940, de computergrafiek van Georg Nees in 1965, AARON van Harold Cohen vanaf "
               "het eind van de jaren zestig, Generative Music 1 van Brian Eno in 1996, hotelmuziek volgens de lucht "
               "in 2019, Holly+ in 2021, Unsupervised van Refik Anadol in het MoMA, en de veiling van AI-kunst bij "
               "Christie's in 2025, waar 28 van de 34 kavels verkocht werden.",
    },
}
IDEA_ROWS = 6   # the rows of the course's grid in the picture of the idea


def _num(x, digits: int, lang: str) -> str:
    """A number as the text writes it: 1,776.20 in English, 1.776,20 in Dutch."""
    text_ = f"{x:,.{digits}f}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


def idea_picture(lang) -> str:
    """The course's generative work as a grid of tilted squares, and a timeline of new media that became art and of
    AI in art, from 1935 to 2025."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700)]
    grid = tilt(IDEA_ROWS, COLS, STEP, SEED)
    for r in range(IDEA_ROWS):
        for c in range(COLS):
            parts.append(_square(33 + c * 24, 34 + r * 22, 13, grid[r, c], ink2))
    y = 34 + (IDEA_ROWS - 1) * 22 + 24
    parts += [_t(8, y, w["grid"][0], 8, 500, ink2), _t(8, y + 11, w["grid"][1], 8, 500, ink2),
              _line(8, y + 20, 322, y + 20, ink3, 0.6), _t(8, y + 36, w["timeline"], 8.5, 700, ink2)]
    top = y + 50
    parts.append(_line(46, top - 4, 46, top + (len(w["events"]) - 1) * 14 + 2, ink3, 0.8))
    for i, (year, text_) in enumerate(w["events"]):
        row = top + i * 14
        parts += [_t(40, row, year, 8, 700, ink, "end"), _rect(44, row - 5, 4, 4, ink2, rx=1),
                  _t(54, row, text_, 8, 500, ink)]
    y = top + len(w["events"]) * 14 + 6
    parts += [_t(8, y + 4, w["source"][0], 8, 500, ink3), _t(8, y + 15, w["source"][1], 8, 500, ink3)]
    return _svg(y + 24, w["alt"], parts)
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


# ======== the pictures of the learner's functions =======================================================================

YOURS_TEXT = {
    "en": {
        "yours": {"tilt": "your tilt", "walk": "your walk", "respond": "your respond"},
        "alt": {"tilt": "A grid of 8 by 12 squares, each turned by the angle your tilt gives for it; the largest tilt "
                        "per row: {rows}.",
                "walk": "Five frames from a plus to a ring, as your walk gives them: {rows}.",
                "respond": "For the ten events of a made-up day of the sky, the sound your respond plays: {rows}."},
        "tilt": {
            "title": "Your tilt, as a work of 96 squares",
            "intro": "Each square is turned by the angle your `tilt` gives for it, with 8 rows, 12 columns, a step "
                     "of 4 and the seed 1965. Blue is where your angle is the course's.",
            "none": "No picture yet: once your function gives the angles of the grid, your work appears here.",
            "right": "Right: the top row is straight, and the disorder grows row by row. The rule and the step are "
                     "your choices; the seed picks each square's share. What changes when you try another seed?",
            "same": "Every row is as disordered as the next, the top row too: the tilt does not grow with the row. "
                    "What do you multiply by?",
            "even": "Every square of a row tilts alike: your work has a rule but no chance. Which numbers of "
                    "`chance` belong to the row?",
            "next": "The top row is tilted already: with `r + 1`, row 0 gets a step of disorder. Which number makes "
                    "the top row straight?",
            "fixed": "The disorder grows too fast: your tilts are those of a step of 5, and the picture has a step "
                     "of 4. Do you use `step`?",
            "off": "Some squares differ from the course's. Does row `r` get `chance[r]`, times `r`, times `step`?",
            "elsewhere": "Right for this grid, but not for every case of the check. Does your function also work for "
                         "one row, or for a step of 0?",
            "rule": "Rule: each row tilts {deg} degrees more, up to {most} in the last row.",
            "chance": "Chance: the seed {seed} picks how much of that each square gets.",
            "row": "row {r} up to {n} degrees",
            "count": "{n} of 96 squares right",
        },
        "walk": {
            "title": "Your walk, from a plus to a ring",
            "intro": "Two small works of 3 by 3 squares, each square a value from 0 (blank) to 8 (darkest). At the top "
                     "the course's five frames, under them yours.",
            "none": "No picture yet: once your function gives the frames, they appear here.",
            "right": "Right: the walk starts at the plus, ends at the ring, and passes works that are neither, such "
                     "as the checkered middle frame. Is that middle frame new?",
            "sum": "Your last frame is darker than the ring: you add `b` on top of `a`. How much of `a` is left when "
                   "`t` is 1?",
            "middle": "All your frames are the same middle work: nothing changes with `t`. Where does `t` go?",
            "flip": "Your walk goes from the ring to the plus. Which work should the first frame show?",
            "off": "Some frames differ from the course's. Is the frame at `t` the share `1 - t` of `a`, plus the "
                   "share `t` of `b`?",
            "elsewhere": "Right for these frames, but not for every case of the check. Do you keep values that are "
                         "not whole, such as 0.5?",
            "course": "course",
            "mine": "yours",
            "t": "t = {t}",
            "from": "From the plus at t = 0 to the ring at t = 1, in steps of a quarter.",
            "values": "Each square is a value from 0 (blank) to 8 (darkest).",
            "count": "{n} of 5 frames right",
        },
        "respond": {
            "title": "Your respond, for a day of the sky",
            "intro": "A made-up day of ten events, as a camera and a vision tool might tag the sky. For each event, "
                     "the sound your `respond` plays, and the course's.",
            "none": "No picture yet: once your function gives a sound for each event, they appear here.",
            "right": "Right: each event plays the next of its own sounds, and starts over once all are used. The "
                     "composer chose the sounds and the rule; the sky chose the order. Which plane hears plane 1 "
                     "again?",
            "first": "Every event plays its first sound, so the music repeats. Which number says how often the event "
                     "came before?",
            "all": "Your sounds follow the count of all the sounds so far, not of this event. Which number counts only "
                   "this event?",
            "skip": "Every event starts at its second sound. What is `n` the first time an event comes?",
            "stuck": "From the fourth plane on, your music plays plane 3 again and again: it does not start over. "
                     "What does `%` do?",
            "off": "Some sounds differ from the course's. Does an event that came `n` times before play the sound at "
                   "place `n` of `choices`, counted again from 0 once all are used?",
            "elsewhere": "Right for this day, but not for every case of the check. Does your function work for any "
                         "events and any sounds?",
            "event": "event",
            "mine": "yours",
            "course": "course",
            "events": {"sun": "sun", "clouds": "clouds", "plane": "plane"},
            "sky": "The sky picks the order; the composer wrote the sounds and the rule.",
            "count": "{n} of 10 sounds right",
        },
    },
    "nl": {
        "yours": {"tilt": "jouw tilt", "walk": "jouw walk", "respond": "jouw respond"},
        "alt": {"tilt": "Een rooster van 8 bij 12 vierkanten, elk gedraaid over de hoek volgens jouw tilt; de grootste "
                        "kanteling per rij: {rows}.",
                "walk": "Vijf beelden van een plus naar een ring, volgens jouw walk: {rows}.",
                "respond": "Voor de tien gebeurtenissen van een verzonnen dag aan de hemel het geluid volgens jouw "
                           "respond: {rows}."},
        "tilt": {
            "title": "Jouw tilt, als een werk van 96 vierkanten",
            "intro": "Elk vierkant draait over de hoek volgens jouw `tilt`, met 8 rijen, 12 kolommen, een stap van 4 "
                     "en de seed 1965. Blauw is waar je hoek gelijk is aan de hoek van de course.",
            "none": "Nog geen afbeelding: zodra je functie de hoeken van het rooster geeft, verschijnt je werk hier.",
            "right": "Goed: de bovenste rij staat recht, en de rommel groeit rij na rij. De regel en de stap kies jij; "
                     "de seed kiest het deel van elk vierkant. Wat verandert er met een andere seed?",
            "same": "Elke rij is even rommelig, de bovenste rij ook: de kanteling groeit niet met de rij. Waarmee "
                    "vermenigvuldig je?",
            "even": "Elk vierkant van een rij kantelt even ver: je werk heeft een regel en geen toeval. Welke getallen "
                    "van `chance` horen bij de rij?",
            "next": "De bovenste rij staat al scheef: met `r + 1` krijgt rij 0 een stap rommel. Welk getal maakt de "
                    "bovenste rij recht?",
            "fixed": "De rommel groeit te snel: je kantelingen horen bij een stap van 5, en de afbeelding heeft een "
                     "stap van 4. Gebruik je `step`?",
            "off": "Sommige vierkanten wijken af van de course. Krijgt rij `r` de waarde `chance[r]`, keer `r`, keer "
                   "`step`?",
            "elsewhere": "Goed voor dit rooster, alleen niet voor elk geval van de check. Werkt je functie ook voor "
                         "één rij, of voor een stap van 0?",
            "rule": "Regel: elke rij kantelt {deg} graden meer, tot {most} in de laatste rij.",
            "chance": "Toeval: de seed {seed} kiest hoeveel daarvan elk vierkant krijgt.",
            "row": "rij {r} tot {n} graden",
            "count": "{n} van de 96 vierkanten goed",
        },
        "walk": {
            "title": "Jouw walk, van een plus naar een ring",
            "intro": "Twee kleine werken van 3 bij 3 vierkanten, elk vierkant een waarde van 0 (leeg) tot 8 (donkerst). "
                     "Bovenaan de vijf beelden van de course, daaronder jouw beelden.",
            "none": "Nog geen afbeelding: zodra je functie de beelden geeft, verschijnen de beelden hier.",
            "right": "Goed: de wandeling begint bij de plus, eindigt bij de ring, en komt langs werken die geen van "
                     "beide zijn, zoals het geblokte middelste beeld. Is dit middelste beeld nieuw?",
            "sum": "Je laatste beeld is donkerder dan de ring: je telt `b` op bij `a`. Hoeveel van `a` blijft er over "
                   "als `t` 1 is?",
            "middle": "Al je beelden zijn hetzelfde middelste werk: niets verandert met `t`. Waar hoort `t`?",
            "flip": "Je wandeling gaat van de ring naar de plus. Welk werk hoort het eerste beeld te tonen?",
            "off": "Sommige beelden wijken af van de course. Is het beeld bij `t` het deel `1 - t` van `a`, plus het "
                   "deel `t` van `b`?",
            "elsewhere": "Goed voor deze beelden, alleen niet voor elk geval van de check. Houd je waarden die niet "
                         "heel zijn, zoals 0,5?",
            "course": "course",
            "mine": "jouw",
            "t": "t = {t}",
            "from": "Van de plus bij t = 0 naar de ring bij t = 1, in stappen van een kwart.",
            "values": "Elk vierkant is een waarde van 0 (leeg) tot 8 (donkerst).",
            "count": "{n} van de 5 beelden goed",
        },
        "respond": {
            "title": "Jouw respond, voor een dag aan de hemel",
            "intro": "Een verzonnen dag met tien gebeurtenissen, zoals een camera met beeldherkenning de lucht kan "
                     "labelen. Voor elke gebeurtenis het geluid volgens jouw `respond`, en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elke gebeurtenis een geluid geeft, verschijnen de "
                    "geluiden hier.",
            "right": "Goed: elke gebeurtenis speelt het volgende eigen geluid, en begint opnieuw als alle geluiden "
                     "gebruikt zijn. De componist koos de geluiden en de regel; de lucht koos de volgorde. Welk "
                     "vliegtuig hoort weer plane 1?",
            "first": "Elke gebeurtenis speelt het eerste geluid, en zo herhaalt de muziek zich. Welk getal zegt hoe "
                     "vaak de gebeurtenis al eerder kwam?",
            "all": "Je geluiden volgen de telling van alle geluiden tot nu toe, niet van deze gebeurtenis. Welk getal "
                   "telt alleen deze gebeurtenis?",
            "skip": "Elke gebeurtenis begint bij het tweede geluid. Wat is `n` de eerste keer dat een gebeurtenis "
                    "komt?",
            "stuck": "Vanaf het vierde vliegtuig speelt je muziek steeds plane 3: de muziek begint niet opnieuw. Wat "
                     "doet `%`?",
            "off": "Sommige geluiden wijken af van de course. Speelt een gebeurtenis die al `n` keer eerder kwam het "
                   "geluid op plek `n` van `choices`, opnieuw geteld vanaf 0 als alle geluiden gebruikt zijn?",
            "elsewhere": "Goed voor deze dag, alleen niet voor elk geval van de check. Werkt je functie voor elke "
                         "reeks gebeurtenissen en elke set geluiden?",
            "event": "gebeurtenis",
            "mine": "jouw",
            "course": "course",
            "events": {"sun": "zon", "clouds": "wolken", "plane": "vliegtuig"},
            "sky": "De lucht kiest de volgorde; de componist schreef de geluiden en de regel.",
            "count": "{n} van de 10 geluiden goed",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _same_values(a, b) -> bool:
    """The same value, the way the check compares: 9 and 9.0 are the same, and so are two lists of the same pairs."""
    return check.same_value(a, b)


def _plain_value(v):
    """A value as plain Python: an array of numbers as a list, a NumPy number as a Python number, a float rounded to
    four decimals and a whole float as a whole number, so that 6.000000000000001 and -0.0 show as 6 and 0."""
    if isinstance(v, np.ndarray) and v.dtype.kind in "iuf" and v.ndim <= 2:
        v = v.tolist()
    if isinstance(v, np.generic) and not isinstance(v, np.bool_):
        v = v.item()
    if isinstance(v, list):
        return [_plain_value(x) for x in v]
    if isinstance(v, float) and math.isfinite(v):
        v = round(v, 4) + 0.0
        return int(v) if v.is_integer() else v
    return v


def _shown(v):
    """{got} and {want} in a message, with their own backticks, as Python writes the value; an array of numbers as a
    list, with each float rounded to four decimals and a whole float as a whole number."""
    return f"`{_written(_plain_value(v))}`"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(_same_values(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _number_cell(x: float, y: float, text_: str, good: bool, w: float = 24.0) -> list:
    """The learner's value in a cell, in the colors of a model's answer: blue when right, purple with a dashed
    outline when it differs from the course's."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = [_rect(x, y, w, 11, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss, rx=2),
           _t(x + w / 2, y + 8.5, text_, 8, 700, _PRED_TEXT if good else _COLORS[1], "middle")]
    if not good:
        out.append(_rect(x - 2, y - 2, w + 4, 15, "none", ink, "2 1.5", rx=3))
    return out


def _cut(text_: str, n: int = 6) -> str:
    """A value of the learner's in a small cell: at most n characters, cut with an ellipsis."""
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


def _wrap(text_: str, width: int = 64, lines: int = 2) -> list:
    """text_ in lines of at most `width` characters, broken at spaces; at most `lines` lines, the last one cut with
    an ellipsis when more is left."""
    out, line = [], ""
    for word in text_.split(" "):
        if line and len(line) + 1 + len(word) > width:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}" if line else word
    out.append(line)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1][:width - 1] + "…"
    return [x[:width] for x in out]


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _foot(w, parts: list, y: float, right_: int, off: bool, extra: list) -> float:
    """The rule, the count and the learner's items that the course does not know, escaped and cut; gives the height
    of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    lines = _wrap(w["extra"].format(names=", ".join(sorted(str(x) for x in extra))), 70) if extra else []
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 27 + 10 * j, line, 8, 500, _COLORS[1]))
    return y + 22 + 10 * len(lines)


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])


def _variant(code: str, name: str):
    """A known wrong version of an exercise, as a function, for the notes under a picture."""
    names = {}
    exec(code, names)   # noqa: S102   the course's own code text
    return names[name]


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if len(rows) == len(mine) and all(_same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _grid(value, shape: tuple):
    """The learner's value as an array of finite numbers of the given shape, or None."""
    try:
        arr = np.asarray(value, dtype=float)
    except (TypeError, ValueError, OverflowError):
        return None
    if arr.shape != shape or not np.all(np.isfinite(arr)) or np.any(np.abs(arr) > 1e6):
        return None
    return arr


def _square(cx: float, cy: float, size: float, angle: float, stroke: str, dash: str = "") -> str:
    """A square around (cx, cy), turned by angle degrees."""
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{cx - size / 2:.1f}" y="{cy - size / 2:.1f}" width="{size:.1f}" height="{size:.1f}" rx="0" '
            f'style="fill:none;stroke:{stroke};stroke-width:1.2{dashed}" '
            f'transform="rotate({angle:.1f} {cx:.1f} {cy:.1f})"/>')


def tilt_picture(seen) -> str:
    """The learner's generative work: the grid of 8 by 12 squares, each turned by the angle the learner's tilt gives
    for it, blue where it is the course's and purple and dashed where not; under it the rule and the chance."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["tilt"]
    fn = _fn(seen)
    got = _call(lambda: fn(ROWS, COLS, STEP, SEED)) if fn else None
    if got is _STOPPED or got is None:
        return _none(w)
    course = tilt(ROWS, COLS, STEP, SEED)
    mine = _grid(got, (ROWS, COLS))
    ink2, ink3 = _COLORS[3], _COLORS[4]
    parts, right_ = [], 0
    for r in range(ROWS):
        cy = 34 + r * 24
        parts.append(_t(8, cy + 3, str(r), 8, 500, ink3))
        for c in range(COLS):
            cx = 33 + c * 24
            good = mine is not None and _same_values(mine[r, c], course[r, c])
            right_ += good
            angle = mine[r, c] if mine is not None else course[r, c]
            parts.append(_square(cx, cy, 14, angle, _COLORS[0] if good else _COLORS[1], "" if good else "2 1.5"))
    y = 34 + (ROWS - 1) * 24 + 22
    parts += [_t(8, y, w["rule"].format(deg=STEP, most=STEP * (ROWS - 1)), 8.5, 500, ink2),
              _t(8, y + 12, w["chance"].format(seed=SEED), 8.5, 500, ink2)]
    off = right_ < ROWS * COLS
    height = _foot(w, parts, y + 22, right_, off, [])
    if off:
        key = _pick([got], {name: [_variant(code, "tilt")(ROWS, COLS, STEP, SEED)]
                            for name, code in (("same", _TI_SAME), ("even", _TI_EVEN), ("next", _TI_NEXT),
                                               ("fixed", _TI_FIXED))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, tilt):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    largest = np.abs(mine).max(axis=1) if mine is not None else []
    alt_rows = [w["row"].format(r=r, n=_num(v, 1, lang)) for r, v in enumerate(largest)]
    return _figure("tilt", lang, parts, height, off, alt_rows, note_)


def _frame(x: float, y: float, values, stroke: str, dash: str = "") -> list:
    """A work of 3 by 3 squares at (x, y), each as dark as its value from 0 to 8, with an outline."""
    out = []
    for k in range(9):
        v = min(max(float(values[k]) / 8, 0), 1) if values is not None else 0
        out.append(f'<rect x="{x + k % 3 * 12:.1f}" y="{y + k // 3 * 12:.1f}" width="12.0" height="12.0" rx="0" '
                   f'style="fill:var(--ea-ink);fill-opacity:{v:.2f};stroke:var(--ea-line);stroke-width:0.6"/>')
    out.append(_rect(x - 2, y - 2, 40, 40, "none", stroke, dash, rx=2))
    return out


def walk_picture(seen) -> str:
    """The walk from the plus to the ring in five frames: the course's frames, and under them the learner's, blue
    where they are the course's and purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["walk"]
    fn = _fn(seen)
    got = _call(lambda: fn(copy.deepcopy(PLUS), copy.deepcopy(RING), FRAMES)) if fn else None
    if got is _STOPPED or got is None:
        return _none(w)
    course = walk(PLUS, RING, FRAMES)
    mine = _grid(got, (FRAMES, 9))
    ink2, ink3 = _COLORS[3], _COLORS[4]
    parts = [_t(8, 40, w["course"], 8, 500, ink3), _t(8, 104, w["mine"], 8, 500, ink3)]
    right_, alt_rows = 0, []
    for f in range(FRAMES):
        x = 64 + f * 54
        t = f / (FRAMES - 1)
        parts += _frame(x, 24, course[f], "var(--ea-line)")
        parts.append(_t(x + 18, 74, w["t"].format(t=_num(t, 2, lang)), 8, 500, ink2, "middle"))
        good = mine is not None and _same_values(mine[f], course[f])
        right_ += good
        parts += _frame(x, 88, mine[f] if mine is not None else None, _COLORS[0] if good else _COLORS[1],
                        "" if good else "2 1.5")
        alt_rows.append(", ".join(_num(v, 1, lang) for v in mine[f]) if mine is not None else "-")
    parts += [_t(8, 146, w["from"], 8.5, 500, ink2), _t(8, 158, w["values"], 8.5, 500, ink2)]
    off = right_ < FRAMES
    height = _foot(w, parts, 168, right_, off, [])
    if off:
        key = _pick([got], {name: [_variant(code, "walk")(PLUS, RING, FRAMES)]
                            for name, code in (("sum", _WA_SUM), ("middle", _WA_MIDDLE), ("flip", _WA_FLIP))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, walk):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("walk", lang, parts, height, off, alt_rows, note_)


def _sound_text(v) -> str:
    """A sound of the learner's in a small cell: a text as it is, anything else as Python writes it, cut short."""
    return _cut(v if isinstance(v, str) else _written(v), 10)


def respond_picture(seen) -> str:
    """The made-up day of the sky: for each of its ten events, the sound the learner's respond plays, blue where it
    is the course's and purple where not, next to the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["respond"]
    fn = _fn(seen)
    got = _call(lambda: fn(copy.deepcopy(SKY), copy.deepcopy(SOUNDS))) if fn else None
    if got is _STOPPED or got is None:
        return _none(w)
    course = respond(SKY, SOUNDS)
    mine = got if type(got) is list and len(got) == len(SKY) else [got] + [""] * (len(SKY) - 1)
    ink2, ink3 = _COLORS[3], _COLORS[4]
    parts = [_t(8, 36, w["event"], 8, 500, ink3), _t(234, 36, w["mine"], 8, 500, ink3, "middle"),
             _t(322, 36, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (event, v, c) in enumerate(zip(SKY, mine, course)):
        y = 44 + i * 17
        good = type(got) is list and isinstance(v, str) and v == c
        right_ += good
        label = f"{i + 1}. {w['events'][event]}"
        parts.append(_t(8, y + 8.5, label, 8.5, 500, ink2))
        parts += _number_cell(194, y, _sound_text(v), good, 80.0)
        parts.append(_t(322, y + 8.5, c, 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_sound_text(v)}")
    y = 44 + len(SKY) * 17 + 6
    parts.append(_t(8, y + 8, w["sky"], 8.5, 500, ink2))
    off = right_ < len(SKY)
    height = _foot(w, parts, y + 16, right_, off, [])
    if off:
        key = _pick([got], {name: [_variant(code, "respond")(SKY, SOUNDS)]
                            for name, code in (("first", _RE_FIRST), ("all", _RE_ALL), ("skip", _RE_SKIP),
                                               ("stuck", _RE_STUCK))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, respond):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("respond", lang, parts, height, off, alt_rows, note_)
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

class Named:
    """A list or dict of the lesson's, written in the check's messages by its name, such as C.BOARD; the learner's
    function gets its own plain copy."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _written(value) -> str:
    """A value as Python writes it, with double quotes, and the names of a set from A to Z, so that a message reads
    the same in every run."""
    if isinstance(value, (set, frozenset)):
        return "{" + ", ".join(_written(v) for v in sorted(value)) + "}" if value else "set()"
    if isinstance(value, dict):
        return "{" + ", ".join(f"{_written(k)}: {_written(v)}" for k, v in value.items()) + "}"
    if isinstance(value, list):
        return "[" + ", ".join(_written(v) for v in value) + "]"
    if isinstance(value, tuple):
        return "(" + ", ".join(_written(v) for v in value) + ("," if len(value) == 1 else "") + ")"
    return repr(value).replace("'", '"')


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _ti(fill: str) -> str:
    return ("import numpy as np\n\n\ndef tilt(rows, cols, step, seed):\n    rng = np.random.default_rng(seed)\n"
            "    chance = rng.uniform(-1, 1, (rows, cols))\n    angles = np.zeros((rows, cols))\n"
            f"    for r in range(rows):\n        angles[r] = {fill}\n    return angles\n")


_TI_START = _ti("...")
_TI = _ti("chance[r] * r * step")
_TI_SAME = _ti("chance[r] * step")           # the same disorder in every row: the rule left out
_TI_EVEN = _ti("r * step")                   # every square of a row tilted alike: chance left out
_TI_NEXT = _ti("chance[r] * (r + 1) * step")   # the first row tilted too
_TI_FIXED = _ti("chance[r] * r * 5")         # almost: the step of the visible cases written in


def _wa(fill: str) -> str:
    return ("import numpy as np\n\n\ndef walk(a, b, steps):\n    a = np.array(a, dtype=float)\n"
            "    b = np.array(b, dtype=float)\n    frames = []\n    for i in range(steps):\n"
            f"        t = i / (steps - 1)\n        frames.append({fill})\n    return np.array(frames)\n")


_WA_START = _wa("...")
_WA = _wa("(1 - t) * a + t * b")
_WA_SUM = _wa("a + t * b")                   # b added on top of a, without taking a away
_WA_MIDDLE = _wa("(a + b) / 2")              # every frame the middle
_WA_FLIP = _wa("t * a + (1 - t) * b")        # from b to a
_WA_ROUND = _wa("np.round((1 - t) * a + t * b)")   # almost: whole values only


def _re(fill: str) -> str:
    return ("def respond(events, options):\n    used = {}\n    score = []\n    for event in events:\n"
            "        n = used.get(event, 0)\n        choices = options[event]\n"
            f"        score.append({fill})\n        used[event] = n + 1\n    return score\n")


_RE_START = _re("...")
_RE = _re("choices[n % len(choices)]")
_RE_FIRST = _re("choices[0]")                       # always the first sound of an event
_RE_ALL = _re("choices[len(score) % len(choices)]")   # counting all sounds, not those of this event
_RE_SKIP = _re("choices[(n + 1) % len(choices)]")     # starting at the second sound
_RE_STUCK = _re("choices[min(n, len(choices) - 1)]")  # almost: the last sound again once all are used

_SOUNDS = Named(SOUNDS, "C.SOUNDS")
_SKY = Named(SKY, "C.SKY")
_PLUS = Named(PLUS, "C.PLUS")
_RING = Named(RING, "C.RING")


def _named(value) -> Named:
    """A list or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_TI_HIDDEN = [(8, 12, 4, 1965), (1, 4, 5, 3), (4, 4, 0, 9), (5, 3, 10, 42), (2, 2, 5, 0), (6, 1, 2.5, 11),
              (3, 3, -5, 1965), (10, 10, 1, 2025)]
_WA_HIDDEN = [(_named([0, 1]), _named([1, 0]), 3), (_PLUS, _RING, 5), (_named([2, 4]), _named([2, 4]), 3),
              (_named([0]), _named([10]), 2), (_named([0]), _named([1]), 5), (_named([10, 0]), _named([0, 10]), 6),
              (_named([-4, 4]), _named([4, -4]), 3), (_named([1, 2, 3]), _named([3, 2, 1]), 5)]
_RE_HIDDEN = [(_SKY, _SOUNDS), (_named(["sun"] * 5), _SOUNDS), (_named(["plane", "plane", "plane", "plane"]), _SOUNDS),
              (_named([]), _SOUNDS), (_named(["a", "b", "a", "b", "a"]), _named({"a": ["x", "y"], "b": ["z"]})),
              (_named(["rain"] * 3), _named({"rain": ["r"]})),
              (_named(["clouds", "sun", "clouds", "clouds"]), _SOUNDS),
              (_named(["dark", "dark"]), _named({"dark": ["low", "lower", "lowest"]}))]
EXERCISES = {
    "tilt": FunctionBox(
        name="tilt",
        function="tilt",
        start=_TI_START,
        solution=_TI,
        visible=[(3, 2, 5, 1965), (2, 3, 5, 7)],
        hidden=_TI_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=tilt_picture,
        mistakes=[
            Mistake("same", wrong=_TI_SAME,
                    en="`{call}` gives {got}, and it should give {want}: every row is as disordered as the next, so "
                       "the first row is tilted too. The rule says the disorder grows with the row. What do you "
                       "multiply by, so that row 0 stays straight and row 2 tilts twice as much as row 1?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke rij is even rommelig, en zo staat de "
                       "eerste rij ook scheef. De regel zegt dat de rommel groeit met de rij. Waarmee vermenigvuldig "
                       "je, zodat rij 0 recht blijft en rij 2 twee keer zo scheef staat als rij 1?"),
            Mistake("even", wrong=_TI_EVEN,
                    en="`{call}` gives {got}, and it should give {want}: every square of a row tilts alike, so the "
                       "work has a rule but no chance. Which number of `chance` belongs to row `r`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk vierkant van een rij kantelt even ver, en "
                       "zo heeft het werk een regel maar geen toeval. Welke getallen van `chance` horen bij rij `r`?"),
            Mistake("next", wrong=_TI_NEXT,
                    en="`{call}` gives {got}, and it should give {want}: with `r + 1`, the first row is tilted "
                       "already. Which number makes row 0 straight?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `r + 1` staat de eerste rij al scheef. "
                       "Welk getal maakt rij 0 recht?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the tilts of row `r`: the numbers of chance of that row, times "
                            "`r`, times `step`.",
                      "nl": "Vervang de `...` door de kantelingen van rij `r`: de getallen van het toeval in deze rij, "
                            "keer `r`, keer `step`."},
            "arguments": _args_text("rows, cols, step, seed", {"en": "the rows, the columns, a step and a seed",
                                                                "nl": "de rijen, de kolommen, een stap en een seed"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does row `r` get `chance[r]`, times `r`, "
                            "times `step`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt rij `r` de waarde `chance[r]`, "
                            "keer `r`, keer `step`?"},
            "almost": {"en": "Right for the cases the check shows first, which both have a step of 5. But `{call}` "
                             "gives {got}, and it should give {want}. Do you use `step` itself?",
                       "nl": "Goed voor de eerste gevallen van de check, allebei met een stap van 5. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Gebruik je `step` zelf?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which choices are yours, and which are the "
                              "seed's?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke keuzes zijn van jou, en welke van "
                              "de seed?"},
        },
    ),
    "walk": FunctionBox(
        name="walk",
        function="walk",
        start=_WA_START,
        solution=_WA,
        visible=[(_named([0, 8]), _named([8, 0]), 5), (_named([0, 0, 9]), _named([9, 3, 0]), 4)],
        hidden=_WA_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=walk_picture,
        mistakes=[
            Mistake("sum", wrong=_WA_SUM,
                    en="`{call}` gives {got}, and it should give {want}: you add `b` on top of `a`, so the last "
                       "frame is `a + b`, not `b`. How much of `a` is left when `t` is 1?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt `b` op bij `a`, en zo is het laatste "
                       "beeld `a + b`, niet `b`. Hoeveel van `a` blijft er over als `t` 1 is?"),
            Mistake("middle", wrong=_WA_MIDDLE,
                    en="`{call}` gives {got}, and it should give {want}: every frame is the middle of the two works. "
                       "Which number changes from frame to frame?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk beeld is het midden van de twee werken. "
                       "Welk getal verandert van beeld tot beeld?"),
            Mistake("flip", wrong=_WA_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your walk goes from `b` to `a`. Which work "
                       "should the first frame show, when `t` is 0?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je wandeling gaat van `b` naar `a`. Welk werk "
                       "hoort het eerste beeld te tonen, als `t` 0 is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the frame at `t`: the share `1 - t` of `a`, plus the share `t` of "
                            "`b`.",
                      "nl": "Vervang de `...` door het beeld bij `t`: het deel `1 - t` van `a`, plus het deel `t` van "
                            "`b`."},
            "arguments": _args_text("a, b, steps", {"en": "two works and a number of frames",
                                                     "nl": "twee werken en een aantal beelden"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the frame at `t` the share `1 - t` of "
                            "`a`, plus the share `t` of `b`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is het beeld bij `t` het deel `1 - t` van "
                            "`a`, plus het deel `t` van `b`?"},
            "almost": {"en": "Right for the cases the check shows first, where every value is whole. But `{call}` "
                             "gives {got}, and it should give {want}. Do you round the values?",
                       "nl": "Goed voor de eerste gevallen van de check, waar elke waarde heel is. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Rond je de waarden af?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: is the middle frame a plus, a ring, or a new "
                              "work?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: is het middelste beeld een plus, een "
                              "ring, of een nieuw werk?"},
        },
    ),
    "respond": FunctionBox(
        name="respond",
        function="respond",
        start=_RE_START,
        solution=_RE,
        visible=[(_named(["sun", "plane", "plane", "clouds"]), _SOUNDS), (_named(["plane", "sun", "plane", "sun"]),
                                                                          _SOUNDS)],
        hidden=_RE_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=respond_picture,
        mistakes=[
            Mistake("first", wrong=_RE_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: an event always gets its first sound, so "
                       "the music repeats. Which number says how often this event came before?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een gebeurtenis krijgt altijd het eerste "
                       "geluid, en zo herhaalt de muziek zich. Welk getal zegt hoe vaak deze gebeurtenis al eerder "
                       "kwam?"),
            Mistake("all", wrong=_RE_ALL,
                    en="`{call}` gives {got}, and it should give {want}: `len(score)` counts all the sounds so far, "
                       "of every event. Which number counts only this event?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len(score)` telt alle geluiden tot nu toe, "
                       "van elke gebeurtenis. Welk getal telt alleen deze gebeurtenis?"),
            Mistake("skip", wrong=_RE_SKIP,
                    en="`{call}` gives {got}, and it should give {want}: the first time an event comes, `n` is 0, and "
                       "`n + 1` skips its first sound. Which position does the first sound have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de eerste keer dat een gebeurtenis komt is `n` "
                       "0, en `n + 1` slaat het eerste geluid over. Op welke plek staat het eerste geluid?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the sound for this event: the next of its `choices`, starting "
                            "over with `%` once all are used.",
                      "nl": "Vervang de `...` door het geluid voor deze gebeurtenis: het volgende uit de `choices`, "
                            "met `%` opnieuw vanaf het begin als alle geluiden gebruikt zijn."},
            "arguments": _args_text("events, options", {"en": "the events and the sounds for each event",
                                                         "nl": "de gebeurtenissen en de geluiden per gebeurtenis"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the event that came `n` times "
                            "before get the sound at place `n` of `choices`, counted again from 0 once all are used?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt de gebeurtenis die al `n` keer "
                            "eerder kwam het geluid op plek `n` van `choices`, opnieuw geteld vanaf 0 als alle geluiden "
                            "gebruikt zijn?"},
            "almost": {"en": "Right for the cases the check shows first, where no event comes more often than it has "
                             "sounds. But `{call}` gives {got}, and it should give {want}. Does an event start over "
                             "at its first sound once all are used?",
                       "nl": "Goed voor de eerste gevallen van de check, waar geen gebeurtenis vaker komt dan er "
                             "geluiden zijn. Alleen geeft `{call}` {got}, en het moet {want} zijn. Begint een "
                             "gebeurtenis opnieuw bij het eerste geluid als alle geluiden gebruikt zijn?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which part of the music did the composer "
                              "choose, and which part did the sky choose?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk deel van de muziek koos de "
                              "componist, en welk deel koos de lucht?"},
        },
    ),
}

REQUIRED = ["tilt", "walk", "respond", "recall"]

CASES = [
    ("tilt", _TI_START, "empty", None),
    ("tilt", "", "empty", None),
    ("tilt", _TI, "correct", None),
    ("tilt", _ti("r * step * chance[r]"), "correct", None),
    ("tilt", _ti("chance[r, :] * (r * step)"), "correct", None),
    ("tilt", _TI_SAME, "wrong", "same"),
    ("tilt", _TI_EVEN, "wrong", "even"),
    ("tilt", _TI_NEXT, "wrong", "next"),
    ("tilt", _TI_FIXED, "almost", None),
    ("tilt", _ti("chance[r] * r + step"), "wrong", None),
    ("tilt", _ti("chance[r] * r *"), "error", None),
    ("tilt", _TI.replace("def tilt(rows, cols, step, seed):", "def tilt(rows, cols, step):"), "error", "arguments"),
    ("tilt", _TI.replace("    return angles\n", "    answer = angles\n"), "wrong", "no-return"),
    ("tilt", _TI.replace("    return angles\n", "    print(angles)\n"), "wrong", "prints"),
    ("tilt", _TI + "    more = ...\n", "wrong", "dots-left"),
    ("tilt", "x = 1\n", "wrong", "no-function"),
    ("walk", _WA_START, "empty", None),
    ("walk", "", "empty", None),
    ("walk", _WA, "correct", None),
    ("walk", _wa("a + t * (b - a)"), "correct", None),
    ("walk", _wa("a * (1 - t) + b * t"), "correct", None),
    ("walk", _WA_SUM, "wrong", "sum"),
    ("walk", _WA_MIDDLE, "wrong", "middle"),
    ("walk", _WA_FLIP, "wrong", "flip"),
    ("walk", _WA_ROUND, "almost", None),
    ("walk", _wa("(1 - t) * a - t * b"), "wrong", None),
    ("walk", _wa("(1 - t) * a +"), "error", None),
    ("walk", _WA.replace("def walk(a, b, steps):", "def walk(a, b):"), "error", "arguments"),
    ("walk", _WA.replace("    return np.array(frames)\n", "    answer = np.array(frames)\n"), "wrong", "no-return"),
    ("walk", _WA.replace("    return np.array(frames)\n", "    print(np.array(frames))\n"), "wrong", "prints"),
    ("walk", _WA + "    more = ...\n", "wrong", "dots-left"),
    ("walk", "x = 1\n", "wrong", "no-function"),
    ("respond", _RE_START, "empty", None),
    ("respond", "", "empty", None),
    ("respond", _RE, "correct", None),
    ("respond", _re("options[event][n % len(options[event])]"), "correct", None),
    ("respond", _re("choices[n - n // len(choices) * len(choices)]"), "correct", None),
    ("respond", _RE_FIRST, "wrong", "first"),
    ("respond", _RE_ALL, "wrong", "all"),
    ("respond", _RE_SKIP, "wrong", "skip"),
    ("respond", _RE_STUCK, "almost", None),
    ("respond", _re("choices[-1]"), "wrong", None),
    ("respond", _re("choices[n %"), "error", None),
    ("respond", _RE.replace("def respond(events, options):", "def respond(events):"), "error", "arguments"),
    ("respond", _RE.replace("    return score\n", "    answer = score\n"), "wrong", "no-return"),
    ("respond", _RE.replace("    return score\n", "    print(score)\n"), "wrong", "prints"),
    ("respond", _RE + "    more = ...\n", "wrong", "dots-left"),
    ("respond", "x = 1\n", "wrong", "no-function"),
]
