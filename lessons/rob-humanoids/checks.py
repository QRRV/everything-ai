# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-humanoids: robots with a human shape, what their makers say and what has been measured.
The average power of an hour of work (average_watts), the hours a humanoid works in a shift when it has to charge its
battery (worked), and what it still has to show before it can do a job (still_to_show). The figures of the idea, the
slider over the average power, and the pictures of the learner's work."""
import contextlib
import html
import io
import math

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


# --- named values: the check's messages write them by name, the learner's code gets a plain copy -----------------------

class Named(list):
    """A list that the check's messages write by its name, such as HOUR. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return [copy.deepcopy(v, memo) for v in self]


class NamedDict(dict):
    """A dict that the check's messages write by its name, such as NEEDS. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


# --- the humanoid of the lesson ----------------------------------------------------------------------------------------
# A battery of 2,300 Wh, as Figure states for Figure 03 (2025) and Tesla stated for its Optimus prototype (2022). The
# watts of its tasks are the lesson's own example, near what Tesla said in 2022: about 100 W sitting, 500 W walking.

BATTERY = 2300                      # watt-hours
SHIFT = 8                           # hours in a shift
CHARGE = 2                          # hours on the charger
SWAP = 0.05                         # hours for a battery swap: 3 minutes, as Boston Dynamics states for Atlas (2026)
HOUR = Named([(500, 40), (300, 10), (100, 10)], "HOUR")   # (watts, minutes): walking with a box, picking, waiting
WATTS = 400                         # the average of HOUR


def average_watts(tasks):
    """The average power of a list of (watts, minutes): the energy in watt-minutes over all the minutes."""
    energy = 0
    minutes = 0
    for watts, length in tasks:
        energy = energy + watts * length
        minutes = minutes + length
    return energy / minutes


def worked(battery_wh, watts, charge, shift):
    """The hours of work in a shift: on each battery the robot works battery_wh / watts hours, or until the shift is
    over, then charges for `charge` hours."""
    run = battery_wh / watts
    hours = 0
    left = shift
    for cycle in range(100):
        if left <= 0:
            return hours
        hours = hours + min(run, left)
        left = left - run - charge
    return hours


def blocks(battery_wh, watts, charge, shift) -> list:
    """The shift as (start, end, working) blocks in hours: work on a battery, then charge, until the shift is over."""
    run = battery_wh / watts
    out, t = [], 0.0
    for _ in range(1000):
        if t >= shift - 1e-12:
            break
        end = min(t + run, shift)
        out.append((t, end, True))
        if end >= shift - 1e-12:
            break
        out.append((end, min(end + charge, shift), False))
        t = end + charge
    return out


def still_to_show(needs, shown):
    """The names of what a job needs that the robot has not shown yet: measured below the need, or not at all (0)."""
    missing = []
    for name in needs:
        if shown[name] < needs[name]:
            missing.append(name)
    return missing


# what a warehouse job asks of a humanoid, and what one robot has shown in real work (the lesson's own example)
NEEDS = NamedDict({"hours": 8, "success": 99, "weeks": 26}, "NEEDS")   # hours of an 8-hour shift, % done right, weeks
SHOWN = NamedDict({"hours": 6.0, "success": 99, "weeks": 0}, "SHOWN")  # 0: nobody measured it at a customer


# --- the worked example: hours on one battery at four powers -----------------------------------------------------------

EXAMPLE_WATTS = [100, 300, 500, 800]
CLAIM = 5                           # hours, as Figure states for Figure 03 (2025)


# --- the slider: the average power ---------------------------------------------------------------------------------------

STOPS = tuple(range(100, 801, 50))
START_WATTS = 400


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    return {"average": average_watts(HOUR), "run": BATTERY / WATTS, "worked": worked(BATTERY, WATTS, CHARGE, SHIFT),
            "swapped": round(worked(BATTERY, WATTS, SWAP, SHIFT), 9), "walking": BATTERY / 500, "sitting": BATTERY / 100,
            "claim_watts": BATTERY / CLAIM, "whole_shift": max(w for w in STOPS if worked(BATTERY, w, CHARGE, SHIFT) >= SHIFT),
            "digit": round(worked(150, 100, 0.15, 24), 9), "missing": still_to_show(NEEDS, SHOWN)}


def example_lines() -> list:
    """What the worked example prints: the watts, the hours on one battery, and whether that reaches the claim."""
    return [f"{w} {round(BATTERY / w, 1)} {BATTERY / w >= CLAIM}" for w in EXAMPLE_WATTS]


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 5.75, 6, 0.25; a decimal comma in Dutch."""
    x = float(x)
    out = f"{round(x, digits) + 0.0:g}"
    out = "0" if out == "-0" else out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def big(n: int, lang: str) -> str:
    """A whole number with its thousands marked: 24,000 in English, 24.000 in Dutch."""
    out = f"{int(n):,}"
    return out.replace(",", ".") if lang == "nl" else out


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _plot(panels: list, alt: str, lang: str, height: int = 230) -> str:
    out = chart.figure(panels, alt=alt, width=330, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _svg(w_: float, h_: float, alt: str, body: str) -> str:
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.5rem;'
            f'max-width:min(100%,{round(w_)}px)"><svg viewBox="0 0 {round(w_)} {round(h_)}" aria-hidden="true" '
            f'style="width:100%;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums">{body}'
            f'</svg></figure>')


def _text(x, y, s: str, size: float = 11, fill: str = "ink-2", anchor: str = "start", weight: str = "") -> str:
    style = f"font-size:{size}px;fill:var(--ea-{fill});text-anchor:{anchor}"
    style += ";font-weight:600" if weight else ""
    return f'<text x="{round(x, 1)}" y="{round(y, 1)}" style="{style}">{html.escape(s)}</text>'


def _box(x0, y0, x1, y1, fill: str, line: str = "", dashed: bool = False) -> str:
    style = f"fill:var(--ea-{fill})" if fill else "fill:none"
    if line:
        style += f";stroke:var(--ea-{line});stroke-width:1"
        style += ";stroke-dasharray:4 3" if dashed else ""
    return (f'<rect x="{round(x0, 1)}" y="{round(y0, 1)}" width="{round(max(x1 - x0, 0), 1)}" '
            f'height="{round(y1 - y0, 1)}" style="{style}"/>')


# --- a shift as a bar: filled while the robot works, open while it charges ----------------------------------------------

def _shift_bar(x0: float, y0: float, width: float, height: float, parts: list, shift: float = SHIFT) -> str:
    out = _box(x0, y0, x0 + width, y0 + height, "", "line")
    for a, b, working in parts:
        out += _box(x0 + width * a / shift, y0, x0 + width * b / shift, y0 + height,
                    "ink-2" if working else "", "" if working else "ink-3")
    return out


def _hour_ticks(x0: float, y0: float, width: float, label: str, shift: float = SHIFT) -> str:
    out = ""
    for h in range(0, int(shift) + 1, 2):
        x = x0 + width * h / shift
        out += f'<path d="M{round(x, 1)},{y0}v4" style="stroke:var(--ea-ink-3);stroke-width:1"/>'
        out += _text(x, y0 + 16, str(h), 11, "ink-3", "middle")
    return out + _text(x0 + width, y0 + 30, label, 11, "ink-3", "end")


IDEA_TEXT = {
    "en": {"hours_alt": "How many hours a battery of 2,300 Wh lasts at an average power from 100 to 800 W: 23 hours sitting at 100 W, 4.6 hours walking at 500 W. The claim of 5 hours holds up to 460 W.",
           "x": "average power, W", "y": "hours on one battery", "sit": "sitting, 100 W: 23 h", "walk": "walking, 500 W: 4.6 h",
           "claim": "claim: 5 h",
           "hours_key": "The curve is 2,300 Wh divided by the watts. Figure states 5 hours for Figure 03 (2025), and Tesla stated about 100 W sitting and 500 W walking for its prototype (2022).",
           "counts_alt": "Humanoid robots in 2025 as four groups counted them: 18,000 shipped (IDC), 16,000 installed (Counterpoint), 13,000 shipped (Omdia), 7,000 sold (IFR). How many do paid work, nobody counts.",
           "rows": ["IDC: shipped", "Counterpoint: installed", "Omdia: shipped", "IFR: sold", "in paid work"],
           "none": "nobody counts",
           "counts_key": "Humanoids in 2025, counted in 2026. The IFR adds that many of its 7,000 did no productive work yet."},
    "nl": {"hours_alt": "Hoeveel uur een accu van 2300 Wh meegaat bij een gemiddeld vermogen van 100 tot 800 W: 23 uur zittend bij 100 W, 4,6 uur lopend bij 500 W. De claim van 5 uur klopt tot 460 W.",
           "x": "gemiddeld vermogen, W", "y": "uur op één accu", "sit": "zitten, 100 W: 23 u", "walk": "lopen, 500 W: 4,6 u",
           "claim": "claim: 5 u",
           "hours_key": "De curve is 2300 Wh gedeeld door het aantal watt. Figure noemt 5 uur voor Figure 03 (2025), en Tesla noemde ongeveer 100 W zittend en 500 W lopend voor het prototype (2022).",
           "counts_alt": "Humanoïde robots in 2025 volgens vier tellingen: 18.000 geleverd (IDC), 16.000 geïnstalleerd (Counterpoint), 13.000 geleverd (Omdia), 7000 verkocht (IFR). Hoeveel er betaald werk doen, telt niemand.",
           "rows": ["IDC: geleverd", "Counterpoint: geïnstalleerd", "Omdia: geleverd", "IFR: verkocht", "in betaald werk"],
           "none": "telt niemand",
           "counts_key": "Humanoïden in 2025, geteld in 2026. Het IFR zegt erbij: veel van de 7000 deden nog geen productief werk."},
}

COUNTS = [18000, 16000, 13000, 7000, None]


def hours_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    xs = list(range(100, 801, 10))
    p = chart.Panel(x=(100, 800), y=(0.0, 24.0), title=None, xlabel=w["x"], ylabel=w["y"],
                    xticks=[100, 200, 300, 400, 500, 600, 700, 800], yticks=[0, 5, 10, 15, 20])
    p.line([100, 800], [CLAIM, CLAIM], role="ink-3", width=1.2, dashed=True)
    p.line(xs, [BATTERY / x for x in xs], role="ink", width=2.2)
    p.points([100, 500], [BATTERY / 100, BATTERY / 500], role="ink", r=4)
    p.text(125, 22.6, w["sit"], role="ink-2", anchor="start")
    p.text(410, 9.8, w["walk"], role="ink-2", anchor="start")
    p.text(790, 6.2, w["claim"], role="ink-3", anchor="end")
    return _plot([p], w["hours_alt"], lang, height=230) + _note(w["hours_key"])


def counts_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    x0, x1, row = 150, 268, 26
    body = ""
    for k, (label, n) in enumerate(zip(w["rows"], COUNTS)):
        y = 8 + k * row
        body += _text(x0 - 8, y + 14, label, 11, "ink-2", "end")
        if n is None:
            body += _box(x0, y + 3, x1, y + 19, "", "ink-3", dashed=True)
            body += _text((x0 + x1) / 2, y + 15, w["none"], 11, "ink-3", "middle")
        else:
            end = x0 + (x1 - x0) * n / max(c for c in COUNTS if c)
            body += _box(x0, y + 3, end, y + 19, "ink-3")
            body += _text(end + 5, y + 15, big(n, lang), 11, "ink-2")
    return _svg(330, 8 + len(COUNTS) * row + 4, w["counts_alt"], body) + _note(w["counts_key"])


# --- the slider: the average power ---------------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "{w} W on average", "charge": "charges for 2 hours: {h} h of work",
           "swap": "swaps its battery in 3 minutes: {h} h of work", "hours": "hours of the shift",
           "alt": "An 8-hour shift of a humanoid with a battery of 2,300 Wh at {w} W on average: one robot charges for 2 hours when its battery is empty, the other swaps its battery in 3 minutes.",
           "key": "Filled: the robot works. Open: it charges or swaps its battery. Both have a battery of 2,300 Wh.",
           "said": "**{w} W**: one battery lasts {run} hours. Charging for 2 hours, the robot works {a} of the 8 hours; swapping its battery in 3 minutes, {b}."},
    "nl": {"title": "gemiddeld {w} W", "charge": "laadt 2 uur: {h} u werk",
           "swap": "wisselt de accu in 3 minuten: {h} u werk", "hours": "uren van de dienst",
           "alt": "Een dienst van 8 uur van een humanoïde met een accu van 2300 Wh bij gemiddeld {w} W: de ene robot laadt 2 uur als de accu leeg is, de andere wisselt de accu in 3 minuten.",
           "key": "Gevuld: de robot werkt. Open: de robot laadt of wisselt de accu. Beide hebben een accu van 2300 Wh.",
           "said": "**{w} W**: één accu gaat {run} uur mee. Met 2 uur laden werkt de robot {a} van de 8 uur; met een wissel van de accu in 3 minuten {b}."},
}


def _watts(t) -> int:
    """The nearest stop of the slider; text, NaN and the like go to the stop the slider starts at."""
    try:
        t = float(t)
    except (TypeError, ValueError, OverflowError):
        t = START_WATTS
    if not math.isfinite(t):
        t = START_WATTS
    return min(STOPS, key=lambda s: abs(s - t))


def watts_said(t, lang: str) -> str:
    t = _watts(t)
    lang = _lang(lang)
    return EXPLORE_TEXT[lang]["said"].format(w=t, run=num(BATTERY / t, lang), a=num(worked(BATTERY, t, CHARGE, SHIFT), lang),
                                             b=num(worked(BATTERY, t, SWAP, SHIFT), lang))


def watts_frame(t, lang: str) -> tuple:
    t = _watts(t)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    x0, width = 12, 306
    body = _text(x0, 16, w["title"].format(w=t), 12, "ink", weight="1")
    for k, (charge, key) in enumerate(((CHARGE, "charge"), (SWAP, "swap"))):
        y = 30 + k * 46
        body += _text(x0, y + 10, w[key].format(h=num(worked(BATTERY, t, charge, SHIFT), lang)), 11, "ink-2")
        body += _shift_bar(x0, y + 16, width, 18, blocks(BATTERY, t, charge, SHIFT))
    body += _hour_ticks(x0, 30 + 2 * 46 - 8, width, w["hours"])
    alt = w["alt"].format(w=t)
    return _svg(330, 30 + 2 * 46 + 30, alt, body) + _note(w["key"]), watts_said(t, lang)


# --- what the pictures do with the learner's function ------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make, seconds: float = PICTURE_SECONDS):
    """make() within a time limit, with what it prints thrown away; _SLOW when the time runs out, _STOPPED when it
    stops with an error."""
    from everything_ai.check import Timeout, with_time_limit
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return with_time_limit(make, max(seconds, 0.05))
    except Timeout:
        return _SLOW
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED


def _failed(got) -> bool:
    return got is _STOPPED or got is _SLOW


def _number(v) -> bool:
    """A real number the pictures can draw: an int or float, finite, and not True or False."""
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        return False
    try:
        return math.isfinite(v)
    except OverflowError:   # an int too large for a float
        return False


def same_value(got, want) -> bool:
    """The same numbers, to a billionth, in the same order; a list and a tuple of the same numbers count as the same.
    True and False are not numbers here."""
    if isinstance(want, (list, tuple)):
        return (isinstance(got, (list, tuple)) and len(got) == len(want)
                and all(same_value(g, w) for g, w in zip(got, want)))
    if _number(want):
        return _number(got) and abs(got - want) <= 1e-9 * max(1.0, abs(want))
    return type(got) is type(want) and got == want


def _numbers(v) -> bool:
    return isinstance(v, (list, tuple)) and len(v) > 0 and all(_number(x) for x in v)



PICTURE_TEXT = {
    "en": {
        "average_watts": {
            "title": "Your average power",
            "head": "The hour of `HOUR`: 40 minutes walking with a box at 500 W, 10 picking at 300 W and 10 waiting at 100 W (gray bars), the average your `average_watts` gives (blue) and the right one (dashed).",
            "none": "Your function gives no number yet: your line shows here when it does.",
            "odd": "Your `average_watts` gives {got}, and the robot needs a number of watts, such as 250.",
            "same": "Your `average_watts` gives 400 W: 24,000 watt-minutes in 60 minutes. The blue line holds as much energy as the three bars together.",
            "other": "Your `average_watts` gives {mine} W, and the hour takes 24,000 watt-minutes in 60 minutes: 400 W on average.",
            "x": "minutes", "y": "watts"},
        "worked": {
            "title": "Your hours in the shift",
            "head": "An 8-hour shift of a robot with a battery of 2,300 Wh that uses 400 W on average and charges for 2 hours: the shift (filled: working, open: charging), the hours of work your `worked(2300, 400, 2, 8)` gives (blue) and the right hours (dashed).",
            "none": "Your function gives no number yet: your hours show here when it does.",
            "odd": "Your `worked` gives {got}, and the robot needs a number of hours, such as 6.5.",
            "same": "Your `worked` gives 6 hours: 5.75 on the first battery, 2 hours on the charger, and 0.25 on the second battery before the shift ends.",
            "other": "Your `worked` gives {mine} hours, and the robot works 6 of the 8 hours.",
            "more": "Your `worked` gives {mine} hours: more than the 8 hours of the shift.",
            "shift": "the shift", "yours": "yours", "hours": "hours of the shift"},
        "still_to_show": {
            "title": "What your robot still has to show",
            "head": "Each need of `NEEDS` next to what the robot has shown in `SHOWN`, and what your `still_to_show` lists.",
            "none": "Your function gives no list yet: your list shows here when it does.",
            "odd": "Your `still_to_show` gives {got}, and the robot needs a list of names, such as `[\"hours\"]`.",
            "same": "Your `still_to_show` gives `[\"hours\", \"weeks\"]`: 6 hours of work in a shift of 8, and no weeks at a customer. 99% of tasks done right is as much as the job asks.",
            "other": "Your `still_to_show` gives {mine}, and the robot still has to show `[\"hours\", \"weeks\"]`.",
            "labels": {"hours": "hours of work in a shift", "success": "% of tasks done right", "weeks": "weeks at a customer"},
            "of": "{s} of {n}", "on": "on your list", "missing": "missing from your list", "extra": "already shown"},
    },
    "nl": {
        "average_watts": {
            "title": "Jouw gemiddelde vermogen",
            "head": "Het uur van `HOUR`: 40 minuten lopen met een doos bij 500 W, 10 pakken bij 300 W en 10 wachten bij 100 W (grijze balken), het gemiddelde volgens jouw `average_watts` (blauw) en het goede (gestreept).",
            "none": "Je functie geeft nog geen getal: je lijn verschijnt hier zodra je functie dat doet.",
            "odd": "Je `average_watts` geeft {got}, en de robot heeft een aantal watt nodig, zoals 250.",
            "same": "Je `average_watts` geeft 400 W: 24.000 wattminuten in 60 minuten. De blauwe lijn bevat evenveel energie als de drie balken samen.",
            "other": "Je `average_watts` geeft {mine} W, en het uur kost 24.000 wattminuten in 60 minuten: gemiddeld 400 W.",
            "x": "minuten", "y": "watt"},
        "worked": {
            "title": "Jouw uren in de dienst",
            "head": "Een dienst van 8 uur van een robot met een accu van 2300 Wh, gemiddeld 400 W en 2 uur laden: de dienst (gevuld: werken, open: laden), de uren werk volgens jouw `worked(2300, 400, 2, 8)` (blauw) en de goede uren (gestreept).",
            "none": "Je functie geeft nog geen getal: je uren verschijnen hier zodra je functie dat doet.",
            "odd": "Je `worked` geeft {got}, en de robot heeft een aantal uren nodig, zoals 6,5.",
            "same": "Je `worked` geeft 6 uur: 5,75 op de eerste accu, 2 uur aan de lader, en 0,25 op de tweede accu tot de dienst afloopt.",
            "other": "Je `worked` geeft {mine} uur, en de robot werkt 6 van de 8 uur.",
            "more": "Je `worked` geeft {mine} uur: meer dan de 8 uur van de dienst.",
            "shift": "de dienst", "yours": "jij", "hours": "uren van de dienst"},
        "still_to_show": {
            "title": "Wat je robot nog moet laten zien",
            "head": "Elke eis van `NEEDS` naast wat de robot in `SHOWN` heeft laten zien, en wat jouw `still_to_show` op de lijst zet.",
            "none": "Je functie geeft nog geen lijst: je lijst verschijnt hier zodra je functie dat doet.",
            "odd": "Je `still_to_show` geeft {got}, en de robot heeft een lijst namen nodig, zoals `[\"hours\"]`.",
            "same": "Je `still_to_show` geeft `[\"hours\", \"weeks\"]`: 6 uur werk in een dienst van 8, en geen enkele week bij een klant. 99% van de taken goed is precies de eis.",
            "other": "Je `still_to_show` geeft {mine}, en de robot moet nog `[\"hours\", \"weeks\"]` laten zien.",
            "labels": {"hours": "uren werk in een dienst", "success": "% taken goed gedaan", "weeks": "weken bij een klant"},
            "of": "{s} van {n}", "on": "op je lijst", "missing": "ontbreekt op je lijst", "extra": "al laten zien"},
    },
}


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def average_watts_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["average_watts"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn([tuple(t) for t in HOUR]))
    if _failed(mine):
        return _empty(w)
    if not _number(mine):
        return _empty(w, w["odd"].format(got=show_value(mine)))
    want = average_watts(HOUR)
    p = chart.Panel(x=(0, 60), y=(0.0, 600.0), title=None, xlabel=w["x"], ylabel=w["y"],
                    xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[0, 200, 400, 600])
    start = 0
    for watts, length in HOUR:
        p.rect(start, 0, start + length, watts, role="ink-3")
        start += length
    p.line([0, 60], [want, want], role="ink-3", width=1.6, dashed=True)
    p.line([0, 60], [min(max(float(mine), 0.0), 600.0)] * 2, role="pred", width=2.4)
    text_ = w["same"] if same_value(mine, want) else w["other"].format(mine=show_value(mine))
    return yours.figure(w["title"], _note(w["head"]) + _plot([p], w["head"], lang, height=200) + _note(text_),
                        alt=w["head"])


def worked_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["worked"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn(BATTERY, WATTS, CHARGE, SHIFT))
    if _failed(mine):
        return _empty(w)
    if not _number(mine):
        return _empty(w, w["odd"].format(got=show_value(mine)))
    want = worked(BATTERY, WATTS, CHARGE, SHIFT)
    x0, width = 70, 248
    body = _text(x0 - 8, 22, w["shift"], 11, "ink-2", "end")
    body += _shift_bar(x0, 10, width, 18, blocks(BATTERY, WATTS, CHARGE, SHIFT))
    body += _text(x0 - 8, 54, w["yours"], 11, "ink-2", "end")
    body += _box(x0, 42, x0 + width * want / SHIFT, 60, "", "ink-3", dashed=True)
    shown = min(max(float(mine), 0.0), SHIFT)
    body += _box(x0, 45, x0 + width * shown / SHIFT, 57, "pred")
    body += _hour_ticks(x0, 66, width, w["hours"])
    if same_value(mine, want):
        text_ = w["same"]
    elif mine > SHIFT + 1e-9:
        text_ = w["more"].format(mine=show_value(mine))
    else:
        text_ = w["other"].format(mine=show_value(mine))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, 96, w["head"], body) + _note(text_), alt=w["head"])


def still_to_show_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["still_to_show"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn(dict(NEEDS), dict(SHOWN)))
    if _failed(mine):
        return _empty(w)
    if not isinstance(mine, (list, tuple)) or len(mine) > 1000:
        return _empty(w, w["odd"].format(got=show_value(mine)))
    want = still_to_show(NEEDS, SHOWN)
    listed = {x for x in mine if isinstance(x, str)}
    body = ""
    for k, name in enumerate(NEEDS):
        y = 6 + k * 40
        need, has = NEEDS[name], SHOWN[name]
        body += _text(4, y + 12, w["labels"][name], 11, "ink-2")
        body += _text(196, y + 12, w["of"].format(s=num(has, lang), n=num(need, lang)), 11, "ink-2", "end")
        body += _box(4, y + 18, 196, y + 28, "", "line")
        body += _box(4, y + 18, 4 + 192 * min(has / need, 1.0), y + 28, "ink-3")
        if name in listed:
            body += _text(206, y + 26, w["on"] if name in want else w["extra"], 11,
                          "pred" if name in want else "loss", weight="1")
        elif name in want:
            body += _text(206, y + 26, w["missing"], 11, "loss", weight="1")
    text_ = w["same"] if same_value(mine, want) else w["other"].format(mine=show_value(mine))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, 6 + 40 * len(NEEDS), w["head"], body) + _note(text_),
                        alt=w["head"])



# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["average_watts", "worked", "still_to_show", "evidence"]

_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


def _short(v) -> str:
    """A number as Python writes it, a float rounded to seven decimals: 2, 0.10435, 1.0435."""
    if isinstance(v, int):
        out = str(v)
        return out if len(out) <= 20 else out[:20] + "…"
    out = repr(round(v, 7) + 0.0) if abs(v) < 1e15 else f"{v:g}"
    return "0.0" if out == "-0.0" else out


def _code(v, depth: int = 0) -> str:
    """A value the way code writes it, numbers rounded to seven decimals, and in a list to four; a long list with its
    first three and its last three items."""
    if depth > 4:
        return "…"
    if isinstance(v, (Named, NamedDict)):
        return v.name
    if isinstance(v, str):
        out = '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
        return out if len(out) <= 60 else out[:60] + "…"
    if isinstance(v, bool) or v is None:
        return "None" if v is None else repr(bool(v))
    if isinstance(v, int):
        return _short(v)
    if isinstance(v, float):
        return _short(v) if math.isfinite(v) else repr(v)
    if isinstance(v, tuple):
        inner = ", ".join(_code(x, depth + 1) for x in v[:8])
        return "(" + inner + ("," if len(v) == 1 else "") + ")"
    if isinstance(v, dict):
        items = [f"{_code(k, depth + 1)}: {_code(x, depth + 1)}" for k, x in list(v.items())[:6]]
        return "{" + ", ".join(items) + (", …" if len(v) > 6 else "") + "}"
    if isinstance(v, (list, set)):
        v = list(v) if isinstance(v, list) else sorted(v, key=repr)
        shown = v if len(v) <= 6 else v[:3] + v[-3:]
        items = [_code(round(x, 4) if isinstance(x, float) and math.isfinite(x) else x, depth + 1) for x in shown]
        return "[" + ", ".join(items if len(v) <= 6 else items[:3] + ["…"] + items[3:]) + "]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `["hours", "weeks"]`, `6.0`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


def _whole_dict(e) -> bool:
    """`shown[name] < needs`: a number compared with a whole dict."""
    return isinstance(e, TypeError) and "dict" in str(e) and "<" in str(e)


# exercise 1: average_watts, the average power of the tasks of an hour

AVERAGE_CASES = [(HOUR,), ([(500, 60)],), ([(100, 30), (500, 30)],), ([(800, 5), (100, 55)],), ([(250, 1), (350, 3)],),
                 ([(0, 10), (600, 20)],), ([(500, 90), (200, 30)],)]
_A_START = ("def average_watts(tasks):\n"
            "    # tasks: (watts, minutes) of each task, such as (500, 40) for 40 minutes of walking\n"
            "    energy = 0\n"
            "    minutes = 0\n"
            "    for watts, length in tasks:\n"
            "        energy = energy + ...\n"
            "        minutes = minutes + ...\n"
            "    return energy / minutes\n")


def _a(energy: str = "watts * length", minutes: str = "length") -> str:
    return _A_START.replace("        energy = energy + ...\n", f"        energy = energy + {energy}\n", 1).replace(
        "        minutes = minutes + ...\n", f"        minutes = minutes + {minutes}\n", 1)


_A = _a()
_A_PLAIN = _a(energy="watts", minutes="1")
_A_COUNT = _a(minutes="1")
_A_UNWEIGHTED = _a(energy="watts")
_A_TOTAL = _a(energy="watts * minutes")


# exercise 2: worked, the hours of work in a shift with a battery that has to charge

WORKED_CASES = [(BATTERY, WATTS, CHARGE, SHIFT), (BATTERY, WATTS, SWAP, SHIFT), (BATTERY, 500, CHARGE, SHIFT),
                (842, 210.5, 0.4, SHIFT), (BATTERY, 100, CHARGE, SHIFT), (1000, 1000, 1, SHIFT), (150, 100, 0.15, 24)]
_W_START = ("def worked(battery_wh, watts, charge, shift):\n"
            "    # battery_wh: the battery in watt-hours; watts: the average power; charge, shift: in hours\n"
            "    run = ...\n"
            "    hours = 0\n"
            "    left = shift\n"
            "    for cycle in range(100):\n"
            "        if left <= 0:\n"
            "            return hours\n"
            "        hours = hours + min(run, left)\n"
            "        left = ...\n"
            "    return hours\n")


def _w(run: str = "battery_wh / watts", left: str = "left - run - charge") -> str:
    return _W_START.replace("    run = ...\n", f"    run = {run}\n", 1).replace(
        "        left = ...\n", f"        left = {left}\n", 1)


_W = _w()
_W_NO_CHARGE = _w(left="left - run")
_W_ONLY_CHARGE = _w(left="left - charge")
_W_INVERTED = _w(run="watts / battery_wh")


# exercise 3: still_to_show, what a robot has not shown yet of what a job needs

SHOW_CASES = [(NEEDS, SHOWN), (NEEDS, {"hours": 8, "success": 99.5, "weeks": 30}),
              (NEEDS, {"hours": 0, "success": 0, "weeks": 0}), ({"hours": 8}, {"hours": 7.95}), ({}, {}),
              ({"a": 1, "b": 2, "c": 3}, {"a": 1, "b": 1, "c": 4}), ({"weeks": 26, "hours": 8}, {"hours": 6.0, "weeks": 0})]
_T_START = ("def still_to_show(needs, shown):\n"
            "    # needs: what the job asks for each thing; shown: what real work has shown, 0 if nobody measured it\n"
            "    missing = []\n"
            "    for name in needs:\n"
            "        if shown[name] < ...:\n"
            "            missing.append(...)\n"
            "    return missing\n")


def _t(need: str = "needs[name]", item: str = "name", how: str = "<") -> str:
    return _T_START.replace("        if shown[name] < ...:\n", f"        if shown[name] {how} {need}:\n", 1).replace(
        "            missing.append(...)\n", f"            missing.append({item})\n", 1)


_T = _t()
_T_EQUAL = _t(how="<=")
_T_VALUES = _t(item="needs[name]")
_T_SHOWN = _t(item="shown[name]")
_T_SAME = _t(need="shown[name]")
_T_DICT = _t(need="needs")


def _zero_minutes(e) -> bool:
    """`return energy / minutes` with minutes still 0."""
    return isinstance(e, ZeroDivisionError)


_A_ZERO = _a(minutes="minutes")


EXERCISES = {
    "average_watts": FunctionBox(
        name="average_watts",
        picture=average_watts_picture,
        function="average_watts",
        names={},
        start=_A_START,
        solution=_A,
        show=show_value,
        compare=same_value,
        visible=AVERAGE_CASES[:1],
        hidden=AVERAGE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("zero-minutes", error=_zero_minutes,
                    en="With `{call}`, your function stops: the last line divides by `minutes`, and `minutes` is still 0. What does each task add to `minutes`?",
                    nl="Met `{call}` stopt je functie: de laatste regel deelt door `minutes`, en `minutes` is nog 0. Wat telt elke taak op bij `minutes`?"),
            Mistake("plain", wrong=_A_PLAIN,
                    en="`{call}` gives {got}, and it should give {want}: you add up the three powers and divide by the number of tasks, so 10 minutes of waiting count as much as 40 minutes of walking. How much energy does a task of `length` minutes at `watts` use, and how many minutes does it add?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de drie vermogens op en deelt door het aantal taken, en dan tellen 10 minuten wachten even zwaar als 40 minuten lopen. Hoeveel energie kost een taak van `length` minuten bij `watts`, en hoeveel minuten komen er dan bij?"),
            Mistake("count", wrong=_A_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: the energy is right, 24,000 watt-minutes, and you divide it by the number of tasks, 3. An average power is energy per minute: how many minutes does a task add?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de energie klopt, 24.000 wattminuten, en je deelt door het aantal taken, 3. Een gemiddeld vermogen is energie per minuut: hoeveel minuten telt een taak erbij op?"),
            Mistake("unweighted", wrong=_A_UNWEIGHTED,
                    en="`{call}` gives {got}, and it should give {want}: you add up the powers, 900, and divide by all 60 minutes. A task of 40 minutes at 500 W uses 500 watts in each of its 40 minutes: how much does it add to `energy`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de vermogens op, 900, en deelt door alle 60 minuten. Een taak van 40 minuten bij 500 W gebruikt elke minuut 500 watt: hoeveel komt er dan bij `energy`?"),
            Mistake("minutes-name", wrong=_A_TOTAL,
                    en="`{call}` gives {got}, and it should give {want}: you multiply by `minutes`, the minutes counted so far, and the first task then adds 0. Which name holds the minutes of this one task?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vermenigvuldigt met `minutes`, de minuten tot nu toe, en de eerste taak telt dan 0 op. Welke naam bevat de minuten van deze ene taak?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the energy of one task, and its minutes.",
                      "nl": "Vervang de twee keer `...`: de energie van één taak, en de minuten van de taak."},
            "arguments": {"en": "The check calls `{call}`, with one list of tasks, and the `def` line of your function has another number of names between its parentheses. Can you keep `(tasks)`?",
                          "nl": "De check roept `{call}` aan, met één lijst taken, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(tasks)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each task add its energy to `energy`, and its minutes to `minutes`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elke taak de eigen energie op bij `energy`, en de eigen minuten bij `minutes`?"},
            "almost": {"en": "Right for the hour of `HOUR`. But `{call}` gives {got}, and it should give {want}. Does your function use the `tasks` it gets?",
                       "nl": "Goed voor het uur van `HOUR`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `tasks` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number of watts. Does it still end with `return energy / minutes`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een aantal watt zijn. Eindigt je functie nog met `return energy / minutes`?"},
            "correct": {"en": "Right: walking with the box takes 40 of the 60 minutes, so its 500 W counts for two thirds of the hour. 24,000 watt-minutes in 60 minutes is 400 W, and the plain average of the three tasks would give 300. The check also tried an hour of one task, tasks of a few minutes, and a task at 0 W.",
                        "nl": "Goed: lopen met de doos duurt 40 van de 60 minuten, en de 500 W van het lopen telt mee voor twee derde van het uur. 24.000 wattminuten in 60 minuten is 400 W, en het gewone gemiddelde van de drie taken zou 300 geven. De check probeerde ook een uur met één taak, taken van een paar minuten en een taak bij 0 W."},
        },
    ),
    "worked": FunctionBox(
        name="worked",
        picture=worked_picture,
        function="worked",
        names={},
        start=_W_START,
        solution=_W,
        show=show_value,
        compare=same_value,
        visible=WORKED_CASES[:1],
        hidden=WORKED_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-charge", wrong=_W_NO_CHARGE,
                    en="`{call}` gives {got}, and it should give {want}: after each battery, `left` goes down by the hours of work, and the 2 hours on the charger come off nowhere. Which two things use up the shift after each battery?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: na elke accu gaat `left` omlaag met de uren werk, en de 2 uur aan de lader tel je nergens mee. Welke twee dingen gaan na elke accu van de dienst af?"),
            Mistake("only-charge", wrong=_W_ONLY_CHARGE,
                    en="`{call}` gives {got}, and it should give {want}: after each battery, `left` goes down by the 2 hours on the charger and not by the hours of work, so the robot works more hours than the shift has. Which two things use up the shift?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: na elke accu gaat `left` alleen omlaag met de 2 uur aan de lader, en niet met de uren werk, en zo werkt de robot meer uren dan de dienst heeft. Welke twee dingen gaan van de dienst af?"),
            Mistake("inverted", wrong=_W_INVERTED,
                    en="`{call}` gives {got}, and it should give {want}: `watts / battery_wh` is 400 / 2,300, about 0.17 hours on one battery. A battery of 2,300 Wh at 400 W lasts how many hours?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `watts / battery_wh` is 400 / 2300, ongeveer 0,17 uur op één accu. Hoeveel uur gaat een accu van 2300 Wh mee bij 400 W?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the hours one battery lasts, and the hours of the shift left after a battery and a charge.",
                      "nl": "Vervang de twee keer `...`: hoeveel uur één accu meegaat, en hoeveel uur van de dienst over is na een accu en een keer laden."},
            "arguments": {"en": "The check calls `{call}`, with the battery, the power, the hours of charging and the hours of the shift, and the `def` line of your function has another number of names between its parentheses. Can you keep `(battery_wh, watts, charge, shift)`?",
                          "nl": "De check roept `{call}` aan, met de accu, het vermogen, de uren laden en de uren van de dienst, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(battery_wh, watts, charge, shift)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `run` hold the hours one battery lasts, and does `left` lose the hours of work and the hours of charging?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `run` hoeveel uur één accu meegaat, en gaan de uren werk en de uren laden van `left` af?"},
            "almost": {"en": "Right for the robot of 2,300 Wh at 400 W. But `{call}` gives {got}, and it should give {want}. Does your function use the four numbers it gets?",
                       "nl": "Goed voor de robot van 2300 Wh bij 400 W. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de vier getallen uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number of hours. Does it still end with `return hours`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een aantal uren zijn. Eindigt je functie nog met `return hours`?"},
            "correct": {"en": "Right: one battery lasts 2,300 / 400 = 5.75 hours, the charger takes 2 hours, and the second battery works the last 0.25 hours of the shift: 6 hours of work in 8. Swapping the battery in 3 minutes, `worked(2300, 400, 0.05, 8)` gives 7.95. The check also tried a robot at 100 W that works the whole shift on one battery, a battery that lasts one hour, and a day of 24 hours.",
                        "nl": "Goed: één accu gaat 2300 / 400 = 5,75 uur mee, het laden duurt 2 uur, en de tweede accu werkt de laatste 0,25 uur van de dienst: 6 uur werk in 8 uur. Met een wissel van de accu in 3 minuten geeft `worked(2300, 400, 0.05, 8)` 7,95. De check probeerde ook een robot bij 100 W met de hele dienst op één accu, een accu van één uur en een dag van 24 uur."},
        },
    ),
    "still_to_show": FunctionBox(
        name="still_to_show",
        picture=still_to_show_picture,
        function="still_to_show",
        names={},
        start=_T_START,
        solution=_T,
        show=show_value,
        compare=same_value,
        visible=SHOW_CASES[:1],
        hidden=SHOW_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("need-dict", error=_whole_dict,
                    en="With `{call}`, your function stops: `shown[name] < needs` compares a number with the whole dict of needs. Which one need belongs to `name`?",
                    nl="Met `{call}` stopt je functie: `shown[name] < needs` vergelijkt een getal met de hele dict met eisen. Welke ene eis hoort bij `name`?"),
            Mistake("or-equal", wrong=_T_EQUAL,
                    en="`{call}` gives {got}, and it should give {want}: with `<=`, a need the robot meets exactly goes on the list too. The robot gets 99% of its tasks right, as the job asks: does it still have to show that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `<=` komt een eis waar de robot precies aan voldoet toch op de lijst. De robot doet 99% van de taken goed, net als de eis: moet de robot dat nog laten zien?"),
            Mistake("values", wrong=_T_VALUES,
                    en="`{call}` gives {got}, and it should give {want}: your list holds what the job asks, 8 and 26, and the list should say which things are missing. What goes in the list for each missing thing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de eisen, 8 en 26, en de lijst moet zeggen welke dingen ontbreken. Wat komt er voor elk ontbrekend ding in de lijst?"),
            Mistake("shown-values", wrong=_T_SHOWN,
                    en="`{call}` gives {got}, and it should give {want}: your list holds what the robot has shown, 6.0 and 0, and the list should say which things are missing. What goes in the list for each missing thing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat wat de robot liet zien, 6,0 en 0, en de lijst moet zeggen welke dingen ontbreken. Wat komt er voor elk ontbrekend ding in de lijst?"),
            Mistake("same-dict", wrong=_T_SAME,
                    en="`{call}` gives {got}, and it should give {want}: `shown[name] < shown[name]` compares a number with itself, and a number is never smaller than itself. What does the job ask for `name`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `shown[name] < shown[name]` vergelijkt een getal met zichzelf, en een getal is nooit kleiner dan zichzelf. Wat vraagt het werk voor `name`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: what the job asks for `name`, and what goes on the list.",
                      "nl": "Vervang de twee keer `...`: wat het werk vraagt voor `name`, en wat er op de lijst komt."},
            "arguments": {"en": "The check calls `{call}`, with what the job needs and what the robot has shown, and the `def` line of your function has another number of names between its parentheses. Can you keep `(needs, shown)`?",
                          "nl": "De check roept `{call}` aan, met wat het werk vraagt en wat de robot liet zien, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(needs, shown)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does a name go on the list when what was shown is smaller than what the job asks?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Komt een naam op de lijst als wat de robot liet zien kleiner is dan wat het werk vraagt?"},
            "almost": {"en": "Right for `NEEDS` and `SHOWN`. But `{call}` gives {got}, and it should give {want}. Does your function use the `needs` and `shown` it gets?",
                       "nl": "Goed voor `NEEDS` en `SHOWN`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `needs` en `shown` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of names. Does it still end with `return missing`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst namen zijn. Eindigt je functie nog met `return missing`?"},
            "correct": {"en": "Right: the robot works 6 of the 8 hours, and nobody has measured a week of its work at a customer, so `\"hours\"` and `\"weeks\"` are missing. 99% done right is as much as the job asks. The check also tried a robot that has shown everything, one that has shown nothing, one just under a need, and no needs at all.",
                        "nl": "Goed: de robot werkt 6 van de 8 uur, en niemand heeft een week werk bij een klant gemeten, en zo ontbreken `\"hours\"` en `\"weeks\"`. 99% goed is precies wat het werk vraagt. De check probeerde ook een robot met alles al laten zien, een robot met nog niets, een robot net onder een eis en helemaal geen eisen."},
        },
    ),
}


CASES = [
    ("average_watts", _A_START, "empty", None),
    ("average_watts", _A, "correct", None),
    ("average_watts", _A_ZERO, "error", "zero-minutes"),
    ("average_watts", _A_PLAIN, "wrong", "plain"),
    ("average_watts", _A_COUNT, "wrong", "count"),
    ("average_watts", _A_UNWEIGHTED, "wrong", "unweighted"),
    ("average_watts", _A_TOTAL, "wrong", "minutes-name"),
    ("average_watts", _a(minutes="..."), "wrong", "dots-left"),
    ("average_watts", "def average_watts(tasks):\n"
                      "    return sum(w * m for w, m in tasks) / sum(m for w, m in tasks)\n", "correct", None),
    ("average_watts", "def average_watts(tasks):\n    return 400.0\n", "almost", None),
    ("worked", _W_START, "empty", None),
    ("worked", _W, "correct", None),
    ("worked", _W_NO_CHARGE, "wrong", "no-charge"),
    ("worked", _W_ONLY_CHARGE, "wrong", "only-charge"),
    ("worked", _W_INVERTED, "wrong", "inverted"),
    ("worked", _w(left="..."), "wrong", "dots-left"),
    ("worked", "def worked(battery_wh, watts, charge, shift):\n"
               "    run = battery_wh / watts\n"
               "    hours = 0\n"
               "    t = 0\n"
               "    while t < shift:\n"
               "        hours += min(run, shift - t)\n"
               "        t += run + charge\n"
               "    return hours\n", "correct", None),
    ("worked", "def worked(battery_wh, watts, charge, shift):\n    return 6.0\n", "almost", None),
    ("still_to_show", _T_START, "empty", None),
    ("still_to_show", _T, "correct", None),
    ("still_to_show", _T_DICT, "error", "need-dict"),
    ("still_to_show", _T_EQUAL, "wrong", "or-equal"),
    ("still_to_show", _T_VALUES, "wrong", "values"),
    ("still_to_show", _T_SHOWN, "wrong", "shown-values"),
    ("still_to_show", _T_SAME, "wrong", "same-dict"),
    ("still_to_show", _t(item="..."), "wrong", "dots-left"),
    ("still_to_show", "def still_to_show(needs, shown):\n"
                      "    return [name for name in needs if shown[name] < needs[name]]\n", "correct", None),
    ("still_to_show", "def still_to_show(needs, shown):\n    return [\"hours\", \"weeks\"]\n", "almost", None),
]
