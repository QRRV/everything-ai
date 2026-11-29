# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-expert-systems: expert systems and the boom of the 1980s. A small expert system that
completes a computer order, the way XCON did for DEC: each rule is a dictionary with a list of conditions under "if"
and a conclusion under "then", and the facts of one order are a list. A function that tells whether a rule can fire,
since all its conditions are known; an inference engine that fires rules round after round, until a round finds
nothing new; and a choice about the knowledge acquisition bottleneck.

The rules are in the order the experts wrote them down, not in the order they are needed, so the engine needs more
than one round: in the order of the lesson, a graphics card needs a big power supply (round 1), which needs a big
case (round 2), and a big case with a graphics card needs an extra fan (round 3)."""
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-expert-systems"
LANGS = ("en", "nl")


# ======== the rules ======================================================================================================

RULES = [
    {"if": ["big_case", "graphics_card"], "then": "extra_fan"},
    {"if": ["big_power_supply"], "then": "big_case"},
    {"if": ["graphics_card"], "then": "big_power_supply"},
    {"if": ["wifi"], "then": "antenna"},
]
ORDER = ["graphics_card", "wifi"]                   # the order of the lesson: four rounds, the last finds nothing
PICTURE_FACTS = ["graphics_card", "big_case"]       # exercise 1's picture: the first and third rule can fire
THREE = {"if": ["graphics_card", "big_power_supply", "big_case"], "then": "extra_fan"}   # a rule with three conditions
EXAMPLE_RULES = [                                   # the worked example: one round is not enough
    {"if": ["printer_cable"], "then": "free_port"},
    {"if": ["printer"], "then": "printer_cable"},
]


def can_fire(rule: dict, facts: list) -> bool:
    """True when every condition of rule is among facts."""
    for condition in rule["if"]:
        if condition not in facts:
            return False
    return True


def rounds(rules: list, facts: list) -> list:
    """The new facts of each round of the inference engine, the last round (which finds nothing) included."""
    known = list(facts)
    out = []
    while not out or out[-1]:
        new = []
        for rule in rules:
            if can_fire(rule, known) and rule["then"] not in known:
                known.append(rule["then"])
                new.append(rule["then"])
        out.append(new)
    return out


def chain(rules: list, facts: list) -> list:
    """The facts after the inference engine is done: the facts, then every new fact in the order it came in."""
    return list(facts) + [fact for new in rounds(rules, facts) for fact in new]


def numbers() -> dict:
    """The numbers and outcomes the texts and tests rely on."""
    facts = list(["printer"])
    for rule in EXAMPLE_RULES:
        condition = rule["if"][0]
        if condition in facts:
            facts.append(rule["then"])
    return {"fire": [can_fire(r, PICTURE_FACTS) for r in RULES], "rounds": rounds(RULES, ORDER),
            "chain": chain(RULES, ORDER), "example": facts, "example_rounds": rounds(EXAMPLE_RULES, ["printer"])}


# ======== small pieces of pictures ========================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_CODE = "var(--ea-font-code)"
_CHAR = 6.3            # the width of one letter of code at 10.5px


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


def _chip(x: float, y: float, name: str, kind: str = "known") -> tuple:
    """A fact as a small box with its name in code, its top left at (x, y): known (filled, bold), faint (not known),
    missing (a dashed border in the color of mistakes). Gives the parts and the width."""
    width = len(name) * _CHAR + 10
    if kind == "missing":
        box, ink, weight = "fill:none;stroke:var(--ea-loss);stroke-width:1.3;stroke-dasharray:4 3", "var(--ea-loss-text)", 600
    elif kind == "faint":
        box, ink, weight = "fill:none;stroke:var(--ea-line);stroke-width:1", "var(--ea-ink-3)", 400
    else:
        box, ink, weight = "fill:var(--ea-inset);stroke:var(--ea-ink);stroke-width:1", "var(--ea-ink)", 600
    parts = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="18" rx="3" style="{box}"/>',
             _t(x + 5, y + 13, name, 10.5, weight, ink, "start", _CODE)]
    return parts, width


def _arrow(x1: float, y1: float, x2: float, y2: float) -> list:
    """A line with a small head at (x2, y2), going straight down, up or right."""
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    head = [(x2, y2), (x2 - 5 * dx - 3.5 * dy, y2 - 5 * dy - 3.5 * dx), (x2 - 5 * dx + 3.5 * dy, y2 - 5 * dy + 3.5 * dx)]
    points = " ".join(f"{px:.1f},{py:.1f}" for px, py in head)
    return [f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - 4 * dx:.1f}" y2="{y2 - 4 * dy:.1f}" '
            f'style="stroke:var(--ea-ink-2);stroke-width:1.3"/>',
            f'<polygon points="{points}" style="fill:var(--ea-ink-2)"/>']


def _rule(x: float, y: float, rule: dict, known: list | None = None) -> tuple:
    """A rule as its conditions, an arrow and its conclusion, from (x, y). With known, a condition that is not among
    known is faint. Gives the parts and where the rule ends."""
    parts = []
    for k, condition in enumerate(rule["if"]):
        if k:
            parts.append(_t(x + 4, y + 13, "+", 11, 600, "var(--ea-ink-2)"))
            x += 14
        kind = "known" if known is None or condition in known else "faint"
        more, width = _chip(x, y, condition, kind)
        parts += more
        x += width
    parts += _arrow(x + 4, y + 9, x + 20, y + 9)
    more, width = _chip(x + 24, y, rule["then"], "faint" if known is not None else "known")
    return parts + more, x + 24 + width


IDEA_TEXT = {
    "en": {"title": "An expert system: rules, facts and an engine",
           "rules": "rules, written down with experts", "engine": "inference engine",
           "does": "fires each rule it can, round after round", "facts": "facts of this order",
           "new": "new facts", "known": "known facts",
           "alt": "Three boxes. At the top, three rules written down with experts: a graphics card needs a big power "
                  "supply, a big power supply needs a big case, and wifi needs an antenna. In the middle, the inference "
                  "engine, which fires each rule it can, round after round. At the bottom, the facts of one order, "
                  "graphics card and wifi, with the new facts the engine adds. Arrows go from the rules to the engine, "
                  "from the facts to the engine, and from the engine back to the facts."},
    "nl": {"title": "Een expertsysteem: regels, feiten en een engine",
           "rules": "regels, opgeschreven met experts", "engine": "inference engine",
           "does": "laat ronde na ronde elke mogelijke regel vuren", "facts": "feiten van deze bestelling",
           "new": "nieuwe feiten", "known": "bekende feiten",
           "alt": "Drie vakken. Bovenaan drie regels, opgeschreven met experts: een videokaart heeft een grote voeding "
                  "nodig, een grote voeding een grote kast, en wifi een antenne. In het midden de inference engine: "
                  "deze laat ronde na ronde elke mogelijke regel vuren. Onderaan de feiten van één "
                  "bestelling, videokaart en wifi, met de nieuwe feiten van de engine. Pijlen gaan van de regels naar "
                  "de engine, van de feiten naar de engine, en van de engine terug naar de feiten."},
}


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    box = "fill:none;stroke:var(--ea-line);stroke-width:1.2"
    parts = [_t(0, 14, w["title"], 13, 600)]
    # the rules
    parts.append(f'<rect x="0.5" y="26" width="329" height="96" rx="6" style="{box}"/>')
    parts.append(_t(10, 42, w["rules"], 10.5, 400, "var(--ea-ink-2)"))
    for k, rule in enumerate([RULES[2], RULES[1], RULES[3]]):
        more, _ = _rule(10, 50 + k * 23, rule)
        parts += more
    # the engine
    parts += _arrow(165, 122, 165, 142)
    parts.append(f'<rect x="40.5" y="142" width="249" height="40" rx="6" '
                 f'style="fill:var(--ea-inset);stroke:var(--ea-ink);stroke-width:1.2"/>')
    parts.append(_t(165, 158, w["engine"], 12, 600, "var(--ea-ink)", "middle"))
    parts.append(_t(165, 174, w["does"], 10.5, 400, "var(--ea-ink-2)", "middle"))
    # the facts, with arrows both ways
    parts += _arrow(120, 202, 120, 182)
    parts.append(_t(114, 196, w["known"], 10, 400, "var(--ea-ink-2)", "end"))
    parts += _arrow(210, 182, 210, 202)
    parts.append(_t(216, 196, w["new"], 10, 400, "var(--ea-ink-2)"))
    parts.append(f'<rect x="0.5" y="202" width="329" height="70" rx="6" style="{box}"/>')
    parts.append(_t(10, 218, w["facts"], 10.5, 400, "var(--ea-ink-2)"))
    x = 10
    for name in ORDER:
        more, width = _chip(x, 226, name)
        parts += more
        x += width + 6
    x = 10
    for name in ["big_power_supply", "antenna", "big_case"]:
        parts.append(_t(x, 263, "+", 11, 600, "var(--ea-ink-2)"))
        more, width = _chip(x + 10, 249, name, "faint")
        parts += more
        x += width + 18
    return _svg(274, w["alt"], parts)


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


def _truths(got, n: int) -> list | None:
    """got as a list of n values `True` or `False`, or None."""
    if not isinstance(got, list) or len(got) != n or not all(isinstance(v, bool) for v in got):
        return None
    return list(got)


def _names(got) -> list | None:
    """got as a list of texts, or None."""
    if not isinstance(got, list) or not all(isinstance(v, str) for v in got):
        return None
    return list(got)


YOURS_TEXT = {
    "en": {
        "fire": {"title": "Which rules your function lets fire",
                 "intro": "The four rules of the lesson, with the facts `graphics_card` and `big_case`. A condition that is known is set in bold, one that is not known is faint, and on the right is what your `can_fire` says about each rule:",
                 "head": "can fire?", "yes": "yes", "no": "no",
                 "none": "Your `can_fire` does not give `True` or `False` for each rule yet: the picture appears when it does.",
                 "right": "Two rules can fire: the first, since both of its conditions are known, and the third. The second needs `big_power_supply`, and the fourth needs `wifi`.",
                 "off": "Your `can_fire` says {got} to the rule that gives `{then}`, and it should say {want}.",
                 "alt": "Four rules, each with its conditions, an arrow and its conclusion. The known facts are graphics card and big case. Next to each rule, yes or no: what your function says about whether that rule can fire."},
        "chain": {"title": "What your inference engine finds",
                  "intro": "The rules of the lesson, with the order `graphics_card` and `wifi`. Each row is one round of the engine, with the facts that round adds; a fact that is missing from your list has a dashed border:",
                  "order": "order", "round": "round {k}", "end": "round {k}: nothing new, the loop stops",
                  "none": "Your `chain` does not give back a list of facts yet: the picture appears when it does.",
                  "right": "Your list has all six facts. It takes three rounds to find them, since a new fact can make another rule fire, and a fourth round to see that nothing new comes.",
                  "missing": "Your list does not have {names}.",
                  "extra": "Your list also has {names}, and no rule gives that.",
                  "order_off": "Your list has the right facts in another order. The engine adds each new fact at the end, in the order in which the rules fire.",
                  "alt": "The order, graphics card and wifi, and below it a row for each round of the inference engine with the facts it adds: big power supply and antenna in round 1, big case in round 2, extra fan in round 3, and nothing in round 4. A fact that is missing from your list has a dashed border."},
    },
    "nl": {
        "fire": {"title": "Welke regels je functie laat vuren",
                 "intro": "De vier regels van de les, met de feiten `graphics_card` en `big_case`. Een voorwaarde die bekend is staat vet, een onbekende voorwaarde staat vaag, en rechts staat wat je `can_fire` over elke regel zegt:",
                 "head": "vuurt?", "yes": "ja", "no": "nee",
                 "none": "Je `can_fire` geeft nog niet voor elke regel `True` of `False`: de afbeelding verschijnt zodra dat zo is.",
                 "right": "Twee regels kunnen vuren: de eerste, met allebei de voorwaarden bekend, en de derde. Voor de tweede is `big_power_supply` nodig, en voor de vierde `wifi`.",
                 "off": "Je `can_fire` zegt {got} tegen de regel met de conclusie `{then}`, en het moet {want} zijn.",
                 "alt": "Vier regels, elk met de voorwaarden, een pijl en de conclusie. De bekende feiten zijn videokaart en grote kast. Naast elke regel ja of nee: wat je functie zegt over of de regel kan vuren."},
        "chain": {"title": "Wat je inference engine vindt",
                  "intro": "De regels van de les, met de bestelling `graphics_card` en `wifi`. Elke rij is één ronde van de engine, met de nieuwe feiten uit deze ronde; een feit dat in je lijst ontbreekt heeft een gestippelde rand:",
                  "order": "bestelling", "round": "ronde {k}", "end": "ronde {k}: niets nieuws, de loop stopt",
                  "none": "Je `chain` geeft nog geen lijst met feiten terug: de afbeelding verschijnt zodra dat zo is.",
                  "right": "Je lijst heeft alle zes de feiten. Er zijn drie rondes nodig om alle feiten te vinden, want een nieuw feit kan een andere regel laten vuren, en een vierde ronde om te zien dat er niets nieuws meer komt.",
                  "missing": "Je lijst mist {names}.",
                  "extra": "Je lijst heeft ook {names}, en geen enkele regel geeft dat.",
                  "order_off": "Je lijst heeft de goede feiten in een andere volgorde. De engine zet elk nieuw feit achteraan, in de volgorde waarin de regels vuren.",
                  "alt": "De bestelling, videokaart en wifi, en daaronder een rij voor elke ronde van de inference engine met de nieuwe feiten: grote voeding en antenne in ronde 1, grote kast in ronde 2, extra ventilator in ronde 3, en niets in ronde 4. Een feit dat in je lijst ontbreekt heeft een gestippelde rand."},
    },
}


def fire_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["fire"]
    fn = _fn(seen)
    got = _call(lambda: [fn({"if": list(r["if"]), "then": r["then"]}, list(PICTURE_FACTS)) for r in RULES]) \
        if fn is not None else None
    values = _truths(got, len(RULES)) if got is not _STOPPED else None
    if values is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    parts = [_t(330, 12, w["head"], 10.5, 400, "var(--ea-ink-2)", "end")]
    off = []
    for k, (rule, mine) in enumerate(zip(RULES, values)):
        y = 22 + k * 28
        more, _ = _rule(0, y, rule, PICTURE_FACTS)
        parts += more
        right = can_fire(rule, PICTURE_FACTS)
        word = w["yes"] if mine else w["no"]
        if mine != right:
            parts.append(f'<rect x="284" y="{y - 1:.1f}" width="46" height="20" rx="3" '
                         f'style="fill:none;stroke:var(--ea-loss);stroke-width:1.2;stroke-dasharray:3 3"/>')
            off.append(w["off"].format(got=word, then=rule["then"], want=w["yes"] if right else w["no"]))
        parts.append(_t(307, y + 13, word, 11.5, 600 if mine else 400,
                        "var(--ea-loss-text)" if mine != right else ("var(--ea-ink)" if mine else "var(--ea-ink-2)"),
                        "middle"))
    svg = _svg(22 + len(RULES) * 28, w["alt"], parts)
    said = _note(" ".join(off), _LOSS_UI) if off else _note(w["right"])
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def _listed(names: list, lang: str) -> str:
    words = [f"`{n}`" for n in names]
    joined = {"en": " and ", "nl": " en "}[lang]
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + joined + words[-1]


def chain_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["chain"]
    fn = _fn(seen)
    got = _call(lambda: fn([{"if": list(r["if"]), "then": r["then"]} for r in RULES], list(ORDER))) \
        if fn is not None else None
    mine = _names(got) if got is not _STOPPED else None
    if mine is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    rows = [(w["order"], list(ORDER))] + [(w["round"].format(k=k + 1), new) for k, new in enumerate(rounds(RULES, ORDER))]
    parts = []
    for r, (label, names) in enumerate(rows):
        y = 8 + r * 28
        if not names:
            parts.append(_t(0, y + 13, w["end"].format(k=r), 11, 400, "var(--ea-ink-2)"))
            continue
        parts.append(_t(0, y + 13, label, 11, 600, "var(--ea-ink)"))
        x = 70
        for name in names:
            more, width = _chip(x, y, name, "known" if name in mine else "missing")
            parts += more
            x += width + 6
    svg = _svg(len(rows) * 28, w["alt"], parts)
    right = chain(RULES, ORDER)
    missing = [n for n in right if n not in mine]
    extra = [n for n in mine if n not in right]
    off = []
    if missing:
        off.append(w["missing"].format(names=_listed(missing, lang)))
    if extra:
        off.append(w["extra"].format(names=_listed(sorted(set(extra), key=extra.index), lang)))
    if not off and mine != right:
        off.append(w["order_off"])
    said = _note(" ".join(off), _LOSS_UI) if off else _note(w["right"])
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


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

# exercise 1: can_fire
_F_HEAD = ("def can_fire(rule, facts):\n"
           "    for condition in rule[\"if\"]:\n")
_F_END = ("            return False\n"
          "    return True\n")


def _f(test: str) -> str:
    return _F_HEAD + f"        if {test}:\n" + _F_END


_F_START = _f("...")
_F = _f("condition not in facts")
_F_INVERTED = _f("condition in facts")
_F_ALWAYS = _f('condition not in rule["if"]')

# exercise 2: chain
_H_HEAD = ("def chain(rules, facts):\n"
           "    found = 1\n")
_H_END = ("        found = 0\n"
          "        for rule in rules:\n"
          "            if can_fire(rule, facts) and rule[\"then\"] not in facts:\n"
          "                facts.append(rule[\"then\"])\n"
          "                found = found + 1\n"
          "    return facts\n")


def _h(test: str) -> str:
    return _H_HEAD + f"    while {test}:\n" + _H_END


_H_START = _h("...")
_H = _h("found > 0")
_H_NEVER = _h("found == 0")
_H_ONE = _h("found == 1")

EXERCISES = {
    "fire": FunctionBox(
        name="fire",
        function="can_fire",
        start=_F_START,
        solution=_F,
        visible=[(RULES[0], ["graphics_card", "big_case"]), (RULES[0], ["graphics_card"])],
        hidden=[(RULES[0], ["big_case"]), (RULES[0], []), (RULES[0], ["wifi", "big_case", "antenna", "graphics_card"]),
                (RULES[1], ["big_power_supply"]), (RULES[1], ["graphics_card"]), (RULES[2], ["graphics_card", "wifi"]),
                (RULES[3], ["graphics_card"]), (RULES[3], ["wifi"]),
                (THREE, ["big_case", "graphics_card", "big_power_supply"]), (THREE, ["graphics_card", "big_case"])],
        first=[_DOTS],
        picture=fire_picture,
        mistakes=[
            Mistake("inverted", wrong=_F_INVERTED,
                    en="`{call}` gives {got}, and it should give {want}: your test is `True` for a condition that is known, so the function says no as soon as it finds one. Which conditions should make it say no?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test is `True` bij een voorwaarde die bekend is, dus zegt je functie nee zodra de functie er een vindt. Bij welke voorwaarden moet het nee worden?"),
            Mistake("always", wrong=_F_ALWAYS,
                    en="`{call}` gives {got}, and it should give {want}: your test looks for the condition in the rule itself, where it always is, so the function never says no. Where should it look for the condition?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test zoekt de voorwaarde in de regel zelf, en daar staat de voorwaarde altijd, dus zegt je functie nooit nee. Waar moet je functie de voorwaarde zoeken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that is `True` when `condition` is missing from `facts`.",
                      "nl": "Vervang de `...` door een test die `True` is als `condition` ontbreekt in `facts`."},
            "arguments": {"en": "The check calls `{call}`, with a rule and a list of facts, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rule, facts)`?",
                          "nl": "De check roept `{call}` aan, met een regel en een lijst met feiten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rule, facts)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your test `True` exactly when `condition` is missing from `facts`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je test precies `True` als `condition` ontbreekt in `facts`?"},
            "almost": {"en": "Right for the rule of the lesson. But `{call}` gives {got}, and it should give {want}. Does your test use `condition` and `facts`, and no fixed names of facts?",
                       "nl": "Goed voor de regel van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je test `condition` en `facts`, en geen vaste namen van feiten?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still have `return False` in the loop and `return True` under it?",
                          "nl": "Met `{call}` geeft je functie niets terug. Staat er nog `return False` in de loop en `return True` eronder?"},
            "correct": {"en": "Right in all {n} cases. One missing condition is enough to say no; only when every condition is known can the rule fire. In the picture: which rules can fire with these two facts?",
                        "nl": "Goed in alle {n} gevallen. Eén ontbrekende voorwaarde is genoeg voor nee; de regel kan alleen vuren als elke voorwaarde bekend is. In de afbeelding: welke regels kunnen vuren met deze twee feiten?"},
        },
    ),
    "chain": FunctionBox(
        name="chain",
        function="chain",
        start=_H_START,
        solution=_H,
        names={"can_fire": can_fire},
        visible=[(RULES, ORDER)],
        hidden=[(RULES, ["wifi"]), (RULES, []), (RULES, ["big_power_supply"]), (RULES, ["graphics_card"]),
                (list(reversed(RULES)), ORDER), (RULES, ["graphics_card", "big_case"]), (EXAMPLE_RULES, ["printer"]),
                (RULES, ["graphics_card", "wifi", "printer"]), (RULES + EXAMPLE_RULES, ["printer", "graphics_card"])],
        first=[_DOTS],
        picture=chain_picture,
        mistakes=[
            Mistake("never", wrong=_H_NEVER,
                    en="`{call}` gives {got}, and it should give {want}: your test is `False` at the start, when `found` is 1, so not a single round runs. When should the loop go on?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test is `False` aan het begin, als `found` 1 is, dus loopt er geen enkele ronde. Wanneer moet de loop doorgaan?"),
            Mistake("one", wrong=_H_ONE,
                    en="`{call}` gives {got}, and it should give {want}: your loop goes on only after a round that found exactly one new fact, so a round that finds two stops it. When should the loop go on?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loop gaat alleen door na een ronde met precies één nieuw feit, dus stopt een ronde met twee nieuwe feiten de loop. Wanneer moet de loop doorgaan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test on `found`: the loop should go on as long as the last round found a new fact.",
                      "nl": "Vervang de `...` door een test op `found`: de loop moet doorgaan zolang de vorige ronde een nieuw feit vond."},
            "arguments": {"en": "The check calls `{call}`, with a list of rules and a list of facts, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rules, facts)`?",
                          "nl": "De check roept `{call}` aan, met een lijst met regels en een lijst met feiten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rules, facts)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your loop go on exactly as long as the last round found something?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat je loop precies door zolang de vorige ronde iets vond?"},
            "almost": {"en": "Right for the order of the lesson. But `{call}` gives {got}, and it should give {want}. Does your test look only at `found`?",
                       "nl": "Goed voor de bestelling van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Kijkt je test alleen naar `found`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return facts`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return facts`?"},
            "slow": {"en": "Your `chain` is still not done after a few seconds: the `while` loop goes on after a round that found nothing new. Is your test `False` when `found` is 0?",
                     "nl": "Je `chain` is na een paar seconden nog niet klaar: de `while`-loop gaat door na een ronde zonder nieuw feit. Is je test `False` als `found` 0 is?"},
            "correct": {"en": "Right in all {n} cases. Your inference engine goes through the rules round after round, until a round finds nothing new. In the picture: in which round does each fact come in?",
                        "nl": "Goed in alle {n} gevallen. Je inference engine gaat ronde na ronde door de regels, tot een ronde niets nieuws vindt. In de afbeelding: in welke ronde komt elk feit erbij?"},
        },
    ),
}

# The lesson is done when these are correct. "bottleneck" is the choice question at the end.
REQUIRED = ["fire", "chain", "bottleneck"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("fire", _F_START, "empty", None),
    ("fire", "", "empty", None),
    ("fire", _F, "correct", None),
    ("fire", _f("not condition in facts"), "correct", None),
    ("fire", _f("facts.count(condition) == 0"), "correct", None),
    ("fire", _F_INVERTED, "wrong", "inverted"),
    ("fire", _F_ALWAYS, "wrong", "always"),
    ("fire", _f('condition == "wifi"'), "wrong", None),
    ("fire", _f('condition not in facts and condition != "wifi"'), "almost", None),
    ("fire", _f("condition not in fact"), "error", None),
    ("fire", _F.replace("def can_fire(rule, facts):", "def can_fire(rule):"), "error", "arguments"),
    ("fire", _F.replace("            return False\n", "            missing = condition\n").replace("    return True\n", ""),
     "wrong", "no-return"),
    ("fire", _F.replace("    return True\n", "    print(True)\n"), "wrong", "prints"),
    ("fire", _F.replace("    return True\n", "    extra = ...\n    return True\n"), "wrong", "dots-left"),
    ("fire", "x = 1\n", "wrong", "no-function"),
    ("chain", _H_START, "empty", None),
    ("chain", "", "empty", None),
    ("chain", _H, "correct", None),
    ("chain", _h("found != 0"), "correct", None),
    ("chain", _h("found"), "correct", None),
    ("chain", _h("0 < found"), "correct", None),
    ("chain", _H_NEVER, "wrong", "never"),
    ("chain", _H_ONE, "wrong", "one"),
    ("chain", _h("found > 0 and len(facts) < 5"), "wrong", None),
    ("chain", _h("found > 0 and len(facts) < 6"), "almost", None),
    ("chain", _h("found >= 0"), "slow", None),
    ("chain", _h("fund > 0"), "error", None),
    ("chain", _H.replace("def chain(rules, facts):", "def chain(rules):"), "error", "arguments"),
    ("chain", _H.replace("    return facts\n", ""), "wrong", "no-return"),
    ("chain", _H.replace("    return facts\n", "    print(facts)\n"), "wrong", "prints"),
    ("chain", _H.replace("    return facts\n", "    extra = ...\n    return facts\n"), "wrong", "dots-left"),
    ("chain", "x = 1\n", "wrong", "no-function"),
]
