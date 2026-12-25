# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-robotaxis: cars without a driver, robotaxis today. The crash rate of a fleet in crashes per
million miles (crash_rate), the rate of a whole fleet over months with all its crashes and miles added up (fleet_rate),
and the rate people would have on the roads the robotaxis drive (expected_human). The figures of the idea, the slider
over the share of city streets, and the pictures of the learner's work. The fleet and its crashes are made up."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import yours
from everything_ai.check import FunctionBox, Mistake, same_value as same_outcome

LANGS = ("en", "nl")


# --- named arrays: the check's messages write them by name, the learner's code gets a plain copy ------------------------

class Named(np.ndarray):
    """An array that the check's messages write by its name, such as CRASHES. The learner's code gets a plain array."""

    def __repr__(self):
        return getattr(self, "name", None) or np.ndarray.__repr__(np.asarray(self))

    def __deepcopy__(self, memo):
        return np.array(self)


def named(v, name: str) -> Named:
    out = np.asarray(v).view(Named)
    out.name = name
    return out


def _spell(x) -> str:
    """A number the way the lesson writes it in code: 10_000_000, 1.2."""
    return f"{int(x):_}" if float(x) == int(x) and abs(x) >= 10_000 else repr(float(x)) if float(x) != int(x) else str(int(x))


def array_of(*values) -> Named:
    """An array that the check's messages write as the code that makes it: np.array([0, 0, 1_000_000])."""
    return named(np.array(values), "np.array([" + ", ".join(_spell(v) for v in values) + "])")


class Spelled(int):
    """A whole number that the check's messages write with underscores, the way the lesson does: 10_000_000.
    The learner's code gets a plain int."""

    def __repr__(self):
        return f"{int(self):_}"

    def __deepcopy__(self, memo):
        return int(self)


# --- the made-up fleet of the lesson -----------------------------------------------------------------------------------

MILLION = 1_000_000
ROADS = ("city", "main", "highway")   # city streets, main roads, highways

# A made-up robotaxi fleet in its first six months: crashes and miles each month. 25 crashes in 10 million miles.
CRASHES = named([2, 0, 3, 5, 6, 9], "CRASHES")
MILES = named([200_000, 500_000, 1_300_000, 2_000_000, 2_500_000, 3_500_000], "MILES")

# The same 10 million miles by kind of road: mostly city streets, where crashes happen most.
ROBOT_MILES = named([7_000_000, 2_000_000, 1_000_000], "ROBOT_MILES")
ROBOT_CRASHES = [21, 3, 1]

# Made-up crash rates of people, in crashes per million miles, on each kind of road, and how people spread their miles.
HUMAN_RATES = named([4.0, 2.0, 1.2], "HUMAN_RATES")
HUMAN_MIX = [0.25, 0.25, 0.5]
HUMAN_MILES = named([2_500_000, 2_500_000, 5_000_000], "HUMAN_MILES")   # 10 million miles of people, spread so


def crash_rate(crashes, miles):
    """Crashes per million miles."""
    per_mile = crashes / miles
    return per_mile * MILLION


def fleet_rate(crashes, miles):
    """The crash rate of a whole fleet: all its crashes over all its miles, not the mean of the monthly rates."""
    all_crashes = np.sum(crashes)
    all_miles = np.sum(miles)
    return crash_rate(all_crashes, all_miles)


def expected_human(human_rates, miles):
    """The crash rate people would have on the robotaxis' own roads: the human rate of each kind of road, weighed by
    the robotaxis' miles there."""
    crashes = human_rates * miles / MILLION
    return crash_rate(np.sum(crashes), np.sum(miles))


ROBOT_RATES = [crash_rate(c, m) for c, m in zip(ROBOT_CRASHES, ROBOT_MILES)]   # 3, 1.5 and 1


# --- the slider: the share of city streets -----------------------------------------------------------------------------

SHARES = tuple(range(0, 101, 10))
START_SHARE = 70


def mix(share) -> list:
    """The miles by kind of road for a share of city streets in percent; the rest is main roads and highways, 2 to 1."""
    city = share / 100
    return [city, (1 - city) * 2 / 3, (1 - city) / 3]


def robot_on(share) -> float:
    return float(np.dot(ROBOT_RATES, mix(share)))


def human_on(share) -> float:
    return float(np.dot(HUMAN_RATES, mix(share)))


HUMAN_ALL = float(np.dot(HUMAN_RATES, HUMAN_MIX))   # 2.1: people on all their roads


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    rates = CRASHES / MILES * MILLION
    return {"fleet": round(float(fleet_rate(CRASHES, MILES)), 4),
            "months": [round(float(r), 2) for r in rates],
            "mean_months": round(float(np.mean(rates)), 2),
            "roads": [round(float(r), 4) for r in ROBOT_RATES],
            "human_all": round(HUMAN_ALL, 4),
            "human_same": round(float(expected_human(HUMAN_RATES, ROBOT_MILES)), 4),
            "fewer": round(1 - 2.5 / float(expected_human(HUMAN_RATES, ROBOT_MILES)), 3),
            "more": round(2.5 / HUMAN_ALL - 1, 3),
            "turn": min(s for s in SHARES if robot_on(s) > HUMAN_ALL),
            "slider": {s: (round(robot_on(s), 2), round(human_on(s), 2)) for s in SHARES}}


def example_lines() -> list:
    """What the worked example prints: the rate of each month, rounded to one decimal, and their mean."""
    rates = np.array([2, 0, 3, 5, 6, 9]) / np.array([0.2, 0.5, 1.3, 2.0, 2.5, 3.5])
    return [str(np.round(rates, 1)), str(round(float(np.mean(rates)), 1))]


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


def _dot(x, y, r: float, fill: str = "ink", line: str = "") -> str:
    style = f"fill:var(--ea-{fill})" if fill else "fill:none"
    style += f";stroke:var(--ea-{line});stroke-width:1.2" if line else ""
    style += ";stroke-dasharray:3 2" if line and not fill else ""
    return f'<circle cx="{round(x, 1)}" cy="{round(y, 1)}" r="{r}" style="{style}"/>'


def _line(x0, y0, x1, y1, role: str = "ink-3", dashed: bool = False, width: float = 1) -> str:
    style = f"stroke:var(--ea-{role});stroke-width:{width}"
    style += ";stroke-dasharray:4 3" if dashed else ""
    return f'<path d="M{round(x0, 1)},{round(y0, 1)}L{round(x1, 1)},{round(y1, 1)}" style="{style}"/>'


def _arrow(x, y, heading: float, length: float, role: str, width: float = 2, dashed: bool = False) -> str:
    """An arrow from (x, y) in the picture, `length` px long, in the direction `heading`: 0 to the right, π / 2 up."""
    c, s = math.cos(heading), math.sin(heading)
    x1, y1 = x + length * c, y - length * s
    head = ""
    for side in (-1, 1):
        a = heading + math.pi + side * 0.45
        head += _line(x1, y1, x1 + 7 * math.cos(a), y1 - 7 * math.sin(a), role, width=width)
    return _line(x, y, x1, y1, role, dashed, width) + head


def _ticks(x0: float, y0: float, per_m: float, top: float, step: float, label: str, lang: str) -> str:
    out = ""
    v = 0.0
    while v <= top + 1e-9:
        x = x0 + per_m * v
        out += _line(x, y0, x, y0 + 4)
        out += _text(x, y0 + 16, num(v, lang), 11, "ink-3", "middle")
        v += step
    return out + _text(x0 + per_m * top, y0 + 30, label, 11, "ink-3", "end")
# --- the figures of the idea ---------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {"assist_alt": "Remote assistance in four steps: the car meets something new, stops in a safe place and asks a question; a person at a distance answers; the car checks the answer and drives on by itself.",
           "steps": [["The car meets something new:", "a street closed off with police tape."],
                     ["It stops in a safe place and asks", "a question: which way can I go?"],
                     ["A person at a distance looks at the", "camera images and answers: left around it."],
                     ["The car checks the answer against what it", "sees, and drives on by itself."]],
           "assist_key": "Remote assistance gives the car information; the car keeps driving itself.",
           "mix_alt": "Made-up crash rates per million miles on three kinds of road. City streets: people 4, robotaxis 3. Main roads: people 2, robotaxis 1.5. Highways: people 1.2, robotaxis 1. On all roads together: people 2.1, robotaxis 2.5, because the robotaxis drive 70% of their miles on city streets and people 25%.",
           "roads": ["city streets", "main roads", "highways"], "all": "all roads",
           "shares": ["25% · 70%", "25% · 20%", "50% · 10%"],
           "unit": "crashes per million miles",
           "mix_key": "Open circle: people; filled dot: the robotaxis of the lesson. Under each road: its share of the miles of people · of the robotaxis. Made up."},
    "nl": {"assist_alt": "Hulp op afstand in vier stappen: de auto ziet iets nieuws, stopt op een veilige plek en stelt een vraag; een persoon op afstand antwoordt; de auto toetst het antwoord en rijdt zelf verder.",
           "steps": [["De auto ziet iets nieuws:", "een straat afgezet met politielint."],
                     ["De auto stopt op een veilige plek en stelt", "een vraag: welke kant kan ik op?"],
                     ["Een persoon op afstand bekijkt de beelden", "van de camera's en antwoordt: links eromheen."],
                     ["De auto toetst het antwoord aan wat de", "auto ziet, en rijdt zelf verder."]],
           "assist_key": "Hulp op afstand geeft de auto informatie; de auto blijft zelf rijden.",
           "mix_alt": "Verzonnen ongelukken per miljoen mijl op drie soorten weg. Stadsstraten: mensen 4, robotaxi's 3. Doorgaande wegen: mensen 2, robotaxi's 1,5. Snelwegen: mensen 1,2, robotaxi's 1. Op alle wegen samen: mensen 2,1, robotaxi's 2,5, want de robotaxi's rijden 70% van de mijlen in de stad en mensen 25%.",
           "roads": ["stadsstraten", "doorgaande wegen", "snelwegen"], "all": "alle wegen",
           "shares": ["25% · 70%", "25% · 20%", "50% · 10%"],
           "unit": "ongelukken per miljoen mijl",
           "mix_key": "Open cirkel: mensen; gevulde stip: de robotaxi's van de les. Onder elke weg: het aandeel in de mijlen van mensen · van de robotaxi's. Verzonnen."},
}


def assist_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    body = ""
    top, h, gap = 4, 38, 18
    for k, lines in enumerate(w["steps"]):
        y = top + k * (h + gap)
        body += _box(8, y, 322, y + h, "", "ink-3")
        body += _dot(24, y + h / 2, 9, "", "ink-2").replace(";stroke-dasharray:3 2", "")
        body += _text(24, y + h / 2 + 4, str(k + 1), 11, "ink", "middle", weight="1")
        for j, line in enumerate(lines):
            body += _text(42, y + 16 + j * 14, line, 11, "ink" if k == 2 else "ink-2")
        if k < 3:
            body += _arrow(165, y + h + 1, -math.pi / 2, gap - 2, "ink-3", width=1.2)
    return _svg(330, top + 4 * h + 3 * gap + 6, w["assist_alt"], body) + _note(w["assist_key"])


def mix_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    x0, per = 124, 46
    body = ""
    for v in range(5):
        x = x0 + per * v
        body += _line(x, 18, x, 186, "line")
        body += _text(x, 12, num(v, lang), 11, "ink-3", "middle")
    rows = [(w["roads"][k], HUMAN_RATES[k], ROBOT_RATES[k], w["shares"][k]) for k in range(3)]
    rows.append((w["all"], HUMAN_ALL, crash_rate(sum(ROBOT_CRASHES), sum(ROBOT_MILES)), ""))
    for k, (label, human, robot, share) in enumerate(rows):
        y = 38 + k * 40 + (10 if k == 3 else 0)
        if k == 3:
            body += _line(8, y - 22, 322, y - 22, "ink-3")
        body += _text(10, y + 4, label, 11, "ink" if k == 3 else "ink-2", weight="1" if k == 3 else "")
        if share:
            body += _text(10, y + 18, share, 11, "ink-3")
        body += _line(x0 + per * min(human, robot), y, x0 + per * max(human, robot), y, "ink-3")
        body += _dot(x0 + per * human, y, 6, "", "ink-2").replace(";stroke-dasharray:3 2", "")
        body += _dot(x0 + per * robot, y, 5, "ink")
        left, right = (human, robot) if human < robot else (robot, human)
        body += _text(x0 + per * left - 10, y + 4, num(left, lang), 11, "ink-3", "end")
        body += _text(x0 + per * right + 10, y + 4, num(right, lang), 11, "ink-3")
    body += _text(x0 + per * 4, 200, w["unit"], 11, "ink-3", "end")
    return _svg(330, 206, w["mix_alt"], body) + _note(w["mix_key"])


# --- the slider: the share of city streets -----------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "{s}% of the miles on city streets", "robots": "robotaxis", "same": "people, same roads",
           "all": "people, all roads", "unit": "crashes per million miles",
           "alt": "{s}% of the robotaxis' miles on city streets: robotaxis {r}, people on the same roads {h}, people on all roads {a} crashes per million miles.",
           "key": "Filled: the robotaxis; open: people on the same roads; dashed: people on all their own roads.",
           "better": "**{s}% city streets**: the robotaxis have {r} crashes per million miles, people on the same roads {h}: fewer for the robotaxis. Against the {a} of people on all roads, the robotaxis look better too.",
           "worse": "**{s}% city streets**: the robotaxis have {r} crashes per million miles, people on the same roads {h}: fewer for the robotaxis. Against the {a} of people on all roads, the robotaxis look worse."},
    "nl": {"title": "{s}% van de mijlen in de stad", "robots": "robotaxi's", "same": "mensen, zelfde wegen",
           "all": "mensen, alle wegen", "unit": "ongelukken per miljoen mijl",
           "alt": "{s}% van de mijlen van de robotaxi's in de stad: robotaxi's {r}, mensen op dezelfde wegen {h}, mensen op alle wegen {a} ongelukken per miljoen mijl.",
           "key": "Gevuld: de robotaxi's; open: mensen op dezelfde wegen; gestreept: mensen op alle eigen wegen.",
           "better": "**{s}% stadsstraten**: de robotaxi's hebben {r} ongelukken per miljoen mijl, mensen op dezelfde wegen {h}: minder voor de robotaxi's. Naast de {a} van mensen op alle wegen lijken de robotaxi's ook beter.",
           "worse": "**{s}% stadsstraten**: de robotaxi's hebben {r} ongelukken per miljoen mijl, mensen op dezelfde wegen {h}: minder voor de robotaxi's. Naast de {a} van mensen op alle wegen lijken de robotaxi's slechter."},
}


def _share(v) -> int:
    """The nearest stop of the slider; text, NaN and the like go to the stop the slider starts at."""
    try:
        v = float(v)
    except (TypeError, ValueError, OverflowError):
        v = START_SHARE
    if not math.isfinite(v):
        v = START_SHARE
    return min(SHARES, key=lambda s: abs(s - v))


def share_said(v, lang: str) -> str:
    s = _share(v)
    lang = _lang(lang)
    r, h = robot_on(s), human_on(s)
    key = "worse" if r > HUMAN_ALL else "better"
    return EXPLORE_TEXT[lang][key].format(s=s, r=num(r, lang), h=num(h, lang), a=num(HUMAN_ALL, lang))


def _value(x_end: float, y: float, s: str, filled: bool) -> str:
    """The number at the end of a bar: after it, or inside it where it would run out of the picture."""
    width = 6.5 * len(s)
    if x_end + 6 + width > 326:
        return _text(x_end - 4, y, s, 11, "page" if filled else "ink-2", "end")
    return _box(x_end + 3, y - 10, x_end + 9 + width, y + 3, "page") + _text(x_end + 6, y, s, 11, "ink-2")


def share_frame(v, lang: str) -> tuple:
    s = _share(v)
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    roads = IDEA_TEXT[lang]["roads"]
    r, h = robot_on(s), human_on(s)
    body = _text(10, 16, t["title"].format(s=s), 12, "ink", weight="1")
    # the mix of the miles as one bar: city streets filled, main roads lighter, highways open
    x, width = 10.0, 310
    for k, part in enumerate(mix(s)):
        w_ = width * part
        if w_ > 0:
            body += _box(x, 26, x + w_, 42, ("ink-2", "ink-3", "")[k], "ink-3")
        x += w_
    pct = [num(p * 100, lang, 0) for p in mix(s)]
    body += _text(10, 56, f"{roads[0]} {pct[0]}%", 11, "ink-2")
    body += _text(320, 70, f"{roads[1]} {pct[1]}% · {roads[2]} {pct[2]}%", 11, "ink-3", "end")
    x0, per = 140, 44
    for v_ in range(5):
        xv = x0 + per * v_
        body += _line(xv, 94, xv, 150, "line")
        body += _text(xv, 164, num(v_, lang), 11, "ink-3", "middle")
    body += _text(x0 + per * 4, 178, t["unit"], 11, "ink-3", "end")
    xa = x0 + per * HUMAN_ALL
    body += _line(xa, 92, xa, 150, "ink-3", dashed=True, width=1.4)
    body += _text(min(xa, 326 - 3.2 * len(t["all"]) - 16), 88, f"{t['all']} {num(HUMAN_ALL, lang)}", 11, "ink-3", "middle")
    body += _text(10, 112, t["robots"], 11, "ink-2")
    body += _box(x0, 100, x0 + per * r, 116, "ink", "ink")
    body += _value(x0 + per * r, 112, num(r, lang), True)
    body += _text(10, 140, t["same"], 11, "ink-2")
    body += _box(x0, 128, x0 + per * h, 144, "page", "ink-2")
    body += _value(x0 + per * h, 140, num(h, lang), False)
    alt = t["alt"].format(s=s, r=num(r, lang), h=num(h, lang), a=num(HUMAN_ALL, lang))
    return _svg(330, 184, alt, body) + _note(t["key"]), share_said(s, lang)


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
    if not isinstance(v, (int, float, np.integer, np.floating)) or isinstance(v, (bool, np.bool_)):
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
        "crash_rate": {
            "title": "Your crash rates",
            "head": "Crashes per million miles by your `crash_rate` for the fleet of the lesson and for each kind of road (blue), and the right rate (dashed).",
            "none": "Your function gives no number yet: your rates show here when it does.",
            "odd": "Your `crash_rate` gives {got} for the fleet, and a rate is one number, such as `2.5`.",
            "same": "Your `crash_rate` gives `2.5` for the fleet: 25 crashes in 10 million miles. On city streets the rate is 3, on main roads 1.5 and on highways 1.",
            "other": "Your `crash_rate` gives {mine} for the fleet, and 25 crashes in 10 million miles are 2.5 crashes per million miles.",
            "almost": "Your `crash_rate` gives `2.5` for the fleet, the right rate, but not for every kind of road: the purple number is the right one.",
            "rows": ["whole fleet", "city streets", "main roads", "highways"], "right": "right: {v}",
            "unit": "crashes per million miles"},
        "fleet_rate": {
            "title": "Your rate of the fleet",
            "head": "Each month of the made-up fleet on its own as a gray dot, bigger for more miles. Blue: what your `fleet_rate` gives for the months so far, from month 1 alone to all six together.",
            "none": "Your function gives no number yet: your rates show here when it does.",
            "odd": "Your `fleet_rate` gives {got} for all six months, and the rate of the fleet is one number, such as `2.5`.",
            "same": "Your `fleet_rate` gives `2.5` for all six months: 25 crashes in 10 million miles. Month 1 alone gives 10 and month 2 alone 0, while the fleet so far stays close to 2.5 from month 3 on: the more miles, the steadier the rate.",
            "other": "Your `fleet_rate` gives {mine} for all six months, and the fleet has 25 crashes in 10 million miles: 2.5 crashes per million miles.",
            "almost": "Your `fleet_rate` gives `2.5` for all six months, the right rate, but not for the months so far: the dashed line shows the right rates.",
            "yours": "yours: {v}", "right": "right: {v}", "month": "month", "unit": "crashes per million miles"},
        "expected_human": {
            "title": "People on the robotaxis' roads",
            "head": "Crashes per million miles: the robotaxis of the lesson (filled), and what your `expected_human` gives for people on the robotaxis' roads and on their own roads (blue), with the right values (dashed).",
            "none": "Your function gives no number yet: your rates show here when it does.",
            "odd": "Your `expected_human` gives {got} for the robotaxis' roads, and a rate is one number, such as `3.32`.",
            "same": "Your `expected_human` gives `3.32`: on the robotaxis' roads, people would have 3.32 crashes per million miles, and the robotaxis have 2.5, about a quarter fewer. On their own roads, people have 2.1.",
            "other": "Your `expected_human` gives {mine} for the robotaxis' roads, and people would have 3.32 crashes per million miles there: 4 × 7 + 2 × 2 + 1.2 × 1 crashes in 10 million miles.",
            "almost": "Your `expected_human` gives `3.32` for the robotaxis' roads, the right rate, but {mine} for people's own roads, and that should be 2.1.",
            "rows": ["robotaxis", "people, same roads", "people, own roads"], "right": "right: {v}",
            "unit": "crashes per million miles"},
    },
    "nl": {
        "crash_rate": {
            "title": "Jouw ongelukscijfers",
            "head": "Ongelukken per miljoen mijl volgens jouw `crash_rate` voor de vloot van de les en voor elk soort weg (blauw), en het goede cijfer (gestreept).",
            "none": "Je functie geeft nog geen getal: je cijfers verschijnen hier zodra je functie dat doet.",
            "odd": "Je `crash_rate` geeft {got} voor de vloot, en een cijfer is één getal, zoals `2.5`.",
            "same": "Je `crash_rate` geeft `2.5` voor de vloot: 25 ongelukken in 10 miljoen mijl. In de stad is het cijfer 3, op doorgaande wegen 1,5 en op snelwegen 1.",
            "other": "Je `crash_rate` geeft {mine} voor de vloot, en 25 ongelukken in 10 miljoen mijl zijn 2,5 ongelukken per miljoen mijl.",
            "almost": "Je `crash_rate` geeft `2.5` voor de vloot, het goede cijfer, maar niet voor elk soort weg: het paarse getal is het goede cijfer.",
            "rows": ["hele vloot", "stadsstraten", "doorgaande wegen", "snelwegen"], "right": "goed: {v}",
            "unit": "ongelukken per miljoen mijl"},
        "fleet_rate": {
            "title": "Jouw cijfer van de vloot",
            "head": "Elke maand van de verzonnen vloot op zichzelf als grijze stip, groter bij meer mijlen. Blauw: wat jouw `fleet_rate` geeft voor de maanden tot nu toe, van maand 1 alleen tot alle zes samen.",
            "none": "Je functie geeft nog geen getal: je cijfers verschijnen hier zodra je functie dat doet.",
            "odd": "Je `fleet_rate` geeft {got} voor alle zes maanden, en het cijfer van de vloot is één getal, zoals `2.5`.",
            "same": "Je `fleet_rate` geeft `2.5` voor alle zes maanden: 25 ongelukken in 10 miljoen mijl. Maand 1 alleen geeft 10 en maand 2 alleen 0, terwijl de vloot tot nu toe vanaf maand 3 dicht bij 2,5 blijft: hoe meer mijlen, hoe vaster het cijfer.",
            "other": "Je `fleet_rate` geeft {mine} voor alle zes maanden, en de vloot heeft 25 ongelukken in 10 miljoen mijl: 2,5 ongelukken per miljoen mijl.",
            "almost": "Je `fleet_rate` geeft `2.5` voor alle zes maanden, het goede cijfer, maar niet voor de maanden tot nu toe: de gestreepte lijn toont de goede cijfers.",
            "yours": "jouw: {v}", "right": "goed: {v}", "month": "maand", "unit": "ongelukken per miljoen mijl"},
        "expected_human": {
            "title": "Mensen op de wegen van de robotaxi's",
            "head": "Ongelukken per miljoen mijl: de robotaxi's van de les (gevuld), en wat jouw `expected_human` geeft voor mensen op de wegen van de robotaxi's en op de eigen wegen (blauw), met de goede waarden (gestreept).",
            "none": "Je functie geeft nog geen getal: je cijfers verschijnen hier zodra je functie dat doet.",
            "odd": "Je `expected_human` geeft {got} voor de wegen van de robotaxi's, en een cijfer is één getal, zoals `3.32`.",
            "same": "Je `expected_human` geeft `3.32`: op de wegen van de robotaxi's zouden mensen 3,32 ongelukken per miljoen mijl hebben, en de robotaxi's hebben er 2,5, ongeveer een kwart minder. Op de eigen wegen hebben mensen 2,1.",
            "other": "Je `expected_human` geeft {mine} voor de wegen van de robotaxi's, en mensen zouden daar 3,32 ongelukken per miljoen mijl hebben: 4 × 7 + 2 × 2 + 1,2 × 1 ongelukken in 10 miljoen mijl.",
            "almost": "Je `expected_human` geeft `3.32` voor de wegen van de robotaxi's, het goede cijfer, en {mine} voor de eigen wegen van mensen, waar 2,1 hoort.",
            "rows": ["robotaxi's", "mensen, zelfde wegen", "mensen, eigen wegen"], "right": "goed: {v}",
            "unit": "ongelukken per miljoen mijl"},
    },
}

TOP_RATE = 4.6   # the rate axes run from 0 to 4; a bar may run on a little past 4


def _plain(v):
    """A NumPy number, or an array with no axes, as the Python number it holds; anything else as it is."""
    if isinstance(v, np.generic) or isinstance(v, np.ndarray) and v.ndim == 0:
        return v.item()
    return v


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def _rate_axis(x0: float, per: float, y0: float, y1: float, unit: str, lang: str) -> str:
    body = ""
    for v in range(5):
        x = x0 + per * v
        body += _line(x, y0, x, y1, "line")
        body += _text(x, y1 + 14, num(v, lang), 11, "ink-3", "middle")
    return body + _text(x0 + per * 4, y1 + 28, unit, 11, "ink-3", "end")


def _mine_row(x0: float, per: float, y: float, label: str, value, want: float, w: dict, lang: str) -> str:
    """One row: the right rate as a dashed box, the learner's as a blue bar in it, and the right value in purple
    under the label when they differ."""
    body = _text(10, y + 4, label, 11, "ink-2")
    body += _box(x0, y - 8, x0 + per * want, y + 8, "", "ink-3", dashed=True)
    if _number(value) and 0 <= value <= TOP_RATE:
        body += _box(x0, y - 5, x0 + per * float(value), y + 5, "pred")
    else:
        body += _text(x0 + per * 4 + 12, y + 4, "?", 11, "pred", weight="1")
    if not same_value(value, want):
        body += _text(10, y + 18, w["right"].format(v=num(want, lang)), 11, "loss", weight="1")
    return body


def crash_rate_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["crash_rate"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    cases = [(25, 10_000_000)] + list(zip(ROBOT_CRASHES, [int(m) for m in ROBOT_MILES]))
    mine = _call(lambda: [_plain(fn(c, m)) for c, m in cases])
    if _failed(mine):
        return _empty(w)
    got = mine[0]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    wants = [crash_rate(c, m) for c, m in cases]
    x0, per = 130, 40
    body = _rate_axis(x0, per, 6, 150, w["unit"], lang)
    for k, (label, value, want) in enumerate(zip(w["rows"], mine, wants)):
        body += _mine_row(x0, per, 20 + k * 36, label, value, want, w, lang)
    right = all(same_value(v, want) for v, want in zip(mine, wants))
    text_ = w["same"] if right else w["almost"] if same_value(got, 2.5) else w["other"].format(mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, 186, w["head"], body) + _note(text_), alt=w["head"])


def _so_far(k: int) -> tuple:
    """The crashes and the miles of the first k months, as plain arrays."""
    return np.array(CRASHES[:k]), np.array(MILES[:k])


def fleet_rate_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["fleet_rate"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: [_plain(fn(*_so_far(k))) for k in range(1, 7)])
    if _failed(mine):
        return _empty(w)
    got = mine[-1]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    wants = [float(fleet_rate(*_so_far(k))) for k in range(1, 7)]
    x0, cell, top, per = 34, 46, 24, 11
    bottom = top + per * 10
    body = _text(x0, 10, w["unit"], 11, "ink-3")
    for v in (0, 2.5, 5, 7.5, 10):
        y = bottom - per * v
        body += _line(x0, y, x0 + cell * 6, y, "line")
        body += _text(x0 - 6, y + 4, num(v, lang, 1), 11, "ink-3", "end")
    xs = [x0 + cell * k + cell / 2 for k in range(6)]
    rates = np.array(CRASHES) / np.array(MILES) * MILLION
    for x, r, m in zip(xs, rates, MILES):
        body += _dot(x, bottom - per * float(r), round(2.5 + 6 * math.sqrt(m / MILES[-1]), 1), "ink-3")
    for k, x in enumerate(xs):
        body += _text(x, bottom + 16, str(k + 1), 11, "ink-3", "middle")
    body += _text(x0 + cell * 6, bottom + 30, w["month"], 11, "ink-3", "end")
    right = all(same_value(v, want) for v, want in zip(mine, wants))
    if not right:
        points = " ".join(f"{x:.1f},{bottom - per * v:.1f}" for x, v in zip(xs, wants))
        body += (f'<polyline points="{points}" style="fill:none;stroke:var(--ea-ink-3);stroke-width:1.4" '
                 'stroke-dasharray="4 3"/>')
        body += _text(x0 + 4, bottom - per * wants[-1] + 16, w["right"].format(v=num(wants[-1], lang)), 11, "loss",
                      weight="1")
    shown = [(x, v) for x, v in zip(xs, mine) if _number(v) and 0 <= v <= 10.5]
    if len(shown) > 1:
        points = " ".join(f"{x:.1f},{bottom - per * float(v):.1f}" for x, v in shown)
        body += f'<polyline points="{points}" style="fill:none;stroke:var(--ea-pred);stroke-width:2"/>'
    for x, v in shown:
        body += _dot(x, bottom - per * float(v), 3, "pred")
    if 0 <= got <= 10.5:
        body += _text(xs[-1] - 6, bottom - per * float(got) - 9, w["yours"].format(v=num(got, lang)), 11, "pred",
                      "end", weight="1")
    else:
        body += _text(x0 + cell * 6, top - 2, w["yours"].format(v="?"), 11, "pred", "end", weight="1")
    if right:
        text_ = w["same"]
    elif same_value(got, wants[-1]):
        text_ = w["almost"]
    else:
        text_ = w["other"].format(mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, bottom + 36, w["head"], body) + _note(text_),
                        alt=w["head"])


def expected_human_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["expected_human"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: [_plain(fn(np.array(HUMAN_RATES), np.array(ROBOT_MILES))),
                          _plain(fn(np.array(HUMAN_RATES), np.array(HUMAN_MILES)))])
    if _failed(mine):
        return _empty(w)
    got = mine[0]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    wants = [float(expected_human(HUMAN_RATES, ROBOT_MILES)), float(expected_human(HUMAN_RATES, HUMAN_MILES))]
    x0, per = 140, 40
    body = _rate_axis(x0, per, 6, 116, w["unit"], lang)
    robots = crash_rate(sum(ROBOT_CRASHES), int(sum(ROBOT_MILES)))
    body += _text(10, 24, w["rows"][0], 11, "ink-2")
    body += _box(x0, 15, x0 + per * robots, 29, "ink", "ink")
    body += _text(x0 + per * robots + 6, 26, num(robots, lang), 11, "ink-2")
    for k in range(2):
        body += _mine_row(x0, per, 56 + k * 36, w["rows"][k + 1], mine[k], wants[k], w, lang)
    if same_value(mine[0], wants[0]) and same_value(mine[1], wants[1]):
        text_ = w["same"]
    elif same_value(got, wants[0]):
        text_ = w["almost"].format(mine=show_value(mine[1]))
    else:
        text_ = w["other"].format(mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, 150, w["head"], body) + _note(text_), alt=w["head"])



# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["crash_rate", "fleet_rate", "expected_human", "remote"]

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
    if isinstance(v, (int, np.integer)):
        out = str(int(v))
        return out if len(out) <= 20 else out[:20] + "…"
    v = float(v)
    out = repr(round(v, 7) + 0.0) if abs(v) < 1e15 else f"{v:g}"
    return "0.0" if out == "-0.0" else out


def _code(v, depth: int = 0) -> str:
    """A value the way code writes it, numbers rounded to seven decimals, and in a list to four; a long list with its
    first three and its last three items."""
    if depth > 4:
        return "…"
    if isinstance(v, Named):
        return repr(v)
    if isinstance(v, np.ndarray):
        return _code(v.item(), depth) if v.ndim == 0 else "array(" + _code(v.tolist(), depth + 1) + ")"
    if isinstance(v, str):
        out = '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
        return out if len(out) <= 60 else out[:60] + "…"
    if isinstance(v, (bool, np.bool_)) or v is None:
        return "None" if v is None else repr(bool(v))
    if isinstance(v, (int, np.integer)):
        return _short(v)
    if isinstance(v, (float, np.floating)):
        return _short(v) if math.isfinite(v) else repr(float(v))
    if isinstance(v, tuple):
        inner = ", ".join(_code(round(float(x), 4) if isinstance(x, (float, np.floating)) and math.isfinite(x) else x,
                                depth + 1) for x in v[:8])
        return "(" + inner + ("," if len(v) == 1 else "") + ")"
    if isinstance(v, dict):
        items = [f"{_code(k, depth + 1)}: {_code(x, depth + 1)}" for k, x in list(v.items())[:6]]
        return "{" + ", ".join(items) + (", …" if len(v) > 6 else "") + "}"
    if isinstance(v, (list, set)):
        v = list(v) if isinstance(v, list) else sorted(v, key=repr)
        shown = v if len(v) <= 6 else v[:3] + v[-3:]
        items = [_code(round(float(x), 4) if isinstance(x, (float, np.floating)) and math.isfinite(x) else x, depth + 1)
                 for x in shown]
        return "[" + ", ".join(items if len(v) <= 6 else items[:3] + ["…"] + items[3:]) + "]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `1.3`, `LIMITS`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"



# exercise 1: crash_rate, crashes per million miles

RATE_CASES = [(25, Spelled(10_000_000)), (3, Spelled(1_000_000)), (0, Spelled(500_000)), (21, Spelled(7_000_000)),
              (1, Spelled(2_000_000)), (2, Spelled(200_000))]
_CR_START = ("def crash_rate(crashes, miles):\n"
             "    # crashes: how many crashes; miles: how many miles were driven\n"
             "    per_mile = ...\n"
             "    return per_mile * ...\n")


def _cr(per_mile: str = "crashes / miles", times: str = "MILLION") -> str:
    out = _CR_START.replace("    per_mile = ...\n", f"    per_mile = {per_mile}\n", 1)
    return out.replace("    return per_mile * ...\n", f"    return per_mile * {times}\n", 1)


_CR = _cr()
_CR_SWAPPED = _cr(per_mile="miles / crashes")
_CR_MILES = _cr(times="miles")
_CR_THOUSAND = _cr(times="1000")


# exercise 2: fleet_rate, the rate of a whole fleet over several months

FLEET_CASES = [(CRASHES, MILES), (array_of(21, 3, 1), array_of(7_000_000, 2_000_000, 1_000_000)),
               (array_of(0, 0), array_of(1_000_000, 2_000_000)), (array_of(5), array_of(2_000_000)),
               (array_of(1, 4, 10), array_of(1_000_000, 1_000_000, 2_000_000)),
               (array_of(9, 1), array_of(1_000_000, 9_000_000))]
_FR_START = ("def fleet_rate(crashes, miles):\n"
             "    # crashes and miles: arrays with one number per month\n"
             "    all_crashes = ...\n"
             "    all_miles = ...\n"
             "    return crash_rate(all_crashes, all_miles)\n")


def _fr(crashes: str = "np.sum(crashes)", miles: str = "np.sum(miles)") -> str:
    out = _FR_START.replace("    all_crashes = ...\n", f"    all_crashes = {crashes}\n", 1)
    return out.replace("    all_miles = ...\n", f"    all_miles = {miles}\n", 1)


_FR = _fr()
_FR_PER_MONTH = _fr("crashes", "miles")
_FR_LAST = _fr("crashes[-1]", "miles[-1]")
_FR_COUNT = _fr("len(crashes)", "len(miles)")


# exercise 3: expected_human, what people would have on the robotaxis' roads

HUMAN_CASES = [(HUMAN_RATES, ROBOT_MILES), (HUMAN_RATES, array_of(0, 0, 1_000_000)),
               (HUMAN_RATES, array_of(1_000_000, 1_000_000, 1_000_000)),
               (array_of(5.0, 1.0), array_of(1_000_000, 3_000_000)), (HUMAN_RATES, HUMAN_MILES),
               (array_of(3.0), array_of(4_000_000))]
_EH_START = ("def expected_human(human_rates, miles):\n"
             "    # human_rates: crashes per million miles of people, one number per kind of road\n"
             "    # miles: how many miles the robotaxis drove on each kind of road\n"
             "    crashes = human_rates * miles / ...\n"
             "    return crash_rate(..., np.sum(miles))\n")


def _eh(per: str = "MILLION", crashes: str = "np.sum(crashes)") -> str:
    out = _EH_START.replace("    crashes = human_rates * miles / ...\n", f"    crashes = human_rates * miles / {per}\n", 1)
    return out.replace("    return crash_rate(..., np.sum(miles))\n", f"    return crash_rate({crashes}, np.sum(miles))\n", 1)


_EH = _eh()
_EH_RATES = _eh(crashes="np.sum(human_rates)")
_EH_PER_ROAD = _eh(crashes="crashes")
_EH_MEAN = _eh(crashes="np.mean(crashes)")
_EH_ONE = _eh(per="1")


EXERCISES = {
    "crash_rate": FunctionBox(
        name="crash_rate",
        picture=crash_rate_picture,
        function="crash_rate",
        names={"MILLION": MILLION},
        start=_CR_START,
        solution=_CR,
        show=show_value,
        compare=same_outcome,
        visible=RATE_CASES[:1],
        hidden=RATE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swapped", wrong=_CR_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: `miles / crashes` gives the miles per crash, the other way around. Which of the two goes on top for crashes per mile?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `miles / crashes` geeft de mijlen per ongeluk, precies andersom. Welke van de twee staat bovenaan voor ongelukken per mijl?"),
            Mistake("times-miles", wrong=_CR_MILES,
                    en="`{call}` gives {got}, and it should give {want}: `per_mile * miles` multiplies back to the crashes you started with. The rate is per million miles: what do you multiply the crashes per mile by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `per_mile * miles` vermenigvuldigt terug tot de ongelukken waarmee je begon. Het cijfer is per miljoen mijl: waarmee vermenigvuldig je de ongelukken per mijl?"),
            Mistake("thousand", wrong=_CR_THOUSAND,
                    en="`{call}` gives {got}, and it should give {want}: `per_mile * 1000` gives crashes per thousand miles. The rate is per million miles, and the lesson has a name for a million.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `per_mile * 1000` geeft ongelukken per duizend mijl. Het cijfer is per miljoen mijl, en de les heeft een naam voor een miljoen."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the crashes per mile, and what that is multiplied by for a million miles.",
                      "nl": "Vervang de twee keer `...`: de ongelukken per mijl, en waarmee je dat vermenigvuldigt voor een miljoen mijl."},
            "arguments": {"en": "The check calls `{call}`, with crashes and miles, and the `def` line of your function has another number of names between its parentheses. Can you keep `(crashes, miles)`?",
                          "nl": "De check roept `{call}` aan, met ongelukken en mijlen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(crashes, miles)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `per_mile` divide the crashes by the miles, and does the `return` line multiply by `MILLION`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt `per_mile` de ongelukken door de mijlen, en vermenigvuldigt de `return`-regel met `MILLION`?"},
            "almost": {"en": "Right for 25 crashes in 10 million miles. But `{call}` gives {got}, and it should give {want}. Does your function use the `crashes` and `miles` it gets?",
                       "nl": "Goed voor 25 ongelukken in 10 miljoen mijl. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `crashes` en `miles` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a rate. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een cijfer zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: 25 crashes in 10 million miles are 2.5 crashes per million miles. The check also tried a fleet without crashes, the three kinds of road of the lesson's robotaxis, and 2 crashes in only 200,000 miles: 10 per million.",
                        "nl": "Goed: 25 ongelukken in 10 miljoen mijl zijn 2,5 ongelukken per miljoen mijl. De check probeerde ook een vloot zonder ongelukken, de drie soorten weg van de robotaxi's van de les, en 2 ongelukken in 200.000 mijl: 10 per miljoen."},
        },
    ),
    "fleet_rate": FunctionBox(
        name="fleet_rate",
        picture=fleet_rate_picture,
        function="fleet_rate",
        names={"np": np, "crash_rate": crash_rate},
        start=_FR_START,
        solution=_FR,
        show=show_value,
        compare=same_outcome,
        visible=FLEET_CASES[:1],
        hidden=FLEET_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("per-month", wrong=_FR_PER_MONTH,
                    en="`{call}` gives {got}, and it should give {want}: one rate per month, because `crashes` and `miles` are arrays with a number for every month. How do you add up an array into one number?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: één cijfer per maand, omdat `crashes` en `miles` arrays zijn met een getal voor elke maand. Hoe tel je een array op tot één getal?"),
            Mistake("last-month", wrong=_FR_LAST,
                    en="`{call}` gives {got}, and it should give {want}: `crashes[-1]` and `miles[-1]` are the last month only. The rate of the fleet takes every month: how do you add them all up?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `crashes[-1]` en `miles[-1]` zijn alleen de laatste maand. Het cijfer van de vloot neemt elke maand mee: hoe tel je alle maanden op?"),
            Mistake("count", wrong=_FR_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: `len(crashes)` counts the months, and not the crashes in them. Which NumPy function adds up the numbers in an array?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len(crashes)` telt de maanden, en niet de ongelukken erin. Welke functie van NumPy telt de getallen in een array op?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: all the crashes of the months together, and all the miles together.",
                      "nl": "Vervang de twee keer `...`: alle ongelukken van de maanden samen, en alle mijlen samen."},
            "arguments": {"en": "The check calls `{call}`, with an array of crashes and an array of miles, and the `def` line of your function has another number of names between its parentheses. Can you keep `(crashes, miles)`?",
                          "nl": "De check roept `{call}` aan, met een array met ongelukken en een array met mijlen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(crashes, miles)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do `all_crashes` and `all_miles` add up every month with `np.sum`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tellen `all_crashes` en `all_miles` elke maand op met `np.sum`?"},
            "almost": {"en": "Right for `CRASHES` and `MILES`. But `{call}` gives {got}, and it should give {want}. Does your function add up the `crashes` and `miles` it gets?",
                       "nl": "Goed voor `CRASHES` en `MILES`. Maar `{call}` geeft {got}, en het moet {want} zijn. Telt je functie de `crashes` en `miles` uit de aanroep op?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a rate. Does it still end with `return crash_rate(all_crashes, all_miles)`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een cijfer zijn. Eindigt je functie nog met `return crash_rate(all_crashes, all_miles)`?"},
            "correct": {"en": "Right: 25 crashes in 10 million miles, 2.5 crashes per million miles for the whole fleet. The check also tried the three kinds of road of the robotaxis, a fleet without crashes, a single month, and a month with many miles next to a month with few.",
                        "nl": "Goed: 25 ongelukken in 10 miljoen mijl, 2,5 ongelukken per miljoen mijl voor de hele vloot. De check probeerde ook de drie soorten weg van de robotaxi's, een vloot zonder ongelukken, één enkele maand, en een maand met veel mijlen naast een maand met weinig."},
        },
    ),
    "expected_human": FunctionBox(
        name="expected_human",
        picture=expected_human_picture,
        function="expected_human",
        names={"np": np, "crash_rate": crash_rate, "MILLION": MILLION},
        start=_EH_START,
        solution=_EH,
        show=show_value,
        compare=same_outcome,
        visible=HUMAN_CASES[:1],
        hidden=HUMAN_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("rates-added", wrong=_EH_RATES,
                    en="`{call}` gives {got}, and it should give {want}: `np.sum(human_rates)` adds up the rates themselves, 4 + 2 + 1.2, as if they were crashes. How many crashes would people have on the robotaxis' miles?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `np.sum(human_rates)` telt de cijfers zelf op, 4 + 2 + 1,2, alsof dat ongelukken zijn. Hoeveel ongelukken zouden mensen hebben op de mijlen van de robotaxi's?"),
            Mistake("per-road", wrong=_EH_PER_ROAD,
                    en="`{call}` gives {got}, and it should give {want}: one number per kind of road, because `crashes` is still an array. How do you add up the crashes of all the roads into one number?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: één getal per soort weg, omdat `crashes` nog een array is. Hoe tel je de ongelukken van alle wegen op tot één getal?"),
            Mistake("mean", wrong=_EH_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: `np.mean(crashes)` gives the crashes of one kind of road on average, and they all happen in the same 10 million miles. Which function adds them up?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `np.mean(crashes)` geeft de ongelukken van één soort weg, gemiddeld, en alle ongelukken vallen in dezelfde 10 miljoen mijl. Welke functie telt alle ongelukken op?"),
            Mistake("per-one", wrong=_EH_ONE,
                    en="`{call}` gives {got}, and it should give {want}: dividing by `1` counts the rate of a million miles for every single mile. A rate counts crashes per million miles: what do the rates times the miles have to be divided by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: delen door `1` telt het cijfer van een miljoen mijl voor elke mijl apart. Een cijfer telt ongelukken per miljoen mijl: waardoor moet je de cijfers maal de mijlen delen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: what the rates times the miles are divided by, and all the crashes together.",
                      "nl": "Vervang de twee keer `...`: waardoor je de cijfers maal de mijlen deelt, en alle ongelukken samen."},
            "arguments": {"en": "The check calls `{call}`, with the rates of people and the miles of the robotaxis, and the `def` line of your function has another number of names between its parentheses. Can you keep `(human_rates, miles)`?",
                          "nl": "De check roept `{call}` aan, met de cijfers van mensen en de mijlen van de robotaxi's, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(human_rates, miles)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `crashes` divide by `MILLION`, and does the `return` line add up `crashes` with `np.sum`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt `crashes` door `MILLION`, en telt de `return`-regel `crashes` op met `np.sum`?"},
            "almost": {"en": "Right for `HUMAN_RATES` and `ROBOT_MILES`. But `{call}` gives {got}, and it should give {want}. Does your function use the `human_rates` and `miles` it gets?",
                       "nl": "Goed voor `HUMAN_RATES` en `ROBOT_MILES`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `human_rates` en `miles` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a rate. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een cijfer zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: on the robotaxis' roads, people would have 33.2 crashes in 10 million miles, 3.32 per million. The check also tried highways only (1.2), the same miles on each road (2.4), the roads people drive themselves (2.1), and two made-up kinds of road.",
                        "nl": "Goed: op de wegen van de robotaxi's zouden mensen 33,2 ongelukken hebben in 10 miljoen mijl, 3,32 per miljoen. De check probeerde ook alleen snelwegen (1,2), evenveel mijlen op elke weg (2,4), de wegen waar mensen zelf rijden (2,1), en twee verzonnen soorten weg."},
        },
    ),
}


CASES = [
    ("crash_rate", _CR_START, "empty", None),
    ("crash_rate", _CR, "correct", None),
    ("crash_rate", _CR_SWAPPED, "wrong", "swapped"),
    ("crash_rate", _CR_MILES, "wrong", "times-miles"),
    ("crash_rate", _CR_THOUSAND, "wrong", "thousand"),
    ("crash_rate", _cr(times="..."), "wrong", "dots-left"),
    ("crash_rate", "def crash_rate(crashes, miles):\n    return crashes * MILLION / miles\n", "correct", None),
    ("crash_rate", "def crash_rate(crashes, miles):\n    return crashes / (miles / 1_000_000)\n", "correct", None),
    ("crash_rate", "def crash_rate(crashes, miles):\n    return 2.5\n", "almost", None),
    ("fleet_rate", _FR_START, "empty", None),
    ("fleet_rate", _FR, "correct", None),
    ("fleet_rate", _FR_PER_MONTH, "wrong", "per-month"),
    ("fleet_rate", _FR_LAST, "wrong", "last-month"),
    ("fleet_rate", _FR_COUNT, "wrong", "count"),
    ("fleet_rate", _fr(miles="..."), "wrong", "dots-left"),
    ("fleet_rate", _fr("crashes.sum()", "sum(miles)"), "correct", None),
    ("fleet_rate", "def fleet_rate(crashes, miles):\n    return np.sum(crashes) / np.sum(miles) * 1_000_000\n", "correct", None),
    ("fleet_rate", "def fleet_rate(crashes, miles):\n    return 2.5\n", "almost", None),
    ("expected_human", _EH_START, "empty", None),
    ("expected_human", _EH, "correct", None),
    ("expected_human", _EH_RATES, "wrong", "rates-added"),
    ("expected_human", _EH_PER_ROAD, "wrong", "per-road"),
    ("expected_human", _EH_MEAN, "wrong", "mean"),
    ("expected_human", _EH_ONE, "wrong", "per-one"),
    ("expected_human", _eh(per="..."), "wrong", "dots-left"),
    ("expected_human", "def expected_human(human_rates, miles):\n"
                       "    return np.sum(human_rates * miles) / np.sum(miles)\n", "correct", None),
    ("expected_human", "def expected_human(human_rates, miles):\n    return 3.32\n", "almost", None),
]
