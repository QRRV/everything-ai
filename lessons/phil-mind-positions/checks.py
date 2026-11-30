# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-mind-positions: four answers to the question what a mind is. Dualism makes mind and body
two kinds of thing, behaviorism looks only at behavior, the identity theory makes pain one kind of brain state, and
functionalism says pain is whatever plays the role of pain, so it can run on neurons, on silicon or on something else
(multiple realizability). The course describes six beings by what they are made of, the state inside, what causes
that state, what the state causes, and what shows on the outside. The worked example applies the course's behaviorist
and identity tests; the learner writes functionalist, which asks whether a being's inner state plays a role, and
materials, which lists the materials of the beings whose inner state plays it. The pictures show the three verdicts
for the six beings, with the learner's functionalist, and the role of pain with the materials the learner's
materials finds. And a choice: which position says that pain just is a process in brains of neurons?

Sources, read on 30 November 2026, all from the Stanford Encyclopedia of Philosophy. J. Levin, "Functionalism" (first
published 2004, revised 4 April 2023): functionalism is "the doctrine that what makes something a thought, desire,
pain" or another mental state depends "solely on its function, or the role it plays"; it takes "the identity of a
mental state to be determined by its causal relations to sensory stimulations, other mental states, and behavior";
a simple example: pain as "the state that tends to be caused by bodily injury" and that tends "to cause wincing or
moaning"; pain "can be realized by different types of physical states in different kinds of creatures", it is
"multiply realized"; the identity thesis "holds that each type of mental state is identical with a particular type of
neural state", and "This thesis seems to entail that no creatures with brains unlike ours can share our sensations,
beliefs, and desires"; "silicon-based states of hypothetical Martians or inorganic states of hypothetical androids";
"physically disparate entities can all be hearts as long as they function to circulate blood in a living organism";
the "machine state" theories "most firmly associated with Hilary Putnam (1960, 1967)", with "a Turing machine (an
idealized finite state digital computer)"; logical behaviorism holds that "all statements about mental states and
processes are equivalent in meaning to statements about behavioral dispositions"; objections: holism, the causal
exclusion problem, and qualia: "no such characterizations can capture the phenomenal character, or "qualia"";
among them "inverted qualia" and "absent qualia". R. Weir, "Dualism" (first published
2003, revised 17 October 2025): dualism is "the theory that mind and body – or the mental and the physical – are, in
some fundamental sense, different kinds of things."; for Descartes (1596-1650), mind and body are distinct substances,
characterized by thought and by extension; "the problem of mind-body interaction gains its status as the leading
objection to dualism"; Gilbert Ryle's "The Concept of Mind" (1949) calls Cartesian dualism the "official doctrine".
G. Graham, "Behaviorism" (2000, revised 2010, archived spring 2014): analytical or logical behaviorism is "a theory
within philosophy about the meaning or semantics of mental terms or concepts" (Ryle, Wittgenstein); psychological
behaviorism is "a research program within psychology" (Pavlov, Thorndike, John Watson 1878-1958, B. F. Skinner
1904-90); "Critics have charged that we can never escape from using mental terms in the characterization of the
meaning of mental terms."; "To be in pain, for example, is not merely to produce appropriate pain behavior under the
right environmental circumstances." J. J. C. Smart, "The Mind/Brain Identity Theory" (2000, revised 2007): "The
identity theory of mind holds that states and processes of the mind are identical to states and processes of the
brain."; U. T. Place, "Is Consciousness a Brain Process?" (1956), and Smart (1959); Place's example "lightning is an
electric discharge". W. Ramsey, "Eliminative Materialism" (2003, revised 12 November 2024): "the radical claim that
our ordinary, common-sense understanding of the mind is deeply wrong"; some mental states "do not actually exist and
have no role to play in a mature science of the mind"; Paul and Patricia Churchland, "Eliminative Materialism and the
Propositional Attitudes" (1981); "We dropped demons from our current ontology"; critics answer that theory "cannot
outweigh the evidence provided by everyday, ordinary experience of our own minds". From J. R. Searle, "Minds,
Brains, and Programs" (1980), as in the lesson phil-chinese-room: strong AI says "the appropriately programmed
computer really is a mind"; and Searle's later "Syntax by itself is neither constitutive of nor sufficient for
semantics." The six beings, the names B7, S7,
B2 and G4, the gel and the two roles are the course's own example. Every value a learner's code gives back is shown
through html.escape."""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-mind-positions"
LANGS = ("en", "nl")

# ======== the six beings ==================================================================================================

# Each being: what it is made of, the state inside it, what brings that state about, what the state brings about
# (other states inside, and behavior), and what shows on the outside. B7 is the course's name for the kind of brain
# state that pain is, according to the identity theory; S7, B2 and G4 are other states.
BEINGS = [
    {"name": "person", "made_of": "neurons", "inside": "B7", "cause": "damage",
     "effects": ["want it to stop", "think something is wrong", "say ouch"], "shows": ["say ouch"]},
    {"name": "android", "made_of": "silicon", "inside": "S7", "cause": "damage",
     "effects": ["want it to stop", "think something is wrong", "say ouch"], "shows": ["say ouch"]},
    {"name": "actor", "made_of": "neurons", "inside": "B2", "cause": "script",
     "effects": ["say ouch"], "shows": ["say ouch"]},
    {"name": "stoic", "made_of": "neurons", "inside": "B7", "cause": "damage",
     "effects": ["want it to stop", "think something is wrong"], "shows": []},
    {"name": "doll", "made_of": "plastic", "inside": "switch on", "cause": "button",
     "effects": ["say ouch"], "shows": ["say ouch"]},
    {"name": "martian", "made_of": "gel", "inside": "G4", "cause": "damage",
     "effects": ["want it to stop", "think something is wrong", "flash blue"], "shows": ["flash blue"]},
]
PERSON, ANDROID, ACTOR, STOIC, DOLL, MARTIAN = BEINGS

# A role: what brings a state about, and what the state must bring about. PAIN is the course's simple role of pain.
PAIN = {"cause": "damage", "effects": ["want it to stop", "think something is wrong"]}
OUCH = {"cause": "damage", "effects": ["say ouch"]}
ACTING = {"cause": "script", "effects": ["say ouch"]}
PRESSED = {"cause": "button", "effects": ["say ouch"]}

PAIN_SIGNS = ["wince", "say ouch"]   # what a behaviorist counts as showing pain, in people


def behaviorist(being):
    for sign in PAIN_SIGNS:
        if sign in being["shows"]:
            return True
    return False


def identity(being):
    return being["inside"] == "B7"


def functionalist(being, role):
    if being["cause"] != role["cause"]:
        return False
    for effect in role["effects"]:
        if effect not in being["effects"]:
            return False
    return True


def materials(beings, role):
    found = []
    for being in beings:
        stuff = being["made_of"]
        if functionalist(being, role):
            if stuff not in found:
                found.append(stuff)
    return found


def numbers() -> dict:
    return {"beings": len(BEINGS),
            "behaviorist": [b["name"] for b in BEINGS if behaviorist(b)],
            "identity": [b["name"] for b in BEINGS if identity(b)],
            "functionalist": [b["name"] for b in BEINGS if functionalist(b, PAIN)],
            "materials": materials(BEINGS, PAIN), "ouch": materials(BEINGS, OUCH),
            "all_materials": sorted({b["made_of"] for b in BEINGS})}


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


def _arrow(x1: float, y: float, x2: float) -> list:
    """A short arrow from left to right."""
    return [_line(x1, y, x2, y), _line(x2 - 4, y - 3, x2, y), _line(x2 - 4, y + 3, x2, y)]


IDEA_TEXT = {
    "en": {
        "titles": ["Dualism", "Behaviorism", "Identity theory", "Functionalism"],
        "mind": ["mind", "thinks"], "body": ["body", "in space"],
        "dual": ["two kinds of thing; how", "can a mind move a body?"],
        "damage": "damage", "ouch": "ouch",
        "beh": ["only what shows counts;", "the inside is not asked"],
        "pain": "pain", "in": "in neurons",
        "ident": ["pain is one kind of brain", "state, and nothing else"],
        "role": "role", "stop": ["want it", "to stop"], "chips": ["neurons", "silicon", "gel"],
        "func": ["pain is whatever plays", "the role, in any material"],
        "alt": "Four panels. Dualism: a mind that thinks and a body in space, two kinds of thing, with a question mark between them: how can a mind move a body? Behaviorism: damage goes into a closed box with a question mark, and ouch comes out; only what shows counts. Identity theory: pain equals B7 in neurons, one kind of brain state. Functionalism: damage goes into a role, and the wish that it stops comes out; neurons, silicon or gel can each play the role.",
    },
    "nl": {
        "titles": ["Dualisme", "Behaviorisme", "Identiteitstheorie", "Functionalisme"],
        "mind": ["geest", "denkt"], "body": ["lichaam", "in de ruimte"],
        "dual": ["twee soorten dingen; hoe", "beweegt een geest een lichaam?"],
        "damage": "schade", "ouch": "au",
        "beh": ["alleen wat je ziet telt;", "naar binnen kijk je niet"],
        "pain": "pijn", "in": "in neuronen",
        "ident": ["pijn is één soort proces", "in de hersenen, meer niet"],
        "role": "rol", "stop": ["wil dat", "het stopt"], "chips": ["neuronen", "silicium", "gel"],
        "func": ["pijn is wat de rol speelt,", "in welk materiaal ook"],
        "alt": "Vier panelen. Dualisme: een geest die denkt en een lichaam in de ruimte, twee soorten dingen, met een vraagteken ertussen: hoe beweegt een geest een lichaam? Behaviorisme: schade gaat een gesloten doos met een vraagteken in, en au komt eruit; alleen wat je ziet telt. Identiteitstheorie: pijn is gelijk aan B7 in neuronen, één soort proces in de hersenen. Functionalisme: schade gaat een rol in, en de wens dat het stopt komt eruit; neuronen, silicium of gel kunnen elk de rol spelen.",
    },
}

_PW, _PH = 161.0, 124.0   # one panel of the idea picture


def _caption(x: float, y: float, lines: list) -> list:
    return [_t(x + 8, y + 96 + 13 * k, line, 9, 400, "var(--ea-ink-2)") for k, line in enumerate(lines)]


def _dualism(x: float, y: float, w: dict) -> list:
    parts = [_rect(x + 9, y + 28, 64, 40, "var(--ea-page)", "var(--ea-ink-2)", "3 2"),
             _t(x + 41, y + 45, w["mind"][0], 11, 600, "var(--ea-ink)", "middle"),
             _t(x + 41, y + 59, w["mind"][1], 8.5, 400, "var(--ea-ink-2)", "middle"),
             _rect(x + 88, y + 28, 64, 40, "var(--ea-page)", "var(--ea-ink-2)"),
             _t(x + 120, y + 45, w["body"][0], 11, 600, "var(--ea-ink)", "middle"),
             _t(x + 120, y + 59, w["body"][1], 8.5, 400, "var(--ea-ink-2)", "middle"),
             _line(x + 75, y + 52, x + 86, y + 52), _t(x + 80.5, y + 46, "?", 11, 700, "var(--ea-ink)", "middle")]
    return parts + _caption(x, y, w["dual"])


def _behaviorism(x: float, y: float, w: dict) -> list:
    parts = [_t(x + 8, y + 52, w["damage"], 9.5, 400, "var(--ea-ink-2)")] + _arrow(x + 44, y + 49, x + 56)
    parts += [_rect(x + 58, y + 34, 44, 30, "var(--ea-ink-3)", "var(--ea-ink-2)"),
              _t(x + 80, y + 53, "?", 12, 700, "var(--ea-page)", "middle")]
    parts += _arrow(x + 104, y + 49, x + 118) + [_t(x + 122, y + 53, w["ouch"], 10.5, 600, "var(--ea-ink)", "start", _MONO)]
    return parts + _caption(x, y, w["beh"])


def _identity(x: float, y: float, w: dict) -> list:
    parts = [_t(x + 12, y + 54, w["pain"], 12, 600, "var(--ea-ink)"), _t(x + 50, y + 54, "=", 13, 600, "var(--ea-ink)"),
             _rect(x + 66, y + 32, 84, 34, "var(--ea-page)", "var(--ea-ink-2)"),
             _t(x + 108, y + 48, "B7", 11, 600, "var(--ea-ink)", "middle", _MONO),
             _t(x + 108, y + 60, w["in"], 8.5, 400, "var(--ea-ink-2)", "middle")]
    return parts + _caption(x, y, w["ident"])


def _functionalism(x: float, y: float, w: dict) -> list:
    parts = [_t(x + 8, y + 45, w["damage"], 9.5, 400, "var(--ea-ink-2)")] + _arrow(x + 44, y + 42, x + 56)
    parts += [_rect(x + 58, y + 31, 44, 22, "var(--ea-page)", "var(--ea-ink)"),
              _t(x + 80, y + 46, w["role"], 10.5, 600, "var(--ea-ink)", "middle")]
    parts += _arrow(x + 104, y + 42, x + 116)
    parts += [_t(x + 119, y + 40, w["stop"][0], 8.5, 400, "var(--ea-ink-2)"), _t(x + 119, y + 50, w["stop"][1], 8.5, 400, "var(--ea-ink-2)")]
    widths = [10 + 5 * len(c) for c in w["chips"]]
    cx = x + (_PW - sum(widths) - 5 * (len(widths) - 1)) / 2
    for chip, width in zip(w["chips"], widths):
        parts += [_line(cx + width / 2, y + 68, x + 80, y + 53, "var(--ea-ink-3)", 1, "2 2"),
                  _rect(cx, y + 68, width, 16, "var(--ea-data-wash)", "var(--ea-data)"),
                  _t(cx + width / 2, y + 79.5, chip, 9, 400, "var(--ea-data-text)", "middle")]
        cx += width + 5
    return parts + _caption(x, y, w["func"])


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    parts = []
    for k, draw in enumerate((_dualism, _behaviorism, _identity, _functionalism)):
        x, y = (k % 2) * (_PW + 8), (k // 2) * (_PH + 8)
        parts += [_rect(x + 0.6, y + 0.6, _PW - 1.2, _PH - 1.2, "var(--ea-inset)", "var(--ea-line)"),
                  _t(x + 8, y + 16, w["titles"][k], 11, 600, "var(--ea-ink)")]
        parts += draw(x, y, w)
    return _svg(2 * _PH + 8, w["alt"], parts)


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


def _judged(fn):
    """The learner's functionalist, made to give back True or False or stop."""
    def mine(being, role):
        got = fn(copy.deepcopy(being), copy.deepcopy(role))
        if type(got) is not bool:
            raise TypeError("not True or False")
        return got
    return mine


def _listed(fn):
    """The learner's materials, made to give back a list of texts or stop."""
    def mine(beings, role):
        got = fn(copy.deepcopy(beings), copy.deepcopy(role))
        if type(got) is not list or any(type(x) is not str for x in got):
            raise TypeError("not a list of texts")
        return got
    return mine


YOURS_TEXT = {
    "en": {
        "functionalist": {
            "title": "Your functionalist and the six beings",
            "intro": "For each of the six beings: what the course's behaviorist test says, what the identity test says, and what your `functionalist` says with the role `PAIN`. A filled cell is a yes.",
            "none": "Your `functionalist` does not give back `True` or `False` yet. The picture appears when it does.",
            "right": "Right: your functionalism says yes to the person, the android, the stoic and the martian, on three materials. Behaviorism counts the actor and the doll and misses the stoic and the martian; the identity theory misses the android and the martian.",
            "off": "A purple cell differs from the course's functionalism. Does your `functionalist` check that the being has every effect of the role?",
        },
        "materials": {
            "title": "Your materials for the role of pain",
            "intro": "The role `PAIN`, and the six beings: a filled box is a being whose inner state plays the role, according to the course's `functionalist`. Below, the list your `materials` gives back.",
            "none": "Your `materials` does not give back a list of texts yet, such as `[\"neurons\"]`. The picture appears when it does.",
            "right": "Right: one role, three materials. If functionalism is right, the person, the android and the martian are in pain in the same sense, on neurons, on silicon and on gel: multiple realizability.",
            "off": "A purple material differs from the course's list. Does your `materials` take the material of each being whose inner state plays the role, and each material once?",
        },
        "heads": ["behaviorism", "identity", "functionalism"], "subs": ["course", "course", "yours"],
        "yes": "yes", "no": "no", "cause": "cause:", "effects": "effects:", "yours": "your materials:",
        "missing": "missing:", "empty": "(empty list)",
        "names": {"person": "person", "android": "android", "actor": "actor", "stoic": "stoic", "doll": "doll", "martian": "martian"},
        "stuff": {"neurons": "neurons", "silicon": "silicon", "plastic": "plastic", "gel": "gel"},
        "alt_verdicts": "The six beings with three verdicts each, behaviorism, identity and your functionalism: {rows}.",
        "alt_materials": "The role of pain, the six beings, and the materials your materials gives back: {found}.",
    },
    "nl": {
        "functionalist": {
            "title": "Jouw functionalist en de zes wezens",
            "intro": "Voor elk van de zes wezens: wat de behavioristische test van de course zegt, wat de identiteitstest zegt, en wat je `functionalist` zegt met de rol `PAIN`. Een gevuld vakje is een ja.",
            "none": "Je `functionalist` geeft nog geen `True` of `False` terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: je functionalisme zegt ja tegen de persoon, de androïde, de stoïcijn en de marsbewoner, op drie materialen. Het behaviorisme telt de acteur en de pop mee en mist de stoïcijn en de marsbewoner; de identiteitstheorie mist de androïde en de marsbewoner.",
            "off": "Een paars vakje verschilt van het functionalisme van de course. Controleert je `functionalist` of het wezen elk gevolg van de rol heeft?",
        },
        "materials": {
            "title": "Jouw materialen voor de rol van pijn",
            "intro": "De rol `PAIN`, en de zes wezens: een gevuld vak is een wezen waarvan het proces binnenin de rol speelt, volgens de `functionalist` van de course. Daaronder de lijst die je `materials` teruggeeft.",
            "none": "Je `materials` geeft nog geen lijst met teksten terug, zoals `[\"neurons\"]`. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: één rol, drie materialen. Klopt het functionalisme, dan hebben de persoon, de androïde en de marsbewoner pijn in dezelfde zin, op neuronen, op silicium en op gel: meervoudige realiseerbaarheid.",
            "off": "Een paars materiaal verschilt van de lijst van de course. Neemt je `materials` het materiaal van elk wezen waarvan het proces binnenin de rol speelt, en elk materiaal één keer?",
        },
        "heads": ["behaviorisme", "identiteit", "functionalisme"], "subs": ["course", "course", "jouw code"],
        "yes": "ja", "no": "nee", "cause": "oorzaak:", "effects": "gevolgen:", "yours": "jouw materialen:",
        "missing": "ontbreekt:", "empty": "(lege lijst)",
        "names": {"person": "persoon", "android": "androïde", "actor": "acteur", "stoic": "stoïcijn", "doll": "pop", "martian": "marsbewoner"},
        "stuff": {"neurons": "neuronen", "silicon": "silicium", "plastic": "plastic", "gel": "gel"},
        "alt_verdicts": "De zes wezens met elk drie oordelen, behaviorisme, identiteit en je functionalisme: {rows}.",
        "alt_materials": "De rol van pijn, de zes wezens, en de materialen die je materials teruggeeft: {found}.",
    },
}

_COLS = [152.0, 216.0, 286.0]   # the centers of the three columns of verdicts
_ROW = 21.0


def _cell(cx: float, y: float, yes: bool, w: dict, differs: bool = False) -> list:
    stroke = "var(--ea-loss)" if differs else "var(--ea-data)"
    dash = "3 2" if differs else ""
    if yes:
        ink = "var(--ea-loss-text)" if differs else "var(--ea-data-text)"
        return [_rect(cx - 17, y + 3, 34, 15, "var(--ea-data-wash)", stroke, dash),
                _t(cx, y + 14, w["yes"], 9.5, 600, ink, "middle")]
    out = [_t(cx, y + 14, w["no"], 9.5, 400, "var(--ea-loss-text)" if differs else "var(--ea-ink-3)", "middle")]
    return ([_rect(cx - 17, y + 3, 34, 15, "none", stroke, dash)] + out) if differs else out


def verdicts_svg(said: list, w: dict) -> tuple:
    """The three verdicts for the six beings; a verdict of the learner's that differs from the course's is purple.
    Gives the svg and the number of verdicts that differ."""
    parts = []
    for k, cx in enumerate(_COLS):
        parts += [_t(cx, 12, w["heads"][k], 8.8, 600, "var(--ea-ink)", "middle"),
                  _t(cx, 23, w["subs"][k], 8.5, 400, "var(--ea-ink-2)", "middle")]
    off, rows = 0, []
    for k, (being, mine) in enumerate(zip(BEINGS, said)):
        y = 30 + k * _ROW
        parts.append(_line(4, y, 326, y, "var(--ea-line)", 1))
        parts += [_t(8, y + 14, w["names"][being["name"]], 10, 600, "var(--ea-ink)"),
                  _t(80, y + 14, w["stuff"][being["made_of"]], 9, 400, "var(--ea-ink-2)")]
        differs = mine != functionalist(being, PAIN)
        off += differs
        parts += _cell(_COLS[0], y, behaviorist(being), w) + _cell(_COLS[1], y, identity(being), w)
        parts += _cell(_COLS[2], y, mine, w, differs)
        rows.append(f'{w["names"][being["name"]]} ' + " ".join(w["yes"] if v else w["no"] for v in
                                                                (behaviorist(being), identity(being), mine)))
    alt = w["alt_verdicts"].format(rows="; ".join(rows))
    return _svg(30 + len(BEINGS) * _ROW + 4, alt, parts), off


def materials_svg(found: list, w: dict) -> tuple:
    """The role of pain, the six beings, and the learner's materials; a material that differs from the course's list is
    purple. Gives the svg and the number of materials that differ."""
    course = materials(BEINGS, PAIN)
    parts = [_rect(4, 4, 322, 40, "var(--ea-inset)", "var(--ea-line)"),
             _t(12, 19, "PAIN", 10.5, 600, "var(--ea-ink)", "start", _MONO),
             _t(52, 19, w["cause"], 9, 400, "var(--ea-ink-2)"), _t(100, 19, PAIN["cause"], 9, 400, "var(--ea-ink)", "start", _MONO),
             _t(52, 35, w["effects"], 9, 400, "var(--ea-ink-2)"),
             _t(100, 35, ", ".join(PAIN["effects"]), 8.5, 400, "var(--ea-ink)", "start", _MONO)]
    for k, being in enumerate(BEINGS):
        x, y = 4 + (k % 3) * 109, 54 + (k // 3) * 38
        plays = functionalist(being, PAIN)
        if plays:
            parts.append(_rect(x, y, 104, 32, "var(--ea-data-wash)", "var(--ea-data)"))
        else:
            parts.append(_rect(x, y, 104, 32, "none", "var(--ea-ink-3)", "3 2"))
        ink = "var(--ea-ink)" if plays else "var(--ea-ink-3)"
        parts += [_t(x + 7, y + 13, w["names"][being["name"]], 10, 600, ink),
                  _t(x + 7, y + 26, being["made_of"], 9, 400, "var(--ea-ink-2)" if plays else "var(--ea-ink-3)", "start", _MONO)]
    y = 146.0
    parts.append(_t(4, y + 13, w["yours"], 9.5, 400, "var(--ea-ink-2)"))
    x, seen_, off = 4.0 + 6.2 * len(w["yours"]) + 8, [], 0
    if not found:
        parts.append(_t(x, y + 13, w["empty"], 9.5, 400, "var(--ea-ink-3)"))
    for item in found[:8]:
        differs = item not in course or item in seen_
        seen_.append(item)
        off += differs
        label = item if len(item) <= 14 else item[:13] + "…"
        width = 12 + 6 * len(label)
        if x + width > 326:
            parts.append(_t(x, y + 13, "…", 10, 400, "var(--ea-ink-2)"))
            break
        parts += [_rect(x, y, width, 18, "var(--ea-data-wash)", "var(--ea-loss)" if differs else "var(--ea-data)",
                        "3 2" if differs else ""),
                  _t(x + width / 2, y + 13, label, 9.5, 400, "var(--ea-loss-text)" if differs else "var(--ea-data-text)",
                     "middle", _MONO)]
        x += width + 5
    off += len(found) > 8
    missing = [m for m in course if m not in found]
    height = y + 26
    if missing:
        off += len(missing)
        parts.append(_t(4, y + 36, f'{w["missing"]} ' + ", ".join(missing), 9.5, 400, "var(--ea-loss-text)", "start", _MONO))
        height = y + 44
    alt = w["alt_materials"].format(found=", ".join(found) if found else w["empty"])
    return _svg(height, alt, parts), off


def functionalist_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["functionalist"], YOURS_TEXT[lang]
    fn = _fn(seen)
    said = _STOPPED if fn is None else _call(lambda: [_judged(fn)(being, PAIN) for being in BEINGS])
    if type(said) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = verdicts_svg(said, words)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def materials_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["materials"], YOURS_TEXT[lang]
    fn = _fn(seen)
    found = _STOPPED if fn is None else _call(lambda: _listed(fn)(BEINGS, PAIN))
    if type(found) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = materials_svg(found, words)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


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

# exercise 1: functionalist
_F_HEAD = ("def functionalist(being, role):\n"
           '    if being["cause"] != role["cause"]:\n'
           "        return False\n"
           '    for effect in role["effects"]:\n')
_F_TAIL = ("            return False\n"
           "    return True\n")


def _f(fill: str) -> str:
    return _F_HEAD + f"        if {fill}:\n" + _F_TAIL


_F_START = _f("...")
_F = _f('effect not in being["effects"]')
_F_FLIP = _f('effect in being["effects"]')
_F_SHOWS = _f('effect not in being["shows"]')
_F_STUFF = _f('being["made_of"] != "neurons"')

# exercise 2: materials
_M_HEAD = ("def materials(beings, role):\n"
           "    found = []\n"
           "    for being in beings:\n"
           '        stuff = being["made_of"]\n')
_M_TAIL = ("            if stuff not in found:\n"
           "                found.append(stuff)\n"
           "    return found\n")


def _m(fill: str) -> str:
    return _M_HEAD + f"        if {fill}:\n" + _M_TAIL


_M_START = _m("...")
_M = _m("functionalist(being, role)")
_M_FLIP = _m("not functionalist(being, role)")
_M_ALL = _m("True")
_M_SHOWS = _m("behaviorist(being)")
_M_IDENTITY = _m("identity(being)")


class Named(list):
    """A list of the lesson's, written in the check's messages by its name."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return [copy.deepcopy(x, memo) for x in self]


class NamedDict(dict):
    """A dictionary of the lesson's, written in the check's messages by its name."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


_B = {b["name"]: NamedDict(b, b["name"].upper()) for b in BEINGS}
_BEINGS = Named([_B[b["name"]] for b in BEINGS], "BEINGS")
_PAIN, _OUCH = NamedDict(PAIN, "PAIN"), NamedDict(OUCH, "OUCH")
_ACTING, _PRESSED = NamedDict(ACTING, "ACTING"), NamedDict(PRESSED, "PRESSED")
_NOTHING = {"name": "stone", "made_of": "rock", "inside": "", "cause": "", "effects": [], "shows": []}

EXERCISES = {
    "functionalist": FunctionBox(
        name="functionalist",
        function="functionalist",
        start=_F_START,
        solution=_F,
        visible=[(_B["android"], _PAIN), (_B["actor"], _PAIN)],
        hidden=[(_B["person"], _PAIN), (_B["stoic"], _PAIN), (_B["martian"], _PAIN), (_B["doll"], _PAIN),
                (_B["person"], _OUCH), (_B["stoic"], _OUCH), (_B["martian"], _OUCH), (_B["actor"], _ACTING),
                (_B["doll"], _PRESSED), (_B["doll"], _ACTING), (_B["stoic"], {"cause": "damage", "effects": []}),
                (_NOTHING, _PAIN), (_NOTHING, {"cause": "", "effects": []})],
        first=[_DOTS],
        picture=functionalist_picture,
        mistakes=[
            Mistake("flip", wrong=_F_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your `functionalist` stops with `False` as soon as the being has an effect of the role. When should it stop with `False`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `functionalist` stopt met `False` zodra het wezen een gevolg van de rol heeft. Wanneer moet je `functionalist` met `False` stoppen?"),
            Mistake("shows", wrong=_F_SHOWS,
                    en="`{call}` gives {got}, and it should give {want}: your `functionalist` looks for the effects in `being[\"shows\"]`, what shows on the outside, as a behaviorist would. Where does a being keep everything its inner state brings about?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `functionalist` zoekt de gevolgen in `being[\"shows\"]`, wat je van buiten ziet, zoals een behaviorist zou doen. Waar staat alles wat het proces binnenin teweegbrengt?"),
            Mistake("stuff", wrong=_F_STUFF,
                    en="`{call}` gives {got}, and it should give {want}: your `functionalist` asks what the being is made of, and the role never comes into it. Which effects of the role should the being have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `functionalist` vraagt waar het wezen van gemaakt is, en de rol speelt geen rol. Welke gevolgen van de rol moet het wezen hebben?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for stopping with `False`: this effect of the role is not among the effects of the being.",
                      "nl": "Vervang de `...` door de voorwaarde om met `False` te stoppen: dit gevolg van de rol staat niet tussen de gevolgen van het wezen."},
            "arguments": {"en": "The check calls `{call}`, with a being and a role, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(being, role)`?",
                          "nl": "De check roept `{call}` aan, met een wezen en een rol, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(being, role)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `functionalist` give `False` when the being lacks any effect of the role?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je `functionalist` `False` als het wezen een gevolg van de rol mist?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for a being of any material?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij een wezen van elk materiaal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return True`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return True`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which beings does each position count as in pain?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke wezens hebben volgens elke positie pijn?"},
        },
    ),
    "materials": FunctionBox(
        name="materials",
        function="materials",
        start=_M_START,
        solution=_M,
        names={"functionalist": functionalist, "behaviorist": behaviorist, "identity": identity},
        visible=[(_BEINGS, _PAIN), (_BEINGS, _OUCH)],
        hidden=[(_BEINGS, _ACTING), (_BEINGS, _PRESSED), ([_B[b["name"]] for b in reversed(BEINGS)], _PAIN), ([], _PAIN),
                ([_B["doll"]], _PRESSED), ([_B["person"], _B["stoic"]], _PAIN), ([_B["actor"], _B["doll"]], _PAIN),
                ([_B["martian"], _B["android"]], _OUCH)],
        first=[_DOTS],
        picture=materials_picture,
        mistakes=[
            Mistake("flip", wrong=_M_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your `materials` takes the beings whose inner state does not play the role. Which beings should give their material?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `materials` neemt de wezens waarvan het proces binnenin de rol niet speelt. Van welke wezens moet het materiaal in de lijst komen?"),
            Mistake("all", wrong=_M_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your `materials` takes the material of every being, also of the ones whose inner state does not play the role. Which beings should give their material?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `materials` neemt het materiaal van elk wezen, ook van de wezens waarvan het proces binnenin de rol niet speelt. Van welke wezens moet het materiaal in de lijst komen?"),
            Mistake("shows", wrong=_M_SHOWS,
                    en="`{call}` gives {got}, and it should give {want}: your `materials` asks the behaviorist, who counts the doll and misses the martian. Which test asks whether a being's inner state plays the role?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `materials` vraagt het aan de behaviorist, en de behaviorist telt de pop mee en mist de marsbewoner. Welke test vraagt of het proces binnenin een wezen de rol speelt?"),
            Mistake("identity", wrong=_M_IDENTITY,
                    en="`{call}` gives {got}, and it should give {want}: your `materials` asks the identity theory, which only counts the brain state `B7`, so only neurons are left. Which test asks whether a being's inner state plays the role?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `materials` volgt de identiteitstheorie: alleen het hersenproces `B7` telt, dus blijven alleen neuronen over. Welke test vraagt of het proces binnenin een wezen de rol speelt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for taking the material: the course's `functionalist` says that this being's inner state plays the role.",
                      "nl": "Vervang de `...` door de voorwaarde om het materiaal te nemen: de `functionalist` van de course zegt dat het proces binnenin dit wezen de rol speelt."},
            "arguments": {"en": "The check calls `{call}`, with a list of beings and a role, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(beings, role)`?",
                          "nl": "De check roept `{call}` aan, met een lijst wezens en een rol, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(beings, role)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `materials` take the material of exactly the beings whose inner state plays the role?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt je `materials` het materiaal van precies de wezens waarvan het proces binnenin de rol speelt?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for a list of any length?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij een lijst van elke lengte?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return found`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return found`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many materials play the role of pain?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel materialen spelen de rol van pijn?"},
        },
    ),
}

# The lesson is done when these are correct. "position" is the choice question at the end.
REQUIRED = ["functionalist", "materials", "position"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("functionalist", _F_START, "empty", None),
    ("functionalist", "", "empty", None),
    ("functionalist", _F, "correct", None),
    ("functionalist", _f('not effect in being["effects"]'), "correct", None),
    ("functionalist", _f('being["effects"].count(effect) == 0'), "correct", None),
    ("functionalist", _f('effect not in set(being["effects"])'), "correct", None),
    ("functionalist", _F_FLIP, "wrong", "flip"),
    ("functionalist", _F_SHOWS, "wrong", "shows"),
    ("functionalist", _F_STUFF, "wrong", "stuff"),
    ("functionalist", _f('effect not in being["effects"][:1]'), "wrong", None),
    ("functionalist", _f('effect not in being["effects"] or being["made_of"] == "gel"'), "almost", None),
    ("functionalist", _f('effect not in being["effect"]'), "error", None),
    ("functionalist", _F.replace("def functionalist(being, role):", "def functionalist(being):"), "error", "arguments"),
    ("functionalist", _F.replace("    return True\n", "    if being == 0:\n        return True\n"), "wrong", "unreached"),
    ("functionalist", _F.replace("return False", "result = False").replace("return True", "result = True"), "wrong", "no-return"),
    ("functionalist", _F.replace("    return True\n", "    print(True)\n"), "wrong", "prints"),
    ("functionalist", _F.replace("    return True\n", "    extra = ...\n    return True\n"), "wrong", "dots-left"),
    ("functionalist", "x = 1\n", "wrong", "no-function"),
    ("materials", _M_START, "empty", None),
    ("materials", "", "empty", None),
    ("materials", _M, "correct", None),
    ("materials", _m("functionalist(being, role) == True"), "correct", None),
    ("materials", _m("functionalist(being, role) and stuff != 0"), "correct", None),
    ("materials", _M_FLIP, "wrong", "flip"),
    ("materials", _M_ALL, "wrong", "all"),
    ("materials", _M_SHOWS, "wrong", "shows"),
    ("materials", _M_IDENTITY, "wrong", "identity"),
    ("materials", _m('being["cause"] == "damage"'), "wrong", None),
    ("materials", _m("functionalist(being, role) and len(beings) > 3"), "almost", None),
    ("materials", _m("functionalist(being, rol)"), "error", None),
    ("materials", _M.replace("def materials(beings, role):", "def materials(beings):"), "error", "arguments"),
    ("materials", _M.replace("    return found\n", "    if found == 0:\n        return found\n"), "wrong", "unreached"),
    ("materials", _M.replace("    return found\n", "    result = found\n"), "wrong", "no-return"),
    ("materials", _M.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("materials", _M.replace("    return found\n", "    extra = ...\n    return found\n"), "wrong", "dots-left"),
    ("materials", "x = 1\n", "wrong", "no-function"),
]
