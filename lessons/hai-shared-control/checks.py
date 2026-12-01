# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-shared-control: blend mixes how a person and a system steer, with a share for the system,
and steer lets the person take over by steering harder than a limit.

Sources, read for this lesson:
- Regulation (EU) 2019/2144 of 27 November 2019 (the General Safety Regulation; the consolidated text of 6 July 2022
  on eur-lex.europa.eu): Article 7(3), "Vehicles of categories M1 and N1 shall also be equipped with an emergency
  lane-keeping system."; Article 3(11), a system "that assists the driver in keeping a safe position of the vehicle
  with respect to the lane or road boundary, at least when a lane departure occurs or is about to occur and a
  collision might be imminent"; Annex II, note B: no new type-approvals from 6 July 2022, no registration from
  7 July 2024; footnote 6: vehicles with hydraulic power assisted steering follow note C (7 July 2024 and 7 July 2026)
  and get a lane departure warning system instead; Article 7(4): switching off "one at a time by a sequence of
  actions to be carried out by the driver", on again "upon each activation of the vehicle master control switch",
  and "it shall be possible for the driver to override such systems."
- D. A. Abbink and M. Mulder (Delft University of Technology), "Neuromuscular Analysis as a Guideline in designing
  Shared Control", in Advances in Haptics (InTech; the copy on core.ac.uk): "Shared control of the second category
  allows both the human and the support system to exert forces on a control interface"; "Moreover, the driver is not
  only aware of the system's actions, but can also choose to overrule the system's activity." The further reading:
  D. A. Abbink, M. Mulder and E. R. Boer, "Haptic shared control: smoothly shifting control authority?", Cognition,
  Technology & Work 14(1) (2012) 19-28 (the details as Crossref gives them).
- A. D. Dragan and S. S. Srinivasa, "A policy-blending formalism for shared control", The International Journal of
  Robotics Research 32(7) (2013) 790-805 (the copy on publications.ri.cmu.edu): "At any instant, given the input, U,
  and the prediction, P, the robot combines them using a state-dependent arbitration function α ∈ [0, 1]";
  "arbitration should be moderated by the robot's confidence in the prediction".
- P. Trautman, "Assistive planning in complex, dynamic environments: a probabilistic approach", IEEE SMC 2015
  (arXiv 1506.06784): "That is, the weighted average of two safe trajectories can be averaged into an unsafe
  trajectory." P. Trautman, "Generalized Shared Control versus Classical Shared Control: Illustrative Examples"
  (arXiv 1611.09490, 2016), the caption of Figure 1: classical shared control blends the "most likely operator future"
  on the left with the "most likely autonomy future" on the right, "resulting in an operator-disagreeable solution and
  a possible collision."
- US House Committee on Transportation and Infrastructure, "The Design, Development & Certification of the Boeing 737
  MAX", final committee report (September 2020): "the tragic deaths of 346 people killed in two separate crashes";
  Lion Air flight 610 on October 29, 2018, Ethiopian Airlines flight 302 on March 10, 2019; "the MCAS software operated
  on input from one of the two angle-of-attack (AOA) sensors"; MCAS "pushed the airplane's nose down"; "This occurred
  more than 20 times as the pilots fought MCAS while struggling to maintain control of the aircraft." The FAA's
  summary of 18 November 2020: "Erroneous data from a single AOA sensor activated MCAS"; the crews "were unable to
  effectively manage the stabilizer movement".
- D. Ha and D. Eck (Google Brain), "A Neural Representation of Sketch Drawings" (arXiv 1704.03477, 2017): "We can use
  sketch-rnn to finish an incomplete sketch."; D. Ha, "Teaching Machines to Draw" (Google Research blog, 13 April
  2017).
- G. N. Yannakakis, A. Liapis and C. Alexopoulos, FDG 2014 (the copy at the University of Malta): "both the human and
  the computer proactively making contributions to the problem solution".

The drive, the obstacle and the numbers of the pictures are made up. Learner text in the pictures goes through
html.escape.
"""
import ast
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-shared-control"
LANGS = ("en", "nl")
# ======== the course's own blend and steer, and the made-up drive =====================================================

def blend(person, system, share):
    return share * system + (1 - share) * person


def steer(person, blended, limit):
    if abs(person) > limit:
        return person
    return blended


# The made-up drive of both pictures: how the person steers at each of 20 moments, positive to the left and negative
# to the right. A tired person drifts to the right for five moments and steers back for five, then steers around an
# obstacle in the lane for two moments, holds, and steers back into the lane for two.
PERSON = [0, -6, -6, -6, -6, -6, 6, 6, 6, 6, 6, 12, 12, 0, 0, 0, -12, -12, 0, 0]
EDGE = -3.0              # the right edge of the road; the car's own lane runs from here to the dividing line
DIVIDER = 3.0            # the line between the car's own lane and the lane to its left
FAR = 9.0                # the left edge of the road
OBSTACLE = range(13, 17)   # after these moments the car is beside the obstacle, which fills its own lane
SPEED = 4                # a command of 4 moves the car one unit to the side in one moment
SHARES = [0, 0.25, 0.5, 0.75, 1]
SHARE = 0.75             # the share of the system in the second picture
LIMITS = [4, 8, 12, 16]


def keep_lane(position: float) -> float:
    """What the system steers: back to the middle of the lane, the harder the further the car is from it."""
    return -position / 2


def drive(command) -> list:
    """Where the car is, sideways, at the start and after each moment, when it steers command(person, system)."""
    position = 0.0
    path = [position]
    for person in PERSON:
        position = position + command(person, keep_lane(position)) / SPEED
        path.append(position)
    return path


def outcome(path: list) -> str:
    """"off" when the car leaves the road, "hit" when it is still in its own lane beside the obstacle, else "past"."""
    if any(y < EDGE or y > FAR for y in path):
        return "off"
    if any(path[t] < DIVIDER for t in OBSTACLE):
        return "hit"
    return "past"


def blend_path(share, fn=None) -> list:
    """The drive with blend at one share, by fn (the course's blend when None)."""
    fn = fn or blend
    return drive(lambda person, system: fn(person, system, share))


def steer_path(limit, fn=None) -> list:
    """The drive at the share SHARE with steer at one limit, by fn (the course's steer when None)."""
    fn = fn or steer
    return drive(lambda person, system: fn(person, blend(person, system, SHARE), limit))


def numbers() -> dict:
    """The numbers the text uses."""
    fine = [k / 1000 for k in range(1001)]
    return {
        "moments": len(PERSON),
        "blend": [outcome(blend_path(s)) for s in SHARES],
        "steer": [outcome(steer_path(t)) for t in LIMITS],
        "past_shares": [s for s in fine if outcome(blend_path(s)) == "past"],
        "lowest_alone": min(blend_path(0)),
        "drift": sorted({abs(p) for p in PERSON[1:6]}),
        "swerve": sorted({abs(p) for p in PERSON[11:13]}),
        "example": [blend(12, -4, s) for s in (0.25, 0.5, 0.75)],
        "split": blend(10, -10, 0.5),
    }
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
        "share": "share {s}",
        "person": ["the person", "steers 12"],
        "system": ["the system", "steers −4"],
        "alt": "A number line of steering commands. The system steers −4 and the person 12. Five points between "
               "them, at equal distances, are the mix at the shares 1, 0.75, 0.5, 0.25 and 0 of the system: −4, 0, "
               "4, 8 and 12. The larger the share of the system, the closer the mix lies to the system's command.",
    },
    "nl": {
        "share": "aandeel {s}",
        "person": ["de mens", "stuurt 12"],
        "system": ["het systeem", "stuurt −4"],
        "alt": "Een getallenlijn van stuurbewegingen. Het systeem stuurt −4 en de mens 12. Vijf punten ertussen, op "
               "gelijke afstanden, zijn de mix bij een aandeel van het systeem van 1, 0,75, 0,5, 0,25 en 0: −4, 0, "
               "4, 8 en 12. Hoe groter het aandeel van het systeem, hoe dichter de mix bij de stuurbeweging van "
               "het systeem ligt.",
    },
}
IDEA_SHARES = [1, 0.75, 0.5, 0.25, 0]


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


def idea_picture(lang: str) -> str:
    """A number line from the system's command (−4) to the person's (12), with the mix at five shares of the system
    between them, at equal distances (ink only)."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    axis = 34.0

    def x_of(v):
        return 55.0 + (v + 4) * 13.75

    parts = [_line(x_of(-6), axis, x_of(14), axis, ink2, 1.0)]
    for s in IDEA_SHARES:
        v = blend(12, -4, s)
        x = x_of(v)
        parts.append(f'<circle cx="{x:.1f}" cy="{axis:.1f}" r="3.2" style="fill:{ink};stroke:none"/>')
        parts.append(_t(x, axis - 10, w["share"].format(s=_num(s, lang)), 7, 600, ink, "middle"))
        parts.append(_t(x, axis + 16, _num(v, lang), 8, 700, ink, "middle"))
    for v, lines in ((-4, w["system"]), (12, w["person"])):
        for i, line in enumerate(lines):
            parts.append(_t(x_of(v), axis + 30 + 9 * i, line, 7, 400, ink2, "middle"))
    return _svg(82, w["alt"], parts)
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


# ======== the pictures of the learner's own blend and steer ===========================================================

YOURS_TEXT = {
    "en": {
        "blend": {
            "title": "Your blend() on one drive, at five shares",
            "intro": "A made-up drive of 20 moments, seen from above: the road runs to the right, and up is to the "
                     "left. The person drifts to the right, steers back, and then steers around an obstacle in the "
                     "lane. The system steers back to the middle of the lane at every moment. Each row is the drive "
                     "with your `blend` at one share of the system.",
            "none": "As soon as your `blend` gives a number for every moment of the drive, the drives appear here.",
            "right": "Right: with share 0, the person steers alone and drifts off the road. With share 1, the system "
                     "steers alone, keeps the car in its lane, and drives it into the obstacle. In between, the car "
                     "leaves the road up to 0.5 and hits the obstacle from 0.75. Is there a share that gets the car "
                     "past both?",
            "off": "Your drive differs from the course's where a dashed line runs beside yours. At which share does "
                   "your car go somewhere else, and which part does your `blend` give the system there?",
            "elsewhere": "On this drive, your `blend` steers the same as the course's. The check also tries other "
                         "commands and shares: what does it say there?",
        },
        "steer": {
            "title": "Your steer() on the same drive, at four limits",
            "intro": "The same drive, with a share of 0.75 for the system. Each row is the drive with your `steer` "
                     "at one limit: when the person steers harder than the limit, the person takes over.",
            "none": "As soon as your `steer` gives a number for every moment of the drive, the drives appear here.",
            "right": "Right: at limit 8, the system keeps the tired person on the road, and the person takes over "
                     "to steer around the obstacle. At limit 4, the drifting is hard enough to take over too, and "
                     "the car leaves the road. From 12 on, the person never steers harder than the limit, and the "
                     "car hits the obstacle. Why does limit 12 not let the swerve of 12 through?",
            "off": "Your drive differs from the course's where a dashed line runs beside yours. At which limit does "
                   "your car go somewhere else, and who steers there: the person, or the mix?",
            "elsewhere": "On this drive, your `steer` gives the same as the course's. The check also tries other "
                         "commands and limits: what does it say there?",
        },
        "head": ["", "the drive, seen from above", "outcome"],
        "share": "share {s}",
        "limit": "limit {s}",
        "outcomes": {"off": "off the road", "hit": "hits the obstacle", "past": "gets past"},
        "alt": "your drive: {values}",
    },
    "nl": {
        "blend": {
            "title": "Je blend() op één rit, bij vijf aandelen",
            "intro": "Een verzonnen rit van 20 momenten, van boven gezien: de weg loopt naar rechts, en omhoog is "
                     "naar links. De mens drijft naar rechts af en stuurt terug, en stuurt daarna om een obstakel op de "
                     "rijstrook heen. Het systeem stuurt op elk moment terug naar het midden van de rijstrook. Elke "
                     "rij is de rit met je `blend` bij één aandeel van het systeem.",
            "none": "Zodra je `blend` voor elk moment van de rit een getal geeft, verschijnen hier de ritten.",
            "right": "Goed: bij aandeel 0 stuurt de mens alleen en raakt de auto van de weg. Bij aandeel 1 stuurt het "
                     "systeem alleen: de auto blijft op de rijstrook en rijdt zo tegen het obstakel. Daartussen raakt "
                     "de auto van de weg tot 0,5 en botst vanaf 0,75 op het obstakel. Is er een aandeel waarbij de "
                     "auto langs allebei komt?",
            "off": "Je rit wijkt af van de course waar een gestippelde lijn naast de jouwe loopt. Bij welk aandeel "
                   "gaat je auto ergens anders heen, en welk deel geeft je `blend` daar aan het systeem?",
            "elsewhere": "Op deze rit stuurt je `blend` hetzelfde als de course. De check probeert ook andere "
                         "stuurbewegingen en aandelen: wat zegt de check daar?",
        },
        "steer": {
            "title": "Je steer() op dezelfde rit, bij vier grenzen",
            "intro": "Dezelfde rit, met een aandeel van 0,75 voor het systeem. Elke rij is de rit met je `steer` bij "
                     "één grens: als de mens harder stuurt dan de grens, neemt de mens het over.",
            "none": "Zodra je `steer` voor elk moment van de rit een getal geeft, verschijnen hier de ritten.",
            "right": "Goed: bij grens 8 houdt het systeem de vermoeide mens op de weg, en neemt de mens het over om "
                     "het obstakel te ontwijken. Bij grens 4 is het afdrijven ook hard genoeg om het over te nemen, "
                     "en raakt de auto van de weg. Vanaf 12 stuurt de mens nooit harder dan de grens, en botst de "
                     "auto op het obstakel. Waarom laat grens 12 de uitwijking van 12 niet door?",
            "off": "Je rit wijkt af van de course waar een gestippelde lijn naast de jouwe loopt. Bij welke grens "
                   "gaat je auto ergens anders heen, en wie stuurt daar: de mens, of de mix?",
            "elsewhere": "Op deze rit geeft je `steer` hetzelfde als de course. De check probeert ook andere "
                         "stuurbewegingen en grenzen: wat zegt de check daar?",
        },
        "head": ["", "de rit, van boven gezien", "afloop"],
        "share": "aandeel {s}",
        "limit": "grens {s}",
        "outcomes": {"off": "van de weg", "hit": "botst", "past": "komt erlangs"},
        "alt": "je rit: {values}",
    },
}
_LOW, _HIGH = -8.5, 8.0   # the sideways positions the drawing shows


def _number(v) -> bool:
    return type(v) in (int, float) and math.isfinite(v)


def _checked(fn):
    """fn, stopping with an error when it gives something that is not a number."""
    def run_(*args):
        v = fn(*args)
        if not _number(v):
            raise ValueError("not a number")
        return v
    return run_


def _differs(a: list, b: list) -> bool:
    return any(abs(x - y) > 1e-6 for x, y in zip(a, b))


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found = _call(lambda: [fn(*c) for c in cases])
    return type(found) is not list or not check.same_value(found, [course(*c) for c in cases])


def _verdict_note(w: dict, off: bool, elsewhere: bool) -> str:
    """The note under a picture: what differs in the picture, else what differs in the check, else why it is right."""
    if off:
        return _note(w["off"], _LOSS_UI)
    return _note(w["elsewhere"], _LOSS_UI) if elsewhere else _note(w["right"])


def drive_svg(got: list, course: list, labels: list, lang: str) -> tuple:
    """A row per drive: the road seen from above with its right edge, the dividing line and the obstacle, the learner's
    path, the course's path dashed beside it where they differ, and the outcome; True when a path differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    off = any(_differs(a, b) for a, b in zip(got, course))
    stroke = loss if off else pred
    x0, step, height = 58.0, 9.5, 46.0

    def x_of(t):
        return x0 + t * step

    def points(path, top):
        def y_of(v):
            v = min(max(v, _LOW), _HIGH)
            return top + (_HIGH - v) / (_HIGH - _LOW) * height
        return " ".join(f"{x_of(t):.1f},{y_of(v):.1f}" for t, v in enumerate(path))

    head = words_["head"]
    parts = [_t(x_of(0), 12, head[1], 7, 700, ink2), _t(326, 12, head[2], 7, 700, ink2, "end")]
    top0 = 20.0
    for k, (mine, want, label) in enumerate(zip(got, course, labels)):
        top = top0 + k * (height + 10)

        def y_of(v, top=top):
            return top + (_HIGH - v) / (_HIGH - _LOW) * height

        parts.append(_t(x_of(0) - 6, top + height / 2 + 2.5, label, 7, 600, ink2, "end"))
        parts.append(_rect(x_of(0), top, len(PERSON) * step, y_of(EDGE) - top, "var(--ea-inset)", "none", rx=0))
        parts.append(_rect(x_of(OBSTACLE[0] - 0.5), y_of(DIVIDER), len(OBSTACLE) * step,
                           y_of(EDGE) - y_of(DIVIDER), ink3, "none", rx=1))
        for v, tint, width in ((EDGE, ink2, 1.2), (DIVIDER, ink3, 0.8)):
            parts.append(_line(x_of(0), y_of(v), x_of(len(PERSON)), y_of(v), tint, width))
        if _differs(mine, want):
            parts.append(f'<polyline points="{points(want, top)}" style="fill:none;stroke:{ink2};stroke-width:1.2;'
                         f'stroke-dasharray:2 1.5"/>')
        parts.append(f'<polyline points="{points(mine, top)}" style="fill:none;stroke:{stroke};stroke-width:1.8;'
                     f'stroke-linejoin:round"/>')
        parts.append(_t(326, top + height / 2 + 2.5, words_["outcomes"][outcome(mine)], 7, 600, stroke, "end"))
    bottom = top0 + len(got) * (height + 10) - 6
    values = "; ".join(f"{label}: {words_['outcomes'][outcome(mine)]}" for label, mine in zip(labels, got))
    return _svg(bottom, words_["alt"].format(values=values), parts), off


def blend_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["blend"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [blend_path(s, _checked(fn)) for s in SHARES])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    labels = [YOURS_TEXT[lang]["share"].format(s=_num(s, lang)) for s in SHARES]
    svg, off = drive_svg(got, [blend_path(s) for s in SHARES], labels, lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, blend))
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def steer_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["steer"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [steer_path(t, _checked(fn)) for t in LIMITS])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    labels = [YOURS_TEXT[lang]["limit"].format(s=_num(t, lang)) for t in LIMITS]
    svg, off = drive_svg(got, [steer_path(t) for t in LIMITS], labels, lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, steer))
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

def _shown(v) -> str:
    """A value in a check message: a text in double quotes, as Python would accept it."""
    return check._as_code(v) if isinstance(v, (str, list)) else repr(v)


# exercise 1: blend
def _bg(fill: str) -> str:
    return "def blend(person, system, share):\n" + f"    return {fill}\n"


_B_START = _bg("...")
_B = _bg("share * system + (1 - share) * person")
_B_SWAP = _bg("share * person + (1 - share) * system")
_B_HALF = _bg("(person + system) / 2")
_B_WHOLE = _bg("share * system + person")
_B_SYSTEM = _bg("share * system")
_B_ROUND = _bg("round(share * system + (1 - share) * person)")

# exercise 2: steer
_S_END = ("        return person\n"
          "    return blended\n")


def _sg(fill: str) -> str:
    return "def steer(person, blended, limit):\n" + f"    if {fill}:\n" + _S_END


_S_START = _sg("...")
_S = _sg("abs(person) > limit")
_S_FLIP = _sg("abs(person) < limit")
_S_MIX = _sg("abs(blended) > limit")
_S_FIXED = _sg("abs(person) > 8")
_S_SIGN = _sg("person > limit")

EXERCISES = {
    "blend": FunctionBox(
        name="blend",
        function="blend",
        start=_B_START,
        solution=_B,
        visible=[(10, -10, 0.5), (12, 0, 0.25), (8, -4, 0.75)],
        hidden=[(3, 0, 0.75), (5, 1, 0), (5, 1, 1), (-6, 2, 0.5), (-8, 2.5, 0.25), (0, -6, 0.75), (7, 7, 0.3)],
        show=_shown,
        first=[_DOTS],
        picture=blend_picture,
        mistakes=[
            Mistake("swap", wrong=_B_SWAP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your mix gives the share to the person, "
                       "and the rest to the system. With a share of 1, who should steer alone?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je mix geeft het aandeel aan de mens, en "
                       "de rest aan het systeem. Wie moet bij een aandeel van 1 alleen sturen?"),
            Mistake("half", wrong=_B_HALF,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your mix gives each of the two half, "
                       "whatever the share. Where does `share` come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je mix geeft elk van de twee de helft, "
                       "welk aandeel de aanroep ook meegeeft. Waar komt `share` in je mix?"),
            Mistake("whole", wrong=_B_WHOLE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the system gets its share, and the "
                       "person counts in full on top of it. What part is left for the person?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: het systeem krijgt zijn aandeel, en de "
                       "mens telt daarbovenop volledig mee. Welk deel blijft er over voor de mens?"),
            Mistake("system", wrong=_B_SYSTEM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your mix only has the system's part. "
                       "Where is the person?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je mix heeft alleen het deel van het "
                       "systeem. Waar is de mens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the mix: the system's command for its share, and the person's "
                            "command for the rest.",
                      "nl": "Vervang de `...` door de mix: de stuurbeweging van het systeem voor zijn aandeel, en de "
                            "stuurbeweging van de mens voor de rest."},
            "arguments": {"en": "The check calls `{call}`, with two commands and a share, and the `def` line of your "
                                "function has a different number of names between its parentheses. Can you keep "
                                "`(person, system, share)`?",
                          "nl": "De check roept `{call}` aan, met twee stuurbewegingen en een aandeel, en de "
                                "`def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je "
                                "`(person, system, share)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does the system get its share, and "
                            "the person the rest?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Krijgt het systeem zijn aandeel, en de "
                            "mens de rest?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the mix lies between two whole numbers. Does your function round "
                             "it?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier ligt de mix tussen twee hele getallen in. Rondt je functie "
                             "de mix af?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een "
                                "`return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which share keeps the car on the road, and "
                              "gets it past the obstacle?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk aandeel houdt de auto op de weg, en "
                              "brengt de auto langs het obstakel?"},
        },
    ),
    "steer": FunctionBox(
        name="steer",
        function="steer",
        start=_S_START,
        solution=_S,
        visible=[(12, 1.5, 8), (6, 1.5, 8), (6, 1.5, 4)],
        hidden=[(-12, 1.5, 8), (-6, 0.5, 4), (8, 1.5, 8), (-3, 0, 2), (0, 2, 0), (-2, -1, 5), (20, 3, 16)],
        show=_shown,
        first=[_DOTS],
        picture=steer_picture,
        mistakes=[
            Mistake("flip", wrong=_S_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test lets the person take over "
                       "when the person steers gently, and keeps the mix when the person steers hard. Which way "
                       "should the comparison point?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test laat de mens het overnemen als de "
                       "mens zacht stuurt, en houdt de mix als de mens hard stuurt. Welke kant moet de vergelijking "
                       "op wijzen?"),
            Mistake("mix", wrong=_S_MIX,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test looks at how hard the mix "
                       "steers. Whose steering should your test look at: the person's, or the mix?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test kijkt naar hoe hard de mix "
                       "stuurt. Naar wie moet je test kijken: de mens of de mix?"),
            Mistake("fixed", wrong=_S_FIXED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test compares with 8, whatever "
                       "limit the call gives. Which name holds the limit?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test vergelijkt met 8, welke grens de "
                       "aanroep ook meegeeft. Welke naam bevat de grens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that is `True` when the person steers harder than the "
                            "limit, to the left or to the right.",
                      "nl": "Vervang de `...` door een test: `True` als de mens harder stuurt dan de grens, naar "
                            "links of naar rechts."},
            "arguments": {"en": "The check calls `{call}`, with two commands and a limit, and the `def` line of your "
                                "function has a different number of names between its parentheses. Can you keep "
                                "`(person, blended, limit)`?",
                          "nl": "De check roept `{call}` aan, met twee stuurbewegingen en een grens, en de "
                                "`def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je "
                                "`(person, blended, limit)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does the person take over exactly "
                            "when the person steers harder than the limit?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neemt de mens het precies over als de "
                            "mens harder stuurt dan de grens?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the person steers hard to the right, so the command is negative. "
                             "Does your test see how hard the person steers, whatever the direction?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier stuurt de mens hard naar rechts, dus is de stuurbeweging "
                             "negatief. Ziet je test hoe hard de mens stuurt, welke kant het ook op is?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Do both branches still end in a "
                                "`return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigen beide takken nog met een "
                                "`return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: at which limit does the car stay on the road "
                              "and get past the obstacle?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke grens blijft de auto op de weg "
                              "en komt de auto langs het obstakel?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["blend", "steer", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("blend", _B_START, "empty", None),
    ("blend", "", "empty", None),
    ("blend", _B, "correct", None),
    ("blend", _bg("(1 - share) * person + share * system"), "correct", None),
    ("blend", _bg("person + share * (system - person)"), "correct", None),
    ("blend", _bg("system * share + person * (1 - share)"), "correct", None),
    ("blend", _B_SWAP, "wrong", "swap"),
    ("blend", _bg("(1 - share) * system + share * person"), "wrong", "swap"),
    ("blend", _B_HALF, "wrong", "half"),
    ("blend", _bg("0.5 * person + 0.5 * system"), "wrong", "half"),
    ("blend", _B_WHOLE, "wrong", "whole"),
    ("blend", _B_SYSTEM, "wrong", "system"),
    ("blend", _B_ROUND, "almost", None),
    ("blend", _bg("int(share * system + (1 - share) * person)"), "almost", None),
    ("blend", _bg("0"), "wrong", None),
    ("blend", _bg("share * system + (1 - share) * person)"), "error", None),
    ("blend", _B.replace("def blend(person, system, share):", "def blend(person, system):"), "error", "arguments"),
    ("blend", _B.replace("    return ", "    if share == -1:\n        return "), "wrong", "unreached"),
    ("blend", _B.replace("return", "answer ="), "wrong", "no-return"),
    ("blend", "def blend(person, system, share):\n    print(share * system + (1 - share) * person)\n", "wrong",
     "prints"),
    ("blend", _B.replace("def blend(person, system, share):\n", "def blend(person, system, share):\n    extra = ...\n"),
     "wrong", "dots-left"),
    ("blend", "x = 1\n", "wrong", "no-function"),
    ("steer", _S_START, "empty", None),
    ("steer", "", "empty", None),
    ("steer", _S, "correct", None),
    ("steer", _sg("limit < abs(person)"), "correct", None),
    ("steer", _sg("person > limit or person < -limit"), "correct", None),
    ("steer", _S_FLIP, "wrong", "flip"),
    ("steer", _sg("limit > abs(person)"), "wrong", "flip"),
    ("steer", _S_MIX, "wrong", "mix"),
    ("steer", _S_FIXED, "wrong", "fixed"),
    ("steer", _S_SIGN, "almost", None),
    ("steer", _sg("limit < person"), "almost", None),
    ("steer", _sg("False"), "wrong", None),
    ("steer", _sg("abs(person) > limit:"), "error", None),
    ("steer", _S.replace("def steer(person, blended, limit):", "def steer(person, blended):"), "error", "arguments"),
    ("steer", _S.replace("    return blended\n", "    if limit == -1:\n        return blended\n"), "wrong",
     "unreached"),
    ("steer", _S.replace("return", "answer ="), "wrong", "no-return"),
    ("steer", _S.replace("    return blended\n", "    print(blended)\n"), "wrong", "prints"),
    ("steer", _S.replace("def steer(person, blended, limit):\n", "def steer(person, blended, limit):\n    extra = ...\n"),
     "wrong", "dots-left"),
    ("steer", "x = 1\n", "wrong", "no-function"),
]
