# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-child-development: count_longer counts the babies who looked longer at the impossible event,
and by_luck gives the chance that at least k of n babies do so by luck, as if each baby tossed a coin.

Sources, read for this lesson:
- Renee Baillargeon, Elizabeth S. Spelke and Stanley Wasserman, "Object permanence in five-month-old infants",
  Cognition, Vol. 20 (1985), pp. 191-208. A screen 28 cm high rotated like a drawbridge; in habituation it turned
  through 180 degrees with no box, until looking time fell: "50% or greater decrease in looking time on 3 consecutive
  trials, relative to the infant's looking time on the first 3 trials." (p. 200). Then a yellow box stood behind it. In
  the possible event the screen rose to 120 degrees, touched the box and went back: "In the possible event, the screen
  stopped when it reached the occluded box" (p. 191); in the impossible event it went on to 180 degrees and "kept on
  going as though the box were no longer there!" (p. 195). 21 infants of about 5 months (4 months 24 days to 5 months 26
  days, p. 197); a control group of 22 infants saw the same two movements with no box. Abstract (p. 191): "infants
  looked reliably longer at the impossible than at the possible event" and "infants as young as 5 months of age
  understand that objects continue to exist when occluded". Control (p. 202): no effect of the event, F(1,88) = 0.67.
  The mean looking times are only in a figure, so the lesson's looking times are made up (below).
- Karen Wynn, "Addition and subtraction by human infants", Nature, Vol. 358 (1992), pp. 749-750, abstract only: "Here I
  show that 5-month-old infants can calculate the results of simple arithmetical operations on small numbers of items".
- Elizabeth S. Spelke and Katherine D. Kinzler, "Core knowledge", Developmental Science, Vol. 10, No. 1 (2007), pp.
  89-96. Abstract: "Human cognition is founded, in part, on four systems for representing objects, actions, number, and
  space." and "a fifth system for representing social partners". The four: "inanimate objects and their mechanical
  interactions", "agents and their goal-directed actions", "sets and their numerical relationships of ordering, addition
  and subtraction", "places in the spatial layout and their geometric relationships". Objects (p. 89): "cohesion
  (objects move as connected and bounded wholes)", "continuity (objects move on connected, unobstructed paths)" and
  "contact (objects do not interact at a distance)".
- English Wikipedia, "Piaget's theory of cognitive development": "the sensorimotor stage, the preoperational stage, the
  concrete operational stage, and the formal operational stage."; the preoperational stage begins near the end of the
  second year and "lasts up until the age of seven."; the concrete operational stage "occurs between the ages of 7
  and 11"; the formal operational stage is "beginning at age 11 and finalizing around 14–15"; "Conservation is the
  awareness that altering a substance's appearance does not change its basic properties."
- English Wikipedia, "A-not-B error": "An experimenter hides an attractive toy under box "A" within the baby's reach.",
  repeated several times; then "the experimenter moves the toy under box "B", also within easy reach of the baby."
  "Babies of 10 months or younger typically make the" error, and "Children of 12 months or older" typically do not.
  "Piaget called this phenomenon A-not-B error." Linda Smith and Esther Thelen (Trends in Cognitive Sciences 7(8), 2003)
  found "the length of wait time was one of the crucial elements of the task that is influenced by age."
- English Wikipedia, "Object permanence": in Piaget's account "infants are not supposed to understand that a completely
  hidden object still exists until they are eight to twelve months old."
- L. S. Vygotsky, Mind in Society: The Development of Higher Psychological Processes, edited by Michael Cole, Vera
  John-Steiner, Sylvia Scribner and Ellen Souberman (Harvard University Press, 1978). The lesson describes the zone of
  proximal development in its own words: the exact sentence was not read in a clean copy.
- A. M. Turing, "Computing Machinery and Intelligence", Mind (1950), pp. 433-460, after asking to simulate a child
  instead of the adult mind: "why not rather try to produce one which simulates the child's? If this were then
  subjected to an appropriate course of education one would obtain the adult brain."
- Yoshua Bengio, Jerome Louradour, Ronan Collobert and Jason Weston, "Curriculum Learning", Proceedings of the 26th
  International Conference on Machine Learning (2009): "Humans and animals learn much better when the examples are not
  randomly presented but organized in a meaningful order which illustrates gradually more concepts, and gradually more
  complex ones."
- Piloto and colleagues, "Intuitive physics learning in a deep-learning model inspired by developmental psychology",
  Nature Human Behaviour, Vol. 6 (2022), doi 10.1038/s41562-022-01394-8: "a model that we nickname PLATO, for Physics
  Learning through Auto-encoding and Tracking Objects."; "To calculate surprise for a given video, we compute for each
  frame the model’s prediction error"; five concepts "continuity, directional inertia, object persistence, solidity
  and unchangeableness"; "a total of 300,000 videos" or "approximately 52 d worth of continuous visual experience";
  "PLATO displays strong VoE effects across all five concept-probe categories"; "VoE effects were severely diminished or
  absent for the object-agnostic models."

The looking times of the 16 babies with the box and the 16 without are made up for this lesson. by_luck is a sign test:
with no preference, each baby looks longer at either event with chance 1/2, so all 2 ** n patterns of n babies are
equally likely, and ways(n, j) of them have exactly j babies who look longer at the impossible event. 13 of 16 gives
697 of 65,536 patterns, about 1%; 9 of 16 gives about 40% (the lesson's own calculation). Every value a learner's code
gives back is shown through html.escape."""
import ast
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-child-development"
LANGS = ("en", "nl")
# ======== the course's data and functions =================================================================================

# Made-up looking times in seconds of 16 babies, made for this lesson: no study gives its numbers per baby. With the box,
# each baby saw the possible event (the screen stops at the box) and the impossible event (the screen goes on to 180
# degrees); without the box, a control group saw the screen stop at 120 degrees and go on to 180 degrees.
POSSIBLE = [14, 9, 22, 11, 17, 8, 25, 13, 10, 19, 12, 16, 7, 21, 15, 18]
IMPOSSIBLE = [23, 15, 20, 19, 26, 14, 31, 22, 9, 28, 20, 24, 13, 18, 25, 27]
SHORT = [16, 12, 19, 9, 14, 21, 11, 17, 13, 8, 20, 15, 10, 18, 12, 22]
FULL = [18, 10, 23, 12, 11, 24, 9, 20, 15, 7, 17, 19, 13, 16, 14, 20]
STAGES = ((0, 2), (2, 7), (7, 11), (11, 15))   # Piaget's four stages in years, as the English Wikipedia gives them


def ways(n, j):
    """The number of patterns of n babies in which exactly j babies looked longer at the impossible event."""
    if j < 0 or j > n:
        return 0
    return math.comb(n, j)


def count_longer(possible, impossible):
    count = 0
    for i in range(len(possible)):
        if impossible[i] > possible[i]:
            count = count + 1
    return count


def by_luck(k, n):
    total = 0
    for j in range(k, n + 1):
        total = total + ways(n, j)
    return total / 2 ** n


def mean(values):
    return sum(values) / len(values)


def numbers() -> dict:
    """The course's numbers that the text uses."""
    return {"with": count_longer(POSSIBLE, IMPOSSIBLE), "without": count_longer(SHORT, FULL),
            "luck_with": by_luck(count_longer(POSSIBLE, IMPOSSIBLE), 16),
            "luck_without": by_luck(count_longer(SHORT, FULL), 16),
            "means": [round(mean(x), 3) for x in (POSSIBLE, IMPOSSIBLE, SHORT, FULL)],
            "ways3": [ways(3, j) for j in range(4)], "patterns16": 2 ** 16,
            "tail": [by_luck(k, 16) for k in range(17)]}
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
        "possible": "possible: the screen stops at the box",
        "impossible": "impossible: it goes on to 180°",
        "box": "box",
        "side": "seen from the side; the baby watches from the left",
        "alt": "The two test events of Baillargeon, Spelke and Wasserman, seen from the side. A screen lies flat and "
               "rotates up like a drawbridge, away from the baby. Behind it stands a box. In the possible event the "
               "screen stops at 120 degrees, where it meets the box. In the impossible event it goes on to 180 degrees "
               "and lies flat where the box stood, as if the box were gone.",
    },
    "nl": {
        "possible": "mogelijk: het scherm stopt bij de doos",
        "impossible": "onmogelijk: het gaat door tot 180°",
        "box": "doos",
        "side": "van opzij gezien; de baby kijkt van links",
        "alt": "De twee testgebeurtenissen van Baillargeon, Spelke en Wasserman, van opzij gezien. Een scherm ligt "
               "plat en draait omhoog als een ophaalbrug, van de baby af. Erachter staat een doos. Bij de mogelijke "
               "gebeurtenis stopt het scherm op 120 graden, waar het de doos raakt. Bij de onmogelijke gebeurtenis gaat "
               "het door tot 180 graden en ligt het plat waar de doos stond, alsof de doos weg is.",
    },
}

_SCREEN = 46.0   # the length of the screen in the idea picture


def _end(hx: float, by: float, degrees: float) -> tuple:
    """Where the free edge of the screen is, turned `degrees` from flat toward the baby."""
    a = math.radians(degrees)
    return hx - _SCREEN * math.cos(a), by - _SCREEN * math.sin(a)


def idea_picture(lang: str) -> str:
    """The possible and the impossible event of the drawbridge study, side by side, in ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3, line = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-line)"
    parts = []
    by = 100.0
    for p, (key, degrees) in enumerate((("possible", 120.0), ("impossible", 180.0))):
        x0 = 8.0 + p * 162
        hx = x0 + 72
        parts.append(_t(x0 + 4, 14, w[key], 7.5, 600, ink))
        parts.append(_line(x0 + 4, by, x0 + 150, by, line, 1.0))
        ex, ey = _end(hx, by, degrees)
        parts.append(f'<path d="M {hx - _SCREEN:.1f} {by:.1f} A {_SCREEN:.0f} {_SCREEN:.0f} 0 0 1 {ex:.1f} {ey:.1f}" '
                     f'style="fill:none;stroke:{ink3};stroke-width:0.9;stroke-dasharray:3 2"/>')
        parts.append(_line(hx - _SCREEN, by - 1.5, hx, by - 1.5, ink3, 1.0))
        parts.append(_rect(hx + 15, by - 24, 12, 24, "none", ink2, "" if key == "possible" else "2 1.5", 1))
        parts.append(_t(hx + 21, by + 10, w["box"], 7, 400, ink2, "middle"))
        parts.append(_line(hx, by, ex, ey, ink, 3.0))
        parts.append(f'<circle cx="{hx:.1f}" cy="{by:.1f}" r="2.2" style="fill:{ink};stroke:none"/>')
        lx, ly = _end(hx, by, degrees - 8)
        parts.append(_t(lx + (10 if degrees < 150 else 6), ly - 6, f"{degrees:.0f}°", 7.5, 600, ink2, "start"))
    parts.append(_t(165, 126, w["side"], 7, 400, ink2, "middle"))
    return _svg(134, w["alt"], parts)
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



YOURS_TEXT = {
    "en": {
        "count": {
            "title": "Your count_longer() on two groups of 16 babies",
            "intro": "Each line is one baby: on the left how long it looked at one event, on the right at the other, in seconds (made up). A baby your `count_longer` counts on its own is drawn in color. Under each group is the count of your function for all 16.",
            "none": "Once your `count_longer` gives back a number for each group, the babies it counts appear here.",
            "right": "Right: 13 of the 16 babies with the box looked longer at the impossible event, and 9 of the 16 without the box at the full turn. Is 13 of 16 enough to rule out luck?",
            "off": "Some babies or a count differ from the course's: such a line is purple, with the course's end dashed. Does your function count a baby only when the second time is the longer one?",
        },
        "luck": {
            "title": "Your by_luck() for 16 babies",
            "intro": "The gray bars are the share of all 65,536 patterns of 16 babies in which exactly k babies look longer by luck. The dots are your `by_luck(k, 16)` for each k: the chance of k or more.",
            "none": "Once your `by_luck` gives back a number for each k, its dots appear here.",
            "right": "Right: 13 or more of 16 happens by luck in about 1 of 100 groups (0.011), and 9 or more in about 2 of 5 (0.402). Which of the two groups would you trust?",
            "off": "Some of your dots differ from the course's, drawn dashed. Is your answer the patterns with k or more, as a share of all patterns of n babies?",
        },
        "with_box": "with the box",
        "without_box": "without the box",
        "possible": "possible",
        "impossible": "impossible",
        "short": "120°",
        "full": "180°",
        "your_count": "your count: {got} of 16",
        "k_axis": "k: babies who looked longer",
        "bars": "exactly k (course)",
        "dots": "your by_luck(k, 16)",
        "mark": "{label} {k}: {value}",
        "alt_count": "Your count_longer on two groups of 16 babies. {rows}",
        "alt_luck": "Your by_luck(k, 16) for k from 0 to 16: {rows}",
        "alt_row": "{label}: {value}",
    },
    "nl": {
        "count": {
            "title": "Je count_longer() op twee groepen van 16 baby's",
            "intro": "Elke lijn is één baby: links hoe lang de baby naar de ene gebeurtenis keek, rechts naar de andere, in seconden (verzonnen). Je `count_longer` telt ook elke baby los; een getelde baby staat in kleur. Onder elke groep staat wat je functie telt voor alle 16.",
            "none": "Zodra je `count_longer` voor elke groep een getal teruggeeft, verschijnen hier de getelde baby's.",
            "right": "Goed: 13 van de 16 baby's met de doos keken langer naar de onmogelijke gebeurtenis, en 9 van de 16 zonder doos naar de volle draai. Is 13 van de 16 genoeg om toeval uit te sluiten?",
            "off": "Sommige baby's of een telling wijken af van de course: zo'n lijn is paars, met het eind van de course gestippeld. Telt je functie een baby alleen als de tweede tijd de langste is?",
        },
        "luck": {
            "title": "Je by_luck() voor 16 baby's",
            "intro": "De grijze staven zijn het deel van alle 65.536 patronen van 16 baby's waarin precies k baby's bij toeval langer kijken. De stippen zijn je `by_luck(k, 16)` voor elke k: de kans op k of meer.",
            "none": "Zodra je `by_luck` voor elke k een getal teruggeeft, verschijnen hier de stippen.",
            "right": "Goed: 13 of meer van de 16 gebeurt bij toeval in ongeveer 1 op de 100 groepen (0,011), en 9 of meer in ongeveer 2 op de 5 (0,402). Welke van de twee groepen zou je vertrouwen?",
            "off": "Sommige stippen wijken af van de course; de course staat gestippeld. Is je antwoord het aantal patronen met k of meer, als deel van alle patronen van n baby's?",
        },
        "with_box": "met de doos",
        "without_box": "zonder doos",
        "possible": "mogelijk",
        "impossible": "onmogelijk",
        "short": "120°",
        "full": "180°",
        "your_count": "je telling: {got} van 16",
        "k_axis": "k: baby's met een langere blik",
        "bars": "precies k (course)",
        "dots": "je by_luck(k, 16)",
        "mark": "{label} {k}: {value}",
        "alt_count": "Je count_longer op twee groepen van 16 baby's. {rows}",
        "alt_luck": "Je by_luck(k, 16) voor k van 0 tot 16: {rows}",
        "alt_row": "{label}: {value}",
    },
}


def _number_ok(got) -> bool:
    return type(got) in (int, float) and math.isfinite(got)


def _close(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)


def _clip(v: float, low: float, high: float) -> float:
    return low if v < low else high if v > high else v


def _shown(v: float, lang: str, digits: int = 3) -> str:
    text_ = f"{round(v, digits)}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _circle(x: float, y: float, fill: str, stroke: str, dash: str = "", r: float = 2.8) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.1{dashed}"/>')


_GROUPS = (("with_box", POSSIBLE, IMPOSSIBLE, "possible", "impossible"),
           ("without_box", SHORT, FULL, "short", "full"))
_TOP, _HIGH, _MOST = 22.0, 96.0, 35.0   # the panels of count_longer: top, height, and the most seconds drawn


def _ly(seconds: float) -> float:
    return _TOP + _HIGH * (1 - _clip(seconds, 0, _MOST) / _MOST)


def count_svg(got: dict, words: dict, lang: str) -> tuple:
    """Two panels of 16 babies each, a line per baby; the babies the learner's function counts in color, and the
    learner's count of each group under it; True when a baby or a count differs from the course's."""
    pred, loss, ink, ink2, ink3, line = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                         "var(--ea-ink-3)", "var(--ea-line)")
    parts, rows, off = [], [], False
    base = _TOP + _HIGH
    for p, (key, left, right, left_key, right_key) in enumerate(_GROUPS):
        x0 = 30.0 + p * 160
        xl, xr = x0 + 14, x0 + 96
        parts.append(_t(x0, 12, words[key], 7.5, 600, ink))
        for g in (0, 10, 20, 30):
            y = _ly(g)
            parts.append(_line(xl - 6, y, xr + 6, y, line, 0.9 if g == 0 else 0.5, "" if g == 0 else "3 2"))
            if p == 0:
                parts.append(_t(xl - 10, y + 2.5, f"{g} s", 6.5, 400, ink2, "end"))
        for i in range(len(left)):
            mine = got[key]["babies"][i]
            course = count_longer([left[i]], [right[i]])
            right_ = _close(mine, course)
            off = off or not right_
            y1, y2 = _ly(left[i]), _ly(right[i])
            color = (pred if mine >= 0.5 else ink3) if right_ else loss
            if not right_:
                parts.append(_circle(xr, y2, "none", ink2, "2 1.5", 4.0))
            parts.append(_line(xl, y1, xr, y2, color, 1.3 if right_ and mine >= 0.5 else 0.9))
            parts.append(_circle(xl, y1, color, color, "", 1.6))
            parts.append(_circle(xr, y2, color, color, "", 1.6))
        parts.append(_t(xl, base + 10, words[left_key], 6.5, 600, ink2, "middle"))
        parts.append(_t(xr, base + 10, words[right_key], 6.5, 600, ink2, "middle"))
        mine_all = got[key]["all"]
        right_all = _close(mine_all, count_longer(left, right))
        off = off or not right_all
        shown = _shown(mine_all, lang)
        parts.append(_t((xl + xr) / 2, base + 24, words["your_count"].format(got=shown), 7.5, 600,
                        pred if right_all else loss, "middle"))
        rows.append(words["alt_row"].format(label=words[key], value=shown))
    return _svg(base + 30, words["alt_count"].format(rows="; ".join(rows)), parts), off


def count_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["count"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def checked(left, right):
        got = fn(list(left), list(right))
        if not _number_ok(got):
            raise ValueError("not a number")
        return got

    def run_():
        out = {}
        for key, left, right, _a, _b in _GROUPS:
            out[key] = {"babies": [checked([left[i]], [right[i]]) for i in range(len(left))],
                        "all": checked(left, right)}
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = count_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


_KX0, _KSTEP, _KTOP, _KHIGH = 40.0, 16.5, 34.0, 96.0   # the columns of k = 0 .. 16, and the top and height of the axis
_MARKS = (("with_box", 13), ("without_box", 9))


def _kx(k: int) -> float:
    return _KX0 + k * _KSTEP


def _ky(v: float) -> float:
    return _KTOP + _KHIGH * (1 - _clip(v, -0.05, 1.1))


def luck_svg(got: list, words: dict, lang: str) -> tuple:
    """The course's share of patterns with exactly k, as bars, and the learner's by_luck(k, 16) as dots, the course's
    dashed where one differs; True when one differs."""
    pred, loss, ink, ink2, ink3, line = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                         "var(--ea-ink-3)", "var(--ea-line)")
    base = _KTOP + _KHIGH
    parts = [_rect(_KX0 - 3, 6, 8, 6, ink3, "none", "", 1), _t(_KX0 + 9, 11.5, words["bars"], 6.5, 400, ink2),
             _circle(_KX0 + 130, 9, pred, pred), _t(_KX0 + 136, 11.5, words["dots"], 6.5, 400, ink2)]
    for g in (0, 0.5, 1):
        y = _ky(g)
        parts.append(_line(_KX0 - 8, y, _kx(16) + 8, y, line, 0.9 if g == 0 else 0.5, "" if g == 0 else "3 2"))
        parts.append(_t(_KX0 - 11, y + 2.5, _shown(g, lang, 1), 6.5, 400, ink2, "end"))
    for k in range(17):
        share = ways(16, k) / 2 ** 16
        parts.append(_rect(_kx(k) - 4, _ky(share), 8, base - _ky(share), ink3, "none", "", 1))
        parts.append(_t(_kx(k), base + 9, str(k), 6.5, 400, ink2, "middle"))
    parts.append(_t((_kx(0) + _kx(16)) / 2, base + 19, words["k_axis"], 6.5, 600, ink2, "middle"))
    rows, off, path = [], False, []
    for k in range(17):
        mine, course = got[k], by_luck(k, 16)
        right = _close(mine, course)
        off = off or not right
        if not right:
            parts.append(_circle(_kx(k), _ky(course), "none", ink2, "2 1.5", 4.0))
        path.append(f"{'M' if k == 0 else 'L'} {_kx(k):.1f} {_ky(mine):.1f}")
        rows.append(words["alt_row"].format(label=str(k), value=_shown(mine, lang)))
    parts.append(f'<path d="{" ".join(path)}" style="fill:none;stroke:{pred if not off else loss};stroke-width:1"/>')
    for k in range(17):
        right = _close(got[k], by_luck(k, 16))
        color = pred if right else loss
        parts.append(_circle(_kx(k), _ky(got[k]), color, color, "", 2.2))
    for m, (key, k) in enumerate(_MARKS):
        x = _kx(k)
        parts.append(_line(x, _ky(1.0), x, base, ink2, 0.7, "2 2"))
        label = words["mark"].format(label=words[key], k=k, value=_shown(got[k], lang))
        parts.append(_t(x - 4, 22 + m * 8, label, 6.5, 600, ink, "end"))
    return _svg(base + 24, words["alt_luck"].format(rows="; ".join(rows)), parts), off


def luck_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["luck"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = []
        for k in range(17):
            got = fn(k, 16)
            if not _number_ok(got):
                raise ValueError("not a number")
            out.append(got)
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = luck_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])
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

# exercise 1: count_longer
_L_HEAD = ("def count_longer(possible, impossible):\n"
           "    count = 0\n"
           "    for i in range(len(possible)):\n")


def _lg(fill: str) -> str:
    return _L_HEAD + f"        if {fill}:\n            count = count + 1\n    return count\n"


_L_START = _lg("...")
_L = _lg("impossible[i] > possible[i]")
_L_FLIP = _lg("possible[i] > impossible[i]")
_L_DIFFER = _lg("impossible[i] != possible[i]")
_L_LISTS = _lg("impossible > possible")
_L_TIES = _lg("impossible[i] >= possible[i]")

# exercise 2: by_luck, with the course's ways given
_B_HEAD = ("def by_luck(k, n):\n"
           "    total = 0\n"
           "    for j in range(k, n + 1):\n"
           "        total = total + ways(n, j)\n")


def _bl(fill: str) -> str:
    return _B_HEAD + f"    return {fill}\n"


_B_START = _bl("...")
_B = _bl("total / 2 ** n")
_B_COUNT = _bl("total")
_B_BABIES = _bl("total / n")
_B_FEWER = _bl("1 - total / 2 ** n")
_B_EXACTLY = _bl("ways(n, k) / 2 ** n")
_B_SIXTEEN = _bl("total / 65536")

EXERCISES = {
    "count": FunctionBox(
        name="count",
        function="count_longer",
        start=_L_START,
        solution=_L,
        visible=[([12, 9, 15], [18, 14, 13]), ([20, 11, 16, 9], [26, 10, 21, 17]), ([8, 14], [7, 12])],
        hidden=[(POSSIBLE, IMPOSSIBLE), (SHORT, FULL), ([], []), ([10], [10]), ([5, 8, 8], [7, 8, 6]),
                ([20, 10], [15, 12]), ([3.5, 7.25], [3.75, 7.0]), ([9, 9, 9], [10, 11, 12]), ([30, 20], [10, 5])],
        python_values=True,
        first=[_DOTS],
        picture=count_picture,
        mistakes=[
            Mistake("flip", wrong=_L_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the babies who looked longer at the possible event. Which of the two times should be the longer one?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de baby's met een langere blik naar de mogelijke gebeurtenis. Welke van de twee tijden hoort de langste te zijn?"),
            Mistake("differ", wrong=_L_DIFFER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts every baby whose two times differ, whichever is longer. Which comparison says that the impossible event got the longer look?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt elke baby met twee verschillende tijden, welke ook de langste is. Welke vergelijking zegt dat de onmogelijke gebeurtenis langer bekeken werd?"),
            Mistake("lists", wrong=_L_LISTS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares the two whole lists, so it counts all babies or none. How do you take the times of baby `i` from each list?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt de twee hele lijsten, dus telt de functie alle baby's of geen enkele. Hoe haal je de tijden van baby `i` uit elke lijst?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition under which baby `i` counts.",
                      "nl": "Vervang de `...` door de voorwaarde waaronder baby `i` meetelt."},
            "arguments": {"en": "The check calls `{call}`, with two lists of looking times, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(possible, impossible)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten kijktijden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(possible, impossible)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function count a baby only when the time at the impossible event is the longer one?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je functie een baby alleen als de tijd bij de onmogelijke gebeurtenis de langste is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your function count a baby who looked equally long at both events?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je functie ook een baby met even lange blikken naar beide gebeurtenissen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return count`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return count`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: with the box, 13 of 16 babies looked longer at the impossible event. How often would that happen by luck?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: met de doos keken 13 van de 16 baby's langer naar de onmogelijke gebeurtenis. Hoe vaak gebeurt dat bij toeval?"},
        },
    ),
    "luck": FunctionBox(
        name="luck",
        function="by_luck",
        start=_B_START,
        solution=_B,
        names={"ways": ways},
        visible=[(13, 16), (9, 16), (0, 16)],
        hidden=[(2, 3), (3, 3), (0, 0), (1, 1), (5, 3), (8, 16), (4, 10), (7, 10), (16, 16)],
        python_values=True,
        first=[_DOTS],
        picture=luck_picture,
        mistakes=[
            Mistake("count", wrong=_B_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the number of patterns with `k` or more, and a chance is never above 1. Of which number is that a part?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het aantal patronen met `k` of meer, en een kans is nooit groter dan 1. Van welk aantal is dat een deel?"),
            Mistake("babies", wrong=_B_BABIES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides by the number of babies. Each baby doubles the number of patterns: 3 babies have 8. How many patterns do `n` babies have?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt door het aantal baby's. Elke baby verdubbelt het aantal patronen: 3 baby's hebben er 8. Hoeveel patronen hebben `n` baby's?"),
            Mistake("fewer", wrong=_B_FEWER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the chance of fewer than `k`. Which share does the loop count?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de kans op minder dan `k`. Welk deel telt de loop?"),
            Mistake("exactly", wrong=_B_EXACTLY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts only the patterns with exactly `k` babies. More than `k` is at least as strong a result. What does `total` hold after the loop?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt alleen de patronen met precies `k` baby's. Meer dan `k` is minstens zo sterk. Wat bevat `total` na de loop?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the chance of `k` or more by luck.",
                      "nl": "Vervang de `...` door de kans op `k` of meer bij toeval."},
            "arguments": {"en": "The check calls `{call}`, with `k` and the number of babies `n`, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(k, n)`?",
                          "nl": "De check roept `{call}` aan, met `k` en het aantal baby's `n`, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(k, n)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your answer the number of patterns with `k` or more, as a share of all patterns of `n` babies?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je antwoord het aantal patronen met `k` of meer, als deel van alle patronen van `n` baby's?"},
            "almost": {"en": "Right for the cases the check shows first, all with 16 babies. But `{call}` gives `{got}`, and it should give `{want}`. Does your function work for any number of babies `n`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, allemaal met 16 baby's. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Werkt je functie voor elk aantal baby's `n`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how far apart are the chances for the group with the box and the group without?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe ver liggen de kansen van de groep met de doos en de groep zonder doos uit elkaar?"},
        },
    ),
}

# The lesson is done when these are correct. "zone" is the choice question at the end.
REQUIRED = ["count", "luck", "zone"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("count", _L_START, "empty", None),
    ("count", "", "empty", None),
    ("count", _L, "correct", None),
    ("count", _lg("possible[i] < impossible[i]"), "correct", None),
    ("count", _lg("impossible[i] - possible[i] > 0"), "correct", None),
    ("count", _L_FLIP, "wrong", "flip"),
    ("count", _L_DIFFER, "wrong", "differ"),
    ("count", _L_LISTS, "wrong", "lists"),
    ("count", _L_TIES, "almost", None),
    ("count", _lg("impossible[i] > 20"), "wrong", None),
    ("count", _lg("imposible[i] > possible[i]"), "error", None),
    ("count", _L.replace("def count_longer(possible, impossible):", "def count_longer(possible):"), "error", "arguments"),
    ("count", _L.replace("    return count\n", "    if len(possible) < 0:\n        return count\n"), "wrong", "unreached"),
    ("count", _L.replace("    return count\n", "    result = count\n"), "wrong", "no-return"),
    ("count", _L.replace("    return count\n", "    print(count)\n"), "wrong", "prints"),
    ("count", _L.replace("    return count\n", "    extra = ...\n    return count\n"), "wrong", "dots-left"),
    ("count", "x = 1\n", "wrong", "no-function"),
    ("luck", _B_START, "empty", None),
    ("luck", "", "empty", None),
    ("luck", _B, "correct", None),
    ("luck", _bl("total / (2 ** n)"), "correct", None),
    ("luck", _bl("total / pow(2, n)"), "correct", None),
    ("luck", _B_COUNT, "wrong", "count"),
    ("luck", _B_BABIES, "wrong", "babies"),
    ("luck", _B_FEWER, "wrong", "fewer"),
    ("luck", _B_EXACTLY, "wrong", "exactly"),
    ("luck", _B_SIXTEEN, "almost", None),
    ("luck", _bl("total / 2 ** k"), "wrong", None),
    ("luck", _bl("total / 2 ** m"), "error", None),
    ("luck", _B.replace("def by_luck(k, n):", "def by_luck(k):"), "error", "arguments"),
    ("luck", _B.replace("    return total / 2 ** n\n", "    if n < 0:\n        return total / 2 ** n\n"), "wrong", "unreached"),
    ("luck", _B.replace("    return total", "    result = total"), "wrong", "no-return"),
    ("luck", _B.replace("    return total / 2 ** n\n", "    print(total / 2 ** n)\n"), "wrong", "prints"),
    ("luck", _B.replace("    return total / 2 ** n\n", "    extra = ...\n    return total / 2 ** n\n"), "wrong", "dots-left"),
    ("luck", "x = 1\n", "wrong", "no-function"),
]
