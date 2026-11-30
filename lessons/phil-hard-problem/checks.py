# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-hard-problem: consciousness is that there is something it is like to be a being, and
sentience is being able to have experiences that feel good or bad. Explaining a function of the mind, such as
reacting to light or reporting, is one of Chalmers's easy problems; why any of it comes with experience is the hard
problem. Three thought experiments: Nagel's bat, the philosophical zombie and Mary's room. The course describes four
beings by their physical keys (as in the lesson phil-mind-positions) and adds what each feels, which the course writes
in by hand. The worked example prints the person and the zombie side by side; the learner writes twins, which asks
whether two beings are the same on a list of keys, and learned, which lists what Mary knows after the release and did
not know in the room. The pictures show three pairs with the learner's twins, and the room with what the learner's
learned finds. And a choice: what does a chatbot's report that it is conscious show?

Sources, read on 30 November 2026. D. J. Chalmers, "Facing Up to the Problem of Consciousness", Journal of
Consciousness Studies 2 (3), 1995, 200-219: "The easy problems of consciousness are those that seem directly
susceptible to the standard methods of cognitive science"; "The hard problems are those that seem to resist those
methods."; the easy problems include "the ability to discriminate, categorize, and react to environmental stimuli",
"the integration of information by a cognitive system", "the reportability of mental states", "the ability of a
system to access its own internal states", "the focus of attention" and "the
difference between wakefulness and sleep"; "The really hard problem of consciousness is the problem of experience.";
"Why is the performance of these functions accompanied by experience?"; "the hard problem is hard precisely because it
is not a problem about the performance of functions."; "an organism is conscious if there is something it is like to be
that organism." T. Nagel, "What Is It Like to Be a Bat?", The Philosophical Review 83 (4), October 1974, 435-450: an
organism has conscious mental states if there is "something it is like for the organism"; "most bats (the
microchiroptera, to be precise) perceive the external world primarily by sonar, or echolocation"; imagining "tells me
only what it would be like for me to behave as a bat behaves"; "We may call this the subjective character of
experience."; "every subjective phenomenon is essentially connected with a single point of view." Stanford Encyclopedia
of Philosophy: R. Van Gulick, "Consciousness" (first published 2004, revised 14 January 2014): "creature
consciousness" and "state consciousness"; a "sentient creature, one capable of sensing and responding to its world";
J. Levine (1983) and the explanatory gap. R. Kirk, "Zombies" (first published 2003, revised 25 March 2023): zombies
"are exactly like us in all physical respects but without conscious experiences", there is "nothing it is like" to be
one; "if zombies really are possible, then physicalism is false and some kind of dualism is true."; the argument:
zombies are conceivable, whatever is conceivable is possible, so zombies are possible; "The most systematic use of the
zombie idea against physicalism is by David Chalmers" (1996, "The Conscious Mind"); D. Dennett: defenders "invariably
underestimate the task of conception (or imagination)". D. O Conaill, "Qualia: The Knowledge Argument" (first
published 2002, revised 1 March 2024): Mary is "forced to investigate the world from a black and white room via a black
and white television monitor" and acquires "all the physical information there is to obtain about what goes on when we
see ripe tomatoes" (F. Jackson, 1982); the argument "aims to establish that conscious experience involves non-physical
properties."; the ability hypothesis of D. Lewis (1983, 1988) and L. Nemirow (1980, 1990): "knowing what it is like is
the possession of abilities"; E. Conee (1994): "acquaintance knowledge"; Mary can form new, phenomenal concepts of old
facts. D. J. Chalmers, "Could a Large Language Model be Conscious?" (arXiv 2303.07103, 2023): "it is somewhat unlikely
that current large language models are conscious"; "their lack of recurrent processing, a global workspace, and unified
agency"; "successors to large language models may be conscious in the not-too-distant future." P. Butlin, R. Long and
17 others, "Consciousness in Artificial Intelligence: Insights from the Science of Consciousness" (arXiv 2308.08708,
2023): indicator properties from scientific theories of consciousness; "no current AI systems are conscious"; and "no
obvious barriers to building conscious AI systems". The four beings, the names B7 and S7, Mary's four facts and
the key "feels" are the course's own example. Every value a learner's code gives back is shown through html.escape."""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-hard-problem"
LANGS = ("en", "nl")

# ======== the four beings and Mary's facts ===============================================================================

# Each being: what it is made of, the state inside it, what brings that state about, what the state brings about, what
# shows on the outside, and what the damage feels like to the being. The last key is the course's own: no measurement
# gives it. The zombie is the person's physical twin and feels nothing; whether the android feels anything, no one
# knows, so the course writes "?".
BEINGS = [
    {"name": "person", "made_of": "neurons", "inside": "B7", "cause": "damage",
     "effects": ["want it to stop", "say ouch"], "shows": ["say ouch"], "feels": "pain"},
    {"name": "zombie", "made_of": "neurons", "inside": "B7", "cause": "damage",
     "effects": ["want it to stop", "say ouch"], "shows": ["say ouch"], "feels": "nothing"},
    {"name": "android", "made_of": "silicon", "inside": "S7", "cause": "damage",
     "effects": ["want it to stop", "say ouch"], "shows": ["say ouch"], "feels": "?"},
    {"name": "stoic", "made_of": "neurons", "inside": "B7", "cause": "damage",
     "effects": ["want it to stop"], "shows": [], "feels": "pain"},
]
PERSON, ZOMBIE, ANDROID, STOIC = BEINGS

PHYSICAL = ["made_of", "inside", "cause", "effects", "shows"]   # everything a scan and a test can find
FUNCTION = ["cause", "effects"]                                  # the role, as in phil-mind-positions
PAIRS = [(PERSON, ZOMBIE), (PERSON, ANDROID), (PERSON, STOIC)]

# What Mary knows in the black and white room, and after the release.
IN_ROOM = ["red light has long wavelengths", "ripe tomatoes reflect red light", "the eye has three kinds of cones",
           "people say tomatoes look red"]
RELEASED = IN_ROOM + ["what red looks like"]


def twins(a, b, keys):
    for key in keys:
        if a[key] != b[key]:
            return False
    return True


def learned(before, after):
    new = []
    for fact in after:
        if fact not in before:
            new.append(fact)
    return new


def numbers() -> dict:
    return {"beings": len(BEINGS),
            "physical": [twins(a, b, PHYSICAL) for a, b in PAIRS],
            "function": [twins(a, b, FUNCTION) for a, b in PAIRS],
            "feels": [[a["feels"], b["feels"]] for a, b in PAIRS],
            "learned": learned(IN_ROOM, RELEASED)}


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
        "top": "processes in a brain",
        "easy": "easy problems", "easy_sub": "explain a function",
        "items": ["react to stimuli", "integrate information", "report states", "focus attention", "control behavior",
                  "wake and sleep"],
        "hard": "the hard problem", "hard_sub": "explain experience",
        "why": ["why is any of", "this felt?"],
        "qualia": ["qualia: how red looks,", "how a pinch hurts"],
        "alt": "Processes in a brain, with two questions under them. Left, the easy problems, each a function to explain: react to stimuli, integrate information, report states, focus attention, control behavior, wake and sleep. Right, the hard problem, experience to explain: why is any of this felt? Qualia: how red looks, how a pinch hurts.",
    },
    "nl": {
        "top": "processen in hersenen",
        "easy": "makkelijke problemen", "easy_sub": "een functie verklaren",
        "items": ["reageren op prikkels", "informatie samenvoegen", "verslag doen", "aandacht richten", "gedrag sturen",
                  "waken en slapen"],
        "hard": "het moeilijke probleem", "hard_sub": "beleving verklaren",
        "why": ["waarom gaat dit", "met beleving samen?"],
        "qualia": ["qualia: hoe rood eruitziet,", "hoe een kneep pijn doet"],
        "alt": "Processen in hersenen, met twee vragen eronder. Links de makkelijke problemen, elk een functie om te verklaren: reageren op prikkels, informatie samenvoegen, verslag doen, aandacht richten, gedrag sturen, waken en slapen. Rechts het moeilijke probleem, beleving om te verklaren: waarom gaat dit met beleving samen? Qualia: hoe rood eruitziet, hoe een kneep pijn doet.",
    },
}


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    parts = [_rect(95, 4, 140, 24, "var(--ea-page)", "var(--ea-ink)"),
             _t(165, 20, w["top"], 10.5, 600, "var(--ea-ink)", "middle"),
             _line(130, 28, 82, 46, "var(--ea-ink-3)", 1), _line(200, 28, 248, 46, "var(--ea-ink-3)", 1)]
    for x in (4.0, 170.0):
        parts.append(_rect(x, 46, 156, 136, "var(--ea-inset)", "var(--ea-line)"))
    parts += [_t(12, 62, w["easy"], 10.5, 600, "var(--ea-ink)"), _t(12, 75, w["easy_sub"], 8.5, 400, "var(--ea-ink-2)")]
    for k, item in enumerate(w["items"]):
        y = 94 + 14 * k
        parts += [_rect(13, y - 6.5, 4.5, 4.5, "var(--ea-ink-3)", rx=1), _t(23, y, item, 9, 400, "var(--ea-ink)")]
    parts += [_t(178, 62, w["hard"], 10.5, 600, "var(--ea-ink)"), _t(178, 75, w["hard_sub"], 8.5, 400, "var(--ea-ink-2)"),
              _rect(182, 86, 132, 50, "none", "var(--ea-ink-2)", "3 2"),
              _t(198, 117, "?", 16, 700, "var(--ea-ink)", "middle"),
              _t(262, 107, w["why"][0], 9.5, 600, "var(--ea-ink)", "middle"),
              _t(262, 121, w["why"][1], 9.5, 600, "var(--ea-ink)", "middle"),
              _t(178, 155, w["qualia"][0], 8.5, 400, "var(--ea-ink-2)"),
              _t(178, 168, w["qualia"][1], 8.5, 400, "var(--ea-ink-2)")]
    return _svg(186, w["alt"], parts)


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
    """The learner's twins, made to give back True or False or stop."""
    def mine(a, b, keys):
        got = fn(copy.deepcopy(a), copy.deepcopy(b), list(keys))
        if type(got) is not bool:
            raise TypeError("not True or False")
        return got
    return mine


def _listed(fn):
    """The learner's learned, made to give back a list of texts or stop."""
    def mine(before, after):
        got = fn(list(before), list(after))
        if type(got) is not list or any(type(x) is not str for x in got):
            raise TypeError("not a list of texts")
        return got
    return mine


YOURS_TEXT = {
    "en": {
        "twins": {
            "title": "Your twins and three pairs",
            "intro": "Three pairs of the course's beings. For each pair: what your `twins` says with the keys `PHYSICAL`, what it says with the keys `FUNCTION`, and what the two beings feel, as the course wrote it in. A filled cell is a yes.",
            "none": "Your `twins` does not give back `True` or `False` yet. The picture appears when it does.",
            "right": "Right: the zombie is the person's twin on every physical key, and feels nothing. The android plays the same role on silicon, and no key can tell whether it feels anything. No test on these keys finds what the zombie lacks.",
            "off": "A purple cell differs from the course. Does your `twins` stop with `False` at a key where the two beings differ, and only there?",
        },
        "learned": {
            "title": "What your learned finds for Mary",
            "intro": "The four facts Mary knows in the room, `IN_ROOM`, and below them what your `learned` gives back for `learned(IN_ROOM, RELEASED)`: what is new for Mary after the release.",
            "none": "Your `learned` does not give back a list of texts yet, such as `[\"a fact\"]`. The picture appears when it does.",
            "right": "Right: one line is new, what red looks like. Jackson said that is a new fact, so not every fact is physical; Lewis and Nemirow said Mary gains abilities, such as imagining and recognizing red, and no new fact.",
            "off": "A purple line differs from the course. Does your `learned` keep exactly the facts of `after` that are not in `before`?",
        },
        "heads": ["physical", "function", "feels"], "subs": ["yours", "yours", "course"],
        "yes": "yes", "no": "no",
        "names": {"person": "person", "zombie": "zombie", "android": "android", "stoic": "stoic"},
        "feels": {"pain": "pain", "nothing": "nothing", "?": "?"},
        "room": "in the room, in black and white:", "out": "released", "yours": "new for Mary:",
        "missing": "missing:", "empty": "(empty list)",
        "alt_twins": "Three pairs with your twins on the physical keys and on the keys of the role, and what the two beings feel: {rows}.",
        "alt_learned": "Mary's four facts in the room, and what your learned gives back as new: {found}.",
    },
    "nl": {
        "twins": {
            "title": "Jouw twins en drie paren",
            "intro": "Drie paren wezens van de course. Voor elk paar: wat je `twins` zegt met de keys `PHYSICAL`, wat je `twins` zegt met de keys `FUNCTION`, en wat de twee wezens voelen, zoals de course het erbij schreef. Een gevuld vakje is een ja.",
            "none": "Je `twins` geeft nog geen `True` of `False` terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: de zombie is op elke fysieke key de tweeling van de persoon, en voelt niets. De androïde speelt dezelfde rol op silicium, en geen key kan vertellen of de androïde iets voelt. Geen test op deze keys vindt wat de zombie mist.",
            "off": "Een paars vakje verschilt van de course. Stopt je `twins` met `False` bij een key waar de twee wezens verschillen, en alleen daar?",
        },
        "learned": {
            "title": "Wat je learned vindt voor Mary",
            "intro": "De vier feiten die Mary in de kamer kent, `IN_ROOM`, en daaronder wat je `learned` teruggeeft voor `learned(IN_ROOM, RELEASED)`: wat na de vrijlating nieuw is voor Mary.",
            "none": "Je `learned` geeft nog geen lijst met teksten terug, zoals `[\"a fact\"]`. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: één regel is nieuw, hoe rood eruitziet. Volgens Jackson is dat een nieuw feit, dus is niet elk feit fysiek; volgens Lewis en Nemirow krijgt Mary vaardigheden erbij, zoals rood voorstellen en herkennen, en geen nieuw feit.",
            "off": "Een paarse regel verschilt van de course. Houdt je `learned` precies de feiten uit `after` die niet in `before` staan?",
        },
        "heads": ["fysiek", "functie", "voelt"], "subs": ["jouw code", "jouw code", "course"],
        "yes": "ja", "no": "nee",
        "names": {"person": "persoon", "zombie": "zombie", "android": "androïde", "stoic": "stoïcijn"},
        "feels": {"pain": "pijn", "nothing": "niets", "?": "?"},
        "room": "in de kamer, in zwart-wit:", "out": "vrijgelaten", "yours": "nieuw voor Mary:",
        "missing": "ontbreekt:", "empty": "(lege lijst)",
        "alt_twins": "Drie paren met je twins op de fysieke keys en op de keys van de rol, en wat de twee wezens voelen: {rows}.",
        "alt_learned": "De vier feiten van Mary in de kamer, en wat je learned als nieuw teruggeeft: {found}.",
    },
}

_COLS = [168.0, 226.0, 286.0]   # the centers of the three columns
_ROW = 24.0


def _cell(cx: float, y: float, yes: bool, w: dict, differs: bool = False) -> list:
    stroke = "var(--ea-loss)" if differs else "var(--ea-data)"
    dash = "3 2" if differs else ""
    if yes:
        ink = "var(--ea-loss-text)" if differs else "var(--ea-data-text)"
        return [_rect(cx - 17, y + 4, 34, 15, "var(--ea-data-wash)", stroke, dash),
                _t(cx, y + 15, w["yes"], 9.5, 600, ink, "middle")]
    out = [_t(cx, y + 15, w["no"], 9.5, 400, "var(--ea-loss-text)" if differs else "var(--ea-ink-3)", "middle")]
    return ([_rect(cx - 17, y + 4, 34, 15, "none", stroke, dash)] + out) if differs else out


def twins_svg(said: list, w: dict) -> tuple:
    """For each pair, the learner's twins with PHYSICAL and with FUNCTION, and what the two feel; a verdict of the
    learner's that differs from the course's is purple. said holds a [physical, function] pair for each pair of beings.
    Gives the svg and the number of verdicts that differ."""
    parts = []
    for k, cx in enumerate(_COLS):
        parts += [_t(cx, 12, w["heads"][k], 8.8, 600, "var(--ea-ink)", "middle"),
                  _t(cx, 23, w["subs"][k], 8.5, 400, "var(--ea-ink-2)", "middle")]
    off, rows = 0, []
    for k, ((a, b), mine) in enumerate(zip(PAIRS, said)):
        y = 30 + k * _ROW
        parts.append(_line(4, y, 326, y, "var(--ea-line)", 1))
        label = f'{w["names"][a["name"]]} – {w["names"][b["name"]]}'
        parts.append(_t(8, y + 15, label, 10, 600, "var(--ea-ink)"))
        for cx, keys, got in zip(_COLS, (PHYSICAL, FUNCTION), mine):
            differs = got != twins(a, b, keys)
            off += differs
            parts += _cell(cx, y, got, w, differs)
        same = a["feels"] == b["feels"]
        feels = f'{w["feels"][a["feels"]]} / {w["feels"][b["feels"]]}'
        parts.append(_t(_COLS[2], y + 15, feels, 9, 400 if same else 600, "var(--ea-ink-2)" if same else "var(--ea-ink)",
                        "middle"))
        rows.append(f'{label} {w["yes"] if mine[0] else w["no"]} {w["yes"] if mine[1] else w["no"]} {feels}')
    alt = w["alt_twins"].format(rows="; ".join(rows))
    return _svg(30 + len(PAIRS) * _ROW + 4, alt, parts), off


def learned_svg(found: list, w: dict) -> tuple:
    """Mary's facts in the room, and the learner's list of what is new; a line that differs from the course's list is
    purple. Gives the svg and the number of lines that differ."""
    course = learned(IN_ROOM, RELEASED)
    room_h = 26 + 14 * len(IN_ROOM)
    parts = [_rect(4, 4, 322, room_h, "var(--ea-inset)", "var(--ea-line)"),
             _t(12, 19, w["room"], 9.5, 400, "var(--ea-ink-2)")]
    for k, fact in enumerate(IN_ROOM):
        parts.append(_t(12, 36 + 14 * k, fact, 9, 400, "var(--ea-ink)", "start", _MONO))
    y0 = 4 + room_h
    parts += [_line(165, y0 + 2, 165, y0 + 16), _line(161, y0 + 12, 165, y0 + 16), _line(169, y0 + 12, 165, y0 + 16),
              _t(173, y0 + 13, w["out"], 9, 400, "var(--ea-ink-2)")]
    y = y0 + 22
    parts.append(_t(4, y + 13, w["yours"], 9.5, 400, "var(--ea-ink-2)"))
    seen_, off = [], 0
    if not found:
        parts.append(_t(100, y + 13, w["empty"], 9.5, 400, "var(--ea-ink-3)"))
        y += 22
    for item in found[:6]:
        differs = item not in course or item in seen_
        seen_.append(item)
        off += differs
        label = item if len(item) <= 36 else item[:35] + "…"
        width = 12 + 5.5 * len(label)
        parts += [_rect(100, y, width, 18, "var(--ea-data-wash)", "var(--ea-loss)" if differs else "var(--ea-data)",
                        "3 2" if differs else ""),
                  _t(106, y + 12.5, label, 9, 400, "var(--ea-loss-text)" if differs else "var(--ea-data-text)", "start", _MONO)]
        y += 22
    if len(found) > 6:
        off += len(found) - 6
        parts.append(_t(100, y + 10, "…", 10, 400, "var(--ea-loss-text)"))
        y += 16
    missing = [m for m in course if m not in found]
    if missing:
        off += len(missing)
        parts.append(_t(4, y + 14, f'{w["missing"]} ' + ", ".join(missing), 9.5, 400, "var(--ea-loss-text)", "start", _MONO))
        y += 22
    alt = w["alt_learned"].format(found=", ".join(found) if found else w["empty"])
    return _svg(y + 4, alt, parts), off


def twins_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["twins"], YOURS_TEXT[lang]
    fn = _fn(seen)
    said = _STOPPED if fn is None else _call(lambda: [[_judged(fn)(a, b, keys) for keys in (PHYSICAL, FUNCTION)]
                                                      for a, b in PAIRS])
    if type(said) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = twins_svg(said, words)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def learned_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["learned"], YOURS_TEXT[lang]
    fn = _fn(seen)
    found = _STOPPED if fn is None else _call(lambda: _listed(fn)(IN_ROOM, RELEASED))
    if type(found) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = learned_svg(found, words)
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

# exercise 1: twins
_T_HEAD = ("def twins(a, b, keys):\n"
           "    for key in keys:\n")
_T_TAIL = ("            return False\n"
           "    return True\n")


def _tw(fill: str) -> str:
    return _T_HEAD + f"        if {fill}:\n" + _T_TAIL


_T_START = _tw("...")
_T = _tw("a[key] != b[key]")
_T_FLIP = _tw("a[key] == b[key]")
_T_WHOLE = _tw("a != b")
_T_FEELS = _tw('a["feels"] != b["feels"]')

# exercise 2: learned
_L_HEAD = ("def learned(before, after):\n"
           "    new = []\n"
           "    for fact in after:\n")
_L_TAIL = ("            new.append(fact)\n"
           "    return new\n")


def _le(fill: str) -> str:
    return _L_HEAD + f"        if {fill}:\n" + _L_TAIL


_L_START = _le("...")
_L = _le("fact not in before")
_L_FLIP = _le("fact in before")
_L_ALL = _le("True")
_L_AFTER = _le("fact not in after")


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
_PHYSICAL, _FUNCTION = Named(PHYSICAL, "PHYSICAL"), Named(FUNCTION, "FUNCTION")
_IN_ROOM, _RELEASED = Named(IN_ROOM, "IN_ROOM"), Named(RELEASED, "RELEASED")

EXERCISES = {
    "twins": FunctionBox(
        name="twins",
        function="twins",
        start=_T_START,
        solution=_T,
        visible=[(_B["person"], _B["zombie"], _PHYSICAL), (_B["person"], _B["android"], _PHYSICAL)],
        hidden=[(_B["zombie"], _B["person"], _PHYSICAL), (_B["person"], _B["android"], _FUNCTION),
                (_B["person"], _B["stoic"], _PHYSICAL), (_B["person"], _B["stoic"], _FUNCTION),
                (_B["person"], _B["stoic"], ["made_of", "inside", "cause"]), (_B["zombie"], _B["android"], _FUNCTION),
                (_B["person"], _B["person"], _PHYSICAL), (_B["person"], _B["android"], []),
                (_B["person"], _B["zombie"], ["feels"]), (_B["person"], _B["android"], ["made_of", "cause"]),
                (_B["android"], _B["zombie"], ["inside"]), (_B["stoic"], _B["android"], ["cause"])],
        first=[_DOTS],
        picture=twins_picture,
        mistakes=[
            Mistake("flip", wrong=_T_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your `twins` stops with `False` as soon as the two beings have the same value at a key. When should it stop with `False`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `twins` stopt met `False` zodra de twee wezens bij een key dezelfde waarde hebben. Wanneer moet je `twins` met `False` stoppen?"),
            Mistake("whole", wrong=_T_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: your `twins` compares the two whole dictionaries, with `\"name\"` and `\"feels\"`. Which values should it compare at each key in `keys`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `twins` vergelijkt de twee hele dictionaries, met `\"name\"` en `\"feels\"` erbij. Welke waarden moet je `twins` bij elke key in `keys` vergelijken?"),
            Mistake("feels", wrong=_T_FEELS,
                    en="`{call}` gives {got}, and it should give {want}: your `twins` compares what the two beings feel, `\"feels\"`, and the key never comes into it. Which values should it compare at each key in `keys`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `twins` vergelijkt wat de twee wezens voelen, `\"feels\"`, en de key doet niet mee. Welke waarden moet je `twins` bij elke key in `keys` vergelijken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for stopping with `False`: `a` and `b` have different values at this key.",
                      "nl": "Vervang de `...` door de voorwaarde om met `False` te stoppen: `a` en `b` hebben bij deze key verschillende waarden."},
            "arguments": {"en": "The check calls `{call}`, with two beings and a list of keys, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(a, b, keys)`?",
                          "nl": "De check roept `{call}` aan, met twee wezens en een lijst keys, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(a, b, keys)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `twins` give `False` as soon as the two beings differ at a key in `keys`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je `twins` `False` zodra de twee wezens bij een key in `keys` verschillen?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for every key in `keys`?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij elke key in `keys`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return True`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return True`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: on which keys is the zombie the person's twin, and what differs?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op welke keys is de zombie de tweeling van de persoon, en wat verschilt er?"},
        },
    ),
    "learned": FunctionBox(
        name="learned",
        function="learned",
        start=_L_START,
        solution=_L,
        visible=[(_IN_ROOM, _RELEASED), (_IN_ROOM, _IN_ROOM)],
        hidden=[(_IN_ROOM, list(reversed(RELEASED))), (["what red looks like"], _RELEASED), ([], []),
                ([], ["what red looks like"]), (_IN_ROOM, RELEASED + ["what blue looks like"]), (_RELEASED, _IN_ROOM),
                (["the sky is blue"], ["the sky is blue", "what blue looks like", "what red looks like"])],
        first=[_DOTS],
        picture=learned_picture,
        mistakes=[
            Mistake("flip", wrong=_L_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your `learned` keeps the facts Mary already knew in the room. Which facts are new?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `learned` houdt de feiten die Mary in de kamer al kende. Welke feiten zijn nieuw?"),
            Mistake("all", wrong=_L_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your `learned` keeps every fact Mary knows after the release, the ones from the room included. Which facts are new?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `learned` houdt elk feit dat Mary na de vrijlating kent, ook de feiten uit de kamer. Welke feiten zijn nieuw?"),
            Mistake("after", wrong=_L_AFTER,
                    en="`{call}` gives {got}, and it should give {want}: your `learned` asks whether a fact of `after` is missing from `after` itself, and that never happens. Which list should the fact be missing from?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `learned` vraagt of een feit uit `after` ontbreekt in `after` zelf, en dat gebeurt nooit. Uit welke lijst moet het feit ontbreken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for keeping a fact: it is not among the facts Mary knew in the room.",
                      "nl": "Vervang de `...` door de voorwaarde om een feit te houden: het feit staat niet tussen de feiten die Mary in de kamer kende."},
            "arguments": {"en": "The check calls `{call}`, with two lists of facts, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(before, after)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten feiten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(before, after)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `learned` keep exactly the facts of `after` that are not in `before`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt je `learned` precies de feiten uit `after` die niet in `before` staan?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for lists of any length?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij lijsten van elke lengte?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return new`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return new`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: what is new for Mary, and is it a fact?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wat is nieuw voor Mary, en is dat een feit?"},
        },
    ),
}

# The lesson is done when these are correct. "claim" is the choice question at the end.
REQUIRED = ["twins", "learned", "claim"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("twins", _T_START, "empty", None),
    ("twins", "", "empty", None),
    ("twins", _T, "correct", None),
    ("twins", _tw("not a[key] == b[key]"), "correct", None),
    ("twins", _tw("b[key] != a[key]"), "correct", None),
    ("twins", _tw("a.get(key) != b.get(key)"), "correct", None),
    ("twins", _T_FLIP, "wrong", "flip"),
    ("twins", _T_WHOLE, "wrong", "whole"),
    ("twins", _T_FEELS, "wrong", "feels"),
    ("twins", _tw('a[key] != b["made_of"]'), "wrong", None),
    ("twins", _tw('a[key] != b[key] and key != "made_of"'), "almost", None),
    ("twins", _tw("a[key] != b[keys]"), "error", None),
    ("twins", _T.replace("def twins(a, b, keys):", "def twins(a, b):"), "error", "arguments"),
    ("twins", _T.replace("    return True\n", "    if a == 0:\n        return True\n"), "wrong", "unreached"),
    ("twins", _T.replace("return False", "result = False").replace("return True", "result = True"), "wrong", "no-return"),
    ("twins", _T.replace("    return True\n", "    print(True)\n"), "wrong", "prints"),
    ("twins", _T.replace("    return True\n", "    extra = ...\n    return True\n"), "wrong", "dots-left"),
    ("twins", "x = 1\n", "wrong", "no-function"),
    ("learned", _L_START, "empty", None),
    ("learned", "", "empty", None),
    ("learned", _L, "correct", None),
    ("learned", _le("not fact in before"), "correct", None),
    ("learned", _le("before.count(fact) == 0"), "correct", None),
    ("learned", _le("fact not in before and fact in after"), "correct", None),
    ("learned", _L_FLIP, "wrong", "flip"),
    ("learned", _L_ALL, "wrong", "all"),
    ("learned", _L_AFTER, "wrong", "after"),
    ("learned", _le("fact not in before[:2]"), "wrong", None),
    ("learned", _le("fact not in before and len(after) < 6"), "almost", None),
    ("learned", _le("fact not in befor"), "error", None),
    ("learned", _L.replace("def learned(before, after):", "def learned(before):"), "error", "arguments"),
    ("learned", _L.replace("    return new\n", "    if new == 0:\n        return new\n"), "wrong", "unreached"),
    ("learned", _L.replace("    return new\n", "    result = new\n"), "wrong", "no-return"),
    ("learned", _L.replace("    return new\n", "    print(new)\n"), "wrong", "prints"),
    ("learned", _L.replace("    return new\n", "    extra = ...\n    return new\n"), "wrong", "dots-left"),
    ("learned", "x = 1\n", "wrong", "no-function"),
]
