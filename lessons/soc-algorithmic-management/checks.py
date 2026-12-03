# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-algorithmic-management: flagged gives the made-up couriers whose average rating is below a
threshold; window_mean gives the mean of the last n ratings of a courier; unlucky simulates 1000 made-up couriers who
are all equally good, and gives the share in percent whose mean over n ratings falls below a threshold by chance.

Sources, read on 3 December 2026.
- Min Kyung Lee, Daniel Kusbit, Evan Metsky and Laura Dabbish, Working with Machines: The Impact of Algorithmic and
  Data-Driven Management on Human Workers, CHI 2015, Seoul, 18-23 April 2015, pages 1603-1612,
  https://minlee.ischool.utexas.edu/materials/Publication/2015-CHI_algorithmic_management.pdf: "We call software
  algorithms that assume managerial functions" ... "surrounding institutional devices that support algorithms in
  practice algorithmic management."; "we interviewed 21 drivers with Uber and Lyft"; "a rating below 4.7 became a
  source of disappointment, frustration, and fear of losing their jobs"; "The rating averages scores from one hundred
  or more rides."; "Drivers with more knowledge created workarounds to avoid undesirable assignments".
- Alex Rosenblat and Luke Stark, Algorithmic Labor and Information Asymmetries: A Case Study of Uber's Drivers,
  International Journal of Communication 10, 2016, pages 3758-3784,
  https://ijoc.org/index.php/ijoc/article/download/4892/1739: a study of driver forums from December 2014 to September
  2015; "passengers are empowered to act as middle managers over drivers"; "Drivers need to maintain a rating of
  around 4.6/5 to remain active on the app"; "although this requirement can vary by city"; "Passengers rate drivers on
  a scale of one to five stars, and drivers' ratings are averaged to reflect their last 500 rated trips"; "some
  drivers receive deactivation notices if their previous 25 or 50 trips receive low ratings"; deactivation means
  "being suspended or removed permanently from the system".
- Directive (EU) 2024/2831 of the European Parliament and of the Council of 23 October 2024 on improving working
  conditions in platform work, published 11 November 2024, in force 1 December 2024: the summary of EU-OSHA,
  https://osha.europa.eu/en/legislation/directive/directive-20242831eu-platform-work, "in particular the right to
  override automated decisions"; Member States adopt what is "necessary to comply with this Directive by 2 December
  2026"; the recitals in the copy at https://homepages.ucl.ac.uk/~ucqnmve/laws/pwd.html: on decisions to restrict,
  suspend or terminate the contractual relationship or the account, "such decisions should always be taken by a human
  being."; a reply to a request for review "in any event within two weeks of receipt of the request."; no processing
  of "any personal data on the emotional or psychological state of persons performing platform work"; these rules
  "should also apply to persons performing platform work who do not have an employment relationship."; "a contractual
  relationship should be legally presumed to be an employment relationship" where facts indicating direction and
  control are found.
- Gerechtshof Amsterdam, 4 April 2023, ECLI:NL:GHAMS:2023:793, ECLI:NL:GHAMS:2023:796 and ECLI:NL:GHAMS:2023:804,
  London drivers backed by the App Drivers & Couriers Union against Uber and Ola, in the news of rechtspraak.nl,
  https://www.rechtspraak.nl/organisatie-en-contact/organisatie/gerechtshoven/gerechtshof-amsterdam/nieuws/2023/04/uber-en-ola-cabs-moeten-londense-taxichauffeurs-beter-informeren-over-automatische-besluiten:
  Uber closed accounts of drivers on suspicion of fraud; "Bij het nemen van deze besluiten wordt de chauffeur niet
  gehoord."; "besluiten die volledig geautomatiseerd en zonder menselijke tussenkomst worden genomen"; Uber and Ola
  must explain on which factors these decisions rest.
- Wet op de ondernemingsraden, article 27, paragraph 1, points k and l, in the English translation of the SER, last
  updated February 2024, without legal force,
  https://www.ser.nl/-/media/ser/downloads/engels/2023/works-councils-act-jan2023.pdf: point l, "Regulations relating
  to measures aimed at or suitable for monitoring or checking the attendance,"; paragraph 5: a decision taken without
  the endorsement of the works council is invalid if the works council objects in writing within one month.

The couriers, their ratings, the rule and the chance of a 1-star rating are made up by the course: they show the
ideas of the sources, not their measurements. The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math
import re

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake
LESSON = "soc-algorithmic-management"
LANGS = ("en", "nl")

THRESHOLD = 4.6   # the made-up rule: an account closes when the average rating is below this
P_ONE = 0.05      # the made-up chance that a customer gives 1 star; otherwise the customer gives 5 stars
SEED = 2026
WINDOWS = [25, 50, 100, 500]
# made-up couriers who are all equally good: the average of the last 25 ratings of each, where each rating was 1 star
# with the chance P_ONE and 5 stars otherwise; the averages differ only by chance
AVERAGES = {"Ada": 5.0, "Bram": 4.84, "Cem": 4.84, "Dana": 4.68, "Eli": 5.0, "Fay": 4.52, "Gus": 4.84, "Hira": 4.68,
            "Ivo": 4.84, "Jet": 5.0, "Kai": 4.36, "Lin": 4.84}
# the made-up ratings of one good courier, oldest first: 500 ratings, of which the ratings at these places are 1 star
ONES = [65, 68, 105, 157, 162, 201, 202, 207, 240, 257, 266, 279, 320, 339, 349, 364, 365, 387, 398, 400, 429, 474,
        476, 477, 499]
STARS = [1 if k in ONES else 5 for k in range(500)]


def flagged(averages, threshold):
    """The names of the couriers whose average is below the threshold, in the order of the dict."""
    names = []
    for name, average in averages.items():
        if average < threshold:
            names.append(name)
    return names


def window_mean(ratings, n):
    """The mean of the last n ratings, rounded to 2 decimals."""
    window = ratings[-n:]
    return round(np.mean(window), 2)


def unlucky(seed, n, threshold):
    """The share in percent of 1000 made-up couriers, all equally good, whose mean over n ratings is below the
    threshold: each rating is 1 star with the chance P_ONE, and 5 stars otherwise."""
    rng = np.random.default_rng(seed)
    one_star = rng.random(size=(1000, n)) < P_ONE
    stars = 5 - 4 * one_star
    means = stars.mean(axis=1)
    return round(100 * np.mean(means < threshold), 1)


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "flagged": {t: flagged(AVERAGES, t) for t in (4.5, 4.6, 4.7)},
        "windows": {n: float(window_mean(STARS, n)) for n in WINDOWS},
        "first": float(round(np.mean(STARS[:25]), 2)),
        "unlucky": {n: float(unlucky(SEED, n, THRESHOLD)) for n in WINDOWS},
        "unlucky_47": float(unlucky(SEED, 25, 4.7)),
        "ones": len(ONES),
        "ones_last": {n: sum(1 for x in STARS[-n:] if x == 1) for n in WINDOWS},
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
        "title": "A boss made of code",
        "steps": ["Customers rate each trip or delivery: 1 to 5 stars",
                  "The app averages the last ratings: 25, 50 or 500",
                  "A rule checks: below 4.6, the account closes"],
        "outcomes": [["Fully automatic: no person", "looks, often no reasons"],
                     ["EU directive (2024): a person", "decides, explains, reviews"]],
        "sources": ["Rosenblat and Stark (2016); Gerechtshof Amsterdam (2023);",
                    "Directive (EU) 2024/2831. Thresholds vary by city."],
        "alt": "A flow in three steps: customers rate each trip or delivery with 1 to 5 stars; the app averages the "
               "last ratings, over 25, 50 or 500 trips; a rule checks whether the average is below 4.6, and then the "
               "account closes. Two ways it can go: fully automatic, with no person looking and often no reasons, or "
               "under the EU Platform Work Directive of 2024, where a person decides, explains the decision and "
               "reviews it on request.",
    },
    "nl": {
        "title": "Een baas van code",
        "steps": ["Klanten geven elke rit of bezorging 1 tot 5 sterren",
                  "De app middelt de laatste beoordelingen: 25, 50 of 500",
                  "Een regel toetst: onder 4,6 gaat het account dicht"],
        "outcomes": [["Volledig automatisch: geen", "mens kijkt, vaak zonder reden"],
                     ["EU-richtlijn (2024): een mens", "beslist, legt uit, herziet"]],
        "sources": ["Rosenblat en Stark (2016); Gerechtshof Amsterdam (2023);",
                    "Richtlijn (EU) 2024/2831. De grens verschilt per stad."],
        "alt": "Een stroom in drie stappen: klanten geven elke rit of bezorging 1 tot 5 sterren; de app middelt de "
               "laatste beoordelingen, over 25, 50 of 500 ritten; een regel toetst of het gemiddelde onder 4,6 ligt, "
               "en dan gaat het account dicht. Twee mogelijke wegen: volledig automatisch, zonder mens en vaak zonder "
               "reden, of onder de Europese richtlijn platformwerk van 2024, met een mens voor het besluit, een "
               "uitleg en een herziening op verzoek.",
    },
}


def _arrow(x: float, y1: float, y2: float) -> list:
    """A short arrow down, in ink."""
    ink3 = "var(--ea-ink-3)"
    return [_line(x, y1, x, y2, ink3, 1.1), _line(x - 3, y2 - 3.5, x, y2, ink3, 1.1),
            _line(x + 3, y2 - 3.5, x, y2, ink3, 1.1)]


def idea_picture(lang: str) -> str:
    """A flow in ink only: three steps from the ratings of customers to a rule that closes an account, then two ways
    it can go, fully automatic or with a person who decides, explains and reviews."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 11, 700, ink)]
    for k, step in enumerate(w["steps"]):
        y = 24 + 34 * k
        parts += [_rect(8, y, 314, 22, "var(--ea-inset)", ink3, rx=3), _t(16, y + 14.5, step, 8.5, 600, ink)]
        if k < len(w["steps"]) - 1:
            parts += _arrow(165, y + 22, y + 34)
    top = 24 + 34 * (len(w["steps"]) - 1) + 22
    parts += [_line(165, top, 165, top + 7, ink3, 1.1), _line(84, top + 7, 246, top + 7, ink3, 1.1)]
    parts += _arrow(84, top + 7, top + 16) + _arrow(246, top + 7, top + 16)
    for k, lines in enumerate(w["outcomes"]):
        x = 8 + 162 * k
        parts.append(_rect(x, top + 16, 152, 32, "none", ink3, rx=3))
        parts += [_t(x + 7, top + 29 + 11 * j, line, 8, 500 if j else 600, ink2 if j else ink)
                  for j, line in enumerate(lines)]
    y = top + 62
    parts += [_line(8, y - 6, 322, y - 6, ink3, 0.8),
              _t(8, y + 6, w["sources"][0], 8, 500, ink3), _t(8, y + 17, w["sources"][1], 8, 500, ink3)]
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
        "yours": {"flagged": "your flagged", "window_mean": "your window_mean", "unlucky": "your unlucky"},
        "alt": {"flagged": "For the thresholds 4.6 and 4.7, the made-up couriers on an axis of average ratings, and "
                           "the couriers your flagged gives: {rows}.",
                "window_mean": "The 500 made-up ratings of one courier, and the mean your window_mean gives for the "
                               "last 25, 50, 100 and all 500 ratings: {rows}.",
                "unlucky": "For 25, 50, 100 and 500 ratings per courier, the share in percent of good couriers below "
                           "4.6 that your unlucky gives: {rows}."},
        "flagged": {
            "title": "Your flagged, threshold by threshold",
            "intro": "For the thresholds 4.6 and 4.7, a dot for each made-up courier at the average of its last 25 "
                     "ratings, with a dashed line at the threshold. The couriers your flagged(C.AVERAGES, threshold) "
                     "gives are filled, and the cell on the right counts them.",
            "none": "No picture yet: once your function gives a list of names for each threshold, it appears here.",
            "right": "Right: at 4.6, Fay and Kai lose their account; at 4.7, Dana and Hira as well. Yet all 12 "
                     "couriers are equally good: each customer gives 1 star with the same chance of 5 percent. Their "
                     "averages differ by chance alone.",
            "above": "Your lists hold the couriers above the threshold, the ones who keep their account. Which sign "
                     "is True below it?",
            "fixed": "Both lists are the same, those of 4.6. Does your code use the threshold it gets?",
            "off": "Some lists differ from the course. Does your code keep the names whose average is below the "
                   "threshold?",
            "elsewhere": "Right for these two thresholds, but not in every case of the check. What about a courier "
                         "exactly at the threshold?",
            "axis": "average of the last 25 ratings",
            "head": "flagged",
            "rule": "below {t}",
            "list": "your list: {names}",
            "nobody": "nobody",
            "extra": "names the course does not know: {names}",
            "count": "right for {n} of 2 thresholds",
        },
        "window_mean": {
            "title": "Your window_mean, window by window",
            "intro": "The 500 made-up ratings of one good courier, oldest on the left, with a tick for each 1-star "
                     "rating. Below, a bar over the ratings of each window, and in the cell the mean your "
                     "window_mean(C.STARS, n) gives.",
            "none": "No picture yet: once your function gives a number for each window, it appears here.",
            "right": "Right: the last 25 ratings hold three ratings of 1 star, a mean of 4.52, below 4.6. Over 50 "
                     "ratings the mean is 4.68, over 100 it is 4.76, and over all 500 it is 4.8. In a longer window, "
                     "one bad week weighs less.",
            "first": "Your means are those of the first ratings, the oldest ones. How do you take the newest?",
            "all": "Every window gets the mean of all 500 ratings. How do you keep only the last n?",
            "one": "Your numbers are single ratings, 5 or 1. What does a colon add between the square brackets?",
            "short": "Your windows leave out the newest rating. What happens without an end after the colon?",
            "off": "Some means differ from the course. Does window hold the last n ratings?",
            "elsewhere": "Right for this courier, but not in every case of the check. What if a courier has more than "
                         "500 ratings?",
            "ones": "a tick for each 1-star rating",
            "oldest": "oldest",
            "newest": "newest",
            "head": "mean",
            "last": "last {n}",
            "every": "all {n}",
            "below": "below {t}",
            "count": "right for {n} of 4 windows",
        },
        "unlucky": {
            "title": "Your unlucky, window by window",
            "intro": "For 25, 50, 100 and 500 ratings per courier, a bar as long as the share in percent of 1000 "
                     "good couriers below 4.6 that your unlucky(2026, n, 4.6) gives, with a gray line at the course's "
                     "answer.",
            "none": "No picture yet: once your function gives a number for each window, it appears here.",
            "right": "Right: with 25 ratings, 13 percent of good couriers fall below 4.6 by chance, 130 of 1000. "
                     "With 50 ratings, 4.5 percent; with 100, 2 percent; with 500, nobody. The longer the window, the "
                     "less chance decides who loses the account.",
            "above": "Your bars are all at 100 percent: almost every rating became 1 star. Which sign gives True in "
                     "5 of 100 cases?",
            "turned": "Your bars are all at 0: your matrix has n rows and 1000 columns. Which number comes first in "
                      "size?",
            "fixed": "All your bars are as long as the one of 25 ratings. Does your code use the n it gets?",
            "off": "Some numbers differ from the course. Does one_star hold True where a random number from rng is "
                   "below P_ONE, for 1000 rows and n columns?",
            "elsewhere": "Right for seed 2026, but not in every case of the check. Does your code use the rng it gets?",
            "head": "good couriers below {t}, in %",
            "ratings": "{n} ratings",
            "count": "right for {n} of 4 windows",
        },
    },
    "nl": {
        "yours": {"flagged": "jouw flagged", "window_mean": "jouw window_mean", "unlucky": "jouw unlucky"},
        "alt": {"flagged": "Voor de grenzen 4,6 en 4,7 de verzonnen bezorgers op een as van gemiddelde "
                           "beoordelingen, en de bezorgers volgens jouw flagged: {rows}.",
                "window_mean": "De 500 verzonnen beoordelingen van één bezorger, en het gemiddelde van jouw "
                               "window_mean over de laatste 25, 50, 100 en alle 500 beoordelingen: {rows}.",
                "unlucky": "Voor 25, 50, 100 en 500 beoordelingen per bezorger het aandeel goede bezorgers onder 4,6 "
                           "in procent volgens jouw unlucky: {rows}."},
        "flagged": {
            "title": "Jouw flagged, grens voor grens",
            "intro": "Voor de grenzen 4,6 en 4,7 een stip voor elke verzonnen bezorger op het gemiddelde van de "
                     "laatste 25 beoordelingen, met een gestippelde lijn op de grens. De bezorgers uit jouw "
                     "flagged(C.AVERAGES, threshold) zijn gevuld, en het vak rechts telt deze bezorgers.",
            "none": "Nog geen afbeelding: zodra je functie voor elke grens een lijst met namen geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: bij 4,6 raken Fay en Kai het account kwijt, bij 4,7 ook Dana en Hira. Toch zijn alle 12 "
                     "bezorgers even goed: elke klant geeft met dezelfde kans van 5 procent 1 ster. Alleen het toeval "
                     "maakt de gemiddelden verschillend.",
            "above": "Je lijsten bevatten de bezorgers boven de grens, de bezorgers met een veilig account. Welk teken "
                     "geeft True onder de grens?",
            "fixed": "Beide lijsten zijn gelijk, de lijst bij 4,6. Gebruikt je code de grens van de aanroep?",
            "off": "Sommige lijsten wijken af van de course. Houdt je code de namen met een gemiddelde onder de "
                   "grens?",
            "elsewhere": "Goed voor deze twee grenzen, maar niet in elk geval van de check. Wat doet je code met een "
                         "bezorger precies op de grens?",
            "axis": "gemiddelde van de laatste 25 beoordelingen",
            "head": "gemarkeerd",
            "rule": "onder {t}",
            "list": "jouw lijst: {names}",
            "nobody": "niemand",
            "extra": "namen buiten de course: {names}",
            "count": "goed voor {n} van de 2 grenzen",
        },
        "window_mean": {
            "title": "Jouw window_mean, venster voor venster",
            "intro": "De 500 verzonnen beoordelingen van één goede bezorger, de oudste links, met een streepje voor "
                     "elke beoordeling van 1 ster. Daaronder een balk over de beoordelingen van elk venster, en in het "
                     "vak het gemiddelde uit jouw window_mean(C.STARS, n).",
            "none": "Nog geen afbeelding: zodra je functie voor elk venster een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: de laatste 25 beoordelingen bevatten drie keer 1 ster, een gemiddelde van 4,52, onder 4,6. "
                     "Over 50 beoordelingen is het gemiddelde 4,68, over 100 is het 4,76, en over alle 500 is het 4,8. "
                     "In een langer venster weegt één slechte week minder zwaar.",
            "first": "Je gemiddelden horen bij de eerste beoordelingen, de oudste. Hoe neem je de nieuwste?",
            "all": "Elk venster krijgt het gemiddelde van alle 500 beoordelingen. Hoe houd je alleen de laatste n "
                   "over?",
            "one": "Je getallen zijn losse beoordelingen, 5 of 1. Wat voegt een dubbele punt tussen de vierkante "
                   "haken toe?",
            "short": "Je vensters laten de nieuwste beoordeling weg. Wat gebeurt er zonder einde na de dubbele punt?",
            "off": "Sommige gemiddelden wijken af van de course. Bevat window de laatste n beoordelingen?",
            "elsewhere": "Goed voor deze bezorger, maar niet in elk geval van de check. Wat als een bezorger meer dan "
                         "500 beoordelingen heeft?",
            "ones": "een streepje voor elke beoordeling van 1 ster",
            "oldest": "oudste",
            "newest": "nieuwste",
            "head": "gemiddelde",
            "last": "laatste {n}",
            "every": "alle {n}",
            "below": "onder {t}",
            "count": "goed voor {n} van de 4 vensters",
        },
        "unlucky": {
            "title": "Jouw unlucky, venster voor venster",
            "intro": "Voor 25, 50, 100 en 500 beoordelingen per bezorger een balk zo lang als het aandeel van 1000 "
                     "goede bezorgers onder 4,6 in procent volgens jouw unlucky, met seed 2026 en grens 4,6, met een "
                     "grijze lijn op het antwoord van de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elk venster een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: met 25 beoordelingen zakt 13 procent van de goede bezorgers bij toeval onder 4,6, 130 van "
                     "de 1000. Met 50 beoordelingen is het 4,5 procent, met 100 is het 2 procent, en met 500 niemand. "
                     "Hoe langer het venster, hoe minder het toeval beslist over het account.",
            "above": "Je balken staan allemaal op 100 procent: bijna elke beoordeling werd 1 ster. Welk teken geeft "
                     "True in 5 van de 100 gevallen?",
            "turned": "Je balken staan allemaal op 0: je matrix heeft n rijen en 1000 kolommen. Welk getal komt eerst "
                      "in size?",
            "fixed": "Al je balken zijn even lang als de balk van 25 beoordelingen. Gebruikt je code de n van de "
                     "aanroep?",
            "off": "Sommige getallen wijken af van de course. Bevat one_star True waar een willekeurig getal van rng "
                   "onder P_ONE ligt, voor 1000 rijen en n kolommen?",
            "elsewhere": "Goed voor seed 2026, maar niet in elk geval van de check. Gebruikt je code de rng van de "
                         "aanroep?",
            "head": "goede bezorgers onder {t}, in %",
            "ratings": "{n} beoordelingen",
            "count": "goed voor {n} van de 4 vensters",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int, a float or a bool."""
    return v.item() if hasattr(v, "item") and not isinstance(v, (str, bytes)) else v


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a value as Python prints it, a float with its decimal point. Text with a backtick or a
    brace goes in a code element with the braces as entities, so it cannot read as a placeholder."""
    text_ = _written(_py(v)) if isinstance(_py(v), (dict, list, tuple, set, frozenset, float)) else check._as_value(_py(v))
    if "`" not in text_ and "{" not in text_ and "}" not in text_:
        return f"`{text_}`"
    return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(check.same_value(_py(g), course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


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


def _number(v) -> bool:
    """True for a finite number that is not True or False."""
    v = _py(v)
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _which(mine: list, variants: dict) -> str:
    """The key of the first known answer that gives the same picture as the learner's, or "off"."""
    for key, rows in variants.items():
        if len(mine) == len(rows) and all(check.same_value(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _d(v: float, lang: str) -> str:
    """A number of the data as the text writes it, with a decimal comma in Dutch."""
    text_ = f"{v:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _learner(v) -> str:
    """A value of the learner's in a cell, with its decimal point in both languages."""
    return _cut(_written(v))


def _numbers_of(seen, cases: list):
    """The learner's function on each case, as a list of plain numbers, or None."""
    fn = _fn(seen)
    if fn is None:
        return None, None
    got = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(got) is not list or len(got) != len(cases) or not all(_number(g) for g in got):
        return fn, None
    return fn, [_py(g) for g in got]


_FT = (4.6, 4.7)                                      # flagged: the thresholds of the picture
_FX0, _FX1, _FV0, _FV1 = 64.0, 286.0, 4.3, 5.05       # flagged: the axis of average ratings


def _fx(v: float) -> float:
    return _FX0 + (min(max(v, _FV0), _FV1) - _FV0) / (_FV1 - _FV0) * (_FX1 - _FX0)


def _names_of(seen):
    """The learner's flagged on C.AVERAGES for each threshold of the picture, as lists of names, or None."""
    fn = _fn(seen)
    if fn is None:
        return None, None
    got = _call(lambda: [fn(copy.deepcopy(AVERAGES), t) for t in _FT])
    if type(got) is not list or len(got) != len(_FT):
        return fn, None
    if not all(isinstance(g, (list, tuple)) and all(isinstance(x, str) for x in g) for g in got):
        return fn, None
    return fn, [list(g) for g in got]


def flagged_picture(seen) -> str:
    """For two thresholds, a dot for each made-up courier at its average on an axis of ratings, with a dashed line at
    the threshold; the couriers the learner's flagged gives are filled, and their count is in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["flagged"]
    fn, got = _names_of(seen)
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [flagged(AVERAGES, t) for t in _FT]
    good = [g == v for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t(_FX0, 30, w["axis"], 8, 600, ink2), _t(322, 30, w["head"], 8, 600, ink2, "end")]
    for v in (4.4, 4.6, 4.8, 5.0):
        parts.append(_t(_fx(v), 42, _d(v, lang), 8, 500, ink3, "middle"))
    alt_rows, extra = [], set()
    for k, t in enumerate(_FT):
        top = 50 + 64 * k
        base = top + 32
        mine = set(got[k])
        extra |= mine - set(AVERAGES)
        parts += [_t(8, top + 14, w["rule"].format(t=_d(t, lang)), 8.5, 700, ink),
                  _line(_FX0, base, _FX1, base, ink3, 0.8),
                  _line(_fx(t), top + 2, _fx(t), base + 4, ink2, 1.2, "3 2")]
        stacked = {}
        for name, v in AVERAGES.items():
            j = stacked.get(v, 0)
            stacked[v] = j + 1
            y = base - 4.5 - 5.2 * j
            if name in mine:
                fill, stroke = (pred, pred) if good[k] else ("var(--ea-loss-wash)", loss)
            else:
                fill, stroke = "none", ink3
            parts.append(f'<circle cx="{_fx(v):.1f}" cy="{y:.1f}" r="2.4" style="fill:{fill};stroke:{stroke};'
                         f'stroke-width:1.2"/>')
        shown = ", ".join(got[k]) if got[k] else w["nobody"]
        parts.append(_t(_FX0, base + 14, _wrap(w["list"].format(names=shown), 52, 1)[0], 8, 500, ink2))
        parts += _number_cell(296, top + 18, _learner(len(got[k])), good[k], 26)
        alt_rows.append(f"{_d(t, lang)}: {shown}")
    height = _foot(w, parts, 50 + 64 * len(_FT) - 4, sum(good), off, sorted(extra))
    if off:
        key = _which(got, {"above": [[n for n, v in AVERAGES.items() if v > t] for t in _FT],
                           "fixed": [flagged(AVERAGES, 4.6) for _ in _FT]})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, flagged):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("flagged", lang, parts, height, off, alt_rows, note)


_WX0, _WX1 = 64.0, 288.0   # window_mean: the line of the 500 ratings, oldest left


def _wx(k: float) -> float:
    return _WX0 + k / len(STARS) * (_WX1 - _WX0)


def _window_values(take) -> list:
    """window_mean of C.STARS for each window of the picture, with take(ratings, n) in the place of the course's
    window."""
    return [round(float(np.mean(take(STARS, n))), 2) for n in WINDOWS]


def window_mean_picture(seen) -> str:
    """The 500 ratings of the made-up courier on a line, a tick for each 1-star rating, then for each window a bar over
    its ratings and the learner's mean in a cell, with a note when that mean is below the threshold."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["window_mean"]
    fn, got = _numbers_of(seen, [(STARS, n) for n in WINDOWS])
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [window_mean(STARS, n) for n in WINDOWS]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t(8, 32, w["ones"], 8, 600, ink2), _line(_WX0, 46, _WX1, 46, ink3, 0.8),
             _t(_WX0, 60, w["oldest"], 8, 500, ink3), _t(_WX1, 60, w["newest"], 8, 500, ink3, "end"),
             _t(322, 32, w["head"], 8, 600, ink2, "end")]
    for k in ONES:
        parts.append(_rect(_wx(k + 0.5) - 0.6, 40, 1.2, 12, ink2, rx=0))
    alt_rows = []
    for k, n in enumerate(WINDOWS):
        y = 78 + 20 * k
        start = _wx(len(STARS) - n)
        parts += [_t(8, y + 3, w["every"].format(n=n) if n == len(STARS) else w["last"].format(n=n), 8.5, 600, ink2),
                  _rect(start, y - 4, _WX1 - start, 8, "var(--ea-inset)", ink3, rx=1.5)]
        if got[k] < THRESHOLD:
            parts.append(_t(start - 4, y + 3, w["below"].format(t=_d(THRESHOLD, lang)), 8, 600, ink2, "end"))
        parts += _number_cell(296, y - 5.5, _learner(got[k]), good[k], 28)
        alt_rows.append(f"{n} {got[k]:g}")
    height = _foot(w, parts, 78 + 20 * len(WINDOWS) - 4, sum(good), off, [])
    if off:
        key = _which(got, {"first": _window_values(lambda r, n: r[:n]),
                           "all": _window_values(lambda r, n: r),
                           "one": _window_values(lambda r, n: r[-n]),
                           "short": _window_values(lambda r, n: r[-n:-1])})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, window_mean):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("window_mean", lang, parts, height, off, alt_rows, note)


_UB, _UPX = 112.0, 8.0   # unlucky: where the bars start, and the pixels for one percent


def _unlucky_values(draw) -> list:
    """unlucky with seed 2026 and the threshold of the lesson for each window of the picture, with draw(rng, n) in the
    place of the course's draw."""
    out = []
    for n in WINDOWS:
        rng = np.random.default_rng(SEED)
        means = (5 - 4 * draw(rng, n)).mean(axis=1)
        out.append(round(float(100 * np.mean(means < THRESHOLD)), 1))
    return out


def unlucky_picture(seen) -> str:
    """For each window, a bar as long as the share in percent of good couriers that the learner's unlucky gives below
    the threshold, with a gray line at the course's answer and the learner's number in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["unlucky"]
    fn, got = _numbers_of(seen, [(SEED, n, THRESHOLD) for n in WINDOWS])
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [unlucky(SEED, n, THRESHOLD) for n in WINDOWS]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t(_UB, 30, w["head"].format(t=_d(THRESHOLD, lang)), 8, 600, ink2)]
    for v in (0, 5, 10, 15, 20):
        parts += [_t(_UB + v * _UPX, 42, str(v), 8, 500, ink3, "middle"),
                  _line(_UB + v * _UPX, 46, _UB + v * _UPX, 46 + 22 * len(WINDOWS), ink3, 0.8 if v == 0 else 0.5,
                        "" if v == 0 else "2 2")]
    alt_rows = []
    for k, n in enumerate(WINDOWS):
        y = 58 + 22 * k
        length = min(max(got[k], 0), 21.5) * _UPX
        parts += [_t(8, y + 3, w["ratings"].format(n=n), 8.5, 600, ink2),
                  _rect(_UB, y - 5, length, 10, "var(--ea-pred-wash)" if good[k] else "var(--ea-loss-wash)",
                        pred if good[k] else loss, rx=2),
                  _line(_UB + want[k] * _UPX, y - 8, _UB + want[k] * _UPX, y + 8, ink3, 1.6)]
        parts += _number_cell(292, y - 5.5, _learner(got[k]), good[k], 30)
        alt_rows.append(f"{n} {got[k]:g}")
    height = _foot(w, parts, 58 + 22 * len(WINDOWS) - 2, sum(good), off, [])
    if off:
        key = _which(got, {"above": _unlucky_values(lambda rng, n: rng.random(size=(1000, n)) > P_ONE),
                           "turned": _unlucky_values(lambda rng, n: rng.random(size=(n, 1000)) < P_ONE),
                           "fixed": _unlucky_values(lambda rng, n: rng.random(size=(1000, 25)) < P_ONE)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, unlucky):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("unlucky", lang, parts, height, off, alt_rows, note)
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
    return repr(_py(value)).replace("'", '"')


def _named(value) -> Named:
    """A list, set or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_AVERAGES = Named(AVERAGES, "C.AVERAGES")
_STARS = Named(STARS, "C.STARS")


def _fl(fill: str) -> str:
    return ("def flagged(averages, threshold):\n"
            "    names = []\n"
            "    for name, average in averages.items():\n"
            f"        if {fill}:\n"
            "            names.append(name)\n"
            "    return names\n")


_FL_START = _fl("...")
_FL = _fl("average < threshold")
_FL_TIES = _fl("average <= threshold")
_FL_ABOVE = _fl("average > threshold")
_FL_FIXED = _fl("average < 4.6")
_FL_DICT = _fl("averages < threshold")
_FL_NAME = _fl("name < threshold")

_NP = "import numpy as np\n\n\n"


def _wm(fill: str) -> str:
    return f"{_NP}def window_mean(ratings, n):\n    window = {fill}\n    return round(np.mean(window), 2)\n"


_WM_START = _wm("...")
_WM = _wm("ratings[-n:]")
_WM_LENGTH = _wm("ratings[500 - n:]")
_WM_FIRST = _wm("ratings[:n]")
_WM_ALL = _wm("ratings")
_WM_ONE = _wm("ratings[-n]")
_WM_SHORT = _wm("ratings[-n:-1]")
_WM_METHOD = _wm("ratings[-n:].mean()")


def _ul(fill: str) -> str:
    return ("import numpy as np\n\nP_ONE = 0.05\n\n\ndef unlucky(seed, n, threshold):\n"
            "    rng = np.random.default_rng(seed)\n"
            f"    one_star = {fill}\n"
            "    stars = 5 - 4 * one_star\n"
            "    means = stars.mean(axis=1)\n"
            "    return round(100 * np.mean(means < threshold), 1)\n")


_UL_START = _ul("...")
_UL = _ul("rng.random(size=(1000, n)) < P_ONE")
_UL_FIXED = _ul("rng.random(size=(1000, 25)) < P_ONE")
_UL_ABOVE = _ul("rng.random(size=(1000, n)) > P_ONE")
_UL_TURNED = _ul("rng.random(size=(n, 1000)) < P_ONE")
_UL_FLAT = _ul("rng.random(size=n) < P_ONE")
_UL_BARE = _ul("random(size=(1000, n)) < P_ONE")

# The cases the check shows first: flagged on the made-up couriers, with thresholds where no courier sits exactly at
# the threshold; window_mean on the courier with 500 ratings; unlucky with seed 2026 and 25 ratings per courier. The
# hidden cases hold a courier exactly at the threshold, a courier with more than 500 ratings, other windows and
# another seed.
def _key_error(names: tuple):
    """A test on a KeyError for one of names, such as a key the dict does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and bool(e.args) and e.args[0] in names
    return test


def _type_error(*parts: str):
    """A test on a TypeError whose message holds all of parts, such as 'set' and 'str'."""
    def test(e: BaseException) -> bool:
        return isinstance(e, TypeError) and all(p in str(e) for p in parts)
    return test


def _attr_error(name: str):
    """A test on an AttributeError for the attribute name, such as a method a list does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, AttributeError) and f"'{name}'" in str(e)
    return test


def _name_error(names: tuple):
    """A test on a NameError for one of names, such as a key written without its quotes."""
    def test(e: BaseException) -> bool:
        return isinstance(e, NameError) and getattr(e, "name", None) in names
    return test


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}




def _axis_error(e: BaseException) -> bool:
    """An error of NumPy about axis 1 of an array with one dimension, such as mean(axis=1) on a single row."""
    return "axis 1 is out of bounds" in str(e)
EXERCISES = {
    "flagged": FunctionBox(
        name="flagged",
        function="flagged",
        start=_FL_START,
        solution=_FL,
        visible=[(_AVERAGES, 4.6), (_AVERAGES, 4.7)],
        hidden=[(_AVERAGES, 4.5), (_named({"Ana": 4.6, "Ben": 4.59, "Cas": 4.61}), 4.6), (_named({}), 4.6)],
        show=_shown,
        first=[_DOTS],
        picture=flagged_picture,
        mistakes=[
            Mistake("above", wrong=_FL_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: with `>`, your code flags the couriers above "
                       "the threshold, the ones who keep their account. Which sign is `True` below it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>` markeert je code de bezorgers boven de "
                       "grens, de bezorgers met een veilig account. Welk teken is `True` onder de grens?"),
            Mistake("fixed", wrong=_FL_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your code compares with 4.6, whatever "
                       "threshold the check passes. Which name holds the threshold of the call?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code vergelijkt met `4.6`, welke grens de "
                       "check ook meegeeft. Welke naam bevat de grens van de aanroep?"),
            Mistake("dict", error=_type_error("not supported", "dict"),
                    en="With `{call}`, your function stops with a `TypeError`: `averages` is the whole dict, and "
                       "Python cannot compare a dict with a number. Which name holds the average of one courier?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `averages` is de hele dict, en Python kan "
                       "een dict niet met een getal vergelijken. Welke naam bevat het gemiddelde van één bezorger?"),
            Mistake("name", error=_type_error("not supported", "str"),
                    en="With `{call}`, your function stops with a `TypeError`: `name` is text, such as `\"Ada\"`, and "
                       "Python cannot compare text with a number. Which name holds the average of the courier?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `name` is tekst, zoals `\"Ada\"`, en "
                       "Python kan tekst niet met een getal vergelijken. Welke naam bevat het gemiddelde van de "
                       "bezorger?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a comparison that is `True` when `average` is below `threshold`.",
                      "nl": "Vervang de `...` door een vergelijking met de uitkomst `True` als `average` onder "
                            "`threshold` ligt."},
            "arguments": _args_text("averages, threshold", {"en": "a dict of averages and a threshold",
                                                            "nl": "een dict met gemiddelden en een grens"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your comparison `True` exactly when "
                            "`average` is below `threshold`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je vergelijking `True` precies als "
                            "`average` onder `threshold` ligt?"},
            "almost": {"en": "Right for the cases the check shows first, where no courier sits exactly at the "
                             "threshold. But `{call}` gives {got}, and it should give {want}. Does a courier exactly "
                             "at the threshold keep the account?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder bezorger precies op de "
                             "grens. Alleen geeft `{call}` {got}, en het moet {want} zijn. Houdt een bezorger precies "
                             "op de grens het account?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the 12 equally good couriers lose "
                              "their account at 4.6, and how many at 4.7?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de 12 even goede bezorgers "
                              "raken het account kwijt bij een grens van 4,6, en hoeveel bij 4,7?"},
        },
    ),
    "window_mean": FunctionBox(
        name="window_mean",
        function="window_mean",
        start=_WM_START,
        solution=_WM,
        visible=[(_STARS, 25), (_STARS, 500)],
        hidden=[(_STARS, 50), (_STARS, 100), (Named(STARS + [1, 1, 1], "C.STARS + [1, 1, 1]"), 25)],
        show=_shown,
        first=[_DOTS],
        picture=window_mean_picture,
        mistakes=[
            Mistake("first", wrong=_WM_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: `ratings[:n]` holds the first `n` ratings, "
                       "the oldest ones. How do you take the last `n`, the newest ones?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `ratings[:n]` bevat de eerste `n` "
                       "beoordelingen, de oudste. Hoe neem je de laatste `n`, de nieuwste?"),
            Mistake("all", wrong=_WM_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your code takes the mean of all ratings, "
                       "whatever `n` is. How do you keep only the last `n`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code neemt het gemiddelde van alle "
                       "beoordelingen, wat `n` ook is. Hoe houd je alleen de laatste `n` over?"),
            Mistake("one", wrong=_WM_ONE,
                    en="`{call}` gives {got}, and it should give {want}: without a colon, `ratings[-n]` is one "
                       "rating, not a list of ratings. What does a colon add between the square brackets?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zonder dubbele punt is `ratings[-n]` één "
                       "beoordeling, geen lijst met beoordelingen. Wat voegt een dubbele punt tussen de vierkante "
                       "haken toe?"),
            Mistake("short", wrong=_WM_SHORT,
                    en="`{call}` gives {got}, and it should give {want}: a slice stops before its end, so `-1` as the "
                       "end leaves out the newest rating. What happens without an end after the colon?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het einde van een slice telt zelf niet "
                       "mee, en zo laat `-1` als einde de nieuwste beoordeling weg. Wat gebeurt er zonder einde na de "
                       "dubbele punt?"),
            Mistake("method", error=_attr_error("mean"),
                    en="With `{call}`, your function stops with an `AttributeError`: a slice of a list is a list, and "
                       "a list has no method `mean`. The `return` line already takes the mean: what should `window` "
                       "hold?",
                    nl="Met `{call}` stopt je functie met een `AttributeError`: een slice van een lijst is een lijst, "
                       "en een lijst heeft geen methode `mean`. De `return`-regel neemt het gemiddelde al: wat hoort "
                       "`window` te bevatten?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the last `n` ratings of `ratings`.",
                      "nl": "Vervang de `...` door de laatste `n` beoordelingen van `ratings`."},
            "arguments": _args_text("ratings, n", {"en": "a list of ratings and a number",
                                                   "nl": "een lijst met beoordelingen en een getal"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `window` hold the last `n` "
                            "ratings of `ratings`, the newest ones?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `window` de laatste `n` "
                            "beoordelingen van `ratings`, de nieuwste?"},
            "almost": {"en": "Right for the cases the check shows first, where the courier has 500 ratings. But "
                             "`{call}` gives {got}, and it should give {want}. What if a courier has more ratings?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met 500 beoordelingen voor de "
                             "bezorger. Alleen geeft `{call}` {got}, en het moet {want} zijn. Wat als een bezorger "
                             "meer beoordelingen heeft?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: over which windows does this courier fall "
                              "below 4.6, and over which not?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: over welke vensters zakt deze bezorger "
                              "onder 4,6, en over welke niet?"},
        },
    ),
    "unlucky": FunctionBox(
        name="unlucky",
        function="unlucky",
        start=_UL_START,
        solution=_UL,
        visible=[(SEED, 25, 4.6), (SEED, 25, 4.7)],
        hidden=[(SEED, 50, 4.6), (7, 100, 4.6), (SEED, 500, 4.6)],
        show=_shown,
        first=[_DOTS],
        picture=unlucky_picture,
        mistakes=[
            Mistake("above", wrong=_UL_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: with `>`, almost every rating becomes 1 star, "
                       "since a random number from 0 to 1 is above 0.05 in 95 of 100 cases. Which sign gives `True` "
                       "in 5 of 100 cases?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>` wordt bijna elke beoordeling 1 ster, "
                       "want een willekeurig getal van 0 tot 1 ligt in 95 van de 100 gevallen boven 0,05. Welk teken "
                       "geeft `True` in 5 van de 100 gevallen?"),
            Mistake("turned", wrong=_UL_TURNED,
                    en="`{call}` gives {got}, and it should give {want}: your matrix has `n` rows and 1000 columns, so "
                       "`mean(axis=1)` averages 1000 ratings for each of `n` couriers. Which number comes first in "
                       "`size`, the rows or the columns?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je matrix heeft `n` rijen en 1000 kolommen, en "
                       "zo middelt `mean(axis=1)` 1000 beoordelingen voor elk van `n` bezorgers. Welk getal komt "
                       "eerst in `size`, de rijen of de kolommen?"),
            Mistake("flat", error=_axis_error,
                    en="With `{call}`, your function stops with an `AxisError`: `size=n` gives one row of numbers, "
                       "and `mean(axis=1)` needs a matrix with rows and columns. Which shape does `size=(rows, "
                       "columns)` give?",
                    nl="Met `{call}` stopt je functie met een `AxisError`: `size=n` geeft één rij getallen, en "
                       "`mean(axis=1)` heeft een matrix met rijen en kolommen nodig. Welke vorm geeft `size=(rows, "
                       "columns)`?"),
            Mistake("bare", error=_name_error(("random",)),
                    en="With `{call}`, your function stops with a `NameError`: Python does not know `random` on its "
                       "own. Which name, before the dot, holds the random number generator?",
                    nl="Met `{call}` stopt je functie met een `NameError`: Python kent `random` niet als losse naam. "
                       "Welke naam voor de punt geeft toegang tot de random number generator?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a matrix of 1000 rows and `n` columns, with `True` where a random "
                            "number from `rng` is below `P_ONE`.",
                      "nl": "Vervang de `...` door een matrix van 1000 rijen en `n` kolommen, met `True` waar een "
                            "willekeurig getal van `rng` onder `P_ONE` ligt."},
            "arguments": _args_text("seed, n, threshold", {"en": "a seed, a number of ratings and a threshold",
                                                           "nl": "een seed, een aantal beoordelingen en een grens"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `one_star` hold, for 1000 couriers "
                            "with `n` ratings each, `True` where a random number from `rng` is below `P_ONE`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `one_star`, voor 1000 bezorgers met "
                            "elk `n` beoordelingen, `True` waar een willekeurig getal van `rng` onder `P_ONE` ligt?"},
            "almost": {"en": "Right for the cases the check shows first, with seed 2026 and 25 ratings per courier. "
                             "But `{call}` gives {got}, and it should give {want}. Does your code use the `rng` and "
                             "the `n` it gets?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met seed 2026 en 25 "
                             "beoordelingen per bezorger. Alleen geeft `{call}` {got}, en het moet {want} zijn. "
                             "Gebruikt je code de `rng` en de `n` van de aanroep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many good couriers fall below 4.6 by "
                              "chance with 25 ratings, and how many with 500?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel goede bezorgers zakken bij toeval "
                              "onder 4,6 met 25 beoordelingen, en hoeveel met 500?"},
        },
    ),
}

REQUIRED = ["flagged", "window_mean", "unlucky", "recall"]

CASES = [
    ("flagged", _FL_START, "empty", None),
    ("flagged", "", "empty", None),
    ("flagged", _FL, "correct", None),
    ("flagged", _fl("threshold > average"), "correct", None),
    ("flagged", _fl("not average >= threshold"), "correct", None),
    ("flagged", _fl("averages[name] < threshold"), "correct", None),
    ("flagged", _FL_TIES, "almost", None),
    ("flagged", _FL_ABOVE, "wrong", "above"),
    ("flagged", _FL_FIXED, "wrong", "fixed"),
    ("flagged", _fl("average < threshold - 0.1"), "wrong", None),
    ("flagged", _FL_DICT, "error", "dict"),
    ("flagged", _FL_NAME, "error", "name"),
    ("flagged", _fl("average < threshold)"), "error", None),
    ("flagged", _FL.replace("def flagged(averages, threshold):", "def flagged(averages):"), "error", "arguments"),
    ("flagged", _FL.replace("    return names\n", "    answer = names\n"), "wrong", "no-return"),
    ("flagged", _FL.replace("    return names\n", "    print(names)\n"), "wrong", "prints"),
    ("flagged", _FL + "    more = ...\n", "wrong", "dots-left"),
    ("flagged", "x = 1\n", "wrong", "no-function"),
    ("window_mean", _WM_START, "empty", None),
    ("window_mean", "", "empty", None),
    ("window_mean", _WM, "correct", None),
    ("window_mean", _wm("ratings[len(ratings) - n:]"), "correct", None),
    ("window_mean", _wm("list(reversed(ratings))[:n]"), "correct", None),
    ("window_mean", _WM_LENGTH, "almost", None),
    ("window_mean", _WM_FIRST, "wrong", "first"),
    ("window_mean", _WM_ALL, "wrong", "all"),
    ("window_mean", _WM_ONE, "wrong", "one"),
    ("window_mean", _WM_SHORT, "wrong", "short"),
    ("window_mean", _wm("ratings[-n:] + [5]"), "wrong", None),
    ("window_mean", _WM_METHOD, "error", "method"),
    ("window_mean", _wm("ratings[-n:"), "error", None),
    ("window_mean", _WM.replace("def window_mean(ratings, n):", "def window_mean(ratings):"), "error", "arguments"),
    ("window_mean", _WM.replace("    return round(", "    answer = round("), "wrong", "no-return"),
    ("window_mean", _WM.replace("    return round(", "    print(round(").replace(", 2)\n", ", 2))\n"), "wrong",
     "prints"),
    ("window_mean", _WM + "    more = ...\n", "wrong", "dots-left"),
    ("window_mean", "x = 1\n", "wrong", "no-function"),
    ("unlucky", _UL_START, "empty", None),
    ("unlucky", "", "empty", None),
    ("unlucky", _UL, "correct", None),
    ("unlucky", _ul("rng.random((1000, n)) < P_ONE"), "correct", None),
    ("unlucky", _ul("P_ONE > rng.random(size=(1000, n))"), "correct", None),
    ("unlucky", _UL_FIXED, "almost", None),
    ("unlucky", _UL_ABOVE, "wrong", "above"),
    ("unlucky", _UL_TURNED, "wrong", "turned"),
    ("unlucky", _ul("rng.random(size=(1000, n)) < 0.06"), "wrong", None),
    ("unlucky", _UL_FLAT, "error", "flat"),
    ("unlucky", _UL_BARE, "error", "bare"),
    ("unlucky", _ul("rng.random(size=(1000, n)) < P_ONE)"), "error", None),
    ("unlucky", _UL.replace("def unlucky(seed, n, threshold):", "def unlucky(seed, n):"), "error", "arguments"),
    ("unlucky", _UL.replace("    return round(", "    answer = round("), "wrong", "no-return"),
    ("unlucky", _UL.replace("    return round(", "    print(round(").replace(", 1)\n", ", 1))\n"), "wrong", "prints"),
    ("unlucky", _UL + "    more = ...\n", "wrong", "dots-left"),
    ("unlucky", "x = 1\n", "wrong", "no-function"),
]
