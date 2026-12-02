# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-showing-uncertainty: out_of turns a probability into a count out of a group, such as 7 out
of 10, and chance_by counts the dots of a prediction drawn as 20 dots to give the chance that a bus comes by a minute.

Sources, read for this lesson:
- Gigerenzer and Hoffrage, "How to improve Bayesian reasoning without instruction: Frequency formats",
  Psychological Review 102 (4), 1995, 684-704, read in the author's copy (pages.ucsd.edu): "We refer to this
  representation (base rate, hit rate, and false alarm rate expressed as single-event probabilities) as the standard
  probability format."; "Henceforth, when we use the term frequency format, we always refer to frequencies as defined
  by the natural sampling tree in Figure 1."; for the frequency version "we simply replaced 1% with '10 out of
  1,000,' '80%' with '8 out of 10,' and so on."; study 1: "Sixty students, 21 men and 39 women from 10 disciplines
  (predominantly psychology) from the University of Salzburg, Austria, were paid for their participation." and
  "There were 15 problems, including the mammography problem."; "Frequency formats elicited a substantially higher
  proportion of Bayesian algorithms than probability formats: 46% in the standard menu and 50% in the short menu."
  and "Probability formats, in contrast, elicited 16% and 28%, for the standard menu and the short menu,
  respectively." The lesson names the 46% and 16% of the standard menu, and calls the problems medical tests.
- G. Gigerenzer, R. Hertwig, E. van den Broek, B. Fasolo and K. V. Katsikopoulos, "'A 30% Chance of Rain Tomorrow':
  How Does the Public Understand Probabilistic Weather Forecasts?", Risk Analysis 25 (3), 2005, from page 623, DOI
  10.1111/j.1539-6924.2005.00608.x, read on core.ac.uk: "Amsterdam, Athens, Berlin, Milan, and New York"; "The total
  number of participants was 750."; the readings offered: "It will rain tomorrow in 30% of the region.", "It will
  rain tomorrow for 30% of the time." and "It will rain on 30% of the days like tomorrow."; "two-thirds of the
  respondents in New York chose days."; "In none of the European cities, in contrast, did a majority of respondents
  select the days interpretation."; "only one-third to one-fifth of respondents in Amsterdam, Berlin, Milan, and
  Athens did so."; "Misunderstandings can be easily reduced if a statement specifying the intended reference class is
  added."
- M. Kay, T. Kola, J. R. Hullman and S. A. Munson, "When(ish) is My Bus? User-centered Visualizations of Uncertainty
  in Everyday, Mobile Predictive Systems", CHI 2016, San Jose, DOI 10.1145/2858036.2858558, read on vis.mit.edu: "a
  point estimate without uncertainty will often convey a false precision"; "We surveyed 172 users of OneBusAway.";
  "We plot the quantile "draws" using a Wilkinsonian dotplot, yielding what we call a quantile dotplot"; "knowing
  there are 50 dots here, if we are willing to miss our bus 3/50 times, we can count 3 dots from the left"; the
  displays were density, stripeplot-50, dotplot-20 and dotplot-100, with 541 participants; "They are asked what the
  chance is that the bus will arrive 10 minutes or earlier."; "Dotplot-20 has the lowest estimated variance (SD of
  ~11 percentage points), being about 1.15 times more precise than density plots."; "dotplot-100 has similar variance
  to density."; "The dotplots, while ~1.15 times more precise than the density plots and yielding higher confidence,
  were also rated less visually appealing."; "People can better understand probabilistic information when it is
  framed in terms of discrete events."
- Google PAIR, People + AI Guidebook (CC BY-NC-SA 4.0, so quoted only), read on pair.withgoogle.com. The chapter
  Explainability + Trust: "These visualizations categorize confidence values into buckets, such as High / Medium /
  Low and show the category rather than the numerical value."; "This photo might be of New York, Tokyo, or Los
  Angeles."; "A common form of this is a simple percentage."; "Numeric confidence indicators are risky because they
  presume your users have a good baseline understanding of probability."; "If it doesn't make an impact on user
  decision making, consider not showing it."; "A misleadingly high confidence, for example, may cause users to blindly
  accept a result." The chapter Errors + Graceful Failure, which does not define graceful failure as a term: "Explain
  why a certain result couldn't be given and provide alternative paths forward."; "When an AI system fails, often the
  easiest path forward is to let the user take over."; "There's not enough data to predict prices for flights to
  Paris next year. Try checking again in a month".

The forecasts, the bus lines with their 20 dots, the plant app and its numbers are made up by the course; the
numbers of the studies are theirs. The quick checks lean on hai-design-guidelines (guideline 2, initially) and
ml-logistic-regression ("Where the logit is exactly 0, the model is unsure: 0.5."). The learner's text in the
pictures goes through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-showing-uncertainty"
LANGS = ("en", "nl")

# ======== the course's own functions and the made-up data ================================================================

def out_of(p, group):
    """A probability as a count out of a group of cases: p times the group, rounded to the closest whole number."""
    return round(p * group)


def chance_by(dots, minute):
    """The chance that the bus comes at the minute or earlier: the share of the dots of the prediction at the minute
    or before it."""
    count = 0
    for dot in dots:
        if dot <= minute:
            count += 1
    return count / len(dots)


# Four made-up predictions of models, each a probability and the group the course writes it for.
FORECASTS = {
    "rain": (0.3, 10),     # rain tomorrow, out of 10 days like tomorrow
    "bus": (0.68, 10),     # the bus comes within 10 minutes, out of 10 mornings like this one
    "spam": (0.85, 20),    # an email is spam, out of 20 emails like this one
    "plant": (0.29, 100),  # a photo shows a certain plant, out of 100 photos like this one
}

# Three made-up bus lines: a prediction of when the bus comes, drawn as 20 dots (minutes from now), and the minute by
# which the rider wants to know the chance.
LINES = {
    "3": ([8, 9, 9, 9, 10, 10, 10, 10, 10, 11, 11, 11, 11, 11, 12, 12, 12, 13, 13, 14], 10),
    "12": ([3, 4, 5, 6, 6, 7, 7, 8, 8, 8, 9, 10, 11, 12, 13, 14, 15, 17, 19, 22], 8),
    "7": ([11, 12, 12, 13, 13, 13, 14, 14, 14, 14, 15, 15, 15, 16, 16, 17, 18, 19, 20, 23], 15),
}

# The made-up plant app of Exercise 3: its three likeliest plants for a blurry photo.
PLANT_TOP = [0.38, 0.33, 0.29]

# The numbers of the studies.
STUDY = {"students": 60, "problems": 15, "frequency": 46, "probability": 16, "people": 750, "cities": 5,
         "riders": 172, "participants": 541, "dots": 20, "precise": 1.15}

# The worked example: line 12 asked by 12 minutes, counted the other way round.
EXAMPLE_MINUTE = 12


def numbers() -> dict:
    """The numbers the text uses."""
    dots12 = LINES["12"][0]
    return {
        "counts": {key: out_of(p, g) for key, (p, g) in FORECASTS.items()},
        "chances": {key: chance_by(d, m) for key, (d, m) in LINES.items()},
        "strict": {key: sum(1 for x in d if x < m) / len(d) for key, (d, m) in LINES.items()},
        "single": {key: sorted(d)[len(d) // 2] for key, (d, m) in LINES.items()},
        "range": {key: (min(d), max(d)) for key, (d, m) in LINES.items()},
        "later": sum(1 for x in dots12 if x > EXAMPLE_MINUTE),
        "plant": round(sum(PLANT_TOP), 4),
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
        "title": "Showing how sure a model is",
        "caption": "made-up numbers",
        "three": "one chance, three ways",
        "probability": "a probability",
        "percentage": "a percentage",
        "count": "{k} out of {n}",
        "group": "a count out of a group",
        "dots": "one number or 20 dots",
        "one": "one number",
        "twenty": "20 dots",
        "single": "{m} min",
        "range": "from {low} to {high} min",
        "minutes": "min",
        "alt": "Two panels in ink, with made-up numbers. Above, one chance three ways: the probability 0.7, the percentage "
               "70%, and 7 of 10 squares filled, 7 out of 10. Below, one prediction of when a bus comes: as one number, "
               "a single dot at 9 minutes, and as 20 dots stacked by minute, from 3 to 22 minutes, most of them between "
               "5 and 10.",
    },
    "nl": {
        "title": "Laten zien hoe zeker een model is",
        "caption": "verzonnen getallen",
        "three": "één kans, drie vormen",
        "probability": "een kans",
        "percentage": "een percentage",
        "count": "{k} van de {n}",
        "group": "een aantal uit een groep",
        "dots": "één getal of 20 stippen",
        "one": "één getal",
        "twenty": "20 stippen",
        "single": "{m} min",
        "range": "van {low} tot {high} min",
        "minutes": "min",
        "alt": "Twee panelen in inkt, met verzonnen getallen. Boven één kans in drie vormen: de kans 0,7, het percentage "
               "70%, en 7 van de 10 vierkantjes gevuld, 7 van de 10. Onder één voorspelling van wanneer een bus komt: "
               "als één getal, één stip bij 9 minuten, en als 20 stippen gestapeld per minuut, van 3 tot 22 minuten, de "
               "meeste tussen 5 en 10.",
    },
}


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


_X0, _MIN_STEP = 70.0, 10.0   # where minute 0 lies in the dot pictures, and the width of one minute
_DOT_R, _DOT_GAP = 3.6, 8.0   # the radius of a dot, and how far the dots of one minute stack


def _minute_x(m: float) -> float:
    return _X0 + _MIN_STEP * m


def _dot_xy(dots: list, base: float) -> list:
    """Where each dot of a prediction lies, from the earliest minute on, stacked from the bottom up per minute: a
    quantile dotplot."""
    seen_, out = {}, []
    for d in sorted(dots):
        k = seen_.get(d, 0)
        seen_[d] = k + 1
        out.append((_minute_x(d), base - k * _DOT_GAP))
    return out


def _circle(x: float, y: float, fill: str, stroke: str = "none", r: float = _DOT_R) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{fill};stroke:{stroke};stroke-width:1"/>'


def _minute_axis(y: float, lang: str, color: str, color2: str, top: int = 24) -> list:
    """A line of minutes from 0 to top, with a tick every 5 minutes."""
    parts = [_line(_minute_x(0), y, _minute_x(top), y, color, 0.6)]
    for m in range(0, top + 1, 5):
        parts += [_line(_minute_x(m), y, _minute_x(m), y + 3, color, 0.6),
                  _t(_minute_x(m), y + 11, str(m), 6.3, 600, color2, "middle")]
    parts.append(_t(_minute_x(top), y + 11, IDEA_TEXT[lang]["minutes"], 6.3, 600, color2, "middle"))
    return parts


def idea_picture(lang: str) -> str:
    """In ink, with made-up numbers: one chance written three ways, and one prediction of a bus as one number and as
    20 dots."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3, inset, page = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-inset)", "var(--ea-page)"
    parts = [_t(8, 14, w["title"], 8.5, 700, ink), _t(8, 25, w["caption"], 6.5, 600, ink2),
             _t(8, 40, w["three"], 6.5, 700, ink2)]
    # one chance, three ways
    y = 46.0
    for x, width, big, label in ((8, 60, _num(0.7, lang), w["probability"]), (76, 60, "70%", w["percentage"])):
        parts += [_rect(x, y, width, 38, inset, ink, rx=3), _t(x + width / 2, y + 20, big, 13, 700, ink, "middle"),
                  _t(x + width / 2, y + 32, label, 6, 600, ink2, "middle")]
    parts.append(_rect(144, y, 178, 38, inset, ink, rx=3))
    for j in range(10):
        filled = j < 7
        parts.append(_rect(152 + j * 12, y + 8, 9, 9, ink2 if filled else page, "none" if filled else ink, rx=1))
    parts += [_t(152 + 10 * 12 + 4, y + 16, w["count"].format(k=7, n=10), 7, 700, ink),
              _t(152, y + 32, w["group"], 6, 600, ink2)]
    # one number or 20 dots
    parts.append(_t(8, 102, w["dots"], 6.5, 700, ink2))
    dots = LINES["12"][0]
    middle = sorted(dots)[len(dots) // 2]
    parts += [_t(8, 120, w["one"], 6.5, 700, ink2), _circle(_minute_x(middle), 117, ink),
              _t(_minute_x(middle) + 7, 120, w["single"].format(m=middle), 6.5, 700, ink)]
    base = 166.0
    parts.append(_t(8, base + 2.5, w["twenty"], 6.5, 700, ink2))
    parts += [_circle(x, yy, ink2) for x, yy in _dot_xy(dots, base)]
    parts.append(_t(322, 140, w["range"].format(low=min(dots), high=max(dots)), 6.5, 700, ink, "end"))
    parts += _minute_axis(base + 7, lang, ink3, ink2)
    return _svg(base + 24, w["alt"], parts)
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



# ======== the pictures of the learner's own out_of and chance_by =========================================================

YOURS_TEXT = {
    "en": {
        "out_of": {
            "title": "Your out_of() for four made-up predictions",
            "intro": "Four made-up predictions of models, each a probability. Each row has a square for every case of "
                     "its group, such as 10 days like tomorrow: your `out_of` fills that many squares, and the line "
                     "under them reads the chance as a count.",
            "none": "As soon as your `out_of` gives one number for each prediction, the squares fill here.",
            "right": "Right: rain on 3 of 10 days like tomorrow, the bus within 10 minutes on 7 of 10 mornings like "
                     "this one, 17 of 20 such emails spam, and 29 of 100 such photos of the plant. Which of the four "
                     "would you rather read as a percentage, and which as a count?",
            "part": "Your `out_of` gives counts that are not whole, so a square is only partly filled. A count of cases "
                    "is a whole number: which whole number lies closest to p times the group?",
            "off": "Your squares differ from the dashed marks of the course. Does your `out_of` give p times the group, "
                   "rounded to the closest whole number?",
            "odd": "Your `out_of` gives counts below 0 or above the group. How many cases of a group can a count hold?",
            "elsewhere": "For these four predictions, your `out_of` gives the same as the course. The check tries other "
                         "probabilities and groups too: what does the check say there?",
        },
        "chance_by": {
            "title": "Your chance_by() for three made-up bus lines",
            "intro": "For each made-up line, the app's prediction of when the bus comes, drawn as 20 dots stacked by "
                     "minute. The line marks the minute by which the rider wants the bus. Your `chance_by` gives a "
                     "chance: that share of the 20 dots is filled, counted from the left.",
            "none": "As soon as your `chance_by` gives one number for each line, the dots fill here.",
            "right": "Right: an app with one number would show the dot in the middle, 9 minutes for line 12, but the "
                     "bus comes by 8 minutes in only 10 of the 20 dots, 0.5. Line 7 would show 15 minutes and comes by "
                     "15 in 13 of the 20, 0.65. Would you plan your morning by the one number or by the dots?",
            "off": "Your dots differ from the dashed box of the course, which holds every dot at the minute or before "
                   "it. Does your `chance_by` count a dot that lies exactly at the minute?",
            "odd": "Your `chance_by` gives values that cannot be a share of the 20 dots: below 0, above 1, or between "
                   "two dots. What do you count, and what do you divide by?",
            "elsewhere": "For these three lines, your `chance_by` gives the same as the course. The check tries other "
                         "dots and minutes too: what does the check say there?",
        },
        "forecasts": {"rain": "rain tomorrow", "bus": "bus within 10 minutes", "spam": "email is spam",
                      "plant": "photo shows the plant"},
        "groups": {"rain": "{k} of 10 days like tomorrow", "bus": "{k} of 10 mornings like this one",
                   "spam": "{k} of 20 emails like this one", "plant": "{k} of 100 photos like this one"},
        "line": "line {name}",
        "by": "by {m} min",
        "counted": "{v} · {k} of 20 dots",
        "yours": {"out_of": "your out_of()", "chance_by": "your chance_by()"},
        "course": "course",
        "alt_out_of": "your out_of gives: {rows}",
        "alt_chance_by": "your chance_by gives: {rows}",
    },
    "nl": {
        "out_of": {
            "title": "Je out_of() voor vier verzonnen voorspellingen",
            "intro": "Vier verzonnen voorspellingen van modellen, elk een kans. Elke rij heeft een vierkantje voor elk "
                     "geval uit de groep, zoals 10 dagen zoals morgen: je `out_of` vult zoveel vierkantjes, en de regel "
                     "eronder leest de kans als een aantal.",
            "none": "Zodra je `out_of` voor elke voorspelling één getal geeft, vullen de vierkantjes zich hier.",
            "right": "Goed: regen op 3 van de 10 dagen zoals morgen, de bus binnen 10 minuten op 7 van de 10 ochtenden "
                     "zoals deze, 17 van de 20 zulke e-mails spam, en 29 van de 100 zulke foto's van de plant. Welke "
                     "van de vier lees je liever als percentage, en welke als aantal?",
            "part": "Je `out_of` geeft aantallen die niet heel zijn, en een vierkantje is dan slechts voor een deel gevuld. "
                    "Een aantal gevallen is een heel getal: welk heel getal ligt het dichtst bij p keer de groep?",
            "off": "Je vierkantjes wijken af van de gestippelde streepjes van de course. Geeft je `out_of` p keer de "
                   "groep, afgerond op het dichtstbijzijnde hele getal?",
            "odd": "Je `out_of` geeft aantallen onder 0 of boven de groep. Hoeveel gevallen uit een groep kan een "
                   "aantal tellen?",
            "elsewhere": "Voor deze vier voorspellingen geeft je `out_of` hetzelfde als de course. De check probeert ook "
                         "andere kansen en groepen: wat zegt de check daar?",
        },
        "chance_by": {
            "title": "Je chance_by() voor drie verzonnen buslijnen",
            "intro": "Voor elke verzonnen lijn de voorspelling van de app over wanneer de bus komt, getekend als 20 "
                     "stippen, gestapeld per minuut. De streep markeert de minuut waarop de reiziger de bus wil hebben. "
                     "Je `chance_by` geeft een kans: zo'n deel van de 20 stippen is gevuld, van links af geteld.",
            "none": "Zodra je `chance_by` voor elke lijn één getal geeft, vullen de stippen zich hier.",
            "right": "Goed: een app met één getal zou de middelste stip laten zien, 9 minuten voor lijn 12, terwijl de "
                     "bus in slechts 10 van de 20 stippen binnen 8 minuten komt, 0,5. Lijn 7 zou 15 minuten laten zien, "
                     "en komt in 13 van de 20 binnen 15 minuten, 0,65. Plan jij je ochtend op het ene getal of op de "
                     "stippen?",
            "off": "Je stippen wijken af van het gestippelde kader van de course, met elke stip op de minuut of eerder. "
                   "Telt je `chance_by` een stip precies op de minuut ook mee?",
            "odd": "Je `chance_by` geeft waarden die geen deel van de 20 stippen zijn: onder 0, boven 1, of tussen "
                   "twee stippen in. Wat tel je, en waardoor deel je?",
            "elsewhere": "Voor deze drie lijnen geeft je `chance_by` hetzelfde als de course. De check probeert ook "
                         "andere stippen en minuten: wat zegt de check daar?",
        },
        "forecasts": {"rain": "regen morgen", "bus": "bus binnen 10 minuten", "spam": "e-mail is spam",
                      "plant": "foto toont de plant"},
        "groups": {"rain": "{k} van de 10 dagen zoals morgen", "bus": "{k} van de 10 ochtenden zoals deze",
                   "spam": "{k} van de 20 e-mails zoals deze", "plant": "{k} van de 100 foto's zoals deze"},
        "line": "lijn {name}",
        "by": "binnen {m} min",
        "counted": "{v} · {k} van de 20 stippen",
        "yours": {"out_of": "je out_of()", "chance_by": "je chance_by()"},
        "course": "course",
        "alt_out_of": "je out_of geeft: {rows}",
        "alt_chance_by": "je chance_by geeft: {rows}",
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
    found = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found) is not list or not check.same_value(found, want)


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
        found = {}
        for key, args in args_of.items():
            v = fn(*copy.deepcopy(args))
            if not _number(v):
                raise ValueError("not one number")
            found[key] = float(v)
        return found
    return run_


_SQ, _SQ_STEP, _SQ_ROW = 8.5, 11.0, 25   # the squares of the picture of Exercise 1: size, step, and squares per row


def _square_xy(j: int, y: float) -> tuple:
    return 8 + (j % _SQ_ROW) * _SQ_STEP, y + (j // _SQ_ROW) * _SQ_STEP


def out_of_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["out_of"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(_values(fn, FORECASTS))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {key: out_of(*args) for key, args in FORECASTS.items()}
    off = any(_differs(got[key], want[key]) for key in FORECASTS)
    odd = any(v < -1e-9 or v > FORECASTS[key][1] + 1e-9 for key, v in got.items())
    part = any(not _whole(v) for v in got.values())
    pred, loss, ink2, ink3, page = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-page)"
    parts = [_t(322, 10, words_["yours"]["out_of"], 6.3, 700, loss if off else pred, "end")]
    y, rows = 22.0, []
    for key, (p, group) in FORECASTS.items():
        v = got[key]
        bad = _differs(v, want[key])
        tone = loss if bad else pred
        parts.append(_t(8, y, f"{words_['forecasts'][key]}: {_num(p, lang)}", 6.5, 700, ink2))
        top = y + 5
        filled = _clamp(v, 0, group)
        for j in range(group):
            x, yy = _square_xy(j, top)
            parts.append(_rect(x + 0.5, yy + 0.5, _SQ - 1, _SQ - 1, page, ink3, rx=1))
            share_ = _clamp(filled - j, 0, 1)
            if share_ > 1e-9:
                parts.append(_rect(x, yy, _SQ * share_, _SQ, tone, rx=1))
        lines_ = (group - 1) // _SQ_ROW + 1
        if bad and 0 <= want[key] <= group:
            k = want[key]
            j = k - 1 if k > 0 else 0
            x, yy = _square_xy(j, top)
            edge = x + _SQ + 1.2 if k > 0 else x - 1.2
            parts.append(_line(edge, yy - 4, edge, yy + _SQ + 4, "var(--ea-ink)", 1.4, "2 1.5"))
            parts.append(_t(322, top + 7, words_["course"], 6, 600, ink2, "end"))
        count_text = _short(v, lang)
        below = top + lines_ * _SQ_STEP + 7
        parts.append(_t(8, below, words_["groups"][key].format(k=count_text), 6.5, 700, tone))
        rows.append(f"{words_['forecasts'][key]} {count_text}")
        y = below + 15
    alt = words_["alt_out_of"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["part"], _LOSS_UI) if part else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, out_of) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y - 6, alt, parts) + note, alt=w["title"])


def chance_by_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["chance_by"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(_values(fn, LINES))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {key: chance_by(*args) for key, args in LINES.items()}
    off = any(_differs(got[key], want[key]) for key in LINES)
    odd = any(v < -1e-9 or v > 1 + 1e-9 or not _whole(v * len(LINES[key][0])) for key, v in got.items())
    pred, loss, ink2, ink3, page = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-page)"
    parts = [_t(322, 10, words_["yours"]["chance_by"], 6.3, 700, loss if off else pred, "end")]
    y, rows = 22.0, []
    for key, (dots, minute) in LINES.items():
        v = got[key]
        bad = _differs(v, want[key])
        tone = loss if bad else pred
        base = y + 44
        parts.append(_t(8, base + 2.5, words_["line"].format(name=key), 6.5, 700, ink2))
        mark = _minute_x(minute) + _MIN_STEP / 2
        parts += [_line(mark, y + 2, mark, base + 5, ink3, 1.0),
                  _t(mark + 3, y + 5.5, words_["by"].format(m=minute), 6, 700, ink2)]
        k = round(_clamp(v, 0, 1) * len(dots))
        spots = _dot_xy(dots, base)
        for j, (x, yy) in enumerate(spots):
            parts.append(_circle(x, yy, tone) if j < k else _circle(x, yy, page, ink2, _DOT_R - 0.5))
        if bad:
            inside = [(x, yy) for (x, yy), d in zip(spots, sorted(dots)) if d <= minute]
            if inside:
                left = min(x for x, _ in inside) - _DOT_R - 2
                top = min(yy for _, yy in inside) - _DOT_R - 2
                parts.append(_rect(left, top, mark - 1 - left, base + _DOT_R + 2 - top, "none", ink2, "2 1.5", rx=2))
                parts.append(_t(left, top - 2.5, words_["course"], 6, 600, ink2))
        count = _short(v * len(dots), lang)
        parts.append(_t(_X0, base + 14, words_["counted"].format(v=_short(v, lang), k=count), 6.5, 700, tone))
        rows.append(f"{words_['line'].format(name=key)} {_short(v, lang)}")
        y = base + 22
    parts += _minute_axis(y, lang, ink3, ink2)
    alt = words_["alt_chance_by"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, chance_by) else _note(w["right"]))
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


# exercise 1: out_of, a probability as a count out of a group
def _od(fill: str) -> str:
    return f"def out_of(p, group):\n    count = {fill}\n    return count\n"


_O_START = _od("...")
_O = _od("round(p * group)")
_O_PERCENT = _od("round(100 * p)")
_O_REST = _od("round((1 - p) * group)")
_O_ALONE = _od("round(p)")
_O_CUT = _od("int(p * group)")
_O_RAW = _od("p * group")


# exercise 2: chance_by, the share of the dots at the minute or before it
def _cd(fill: str) -> str:
    return (f"def chance_by(dots, minute):\n    count = 0\n    for dot in dots:\n        if {fill}:\n"
            "            count += 1\n    return count / len(dots)\n")


_C_START = _cd("...")
_C = _cd("dot <= minute")
_C_LATER = _cd("dot > minute")
_C_EXACT = _cd("dot == minute")
_C_BEFORE = _cd("dot < minute")
_C_TEN = _cd("dot <= 10")

# In every visible case of out_of, p times the group comes out whole, so that cutting off or leaving the decimals gives
# the same; the hidden cases have products such as 6.8 and 28.999999999999996. In every visible case of chance_by, the
# minute is 10 and no dot lies exactly at it, so that `<` and a fixed 10 give the same; the hidden cases have dots at
# the minute, and other minutes.
_O_VISIBLE = [(0.7, 10), (0.3, 10), (0.85, 20)]
_C_VISIBLE = [([6, 8, 9, 12], 10), ([3, 5, 11, 14, 15], 10), ([12, 13], 10)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "out_of": FunctionBox(
        name="out_of",
        function="out_of",
        start=_O_START,
        solution=_O,
        visible=_O_VISIBLE,
        hidden=[FORECASTS["rain"], FORECASTS["bus"], FORECASTS["spam"], FORECASTS["plant"], (0.04, 20), (1.0, 10),
                (0.0, 10), (0.58, 100), (0.12, 10)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=out_of_picture,
        mistakes=[
            Mistake("percent", wrong=_O_PERCENT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives a percentage, a count "
                       "out of 100 whatever the group. Out of how many cases should the count be?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een percentage, een aantal "
                       "uit 100, wat de groep ook is. Uit hoeveel gevallen moet het aantal komen?"),
            Mistake("rest", wrong=_O_REST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the cases in which "
                       "the prediction does not come true. Which cases does `p` belong to?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de gevallen waarin de "
                       "voorspelling niet uitkomt. Bij welke gevallen hoort `p`?"),
            Mistake("alone", wrong=_O_ALONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function rounds the probability "
                       "itself, so the group plays no part. How many cases of the group does a share `p` hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie rondt de kans zelf af, en de "
                       "groep doet zo niet mee. Hoeveel gevallen uit de groep horen bij een deel `p`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the count out of the group.",
                      "nl": "Vervang de `...` door het aantal uit de groep."},
            "arguments": _args_text("p, group", {"en": "a probability and the size of a group",
                                                 "nl": "een kans en de grootte van een groep"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function take the share "
                            "`p` of the `group`, and round it to a whole number?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neemt je functie het deel `p` van de "
                            "`group`, en rondt je functie dat af op een heel getal?"},
            "almost": {"en": "Right for the cases the check shows first, in which p times the group comes out whole. "
                             "But `{call}` gives `{got}`, and it should give `{want}`. A count of cases is a whole "
                             "number: which whole number lies closest?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin p keer de groep een heel "
                             "getal geeft. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Een aantal gevallen "
                             "is een heel getal: welk heel getal ligt het dichtst bij?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which of the four counts would you put in an "
                              "app, and which would you leave as a percentage?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke van de vier aantallen zou jij in een "
                              "app zetten, en welke zou je als percentage laten?"},
        },
    ),
    "chance_by": FunctionBox(
        name="chance_by",
        function="chance_by",
        start=_C_START,
        solution=_C,
        visible=_C_VISIBLE,
        hidden=[LINES["3"], LINES["12"], LINES["7"], ([10, 10, 11], 10), ([5, 9], 9), ([7], 6), ([4, 6, 8, 10], 6)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=chance_by_picture,
        mistakes=[
            Mistake("later", wrong=_C_LATER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the dots after the "
                       "minute, the chance that the bus comes later. Which dots belong to the bus coming by the "
                       "minute?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de stippen na de minuut, de "
                       "kans dat de bus later komt. Welke stippen horen bij een bus die er uiterlijk op de minuut is?"),
            Mistake("exact", wrong=_C_EXACT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts only the dots that "
                       "lie exactly at the minute. A bus that comes earlier is there by the minute too: which dots "
                       "should count?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt alleen de stippen die precies "
                       "op de minuut liggen. Ook een bus die eerder komt is er op de minuut: welke stippen moeten "
                       "meetellen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that a dot lies at the minute or before it.",
                      "nl": "Vervang de `...` door de test dat een stip op de minuut ligt, of eerder."},
            "arguments": _args_text("dots, minute", {"en": "a list of dots and a minute",
                                                     "nl": "een lijst met stippen en een minuut"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function count each `dot` "
                            "at the `minute` or earlier?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je functie elke `dot` op de "
                            "`minute` of eerder?"},
            "almost": {"en": "Right for the cases the check shows first, in which the minute is 10 and no dot lies "
                             "exactly at it. But `{call}` gives `{got}`, and it should give `{want}`. A bus at the "
                             "minute itself is there by the minute: does your test count that dot, for any minute?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de minuut 10 is en geen "
                             "stip er precies op ligt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Een bus "
                             "op de minuut zelf is er op tijd: telt je test deze stip mee, bij elke minuut?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: for which line is the one number in the middle "
                              "the most misleading?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke lijn misleidt het ene getal in "
                              "het midden het meest?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["out_of", "chance_by", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("out_of", _O_START, "empty", None),
    ("out_of", "", "empty", None),
    ("out_of", _O, "correct", None),
    ("out_of", _od("round(group * p)"), "correct", None),
    ("out_of", _od("int(p * group + 0.5)"), "correct", None),
    ("out_of", _od("round(p * group, 0)"), "correct", None),
    ("out_of", _O_PERCENT, "wrong", "percent"),
    ("out_of", _od("round(p * 100)"), "wrong", "percent"),
    ("out_of", _O_REST, "wrong", "rest"),
    ("out_of", _od("round(group - p * group)"), "wrong", "rest"),
    ("out_of", _O_ALONE, "wrong", "alone"),
    ("out_of", _od("round(p + 0)"), "wrong", "alone"),
    ("out_of", _O_CUT, "almost", None),
    ("out_of", _O_RAW, "almost", None),
    ("out_of", _od("round(p * group) + 1"), "wrong", None),
    ("out_of", _od("round(p * group))"), "error", None),
    ("out_of", _O.replace("def out_of(p, group):", "def out_of(p):"), "error", "arguments"),
    ("out_of", _O.replace("    return count\n", "    if count == -1:\n        return count\n"), "wrong", "unreached"),
    ("out_of", _O.replace("    return count", "    answer = count"), "wrong", "no-return"),
    ("out_of", _O.replace("    return count", "    print(count)"), "wrong", "prints"),
    ("out_of", _O.replace("    return count", "    more = ...\n    return count"), "wrong", "dots-left"),
    ("out_of", "x = 1\n", "wrong", "no-function"),
    ("chance_by", _C_START, "empty", None),
    ("chance_by", "", "empty", None),
    ("chance_by", _C, "correct", None),
    ("chance_by", _cd("minute >= dot"), "correct", None),
    ("chance_by", _cd("not dot > minute"), "correct", None),
    ("chance_by", _cd("dot < minute or dot == minute"), "correct", None),
    ("chance_by", _C_LATER, "wrong", "later"),
    ("chance_by", _cd("minute < dot"), "wrong", "later"),
    ("chance_by", _C_EXACT, "wrong", "exact"),
    ("chance_by", _cd("minute == dot"), "wrong", "exact"),
    ("chance_by", _C_BEFORE, "almost", None),
    ("chance_by", _C_TEN, "almost", None),
    ("chance_by", _cd("dot >= minute"), "wrong", None),
    ("chance_by", _cd("dot <= minute)"), "error", None),
    ("chance_by", _C.replace("def chance_by(dots, minute):", "def chance_by(dots):"), "error", "arguments"),
    ("chance_by", _C.replace("    return count", "    if count == -1:\n        return count"), "wrong", "unreached"),
    ("chance_by", _C.replace("    return count / len(dots)", "    share = count / len(dots)"), "wrong", "no-return"),
    ("chance_by", _C.replace("    return count / len(dots)", "    print(count / len(dots))"), "wrong", "prints"),
    ("chance_by", _C.replace("    return count", "    more = ...\n    return count"), "wrong", "dots-left"),
    ("chance_by", "x = 1\n", "wrong", "no-function"),
]
