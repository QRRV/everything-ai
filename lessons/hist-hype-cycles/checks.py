# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-hype-cycles: twice, AI went through the same pattern of big promises, money pouring in,
results that lag behind and then a winter; the hype cycle of Gartner draws such a pattern, and the dot-com bubble shows
one in a market. The learner measures the pattern in a real yearly series: how often books in English printed the
phrase "artificial intelligence", from 1950 to 2019. drops gives, for each year, how far the series lies below the
highest value so far, as a share of that value; bottom gives the first year of the lowest value from a given year on.
And a choice about what a pattern from the past can tell about today.

The series come from the Google Books Ngram Viewer (https://books.google.com/ngrams): English 2019 corpus, upper and
lower case together, smoothing 3 (each year the average of seven years, fewer near the ends), as occurrences per
billion bigrams, read on 29 November 2026. Google: "Ngram Viewer graphs and data may be freely used for any purpose",
with acknowledgement of the Google Books Ngram Viewer as the source and a link. The second series is "machine
learning", read on the same page with the same settings. The NASDAQ Composite closed at a record 5,048.62 on 10 March
2000 and at about 1,114 on 9 October 2002 (Kiplinger, 2015). Every value a learner's code gives back is shown through
html.escape."""
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-hype-cycles"
LANGS = ("en", "nl")

# ======== the series ======================================================================================================

FIRST_YEAR = 1950
_AI = (5, 7, 7, 10, 11, 16, 23, 50, 62, 123, 157, 189, 229, 263, 286, 325, 317, 332, 370, 399, 444, 472, 525, 564, 665,
       725, 809, 883, 985, 1126, 1385, 1733, 2298, 2962, 3691, 4430, 5086, 5608, 5911, 5921, 5710, 5420, 5069, 4635,
       4226, 3872, 3576, 3388, 3199, 3037, 3066, 3046, 3051, 3043, 2974, 2923, 2850, 2679, 2576, 2556, 2523, 2526, 2436,
       2436, 2482, 2690, 3100, 3184, 3322, 3681)
_ML = (1, 2, 2, 2, 2, 4, 8, 15, 20, 29, 34, 40, 45, 46, 48, 50, 45, 46, 46, 43, 42, 36, 32, 29, 28, 25, 23, 24, 24, 25,
       38, 42, 58, 92, 130, 177, 241, 320, 403, 486, 549, 612, 663, 685, 697, 719, 725, 749, 778, 801, 927, 1010, 1135,
       1235, 1310, 1369, 1451, 1443, 1516, 1495, 1513, 1546, 1621, 1801, 2056, 2530, 3474, 3791, 4223, 4812)
# What the lesson's cells see. The pictures use their own copies, so a cell that changes these lists changes nothing.
YEARS = list(range(FIRST_YEAR, FIRST_YEAR + len(_AI)))
PER_BILLION = list(_AI)
ML_PER_BILLION = list(_ML)
NASDAQ_TOP = 5048.62   # 10 March 2000
NASDAQ_LOW = 1114      # 9 October 2002, about
EVENTS = [(1973, "lighthill"), (1987, "lisp")]   # the Lighthill report; the market for Lisp machines collapses


def drops(values: list) -> list:
    result = []
    highest = values[0]
    for v in values:
        if v > highest:
            highest = v
        result.append((highest - v) / highest)
    return result


def bottom(values: list, start: int) -> int:
    best = start
    for i in range(start, len(values)):
        if values[i] < values[best]:
            best = i
    return best


def top(values: list) -> int:
    """The index of the highest value; the first one when two are equally high."""
    best = 0
    for i in range(len(values)):
        if values[i] > values[best]:
            best = i
    return best


def numbers() -> dict:
    """The numbers the lesson names."""
    ai = list(_AI)
    peak = top(ai)
    low = bottom(ai, peak)
    passes = min(k for k in range(peak, len(ai)) if _ML[k] > _AI[k])
    return {"peak_year": YEARS[peak], "peak": ai[peak], "low_year": YEARS[low], "low": ai[low],
            "fall": round(100 * drops(ai)[low]), "fall_2019": round(100 * drops(ai)[-1]), "last": ai[-1],
            "years_falling": low - peak, "nasdaq_fall": round(100 * (NASDAQ_TOP - NASDAQ_LOW) / NASDAQ_TOP),
            "seventies": (ai[1970 - FIRST_YEAR], ai[1979 - FIRST_YEAR]), "ml_at_low": _ML[low], "ml_last": _ML[-1],
            "ml_passes": YEARS[passes]}


# ======== pictures ======================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size}px;'
            f'font-weight:{weight};fill:{fill}">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _dot(x: float, y: float, fill: str = "var(--ea-data)", r: float = 3.6) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="fill:{fill}"/>'


def _path(points: list, stroke: str, width: float = 1.6, dash: str = "") -> str:
    d = " ".join(f"{'M' if k == 0 else 'L'}{x:.1f},{y:.1f}" for k, (x, y) in enumerate(points))
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return f'<path d="{d}" style="fill:none;stroke:{stroke};stroke-width:{width}{dashed}"/>'


def _num(v: float, lang: str) -> str:
    """A whole number with a thousands mark: 5,921 in English, 5.921 in Dutch."""
    text_ = f"{round(v):,}"
    return text_ if lang == "en" else text_.replace(",", ".")


IDEA_TEXT = {
    "en": {"y": "expectations", "x": "time",
           "phases": ["Innovation Trigger", "Peak of Inflated Expectations", "Trough of Disillusionment: for AI, a winter",
                      "Slope of Enlightenment", "Plateau of Productivity"],
           "alt": "A curve of expectations over time. It rises fast to a peak, falls into a deep trough, then climbs "
                  "slowly to a plateau below the peak. Five numbered points mark the five phases of the hype cycle."},
    "nl": {"y": "verwachtingen", "x": "tijd",
           "phases": ["de aanleiding", "de top van opgeblazen verwachtingen", "het dal van de teleurstelling: voor AI een winter",
                      "de helling van het inzicht", "het plateau van de productiviteit"],
           "alt": "Een kromme van verwachtingen in de tijd. De kromme stijgt snel tot een top en valt dan in een "
                  "diep dal; daarna klimt de kromme langzaam naar een plateau onder de top. Vijf genummerde punten tonen de vijf fasen."},
}
# The five numbered points on the curve of the idea picture: (x, y) of the point, then where its number goes.
_PHASE_AT = [(30, 160, 30, 150), (92, 46, 92, 36), (160, 142, 160, 160), (228, 118, 220, 110), (318, 100, 318, 90)]


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    x0, y0, y1 = 22, 24, 170
    parts = [_t(0, 14, w["y"], 11, 600, "var(--ea-ink-2)"),
             _line(x0, y0, x0, y1, "var(--ea-axis)", 1), _line(x0, y1, 322, y1, "var(--ea-axis)", 1),
             _t(322, y1 + 15, w["x"] + " →", 11, 600, "var(--ea-ink-2)", "end")]
    curve = "M30,160 C58,158 70,46 92,46 C114,46 128,142 160,142 C196,142 222,104 322,100"
    parts.append(f'<path d="{curve}" style="fill:none;stroke:var(--ea-data);stroke-width:2"/>')
    for k, (x, y, nx, ny) in enumerate(_PHASE_AT):
        parts.append(_dot(x, y, "var(--ea-data)", 3.2))
        parts.append(_t(nx, ny, str(k + 1), 11, 700, "var(--ea-ink)", "middle"))
    for k, phase in enumerate(w["phases"]):
        y = y1 + 34 + k * 16
        parts.append(_t(0, y, str(k + 1), 11, 700, "var(--ea-ink)"))
        parts.append(_t(14, y, phase, 11, 400, "var(--ea-ink)"))
    return _svg(y1 + 34 + 4 * 16 + 8, w["alt"], parts)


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


def _is_number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _my_drops(fn) -> list | None:
    """What fn gives for the series, as floats; None when it stops, or gives anything but one number per year."""
    got = _call(lambda: fn(list(_AI)))
    if got is _STOPPED or not isinstance(got, (list, tuple)) or len(got) != len(_AI):
        return None
    if not all(_is_number(v) for v in got):
        return None
    return [float(v) for v in got]


def _my_bottom(fn, start: int) -> int | None:
    """What fn gives for the series from start on; None when it stops, or gives anything but an index of the series."""
    got = _call(lambda: fn(list(_AI), start))
    if got is _STOPPED or isinstance(got, bool) or not isinstance(got, int) or not 0 <= got < len(_AI):
        return None
    return got


# The plot area of both pictures: the years from left to right.
_X0, _X1 = 40, 318


def _x(year: float) -> float:
    return _X0 + (year - FIRST_YEAR) * (_X1 - _X0) / (len(_AI) - 1)


def _years_axis(y: float) -> list:
    return [_t(_x(year), y, str(year), 10.5, 400, "var(--ea-ink-2)", "middle") for year in (1950, 1970, 1990, 2010)]


def _series_panel(top_y: float, bottom_y: float) -> tuple:
    """Grid lines for 0 to 6,000 per billion between top_y and bottom_y, and the function that places a value."""
    def y_of(v: float) -> float:
        return bottom_y - v * (bottom_y - top_y) / 6000

    parts = []
    for v in range(0, 6001, 2000):
        parts.append(_line(_X0, y_of(v), _X1, y_of(v), "var(--ea-line)", 0.6))
        parts.append(_t(_X0 - 5, y_of(v) + 4, f"{v // 1000}k" if v else "0", 10.5, 400, "var(--ea-ink-2)", "end"))
    return parts, y_of


def _steps(lo: float, hi: float) -> list:
    """Round shares for the grid lines between lo and hi, at most five."""
    span = hi - lo
    step = 0.1
    for candidate in (0.1, 0.2, 0.25, 0.5, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000):
        step = candidate
        if span / candidate <= 4:
            break
    first = math.ceil(lo / step - 1e-9)
    return [k * step for k in range(first, math.floor(hi / step + 1e-9) + 1)]


def _share(v: float, lang: str) -> str:
    text_ = f"{round(100 * v):,}%"
    return text_ if lang == "en" else text_.replace(",", ".")


def _plain(v: float, lang: str) -> str:
    """A value that is not a share, such as a fall of 3,485 per billion: 3.5k, or 3,5k in Dutch."""
    if abs(v) < 1000:
        text_ = f"{v:g}"
    else:
        text_ = f"{v / 1000:.3g}k"
    return text_ if lang == "en" else text_.replace(".", ",")


YOURS_TEXT = {
    "en": {
        "drops": {"title": "Your drops on the real series",
                  "intro": "Top: how often books in English printed the phrase `artificial intelligence`, per billion two-word phrases, from 1950 to 2019. Bottom: what your `drops` gives for each year, drawn downward: how far that year lies below the highest year before it.",
                  "per_billion": "per billion", "below": "below the highest so far",
                  "lighthill": "1973", "lisp": "1987",
                  "none": "Your `drops` does not give back one number for each of the 70 years yet: the picture appears when it does.",
                  "right": "Your drops are the same as the course's. The deepest fall is {fall} in {year}: {years} years after the peak of {peak_year}. The first winter barely shows: in the 1970s, after the Lighthill report of 1973, books printed the phrase more and more. The fall after 1989 is deep and long; the market for Lisp machines had collapsed in 1987.",
                  "off": "Your drops are not the course's: in {year}, yours gives {mine}, and the course's gives {course}.",
                  "alt": "Two charts over the years 1950 to 2019. Top, the series rises slowly, climbs steeply in the early 1980s to a peak in 1989, falls until 2012 and rises again. Bottom, the learner's drops below the highest value so far."},
        "bottom": {"title": "From the peak to the bottom",
                   "intro": "The course finds the peak, {peak_year}, and calls your `bottom` from there. The solid line is `artificial intelligence`, the dashed line `machine learning`, both per billion two-word phrases in books.",
                   "ai": "artificial intelligence", "ml": "machine learning",
                   "none": "Your `bottom` does not give back a year of the series yet, as an index from 0 to 69: the picture appears when it does.",
                   "right": "From {peak_year}, the phrase fell for {years} years, to {low} per billion in {low_year}: {fall} below the peak. In the same years, books printed `machine learning` more and more often, and from {ml_passes} on more often than `artificial intelligence`. A winter in the books is not a winter in the work: some of the work went on under another name.",
                   "off": "Your `bottom` gives {year}, with {value} per billion. The lowest value after {peak_year} is {low} per billion, first reached in {low_year}.",
                   "alt": "A chart of two phrases in books, 1950 to 2019. Artificial intelligence peaks in 1989 and falls to a low point; machine learning rises slowly and climbs steeply after 2012. Dots mark the peak and the year the learner's function found."},
    },
    "nl": {
        "drops": {"title": "Je dalingen op de echte reeks",
                  "intro": "Boven: hoe vaak Engelse boeken de woorden `artificial intelligence` drukten, per miljard paren van twee woorden, van 1950 tot 2019. Onder: wat je `drops` voor elk jaar teruggeeft, naar beneden getekend: hoe ver dat jaar onder het hoogste jaar tot dan toe ligt.",
                  "per_billion": "per miljard", "below": "onder het hoogste tot dan toe",
                  "lighthill": "1973", "lisp": "1987",
                  "none": "Je `drops` geeft nog niet voor elk van de 70 jaren één getal terug: de afbeelding verschijnt zodra dat zo is.",
                  "right": "Je dalingen zijn gelijk aan de dalingen van de course. De diepste val is {fall} in {year}: {years} jaar na de top van {peak_year}. De eerste winter zie je bijna niet: in de jaren zeventig, na het rapport van Lighthill uit 1973, drukten boeken de woorden steeds vaker. De val na 1989 is diep en lang; de markt voor Lisp-machines was in 1987 al ingestort.",
                  "off": "Je dalingen verschillen van de dalingen van de course: in {year} geeft je functie {mine}, en de functie van de course {course}.",
                  "alt": "Twee grafieken over de jaren 1950 tot 2019. Boven stijgt de reeks langzaam, klimt begin jaren tachtig steil naar de top in 1989, daalt tot 2012 en stijgt weer. Onder de dalingen van de leerling, onder het hoogste getal tot dan toe."},
        "bottom": {"title": "Van de top naar het dal",
                   "intro": "De course zoekt de top, {peak_year}, en roept vanaf daar je `bottom` aan. De doorgetrokken lijn is `artificial intelligence`, de gestippelde lijn `machine learning`, allebei per miljard paren van twee woorden in boeken.",
                   "ai": "artificial intelligence", "ml": "machine learning",
                   "none": "Je `bottom` geeft nog geen jaar van de reeks terug, als index van 0 tot 69: de afbeelding verschijnt zodra dat zo is.",
                   "right": "Vanaf {peak_year} daalden de woorden {years} jaar lang, tot {low} per miljard in {low_year}: {fall} onder de top. In dezelfde jaren drukten boeken `machine learning` steeds vaker, en vanaf {ml_passes} vaker dan `artificial intelligence`. Een winter in de boeken is geen winter in het werk: een deel van het werk ging door onder een andere naam.",
                   "off": "Je `bottom` geeft {year}, met {value} per miljard. Het laagste getal na {peak_year} is {low} per miljard, voor het eerst in {low_year}.",
                   "alt": "Een grafiek van twee reeksen in boeken, 1950 tot 2019. De eerste reeks bereikt in 1989 de top en daalt tot een dal; de tweede stijgt langzaam en klimt na 2012 steil. Stippen tonen de top en het jaar dat de functie van de leerling vond."},
    },
}


def drops_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["drops"]
    fn = _fn(seen)
    mine = _my_drops(fn) if fn is not None else None
    if mine is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    ai = list(_AI)
    parts = [_t(0, 12, w["per_billion"], 10.5, 600, "var(--ea-ink-2)")]
    grid, y_of = _series_panel(24, 116)
    parts += grid
    # the lower panel: 0 at its top, the learner's drops going down
    d_top, d_bottom = 150, 232
    lo, hi = min(0.0, min(mine)), max(0.6, max(mine))
    shares = lo >= -1.5 and hi <= 1.5   # otherwise the values are not shares, and the grid shows them as they are

    def shown(v: float) -> str:
        return _share(v, lang) if shares else _plain(v, lang)

    def d_of(v: float) -> float:
        return d_top + (v - lo) * (d_bottom - d_top) / (hi - lo)

    parts.append(_t(0, d_top - 12, w["below"], 10.5, 600, "var(--ea-ink-2)"))
    for v in _steps(lo, hi):
        parts.append(_line(_X0, d_of(v), _X1, d_of(v), "var(--ea-line)", 0.6))
        parts.append(_t(_X0 - 5, d_of(v) + 4, shown(v), 10.5, 400, "var(--ea-ink-2)", "end"))
    for year, key in EVENTS:
        parts.append(_line(_x(year), 20, _x(year), d_bottom, "var(--ea-ink-3)", 1, "3 3"))
        parts.append(_t(_x(year) + 3, 20, w[key], 10, 600, "var(--ea-ink-3)"))
    parts.append(_path([(_x(YEARS[k]), y_of(v)) for k, v in enumerate(ai)], "var(--ea-data)", 1.8))
    area = [(_x(YEARS[0]), d_of(0))] + [(_x(YEARS[k]), d_of(v)) for k, v in enumerate(mine)] + [(_x(YEARS[-1]), d_of(0))]
    d = " ".join(f"{'M' if k == 0 else 'L'}{x:.1f},{y:.1f}" for k, (x, y) in enumerate(area)) + " Z"
    parts.append(f'<path d="{d}" style="fill:var(--ea-data-wash);stroke:var(--ea-data);stroke-width:1.2"/>')
    deepest = max(range(len(mine)), key=lambda k: (mine[k], -k))
    if mine[deepest] > 0:   # the deepest fall of the learner's drops, with its year
        parts.append(_dot(_x(YEARS[deepest]), d_of(mine[deepest])))
        label = f"{shown(mine[deepest])} · {YEARS[deepest]}"
        anchor = "end" if YEARS[deepest] > 1990 else "start"
        shift = -6 if anchor == "end" else 6
        parts.append(_t(_x(YEARS[deepest]) + shift, min(d_of(mine[deepest]) + 4, d_bottom - 4), label, 10.5, 600,
                        "var(--ea-ink)", anchor))
    parts += _years_axis(d_bottom + 20)
    svg = _svg(d_bottom + 26, w["alt"], parts)
    course = drops(ai)
    wrong = [k for k in range(len(course)) if not check.same_value(mine[k], course[k])]
    if not wrong:
        peak = top(ai)
        said = _note(w["right"].format(fall=_share(course[deepest], lang), year=YEARS[deepest],
                                       years=deepest - peak, peak_year=YEARS[peak]))
    else:
        k = wrong[0]
        said = _note(w["off"].format(year=YEARS[k], mine=shown(mine[k]), course=_share(course[k], lang)),
                     _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def bottom_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["bottom"]
    ai = list(_AI)
    peak = top(ai)
    intro = w["intro"].format(peak_year=YEARS[peak])
    fn = _fn(seen)
    mine = _my_bottom(fn, peak) if fn is not None else None
    if mine is None:
        return yours.figure(w["title"], _note(intro) + _note(w["none"], _LOSS_UI), alt=w["title"])
    parts = [_t(0, 12, YOURS_TEXT[lang]["drops"]["per_billion"], 10.5, 600, "var(--ea-ink-2)")]
    grid, y_of = _series_panel(24, 170)
    parts += grid
    parts.append(_path([(_x(YEARS[k]), y_of(v)) for k, v in enumerate(_ML)], "var(--ea-ink-3)", 1.4, "4 3"))
    parts.append(_path([(_x(YEARS[k]), y_of(v)) for k, v in enumerate(ai)], "var(--ea-data)", 1.8))
    parts.append(_t(_x(1952), y_of(2300), w["ai"], 10.5, 600, "var(--ea-data-text)"))
    parts.append(_t(_x(1996), y_of(250), w["ml"], 10.5, 600, "var(--ea-ink-3)"))
    parts.append(_dot(_x(YEARS[peak]), y_of(ai[peak])))
    parts.append(_t(_x(YEARS[peak]) + 7, y_of(ai[peak]) + 4, f"{YEARS[peak]}: {_num(ai[peak], lang)}", 10.5, 600))
    x_low, y_low = _x(YEARS[mine]), y_of(ai[mine])
    parts.append(_dot(x_low, y_low, "var(--ea-ink)", 4))
    if mine != peak:   # the peak has its label already
        anchor = "end" if YEARS[mine] > 1990 else "start"
        parts.append(_t(x_low + (-7 if anchor == "end" else 7), min(y_low + 16, 166),
                        f"{YEARS[mine]}: {_num(ai[mine], lang)}", 10.5, 600, "var(--ea-ink)", anchor))
    parts += _years_axis(190)
    svg = _svg(196, w["alt"], parts)
    low = bottom(ai, peak)
    if mine == low:
        said = _note(w["right"].format(peak_year=YEARS[peak], years=low - peak, low=_num(ai[low], lang),
                                       low_year=YEARS[low], fall=_share(drops(ai)[low], lang),
                                       ml_passes=numbers()["ml_passes"]))
    else:
        said = _note(w["off"].format(year=YEARS[mine], value=_num(ai[mine], lang), peak_year=YEARS[peak],
                                     low=_num(ai[low], lang), low_year=YEARS[low]), _LOSS_UI)
    return yours.figure(w["title"], _note(intro) + svg + said, alt=w["title"])


# ======== the exercises ===================================================================================================

def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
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

# exercise 1: drops
_D_HEAD = ("def drops(values):\n"
           "    result = []\n"
           "    highest = values[0]\n"
           "    for v in values:\n"
           "        if v > highest:\n"
           "            highest = v\n")
_D_END = "    return result\n"


def _d(fill: str) -> str:
    return _D_HEAD + f"        result.append({fill})\n" + _D_END


_D_START = _d("...")
_D = _d("(highest - v) / highest")
_D_FLIP = _d("(v - highest) / highest")
_D_UNITS = _d("highest - v")
_D_NOW = _d("(highest - v) / v")
_D_ORDER = _d("highest - v / highest")

# exercise 2: bottom
_B_HEAD = ("def bottom(values, start):\n"
           "    best = start\n"
           "    for i in range(start, len(values)):\n")
_B_END = ("            best = i\n"
          "    return best\n")


def _b(fill: str) -> str:
    return _B_HEAD + f"        if {fill}:\n" + _B_END


_B_START = _b("...")
_B = _b("values[i] < values[best]")
_B_HIGH = _b("values[i] > values[best]")
_B_LAST = _b("values[i] <= values[best]")
_B_START_VALUE = _b("values[i] < values[start]")

EXERCISES = {
    "drops": FunctionBox(
        name="drops",
        function="drops",
        start=_D_START,
        solution=_D,
        visible=[([2, 4, 2, 1, 5],)],
        hidden=[([10, 8, 9, 6, 12, 3],), ([3, 2, 1],), ([1, 2, 3],), ([5],), ([5921, 3681],), ([6, 3, 6, 2],)],
        first=[_DOTS],
        picture=drops_picture,
        mistakes=[
            Mistake("flipped", wrong=_D_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: you take `v - highest`, which is below zero whenever `v` lies below the highest value. Which of the two should come first, so that a fall gives a number above zero?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt `v - highest`, en dat is onder nul zodra `v` onder het hoogste getal ligt. Welke van de twee moet voorop, zodat een val een getal boven nul geeft?"),
            Mistake("units", wrong=_D_UNITS,
                    en="`{call}` gives {got}, and it should give {want}: you give the fall in the units of the list, not as a share. A fall of 2 from 4 is half of it, and a fall of 2 from 100 is very little. What do you divide by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft de val in de eenheden van de lijst, niet als deel. Een val van 2 vanaf 4 is de helft, en een val van 2 vanaf 100 is heel weinig. Waardoor deel je?"),
            Mistake("by-now", wrong=_D_NOW,
                    en="`{call}` gives {got}, and it should give {want}: you divide by `v`, the value of this year, so a deep fall can give more than 1. A fall all the way to 0 should give 1: what do you divide by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt door `v`, het getal van dit jaar, dus kan een diepe val meer dan 1 geven. Een val helemaal tot 0 moet 1 geven: waardoor deel je?"),
            Mistake("order", wrong=_D_ORDER,
                    en="`{call}` gives {got}, and it should give {want}: Python divides before it subtracts, so you take `v / highest` away from `highest`. How do you make Python subtract first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: Python deelt eerst en trekt pas daarna af, dus haal je `v / highest` van `highest` af. Hoe laat je Python eerst aftrekken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with how far `v` lies below `highest`, as a share of `highest`.",
                      "nl": "Vervang de `...` door hoe ver `v` onder `highest` ligt, als deel van `highest`."},
            "arguments": {"en": "The check calls `{call}`, with one list, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(values)`?",
                          "nl": "De check roept `{call}` aan, met één lijst, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(values)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each number say how far `v` lies below `highest`, as a share of `highest`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Zegt elk getal hoe ver `v` onder `highest` ligt, als deel van `highest`?"},
            "almost": {"en": "Right for the list of the lesson. But `{call}` gives {got}, and it should give {want}. Does your function use only `v` and `highest`, so that it works for every list?",
                       "nl": "Goed voor de lijst van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie alleen `v` en `highest`, zodat de functie werkt voor elke lijst?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return result`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return result`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how deep does the fall after 1989 go, and does the first winter, in the 1970s, show up at all?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe diep gaat de val na 1989, en zie je de eerste winter, in de jaren zeventig, eigenlijk wel?"},
        },
    ),
    "bottom": FunctionBox(
        name="bottom",
        function="bottom",
        start=_B_START,
        solution=_B,
        visible=[([5, 9, 4, 2, 2, 6], 1)],
        hidden=[([3, 1, 4, 1, 5], 0), ([7, 6, 5], 0), ([1, 2, 3], 1), ([8], 0), ([4, 2, 6, 1, 7, 1], 3),
                ([10, 3, 8, 2], 2)],
        first=[_DOTS],
        picture=bottom_picture,
        mistakes=[
            Mistake("highest", wrong=_B_HIGH,
                    en="`{call}` gives {got}, and it should give {want}: your test moves `best` to every higher value, so you find the highest point, not the lowest. Which way should the comparison point?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test zet `best` op elk hoger getal, dus vind je het hoogste punt, niet het laagste. Welke kant moet de vergelijking op?"),
            Mistake("last-low", wrong=_B_LAST,
                    en="`{call}` gives {got}, and it should give {want}: when two values are equally low, your test moves `best` to the later one. The lesson wants the first year the series gets that low: which comparison is false when the two values are equal?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: als twee getallen even laag zijn, zet je test `best` op het latere getal. De les wil het eerste jaar waarin de reeks zo laag komt: welke vergelijking is onwaar als de twee getallen gelijk zijn?"),
            Mistake("from-start", wrong=_B_START_VALUE,
                    en="`{call}` gives {got}, and it should give {want}: you compare with `values[start]`, the value you began at, so `best` ends at the last value below it, not at the lowest. What should `values[i]` be compared with?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt met `values[start]`, het getal waar je begon, dus eindigt `best` bij het laatste getal daaronder, niet bij het laagste. Waarmee moet je `values[i]` vergelijken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that is true when the value at index `i` is lower than the value at index `best`.",
                      "nl": "Vervang de `...` door een test die waar is als het getal bij index `i` lager is dan het getal bij index `best`."},
            "arguments": {"en": "The check calls `{call}`, with a list and an index, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(values, start)`?",
                          "nl": "De check roept `{call}` aan, met een lijst en een index, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(values, start)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your test compare the value at `i` with the lowest value found so far?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je test het getal bij `i` met het laagste getal dat je tot nu toe vond?"},
            "almost": {"en": "Right for the list of the lesson. But `{call}` gives {got}, and it should give {want}. Does your test compare only `values[i]` and `values[best]`, so that it works for every list?",
                       "nl": "Goed voor de lijst van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je test alleen `values[i]` en `values[best]`, zodat de test werkt voor elke lijst?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return best`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return best`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many years did the phrase keep falling after its peak, and which phrase rose in the same years?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel jaar bleven de woorden dalen na de top, en welke woorden stegen in dezelfde jaren?"},
        },
    ),
}

# The lesson is done when these are correct. "pattern" is the choice question at the end.
REQUIRED = ["drops", "bottom", "pattern"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("drops", _D_START, "empty", None),
    ("drops", "", "empty", None),
    ("drops", _D, "correct", None),
    ("drops", _d("1 - v / highest"), "correct", None),
    ("drops", _D_FLIP, "wrong", "flipped"),
    ("drops", _D_UNITS, "wrong", "units"),
    ("drops", _D_NOW, "wrong", "by-now"),
    ("drops", _D_ORDER, "wrong", "order"),
    ("drops", _d("v / highest"), "wrong", None),
    ("drops", _d("(highest - v) / 4"), "almost", None),
    ("drops", _d("(highest - v) / highst"), "error", None),
    ("drops", _D.replace("def drops(values):", "def drops(values, start):"), "error", "arguments"),
    ("drops", _D.replace("    return result\n", "    if len(result) == 0:\n        return result\n"), "wrong", "unreached"),
    ("drops", _D.replace("return ", "x = "), "wrong", "no-return"),
    ("drops", _D.replace("    return result\n", "    print(result)\n"), "wrong", "prints"),
    ("drops", _D.replace("    return result\n", "    extra = ...\n    return result\n"), "wrong", "dots-left"),
    ("drops", "x = 1\n", "wrong", "no-function"),
    ("bottom", _B_START, "empty", None),
    ("bottom", "", "empty", None),
    ("bottom", _B, "correct", None),
    ("bottom", _b("values[best] > values[i]"), "correct", None),
    ("bottom", _B_HIGH, "wrong", "highest"),
    ("bottom", _B_LAST, "wrong", "last-low"),
    ("bottom", _B_START_VALUE, "wrong", "from-start"),
    ("bottom", _b("i > best"), "wrong", None),
    ("bottom", _b("values[i] < values[best] and values[i] > 1"), "almost", None),
    ("bottom", _b("values[i] < values[bset]"), "error", None),
    ("bottom", _B.replace("def bottom(values, start):", "def bottom(values):"), "error", "arguments"),
    ("bottom", _B.replace("    return best\n", "    if best < 0:\n        return best\n"), "wrong", "unreached"),
    ("bottom", _B.replace("return ", "x = "), "wrong", "no-return"),
    ("bottom", _B.replace("    return best\n", "    print(best)\n"), "wrong", "prints"),
    ("bottom", _B.replace("    return best\n", "    extra = ...\n    return best\n"), "wrong", "dots-left"),
    ("bottom", "x = 1\n", "wrong", "no-function"),
]
