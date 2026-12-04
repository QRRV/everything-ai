# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-filter-bubbles: next_share gives the share of posts from the own side in tomorrow's feed,
from today's share and how often a user clicks each side; shown counts the posts from the own side in a random feed of
one day; effect gives the difference between the mean score of a group with a changed feed and that of a control group.

Sources, read on 4 December 2026.
- Wikipedia, Filter bubble, https://en.wikipedia.org/wiki/Filter_bubble: Eli Pariser, an internet activist, wrote the
  book The Filter Bubble (2011); "A filter bubble is a state of intellectual isolation" that can come from
  personalized searches, recommendation systems and algorithmic curation.
- Allison J.B. Chaney, Brandon M. Stewart and Barbara E. Engelhardt, How algorithmic confounding in recommendation
  systems increases homogeneity and decreases utility, arXiv, 2017 (RecSys 2018), https://arxiv.org/abs/1710.11214:
  "These systems are often evaluated or trained with data from users already exposed to algorithmic
  recommendations"; "this creates a pernicious feedback loop."; "Using simulations, we demonstrate how using data
  confounded in this way homogenizes user behavior without increasing utility."
- AAAS news, Meagan Phelan, 6 May 2015, https://www.aaas.org/news/science-users-are-main-filters-political-content-facebook,
  on Eytan Bakshy and others in Science, 2015: "a new study of 10 million Facebook users"; the ranking of the feed
  "produced just a one percentage point change in the proportion of news in a feed that challenged users", while
  users' "own choices resulted in a four percentage point decrease in the proportion of challenging content".
- UT News, 27 July 2023, https://news.utexas.edu/2023/07/27/first-findings-shed-light-on-role-of-social-media-algorithms-in-2020-election/,
  on the first four papers of the US 2020 Facebook and Instagram Election Study, led by Talia Stroud and Joshua Tucker,
  in Science and Nature: "the team conducted three experiments with consenting participants during the 2020
  election period"; there is "significant ideological segregation in the political news people see on Facebook and
  Instagram"; a chronological feed "significantly increased content from moderate friends and sources with
  ideologically mixed audiences"; "None of these substantial changes resulted in significant effects on outcomes
  such as political polarization".
- Annenberg School for Communication, University of Pennsylvania, 27 July 2023,
  https://www.asc.upenn.edu/news-events/news/first-findings-us-2020-facebook-instagram-election-study-released:
  removing reshares reduced the political content in feeds "by nearly 20%" and "the amount of content from
  untrustworthy sources by 30.6%"; the median Facebook user got 50.4% of their content from politically like-minded
  sources, against 14.7% from sources of the other side; the changes "had no measurable effects on attitudinal
  measures such as affective polarization, ideological extremity"; "the three-month experimental modifications did not
  notably affect political attitudes".
- Stanford Graduate School of Business, Insights, Katia Savchuk, 14 September 2023,
  https://www.gsb.stanford.edu/insights/surprising-discovery-about-facebooks-role-driving-polarization: "In one study,
  they reduced posts from like-minded sources by one-third for a sample of more than 23,000 people."; "they had no
  substantive effect on political polarization"; Neil Malhotra: "The role of social media on increasing polarization
  is potentially overstated," and "Attitudes are very sticky,".

The user, the clicks of 60% and 40%, the feeds of 50 posts, the seeds and the scores in CONTROL, CHRONO, NO_RESHARES
and FEWER, with their scale from 0 to 100, are made up by the course; the three experiments are named after the
real ones, and their effects of less than one point follow the finding that the real changes moved polarization
little. The pictures show the learner's values with html.escape.
"""


import ast
import copy
import html
import math
import re

import numpy as np
import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-filter-bubbles"
LANGS = ("en", "nl")

# a made-up user and a feed that shows more of what was clicked: each post is from the user's own side or from the
# other side, and the user clicks a post of their own side more often
LIKE_A = 0.6    # the chance that the user clicks a post from their own side
LIKE_B = 0.4    # the chance that the user clicks a post from the other side
START = 0.5     # the share of posts from the own side in the first feed
DAYS = 12       # the days the loop runs
POSTS = 50      # the posts in the feed of one day
SEED = 2020     # the seed of the first day; day d uses SEED + d

# made-up scores of polarization after an experiment of three months: for each person, how much warmer they feel
# about their own side than about the other side, from 0 to 100; 20 people in each group
CONTROL = [37, 60, 58, 27, 31, 27, 46, 35, 49, 3, 65, 35, 49, 35, 30, 45, 52, 33, 34, 49]       # the usual feed
CHRONO = [30, 19, 53, 34, 11, 31, 38, 25, 19, 47, 62, 42, 33, 53, 59, 41, 56, 64, 41, 30]       # newest posts first
NO_RESHARES = [47, 45, 61, 18, 29, 26, 10, 43, 51, 28, 66, 55, 51, 47, 57, 16, 51, 51, 8, 46]   # no reshared posts
FEWER = [30, 49, 27, 35, 41, 19, 46, 33, 44, 26, 55, 46, 33, 47, 59, 68, 8, 52, 44, 34]        # fewer like-minded posts
EXPERIMENTS = {"chronological feed": CHRONO, "no reshares": NO_RESHARES, "fewer like-minded posts": FEWER}


def next_share(share, like_a, like_b):
    a = share * like_a
    b = (1 - share) * like_b
    return a / (a + b)


def shown(seed, share, n):
    rng = np.random.default_rng(seed)
    draws = rng.random(size=n)
    return (draws < share).sum()


def effect(treated, control):
    return np.mean(treated) - np.mean(control)


def loop(share, like_a, like_b, days) -> list:
    """The share of posts from the own side in the feed, from day 0 to day `days`: each day the feed shows the share
    that the clicks of the day before had."""
    shares = [share]
    for _ in range(days):
        shares.append(next_share(shares[-1], like_a, like_b))
    return shares


SHARES = loop(START, LIKE_A, LIKE_B, DAYS)                                  # 13 shares, from 0.5 up
COUNTS = [int(shown(SEED + d, s, POSTS)) for d, s in enumerate(SHARES)]     # the posts from the own side, day by day
EFFECTS = {name: float(effect(group, CONTROL)) for name, group in EXPERIMENTS.items()}


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up user and the made-up scores."""
    return {
        "shares": [round(s, 4) for s in SHARES],
        "first_90": next(d for d, s in enumerate(SHARES) if s >= 0.9),
        "flat": [round(s, 4) for s in loop(START, 0.5, 0.5, DAYS)],
        "counts": COUNTS,
        "expected": [round(s * POSTS, 1) for s in SHARES],
        "effects": {name: round(v, 2) for name, v in EFFECTS.items()},
        "means": {"control": float(np.mean(CONTROL)), **{n: float(np.mean(g)) for n, g in EXPERIMENTS.items()}},
        "spread": round(float(np.std(CONTROL)), 1),
        "range": (min(CONTROL), max(CONTROL)),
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
        "title": "A feed that shows more of what was clicked",
        "day": "day {d}",
        "legend": ("post from the user's own side", "post from the other side"),
        "source": "Made-up user: clicks 60% of the posts from the own side, 40% of the others.",
        "alt": "Rows of 20 posts, one row for each of the days {days} of a made-up feed. Filled squares are posts from "
               "the user's own side, hollow squares posts from the other side. Each day, the feed shows the share of "
               "the clicks of the day before, and the user clicks the own side a little more often, so the filled "
               "squares grow from {first} of 20 on day 0 to {last} of 20 on day {end}; the share goes from {start} to "
               "{share}.",
    },
    "nl": {
        "title": "Een feed die meer laat zien van wat aangeklikt werd",
        "day": "dag {d}",
        "legend": ("post van de eigen kant van de gebruiker", "post van de andere kant"),
        "source": "Verzonnen gebruiker: 60% kliks op de eigen kant, 40% op de andere kant.",
        "alt": "Rijen van 20 posts, een rij voor elk van de dagen {days} van een verzonnen feed. Gevulde vierkantjes "
               "zijn posts van de eigen kant van de gebruiker, lege vierkantjes posts van de andere kant. Elke dag "
               "laat de feed het aandeel van de kliks van de vorige dag zien, en de gebruiker klikt de eigen kant "
               "iets vaker aan, en zo groeien de gevulde vierkantjes van {first} van de 20 op dag 0 tot {last} van "
               "de 20 op dag {end}; het aandeel gaat van {start} naar {share}.",
    },
}

_ROWS = (0, 2, 4, 6, 8, 12)   # the idea picture: the days it shows
_CELLS = 20                   # the idea picture: posts in a row


def _own(k: int) -> list:
    """For a row with k posts from the own side of _CELLS, whether each place holds one, spread over the row the way a
    feed mixes its posts."""
    return [(i + 1) * k // _CELLS > i * k // _CELLS for i in range(_CELLS)]


def idea_picture(lang: str) -> str:
    """Ink only: for some days of the loop, a row of _CELLS posts, filled for the own side and hollow for the other
    side, with the share of the day beside it."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 11, 700, ink)]
    x0, step, size, y0, row = 52.0, 11.5, 9.0, 30.0, 17.0
    filled = []
    for r, d in enumerate(_ROWS):
        y = y0 + r * row
        k = round(SHARES[d] * _CELLS)
        filled.append(k)
        parts.append(_t(8, y + 7.5, w["day"].format(d=d), 8.5, 600, ink2))
        for i, own in enumerate(_own(k)):
            parts.append(_rect(x0 + i * step, y, size, size, ink if own else "none", ink, rx=1.5))
        parts.append(_t(322, y + 7.5, f"{round(SHARES[d] * 100)}%", 8.5, 700, ink, "end"))
    legend_y = y0 + len(_ROWS) * row + 10
    parts += [_rect(8, legend_y - 7.5, 8, 8, ink, ink, rx=1.5), _t(21, legend_y, w["legend"][0], 8, 500, ink2),
              _rect(8, legend_y + 6.5, 8, 8, "none", ink, rx=1.5), _t(21, legend_y + 14, w["legend"][1], 8, 500, ink2),
              _line(8, legend_y + 23, 322, legend_y + 23, ink3, 0.8),
              _t(8, legend_y + 35, w["source"], 8, 500, ink3)]
    alt = w["alt"].format(days=", ".join(str(d) for d in _ROWS), first=filled[0], last=filled[-1], end=_ROWS[-1],
                          start=f"{round(SHARES[0] * 100)}%", share=f"{round(SHARES[_ROWS[-1]] * 100)}%")
    return _svg(legend_y + 43, alt, parts)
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
        "yours": {"next_share": "your next_share", "shown": "your shown", "effect": "your effect"},
        "alt": {"next_share": "The share of posts from the own side in the feed, day after day from 50%, as your "
                              "next_share gives it, with click chances of 60% and 40%: {rows}.",
                "shown": "For each day from 0 to 12, the posts from the own side in a random feed of 50 posts, as "
                         "your shown counts them: {rows}.",
                "effect": "For each made-up experiment, the effect on the score of polarization as your effect gives "
                          "it, in points: {rows}."},
        "next_share": {
            "title": "Your next_share, day after day",
            "intro": "The feed starts with half of its posts from the user's own side. Each day, it shows the share "
                     "that the clicks of the day before had: a gray ring for the course's share, and a dot for the "
                     "share your `next_share` gives, starting from your own share of the day before.",
            "none": "No picture yet: once your function gives a number, it appears here.",
            "right": "Right: day after day, the share of the own side grows, to 60% on day 1, above 90% from day 6 "
                     "and 99% on day 12, although the user still clicks 40% of the posts from the other side. What "
                     "would happen with equal chances, 0.5 and 0.5?",
            "clicks": "Your dots fall toward 0: `a` is a part of all posts, not a share of the clicks, so it gets "
                      "smaller each day. What do you divide it by?",
            "other": "Your dots jump up and down: you give the share of the other side, and the next day starts "
                     "from it. Which of `a` and `b` belongs to the own side?",
            "odds": "Your dots leave the picture: `a / b` can be more than 1, and a share cannot. A share is a part "
                    "of what?",
            "likes": "Your dots stay at 60%: without `share`, the feed forgets what it showed, and the loop never "
                     "starts. Which numbers hold what the feed showed?",
            "sum": "Your dots stay near 50%: `a + b` is the part of the posts that gets a click, from either side. "
                   "Which part of those clicks is from the own side?",
            "off": "Some dots differ from the course's rings. Do you divide the clicks on the own side by all "
                   "clicks?",
            "elsewhere": "Right for these chances, but not for every case of the check. Do you divide `a` by the "
                         "clicks of both sides?",
            "axis_x": "day",
            "axis_y": "share of the feed from the own side",
            "mark": "90%",
            "count": "right for {n} of 12 days",
        },
        "shown": {
            "title": "Your shown, a random feed per day",
            "intro": "For each day of the loop, a feed of 50 posts with the share of that day, made with its own "
                     "seed: a gray ring for what the course counts, a dot for what your `shown` counts, and a "
                     "dashed line for the average, the share times 50.",
            "none": "No picture yet: once your function gives one number for each day, it appears here.",
            "right": "Right: the random feed scatters around the average, with 18 posts from the own side on day 0 "
                     "where the average is 25, and all 50 on day 9. Why does one random day say little about the "
                     "loop?",
            "flip": "Your dots fall where the rings rise: you count the posts from the other side. Which way does "
                    "the comparison go?",
            "mean": "Your dots lie on the bottom line: `.mean()` gives a share between 0 and 1, not a number of "
                    "posts. Which method counts the `True` values?",
            "len": "Your dots stay at 50: `len` counts all posts. Which method counts only the `True` values?",
            "expected": "Your dots lie on the dashed line: you give the average, not what this random day shows. "
                        "Which posts in `draws` come from the own side?",
            "new": "Your dots scatter, but not where the rings are: a second `rng.random` makes another day. "
                   "Which array holds the numbers of this day?",
            "off": "Some dots differ from the course's rings. Do you count the numbers in `draws` below `share`?",
            "elsewhere": "Right for these days, but not for every case of the check. Do you count the numbers in "
                         "`draws` below `share`?",
            "axis_x": "day",
            "axis_y": "posts from the own side, of 50",
            "average": "average",
            "count": "right for {n} of 13 days",
        },
        "effect": {
            "title": "Your effect, three experiments",
            "intro": "For each made-up experiment, the effect on the score of polarization, in points from -20 to "
                     "20: a gray ring for the course's effect and a dot for the effect your `effect` gives. The gray "
                     "band shows how much people in the control group differ.",
            "none": "No picture yet: once your function gives a number for each experiment, it appears here.",
            "right": "Right: each change of the feed moved the average score by less than one point, while people "
                     "in the control group differ by about 14 points. How many people would a study need to tell "
                     "such a small effect from chance?",
            "flip": "Your dots are mirrored: you take the control group minus the treated group. Which group comes "
                    "first?",
            "sum": "Your dots lie far out: `np.sum` adds up 20 scores, so every difference is 20 times too big. "
                   "Which function gives an average?",
            "median": "Your dots take the middle score of each group, not the average. Which function gives the "
                      "average?",
            "ratio": "Your dots sit near 1: dividing gives how many times higher one average is, not the "
                     "difference in points. Which operator gives a difference?",
            "off": "Some dots differ from the course's rings. Do you subtract the average of `control` from the "
                   "average of `treated`?",
            "elsewhere": "Right for these groups of 20, but not for every case of the check. Does your average "
                         "hold for a group of another size?",
            "labels": {"chronological feed": "chronological feed", "no reshares": "no reshares",
                       "fewer like-minded posts": "fewer like-minded posts"},
            "axis_x": "effect on polarization, in points",
            "band": "how much people in the control group differ",
            "count": "right for {n} of 3 experiments",
        },
    },
    "nl": {
        "yours": {"next_share": "jouw next_share", "shown": "jouw shown", "effect": "jouw effect"},
        "alt": {"next_share": "Het aandeel posts van de eigen kant in de feed, dag na dag vanaf 50%, zoals jouw "
                              "next_share het geeft, met klikkansen van 60% en 40%: {rows}.",
                "shown": "Voor elke dag van 0 tot en met 12 de posts van de eigen kant in een willekeurige feed van "
                         "50 posts, geteld door jouw shown: {rows}.",
                "effect": "Voor elk verzonnen experiment het effect op de score voor polarisatie zoals jouw effect "
                          "het geeft, in punten: {rows}."},
        "next_share": {
            "title": "Jouw next_share, dag na dag",
            "intro": "De feed begint met de helft van de posts van de eigen kant van de gebruiker. Elke dag laat de "
                     "feed het aandeel zien dat de kliks van de vorige dag hadden: een grijze ring voor het aandeel "
                     "van de course, en een stip voor het aandeel van jouw `next_share`, vanaf jouw eigen aandeel "
                     "van de vorige dag.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft, verschijnt de afbeelding hier.",
            "right": "Goed: dag na dag groeit het aandeel van de eigen kant, tot 60% op dag 1, boven de 90% vanaf "
                     "dag 6 en 99% op dag 12, terwijl de gebruiker nog steeds 40% van de posts van de andere kant "
                     "aanklikt. Wat zou er gebeuren bij gelijke kansen, 0,5 en 0,5?",
            "clicks": "Je stippen zakken naar 0: `a` is een deel van alle posts, geen aandeel van de kliks, en zo "
                      "wordt `a` elke dag kleiner. Waardoor deel je `a`?",
            "other": "Je stippen springen op en neer: je geeft het aandeel van de andere kant, en de volgende dag "
                     "begint daarmee. Welke van `a` en `b` hoort bij de eigen kant?",
            "odds": "Je stippen verdwijnen uit de afbeelding: `a / b` kan meer dan 1 zijn, en een aandeel niet. Een "
                    "aandeel is een deel van wat?",
            "likes": "Je stippen blijven op 60%: zonder `share` vergeet de feed wat de feed liet zien, en is er geen "
                     "kringloop. Welke getallen bevatten wat de feed liet zien?",
            "sum": "Je stippen blijven rond 50%: `a + b` is het deel van de posts met een klik, van welke kant ook. "
                   "Welk deel van deze kliks komt van de eigen kant?",
            "off": "Sommige stippen wijken af van de ringen van de course. Deel je de kliks op de eigen kant door "
                   "alle kliks?",
            "elsewhere": "Goed voor deze kansen, maar niet voor elk geval van de check. Deel je `a` door de kliks "
                         "van beide kanten?",
            "axis_x": "dag",
            "axis_y": "aandeel van de feed van de eigen kant",
            "mark": "90%",
            "count": "goed voor {n} van de 12 dagen",
        },
        "shown": {
            "title": "Jouw shown, een willekeurige feed per dag",
            "intro": "Voor elke dag van de kringloop een feed van 50 posts met het aandeel van de dag, gemaakt met "
                     "een eigen seed: een grijze ring voor wat de course telt, een stip voor wat jouw `shown` telt, "
                     "en een gestippelde lijn voor het gemiddelde, het aandeel keer 50.",
            "none": "Nog geen afbeelding: zodra je functie voor elke dag één getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: de willekeurige feed schommelt rond het gemiddelde, met 18 posts van de eigen kant op "
                     "dag 0 bij een gemiddelde van 25, en alle 50 op dag 9. Waarom zegt één willekeurige dag weinig "
                     "over de kringloop?",
            "flip": "Je stippen dalen waar de ringen stijgen: je telt de posts van de andere kant. Welke kant op "
                    "gaat de vergelijking?",
            "mean": "Je stippen liggen op de onderste lijn: `.mean()` geeft een aandeel tussen 0 en 1, geen aantal "
                    "posts. Welke methode telt de waarden `True`?",
            "len": "Je stippen blijven op 50: `len` telt alle posts. Welke methode telt alleen de waarden `True`?",
            "expected": "Je stippen liggen op de gestippelde lijn: je geeft het gemiddelde, niet wat deze "
                        "willekeurige dag laat zien. Welke posts in `draws` komen van de eigen kant?",
            "new": "Je stippen schommelen, alleen niet bij de ringen: een tweede `rng.random` maakt een andere dag. "
                   "Welke array bevat de getallen van deze dag?",
            "off": "Sommige stippen wijken af van de ringen van de course. Tel je de getallen in `draws` onder "
                   "`share`?",
            "elsewhere": "Goed voor deze dagen, maar niet voor elk geval van de check. Tel je de getallen in "
                         "`draws` onder `share`?",
            "axis_x": "dag",
            "axis_y": "posts van de eigen kant, van de 50",
            "average": "gemiddelde",
            "count": "goed voor {n} van de 13 dagen",
        },
        "effect": {
            "title": "Jouw effect, drie experimenten",
            "intro": "Voor elk verzonnen experiment het effect op de score voor polarisatie, in punten van -20 tot "
                     "20: een grijze ring voor het effect van de course en een stip voor het effect van jouw "
                     "`effect`. De grijze band laat zien hoeveel mensen in de controlegroep van elkaar verschillen.",
            "none": "Nog geen afbeelding: zodra je functie voor elk experiment een getal geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: elke verandering van de feed verschoof de gemiddelde score met minder dan één punt, "
                     "terwijl mensen in de controlegroep ongeveer 14 punten van elkaar verschillen. Hoeveel mensen "
                     "heeft een studie nodig om zo'n klein effect van toeval te onderscheiden?",
            "flip": "Je stippen staan gespiegeld: je neemt de controlegroep min de behandelde groep. Welke groep "
                    "komt eerst?",
            "sum": "Je stippen liggen ver weg: `np.sum` telt 20 scores op, en zo is elk verschil 20 keer te groot. "
                   "Welke functie geeft een gemiddelde?",
            "median": "Je stippen nemen de middelste score van elke groep, niet het gemiddelde. Welke functie geeft "
                      "het gemiddelde?",
            "ratio": "Je stippen staan rond 1: delen geeft hoeveel keer hoger het ene gemiddelde is, niet het "
                     "verschil in punten. Welke operator geeft een verschil?",
            "off": "Sommige stippen wijken af van de ringen van de course. Trek je het gemiddelde van `control` af "
                   "van het gemiddelde van `treated`?",
            "elsewhere": "Goed voor deze groepen van 20, maar niet voor elk geval van de check. Klopt je gemiddelde "
                         "ook bij een groep van een andere grootte?",
            "labels": {"chronological feed": "chronologische feed", "no reshares": "geen reshares",
                       "fewer like-minded posts": "minder gelijkgestemde posts"},
            "axis_x": "effect op polarisatie, in punten",
            "band": "hoeveel mensen in de controlegroep verschillen",
            "count": "goed voor {n} van de 3 experimenten",
        },
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int or a float, an array as a list, a Series as
    a dict."""
    if isinstance(v, pd.Series):
        return {_py(k): _py(x) for k, x in v.items()}
    if isinstance(v, np.ndarray):
        return [_py(x) for x in v.tolist()]
    return v.item() if isinstance(v, np.generic) else v


def _values(got) -> dict | None:
    """The learner's Series or dict as {group: number}, or None when it is not one with numbers."""
    if not isinstance(got, (pd.Series, dict)):
        return None
    out = {}
    for k, v in got.items():
        v = _py(v)
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return None
        out[_py(k)] = float(v)
    return out


def _close(a, b) -> bool:
    """Two numbers that are the same, up to the last digits of a float."""
    if math.isnan(a) or math.isnan(b):
        return math.isnan(a) and math.isnan(b)
    return abs(a - b) <= 1e-9 * max(1.0, abs(b))


def _same_values(a, b) -> bool:
    """The same groups with the same numbers, in any order: two Series or dicts of numbers. A table compares as a
    table, a grouped table never matches, and anything else compares as a value."""
    if isinstance(a, pd.DataFrame) and isinstance(b, pd.DataFrame):
        return check.same_value(a, b)
    if hasattr(a, "ngroups") or hasattr(b, "ngroups"):
        return False
    va, vb = _values(a), _values(b)
    if va is None or vb is None:
        if isinstance(a, (pd.Series, pd.DataFrame, dict)) or isinstance(b, (pd.Series, pd.DataFrame, dict)):
            return False
        return check.same_value(_py(a), _py(b))
    return set(va) == set(vb) and all(_close(va[k], vb[k]) for k in vb)


def _round4(v):
    """A value with its floats rounded to four decimals, also inside a list or dict, so that a message shows no float
    noise: 1.38, not 1.3800000000000001."""
    if isinstance(v, float) and not (math.isnan(v) or math.isinf(v)):
        return round(v, 4) + 0.0
    if isinstance(v, list):
        return [_round4(x) for x in v]
    if isinstance(v, dict):
        return {k: _round4(x) for k, x in v.items()}
    return v


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a Series as its groups and numbers, a table and a
    grouped table in words, anything else as Python prints it. Text with a backtick or a brace goes in a code element
    with the braces as entities, so it cannot read as a placeholder."""
    if hasattr(v, "ngroups"):
        return {"en": "a grouped table, not yet counted", "nl": "een gegroepeerde tabel, nog niet geteld"}
    if isinstance(v, pd.DataFrame):
        return {"en": f"a table of {len(v)} rows and {len(v.columns)} columns",
                "nl": f"een tabel van {len(v)} rijen en {len(v.columns)} kolommen"}
    text_ = _written(_round4(_py(v))) if isinstance(v, (pd.Series, dict, list)) else check._as_python(_round4(_py(v)))
    if "`" not in text_ and "{" not in text_ and "}" not in text_:
        return f"`{text_}`"
    return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"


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


def _num(v: float) -> str:
    """A number of the learner's: a whole number without a fraction, anything else to two digits."""
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return str(int(v)) if v == int(v) else _cut(f"{v:.2f}".rstrip("0"))


def _number(v) -> float | None:
    """A value of the learner's as a float, or None when it is not one number."""
    v = _py(v)
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return float(v)


_GX0, _GX1 = 44.0, 314.0            # next_share and shown: the axis of days
_GY0, _GY1 = 176.0, 56.0            # next_share and shown: the vertical axis, from its bottom to its top


def _gx(d: float) -> float:
    return _GX0 + d / DAYS * (_GX1 - _GX0)


def _gy(v: float, top: float) -> float:
    v = 0.0 if math.isnan(v) else max(0.0, min(v, top))
    return _GY0 - v / top * (_GY0 - _GY1)


def _days_axis(w, parts: list, top: float, ticks: tuple, label) -> None:
    """The grid, the labels and the axis titles of a picture with a day on its horizontal axis."""
    pred, loss, ink, ink2, ink3 = _COLORS
    parts.append(_t(8, 40, w["axis_y"], 8, 700, ink2))
    for v in ticks:
        parts += [_t(_GX0 - 6, _gy(v, top) + 3, label(v), 8, 500, ink3, "end"),
                  _line(_GX0, _gy(v, top), _GX1, _gy(v, top), ink3, 0.5)]
    for d in range(0, DAYS + 1, 2):
        parts.append(_t(_gx(d), _GY0 + 12, str(d), 8, 500, ink3, "middle"))
    parts.append(_t((_GX0 + _GX1) / 2, _GY0 + 24, w["axis_x"], 8, 700, ink2, "middle"))


def _dots(parts: list, mine: list, want: list, top: float, first: int = 0) -> int:
    """A gray ring for each of the course's values and a dot for each of the learner's, from day `first` on; gives
    how many are right."""
    pred, loss, ink, ink2, ink3 = _COLORS
    right_ = 0
    for d in range(first, len(want)):
        v, c = mine[d], want[d]
        good = _close(v, c)
        right_ += good
        parts.append(f'<circle cx="{_gx(d):.1f}" cy="{_gy(c, top):.1f}" r="3.6" style="fill:none;stroke:{ink3};'
                     f'stroke-width:1"></circle>')
        if not math.isnan(v):
            parts.append(f'<circle cx="{_gx(d):.1f}" cy="{_gy(v, top):.1f}" r="2.2" '
                         f'style="fill:{pred if good else loss}"></circle>')
    return right_


def _run_loop(step) -> list | None:
    """The shares of the loop when step gives the share of the next day, from START, or None when step does not give
    a number every day."""
    def go():
        shares = [START]
        for _ in range(DAYS):
            v = _number(step(shares[-1], LIKE_A, LIKE_B))
            if v is None:
                return None
            shares.append(v)
        return shares
    got = _call(go)
    return got if type(got) is list else None


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose numbers are the learner's, or "off"."""
    for key, rows in variants.items():
        if rows is not None and len(rows) == len(mine) and all(_close(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def next_share_picture(seen) -> str:
    """The loop with the learner's next_share: day after day from START, a ring for the course's share and a dot for
    the learner's, with a dashed line at 90%."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["next_share"]
    fn = _fn(seen)
    mine = _run_loop(fn) if fn else None
    if mine is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = []
    _days_axis(w, parts, 1.0, (0.0, 0.25, 0.5, 0.75, 1.0), lambda v: f"{round(v * 100)}%")
    parts += [_line(_GX0, _gy(0.9, 1.0), _GX1, _gy(0.9, 1.0), ink2, 0.9, "3 2"),
              _t(_GX0 + 4, _gy(0.9, 1.0) - 3, w["mark"], 8, 600, ink2)]
    right_ = _dots(parts, mine, SHARES, 1.0, first=1)
    alt_rows = [f"{d}: {_num(v)}" for d, v in enumerate(mine)]
    off = right_ < DAYS
    height = _foot(w, parts, _GY0 + 32, right_, off, [])
    if off:
        key = _pick(mine, {"clicks": _run_loop(lambda s, la, lb: s * la),
                           "other": _run_loop(lambda s, la, lb: (1 - s) * lb / (s * la + (1 - s) * lb)),
                           "odds": _run_loop(lambda s, la, lb: s * la / ((1 - s) * lb)),
                           "likes": _run_loop(lambda s, la, lb: la / (la + lb)),
                           "sum": _run_loop(lambda s, la, lb: s * la + (1 - s) * lb)})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, next_share):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("next_share", lang, parts, height, off, alt_rows, note_)


def _counts(count) -> list | None:
    """For each day of the loop, what count(seed, share, n) gives for that day's feed, or None when it is not one
    number each day."""
    got = _call(lambda: [count(SEED + d, s, POSTS) for d, s in enumerate(SHARES)])
    if type(got) is not list:
        return None
    out = [_number(v) for v in got]
    return None if any(v is None for v in out) else out


def _second_draws(seed, share, n):
    rng = np.random.default_rng(seed)
    rng.random(size=n)
    return (rng.random(size=n) < share).sum()


def shown_picture(seen) -> str:
    """For each day of the loop, a random feed of POSTS posts: a ring for the course's count of posts from the own
    side, a dot for the learner's, and a dashed line for the average."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["shown"]
    fn = _fn(seen)
    mine = _counts(fn) if fn else None
    if mine is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    top = float(POSTS)
    parts = []
    _days_axis(w, parts, top, (0, 10, 20, 30, 40, 50), lambda v: str(v))
    points = " ".join(f"{_gx(d):.1f},{_gy(s * POSTS, top):.1f}" for d, s in enumerate(SHARES))
    parts += [f'<polyline points="{points}" style="fill:none;stroke:{ink2};stroke-width:0.9;'
              f'stroke-dasharray:3 2"></polyline>',
              f'<line x1="250" y1="37" x2="266" y2="37" style="stroke:{ink2};stroke-width:0.9;'
              f'stroke-dasharray:3 2"></line>',
              _t(270, 40, w["average"], 8, 600, ink2)]
    right_ = _dots(parts, mine, [float(c) for c in COUNTS], top)
    alt_rows = [f"{d}: {_num(v)}" for d, v in enumerate(mine)]
    off = right_ < len(COUNTS)
    height = _foot(w, parts, _GY0 + 32, right_, off, [])
    if off:
        key = _pick(mine, {"flip": _counts(lambda seed, share, n: n - shown(seed, share, n)),
                           "mean": _counts(lambda seed, share, n: shown(seed, share, n) / n),
                           "len": _counts(lambda seed, share, n: n),
                           "expected": _counts(lambda seed, share, n: round(share * n)),
                           "new": _counts(_second_draws)})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, shown):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("shown", lang, parts, height, off, alt_rows, note_)


_EX0, _EX1, _ETOP = 144.0, 276.0, 20.0   # effect: the scale from -_ETOP to _ETOP points


def _ex(v: float) -> float:
    v = 0.0 if math.isnan(v) else max(-_ETOP, min(v, _ETOP))
    return _EX0 + (v + _ETOP) / (2 * _ETOP) * (_EX1 - _EX0)


def _effects(fn) -> list | None:
    """The learner's effect of each made-up experiment, or None when it is not one number each."""
    got = _call(lambda: [fn(list(g), list(CONTROL)) for g in EXPERIMENTS.values()])
    if type(got) is not list:
        return None
    out = [_number(v) for v in got]
    return None if any(v is None for v in out) else out


def effect_picture(seen) -> str:
    """For each made-up experiment, a scale of points with a gray band for the spread of the control group: a ring
    for the course's effect, a dot and a number for the learner's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["effect"]
    fn = _fn(seen)
    mine = _effects(fn) if fn else None
    if mine is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    spread = float(np.std(CONTROL))
    y0, row = 46.0, 26.0
    bottom = y0 + row * len(EXPERIMENTS)
    parts = [_rect(_ex(-spread), y0 - 4, _ex(spread) - _ex(-spread), bottom - y0, "var(--ea-inset)", "none", rx=2),
             _line(_ex(0), y0 - 8, _ex(0), bottom, ink3, 0.8)]
    for v in (-20, -10, 0, 10, 20):
        parts.append(_t(_ex(v), bottom + 11, str(v), 8, 500, ink3, "middle"))
    parts += [_t((_EX0 + _EX1) / 2, bottom + 23, w["axis_x"], 8, 700, ink2, "middle"),
              _t(_ex(0), y0 - 12, w["band"], 8, 500, ink2, "middle")]
    right_ = 0
    alt_rows = []
    for k, (name, v) in enumerate(zip(EXPERIMENTS, mine)):
        y = y0 + k * row + 9
        c = EFFECTS[name]
        good = _close(v, c)
        right_ += good
        parts += [_t(8, y + 3, w["labels"][name], 8.5, 500, ink),
                  _line(_EX0, y, _EX1, y, ink3, 0.5),
                  f'<circle cx="{_ex(c):.1f}" cy="{y:.1f}" r="4" style="fill:none;stroke:{ink3};stroke-width:1">'
                  f'</circle>']
        if not math.isnan(v):
            parts.append(f'<circle cx="{_ex(v):.1f}" cy="{y:.1f}" r="2.4" style="fill:{pred if good else loss}">'
                         f'</circle>')
        parts += _number_cell(286, y - 5.5, _num(v), good, 34.0)
        alt_rows.append(f"{w['labels'][name]}: {_num(v)}")
    off = right_ < len(EXPERIMENTS)
    height = _foot(w, parts, bottom + 32, right_, off, [])
    if off:
        key = _pick(mine, {"flip": _effects(lambda t, c: np.mean(c) - np.mean(t)),
                           "sum": _effects(lambda t, c: np.sum(t) - np.sum(c)),
                           "median": _effects(lambda t, c: np.median(t) - np.median(c)),
                           "ratio": _effects(lambda t, c: np.mean(t) / np.mean(c))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, effect):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("effect", lang, parts, height, off, alt_rows, note_)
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


class Table:
    """A table of the lesson's, written in the check's messages by its name, such as C.TEAM; the learner's function
    gets its own copy."""

    def __init__(self, df: pd.DataFrame, name: str):
        self.df, self.name = df, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.df.copy()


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


def _named(value) -> Named:
    """A list, set or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_CONTROL = Named(CONTROL, "C.CONTROL")
_CHRONO = Named(CHRONO, "C.CHRONO")
_NO_RESHARES = Named(NO_RESHARES, "C.NO_RESHARES")
_FEWER = Named(FEWER, "C.FEWER")
_CHRONO_10 = Named(CHRONO[:10], "C.CHRONO[:10]")
_FEWER_ARRAY = Named(np.array(FEWER), "np.array(C.FEWER)")
_CONTROL_ARRAY = Named(np.array(CONTROL), "np.array(C.CONTROL)")


def _ns(fill: str) -> str:
    return f"def next_share(share, like_a, like_b):\n    a = share * like_a\n    b = (1 - share) * like_b\n    return {fill}\n"


_NS_START = _ns("...")
_NS = _ns("a / (a + b)")
_NS_CLICKS = _ns("a")                               # the clicks of the own side among all posts
_NS_OTHER = _ns("b / (a + b)")                      # the share of the other side
_NS_ODDS = _ns("a / b")                             # own clicks per click of the other side
_NS_LIKES = _ns("like_a / (like_a + like_b)")       # leaves out what the feed showed
_NS_SUM = _ns("a + b")                              # the share of the posts that got a click

_I = "import numpy as np\n\n\n"


def _sh(fill: str) -> str:
    return (_I + "def shown(seed, share, n):\n    rng = np.random.default_rng(seed)\n    draws = rng.random(size=n)\n"
            f"    return {fill}\n")


_SH_START = _sh("...")
_SH = _sh("(draws < share).sum()")
_SH_FLIP = _sh("(draws > share).sum()")             # the posts from the other side
_SH_MEAN = _sh("(draws < share).mean()")            # a share, not a number of posts
_SH_MASK = _sh("draws < share")                     # True or False for each post
_SH_LEN = _sh("len(draws < share)")                 # all posts
_SH_EXPECTED = _sh("round(share * n)")              # the average, not this random day
_SH_NEW = _sh("(rng.random(size=n) < share).sum()")   # new random numbers, not the draws


def _ef(fill: str) -> str:
    return _I + f"def effect(treated, control):\n    return {fill}\n"


_EF_START = _ef("...")
_EF = _ef("np.mean(treated) - np.mean(control)")
_EF_TWENTY = _ef("sum(treated) / 20 - sum(control) / 20")   # almost: right while each group has 20 people
_EF_FLIP = _ef("np.mean(control) - np.mean(treated)")
_EF_SUM = _ef("np.sum(treated) - np.sum(control)")
_EF_MEDIAN = _ef("np.median(treated) - np.median(control)")
_EF_RATIO = _ef("np.mean(treated) / np.mean(control)")
_EF_MINUS = _ef("np.mean(treated - control)")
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


def _grouped(got, text_) -> bool:
    """The learner's function gives the grouped column itself, before a number per group."""
    return hasattr(got, "ngroups")


def _method(got, text_) -> bool:
    """The learner's function gives a method of pandas itself, without the parentheses that call it."""
    return callable(got) and hasattr(got, "__self__")
EXERCISES = {
    "next_share": FunctionBox(
        name="next_share",
        function="next_share",
        start=_NS_START,
        solution=_NS,
        visible=[(0.5, 0.6, 0.4), (0.6, 0.6, 0.4)],
        hidden=[(0.25, 0.6, 0.4), (0.5, 0.4, 0.6), (0.6, 0.5, 0.5), (1.0, 0.6, 0.4), (0.0, 0.6, 0.4),
                (0.5, 0.9, 0.1)],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=next_share_picture,
        mistakes=[
            Mistake("clicks", wrong=_NS_CLICKS,
                    en="`{call}` gives {got}, and it should give {want}: `a` is the part of all posts that gets a "
                       "click from the own side, not the share among the clicks. What do you divide `a` by, so that "
                       "the clicks of both sides together count as 1?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `a` is het deel van alle posts met een klik "
                       "op de eigen kant, niet het aandeel onder de kliks. Waardoor deel je `a`, zodat de kliks van "
                       "beide kanten samen 1 zijn?"),
            Mistake("other", wrong=_NS_OTHER,
                    en="`{call}` gives {got}, and it should give {want}: `b` counts the clicks on posts from the other "
                       "side, so you give the share of the other side. Which of the two belongs above the line?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `b` telt de kliks op posts van de andere kant, "
                       "en zo geef je het aandeel van de andere kant. Welke van de twee hoort boven de deelstreep?"),
            Mistake("odds", wrong=_NS_ODDS,
                    en="`{call}` gives {got}, and it should give {want}: `a / b` says how many clicks on the own side "
                       "come per click on the other side, and that can be more than 1. A share is a part of the whole: "
                       "what is the whole here?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `a / b` zegt hoeveel kliks op de eigen kant er "
                       "komen per klik op de andere kant, en dat kan meer dan 1 zijn. Een aandeel is een deel van het "
                       "geheel: wat is hier het geheel?"),
            Mistake("likes", wrong=_NS_LIKES,
                    en="`{call}` gives {got}, and it should give {want}: with `like_a` and `like_b` alone, you leave "
                       "out what the feed showed, so every day gives the same share. Which two numbers already hold "
                       "`share`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met alleen `like_a` en `like_b` laat je weg wat "
                       "de feed liet zien, en zo geeft elke dag hetzelfde aandeel. Welke twee getallen bevatten "
                       "`share` al?"),
            Mistake("sum", wrong=_NS_SUM,
                    en="`{call}` gives {got}, and it should give {want}: `a + b` is the part of all posts that gets a "
                       "click, from either side. Which part of those clicks comes from the own side?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `a + b` is het deel van alle posts met een "
                       "klik, van welke kant ook. Welk deel van deze kliks komt van de eigen kant?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` after `return` with the share of the clicks that went to the own side.",
                      "nl": "Vervang de `...` na `return` door het aandeel van de kliks op de eigen kant."},
            "arguments": _args_text("share, like_a, like_b", {"en": "three numbers", "nl": "drie getallen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you divide the clicks on the own "
                            "side by the clicks on both sides?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deel je de kliks op de eigen kant door de "
                            "kliks op beide kanten?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: on which day does the share of the own side "
                              "first reach 90%?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op welke dag haalt het aandeel van de "
                              "eigen kant voor het eerst 90%?"},
        },
    ),
    "shown": FunctionBox(
        name="shown",
        function="shown",
        start=_SH_START,
        solution=_SH,
        visible=[(2020, 0.5, 50), (2021, 0.6, 50)],
        hidden=[(1, 0.5, 10), (7, 0.0, 20), (7, 1.0, 20), (3, 0.25, 1000), (2022, 0.6923, 50), (5, 0.9, 30)],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=shown_picture,
        mistakes=[
            Mistake("flip", wrong=_SH_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: with `>`, you count the posts whose number is "
                       "above `share`, the posts from the other side. Which way does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>` tel je de posts met een getal boven "
                       "`share`, de posts van de andere kant. Welke kant op gaat de vergelijking?"),
            Mistake("mean", wrong=_SH_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: `.mean()` gives the share of the posts from "
                       "the own side, not how many there are. Which method counts the `True` values?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `.mean()` geeft het aandeel posts van de eigen "
                       "kant, niet het aantal. Welke methode telt de waarden `True`?"),
            Mistake("mask", wrong=_SH_MASK,
                    en="`{call}` gives {got}: an array with `True` or `False` for each post, and the check asks for "
                       "one number. How do you count the `True` values in it?",
                    nl="`{call}` geeft {got}: een array met `True` of `False` voor elke post, en de check vraagt om "
                       "één getal. Hoe tel je de waarden `True` erin?"),
            Mistake("len", wrong=_SH_LEN,
                    en="`{call}` gives {got}, and it should give {want}: `len` counts all posts, `True` and `False` "
                       "alike. Which method adds up the `True` values, each as 1?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len` telt alle posts, `True` en `False` "
                       "allebei. Welke methode telt de waarden `True` op, elk als 1?"),
            Mistake("expected", wrong=_SH_EXPECTED,
                    en="`{call}` gives {got}, and it should give {want}: `share * n` is what a feed shows on average, "
                       "and the check asks for this one random day. Which posts in `draws` come from the own side?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `share * n` is wat een feed gemiddeld laat zien, "
                       "en de check vraagt naar deze ene willekeurige dag. Welke posts in `draws` komen van de eigen "
                       "kant?"),
            Mistake("new", wrong=_SH_NEW,
                    en="`{call}` gives {got}, and it should give {want}: a second `rng.random(size=n)` makes new "
                       "random numbers, so you count another day. Which array already holds the numbers of this day?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een tweede `rng.random(size=n)` maakt nieuwe "
                       "willekeurige getallen, en zo tel je een andere dag. Welke array bevat de getallen van deze dag "
                       "al?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` after `return` with the number of posts in `draws` that come from the "
                            "own side.",
                      "nl": "Vervang de `...` na `return` door het aantal posts in `draws` van de eigen kant."},
            "arguments": _args_text("seed, share, n", {"en": "three numbers", "nl": "drie getallen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you count the numbers in `draws` "
                            "below `share`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je de getallen in `draws` onder "
                            "`share`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: on which days does the random feed show fewer "
                              "posts from the own side than the average?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op welke dagen laat de willekeurige feed "
                              "minder posts van de eigen kant zien dan gemiddeld?"},
        },
    ),
    "effect": FunctionBox(
        name="effect",
        function="effect",
        start=_EF_START,
        solution=_EF,
        visible=[(_CHRONO, _CONTROL), (_FEWER, _CONTROL)],
        hidden=[(_NO_RESHARES, _CONTROL), ([50, 60], [40]), (_CHRONO_10, _CONTROL), (_FEWER_ARRAY, _CONTROL_ARRAY),
                ([40.5], [40.0, 41.0])],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=effect_picture,
        mistakes=[
            Mistake("flip", wrong=_EF_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: you take the control group minus the "
                       "treated group, so a drop looks like a rise. Which group comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt de controlegroep min de behandelde "
                       "groep, en zo lijkt een daling een stijging. Welke groep komt eerst?"),
            Mistake("sum", wrong=_EF_SUM,
                    en="`{call}` gives {got}, and it should give {want}: `np.sum` adds up the scores of everyone in a "
                       "group, so a bigger group gets a bigger number. Which function gives the score of an average "
                       "person?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `np.sum` telt de scores van iedereen in een "
                       "groep op, en zo krijgt een grotere groep een groter getal. Welke functie geeft de score van "
                       "een gemiddeld persoon?"),
            Mistake("median", wrong=_EF_MEDIAN,
                    en="`{call}` gives {got}, and it should give {want}: `np.median` takes the middle score of each "
                       "group. The studies compare the averages: which function gives those?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `np.median` neemt de middelste score van elke "
                       "groep. De studies vergelijken de gemiddelden: welke functie geeft een gemiddelde?"),
            Mistake("ratio", wrong=_EF_RATIO,
                    en="`{call}` gives {got}, and it should give {want}: dividing gives how many times higher one "
                       "average is, and the effect is the difference in points. Which operator gives a difference?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: delen geeft hoeveel keer hoger het ene "
                       "gemiddelde is, en het effect is het verschil in punten. Welke operator geeft een verschil?"),
            Mistake("minus", error=_type_error("unsupported operand", "list"),
                    en="With `{call}`, your function stops with a `TypeError`: Python cannot subtract one list from "
                       "another. Can you first take the average of each group, and then subtract?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: Python kan een lijst niet van een andere "
                       "lijst aftrekken. Kun je eerst het gemiddelde van elke groep nemen, en dan aftrekken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` after `return` with the average of `treated` minus the average of "
                            "`control`.",
                      "nl": "Vervang de `...` na `return` door het gemiddelde van `treated` min het gemiddelde van "
                            "`control`."},
            "arguments": _args_text("treated, control", {"en": "two lists of scores",
                                                         "nl": "twee lijsten met scores"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you subtract the average of "
                            "`control` from the average of `treated`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Trek je het gemiddelde van `control` af "
                            "van het gemiddelde van `treated`?"},
            "almost": {"en": "Right for the cases the check shows first, where each group has 20 people. But `{call}` "
                             "gives {got}, and it should give {want}. Does your average still hold for a group of "
                             "another size?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar heeft elke groep 20 "
                             "mensen. Alleen geeft `{call}` {got}, en het moet {want} zijn. Klopt je gemiddelde ook "
                             "bij een groep van een andere grootte?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how big are the effects next to how much "
                              "people differ?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe groot zijn de effecten naast hoeveel "
                              "mensen van elkaar verschillen?"},
        },
    ),
}

REQUIRED = ["next_share", "shown", "effect", "recall"]

CASES = [
    ("next_share", _NS_START, "empty", None),
    ("next_share", "", "empty", None),
    ("next_share", _NS, "correct", None),
    ("next_share", _ns("a / (b + a)"), "correct", None),
    ("next_share", _ns("a / sum([a, b])"), "correct", None),
    ("next_share", _ns("share * like_a / (share * like_a + (1 - share) * like_b)"), "correct", None),
    ("next_share", _NS_CLICKS, "wrong", "clicks"),
    ("next_share", _NS_OTHER, "wrong", "other"),
    ("next_share", _NS_ODDS, "wrong", "odds"),
    ("next_share", _NS_LIKES, "wrong", "likes"),
    ("next_share", _NS_SUM, "wrong", "sum"),
    ("next_share", _ns("a / a + b"), "wrong", None),
    ("next_share", _ns("a / (a + b"), "error", None),
    ("next_share", _NS.replace("def next_share(share, like_a, like_b):", "def next_share(share, like_a):"), "error",
     "arguments"),
    ("next_share", _NS.replace("    return a / (a + b)\n", "    answer = a / (a + b)\n"), "wrong", "no-return"),
    ("next_share", _NS.replace("    return a / (a + b)\n", "    print(a / (a + b))\n"), "wrong", "prints"),
    ("next_share", _NS + "    more = ...\n", "wrong", "dots-left"),
    ("next_share", "x = 1\n", "wrong", "no-function"),
    ("shown", _SH_START, "empty", None),
    ("shown", "", "empty", None),
    ("shown", _SH, "correct", None),
    ("shown", _sh("sum(draws < share)"), "correct", None),
    ("shown", _sh("int((share > draws).sum())"), "correct", None),
    ("shown", _sh("len(draws[draws < share])"), "correct", None),
    ("shown", _SH_FLIP, "wrong", "flip"),
    ("shown", _SH_MEAN, "wrong", "mean"),
    ("shown", _SH_MASK, "wrong", "mask"),
    ("shown", _SH_LEN, "wrong", "len"),
    ("shown", _SH_EXPECTED, "wrong", "expected"),
    ("shown", _SH_NEW, "wrong", "new"),
    ("shown", _sh("(draws < share).sum() + 1"), "wrong", None),
    ("shown", _sh("(draws < share).sum("), "error", None),
    ("shown", _SH.replace("def shown(seed, share, n):", "def shown(seed, share):"), "error", "arguments"),
    ("shown", _SH.replace("    return (draws < share).sum()\n", "    answer = (draws < share).sum()\n"), "wrong",
     "no-return"),
    ("shown", _SH.replace("    return (draws < share).sum()\n", "    print((draws < share).sum())\n"), "wrong",
     "prints"),
    ("shown", _SH + "    more = ...\n", "wrong", "dots-left"),
    ("shown", "x = 1\n", "wrong", "no-function"),
    ("effect", _EF_START, "empty", None),
    ("effect", "", "empty", None),
    ("effect", _EF, "correct", None),
    ("effect", _ef("sum(treated) / len(treated) - sum(control) / len(control)"), "correct", None),
    ("effect", _ef("-(np.mean(control) - np.mean(treated))"), "correct", None),
    ("effect", _EF_TWENTY, "almost", None),
    ("effect", _EF_FLIP, "wrong", "flip"),
    ("effect", _EF_SUM, "wrong", "sum"),
    ("effect", _EF_MEDIAN, "wrong", "median"),
    ("effect", _EF_RATIO, "wrong", "ratio"),
    ("effect", _EF_MINUS, "error", "minus"),
    ("effect", _ef("np.mean(treated) - np.mean(control) + 1"), "wrong", None),
    ("effect", _ef("np.mean(treated) - np.mean(control"), "error", None),
    ("effect", _EF.replace("def effect(treated, control):", "def effect(treated):"), "error", "arguments"),
    ("effect", _EF.replace("    return np.mean", "    answer = np.mean"), "wrong", "no-return"),
    ("effect", _EF.replace("    return np.mean(treated) - np.mean(control)\n",
                           "    print(np.mean(treated) - np.mean(control))\n"), "wrong", "prints"),
    ("effect", _EF + "    more = ...\n", "wrong", "dots-left"),
    ("effect", "x = 1\n", "wrong", "no-function"),
]
