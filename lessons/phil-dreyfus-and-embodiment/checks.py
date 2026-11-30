# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-dreyfus-and-embodiment: Hubert Dreyfus argued that human expertise is not following
rules. In the five-stage model of Stuart and Hubert Dreyfus, a novice driver is given rules on context-free features,
such as shifting to 2nd gear when the speedometer points to 10, and a car stalls when one shifts too soon on a hill or
with a heavy load. The learner writes novice, the gear the course's rule book gives for a speed, and matches, the number
of features in which a remembered drive agrees with a situation; the course's expert recalls the remembered drive that
matches best. The pictures show the learner's gears in 16 situations, with the stalls of the rule, and the gears the
expert recalls with the learner's matches. And a choice: what do Dreyfus and embodied and situated cognition say that
symbolic AI left out?

Sources, read on 30 November 2026: H. L. Dreyfus, "Why Heideggerian AI Failed and How Fixing it Would Require Making
it More Heideggerian", Philosophical Psychology 20 (2007), 247-268: teaching at MIT in the 1960s; invited in 1963 to
evaluate the work of Newell and Simon; "AI researchers were hard at work turning rationalist philosophy into a research
program."; "the real problem wasn't storing millions of facts; it was knowing which facts were relevant in any given
situation."; "the frame problem remains unsolved."; John Haugeland's name "Good Old Fashioned AI" (GOFAI) and the
slogan "embedded and embodied"; the RAND paper "Alchemy and Artificial Intelligence" (1965, RAND P-3244), named from
its catalog entry only; from What Computers Can't Do (1972, pp. 265-266): "The meaningful objects . . . among
which we live are not a model of the world stored in our mind or brain; they are the world itself"; the classroom
where "if it gets too warm, the windows solicit us to open them." S. E. Dreyfus, "The Five-Stage Model of Adult Skill
Acquisition", Bulletin of Science, Technology & Society 24 (2004), 177-181, developed with H. L. Dreyfus, an earlier
version in Mind Over Machine (1986): "rules such as shift to 2nd gear when the speedometer needle points to 10";
"just like a computer following a program"; "A car stalls if one shifts too soon on a hill or when the car is heavily
loaded"; "Shift up when the motor sounds like it is racing and down when it sounds like it is straining."; "Engine
sounds cannot be adequately captured by a list of features"; the stages novice, advanced beginner, competent,
proficient and expert; "What must be done, simply is done."; "an expert chess player can distinguish roughly 100,000
types of positions". R. A. Wilson and L. Foglia, "Embodied Cognition", Stanford Encyclopedia of Philosophy (Summer
2021 edition, revision of 8 December 2015): "Cognition is embodied when it is deeply dependent upon features of the
physical body of an agent, that is, when aspects of the agent's body beyond the brain play a significant causal or
physically constitutive role in cognitive processing."; "We typically gesture when we speak to one another, and
gesturing facilitates not just communication but language processing itself"; "a loose-knit family of research
programs"; embodied cognitive science as a paradigm within situated cognition; The Embodied Mind (Varela, Thompson
and Rosch 1991); Dreyfus's 1972 book as a "classic critique of traditional computationalism". The rule book after 2nd
gear at 10, the 16 situations and the gears that work in them are the course's own example. Every value a learner's
code gives back is shown through html.escape."""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-dreyfus-and-embodiment"
LANGS = ("en", "nl")

# ======== the numbers =====================================================================================================

RULES = {10: 2, 20: 3, 30: 4}   # the novice's rule book: from this speed on, this gear (Dreyfus: 2nd gear at 10)
SPEEDS = [5, 10, 20, 30]   # at the thresholds of the rule book, and one below
ROADS = ["flat", "hill"]
LOADS = ["light", "heavy"]


def novice(speed, rules):
    gear = 1
    for threshold in rules:
        if speed >= threshold:
            gear = rules[threshold]
    return gear


def matches(case, situation):
    count = 0
    for feature in situation:
        if case[feature] == situation[feature]:
            count = count + 1
    return count


def works(situation: dict) -> int:
    """The gear that works in a situation, in the course's example: the rule's gear, one lower on a hill and one lower
    with a heavy load, and never below 1st."""
    gear = novice(situation["speed"], RULES) - (situation["road"] == "hill") - (situation["load"] == "heavy")
    return max(gear, 1)


# the 16 situations of the pictures: a road and a load, then the four speeds
SITUATIONS = [{"speed": s, "road": r, "load": l} for r in ROADS for l in LOADS for s in SPEEDS]
# the expert's remembered drives: one for each situation, with the gear that worked
MEMORY = [dict(s, gear=works(s)) for s in SITUATIONS]


def expert(situation: dict, match=matches) -> int:
    """The gear of the remembered drive that matches the situation in the most features; the first such drive."""
    best = MEMORY[0]
    for drive in MEMORY:
        if match(drive, situation) > match(best, situation):
            best = drive
    return best["gear"]


def numbers() -> dict:
    rule = [novice(s["speed"], RULES) for s in SITUATIONS]
    good = [works(s) for s in SITUATIONS]
    recalled = [expert(s) for s in SITUATIONS]
    return {"rule": rule, "works": good, "recalled": recalled,
            "stalls": sum(a > b for a, b in zip(rule, good)), "expert_stalls": sum(a > b for a, b in zip(recalled, good))}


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


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none", dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="3" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2{dashed}"/>')


def _cell(x: float, y: float, w: float, h: float, value: str, kind: str) -> list:
    """One cell: a gear that works, one that stalls, a feature the novice ignores, or off (differs from the course)."""
    fill, stroke, ink, dash = {"works": ("var(--ea-inset)", "var(--ea-line)", "var(--ea-ink)", ""),
                               "seen": ("var(--ea-data-wash)", "var(--ea-data)", "var(--ea-ink)", ""),
                               "stalls": ("none", "var(--ea-ink-2)", "var(--ea-ink)", "4 2"),
                               "ignored": ("none", "var(--ea-ink-3)", "var(--ea-ink-3)", "2 2"),
                               "off": ("none", "var(--ea-loss)", "var(--ea-loss-text)", "3 2")}[kind]
    return [_rect(x, y, w, h, fill, stroke, dash), _t(x + w / 2, y + h / 2 + 4, value, 10.5, 600, ink, "middle", _MONO)]


IDEA_TEXT = {
    "en": {
        "speed": "speed", "road": "road", "load": "load", "gear": "gear",
        "novice": "novice reads", "expert": "expert sees", "stalls": "3rd: stalls", "works": "1st: works",
        "alt": "Two rows for one situation: speed 20 on a hill with a heavy load. The novice reads only the speed, while the road and the load are dashed, ignored; the rule gives 3rd gear and the car stalls. The expert sees all three and recalls a drive like it: 1st gear, which works.",
    },
    "nl": {
        "speed": "snelheid", "road": "weg", "load": "lading", "gear": "versnelling",
        "novice": "beginner leest", "expert": "expert ziet", "stalls": "3: slaat af", "works": "1: werkt",
        "alt": "Twee rijen voor één situatie: snelheid 20 op een heuvel met een zware lading. De beginner leest alleen de snelheid, en de weg en de lading zijn gestippeld, genegeerd; de regel geeft de derde versnelling en de auto slaat af. De expert ziet alle drie en herinnert zich een rit zoals deze: de eerste versnelling, en deze werkt.",
    },
}


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    xs, cw, rx, rw, top, rh = (86.0, 136.0, 186.0), 46.0, 238.0, 88.0, 22.0, 30.0
    parts = [_t(x + cw / 2, 14, w[key], 10, 600, "var(--ea-ink-2)", "middle") for x, key in zip(xs, ("speed", "road", "load"))]
    parts.append(_t(rx + rw / 2, 14, w["gear"], 10, 600, "var(--ea-ink-2)", "middle"))
    rows = [(w["novice"], ("works", "ignored", "ignored"), (w["stalls"], "stalls")),
            (w["expert"], ("seen", "seen", "seen"), (w["works"], "works"))]
    for k, (label, kinds, (result, kind)) in enumerate(rows):
        y = top + k * rh
        parts.append(_t(4, y + 16, label, 10.5, 600, "var(--ea-ink)"))
        for x, value, cell_kind in zip(xs, ("20", "hill", "heavy"), kinds):
            parts += _cell(x, y, cw, rh - 6, value, cell_kind)
        parts += _cell(rx, y, rw, rh - 6, result, kind)
    return _svg(top + 2 * rh, w["alt"], parts)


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


def _gear(x):
    """The learner's gear: a whole number from 1 to 9; None when it is not one."""
    return x if type(x) is int and 1 <= x <= 9 else None


YOURS_TEXT = {
    "en": {
        "novice": {
            "title": "Your rule in 16 situations",
            "intro": "The gear your `novice` gives with the course's rule book, `{10: 2, 20: 3, 30: 4}`, at four speeds on a flat road and on a hill, with a light and with a heavy load. A dashed cell is a gear too high for its situation: the car stalls.",
            "none": "Your `novice` does not give back a gear yet: a whole number from 1 to 9. The picture appears when it does.",
            "right": "Right: your rule gives the same gears on every road and with every load, since it reads only the speedometer. The car stalls in {k} of the {n} situations.",
            "off": "A purple cell differs from the course's rule. Does your rule shift up as soon as the speed reaches a threshold?",
            "speed": "speed", "rows": ["flat, light", "flat, heavy", "hill, light", "hill, heavy"],
            "legend": "dashed: the gear is too high, the car stalls",
            "alt": "A table of 16 situations: four rows for a flat road and a hill, each with a light and a heavy load, and four columns for the speeds 5, 10, 20 and 30. Each cell holds the gear of the rule. A dashed cell is a gear too high for its situation, where the car stalls: 9 of the 16 with the course's rule. A purple cell differs from the course's rule.",
        },
        "matches": {
            "title": "The expert with your matches",
            "intro": "The gear the course's expert recalls in the same 16 situations: the gear of the remembered drive that has the most matches by your `matches`. The expert remembers 16 drives, one for each situation, with the gear that worked.",
            "none": "Your `matches` does not give back a whole number yet: the picture appears when it does.",
            "right": "Right: the expert recalls the drive that matches the whole situation, and its gear works in all {n} situations. With the rule of Exercise 1, the car stalls in {k}.",
            "off": "A purple cell differs from the gear the course's expert recalls. Do you count each feature in which the drive and the situation agree?",
            "speed": "speed", "rows": ["flat, light", "flat, heavy", "hill, light", "hill, heavy"],
            "legend": "dashed: the gear is too high, the car stalls",
            "alt": "The same table of 16 situations, with the gear the course's expert recalls from 16 remembered drives using your matches. With the course's matches, no cell is dashed: every gear works. A purple cell differs from the course's expert.",
        },
    },
    "nl": {
        "novice": {
            "title": "Jouw regel in 16 situaties",
            "intro": "De versnelling die je `novice` geeft met het regelboek van de course, `{10: 2, 20: 3, 30: 4}`, bij vier snelheden op een vlakke weg en op een heuvel, met een lichte en met een zware lading. Een gestippelde cel is een versnelling die te hoog is voor de situatie: de auto slaat af.",
            "none": "Je `novice` geeft nog geen versnelling terug: een heel getal van 1 tot 9. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: je regel geeft dezelfde versnellingen op elke weg en bij elke lading, want de regel leest alleen de snelheidsmeter. Met deze regel slaat de auto af in {k} van de {n} situaties.",
            "off": "Een paarse cel verschilt van de regel van de course. Schakelt je regel op zodra de snelheid een drempel bereikt?",
            "speed": "snelheid", "rows": ["vlak, licht", "vlak, zwaar", "heuvel, licht", "heuvel, zwaar"],
            "legend": "gestippeld: de versnelling is te hoog, de auto slaat af",
            "alt": "Een tabel van 16 situaties: vier rijen voor een vlakke weg en een heuvel, elk met een lichte en een zware lading, en vier kolommen voor de snelheden 5, 10, 20 en 30. Elke cel bevat de versnelling van de regel. Een gestippelde cel is een versnelling die te hoog is voor de situatie, en daar slaat de auto af: 9 van de 16 met de regel van de course. Een paarse cel verschilt van de regel van de course.",
        },
        "matches": {
            "title": "De expert met jouw matches",
            "intro": "De versnelling die de expert van de course zich herinnert in dezelfde 16 situaties: de versnelling van de onthouden rit met de meeste overeenkomsten volgens je `matches`. De expert onthield 16 ritten, één voor elke situatie, met de versnelling die werkte.",
            "none": "Je `matches` geeft nog geen heel getal terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: de expert herinnert zich de rit die past bij de hele situatie, en de versnelling werkt in alle {n} situaties. Met de regel van oefening 1 slaat de auto af in {k}.",
            "off": "Een paarse cel verschilt van de versnelling die de expert van de course zich herinnert. Tel je elke eigenschap waarin de rit en de situatie overeenkomen?",
            "speed": "snelheid", "rows": ["vlak, licht", "vlak, zwaar", "heuvel, licht", "heuvel, zwaar"],
            "legend": "gestippeld: de versnelling is te hoog, de auto slaat af",
            "alt": "Dezelfde tabel van 16 situaties, met de versnelling die de expert van de course zich herinnert uit 16 onthouden ritten met jouw matches. Met de matches van de course is geen cel gestippeld: elke versnelling werkt. Een paarse cel verschilt van de expert van de course.",
        },
    },
}

_X0, _CW, _TOP, _RH = 92.0, 58.0, 26.0, 26.0   # the table of 16 situations: first column, column width, top, row height


def _table(gears: list, course: list, w: dict) -> tuple:
    """The table of the 16 situations with the gears given; the cells that differ from the course's are purple."""
    good = [works(s) for s in SITUATIONS]
    parts = [_t(4, 16, w["speed"], 10.5, 600, "var(--ea-ink-2)")]
    for c, speed in enumerate(SPEEDS):
        parts.append(_t(_X0 + c * _CW + (_CW - 4) / 2, 16, str(speed), 10.5, 600, "var(--ea-ink-2)", "middle"))
    wrong = 0
    for r, label in enumerate(w["rows"]):
        y = _TOP + r * _RH
        parts.append(_t(4, y + 15, label, 10.5, 400, "var(--ea-ink)"))
        for c in range(len(SPEEDS)):
            i = r * len(SPEEDS) + c
            off = gears[i] != course[i]
            wrong += off
            kind = "off" if off else "stalls" if gears[i] > good[i] else "works"
            parts += _cell(_X0 + c * _CW, y, _CW - 4, _RH - 5, str(gears[i]), kind)
    y = _TOP + 4 * _RH + 6
    parts += [_rect(4, y, 14, 10, "none", "var(--ea-ink-2)", "4 2"), _t(24, y + 9, w["legend"], 10, 400, "var(--ea-ink-2)")]
    return _svg(y + 16, w["alt"], parts), wrong


def novice_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["novice"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(s["speed"], dict(RULES)) for s in SITUATIONS])
    gears = [] if type(got) is not list else [_gear(x) for x in got]
    if len(gears) != len(SITUATIONS) or any(g is None for g in gears):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    f = numbers()
    svg, wrong = _table(gears, f["rule"], w)
    said = _note(w["right"].format(k=f["stalls"], n=len(SITUATIONS))) if not wrong else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def matches_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["matches"]
    fn = _fn(seen)

    def mine(case, situation):
        x = fn(copy.deepcopy(case), dict(situation))
        if type(x) is not int:
            raise TypeError("not a whole number")
        return x

    got = _STOPPED if fn is None else _call(lambda: [expert(s, mine) for s in SITUATIONS])
    if type(got) is not list or len(got) != len(SITUATIONS):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    f = numbers()
    svg, wrong = _table(got, f["recalled"], w)
    said = _note(w["right"].format(k=f["stalls"], n=len(SITUATIONS))) if not wrong else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# ======== the exercises ===================================================================================================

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

# exercise 1: novice
_N_HEAD = ("def novice(speed, rules):\n"
           "    gear = 1\n"
           "    for threshold in rules:\n")
_N_TAIL = ("            gear = rules[threshold]\n"
           "    return gear\n")


def _n(fill: str) -> str:
    return _N_HEAD + f"        if {fill}:\n" + _N_TAIL


_N_START = _n("...")
_N = _n("speed >= threshold")
_N_LATE = _n("speed > threshold")
_N_FLIP = _n("speed <= threshold")
_N_GEAR = _n("speed >= rules[threshold]")

# exercise 2: matches
_M_HEAD = ("def matches(case, situation):\n"
           "    count = 0\n"
           "    for feature in situation:\n")
_M_TAIL = ("            count = count + 1\n"
           "    return count\n")


def _m(fill: str) -> str:
    return _M_HEAD + f"        if {fill}:\n" + _M_TAIL


_M_START = _m("...")
_M = _m("case[feature] == situation[feature]")
_M_SPEED = _m('case["speed"] == situation["speed"]')
_M_DIFFER = _m("case[feature] != situation[feature]")
_M_ALWAYS = _m("feature in case")

EXERCISES = {
    "novice": FunctionBox(
        name="novice",
        function="novice",
        start=_N_START,
        solution=_N,
        visible=[(10, {10: 2}), (25, {10: 2, 20: 3, 30: 4})],
        hidden=[(0, {}), (5, {10: 2}), (9, dict(RULES)), (10, dict(RULES)), (30, dict(RULES)), (99, dict(RULES)),
                (3, dict(RULES)), (12, {5: 2, 10: 3})],
        first=[_DOTS],
        picture=novice_picture,
        mistakes=[
            Mistake("late", wrong=_N_LATE,
                    en="`{call}` gives {got}, and it should give {want}: at exactly the speed of a rule, your novice stays in the lower gear. The rule says to shift when the needle points to 10: does a `speed` equal to `threshold` count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij precies de snelheid van een regel blijft je beginner in de lagere versnelling. De regel zegt schakelen als de naald op 10 staat: telt een `speed` gelijk aan `threshold` mee?"),
            Mistake("flip", wrong=_N_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your novice shifts up while the speed is still below a threshold. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je beginner schakelt op terwijl de snelheid nog onder een drempel zit. Welke kant op gaat de vergelijking?"),
            Mistake("gear", wrong=_N_GEAR,
                    en="`{call}` gives {got}, and it should give {want}: you compare the speed with the gear of a rule, not with its speed. Which part of the rule book is the speed?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt de snelheid met de versnelling van een regel, en niet met de snelheid van de regel. Welk deel van het regelboek is de snelheid?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a rule: the speed has reached its threshold.",
                      "nl": "Vervang de `...` door de voorwaarde voor een regel: de snelheid heeft de drempel bereikt."},
            "arguments": {"en": "The check calls `{call}`, with a speed and a rule book, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(speed, rules)`?",
                          "nl": "De check roept `{call}` aan, met een snelheid en een regelboek, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(speed, rules)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each rule whose threshold the speed has reached set the gear?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Zet elke regel waarvan de snelheid de drempel bereikt heeft de versnelling?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold at any speed?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij elke snelheid?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return gear`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return gear`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: on which roads and with which loads does the rule stall?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op welke wegen en met welke lading slaat de auto af?"},
        },
    ),
    "matches": FunctionBox(
        name="matches",
        function="matches",
        start=_M_START,
        solution=_M,
        visible=[({"speed": 15, "road": "hill", "load": "light"}, {"speed": 15, "road": "flat", "load": "light"}),
                 ({"speed": 25, "road": "flat", "load": "heavy", "gear": 2}, {"speed": 35, "road": "hill", "load": "heavy"})],
        hidden=[({}, {}), ({"a": 1}, {"a": 1}), ({"a": 1, "b": 2}, {"a": 2, "b": 1}), (MEMORY[0], SITUATIONS[0]),
                (MEMORY[15], SITUATIONS[0]), (MEMORY[5], SITUATIONS[1]),
                ({"a": 1, "b": 2, "c": 3, "d": 4}, {"a": 1, "b": 2, "c": 3, "d": 5})],
        first=[_DOTS],
        picture=matches_picture,
        mistakes=[
            Mistake("speed", wrong=_M_SPEED,
                    en="`{call}` gives {got}, and it should give {want}: you compare only the speed, once for every feature, as the novice's rule does. Which feature does `feature` name in each round?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt alleen de snelheid, één keer voor elke eigenschap, zoals de regel van de beginner. Welke eigenschap noemt `feature` in elke ronde?"),
            Mistake("differ", wrong=_M_DIFFER,
                    en="`{call}` gives {got}, and it should give {want}: you count the features in which the drive and the situation differ. Which ones should the count hold?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de eigenschappen waarin de rit en de situatie verschillen. Welke moet de telling bevatten?"),
            Mistake("always", wrong=_M_ALWAYS,
                    en="`{call}` gives {got}, and it should give {want}: `feature in case` holds for every feature, so every remembered drive gets the same count. What should agree between `case` and `situation`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `feature in case` klopt voor elke eigenschap, dus krijgt elke onthouden rit dezelfde telling. Wat moet overeenkomen tussen `case` en `situation`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a match: `case` and `situation` agree on `feature`.",
                      "nl": "Vervang de `...` door de voorwaarde voor een overeenkomst: `case` en `situation` komen overeen in `feature`."},
            "arguments": {"en": "The check calls `{call}`, with a remembered drive and a situation, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(case, situation)`?",
                          "nl": "De check roept `{call}` aan, met een onthouden rit en een situatie, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(case, situation)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you count each feature in which `case` and `situation` agree?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je elke eigenschap waarin `case` en `situation` overeenkomen?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for any number of features?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij elk aantal eigenschappen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return count`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return count`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: in how many situations does the expert's gear stall?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in hoeveel situaties slaat de auto af met de versnelling van de expert?"},
        },
    ),
}

# The lesson is done when these are correct. "body" is the choice question at the end.
REQUIRED = ["novice", "matches", "body"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("novice", _N_START, "empty", None),
    ("novice", "", "empty", None),
    ("novice", _N, "correct", None),
    ("novice", _n("threshold <= speed"), "correct", None),
    ("novice", _n("not speed < threshold"), "correct", None),
    ("novice", _N_LATE, "wrong", "late"),
    ("novice", _N_FLIP, "wrong", "flip"),
    ("novice", _N_GEAR, "wrong", "gear"),
    ("novice", _n("speed >= threshold and threshold != 20"), "wrong", None),
    ("novice", _n("speed >= threshold and speed < 50"), "almost", None),
    ("novice", _n("speed >= treshold"), "error", None),
    ("novice", _N.replace("def novice(speed, rules):", "def novice(speed):"), "error", "arguments"),
    ("novice", _N.replace("    return gear\n", "    if gear < 0:\n        return gear\n"), "wrong", "unreached"),
    ("novice", _N.replace("    return gear\n", "    result = gear\n"), "wrong", "no-return"),
    ("novice", _N.replace("    return gear\n", "    print(gear)\n"), "wrong", "prints"),
    ("novice", _N.replace("    return gear\n", "    extra = ...\n    return gear\n"), "wrong", "dots-left"),
    ("novice", "x = 1\n", "wrong", "no-function"),
    ("matches", _M_START, "empty", None),
    ("matches", "", "empty", None),
    ("matches", _M, "correct", None),
    ("matches", _m("situation[feature] == case[feature]"), "correct", None),
    ("matches", _m("case.get(feature) == situation[feature]"), "correct", None),
    ("matches", _M_SPEED, "wrong", "speed"),
    ("matches", _M_DIFFER, "wrong", "differ"),
    ("matches", _M_ALWAYS, "wrong", "always"),
    ("matches", _m('case[feature] == situation[feature] and feature != "load"'), "wrong", None),
    ("matches", _m("case[feature] == situation[feature] and len(situation) < 4"), "almost", None),
    ("matches", _m("case[featur] == situation[feature]"), "error", None),
    ("matches", _M.replace("def matches(case, situation):", "def matches(case):"), "error", "arguments"),
    ("matches", _M.replace("    return count\n", "    if count < 0:\n        return count\n"), "wrong", "unreached"),
    ("matches", _M.replace("    return count\n", "    total = count\n"), "wrong", "no-return"),
    ("matches", _M.replace("    return count\n", "    print(count)\n"), "wrong", "prints"),
    ("matches", _M.replace("    return count\n", "    extra = ...\n    return count\n"), "wrong", "dots-left"),
    ("matches", "x = 1\n", "wrong", "no-function"),
]
