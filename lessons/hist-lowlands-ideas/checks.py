# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-lowlands-ideas: three ideas AI uses that came from the Netherlands and Belgium. Dijkstra's
shortest paths (designed in Amsterdam in 1956, published in 1959), ant colony optimization (ant experiments of
biologists of the Université Libre de Bruxelles in 1989 and 1990, Dorigo's Ant System in a PhD thesis of 1992 in
Milan, developed further at IRIDIA in Brussels) and ProbLog (KU Leuven, 2007). The learner lets 20 simulated ants
choose between a short and a long route: chance gives the chance of the short route from the pheromone on both, and
update lets the pheromone evaporate and adds what the ants lay, 1 divided by the length of their route for each ant.
The pictures run the lesson's 40 rounds with the learner's function. And a choice about what a ProbLog fact says.

Sources, read on 29 November 2026: CWI, a portrait of E.W. Dijkstra (café terrace, twenty
minutes, the ARMAC presentation of 1956, the Mathematisch Centrum 1952 to 1962, the paper of 1959); Wikipedia,
Dijkstra's algorithm (the interview quotes, 64 cities, Numerische Mathematik 1, 269-271); dblp, Hart, Nilsson and
Raphael (1968) for A*; Dorigo, Birattari and Stützle, "Ant Colony Optimization", IEEE Computational Intelligence
Magazine (November 2006), for pheromone, the double bridge experiments of Deneubourg and of Goss and colleagues, and
evaporation; Goss, Aron, Deneubourg and Pasteels, Naturwissenschaften 76 (1989); Deneubourg, Aron, Goss and Pasteels,
Journal of Insect Behavior 3 (1990); Aron, Beckers, Deneubourg and Pasteels, Insectes Sociaux 40 (1993), for the
affiliation with the Université Libre de Bruxelles; Plus magazine, "The power of ants" (2019), for a route twice as
long; IRIDIA, "About Ant Colony Optimization" (Ant System in Dorigo's PhD thesis of 1992 at the Politecnico di Milano,
the traveling salesman problem, the general method of Dorigo, Di Caro and Gambardella in 1999); De Raedt, Kimmig and
Toivonen, IJCAI 2007, and Wikipedia, ProbLog. The map, the lengths and the simulation are course-made. Every value a
learner's code gives back is shown through html.escape."""
import heapq
import html

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-lowlands-ideas"
LANGS = ("en", "nl")

# ======== the map for Dijkstra's algorithm ================================================================================

# a small map with made-up road lengths; every road goes both ways
ROADS = {
    "A": {"B": 4, "C": 1},
    "B": {"A": 4, "C": 2, "D": 1},
    "C": {"A": 1, "B": 2, "D": 5},
    "D": {"B": 1, "C": 5, "E": 3},
    "E": {"D": 3},
}


def dijkstra(roads: dict, start: str) -> list:
    """The places in the order Dijkstra's algorithm finishes them: (place, distance from start, place before it)."""
    queue = [(0, start, "")]
    finished = []
    seen = set()
    while queue:
        distance, place, before = heapq.heappop(queue)
        if place in seen:
            continue
        seen.add(place)
        finished.append((place, distance, before))
        for other in roads[place]:
            if other not in seen:
                heapq.heappush(queue, (distance + roads[place][other], other, place))
    return finished


def steps(roads: dict, start: str) -> dict:
    """How many roads the path with the fewest roads takes to each place, as breadth-first search counts."""
    count = {start: 0}
    frontier = [start]
    while frontier:
        nxt = []
        for place in frontier:
            for other in roads[place]:
                if other not in count:
                    count[other] = count[place] + 1
                    nxt.append(other)
        frontier = nxt
    return count


# ======== the ants ========================================================================================================

LENGTHS = {"short": 1, "long": 2}   # the long route is twice as long
ANTS = 20                           # ants in each round
ROUNDS = 40
RHO = 0.1                           # the evaporation rate: each round, every route loses a tenth of its pheromone
SEED = 7
START = {"short": 1.0, "long": 1.0}


def chance(pheromone: dict) -> float:
    total = pheromone["short"] + pheromone["long"]
    return pheromone["short"] / total


def update(pheromone: dict, ants: dict, lengths: dict, rho: float) -> dict:
    new = {}
    for route in pheromone:
        new[route] = (1 - rho) * pheromone[route] + ants[route] / lengths[route]
    return new


def choose(rng, p: float, n: int) -> int:
    """How many of n ants take the short route, when each takes it with chance p."""
    return int(np.sum(rng.random(size=n) < p))


def evaporated(pheromone: dict, rho: float) -> dict:
    """What is left of the pheromone on each route after one round of evaporation."""
    return {route: (1 - rho) * pheromone[route] for route in pheromone}


def laid(ants: dict, lengths: dict) -> dict:
    """The pheromone the ants lay in one round: for each ant, 1 divided by the length of its route."""
    return {route: ants[route] / lengths[route] for route in ants}


def simulate(chance_fn=chance, update_fn=update, rho: float = RHO, rounds: int = ROUNDS, seed: int = SEED) -> tuple:
    """The lesson's run: how many of the ANTS ants take the short route in each round, and the pheromone at the end."""
    rng = np.random.default_rng(seed)
    pheromone = dict(START)
    counts = []
    for _ in range(rounds):
        on_short = choose(rng, chance_fn(dict(pheromone)), ANTS)
        counts.append(on_short)
        pheromone = update_fn(dict(pheromone), {"short": on_short, "long": ANTS - on_short}, dict(LENGTHS), rho)
    return counts, pheromone


def settled(counts: list, at_least: int = 18) -> int:
    """The first round from which at least `at_least` ants take the short route in every round."""
    for k in range(len(counts)):
        if min(counts[k:]) >= at_least:
            return k + 1
    return 0


def numbers() -> dict:
    counts, pheromone = simulate()
    still, still_end = simulate(rho=0.0)
    order = dijkstra(ROADS, "A")
    return {"counts": counts, "first": counts[0], "last": counts[-1], "settled": settled(counts),
            "end": {route: round(pheromone[route], 1) for route in pheromone},
            "no_evaporation": {"last": still[-1], "mean_last_10": sum(still[-10:]) / 10,
                               "end": {route: round(still_end[route], 1) for route in still_end}},
            "with_evaporation_mean_last_10": sum(counts[-10:]) / 10,
            "order": [(place, distance) for place, distance, _ in order],
            "before": {place: before for place, _, before in order},
            "steps": steps(ROADS, "A")}


# ======== the pictures ====================================================================================================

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


def _path(points: list, stroke: str, width: float, dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    d = " ".join(f"{'M' if k == 0 else 'L'}{x:.1f} {y:.1f}" for k, (x, y) in enumerate(points))
    return (f'<path d="{d}" style="fill:none;stroke:{stroke};stroke-width:{width:.1f};stroke-linejoin:round;'
            f'stroke-linecap:round{dashed}"/>')


def _circle(x: float, y: float, r: float, fill: str = "var(--ea-page)", stroke: str = "var(--ea-ink)",
            width: float = 1.4) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="fill:{fill};stroke:{stroke};stroke-width:{width}"/>'


def _num(x: float, lang: str, digits: int = 1) -> str:
    """A number with `digits` decimals, with a decimal comma in Dutch."""
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


IDEA_TEXT = {
    "en": {"round": "Round {k}: {n} of {ants} ants take the short route", "nest": "nest", "food": "food",
           "short": "short, length 1", "long": "long, length 2",
           "alt": "Two drawings of a nest and food joined by a short route and a long route twice as long. In round 1, "
                  "8 of the 20 ants take the short route, and both routes have the same amount of pheromone. In "
                  "round 40, all 20 ants take the short route: it has a thick layer of pheromone, and the long route "
                  "almost none."},
    "nl": {"round": "Ronde {k}: {n} van de {ants} mieren nemen de korte route", "nest": "nest", "food": "voedsel",
           "short": "kort, lengte 1", "long": "lang, lengte 2",
           "alt": "Twee tekeningen van een nest en voedsel, verbonden door een korte route en een lange route van "
                  "dubbele lengte. In ronde 1 nemen 8 van de 20 mieren de korte route, en beide routes hebben "
                  "even veel feromoon. In ronde 40 nemen alle 20 mieren de korte route: daar ligt een "
                  "flinke hoeveelheid feromoon, en op de lange route bijna niets."},
}


def _bridge(base: float, pheromone: dict, title: str, w: dict) -> list:
    """One drawing: the nest at the left, the food at the right, the two routes as thick as their share of pheromone."""
    nest, food = 50, 284
    top = base - 38
    total = pheromone["short"] + pheromone["long"]
    parts = [_t(4, base - 58, title, 11, 600, "var(--ea-ink)")]
    parts.append(_path([(nest, base), (food, base)], "var(--ea-param)", 1 + 9 * pheromone["short"] / total))
    parts.append(_path([(nest, base), (nest + 40, top), (food - 40, top), (food, base)], "var(--ea-param)",
                       1 + 9 * pheromone["long"] / total))
    parts += [_t((nest + food) / 2, top - 7, w["long"], 10.5, 400, "var(--ea-ink-2)", "middle"),
              _t((nest + food) / 2, base + 18, w["short"], 10.5, 400, "var(--ea-ink-2)", "middle")]
    for x, label in ((nest, w["nest"]), (food, w["food"])):
        parts += [_circle(x, base, 11), _t(x, base + 28, label, 10.5, 600, "var(--ea-ink)", "middle")]
    return parts


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    counts, end = simulate()
    parts = _bridge(74, START, w["round"].format(k=1, n=counts[0], ants=ANTS), w)
    parts += _bridge(180, end, w["round"].format(k=ROUNDS, n=counts[-1], ants=ANTS), w)
    return _svg(216, w["alt"], parts)


MAP_TEXT = {
    "en": {"alt": "A small map with five places, A to E, and made-up road lengths: A to B 4, A to C 1, C to B 2, B to D "
                  "1, C to D 5 and D to E 3. Under each place, its distance from A as Dijkstra's algorithm finds it: A "
                  "0, C 1, B 3, D 4, E 7. The roads of the shortest paths are drawn thick: A to C, C to B, B to D and "
                  "D to E."},
    "nl": {"alt": "Een kleine kaart met vijf plaatsen, A tot en met E, en verzonnen lengtes van de wegen: A naar B 4, A "
                  "naar C 1, C naar B 2, B naar D 1, C naar D 5 en D naar E 3. Bij elke plaats de afstand vanaf A "
                  "zoals het algoritme van Dijkstra de afstand vindt: A 0, C 1, B 3, D 4, E 7. De wegen van de kortste paden "
                  "zijn dik getekend: A naar C, C naar B, B naar D en D naar E."},
}

_PLACES = {"A": (30, 72), "B": (130, 32), "C": (130, 112), "D": (230, 72), "E": (306, 72)}
# where the length of each road is written, and where the distance of each place
_ROAD_LABELS = {("A", "B"): (72, 44), ("A", "C"): (72, 108), ("B", "C"): (140, 76), ("B", "D"): (188, 44),
                ("C", "D"): (188, 108), ("D", "E"): (268, 64)}
_DISTANCE_AT = {"A": (30, 100), "B": (130, 15), "C": (130, 140), "D": (230, 100), "E": (306, 100)}


def map_picture(lang: str) -> str:
    w = MAP_TEXT[_lang(lang)]
    order = dijkstra(ROADS, "A")
    tree = {tuple(sorted((place, before))) for place, _, before in order if before}
    parts = []
    for (a, b), (lx, ly) in _ROAD_LABELS.items():
        (x1, y1), (x2, y2) = _PLACES[a], _PLACES[b]
        if (a, b) in tree:
            parts.append(_line(x1, y1, x2, y2, "var(--ea-ink)", 2.4))
        else:
            parts.append(_line(x1, y1, x2, y2, "var(--ea-ink-3)", 1.2, "4 3"))
        parts.append(_t(lx, ly, str(ROADS[a][b]), 10.5, 400, "var(--ea-ink-2)", "middle"))
    for place, distance, _ in order:
        x, y = _PLACES[place]
        parts += [_circle(x, y, 11), _t(x, y + 4, place, 11.5, 600, "var(--ea-ink)", "middle")]
        dx, dy = _DISTANCE_AT[place]
        parts.append(_t(dx, dy, str(distance), 11.5, 700, "var(--ea-data-text)", "middle"))
    return _svg(150, w["alt"], parts)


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


class _NoAnswer(Exception):
    """The learner's function gave something that is not a chance, or not a pheromone for both routes."""


def _is_number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _checked_chance(fn):
    def wrapped(pheromone):
        p = fn(pheromone)
        if not _is_number(p) or not 0 <= p <= 1:   # NaN fails the comparison too
            raise _NoAnswer
        return p
    return wrapped


def _checked_update(fn):
    def wrapped(pheromone, ants, lengths, rho):
        new = fn(pheromone, ants, lengths, rho)
        if type(new) is not dict or set(new) != {"short", "long"}:
            raise _NoAnswer
        if not all(_is_number(v) and 0 <= v < 1e12 for v in new.values()) or new["short"] + new["long"] <= 0:
            raise _NoAnswer
        return {"short": float(new["short"]), "long": float(new["long"])}
    return wrapped


YOURS_TEXT = {
    "en": {
        "chance": {
            "title": "Your ants",
            "intro": "The lesson's run of 40 rounds, with your `chance` and the course's update: how many of the 20 ants take the short route in each round.",
            "none": "Your `chance` does not give back a number from 0 to 1 in every round yet: the picture appears when it does.",
            "right": "Your chances are the same as the course's. In round 1, only {first} of the 20 ants took the short route, by chance; from round {settled} on, at least 18 do in every round, and in round 40, {last} of them do.",
            "off": "With your `chance`, {mine} of the 20 ants take the short route in round 40, and with the course's, {course}.",
            "alt": "A line chart of the rounds 1 to 40: how many of the 20 ants take the short route in each round, with your function, beside a dashed line for the course's.",
        },
        "update": {
            "title": "Your colony",
            "intro": "The lesson's run of 40 rounds, with the course's chance and your `update`: how many of the 20 ants take the short route in each round.",
            "none": "Your `update` does not give back a pheromone of zero or more for both routes yet: the picture appears when it does.",
            "right": "Your update is the same as the course's. After 40 rounds, the short route has {short} pheromone and the long route {long}: what the long route got in the first rounds has evaporated.",
            "off": "With your `update`, {mine} of the 20 ants take the short route in round 40, and with the course's, {course}; the pheromone ends at {short} on the short route and {long} on the long one.",
            "alt": "A line chart of the rounds 1 to 40: how many of the 20 ants take the short route in each round, with your function, beside a dashed line for the course's.",
        },
        "legend": {"yours": "your ants", "course": "the course's", "rounds": "round", "ants": "ants"},
    },
    "nl": {
        "chance": {
            "title": "Jouw mieren",
            "intro": "De run van de les, 40 rondes, met jouw `chance` en de update van de course: hoeveel van de 20 mieren elke ronde de korte route nemen.",
            "none": "Je `chance` geeft nog niet elke ronde een getal van 0 tot 1 terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je kansen zijn gelijk aan de kansen van de course. In ronde 1 nam door toeval een minderheid de korte route: {first} van de 20 mieren; vanaf ronde {settled} doen elke ronde minstens 18 mieren dat, en in ronde 40 zijn het er {last}.",
            "off": "Met jouw `chance` nemen {mine} van de 20 mieren de korte route in ronde 40, en met de functie van de course {course}.",
            "alt": "Een lijngrafiek van de rondes 1 tot en met 40: hoeveel van de 20 mieren elke ronde de korte route nemen, met jouw functie, naast een gestippelde lijn voor de functie van de course.",
        },
        "update": {
            "title": "Jouw kolonie",
            "intro": "De run van de les, 40 rondes, met de kans van de course en jouw `update`: hoeveel van de 20 mieren elke ronde de korte route nemen.",
            "none": "Je `update` geeft nog niet voor beide routes een hoeveelheid feromoon van nul of meer terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je update doet hetzelfde als de update van de course. Na 40 rondes ligt er {short} feromoon op de korte route en {long} op de lange: wat de lange route in de eerste rondes kreeg, is verdampt.",
            "off": "Met jouw `update` nemen {mine} van de 20 mieren de korte route in ronde 40, en met de functie van de course {course}; het feromoon eindigt op {short} op de korte route en {long} op de lange.",
            "alt": "Een lijngrafiek van de rondes 1 tot en met 40: hoeveel van de 20 mieren elke ronde de korte route nemen, met jouw functie, naast een gestippelde lijn voor de functie van de course.",
        },
        "legend": {"yours": "jouw mieren", "course": "van de course", "rounds": "ronde", "ants": "mieren"},
    },
}

_X0, _X1 = 40, 318      # rounds 1 and 40
_Y0, _Y1 = 132, 38      # 0 and 20 ants


def _chart(mine: list, course: list, lang: str, alt: str) -> str:
    leg = YOURS_TEXT[lang]["legend"]

    def x_of(k: int) -> float:
        return _X0 + (k - 1) * (_X1 - _X0) / (ROUNDS - 1)

    def y_of(n: float) -> float:
        return _Y0 + n * (_Y1 - _Y0) / ANTS

    parts = []
    for n in (0, 10, 20):
        parts += [_line(_X0, y_of(n), _X1, y_of(n), "var(--ea-line)", 1),
                  _t(_X0 - 6, y_of(n) + 4, str(n), 10.5, 400, "var(--ea-ink-2)", "end")]
    for k in (1, 10, 20, 30, 40):
        parts.append(_t(x_of(k), _Y0 + 16, str(k), 10.5, 400, "var(--ea-ink-2)", "middle"))
    parts += [_t(_X1, _Y0 + 30, leg["rounds"], 10.5, 400, "var(--ea-ink-2)", "end"),
              _t(_X0 - 6, _Y1 - 12, leg["ants"], 10.5, 400, "var(--ea-ink-2)", "end")]
    parts.append(_path([(x_of(k + 1), y_of(n)) for k, n in enumerate(mine)], "var(--ea-param)", 2.2))
    parts.append(_path([(x_of(k + 1), y_of(n)) for k, n in enumerate(course)], "var(--ea-ink-3)", 1.4, "4 3"))
    # the legend, at the top
    parts += [_line(_X0 + 4, 14, _X0 + 22, 14, "var(--ea-param)", 2.2),
              _t(_X0 + 28, 18, leg["yours"], 10.5, 600, "var(--ea-ink)"),
              _line(_X0 + 132, 14, _X0 + 150, 14, "var(--ea-ink-3)", 1.4, "4 3"),
              _t(_X0 + 156, 18, leg["course"], 10.5, 400, "var(--ea-ink-2)")]
    return _svg(172, alt, parts)


def _picture(seen, kind: str) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang][kind]
    fn = _fn(seen)
    if fn is None:
        got = _STOPPED
    elif kind == "chance":
        got = _call(lambda: simulate(chance_fn=_checked_chance(fn)))
    else:
        got = _call(lambda: simulate(update_fn=_checked_update(fn)))
    if got is _STOPPED:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    mine, end = got
    course, course_end = simulate()
    svg = _chart(mine, course, lang, w["alt"])
    if mine == course and all(abs(end[r] - course_end[r]) < 1e-6 * (1 + course_end[r]) for r in end):
        said = _note(w["right"].format(first=course[0], settled=settled(course), last=course[-1],
                                       short=_num(course_end["short"], lang), long=_num(course_end["long"], lang)))
    else:
        said = _note(w["off"].format(mine=mine[-1], course=course[-1], short=_num(end["short"], lang),
                                     long=_num(end["long"], lang)), _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def chance_picture(seen) -> str:
    return _picture(seen, "chance")


def update_picture(seen) -> str:
    return _picture(seen, "update")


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

# exercise 1: chance
_C_HEAD = ("def chance(pheromone):\n"
           "    total = pheromone[\"short\"] + pheromone[\"long\"]\n")


def _c(fill: str) -> str:
    return _C_HEAD + f"    return {fill}\n"


_C_START = _c("...")
_C = _c("pheromone[\"short\"] / total")
_C_LONG = _c("pheromone[\"long\"] / total")
_C_FLIP = _c("total / pheromone[\"short\"]")
_C_RATIO = _c("pheromone[\"short\"] / pheromone[\"long\"]")
_C_PERCENT = _c("100 * pheromone[\"short\"] / total")

# exercise 2: update
_U_HEAD = ("def update(pheromone, ants, lengths, rho):\n"
           "    new = {}\n"
           "    for route in pheromone:\n")


def _u(fill: str) -> str:
    return _U_HEAD + f"        new[route] = {fill}\n" + "    return new\n"


_U_START = _u("...")
_U = _u("(1 - rho) * pheromone[route] + ants[route] / lengths[route]")
_U_KEEP_ALL = _u("pheromone[route] + ants[route] / lengths[route]")
_U_KEEP_RHO = _u("rho * pheromone[route] + ants[route] / lengths[route]")
_U_TIMES = _u("(1 - rho) * pheromone[route] + ants[route] * lengths[route]")
_U_NO_LENGTH = _u("(1 - rho) * pheromone[route] + ants[route]")
_U_NO_ANTS = _u("(1 - rho) * pheromone[route]")
_U_BOTH = _u("(1 - rho) * (pheromone[route] + ants[route] / lengths[route])")

EXERCISES = {
    "chance": FunctionBox(
        name="chance",
        function="chance",
        start=_C_START,
        solution=_C,
        visible=[({"short": 3.0, "long": 1.0},)],
        hidden=[({"short": 1.0, "long": 1.0},), ({"short": 0.9, "long": 8.1},), ({"short": 8.9, "long": 6.9},),
                ({"short": 194.1, "long": 1.5},), ({"long": 4.0, "short": 12.0},), ({"short": 0.0, "long": 2.0},)],
        first=[_DOTS],
        picture=chance_picture,
        mistakes=[
            Mistake("long-share", wrong=_C_LONG,
                    en="`{call}` gives {got}, and it should give {want}: that is the chance of the long route. Which pheromone goes above the line, for the chance that an ant takes the short route?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de kans op de lange route. Welk feromoon komt boven de streep, voor de kans dat een mier de korte route neemt?"),
            Mistake("flipped", wrong=_C_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: a chance is never above 1. You divide the total by the short route's pheromone; which of the two goes above the line?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een kans is nooit groter dan 1. Je deelt het totaal door het feromoon van de korte route; welke van de twee komt boven de streep?"),
            Mistake("ratio", wrong=_C_RATIO,
                    en="`{call}` gives {got}, and it should give {want}: you divide the short route's pheromone by the long route's, which can be above 1. What should go below the line, so that the chance is a share of all the pheromone?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt het feromoon van de korte route door dat van de lange, en dat kan groter zijn dan 1. Wat moet onder de streep, zodat de kans een deel van al het feromoon is?"),
            Mistake("percent", wrong=_C_PERCENT,
                    en="`{call}` gives {got}, and it should give {want}: that is a percentage. The ants compare the chance with a random number from 0 to 1: can you leave out the 100?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is een percentage. De mieren vergelijken de kans met een willekeurig getal van 0 tot 1: kun je de 100 weglaten?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of all the pheromone that lies on the short route.",
                      "nl": "Vervang de `...` door het deel van al het feromoon dat op de korte route ligt."},
            "arguments": {"en": "The check calls `{call}`, with one dictionary, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(pheromone)`?",
                          "nl": "De check roept `{call}` aan, met één dictionary, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pheromone)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you divide the short route's pheromone by `total`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deel je het feromoon van de korte route door `total`?"},
            "almost": {"en": "Right for the dictionary of the lesson. But `{call}` gives {got}, and it should give {want}. Do you take both numbers from `pheromone` and `total`, so that it works for every dictionary?",
                       "nl": "Goed voor de dictionary van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Neem je allebei de getallen uit `pheromone` en `total`, zodat het werkt voor elke dictionary?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return` and the chance?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return` en de kans?"},
            "correct": {"en": "Right in all {n} cases. In the picture: in round 1, more ants took the long route. Why does the short route still win?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in ronde 1 namen meer mieren de lange route. Waarom wint de korte route toch?"},
        },
    ),
    "update": FunctionBox(
        name="update",
        function="update",
        start=_U_START,
        solution=_U,
        visible=[({"short": 6.0, "long": 4.0}, {"short": 15, "long": 5}, {"short": 1, "long": 2}, 0.25)],
        hidden=[({"short": 1.0, "long": 1.0}, {"short": 8, "long": 12}, {"short": 1, "long": 2}, 0.1),
                ({"short": 8.9, "long": 6.9}, {"short": 15, "long": 5}, {"short": 1, "long": 2}, 0.1),
                ({"short": 2.0, "long": 2.0}, {"short": 0, "long": 20}, {"short": 1, "long": 2}, 0.5),
                ({"short": 5.0, "long": 5.0}, {"short": 10, "long": 10}, {"short": 2, "long": 5}, 0.0),
                ({"short": 3.0, "long": 9.0}, {"short": 4, "long": 6}, {"short": 1, "long": 3}, 1.0),
                ({"a": 1.0, "b": 2.0, "c": 4.0}, {"a": 3, "b": 2, "c": 1}, {"a": 1, "b": 2, "c": 4}, 0.5)],
        first=[_DOTS],
        picture=update_picture,
        mistakes=[
            Mistake("no-evaporation", wrong=_U_KEEP_ALL,
                    en="`{call}` gives {got}, and it should give {want}: all the old pheromone stays. Each round, a part `rho` of it evaporates: what do you multiply `pheromone[route]` by, to keep the rest?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: al het oude feromoon blijft liggen. Elke ronde verdampt een deel `rho`: waarmee vermenigvuldig je `pheromone[route]`, om de rest te houden?"),
            Mistake("keep-rho", wrong=_U_KEEP_RHO,
                    en="`{call}` gives {got}, and it should give {want}: you keep the part `rho`, and that is the part that evaporates. What is left of the pheromone when a part `rho` of it is gone?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt het deel `rho`, en dat is juist het deel dat verdampt. Wat blijft er over van het feromoon als een deel `rho` weg is?"),
            Mistake("times-length", wrong=_U_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: you multiply by the length, so a long route gets more pheromone per ant. An ant on a route twice as long makes half as many trips: what do you do with the length?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vermenigvuldigt met de lengte, dus krijgt een lange route meer feromoon per mier. Op een route van dubbele lengte loopt een mier half zo vaak heen en weer: wat doe je met de lengte?"),
            Mistake("no-length", wrong=_U_NO_LENGTH,
                    en="`{call}` gives {got}, and it should give {want}: each ant lays 1, whatever the length of its route. An ant on a long route makes fewer trips: what do you divide by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke mier legt 1, hoe lang de route ook is. Een mier op een lange route loopt minder vaak heen en weer: waardoor deel je?"),
            Mistake("no-ants", wrong=_U_NO_ANTS,
                    en="`{call}` gives {got}, and it should give {want}: the pheromone only evaporates, and the ants lay nothing. What do the `ants[route]` ants add to the route?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het feromoon verdampt alleen, en de mieren leggen niets. Wat voegen de `ants[route]` mieren toe aan de route?"),
            Mistake("both-evaporate", wrong=_U_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: the new pheromone evaporates too. In this lesson, the old pheromone evaporates first and the ants lay the new pheromone after it: which part do you multiply by `1 - rho`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: ook het nieuwe feromoon verdampt. In deze les verdampt eerst het oude feromoon, en daarna leggen de mieren het nieuwe: welk deel vermenigvuldig je met `1 - rho`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what is left of `pheromone[route]` after evaporation, plus what the ants on the route lay.",
                      "nl": "Vervang de `...` door wat er na het verdampen over is van `pheromone[route]`, plus wat de mieren op de route leggen."},
            "arguments": {"en": "The check calls `{call}`, with four values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(pheromone, ants, lengths, rho)`?",
                          "nl": "De check roept `{call}` aan, met vier waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pheromone, ants, lengths, rho)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you keep the part `1 - rho` of the old pheromone, and add `ants[route]` divided by `lengths[route]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houd je het deel `1 - rho` van het oude feromoon, en tel je `ants[route]` gedeeld door `lengths[route]` erbij op?"},
            "almost": {"en": "Right for the values of the lesson. But `{call}` gives {got}, and it should give {want}. Do you take every number from `pheromone`, `ants`, `lengths` and `rho`, so that it works for every route?",
                       "nl": "Goed voor de waarden van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Neem je elk getal uit `pheromone`, `ants`, `lengths` en `rho`, zodat het werkt voor elke route?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return new`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return new`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: what would happen without evaporation, with `rho` at 0?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wat zou er gebeuren zonder verdampen, met `rho` op 0?"},
        },
    ),
}

# The lesson is done when these are correct. "problog" is the choice question at the end.
REQUIRED = ["chance", "update", "problog"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("chance", _C_START, "empty", None),
    ("chance", "", "empty", None),
    ("chance", _C, "correct", None),
    ("chance", _c("pheromone[\"short\"] / (pheromone[\"short\"] + pheromone[\"long\"])"), "correct", None),
    ("chance", _C_LONG, "wrong", "long-share"),
    ("chance", _C_FLIP, "wrong", "flipped"),
    ("chance", _C_RATIO, "wrong", "ratio"),
    ("chance", _C_PERCENT, "wrong", "percent"),
    ("chance", _c("1 - pheromone[\"short\"] / total"), "wrong", "long-share"),
    ("chance", _c("pheromone[\"short\"] / (total + 1)"), "wrong", None),
    ("chance", _c("pheromone[\"short\"] / 4.0"), "almost", None),
    ("chance", _c("pheromone[\"short\"] / totaal"), "error", None),
    ("chance", _C.replace("def chance(pheromone):", "def chance(pheromone, total):"), "error", "arguments"),
    ("chance", _C.replace("    return pheromone[\"short\"] / total\n",
                          "    if total < 0:\n        return pheromone[\"short\"] / total\n"), "wrong", "unreached"),
    ("chance", _C.replace("return ", "x = "), "wrong", "no-return"),
    ("chance", _C.replace("    return pheromone[\"short\"] / total\n", "    print(pheromone[\"short\"] / total)\n"),
     "wrong", "prints"),
    ("chance", _C.replace("    return pheromone[\"short\"] / total\n",
                          "    extra = ...\n    return pheromone[\"short\"] / total\n"), "wrong", "dots-left"),
    ("chance", "x = 1\n", "wrong", "no-function"),
    ("update", _U_START, "empty", None),
    ("update", "", "empty", None),
    ("update", _U, "correct", None),
    ("update", _u("pheromone[route] - rho * pheromone[route] + ants[route] / lengths[route]"), "correct", None),
    ("update", _U_KEEP_ALL, "wrong", "no-evaporation"),
    ("update", _U_KEEP_RHO, "wrong", "keep-rho"),
    ("update", _U_TIMES, "wrong", "times-length"),
    ("update", _U_NO_LENGTH, "wrong", "no-length"),
    ("update", _U_NO_ANTS, "wrong", "no-ants"),
    ("update", _U_BOTH, "wrong", "both-evaporate"),
    ("update", _u("(1 - rho) * pheromone[route] - ants[route] / lengths[route]"), "wrong", None),
    ("update", _u("0.75 * pheromone[route] + ants[route] / lengths[route]"), "almost", None),
    ("update", _u("(1 - rho) * pheromone[route] + ants[route] / length[route]"), "error", None),
    ("update", _U.replace("def update(pheromone, ants, lengths, rho):", "def update(pheromone, ants, lengths):"),
     "error", "arguments"),
    ("update", _U.replace("    return new\n", "    if len(new) == 0:\n        return new\n"), "wrong", "unreached"),
    ("update", _U.replace("return ", "x = "), "wrong", "no-return"),
    ("update", _U.replace("    return new\n", "    print(new)\n"), "wrong", "prints"),
    ("update", _U.replace("    return new\n", "    extra = ...\n    return new\n"), "wrong", "dots-left"),
    ("update", "x = 1\n", "wrong", "no-function"),
]
