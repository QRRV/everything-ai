# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-countermeasures: side_share gives, for each note of a table of ratings, the share of the
raters of one side who found it helpful; bridged gives the notes that both sides find helpful enough, the simplified
rule of community notes; saved gives the reposts a note saves, given the hour it appears.

Sources, read on 4 December 2026.
- University of Cambridge, Social media experiment reveals potential to 'inoculate' millions of users against
  misinformation, 24 August 2022, https://www.cam.ac.uk/stories/inoculateexperiment, on the study of Jon Roozenbeek,
  Sander van der Linden, Beth Goldberg, Stephan Lewandowsky and others in Science Advances, 2022: the team "created 90-second clips designed to
  familiarise users with manipulation techniques such as scapegoating and deliberate incoherence"; "Six initial
  controlled experiments featured 6,464 participants"; "Google Jigsaw exposed around 5.4 million US YouTubers to an
  inoculation video"; their ability to recognize manipulation techniques increased by 5% on average, as the release
  reports; "In total, 22,632 users answered a question."
- Cornell Chronicle, AI succeeds in combatting conspiracy theories, 12 September 2024,
  https://news.cornell.edu/stories/2024/09/ai-succeeds-combatting-conspiracy-theories, on Thomas Costello, Gordon
  Pennycook and David Rand, Durably reducing conspiracy beliefs through dialogues with AI, Science, 13 September 2024:
  a large language model was used "to engage more than 2,000 conspiracy believers in personalized, evidence-based
  dialogues"; "These conversations, lasting an average of 8.4 minutes"; belief "in a chosen conspiracy theory by
  about 20%"; "these reductions last for at least two months".
- X, Community Notes documentation, Note ranking, https://raw.githubusercontent.com/twitter/communitynotes/main/
  documentation/under-the-hood/ranking-notes.md: "Matrix factorization identifies notes that are liked by people who
  normally disagree"; "it must be rated helpful by raters with a diversity of viewpoints (factor embeddings)"; notes
  "with a Note Helpfulness Score of 0.40 and above earn the status of Helpful"; "All Community Notes start with the
  Needs More Ratings status until they receive at least 5 total ratings."
- Stefan Wojcik, Sophie Hilgard, Nick Judd, Delia Mocanu, Stephen Ragain, M.B. Fallin Hunzaker, Keith Coleman and Jay
  Baxter, on Birdwatch, the earlier name of Community Notes, arXiv, 27 October 2022, https://arxiv.org/abs/2210.15723:
  the algorithm looks for notes that "appeal
  broadly across heterogeneous user groups"; notes "are found subjectively helpful by individuals from diverse
  political viewpoints".
- Associated Press via PBS NewsHour, 7 January 2025,
  https://www.pbs.org/newshour/nation/meta-says-it-will-follow-x-replace-fact-checking-with-community-notes:
  "Starting in the U.S., Meta will end its fact-checking program with independent third parties."
- University of Washington News, 18 September 2025,
  https://www.washington.edu/news/2025/09/18/community-notes-x-false-information-viral, on Isaac Slaughter, Axel
  Peytavin, Johan Ugander and Martin Saveski, PNAS, 2025: "After getting a Community Note, on average, reposts dropped
  46% and likes dropped 44%."; over the whole life of a post, "the drops were 12% for reposts, 13% for likes, 7% for
  replies and 6% for views"; "Notes that take 48 hours or so to go up have almost no effect."; "Between March and
  June of 2023, researchers tracked 40,000 posts for which a note was suggested."
- Thomas Renault, David Restrepo-Amariles and Aurore Troussel-Clément, Collaboratively adding context to social media
  posts reduces the sharing of false news, 3 April 2024, https://arxiv.org/abs/2404.02803: "this translates to a
  49.1% reduction in retweet numbers"; "Community Notes also increase by 80% the probability that a tweet is deleted
  by its creator"; the delay "is around 15.5 hours (the median is 14.3 hours)"; "Our analysis suggests a 16.34%
  reduction in the total number of retweets".

The notes, the ratings in RATINGS and LATE, the sides Blue and Red, the level of 60% and the reposts in REPOSTS are
made up by the course; the drop of 46% is the average of Slaughter and others, and the hour of 15 rounds the delay of
Renault and others. The real algorithm learns the viewpoints of raters from their earlier ratings; the course gives
each rater a side. The pictures show the learner's values with html.escape.
"""

import ast
import copy
import html
import math
import re

import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-countermeasures"
LANGS = ("en", "nl")

# the made-up notes under six posts, and for each note how many of the 8 Blue raters and of the 4 Red raters found it
# helpful; a rater's side is what the real algorithm learns from earlier ratings, here it is given
_HELPFUL = {
    "Photo is from 2019": (7, 4),
    "Quote is cut short": (7, 1),
    "Poll asked 40 people": (5, 3),
    "This party always lies": (8, 0),
    "Video is satire": (3, 4),
    "Per year, not per month": (6, 2),
}
_RATERS = {"Blue": [f"b{i}" for i in range(1, 9)], "Red": [f"r{i}" for i in range(1, 5)]}


def _ratings() -> pd.DataFrame:
    """One row per rating: every rater rates every note, and for note number k the raters from place k on, going
    round, are the ones who found it helpful, so that no rater always agrees with another."""
    rows = []
    for k, (note, yes) in enumerate(_HELPFUL.items()):
        for side, n in zip(("Blue", "Red"), yes):
            raters = _RATERS[side]
            for i, rater in enumerate(raters):
                rows.append((rater, side, note, int((i - k) % len(raters) < n)))
    return pd.DataFrame(rows, columns=["rater", "side", "note", "helpful"])


RATINGS = _ratings()
NOTES = sorted(_HELPFUL)   # the notes from A to Z, in the order groupby gives them
# a few more made-up ratings: not every rater rates every note, and one note gets no ratings from Red
LATE = pd.DataFrame([("b1", "Blue", "Map is old", 1), ("b2", "Blue", "Map is old", 0), ("r1", "Red", "Map is old", 1),
                     ("b3", "Blue", "Map is old", 1), ("r2", "Red", "Map is old", 1),
                     ("b1", "Blue", "Ad was paid", 1), ("b4", "Blue", "Ad was paid", 1)],
                    columns=["rater", "side", "note", "helpful"])
LEVEL = 0.6   # a note is shown when at least this share of the raters of each side finds it helpful

# the made-up hours after a false post at which 40 people reposted it, without a note: most reposts come early
REPOSTS = pd.Series([0] * 8 + [1] * 7 + [2] * 6 + [3] * 4 + [4] * 3 + [5] * 3 + [6] * 2 + [8] * 2 + [11, 14, 17, 19, 26])
DROP = 0.46       # after a note, reposts dropped 46% on average (Slaughter and others, 2025)
NOTE_HOUR = 15    # hours: notes came about 15 hours after the post (Renault and others, 2024)


def side_share(ratings, side):
    mine = ratings[ratings["side"] == side]
    return mine.groupby("note")["helpful"].mean()


def bridged(blue, red, level):
    shown = []
    for note in blue:
        if min(blue[note], red[note]) >= level:
            shown.append(note)
    return shown


def saved(times, hour, drop):
    later = times[times >= hour]
    return len(later) * drop


BLUE = {note: float(v) for note, v in side_share(RATINGS, "Blue").items()}
RED = {note: float(v) for note, v in side_share(RATINGS, "Red").items()}


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up ratings and reposts."""
    overall = RATINGS.groupby("note")["helpful"].mean()
    return {
        "ratings": len(RATINGS),
        "notes": len(NOTES),
        "raters": {side: len(r) for side, r in _RATERS.items()},
        "blue": BLUE,
        "red": RED,
        "shown": bridged(BLUE, RED, LEVEL),
        "shown_half": bridged(BLUE, RED, 0.5),
        "majority": sorted(n for n, v in overall.items() if v >= LEVEL),
        "reposts": len(REPOSTS),
        "early": int((REPOSTS < 2).sum()),
        "saved_late": round(saved(REPOSTS, NOTE_HOUR, DROP), 2),
        "saved_early": round(saved(REPOSTS, 2, DROP), 2),
        "saved_now": round(saved(REPOSTS, 0, DROP), 2),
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
        "title": "Two rules for showing a note",
        "axis_x": "helpful among Blue (8 raters)",
        "axis_y": "helpful among Red (4 raters)",
        "labels": {"Photo is from 2019": "photo", "Quote is cut short": "quote", "Poll asked 40 people": "poll",
                   "This party always lies": "party", "Video is satire": "satire",
                   "Per year, not per month": "per year"},
        "majority": "majority",
        "legend": ("bridging: at least 60% on each side", "majority: at least 60% of all 12 ratings",
                   "shown by bridging", "not shown"),
        "source": "Made-up ratings; rule after Community Notes, simplified.",
        "alt": "A map of {notes} made-up notes, each at its share of helpful ratings among 8 Blue raters across and "
               "among 4 Red raters up. A frame marks where both shares are at least 60%: bridging shows the notes "
               "inside it, {shown}. A dashed line marks where 60% of all 12 ratings are helpful: a majority shows "
               "the {majority} notes to the right of it, among them two that Red rejects, on the cut quote and on "
               "the party. The note on satire, with all of Red and few of Blue, is shown by neither rule.",
    },
    "nl": {
        "title": "Twee regels om een note te tonen",
        "axis_x": "nuttig bij Blue (8 beoordelaars)",
        "axis_y": "nuttig bij Red (4 beoordelaars)",
        "labels": {"Photo is from 2019": "foto", "Quote is cut short": "uitspraak", "Poll asked 40 people": "peiling",
                   "This party always lies": "partij", "Video is satire": "satire",
                   "Per year, not per month": "per jaar"},
        "majority": "meerderheid",
        "legend": ("bridging: aan elke kant minstens 60%", "meerderheid: minstens 60% van alle 12 beoordelingen",
                   "getoond door bridging", "niet getoond"),
        "source": "Verzonnen beoordelingen; regel naar Community Notes, vereenvoudigd.",
        "alt": "Een kaart van {notes} verzonnen notes, elk op het aandeel nuttige beoordelingen bij 8 beoordelaars "
               "van Blue naar rechts en bij 4 beoordelaars van Red naar boven. Een kader omlijnt het gebied met twee "
               "aandelen van minstens 60%: bridging toont de notes daarbinnen, {shown}. Een gestippelde lijn geeft "
               "aan waar 60% van alle 12 beoordelingen nuttig is: een meerderheid toont de {majority} notes rechts "
               "van de lijn, ook twee met een afwijzing van Red, over de ingekorte uitspraak en over de partij. De "
               "note over satire, met alle steun van Red en weinig van Blue, verschijnt bij geen van beide regels.",
    },
}

_PX0, _PX1 = 62.0, 230.0    # the idea picture: the share 0 and 1 across
_PY0, _PY1 = 210.0, 42.0    # the idea picture: the share 0 and 1 up
# where each label sits beside its dot: to the right (1) or to the left (-1), and how far down
_LABEL_AT = {"Photo is from 2019": (-1, 13), "Quote is cut short": (-1, 3), "Poll asked 40 people": (1, 3),
             "This party always lies": (1, 3), "Video is satire": (-1, 3), "Per year, not per month": (1, 3)}


def _px(v: float) -> float:
    return _PX0 + v * (_PX1 - _PX0)


def _py_(v: float) -> float:
    return _PY0 - v * (_PY0 - _PY1)


def idea_picture(lang: str) -> str:
    """Ink only: each note at its share of helpful ratings among Blue across and among Red up; a frame for the notes
    that bridging shows, both shares at least LEVEL, and a dashed line for a majority of all ratings."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    n_blue, n_red = (len(r) for r in _RATERS.values())
    parts = [_t(8, 14, w["title"], 11, 700, ink), _t(8, 30, w["axis_y"], 8, 600, ink2)]
    for v, label in ((0.0, "0"), (0.5, "50%"), (1.0, "100%")):
        parts += [_line(_px(v), _PY1, _px(v), _PY0, ink3, 0.8 if v == 0 else 0.5, "" if v == 0 else "2 2"),
                  _line(_PX0, _py_(v), _PX1, _py_(v), ink3, 0.8 if v == 0 else 0.5, "" if v == 0 else "2 2"),
                  _t(_px(v), _PY0 + 11, label, 8, 500, ink3, "middle"),
                  _t(_PX0 - 5, _py_(v) + 3, label, 8, 500, ink3, "end")]
    parts.append(_t((_PX0 + _PX1) / 2, _PY0 + 23, w["axis_x"], 8, 600, ink2, "middle"))
    parts.append(_rect(_px(LEVEL), _PY1, _px(1.0) - _px(LEVEL), _py_(LEVEL) - _PY1, "none", ink, rx=2))
    # a majority of all ratings: n_blue * blue + n_red * red >= LEVEL * (n_blue + n_red), a line across the square
    total = LEVEL * (n_blue + n_red)
    b_top, b_bottom = (total - n_red) / n_blue, total / n_blue
    at = 0.25   # the label of the line sits a quarter of the way down, to its left
    parts += [_line(_px(b_top), _PY1, _px(b_bottom), _PY0, ink2, 1.1, "4 3"),
              _t(_px(b_top + at * (b_bottom - b_top)) - 6, _PY1 + at * (_PY0 - _PY1) + 3, w["majority"], 8, 600,
                 ink2, "end")]
    shown = bridged(BLUE, RED, LEVEL)
    for note in NOTES:
        cx, cy = _px(BLUE[note]), _py_(RED[note])
        if note in shown:
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.6" style="fill:{ink}"></circle>')
        else:
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.4" style="fill:none;stroke:{ink};'
                         f'stroke-width:1.2"></circle>')
        side, up = _LABEL_AT[note]
        parts.append(_t(cx + 7 * side, cy + up, w["labels"][note], 8.5, 600, ink, "start" if side > 0 else "end"))
    legend_y = _PY0 + 40
    parts += [_rect(8, legend_y - 8, 14, 10, "none", ink, rx=2), _t(27, legend_y, w["legend"][0], 8, 500, ink2),
              _line(8, legend_y + 11, 22, legend_y + 11, ink2, 1.1, "4 3"),
              _t(27, legend_y + 14, w["legend"][1], 8, 500, ink2),
              f'<circle cx="15" cy="{legend_y + 25:.1f}" r="3.2" style="fill:{ink}"></circle>',
              _t(27, legend_y + 28, w["legend"][2], 8, 500, ink2),
              f'<circle cx="168" cy="{legend_y + 25:.1f}" r="3" style="fill:none;stroke:{ink};stroke-width:1.2">'
              f'</circle>',
              _t(178, legend_y + 28, w["legend"][3], 8, 500, ink2),
              _line(8, legend_y + 37, 322, legend_y + 37, ink3, 0.8),
              _t(8, legend_y + 49, w["source"], 8, 500, ink3)]
    overall = RATINGS.groupby("note")["helpful"].mean()
    majority = sum(1 for v in overall if v >= LEVEL)
    alt = w["alt"].format(notes=len(NOTES), shown=", ".join(w["labels"][n] for n in shown),
                          majority=majority)
    return _svg(legend_y + 57, alt, parts)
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
        "yours": {"side_share": "your side_share", "bridged": "your bridged", "saved": "your saved"},
        "alt": {"side_share": "For each note of C.RATINGS, the share of helpful ratings among Blue and among Red, as "
                              "your side_share gives it: {rows}.",
                "bridged": "For each note, whether your bridged shows it, at a level of 60%, of 50% and of 75%: "
                           "{rows}.",
                "saved": "For each hour from 0 to 30, the reposts your saved says a note at that hour saves: {rows}."},
        "side_share": {
            "title": "Your side_share, note by note",
            "intro": "A row for each note of `C.RATINGS`, with a column for each side: a thin outline for the share "
                     "the course works out, a bar for the share your `side_share` gives, and your number beside it.",
            "none": "No picture yet: once your function gives a number for each note, it appears here.",
            "right": "Right: the note on the photo gets support from both sides, and the note on the party gets "
                     "all of Blue and none of Red. Blue has twice as many raters as Red: what would a "
                     "majority of all twelve raters decide on that note?",
            "all": "Both columns show the same shares: you take all raters, not the raters of `side`. Which rows "
                   "belong to `side`?",
            "other": "Your columns are swapped: for Blue you give the share among Red, and the reverse. Which "
                     "comparison keeps the rows of `side`?",
            "sum": "Your numbers count raters, not shares: 7 of 8 raters is a share of 88%. What do you divide by?",
            "off": "Some bars differ from the course's shares. Do you keep only the rows of `side`?",
            "elsewhere": "Right for these ratings, but not for every case of the check. Do you keep the rows whose "
                         "column `side` holds `side`?",
            "heads": ["note", "Blue", "Red"],
            "count": "right for {n} of 12 shares",
            "extra": "Not a note of C.RATINGS: {names}",
        },
        "bridged": {
            "title": "Your bridged, level by level",
            "intro": "For each note, its share of helpful ratings among Blue and among Red, then a column for each "
                     "level: a filled cell where your `bridged` shows the note, and a gray frame where the course "
                     "shows it.",
            "none": "No picture yet: once your function gives a list of notes for each level, it appears here.",
            "right": "Right: at 60%, two notes are shown, on the photo and on the poll, each with support from both "
                     "sides. The notes on the cut quote and on the party have most of the ratings behind them, but "
                     "Red rejects both. Where would you set the level?",
            "max": "You show almost every note: with `max`, one side is enough. Which of the two shares has to reach "
                   "the level?",
            "mean": "You show the note on satire: with the mean, the 100% of Red makes up for the 38% of Blue. Which "
                    "share has to reach the level?",
            "blue": "You show the notes that Blue supports, two of them rejected by Red: you look at Blue only. Where "
                    "does `red` come in?",
            "red": "You show the note on satire, which Blue rejects: you look at Red only. Where does `blue` come in?",
            "low": "You show the notes that at least one side rejects. Which way does the comparison go?",
            "strict": "In the column of 50%, the share of Red for the note on per year is exactly 50%: you leave the "
                      "note out. Does a share of exactly the level count?",
            "off": "Some cells differ from the course's. Does your condition ask for both shares to reach `level`?",
            "elsewhere": "Right for these levels, but not for every case of the check. Does your condition ask for "
                         "both shares to reach `level`?",
            "heads": ["note", "Blue", "Red"],
            "setting": "level",
            "yes": "shown",
            "no": "not shown",
            "count": "right for {n} of 18 cells",
            "extra": "Not a note of C.RATINGS: {names}",
        },
        "saved": {
            "title": "Your saved, hour by hour",
            "intro": "For each hour from 0 to 30 at which a note could appear under the post of `C.REPOSTS`: a gray "
                     "ring for the reposts the course says the note saves, with a drop of 46%, and a dot for what "
                     "your `saved` gives.",
            "none": "No picture yet: once your function gives a number for each hour, it appears here.",
            "right": "Right: a note right away would save 18.4 of the 40 reposts, and a note after 15 hours just "
                     "1.38, since most people reposted in the first hours. Why does a note that comes late change so "
                     "little?",
            "before": "Your dots rise with the hour: you count the reposts before the note, and a note cannot stop "
                      "those anymore. Which reposts come at or after `hour`?",
            "all": "Your dots stay at 18.4 for every hour: `len` counts all 40 reposts. How do you keep only the "
                   "reposts where `times >= hour` is `True`?",
            "strict": "Your dots are a step too low in the hours with a repost: you leave out the reposts in the hour "
                      "of the note itself. Does a repost in that hour count?",
            "off": "Some dots differ from the course's rings. Do you keep the reposts from `hour` on, and multiply "
                   "their number by `drop`?",
            "elsewhere": "Right for these hours, but not for every case of the check. Do you keep the reposts from "
                         "`hour` on, the hour itself included?",
            "axis_x": "hour the note appears",
            "axis_y": "reposts saved",
            "mark": "about 15 hours",
            "count": "right for {n} of 31 hours",
        },
    },
    "nl": {
        "yours": {"side_share": "jouw side_share", "bridged": "jouw bridged", "saved": "jouw saved"},
        "alt": {"side_share": "Voor elke note van C.RATINGS het aandeel nuttige beoordelingen bij Blue en bij Red, "
                              "zoals jouw side_share het geeft: {rows}.",
                "bridged": "Voor elke note of jouw bridged de note toont, bij een grens van 60%, van 50% en van 75%: "
                           "{rows}.",
                "saved": "Voor elk uur van 0 tot 30 het aantal reposts dat een note op dat uur volgens jouw saved "
                         "voorkomt: {rows}."},
        "side_share": {
            "title": "Jouw side_share, note voor note",
            "intro": "Een rij voor elke note van `C.RATINGS`, met een kolom voor elke kant: een dunne rand voor het "
                     "aandeel volgens de course, een balk voor het aandeel uit jouw `side_share`, en je getal ernaast.",
            "none": "Nog geen afbeelding: zodra je functie voor elke note een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: de note over de foto krijgt steun van beide kanten, en de note over de partij krijgt "
                     "alle steun van Blue en niets van Red. Blue heeft twee keer zoveel beoordelaars als "
                     "Red: wat zou een meerderheid van alle twaalf beoordelaars over deze note beslissen?",
            "all": "Beide kolommen tonen dezelfde aandelen: je neemt alle beoordelaars, niet de beoordelaars van "
                   "`side`. Welke rijen horen bij `side`?",
            "other": "Je kolommen zijn verwisseld: bij Blue geef je het aandeel onder Red, en andersom. Welke "
                     "vergelijking houdt de rijen van `side` over?",
            "sum": "Je getallen tellen beoordelaars, geen aandelen: 7 van de 8 beoordelaars is een aandeel van 88%. "
                   "Waardoor deel je?",
            "off": "Sommige balken wijken af van de aandelen volgens de course. Houd je alleen de rijen van `side` "
                   "over?",
            "elsewhere": "Goed voor deze beoordelingen, maar niet voor elk geval van de check. Houd je de rijen over "
                         "met `side` in de kolom `side`?",
            "heads": ["note", "Blue", "Red"],
            "count": "goed voor {n} van de 12 aandelen",
            "extra": "Geen note van C.RATINGS: {names}",
        },
        "bridged": {
            "title": "Jouw bridged, grens voor grens",
            "intro": "Voor elke note het aandeel nuttige beoordelingen bij Blue en bij Red, en dan een kolom voor "
                     "elke grens: een gevuld vakje waar jouw `bridged` de note toont, en een grijze rand waar de "
                     "course de note toont.",
            "none": "Nog geen afbeelding: zodra je functie voor elke grens een lijst met notes geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: bij 60% verschijnen twee notes, over de foto en over de peiling, elk met steun van beide "
                     "kanten. De notes over de ingekorte uitspraak en over de partij hebben de meeste beoordelingen "
                     "mee, maar Red wijst beide notes af. Waar zou jij de grens leggen?",
            "max": "Je toont bijna elke note: met `max` is één kant genoeg. Welk van de twee aandelen moet de grens "
                   "halen?",
            "mean": "Je toont de note over satire: met het gemiddelde maakt 100% van Red de 38% van Blue goed. Welk "
                    "aandeel moet de grens halen?",
            "blue": "Je toont de notes met steun van Blue, ook twee met een afwijzing van Red: je kijkt alleen naar "
                    "Blue. Waar komt `red` in beeld?",
            "red": "Je toont de note over satire, met een afwijzing van Blue: je kijkt alleen naar Red. Waar komt "
                   "`blue` in beeld?",
            "low": "Je toont de notes met minstens één kant onder de grens. Welke kant op gaat de vergelijking?",
            "strict": "In de kolom van 50% is het aandeel van Red bij de note over per jaar precies 50%: je laat de "
                      "note weg. Telt een aandeel van precies de grens mee?",
            "off": "Sommige vakjes wijken af van de course. Vraagt je voorwaarde om twee aandelen van minstens "
                   "`level`?",
            "elsewhere": "Goed voor deze grenzen, maar niet voor elk geval van de check. Vraagt je voorwaarde om twee "
                         "aandelen van minstens `level`?",
            "heads": ["note", "Blue", "Red"],
            "setting": "grens",
            "yes": "getoond",
            "no": "niet getoond",
            "count": "goed voor {n} van de 18 vakjes",
            "extra": "Geen note van C.RATINGS: {names}",
        },
        "saved": {
            "title": "Jouw saved, uur voor uur",
            "intro": "Voor elk uur van 0 tot 30 waarop een note onder de post van `C.REPOSTS` kan verschijnen: een "
                     "grijze ring voor het aantal voorkomen reposts volgens de course, bij een daling van 46%, en een "
                     "stip voor wat jouw `saved` geeft.",
            "none": "Nog geen afbeelding: zodra je functie voor elk uur een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: een note meteen zou 18,4 van de 40 reposts voorkomen, en een note na 15 uur slechts 1,38, "
                     "want de meeste reposts kwamen in de eerste uren. Waarom verandert een late note zo "
                     "weinig?",
            "before": "Je stippen stijgen met het uur: je telt de reposts van de uren voor de note, en zulke reposts "
                      "houdt een note niet meer tegen. Welke reposts komen vanaf `hour`?",
            "all": "Je stippen blijven bij elk uur op 18,4: `len` telt alle 40 reposts. Hoe houd je alleen de reposts "
                   "over waar `times >= hour` gelijk is aan `True`?",
            "strict": "In de uren met een repost staan je stippen onder de ringen: je laat de reposts in het uur "
                      "van de note zelf weg. Telt een repost in dat uur mee?",
            "off": "Sommige stippen wijken af van de ringen van de course. Houd je de reposts vanaf `hour` over, en "
                   "vermenigvuldig je het aantal met `drop`?",
            "elsewhere": "Goed voor deze uren, maar niet voor elk geval van de check. Houd je de reposts vanaf `hour` "
                         "over, met het uur zelf erbij?",
            "axis_x": "uur waarop de note verschijnt",
            "axis_y": "voorkomen reposts",
            "mark": "ongeveer 15 uur",
            "count": "goed voor {n} van de 31 uren",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int or a float, a Series as a dict."""
    if isinstance(v, pd.Series):
        return {_py(k): _py(x) for k, x in v.items()}
    return v.item() if hasattr(v, "item") and not isinstance(v, (str, bytes)) else v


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


def _which(mine: list, variants: dict) -> str:
    """The key of the first known answer that gives the same picture as the learner's, or "off"."""
    for key, rows in variants.items():
        if len(mine) == len(rows) and all(check.same_value(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"
def _pct(v: float) -> str:
    """A share of the learner's as a whole percentage, half up, cut to fit a small cell."""
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return _cut(f"{math.floor(v * 100 + 0.5)}%")


def _num(v: float) -> str:
    """A number of the learner's: a whole number without a fraction, anything else to two digits."""
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return str(int(v)) if v == int(v) else _cut(f"{v:.2f}".rstrip("0"))


def _sides(fn) -> tuple | None:
    """The learner's shares for Blue and for Red as {note: number}, or None when the function does not give numbers."""
    got = _call(lambda: (fn(RATINGS.copy(), "Blue"), fn(RATINGS.copy(), "Red")))
    if type(got) is not tuple:
        return None
    blue, red = _values(got[0]), _values(got[1])
    if blue is None or red is None or not (blue or red):
        return None
    return got, blue, red


_SX = {"Blue": (132.0, 196.0), "Red": (228.0, 292.0)}   # side_share: where each side's bar and cell start
_SW = 58.0                                                # side_share: the length of a bar of 100%


def side_share_picture(seen) -> str:
    """For each note of C.RATINGS and each side, an outline for the course's share of helpful ratings, a bar for the
    learner's, and the learner's share as a percentage."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["side_share"]
    fn = _fn(seen)
    found_ = _sides(fn) if fn else None
    if found_ is None:
        return _none(w)
    (got_b, got_r), blue, red = found_
    mine = {"Blue": blue, "Red": red}
    want = {"Blue": BLUE, "Red": RED}
    pred, loss, ink, ink2, ink3 = _COLORS
    off = not (_same_values(got_b, side_share(RATINGS, "Blue")) and _same_values(got_r, side_share(RATINGS, "Red")))
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2)]
    for side, (bx, cx) in _SX.items():
        parts += [_t((bx + cx + 24) / 2, 30, heads[1 if side == "Blue" else 2], 8, 700, ink2, "middle"),
                  _t(bx, 44, "0", 8, 500, ink3), _t(bx + _SW, 44, "100%", 8, 500, ink3, "end")]
    y0, row = 52.0, 16.0
    right_ = 0
    alt_rows = []
    for r, note in enumerate(NOTES):
        y = y0 + r * row
        parts.append(_t(8, y + 8.5, note, 8.5, 500, ink2))
        cells = []
        for side, (bx, cx) in _SX.items():
            has = note in mine[side]
            v = mine[side].get(note, float("nan"))
            good = has and _close(v, want[side][note])
            right_ += good
            parts.append(_rect(bx, y, max(want[side][note] * _SW, 0.8), 10, "none", ink3, rx=1))
            if has and not math.isnan(v):
                parts.append(_rect(bx, y + 2, max(min(max(v, 0.0), 1.0) * _SW, 0.8), 6,
                                   "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss,
                                   rx=1))
            cell = _pct(v) if has else "-"
            parts += _number_cell(cx, y - 0.5, cell, good, 26.0)
            cells.append(f"{side} {cell}")
        alt_rows.append(f"{note}: " + ", ".join(cells))
    extra = sorted({str(k) for side in mine for k in mine[side] if k not in NOTES})
    height = _foot(w, parts, y0 + len(NOTES) * row + 4, right_, off, extra)
    if off:
        overall = {n: float(v) for n, v in RATINGS.groupby("note")["helpful"].mean().items()}
        counts = {side: {n: float(v) for n, v in RATINGS[RATINGS["side"] == side].groupby("note")["helpful"].sum()
                         .items()} for side in ("Blue", "Red")}
        key = "off"
        for k, (vb, vr) in {"all": (overall, overall), "other": (RED, BLUE),
                            "sum": (counts["Blue"], counts["Red"])}.items():
            if all(set(m) == set(v) and all(_close(m[n], v[n]) for n in v) for m, v in ((blue, vb), (red, vr))):
                key = k
                break
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, side_share):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("side_share", lang, parts, height, off, alt_rows, note_)


_LEVELS = (LEVEL, 0.5, 0.75)   # bridged: the levels of the picture
_FX0, _FSTEP, _FW = 222.0, 32.0, 24.0   # bridged: where the cells start, their step and their width


def _level_variant(test) -> list:
    """For each level of the picture, the notes of C.BLUE and C.RED for which test(blue, red, level) holds, in the
    place of the course's condition."""
    return [[n for n in BLUE if test(BLUE[n], RED[n], level)] for level in _LEVELS]


def bridged_picture(seen) -> str:
    """For each note, its shares among Blue and Red, and for each level of the picture a cell: filled when the
    learner's function shows the note, framed in gray when the course's does."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["bridged"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(lambda: [fn(dict(BLUE), dict(RED), level) for level in _LEVELS])
    if type(got) is not list or not all(isinstance(g, (list, tuple)) and all(isinstance(v, str) for v in g)
                                         for g in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    mine = [list(g) for g in got]
    want = [bridged(BLUE, RED, level) for level in _LEVELS]
    heads = w["heads"]
    parts = [_t(8, 50, heads[0], 8, 700, ink2), _t(160, 50, heads[1], 8, 700, ink2, "end"),
             _t(198, 50, heads[2], 8, 700, ink2, "end"),
             _t(_FX0 + _FSTEP + _FW / 2, 36, w["setting"], 8, 700, ink2, "middle")]
    for j, level in enumerate(_LEVELS):
        parts.append(_t(_FX0 + _FSTEP * j + _FW / 2, 50, _pct(level), 8, 600, ink2, "middle"))
    y0, row = 58.0, 16.0
    right_ = 0
    alt_rows = []
    for r, note in enumerate(NOTES):
        y = y0 + r * row
        parts += [_t(8, y + 9, note, 8.5, 500, ink), _t(160, y + 9, _pct(BLUE[note]), 8, 500, ink2, "end"),
                  _t(198, y + 9, _pct(RED[note]), 8, 500, ink2, "end")]
        named = []
        for j in range(len(_LEVELS)):
            x = _FX0 + _FSTEP * j
            hit, course = note in mine[j], note in want[j]
            good = hit == course
            right_ += good
            if hit:
                parts.append(_rect(x, y, _FW, 12, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                                   pred if good else loss, rx=2))
            else:
                parts.append(_rect(x, y, _FW, 12, "none", ink3, "1 2", rx=2))
            if course:
                parts.append(_rect(x - 2.5, y - 2.5, _FW + 5, 17, "none", ink3, rx=3))
            named.append(w["yes"] if hit else w["no"])
        alt_rows.append(f"{note}: " + ", ".join(named))
    extra = sorted({_written(v) for g in mine for v in g if v not in NOTES})
    off = mine != want
    height = _foot(w, parts, y0 + len(NOTES) * row + 2, right_, off, extra)
    if off:
        key = _which(mine, {"max": _level_variant(lambda b, r, le: max(b, r) >= le),
                            "mean": _level_variant(lambda b, r, le: (b + r) / 2 >= le),
                            "blue": _level_variant(lambda b, r, le: b >= le),
                            "red": _level_variant(lambda b, r, le: r >= le),
                            "low": _level_variant(lambda b, r, le: min(b, r) <= le),
                            "strict": _level_variant(lambda b, r, le: min(b, r) > le)})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, bridged):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("bridged", lang, parts, height, off, alt_rows, note_)


_HOURS = range(31)                  # saved: the hours of the picture
_GX0, _GX1 = 44.0, 314.0            # saved: the hour axis
_GY0, _GY1 = 176.0, 56.0            # saved: the axis of reposts, from 0 to _GTOP
_GTOP = 20.0


def _gx(h: float) -> float:
    return _GX0 + h / 30 * (_GX1 - _GX0)


def _gy(v: float) -> float:
    v = 0.0 if math.isnan(v) else max(0.0, min(v, _GTOP))
    return _GY0 - v / _GTOP * (_GY0 - _GY1)


def _hour_variant(keep) -> list:
    """For each hour of the picture, the reposts saved when keep(time, hour) picks the reposts, in the place of the
    course's comparison."""
    return [sum(1 for t in REPOSTS if keep(t, h)) * DROP for h in _HOURS]


def saved_picture(seen) -> str:
    """For each hour at which a note could appear, a gray ring for the reposts the course says it saves and a dot
    for the learner's number; a dashed line at the hour that notes took in a study."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["saved"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(lambda: [fn(REPOSTS.copy(), h, DROP) for h in _HOURS])
    if type(got) is not list:
        return _none(w)
    mine = []
    for v in got:
        v = _py(v)
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return _none(w)
        mine.append(float(v))
    want = [saved(REPOSTS, h, DROP) for h in _HOURS]
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(8, 40, w["axis_y"], 8, 700, ink2)]
    for v in (0, 5, 10, 15, 20):
        parts += [_t(_GX0 - 6, _gy(v) + 3, str(v), 8, 500, ink3, "end"), _line(_GX0, _gy(v), _GX1, _gy(v), ink3, 0.5)]
    for h in (0, 6, 12, 18, 24, 30):
        parts.append(_t(_gx(h), _GY0 + 12, str(h), 8, 500, ink3, "middle"))
    parts += [_t((_GX0 + _GX1) / 2, _GY0 + 24, w["axis_x"], 8, 700, ink2, "middle"),
              _line(_gx(NOTE_HOUR), _GY1 - 4, _gx(NOTE_HOUR), _GY0, ink2, 0.9, "3 2"),
              _t(_gx(NOTE_HOUR) + 3, _GY1 - 6, w["mark"], 8, 600, ink2)]
    right_ = 0
    alt_rows = []
    for h, v, c in zip(_HOURS, mine, want):
        good = _close(v, c)
        right_ += good
        parts.append(f'<circle cx="{_gx(h):.1f}" cy="{_gy(c):.1f}" r="3.6" style="fill:none;stroke:{ink3};'
                     f'stroke-width:1"></circle>')
        if not math.isnan(v):
            parts.append(f'<circle cx="{_gx(h):.1f}" cy="{_gy(v):.1f}" r="2.2" style="fill:{pred if good else loss}">'
                         f'</circle>')
        alt_rows.append(f"{h}: {_num(v)}")
    off = right_ < len(want)
    height = _foot(w, parts, _GY0 + 32, right_, off, [])
    if off:
        key = "off"
        for k, other in {"before": _hour_variant(lambda t, h: t < h), "all": _hour_variant(lambda t, h: True),
                         "strict": _hour_variant(lambda t, h: t > h)}.items():
            if all(_close(a, b) for a, b in zip(mine, other)):
                key = k
                break
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, saved):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("saved", lang, parts, height, off, alt_rows, note_)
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


_RATINGS = Table(RATINGS, "C.RATINGS")
_BLUE = Named(BLUE, "C.BLUE")
_RED = Named(RED, "C.RED")
_REPOSTS = Named(REPOSTS, "C.REPOSTS")


_HEAD = Table(RATINGS.head(30), "C.RATINGS.head(30)")
_TAIL = Table(RATINGS.tail(20), "C.RATINGS.tail(20)")
_LATE = Table(LATE, "C.LATE")
_SIDES = Table(RATINGS.replace({"side": {"Blue": "B", "Red": "R"}}), 'C.RATINGS.replace({"side": {"Blue": "B", "Red": "R"}})')


def _ss(fill: str, back: str = 'mine.groupby("note")["helpful"].mean()') -> str:
    return f"def side_share(ratings, side):\n    mine = {fill}\n    return {back}\n"


_SS_START = _ss("...")
_SS = _ss('ratings[ratings["side"] == side]')
_SS_ALL = _ss("ratings")
_SS_OTHER = _ss('ratings[ratings["side"] != side]')
_SS_QUOTES = _ss('ratings[ratings["side"] == "side"]')
_SS_SUM = _ss('ratings[ratings["side"] == side]', 'mine.groupby("note")["helpful"].sum()')
_SS_KEY = _ss("ratings[side]")
_SS_ROWS = _ss('ratings["side"] == side')


def _br(fill: str) -> str:
    return ("def bridged(blue, red, level):\n    shown = []\n    for note in blue:\n"
            f"        if {fill}:\n            shown.append(note)\n    return shown\n")


_BR_START = _br("...")
_BR = _br("min(blue[note], red[note]) >= level")
_BR_FIXED = _br("min(blue[note], red[note]) > level")   # almost: right unless a share is exactly the level
_BR_MAX = _br("max(blue[note], red[note]) >= level")
_BR_MEAN = _br("(blue[note] + red[note]) / 2 >= level")
_BR_BLUE = _br("blue[note] >= level")
_BR_RED = _br("red[note] >= level")
_BR_LOW = _br("min(blue[note], red[note]) <= level")


def _sv(fill: str) -> str:
    return f"def saved(times, hour, drop):\n    later = {fill}\n    return len(later) * drop\n"


_SV_START = _sv("...")
_SV = _sv("times[times >= hour]")
_SV_FIXED = _sv("times[times > hour]")   # almost: right unless a repost comes in the very hour of the note
_SV_BEFORE = _sv("times[times < hour]")
_SV_ALL = _sv("times >= hour")
_SV_PARENS = _sv("times(times >= hour)")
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
    "side_share": FunctionBox(
        name="side_share",
        function="side_share",
        start=_SS_START,
        solution=_SS,
        visible=[(_RATINGS, "Blue"), (_RATINGS, "Red")],
        hidden=[(_LATE, "Blue"), (_LATE, "Red"), (_HEAD, "Red"), (_SIDES, "R"), (_TAIL, "Blue")],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=side_share_picture,
        mistakes=[
            Mistake("all", wrong=_SS_ALL,
                    en="`{call}` gives {got}, and it should give {want}: `mine = ratings` keeps the ratings of both "
                       "sides, so you get the share among all raters. Which rows of `ratings` belong to `side`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `mine = ratings` houdt de beoordelingen van "
                       "beide kanten over, en zo krijg je het aandeel onder alle beoordelaars. Welke rijen van "
                       "`ratings` horen bij `side`?"),
            Mistake("other", wrong=_SS_OTHER,
                    en="`{call}` gives {got}, and it should give {want}: with `!=`, you keep the rows of the raters "
                       "on the opposite side, so for Blue you get the share among Red. Which comparison keeps the "
                       "rows of `side` itself?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `!=` houd je de rijen van de beoordelaars "
                       "aan de overkant over, en zo krijg je bij Blue het aandeel onder Red. Welke vergelijking houdt "
                       "de rijen van `side` zelf over?"),
            Mistake("quotes", wrong=_SS_QUOTES,
                    en="`{call}` gives {got}: your filter keeps no rows, since with quotes, `\"side\"` is just the "
                       "word side, and no rater has that as a side. What do you get without the quotes?",
                    nl="`{call}` geeft {got}: je filter houdt geen rijen over, want met aanhalingstekens is `\"side\"` "
                       "gewoon het woord side, en geen beoordelaar heeft zo'n kant. Wat krijg je zonder de "
                       "aanhalingstekens?"),
            Mistake("sum", wrong=_SS_SUM,
                    en="`{call}` gives {got}, and it should give {want}: `.sum()` counts the raters who found each "
                       "note helpful. Which method gives the share: that count divided by the number of raters?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `.sum()` telt per note de beoordelaars die "
                       "de note nuttig vonden. Welke methode geeft het aandeel: dat aantal gedeeld door het aantal "
                       "beoordelaars?"),
            Mistake("key", error=_key_error(("Blue", "Red", "B", "R")),
                    en="With `{call}`, your function stops with a `KeyError`: `ratings[side]` looks for a column "
                       "named after the side, such as `Blue`, and the table has no such column. Which column holds "
                       "the side of each rater?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `ratings[side]` zoekt een kolom met de naam "
                       "van de kant, zoals `Blue`, en de tabel heeft zo'n kolom niet. In welke kolom staat de kant "
                       "van elke beoordelaar?"),
            Mistake("rows", error=_key_error(("note",)),
                    en="With `{call}`, your function stops with a `KeyError`: `ratings[\"side\"] == side` gives "
                       "`True` or `False` for each row, not the rows themselves, and that has no column `note`. How "
                       "do you keep only the rows where it is `True`?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `ratings[\"side\"] == side` geeft voor elke "
                       "rij `True` of `False`, niet de rijen zelf, en daarin zit geen kolom `note`. Hoe houd je "
                       "alleen de rijen met `True` over?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the rows of `ratings` whose side is `side`.",
                      "nl": "Vervang de `...` door de rijen van `ratings` met als kant `side`."},
            "arguments": _args_text("ratings, side", {"en": "a table of ratings and a side",
                                                      "nl": "een tabel met beoordelingen en een kant"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you keep only the rows whose column "
                            "`side` holds `side`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houd je alleen de rijen over met `side` "
                            "in de kolom `side`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which note do all Blue raters find helpful, "
                              "and no Red rater?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke note vinden alle beoordelaars van "
                              "Blue nuttig, en geen enkele beoordelaar van Red?"},
        },
    ),
    "bridged": FunctionBox(
        name="bridged",
        function="bridged",
        start=_BR_START,
        solution=_BR,
        visible=[(_BLUE, _RED, 0.6), (_BLUE, _RED, 0.8)],
        hidden=[(_BLUE, _RED, 0.5), (_BLUE, _RED, 0.625), (_BLUE, _RED, 0.25), (_BLUE, _RED, 0),
                (_named({"a": 0.5, "b": 0.9}), _named({"a": 0.9, "b": 0.4}), 0.5), (_named({}), _named({}), 0.6)],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=bridged_picture,
        mistakes=[
            Mistake("max", wrong=_BR_MAX,
                    en="`{call}` gives {got}, and it should give {want}: with `max`, one side is enough, so a note "
                       "that only Blue finds helpful is shown too. Which of the two shares has to reach `level`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `max` is één kant genoeg, en zo verschijnt "
                       "ook een note met alleen steun van Blue. Welk van de twee aandelen moet `level` halen?"),
            Mistake("mean", wrong=_BR_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: with the mean of the two shares, a side "
                       "that loves a note makes up for a side that rejects it. Which of the two shares has to reach "
                       "`level`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met het gemiddelde van de twee aandelen maakt "
                       "veel steun aan de ene kant een afwijzing aan de overkant goed. Welk van de twee aandelen moet "
                       "`level` halen?"),
            Mistake("blue", wrong=_BR_BLUE,
                    en="`{call}` gives {got}, and it should give {want}: you look at Blue only, so a note that Red "
                       "rejects is shown too. Where does `red` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kijkt alleen naar Blue, en zo verschijnt "
                       "ook een note met een afwijzing van Red. Waar komt `red` in beeld?"),
            Mistake("red", wrong=_BR_RED,
                    en="`{call}` gives {got}, and it should give {want}: you look at Red only, so a note that Blue "
                       "rejects is shown too. Where does `blue` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kijkt alleen naar Red, en zo verschijnt "
                       "ook een note met een afwijzing van Blue. Waar komt `blue` in beeld?"),
            Mistake("low", wrong=_BR_LOW,
                    en="`{call}` gives {got}, and it should give {want}: `<= level` keeps the notes that at least "
                       "one side rejects. Which way does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `<= level` houdt de notes over met minstens "
                       "één kant onder de grens. Welke kant op gaat de vergelijking?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition: the lower of the two shares is at least `level`.",
                      "nl": "Vervang de `...` door de voorwaarde: het kleinste van de twee aandelen is minstens "
                            "`level`."},
            "arguments": _args_text("blue, red, level", {"en": "two dicts and a number",
                                                         "nl": "twee dicts en een getal"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition ask for both "
                            "sides, each with a share of at least `level`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vraagt je voorwaarde om beide kanten, "
                            "elk met een aandeel van minstens `level`?"},
            "almost": {"en": "Right for the cases the check shows first, where no share is exactly the level. But "
                             "`{call}` gives {got}, and it should give {want}. Does a share of exactly `level` "
                             "count?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar is geen aandeel precies "
                             "gelijk aan de grens. Alleen geeft `{call}` {got}, en het moet {want} zijn. Telt een "
                             "aandeel van precies `level` mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which note is shown at a level of 50%, but "
                              "not at 60%?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke note verschijnt bij een grens van "
                              "50%, en niet bij 60%?"},
        },
    ),
    "saved": FunctionBox(
        name="saved",
        function="saved",
        start=_SV_START,
        solution=_SV,
        visible=[(_REPOSTS, 15, 0.46), (_REPOSTS, 7, 0.46)],
        hidden=[(_REPOSTS, 2, 0.46), (_REPOSTS, 0, 0.46), (_REPOSTS, 27, 0.46), (_REPOSTS, 14, 0.49),
                (Named(pd.Series([3, 1, 2]), "pd.Series([3, 1, 2])"), 2, 0.5),
                (Named(pd.Series([], dtype="int64"), "pd.Series([], dtype=\"int64\")"), 5, 0.46)],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=saved_picture,
        mistakes=[
            Mistake("before", wrong=_SV_BEFORE,
                    en="`{call}` gives {got}, and it should give {want}: `times < hour` keeps the reposts from before "
                       "the note, and a note cannot stop those anymore. Which reposts come at or after `hour`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `times < hour` houdt de reposts over van de "
                       "uren voor de note, en zulke reposts houdt een note niet meer tegen. Welke reposts komen vanaf "
                       "`hour`?"),
            Mistake("all", wrong=_SV_ALL,
                    en="`{call}` gives {got}, and it should give {want}: `times >= hour` gives `True` or `False` for "
                       "each repost, so `len` counts all reposts. How do you keep only the reposts where it is "
                       "`True`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `times >= hour` geeft voor elke repost `True` "
                       "of `False`, en zo telt `len` alle reposts. Hoe houd je alleen de reposts met `True` over?"),
            Mistake("parens", error=_type_error("not callable"),
                    en="With `{call}`, your function stops with a `TypeError`: round brackets after `times` call it "
                       "like a function. Which brackets pick rows from a Series?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: ronde haakjes achter `times` roepen de "
                       "Series aan als functie. Welke haakjes kiezen rijen uit een Series?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the reposts at or after `hour`.",
                      "nl": "Vervang de `...` door de reposts vanaf `hour`."},
            "arguments": _args_text("times, hour, drop", {"en": "a Series of hours and two numbers",
                                                          "nl": "een Series met uren en twee getallen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you keep the reposts from `hour` "
                            "on, the ones a note can still stop?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houd je de reposts vanaf `hour` over, de "
                            "reposts die een note nog kan tegenhouden?"},
            "almost": {"en": "Right for the cases the check shows first, where no repost comes in the very hour of "
                             "the note. But `{call}` gives {got}, and it should give {want}. Does a repost in the "
                             "hour of the note count?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar komt geen repost in "
                             "precies het uur van de note. Alleen geeft `{call}` {got}, en het moet {want} zijn. "
                             "Telt een repost in het uur van de note mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many reposts does a note save after about "
                              "15 hours, and how many after one hour?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel reposts voorkomt een note na "
                              "ongeveer 15 uur, en hoeveel na een uur?"},
        },
    ),
}

REQUIRED = ["side_share", "bridged", "saved", "recall"]

CASES = [
    ("side_share", _SS_START, "empty", None),
    ("side_share", "", "empty", None),
    ("side_share", _SS, "correct", None),
    ("side_share", _ss('ratings[side == ratings["side"]]'), "correct", None),
    ("side_share", _ss('ratings[ratings.side == side]'), "correct", None),
    ("side_share", _ss('ratings[ratings["side"] == side]', 'mine.groupby("note")["helpful"].sum() / '
                       'mine.groupby("note")["helpful"].count()'), "correct", None),
    ("side_share", _SS_ALL, "wrong", "all"),
    ("side_share", _SS_OTHER, "wrong", "other"),
    ("side_share", _SS_QUOTES, "wrong", "quotes"),
    ("side_share", _SS_SUM, "wrong", "sum"),
    ("side_share", _ss('ratings[ratings["side"] == side]', 'mine.groupby("note")["helpful"].mean() * 100'),
     "wrong", None),
    ("side_share", _SS_KEY, "error", "key"),
    ("side_share", _SS_ROWS, "error", "rows"),
    ("side_share", _ss('ratings[ratings["side"] == side'), "error", None),
    ("side_share", _SS.replace("def side_share(ratings, side):", "def side_share(ratings):"), "error", "arguments"),
    ("side_share", _SS.replace("    return mine", "    answer = mine"), "wrong", "no-return"),
    ("side_share", _SS.replace("    return mine.groupby(\"note\")[\"helpful\"].mean()\n",
                               "    print(mine.groupby(\"note\")[\"helpful\"].mean())\n"), "wrong", "prints"),
    ("side_share", _SS + "    more = ...\n", "wrong", "dots-left"),
    ("side_share", "x = 1\n", "wrong", "no-function"),
    ("bridged", _BR_START, "empty", None),
    ("bridged", "", "empty", None),
    ("bridged", _BR, "correct", None),
    ("bridged", _br("blue[note] >= level and red[note] >= level"), "correct", None),
    ("bridged", _br("level <= min(red[note], blue[note])"), "correct", None),
    ("bridged", _BR_FIXED, "almost", None),
    ("bridged", _BR_MAX, "wrong", "max"),
    ("bridged", _BR_MEAN, "wrong", "mean"),
    ("bridged", _BR_BLUE, "wrong", "blue"),
    ("bridged", _BR_RED, "wrong", "red"),
    ("bridged", _BR_LOW, "wrong", "low"),
    ("bridged", _br("min(blue[note], red[note]) >= level + 0.1"), "wrong", None),
    ("bridged", _br("min(blue[note], red[note]) >= level)"), "error", None),
    ("bridged", _BR.replace("def bridged(blue, red, level):", "def bridged(blue, red):"), "error", "arguments"),
    ("bridged", _BR.replace("    return shown\n", "    answer = shown\n"), "wrong", "no-return"),
    ("bridged", _BR.replace("    return shown\n", "    print(shown)\n"), "wrong", "prints"),
    ("bridged", _BR + "    more = ...\n", "wrong", "dots-left"),
    ("bridged", "x = 1\n", "wrong", "no-function"),
    ("saved", _SV_START, "empty", None),
    ("saved", "", "empty", None),
    ("saved", _SV, "correct", None),
    ("saved", _sv("times[hour <= times]"), "correct", None),
    ("saved", _sv("[t for t in times if t >= hour]"), "correct", None),
    ("saved", _SV_FIXED, "almost", None),
    ("saved", _SV_BEFORE, "wrong", "before"),
    ("saved", _SV_ALL, "wrong", "all"),
    ("saved", _SV_PARENS, "error", "parens"),
    ("saved", _sv("times[times >= hour - 1]"), "wrong", None),
    ("saved", _sv("times[times >= hour"), "error", None),
    ("saved", _SV.replace("def saved(times, hour, drop):", "def saved(times, hour):"), "error", "arguments"),
    ("saved", _SV.replace("    return len(later) * drop\n", "    answer = len(later) * drop\n"), "wrong",
     "no-return"),
    ("saved", _SV.replace("    return len(later) * drop\n", "    print(len(later) * drop)\n"), "wrong", "prints"),
    ("saved", _SV + "    more = ...\n", "wrong", "dots-left"),
    ("saved", "x = 1\n", "wrong", "no-function"),
]
