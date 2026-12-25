# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-challenges: races and tournaments with one task, the same rules and a score. The car that
got farthest in the desert race of 2004 (farthest), the cars of 2005 that count under the time limit (counted), and
the place of a run when points count first and time second (place). The figures of the idea, the slider over the time
limit, and the pictures of the learner's work."""
import contextlib
import html
import io
import math

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


# --- named values: the check's messages write them by name, the learner's code gets a plain copy -----------------------

class Named(list):
    """A list that the check's messages write by its name, such as RACE_2004. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return [copy.deepcopy(v, memo) for v in self]


# --- the races of the lesson ------------------------------------------------------------------------------------------
# DARPA Grand Challenge, 13 March 2004: 142 miles, a limit of 10 hours, nobody finished. The miles of each car are from
# DARPA's final report of 30 July 2004, here in the order of the alphabet.

COURSE_2004 = 142                   # miles
RACE_2004 = Named([("Digital Auto Drive", 6.0), ("Golem Group", 5.2), ("Red Team", 7.4), ("SciAutonics I", 0.75),
                   ("SciAutonics II", 6.7), ("Team Caltech", 1.3), ("Team CIMAR", 0.45), ("Team ENSCO", 0.2),
                   ("Team TerraMax", 1.2)], "RACE_2004")

# DARPA Grand Challenge, 8 October 2005: 132 miles, a limit of 10 hours. The five cars that reached the finish, in
# hours rounded to two decimals: 6:53:58, 7:04:50, 7:14:00, 7:30:16 (Stanford's release) and the unofficial 12:51 of
# TerraMax (Oshkosh), over the limit.

COURSE_2005 = 132                   # miles
LIMIT = 10                          # hours
TIMES_2005 = [(6, 53, 58), (7, 4, 50), (7, 14, 0), (7, 30, 16), (12, 51, 0)]
RACE_2005 = Named([("Stanford Racing Team", 6.9), ("Red Team", 7.08), ("Red Team Too", 7.23), ("Gray Team", 7.5),
                   ("Team TerraMax", 12.85)], "RACE_2005")
ROBOTS_2005 = ["Stanley", "Sandstorm", "H1ghlander", "Kat-5", "TerraMax"]

# DARPA Robotics Challenge Finals, 5 and 6 June 2015: a point for each of eight tasks, then the time. The three teams
# that scored all eight points, with their minutes: 44:28, 50:26 and 55:15.

DRC_2015 = Named([("Team KAIST", 8, 44.47), ("Team IHMC Robotics", 8, 50.43), ("Tartan Rescue", 8, 55.25)], "DRC_2015")
RUN = (8, 55.25)                    # the run of Tartan Rescue: third


def farthest(log):
    """The team that got farthest and its miles, from a list of (team, miles); the first of them on a tie."""
    best_team = None
    best_miles = -1
    for team, miles in log:
        if miles > best_miles:
            best_team = team
            best_miles = miles
    return best_team, best_miles


def counted(log, limit):
    """The teams of a list of (team, hours) that reached the finish within the time limit, in the order of the list."""
    teams = []
    for team, hours in log:
        if hours <= limit:
            teams.append(team)
    return teams


def place(points, minutes, results):
    """The place of a run with these points and minutes among results of (team, points, minutes): more points go
    first, and among the same points the shorter time."""
    ahead = 0
    for team, p, m in results:
        if p > points:
            ahead = ahead + 1
        if p == points and m < minutes:
            ahead = ahead + 1
    return ahead + 1


# --- the slider: the time limit of 2005 ---------------------------------------------------------------------------------

STOPS = tuple(range(6, 14))
START_LIMIT = 10


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    return {"farthest": farthest(RACE_2004), "share": round(100 * farthest(RACE_2004)[1] / COURSE_2004, 1),
            "counted": counted(RACE_2005, LIMIT), "all": counted(RACE_2005, 13), "seven": counted(RACE_2005, 7),
            "eight": counted(RACE_2005, 8), "place": place(*RUN, DRC_2015), "faster": place(9, 60.0, DRC_2015),
            "fewer": place(7, 30.0, DRC_2015), "hours": [round(h + m / 60 + s / 3600, 2) for h, m, s in TIMES_2005]}


def example_lines() -> list:
    """What the worked example prints: hours, minutes and seconds, the time in hours, and whether it is within 10."""
    out = []
    for h, m, s in TIMES_2005:
        hours = h + m / 60 + s / 3600
        out.append(f"{h} {m} {s} {round(hours, 2)} {hours <= 10}")
    return out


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




def _dot(x, y, r: float, filled: bool) -> str:
    style = "fill:var(--ea-ink-2)" if filled else "fill:none;stroke:var(--ea-ink-3);stroke-width:1.2"
    return f'<circle cx="{round(x, 1)}" cy="{round(y, 1)}" r="{r}" style="{style}"/>'


def _line(x0, y0, x1, y1, role: str = "ink-3", dashed: bool = False, width: float = 1) -> str:
    style = f"stroke:var(--ea-{role});stroke-width:{width}"
    style += ";stroke-dasharray:4 3" if dashed else ""
    return f'<path d="M{round(x0, 1)},{round(y0, 1)}L{round(x1, 1)},{round(y1, 1)}" style="{style}"/>'


def _hour_ticks(x0: float, y0: float, width: float, top: float, step: int, label: str) -> str:
    out = ""
    for h in range(0, int(top) + 1, step):
        x = x0 + width * h / top
        out += _line(x, y0, x, y0 + 4)
        out += _text(x, y0 + 16, num(h, "en"), 11, "ink-3", "middle")
    return out + _text(x0 + width, y0 + 30, label, 11, "ink-3", "end")


IDEA_TEXT = {
    "en": {"finished_alt": "Three DARPA races, one dot for each car: in 2004, none of the 15 cars that qualified reached the finish; in 2005, 5 of the 23 that started; in 2007, in city traffic, 6 of the 11 finalists.",
           "rows": ["2004, desert, 142 miles: 0 of 15 at the finish", "2005, desert, 132 miles: 5 of 23 at the finish",
                    "2007, city, about 60 miles: 6 of 11 at the finish"],
           "finished_key": "Filled: reached the finish. Open: stopped on the way. In 2004, the 15 cars that qualified; in 2005, the 23 that started; in 2007, the 11 finalists.",
           "robocup_alt": "A timeline of RoboCup from 1997 to 2050: the first RoboCup in Nagoya in 1997 with over 40 teams, a match in 2024 in which five people beat the champion robots 5 to 2, and the goal for 2050: a robot team that beats the World Cup winners.",
           "events": ["1997: first RoboCup, Nagoya, over 40 teams", "2024: people beat the robot champions 5–2",
                      "2050: the goal, beat the World Cup winners"],
           "robocup_key": "Filled: has happened. Open: the goal. In 2024, the winners of the Middle Size League played five RoboCup trustees."},
    "nl": {"finished_alt": "Drie races van DARPA, één stip per auto: in 2004 haalde geen van de 15 auto's met een plek in de race de finish; in 2005 haalden 5 van de 23 gestarte auto's de finish; in 2007, in stadsverkeer, 6 van de 11 finalisten.",
           "rows": ["2004, woestijn, 142 mijl: 0 van 15 bij de finish", "2005, woestijn, 132 mijl: 5 van 23 bij de finish",
                    "2007, stad, ongeveer 60 mijl: 6 van 11 bij de finish"],
           "finished_key": "Gevuld: bij de finish. Open: onderweg gestopt. In 2004 de 15 auto's met een plek in de race; in 2005 de 23 gestarte auto's; in 2007 de 11 finalisten.",
           "robocup_alt": "Een tijdlijn van RoboCup van 1997 tot 2050: de eerste RoboCup in Nagoya in 1997 met ruim 40 teams, een wedstrijd in 2024 waarin vijf mensen met 5–2 van de kampioensrobots wonnen, en het doel voor 2050: een robotteam dat de wereldkampioen verslaat.",
           "events": ["1997: eerste RoboCup, Nagoya, ruim 40 teams", "2024: mensen winnen met 5–2 van de robots",
                      "2050: het doel, de wereldkampioen verslaan"],
           "robocup_key": "Gevuld: gebeurd. Open: het doel. In 2024 speelden de winnaars van de Middle Size League tegen vijf bestuursleden van RoboCup."},
}

FINISHED = [(15, 0), (23, 5), (11, 6)]   # (cars, at the finish) in 2004, 2005 and 2007


def finished_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    body = ""
    for k, (label, (cars, done)) in enumerate(zip(w["rows"], FINISHED)):
        y = 6 + k * 42
        body += _text(10, y + 12, label, 11, "ink-2")
        for i in range(cars):
            body += _dot(16 + i * 12.6, y + 27, 4.5, i < done)
    return _svg(330, 6 + 3 * 42 + 2, w["finished_alt"], body) + _note(w["finished_key"])


def _year_x(year: float) -> float:
    return 16 + (year - 1995) / (2052 - 1995) * 298


def robocup_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    base = 84
    body = _line(_year_x(1995), base, _year_x(2052), base, "line", width=1.2)
    for year in range(2000, 2051, 10):
        x = _year_x(year)
        body += _line(x, base, x, base + 4)
        body += _text(x, base + 18, str(year), 11, "ink-3", "middle")
    for k, (year, label, anchor) in enumerate(((2050, w["events"][2], "end"), (1997, w["events"][0], "start"),
                                                (2024, w["events"][1], "middle"))):
        x, y = _year_x(year), 16 + k * 20
        body += _text({"start": 10, "middle": x, "end": x + 4}[anchor], y, label, 11, "ink-2", anchor)
        body += _line(x, y + 4, x, base - 6, "ink-3", dashed=True)
        body += _dot(x, base, 5, year < 2030)
    return _svg(330, base + 26, w["robocup_alt"], body) + _note(w["robocup_key"])


# --- the slider: the time limit of 2005 ---------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "a limit of {t} hours: {n} of 5 count", "hours": "hours to the finish",
           "alt": "The five cars that reached the finish of the desert race of 2005, with their hours, and a time limit of {t} hours: {n} of them count.",
           "key": "Filled: within the limit. Open: over the limit. Dashed: the limit.",
           "some": "**A limit of {t} hours**: {n} of the 5 cars that reached the finish {count}, and Stanley, the fastest, wins.",
           "one": "counts", "many": "count",
           "none": "**A limit of {t} hours**: none of the 5 cars counts, and nobody wins the prize, as in 2004."},
    "nl": {"title": "een limiet van {t} uur: {n} van 5 tellen mee", "hours": "uren tot de finish",
           "alt": "De vijf auto's bij de finish van de woestijnrace van 2005, met de uren van elke auto, en een tijdslimiet van {t} uur: {n} daarvan tellen mee.",
           "key": "Gevuld: binnen de limiet. Open: over de limiet. Gestreept: de limiet.",
           "some": "**Een limiet van {t} uur**: {n} van de 5 auto's bij de finish {count} mee, en Stanley wint als snelste.",
           "one": "telt", "many": "tellen",
           "none": "**Een limiet van {t} uur**: geen van de 5 auto's telt mee, en niemand wint de prijs, net als in 2004."},
}


def _limit(t) -> int:
    """The nearest stop of the slider; text, NaN and the like go to the stop the slider starts at."""
    try:
        t = float(t)
    except (TypeError, ValueError, OverflowError):
        t = START_LIMIT
    if not math.isfinite(t):
        t = START_LIMIT
    return min(STOPS, key=lambda s: abs(s - t))


def limit_said(t, lang: str) -> str:
    t = _limit(t)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    n = len(counted(RACE_2005, t))
    if n == 0:
        return w["none"].format(t=t)
    return w["some"].format(t=t, n=n, count=w["one"] if n == 1 else w["many"])


def limit_frame(t, lang: str) -> tuple:
    t = _limit(t)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    n = len(counted(RACE_2005, t))
    x0, width, top = 84, 230, 14
    body = _text(10, 16, w["title"].format(t=t, n=n), 12, "ink", weight="1")
    for k, ((team, hours), robot) in enumerate(zip(RACE_2005, ROBOTS_2005)):
        y = 28 + k * 22
        body += _text(x0 - 8, y + 13, robot, 11, "ink-2", "end")
        end = x0 + width * hours / top
        body += _box(x0, y + 3, end, y + 17, "ink-2" if hours <= t else "", "" if hours <= t else "ink-3")
    xl = x0 + width * t / top
    body += _line(xl, 24, xl, 28 + 5 * 22 + 2, "ink", dashed=True, width=1.4)
    body += _hour_ticks(x0, 28 + 5 * 22 + 4, width, top, 2, w["hours"])
    alt = w["alt"].format(t=t, n=n)
    return _svg(330, 28 + 5 * 22 + 40, alt, body) + _note(w["key"]), limit_said(t, lang)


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
        "farthest": {
            "title": "Your farthest car",
            "head": "The race of `RACE_2004`: the miles each car drove of the 142 (gray bars), the car your `farthest` picks (blue) and the car that got farthest (dashed).",
            "none": "Your function gives nothing yet: the car it picks shows here when it does.",
            "odd": "Your `farthest` gives {got}, and the race needs a team and its miles, such as `(\"Golem Group\", 5.2)`.",
            "same": "Your `farthest` gives `(\"Red Team\", 7.4)`: Sandstorm of the Red Team drove 7.4 of the 142 miles, about 5% of the course, then got stuck on a berm.",
            "other": "Your `farthest` gives {mine}, and the car that got farthest is the Red Team's, with 7.4 miles.",
            "miles": "miles of the 142"},
        "counted": {
            "title": "Your cars within the limit",
            "head": "The five cars of `RACE_2005` that reached the finish, with their hours (bars), the limit of 10 hours (dashed), and the teams your `counted` lists (blue).",
            "none": "Your function gives no list yet: your list shows here when it does.",
            "odd": "Your `counted` gives {got}, and the race needs a list of teams, such as `[\"Gray Team\"]`.",
            "same": "Your `counted` gives the four teams within 10 hours. Team TerraMax drove all 132 miles too, in about 12 hours and 51 minutes: over the limit, and without a prize.",
            "other": "Your `counted` gives {mine}, and within the 10 hours of `LIMIT`, four teams count: all but Team TerraMax.",
            "over": "over the limit", "missing": "not on your list", "hours": "hours to the finish"},
        "place": {
            "title": "Your place",
            "head": "The three teams of `DRC_2015` with all 8 points, by their minutes, the place your `place(8, 55.25, DRC_2015)` gives (blue) and the right place (dashed).",
            "none": "Your function gives no number yet: your place shows here when it does.",
            "odd": "Your `place` gives {got}, and the ranking needs a whole number, such as 2.",
            "same": "Your `place` gives 3: three teams scored all 8 points, and Tartan Rescue took the most time, 55 minutes and 15 seconds. With the same points, the shorter time goes first.",
            "other": "Your `place` gives {mine}, and the run of 8 points in 55.25 minutes comes third: two teams with 8 points were faster.",
            "row": "{k}. {team}: 8 points", "yours": "your place: {mine}", "run": "the run: 8 points in 55:15"},
    },
    "nl": {
        "farthest": {
            "title": "Jouw verste auto",
            "head": "De race van `RACE_2004`: de mijlen van elke auto van de 142 (grijze balken), de auto volgens jouw `farthest` (blauw) en de auto met de meeste mijlen (gestreept).",
            "none": "Je functie geeft nog niets: de gekozen auto verschijnt hier zodra je functie dat doet.",
            "odd": "Je `farthest` geeft {got}, en de race heeft een team met de mijlen nodig, zoals `(\"Golem Group\", 5.2)`.",
            "same": "Je `farthest` geeft `(\"Red Team\", 7.4)`: Sandstorm van het Red Team reed 7,4 van de 142 mijl, ongeveer 5% van de route, en kwam toen vast te zitten op een wal.",
            "other": "Je `farthest` geeft {mine}, en de auto met de meeste mijlen is van het Red Team, met 7,4 mijl.",
            "miles": "mijlen van de 142"},
        "counted": {
            "title": "Jouw auto's binnen de limiet",
            "head": "De vijf auto's van `RACE_2005` bij de finish, met de uren van elke auto (balken), de limiet van 10 uur (gestreept) en de teams op de lijst van jouw `counted` (blauw).",
            "none": "Je functie geeft nog geen lijst: je lijst verschijnt hier zodra je functie dat doet.",
            "odd": "Je `counted` geeft {got}, en de race heeft een lijst teams nodig, zoals `[\"Gray Team\"]`.",
            "same": "Je `counted` geeft de vier teams binnen 10 uur. Team TerraMax reed ook alle 132 mijl, in ongeveer 12 uur en 51 minuten: over de limiet, en zonder prijs.",
            "other": "Je `counted` geeft {mine}, en binnen de 10 uur van `LIMIT` tellen vier teams mee: alle teams behalve Team TerraMax.",
            "over": "over de limiet", "missing": "niet op je lijst", "hours": "uren tot de finish"},
        "place": {
            "title": "Jouw plaats",
            "head": "De drie teams van `DRC_2015` met alle 8 punten, op volgorde van minuten, de plaats volgens jouw `place(8, 55.25, DRC_2015)` (blauw) en de goede plaats (gestreept).",
            "none": "Je functie geeft nog geen getal: je plaats verschijnt hier zodra je functie dat doet.",
            "odd": "Je `place` geeft {got}, en de ranglijst heeft een heel getal nodig, zoals 2.",
            "same": "Je `place` geeft 3: drie teams haalden alle 8 punten, en Tartan Rescue deed er het langst over, 55 minuten en 15 seconden. Bij evenveel punten gaat de kortste tijd voor.",
            "other": "Je `place` geeft {mine}, en de poging met 8 punten in 55,25 minuten wordt derde: twee teams met 8 punten waren sneller.",
            "row": "{k}. {team}: 8 punten", "yours": "jouw plaats: {mine}", "run": "de poging: 8 punten in 55:15"},
    },
}

DRC_TIMES = ["44:28", "50:26", "55:15"]


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def _ticks(x0: float, y0: float, width: float, top: float, step: int, label: str, lang: str) -> str:
    out = ""
    for v in range(0, int(top) + 1, step):
        x = x0 + width * v / top
        out += _line(x, y0, x, y0 + 4)
        out += _text(x, y0 + 16, num(v, lang), 11, "ink-3", "middle")
    return out + _text(x0 + width, y0 + 30, label, 11, "ink-3", "end")


def farthest_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["farthest"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn([tuple(t) for t in RACE_2004]))
    if _failed(mine):
        return _empty(w)
    if not isinstance(mine, (list, tuple)) or len(mine) != 2:
        return _empty(w, w["odd"].format(got=show_value(mine)))
    want = farthest(RACE_2004)
    x0, width, top, row = 118, 170, 8, 18
    body = ""
    for k, (team, miles) in enumerate(RACE_2004):
        y = 6 + k * row
        body += _text(x0 - 8, y + 12, team, 11, "ink-2", "end")
        picked = isinstance(mine[0], str) and mine[0] == team
        body += _box(x0, y + 3, x0 + width * miles / top, y + 14, "pred" if picked else "ink-3")
        if team == want[0]:
            body += _box(x0 - 3, y + 0.5, x0 + width * miles / top + 3, y + 16.5, "", "ink-3", dashed=True)
        body += _text(x0 + width * miles / top + 6, y + 12, num(miles, lang), 11, "ink-3")
    body += _ticks(x0, 6 + len(RACE_2004) * row + 2, width, top, 2, w["miles"], lang)
    text_ = w["same"] if same_value(mine, want) else w["other"].format(mine=show_value(mine))
    height = 6 + len(RACE_2004) * row + 38
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, height, w["head"], body) + _note(text_), alt=w["head"])


def counted_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["counted"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn([tuple(t) for t in RACE_2005], LIMIT))
    if _failed(mine):
        return _empty(w)
    if not isinstance(mine, (list, tuple)) or len(mine) > 1000:
        return _empty(w, w["odd"].format(got=show_value(mine)))
    want = counted(RACE_2005, LIMIT)
    listed = {x for x in mine if isinstance(x, str)}
    x0, width, top, row = 124, 126, 16, 22
    body = ""
    for k, (team, hours) in enumerate(RACE_2005):
        y = 6 + k * row
        body += _text(x0 - 8, y + 14, team, 11, "ink-2", "end")
        end = x0 + width * hours / top
        body += _box(x0, y + 4, end, y + 17, "pred" if team in listed else "ink-3")
        if team in listed and team not in want:
            body += _text(326, y + 14, w["over"], 11, "loss", "end", weight="1")
        elif team in want and team not in listed:
            body += _text(326, y + 14, w["missing"], 11, "loss", "end", weight="1")
    xl = x0 + width * LIMIT / top
    body += _line(xl, 2, xl, 6 + len(RACE_2005) * row + 2, "ink-3", dashed=True, width=1.4)
    body += _ticks(x0, 6 + len(RACE_2005) * row + 4, width, top, 4, w["hours"], lang)
    text_ = w["same"] if same_value(mine, want) else w["other"].format(mine=show_value(mine))
    height = 6 + len(RACE_2005) * row + 40
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, height, w["head"], body) + _note(text_), alt=w["head"])


def place_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["place"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn(RUN[0], RUN[1], [tuple(t) for t in DRC_2015]))
    if _failed(mine):
        return _empty(w)
    if not _number(mine):
        return _empty(w, w["odd"].format(got=show_value(mine)))
    want = place(*RUN, DRC_2015)
    x0, width, top, row = 26, 236, 60, 38
    body = _text(10, 16, w["run"], 11, "ink-2")
    body += _text(320, 16, w["yours"].format(mine=show_value(mine).strip("`")), 11, "pred", "end", weight="1")
    for k, (team, p, m) in enumerate(DRC_2015):
        y = 26 + k * row
        if k + 1 == want:
            body += _box(4, y, 326, y + row - 4, "", "ink-3", dashed=True)
        if same_value(mine, k + 1):
            body += f'<rect x="7" y="{y + 3}" width="316" height="{row - 10}" style="fill:none;stroke:var(--ea-pred);stroke-width:2"/>'
        body += _text(12, y + 14, w["row"].format(k=k + 1, team=team), 11, "ink-2")
        body += _box(x0, y + 20, x0 + width * m / top, y + 29, "ink-3")
        body += _text(x0 + width * m / top + 5, y + 29, DRC_TIMES[k], 11, "ink-3")
    text_ = w["same"] if same_value(mine, want) else w["other"].format(mine=show_value(mine))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, 26 + 3 * row + 2, w["head"], body) + _note(text_),
                        alt=w["head"])



# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["farthest", "counted", "place", "shows"]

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
    if isinstance(v, Named):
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
    """A value the way code writes it, as code: `("Red Team", 7.4)`, `3`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


def _none_compared(e) -> bool:
    """`miles > best_team` with best_team still None."""
    return isinstance(e, TypeError) and "NoneType" in str(e)


def _str_compared(e) -> bool:
    """A number compared with the name of a team."""
    return isinstance(e, TypeError) and "'str'" in str(e)


# exercise 1: farthest, the car that got farthest in the race of 2004

FARTHEST_CASES = [(RACE_2004,), ([("A", 3.0), ("B", 3.0)],), ([("Solo", 0.5)],), ([("A", 0), ("B", 0)],),
                  ([("A", 1.5), ("B", 40.0), ("C", 12.25)],), ([("A", 132), ("B", 131.6), ("C", 132.0)],),
                  ([("A", 2), ("B", 5), ("C", 9)],)]
_F_START = ("def farthest(log):\n"
            "    # log: (team, miles) of each car, such as (\"Red Team\", 7.4)\n"
            "    best_team = None\n"
            "    best_miles = -1\n"
            "    for team, miles in log:\n"
            "        if miles > ...:\n"
            "            best_team = team\n"
            "            best_miles = ...\n"
            "    return best_team, best_miles\n")


def _f(beat: str = "best_miles", keep: str = "miles", how: str = ">") -> str:
    return _F_START.replace("        if miles > ...:\n", f"        if miles {how} {beat}:\n", 1).replace(
        "            best_miles = ...\n", f"            best_miles = {keep}\n", 1)


_F = _f()
_F_SELF = _f(beat="miles")
_F_NONE = _f(beat="best_team")
_F_KEPT = _f(keep="best_miles")
_F_TEAM = _f(keep="team")


# exercise 2: counted, the cars of 2005 that reached the finish within the time limit

COUNTED_CASES = [(RACE_2005, LIMIT), (RACE_2005, 7), (RACE_2005, 13), (RACE_2005, 6), ([("A", 2.0), ("B", 1.0)], 1.0),
                 ([], 5), ([("A", 3), ("B", 9.5), ("C", 4.25)], 4.25)]
_C_START = ("def counted(log, limit):\n"
            "    # log: (team, hours) of each car that reached the finish, such as (\"Gray Team\", 7.5)\n"
            "    teams = []\n"
            "    for team, hours in log:\n"
            "        if ... <= limit:\n"
            "            teams.append(...)\n"
            "    return teams\n")


def _c(within: str = "hours", item: str = "team") -> str:
    return _C_START.replace("        if ... <= limit:\n", f"        if {within} <= limit:\n", 1).replace(
        "            teams.append(...)\n", f"            teams.append({item})\n", 1)


_C = _c()
_C_SELF = _c(within="limit")
_C_TEAM = _c(within="team")
_C_HOURS = _c(item="hours")


# exercise 3: place, the place of a run when points count first and time second

PLACE_CASES = [(8, 55.25, DRC_2015), (8, 44.47, DRC_2015), (8, 50.43, DRC_2015), (7, 30.0, DRC_2015),
               (9, 60.0, DRC_2015), (8, 50.0, []),
               (5, 4.0, [("A", 5, 3.0), ("B", 5, 4.0), ("C", 6, 59.0), ("D", 4, 1.0)])]
_P_START = ("def place(points, minutes, results):\n"
            "    # results: (team, points, minutes) of each team, such as (\"Team KAIST\", 8, 44.47)\n"
            "    ahead = 0\n"
            "    for team, p, m in results:\n"
            "        if p > ...:\n"
            "            ahead = ahead + 1\n"
            "        if p == points and m < ...:\n"
            "            ahead = ahead + 1\n"
            "    return ahead + 1\n")


def _p(more: str = "points", time: str = "minutes", first: str = ">", second: str = "<") -> str:
    return _P_START.replace("        if p > ...:\n", f"        if p {first} {more}:\n", 1).replace(
        "        if p == points and m < ...:\n", f"        if p == points and m {second} {time}:\n", 1)


_P = _p()
_P_SELF = _p(time="m")
_P_SLOWER = _p(second=">")
_P_EQUAL = _p(second="<=")
_P_AT_LEAST = _p(first=">=")
_P_POINTS = _p(time="points")


EXERCISES = {
    "farthest": FunctionBox(
        name="farthest",
        picture=farthest_picture,
        function="farthest",
        names={},
        start=_F_START,
        solution=_F,
        show=show_value,
        compare=same_value,
        visible=FARTHEST_CASES[:1],
        hidden=FARTHEST_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("team-none", error=_none_compared,
                    en="With `{call}`, your function stops: `miles > best_team` compares the miles of a car with `best_team`, and `best_team` starts as `None`, which is not a number. Which name holds the most miles so far?",
                    nl="Met `{call}` stopt je functie: `miles > best_team` vergelijkt de mijlen van een auto met `best_team`, en `best_team` begint als `None`, en dat is geen getal. Welke naam bevat de meeste mijlen tot nu toe?"),
            Mistake("team-miles", error=_str_compared,
                    en="With `{call}`, your function stops: `best_miles = team` puts the name of a team in `best_miles`, and the next car then compares its miles with a name. What should `best_miles` remember of the car that is farthest so far?",
                    nl="Met `{call}` stopt je functie: `best_miles = team` zet de naam van een team in `best_miles`, en de volgende auto vergelijkt de eigen mijlen dan met een naam. Wat moet `best_miles` onthouden van de verste auto tot nu toe?"),
            Mistake("self", wrong=_F_SELF,
                    en="`{call}` gives {got}, and it should give {want}: `miles > miles` compares the miles of a car with the same miles, and a number is never bigger than itself, so your function picks no car. What does a car have to beat?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `miles > miles` vergelijkt de mijlen van een auto met dezelfde mijlen, en een getal is nooit groter dan zichzelf, en zo kiest je functie geen enkele auto. Wat moet een auto verslaan?"),
            Mistake("kept", wrong=_F_KEPT,
                    en="`{call}` gives {got}, and it should give {want}: `best_miles` stays -1, so every car beats it, and the last car of the log wins. What should `best_miles` hold once a car beats it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `best_miles` blijft -1, en elke auto komt verder, en zo wint de laatste auto van de lijst. Wat moet `best_miles` bevatten als een auto verder komt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: what the miles of a car have to beat, and what `best_miles` remembers.",
                      "nl": "Vervang de twee keer `...`: wat de mijlen van een auto moeten verslaan, en wat `best_miles` onthoudt."},
            "arguments": {"en": "The check calls `{call}`, with one race log, and the `def` line of your function has another number of names between its parentheses. Can you keep `(log)`?",
                          "nl": "De check roept `{call}` aan, met één lijst van een race, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(log)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does a car beat the farthest so far when its miles are bigger than `best_miles`, and does `best_miles` then take its miles?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Verslaat een auto de verste tot nu toe als de mijlen groter zijn dan `best_miles`, en krijgt `best_miles` dan de mijlen van de nieuwe verste auto?"},
            "almost": {"en": "Right for the race of `RACE_2004`. But `{call}` gives {got}, and it should give {want}. Does your function use the `log` it gets, and does the first car stay ahead on a tie?",
                       "nl": "Goed voor de race van `RACE_2004`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `log` uit de aanroep, en blijft bij gelijke mijlen de eerste auto bovenaan?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a team and its miles. Does it still end with `return best_team, best_miles`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een team met de mijlen zijn. Eindigt je functie nog met `return best_team, best_miles`?"},
            "correct": {"en": "Right: Sandstorm of the Red Team drove 7.4 of the 142 miles, about 5% of the course, and no car reached the finish. The check also tried a tie, in which the first car stays ahead, a race of one car, cars that all stopped at 0 miles, and a longer race.",
                        "nl": "Goed: Sandstorm van het Red Team reed 7,4 van de 142 mijl, ongeveer 5% van de route, en geen enkele auto haalde de finish. De check probeerde ook een gelijke stand met de eerste auto bovenaan, een race met één auto, auto's met allemaal 0 mijl en een langere race."},
        },
    ),
    "counted": FunctionBox(
        name="counted",
        picture=counted_picture,
        function="counted",
        names={},
        start=_C_START,
        solution=_C,
        show=show_value,
        compare=same_value,
        visible=COUNTED_CASES[:1],
        hidden=COUNTED_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("team-compare", error=_str_compared,
                    en="With `{call}`, your function stops: `team <= limit` compares the name of a team with a number of hours. Which name holds the hours of the car?",
                    nl="Met `{call}` stopt je functie: `team <= limit` vergelijkt de naam van een team met een aantal uren. Welke naam bevat de uren van de auto?"),
            Mistake("limit-self", wrong=_C_SELF,
                    en="`{call}` gives {got}, and it should give {want}: `limit <= limit` compares the limit with itself, which always holds, so Team TerraMax counts with its 12.85 hours. What has to be within the limit?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `limit <= limit` vergelijkt de limiet met zichzelf, en dat klopt altijd, en zo telt Team TerraMax mee met 12,85 uur. Wat moet binnen de limiet blijven?"),
            Mistake("hours-listed", wrong=_C_HOURS,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the hours of the cars within the limit, and the list should say which teams count. What goes in the list for each car within the limit?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de uren van de auto's binnen de limiet, en de lijst moet zeggen welke teams meetellen. Wat komt er voor elke auto binnen de limiet in de lijst?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: what has to be within the limit, and what goes on the list.",
                      "nl": "Vervang de twee keer `...`: wat binnen de limiet moet blijven, en wat er op de lijst komt."},
            "arguments": {"en": "The check calls `{call}`, with a race log and a time limit, and the `def` line of your function has another number of names between its parentheses. Can you keep `(log, limit)`?",
                          "nl": "De check roept `{call}` aan, met de lijst van een race en een tijdslimiet, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(log, limit)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does a team go on the list when its hours are at most `limit`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Komt een team op de lijst als de uren van het team hoogstens `limit` zijn?"},
            "almost": {"en": "Right for `RACE_2005` with a limit of 10 hours. But `{call}` gives {got}, and it should give {want}. Does your function use the `log` and `limit` it gets, and does a car exactly at the limit count?",
                       "nl": "Goed voor `RACE_2005` met een limiet van 10 uur. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `log` en `limit` uit de aanroep, en telt een auto precies op de limiet mee?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of teams. Does it still end with `return teams`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst teams zijn. Eindigt je functie nog met `return teams`?"},
            "correct": {"en": "Right: four of the five cars that reached the finish count, with Stanley the fastest in 6 hours and 54 minutes. Team TerraMax drove the whole course too, and its 12 hours and 51 minutes were over the limit. The check also tried limits of 6, 7 and 13 hours, a car exactly at the limit, and an empty log.",
                        "nl": "Goed: vier van de vijf auto's bij de finish tellen mee, met Stanley als snelste in 6 uur en 54 minuten. Team TerraMax reed ook de hele route, in 12 uur en 51 minuten: over de limiet. De check probeerde ook limieten van 6, 7 en 13 uur, een auto precies op de limiet en een lege lijst."},
        },
    ),
    "place": FunctionBox(
        name="place",
        picture=place_picture,
        function="place",
        names={},
        start=_P_START,
        solution=_P,
        show=show_value,
        compare=same_value,
        visible=PLACE_CASES[:1],
        hidden=PLACE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("self-time", wrong=_P_SELF,
                    en="`{call}` gives {got}, and it should give {want}: `m < m` compares the minutes of a team with the same minutes, and a number is never smaller than itself, so no team with 8 points counts as faster. Which minutes does each team have to beat?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `m < m` vergelijkt de minuten van een team met dezelfde minuten, en een getal is nooit kleiner dan zichzelf, en zo telt geen enkel team met 8 punten als sneller. Welke minuten moet elk team verslaan?"),
            Mistake("slower", wrong=_P_SLOWER,
                    en="`{call}` gives {got}, and it should give {want}: with `m > minutes`, the teams with more minutes go ahead, and in a race the shorter time wins. Which teams with 8 points are ahead of a run of 55.25 minutes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `m > minutes` gaan de teams met meer minuten voor, en in een race wint de kortste tijd. Welke teams met 8 punten staan hoger dan een poging van 55,25 minuten?"),
            Mistake("or-equal", wrong=_P_EQUAL,
                    en="`{call}` gives {got}, and it should give {want}: with `m <= minutes`, the run counts itself as ahead, since the 55.25 minutes of Tartan Rescue are in `DRC_2015` too. Does a team with the same points and the same time go ahead?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `m <= minutes` telt de poging zichzelf mee als sneller, want de 55,25 minuten van Tartan Rescue staan ook in `DRC_2015`. Gaat een team met dezelfde punten en dezelfde tijd voor?"),
            Mistake("at-least", wrong=_P_AT_LEAST,
                    en="`{call}` gives {got}, and it should give {want}: with `p >= points`, every team with the same points goes ahead whatever its time, and the faster ones count twice. Which teams go ahead on points alone?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `p >= points` gaat elk team met evenveel punten voor, ongeacht de tijd, en de snellere teams tellen dubbel. Welke teams gaan voor op punten alleen?"),
            Mistake("points-time", wrong=_P_POINTS,
                    en="`{call}` gives {got}, and it should give {want}: `m < points` compares the minutes of a team with the points of the run. Which number of the run do the minutes of a team have to beat?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `m < points` vergelijkt de minuten van een team met de punten van de poging. Welk getal van de poging moeten de minuten van een team verslaan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: what a team needs more of to go ahead on points, and what its minutes have to beat when the points are the same.",
                      "nl": "Vervang de twee keer `...`: waar een team meer van nodig heeft om op punten voor te gaan, en wat de minuten van een team moeten verslaan bij evenveel punten."},
            "arguments": {"en": "The check calls `{call}`, with the points and the minutes of a run and the results, and the `def` line of your function has another number of names between its parentheses. Can you keep `(points, minutes, results)`?",
                          "nl": "De check roept `{call}` aan, met de punten en de minuten van een poging en de uitslagen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(points, minutes, results)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does a team go ahead with more points, or with the same points and fewer minutes?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat een team voor met meer punten, of met evenveel punten en minder minuten?"},
            "almost": {"en": "Right for the run of Tartan Rescue. But `{call}` gives {got}, and it should give {want}. Does your function use the `points`, `minutes` and `results` it gets, with points first and time second?",
                       "nl": "Goed voor de poging van Tartan Rescue. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `points`, `minutes` en `results` uit de aanroep, met eerst de punten en dan de tijd?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a place. Does it still end with `return ahead + 1`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een plaats zijn. Eindigt je functie nog met `return ahead + 1`?"},
            "correct": {"en": "Right: three teams scored all 8 points, and with the same points, the time decides: Team KAIST first in 44 minutes and 28 seconds, IHMC second, Tartan Rescue third in 55 minutes and 15 seconds. The check also tried the run of each team, a run with fewer points and a shorter time, which comes fourth, a run with more points and a longer time, which comes first, and no results at all.",
                        "nl": "Goed: drie teams haalden alle 8 punten, en bij evenveel punten beslist de tijd: Team KAIST eerste in 44 minuten en 28 seconden, IHMC tweede, Tartan Rescue derde in 55 minuten en 15 seconden. De check probeerde ook de poging van elk team, een poging met minder punten en een kortere tijd (vierde), een poging met meer punten en een langere tijd (eerste) en helemaal geen uitslagen."},
        },
    ),
}


CASES = [
    ("farthest", _F_START, "empty", None),
    ("farthest", _F, "correct", None),
    ("farthest", _F_NONE, "error", "team-none"),
    ("farthest", _F_TEAM, "error", "team-miles"),
    ("farthest", _F_SELF, "wrong", "self"),
    ("farthest", _F_KEPT, "wrong", "kept"),
    ("farthest", _f(keep="..."), "wrong", "dots-left"),
    ("farthest", "def farthest(log):\n"
                 "    best = log[0]\n"
                 "    for car in log:\n"
                 "        if car[1] > best[1]:\n"
                 "            best = car\n"
                 "    return best\n", "correct", None),
    ("farthest", _f(how=">="), "almost", None),
    ("farthest", "def farthest(log):\n    return (\"Red Team\", 7.4)\n", "almost", None),
    ("counted", _C_START, "empty", None),
    ("counted", _C, "correct", None),
    ("counted", _C_TEAM, "error", "team-compare"),
    ("counted", _C_SELF, "wrong", "limit-self"),
    ("counted", _C_HOURS, "wrong", "hours-listed"),
    ("counted", _c(item="..."), "wrong", "dots-left"),
    ("counted", "def counted(log, limit):\n"
                "    return [team for team, hours in log if hours <= limit]\n", "correct", None),
    ("counted", "def counted(log, limit):\n"
                "    return [\"Stanford Racing Team\", \"Red Team\", \"Red Team Too\", \"Gray Team\"]\n", "almost", None),
    ("place", _P_START, "empty", None),
    ("place", _P, "correct", None),
    ("place", _P_SELF, "wrong", "self-time"),
    ("place", _P_SLOWER, "wrong", "slower"),
    ("place", _P_EQUAL, "wrong", "or-equal"),
    ("place", _P_AT_LEAST, "wrong", "at-least"),
    ("place", _P_POINTS, "wrong", "points-time"),
    ("place", _p(time="..."), "wrong", "dots-left"),
    ("place", "def place(points, minutes, results):\n"
              "    return 1 + len([t for t in results if (t[1], -t[2]) > (points, -minutes)])\n", "correct", None),
    ("place", "def place(points, minutes, results):\n    return 3\n", "almost", None),
]
