# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson cog-experiments: the course's own `rotation_times` and `best_speed`, the exercises with their
known mistakes, the idea picture of mental rotation and of what EEG, MEG and fMRI are sharp about, and the pictures of
the learner's line through reaction times and of the loss of each speed.

Sources, read on 30 November 2026. Roger N. Shepard and Jacqueline Metzler, "Mental Rotation of Three-Dimensional
Objects", Science, New Series, Vol. 171, No. 3972 (Feb. 19, 1971), pp. 701-703: "each of eight adult subjects was
presented with 1600 pairs of perspective line drawings"; the ten objects each "consisted of ten solid cubes attached
face-to-face to form a rigid armlike structure with exactly three right-angled "elbows"."; "the 1600 pairs presented to
each subject included 800 "same" pairs"; the other pairs differed by a reflection and a rotation; ten angular
differences from 0 to 180 degrees; a lever on the right for "same", one on the left for "different"; "On the average
only 3.2 percent of the responses were incorrect."; "reaction time is a strikingly linear function of the angular
difference between the two three-dimensional objects portrayed."; "a value of about 1 second at 0° of rotation for all
subjects" and "values ranging from 4 to 6 seconds at 180° of rotation, depending upon the particular individual"; the
time was "no longer for a rotation in depth than for a rotation merely in the picture plane"; "the average rate at
which these particular objects can be thus "rotated" is roughly 60° per second"; "Although introspective reports must
be interpreted with caution, all subjects claimed (i) that to make the required comparison they first had to imagine
one object as rotated into the same orientation as the other".
Nigel J.T. Thomas, "Mental Imagery", supplement "Mental rotation", Stanford Encyclopedia of Philosophy (Fall 2014
archive): "It was as if the subjects were rotating their mental image at a steady rate."; Just and Carpenter argued
"that the linear increase in reaction time arose not from the inner rotation of an image", but from a need to make more
eye movements.
Laura Sanders, "How Hans Berger's quest for telepathy spurred modern brain science", Science News (July 6, 2021):
"Berger's machine, first used successfully in 1924"; in 1929, "Berger finally published" the results; the paper
"Über das Elektrenkephalogramm des Menschen". Wikipedia, "Hans Berger": Berger (1929), Archiv für Psychiatrie und
Nervenkrankheiten 87: 527-570.
Christos Chatzichristos, Eleftherios Kofidis, Lieven De Lathauwer, Sergios Theodoridis and Sabine Van Huffel, "Early
soft and flexible fusion of EEG and fMRI via tensor decompositions", arXiv:2005.07134 (2020): "EEG offers good temporal
resolution while fMRI is better in its spatial resolution."; fMRI measures "fluctuations of the blood-oxygen-level
dependent (BOLD) signal"; "The first BOLD fluctuation occurs roughly 2–3 seconds after the onset of the neural
activity"; "This rises to a peak after 4–6 seconds, before falling back to the baseline"; "Although fMRI has a high
spatial resolution, often at the millimeter scale"; EEG is "sensitive to millisecond changes in neural processing";
"EEG has poor spatial resolution, limited by the number of electrodes employed".
Karolinska Institutet, NatMEG Core Facility, "What is MEG?" (page updated 15 June 2026): MEG "measures weak magnetic
fields that occur as the result of brain activity"; "resulting in a resolution on the order of a millisecond"; "Like
EEG and in contrast to fMRI, MEG excels at temporal resolution."; MEG scanners "operate inside a magnetically shielded
room"; "typical MEG fields are on the order of several tens to hundreds of femto(10-15)-tesla", against about 50
microtesla for the Earth's field.
The reaction times of the pictures and the checks are made up for this lesson, in the pattern Shepard and Metzler
measured. Every value a learner's code gives back is shown through html.escape."""
import ast
import html
import math
from numbers import Real

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-experiments"
LANGS = ("en", "nl")


# ======== the course's own functions ======================================================================================

# The reaction times of the pictures: one made-up person, in the pattern Shepard and Metzler measured, about 1 second at
# 0 degrees and a straight line up. Ten angles from 0 to 180 degrees, and the average time in seconds at each.
ANGLES = [0, 20, 40, 60, 80, 100, 120, 140, 160, 180]
TIMES = [1.1, 1.3, 1.9, 2.1, 2.7, 2.9, 3.5, 3.7, 4.3, 4.5]
# The speeds, in degrees per second, that the picture of best_speed tries; and the start of the line in seconds.
SPEEDS = [30, 40, 50, 60, 70, 80]
START = 1


def rotation_times(angles, start, speed):
    """The reaction time the line predicts for each angle: the start, plus the turning at a speed in degrees per
    second."""
    times = []
    for angle in angles:
        times.append(start + angle / speed)
    return times


def _losses(speeds, angles, times, start) -> list:
    """The mean squared error of the line for each speed."""
    out = []
    for speed in speeds:
        residuals = [t - (start + a / speed) for a, t in zip(angles, times)]
        out.append(sum(r * r for r in residuals) / len(residuals))
    return out


def best_speed(speeds, angles, times, start):
    """The speed from the list whose line has the lowest loss, as in fitting a line by hand."""
    losses = _losses(speeds, angles, times, start)
    best = 0
    for k in range(len(losses)):
        if losses[k] < losses[best]:
            best = k
    return speeds[best]


def numbers() -> dict:
    """The numbers the texts of the lesson name."""
    return {
        # the worked example: 1.0 second at 0 degrees and 4.0 at 180 degrees
        "turning": 4.0 - 1.0, "speed": 180 / (4.0 - 1.0), "at_90": 1.0 + 90 / (180 / (4.0 - 1.0)),
        # Shepard and Metzler: about 1 second at 0 degrees, and 4 to 6 seconds at 180 degrees
        "fastest": 180 / (4 - 1), "slowest": 180 / (6 - 1),
        # the exercises
        "times_60": rotation_times([0, 60, 120, 180], 1, 60), "times_half": rotation_times([0, 90, 180], 0.5, 60),
        "best": best_speed(SPEEDS, ANGLES, TIMES, START),
        "losses": [round(x, 3) for x in _losses(SPEEDS, ANGLES, TIMES, START)],
        # the magnetic fields of MEG: the Earth's 50 microtesla against 100 femtotesla
        "earth_over_meg": 50e-6 / 100e-15,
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




# the idea picture: the reaction times of Shepard and Metzler beside what EEG, MEG and fMRI are sharp about
IDEA_TEXT = {
    "en": {
        "left": "Shepard and Metzler (1971)",
        "angle": "angle (degrees)",
        "seconds": "s",
        "start": "about 1 s",
        "end": "4 to 6 s",
        "line": "a straight line per person",
        "where": "↑ sharper about where",
        "when": "sharper about when →",
        "methods": [("fMRI", "millimeters, seconds late"), ("MEG", "milliseconds"), ("EEG", "milliseconds")],
        "trade": "sharp about one, vague about the other",
        "alt": "Left: the reaction time of Shepard and Metzler against the angle, a straight line from about 1 second "
               "at 0 degrees to 4 to 6 seconds at 180 degrees, depending on the person. Right: what each measurement "
               "of the brain is sharp about. EEG and MEG are sharp about when, within milliseconds, and vague about "
               "where; fMRI is sharp about where, to millimeters, and seconds late.",
    },
    "nl": {
        "left": "Shepard en Metzler (1971)",
        "angle": "hoek (graden)",
        "seconds": "s",
        "start": "ongeveer 1 s",
        "end": "4 tot 6 s",
        "line": "een rechte lijn per persoon",
        "where": "↑ scherper over waar",
        "when": "scherper over wanneer →",
        "methods": [("fMRI", "millimeters, seconden laat"), ("MEG", "milliseconden"), ("EEG", "milliseconden")],
        "trade": "scherp over het een, vaag over het ander",
        "alt": "Links: de reactietijd van Shepard en Metzler tegen de hoek, een rechte lijn van ongeveer 1 seconde bij "
               "0 graden tot 4 à 6 seconden bij 180 graden, afhankelijk van de persoon. Rechts: waar elke meting van "
               "het brein scherp over is. EEG en MEG zijn scherp over wanneer, binnen milliseconden, en vaag over "
               "waar; fMRI is scherp over waar, tot op millimeters, en seconden laat.",
    },
}
# the left chart: angle 0 to 180 along x, 0 to 6 seconds along y
_IX0, _IX1, _IY0, _IY1 = 26.0, 132.0, 140.0, 26.0
# the right panel: where the three measurements sit, from vague to sharp
_RX0, _RX1, _RY0, _RY1 = 192.0, 322.0, 140.0, 26.0
_SPOTS = {"fMRI": (0.18, 0.86), "MEG": (0.84, 0.42), "EEG": (0.84, 0.16)}


def _ix(angle: float) -> float:
    return _IX0 + (_IX1 - _IX0) * angle / 180


def _iy(seconds: float) -> float:
    return _IY0 - (_IY0 - _IY1) * seconds / 6


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, axis = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-axis)"
    parts = [_t(4, 12, w["left"], 8.5, 600, ink2)]
    parts += [_line(_IX0, _IY0, _IX1, _IY0, axis), _line(_IX0, _IY0, _IX0, _IY1, axis)]
    for s in (0, 2, 4, 6):
        parts.append(_t(_IX0 - 4, _iy(s) + 3, f"{s} {w['seconds']}" if s == 6 else str(s), 7, 400, ink2, "end"))
    for a in (0, 90, 180):
        parts.append(_t(_ix(a), _IY0 + 10, str(a), 7, 400, ink2, "middle"))
    parts.append(_t((_IX0 + _IX1) / 2, _IY0 + 20, w["angle"], 7, 400, ink2, "middle"))
    for end in (4, 6):
        parts.append(_line(_ix(0), _iy(1), _ix(180), _iy(end), ink, 1.4))
        parts.append(f'<circle cx="{_ix(180):.1f}" cy="{_iy(end):.1f}" r="2.2" style="fill:{ink}"/>')
    parts.append(f'<circle cx="{_ix(0):.1f}" cy="{_iy(1):.1f}" r="2.2" style="fill:{ink}"/>')
    parts.append(_t(_ix(0) + 4, _iy(1) + 11, w["start"], 7, 400, ink2))
    parts.append(_t(_ix(180) + 4, _iy(5) + 3, w["end"], 7, 600, ink))
    parts.append(_t((_IX0 + _IX1) / 2, 172, w["line"], 7, 400, ink2, "middle"))
    # right: from vague to sharp, about where (up) and about when (to the right)
    parts += [_line(_RX0, _RY0, _RX1, _RY0, axis), _line(_RX0, _RY0, _RX0, _RY1, axis)]
    parts.append(_t(_RX0, 12, w["where"], 7.5, 600, ink2))
    parts.append(_t(_RX1, _RY0 + 12, w["when"], 7.5, 600, ink2, "end"))
    for name, note in w["methods"]:
        fx, fy = _SPOTS[name]
        x, y = _RX0 + (_RX1 - _RX0) * fx, _RY0 - (_RY0 - _RY1) * fy
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" style="fill:{ink}"/>')
        anchor, dx = ("start", 6) if fx < 0.5 else ("end", -6)
        parts.append(_t(x + dx, y - 1, name, 8, 600, ink, anchor))
        parts.append(_t(x + dx, y + 8, note, 6.8, 400, ink2, anchor))
    parts.append(_t((_RX0 + _RX1) / 2, 172, w["trade"], 6.8, 400, ink2, "middle"))
    return _svg(176, w["alt"], parts)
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


# ======== the learner's own work ==========================================================================================

YOURS_TEXT = {
    "en": {
        "rotation": {
            "title": "Your rotation_times() over the reaction times",
            "intro": "The dots are the average reaction times of one made-up person at ten angles, in the pattern Shepard and Metzler measured. The line is what your `rotation_times(angles, 1, 50)` predicts: a start of 1 second, and a speed of 50 degrees per second.",
            "none": "Your `rotation_times` does not give back a list of ten numbers yet. The picture appears when it does.",
            "right": "Right: your line runs through the dots, never more than 0.1 second from one. Is 50 degrees per second the best speed for this person, or would 40 or 60 fit better?",
            "off": "A purple point differs from the course, and the dashed gray line shows what the course gives. Does your `rotation_times` add `start` to the time the turning takes, the angle divided by `speed`?",
        },
        "speed": {
            "title": "Your best_speed() and the loss of each speed",
            "intro": "Each bar is the loss of the line with a start of 1 second at one speed, over the dots of Exercise 1. The orange bar is the speed your `best_speed` gives back; below, the line at that speed is drawn on the dots, with its residuals.",
            "none": "Your `best_speed` does not give back one of the speeds from 30 to 80 yet. The picture appears when it does.",
            "right": "Right: 50 degrees per second has the lowest loss, 0.01, and every residual is 0.1 second. Turning 180 degrees then takes 3.6 seconds: slower or faster than the roughly 60 degrees per second of Shepard and Metzler?",
            "off": "Your `best_speed` gives {got}, and the lowest bar is at 50: the line at {got} lies further from the dots. Do your residuals subtract the whole line, start and turning, from the times?",
        },
        "legend": ["measured (made up)", "your line", "the course"],
        "angle": "angle (degrees)",
        "seconds": "s",
        "losses": "loss of each speed",
        "speeds": "speed (degrees per second)",
        "yours": "your best_speed",
        "below": "the line at your speed, with its residuals",
        "alt_rotation": "Ten made-up reaction times from 1.1 seconds at 0 degrees to 4.5 seconds at 180 degrees, and your "
                        "rotation_times for a start of 1 second and 50 degrees per second: {values}.",
        "alt_speed": "The loss of the line for the speeds 30 to 80 degrees per second: {losses}. Your best_speed picks "
                     "{got}; the line at that speed is drawn on the ten reaction times, with its residuals.",
    },
    "nl": {
        "rotation": {
            "title": "Jouw rotation_times() over de reactietijden",
            "intro": "De punten zijn de gemiddelde reactietijden van één verzonnen persoon bij tien hoeken, in het patroon dat Shepard en Metzler maten. De lijn is wat je `rotation_times(angles, 1, 50)` voorspelt: een begin van 1 seconde, en een snelheid van 50 graden per seconde.",
            "none": "Je `rotation_times` geeft nog geen lijst van tien getallen terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: je lijn loopt door de punten, nergens meer dan 0,1 seconde van een punt af. Is 50 graden per seconde de beste snelheid voor deze persoon, of past 40 of 60 beter?",
            "off": "Een paars punt verschilt van de course, en de grijze stippellijn laat zien wat de course geeft. Telt je `rotation_times` de draaitijd, de hoek gedeeld door `speed`, op bij `start`?",
        },
        "speed": {
            "title": "Jouw best_speed() en de loss van elke snelheid",
            "intro": "Elke staaf is de loss van de lijn met een begin van 1 seconde bij één snelheid, over de punten van Oefening 1. De oranje staaf hoort bij de snelheid uit je `best_speed`; daaronder staat de lijn bij deze snelheid over de punten, met de residuen.",
            "none": "Je `best_speed` geeft nog geen van de snelheden van 30 tot 80 terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: 50 graden per seconde heeft de laagste loss, 0,01, en elk residu is 0,1 seconde. Een draai van 180 graden kost dan 3,6 seconden: trager of sneller dan de ongeveer 60 graden per seconde van Shepard en Metzler?",
            "off": "Je `best_speed` geeft {got}, en de laagste staaf staat bij 50: de lijn bij {got} ligt verder van de punten. Trekken je residuen de hele lijn, begin en draaien, van de tijden af?",
        },
        "legend": ["gemeten (verzonnen)", "jouw lijn", "de course"],
        "angle": "hoek (graden)",
        "seconds": "s",
        "losses": "loss van elke snelheid",
        "speeds": "snelheid (graden per seconde)",
        "yours": "jouw best_speed",
        "below": "de lijn bij jouw snelheid, met de residuen",
        "alt_rotation": "Tien verzonnen reactietijden van 1,1 seconde bij 0 graden tot 4,5 seconden bij 180 graden, en je "
                        "rotation_times voor een begin van 1 seconde en 50 graden per seconde: {values}.",
        "alt_speed": "De loss van de lijn voor de snelheden 30 tot 80 graden per seconde: {losses}. Je best_speed kiest "
                     "{got}; de lijn bij deze snelheid staat over de tien reactietijden, met de residuen.",
    },
}
PICTURE_SPEED = 50   # the speed of the picture of rotation_times


def _real(x) -> bool:
    """A number, int or float or a numpy number, and not a bool."""
    return isinstance(x, Real) and not isinstance(x, bool) and math.isfinite(float(x))


def _number_list(got) -> list:
    """A list the learner gave back, checked: as many finite numbers as there are angles."""
    if not isinstance(got, (list, tuple)) or len(got) != len(ANGLES) or not all(_real(x) for x in got):
        raise TypeError("not a list of ten numbers")
    return [float(x) for x in got]


def _num(x: float, lang: str, digits: int = 2) -> str:
    text_ = f"{x:.{digits}f}"
    return text_.replace(".", ",") if lang == "nl" else text_


# the chart of reaction times: angle 0 to 180 along x, 0 to 5 seconds along y
_CX0, _CX1 = 40.0, 318.0


def _cx(angle: float) -> float:
    return _CX0 + (_CX1 - _CX0) * angle / 180


def _cy(seconds: float, bottom: float, top: float) -> float:
    s = 5.3 if seconds > 5.3 else (-0.3 if seconds < -0.3 else seconds)
    return bottom - (bottom - top) * s / 5


def _time_axes(words: dict, bottom: float, top: float) -> list:
    ink2, axis = "var(--ea-ink-2)", "var(--ea-axis)"
    parts = [_line(_CX0, bottom, _CX1, bottom, axis), _line(_CX0, bottom, _CX0, top, axis)]
    for s in (0, 1, 2, 3, 4, 5):
        label = f"{s} {words['seconds']}" if s == 5 else str(s)
        parts.append(_t(_CX0 - 4, _cy(s, bottom, top) + 3, label, 7, 400, ink2, "end"))
    for a in (0, 60, 120, 180):
        parts.append(_t(_cx(a), bottom + 10, str(a), 7, 400, ink2, "middle"))
    return parts


def _dots(bottom: float, top: float) -> list:
    return [f'<circle cx="{_cx(a):.1f}" cy="{_cy(t, bottom, top):.1f}" r="2.6" style="fill:var(--ea-data)"/>'
            for a, t in zip(ANGLES, TIMES)]


def _polyline(values: list, bottom: float, top: float, stroke: str, dash: str = "") -> str:
    points = " ".join(f"{_cx(a):.1f},{_cy(v, bottom, top):.1f}" for a, v in zip(ANGLES, values))
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return f'<polyline points="{points}" style="fill:none;stroke:{stroke};stroke-width:1.6{dashed}"/>'


def rotation_svg(got: list, words: dict, lang: str) -> tuple:
    """The made-up reaction times and the learner's line; True as second value when a point differs from the course."""
    want = rotation_times(ANGLES, START, PICTURE_SPEED)
    off = any(abs(g - w) > 1e-9 for g, w in zip(got, want))
    bottom, top = 156.0, 28.0
    color = "var(--ea-loss)" if off else "var(--ea-pred)"
    parts = _time_axes(words, bottom, top)
    parts.append(_t((_CX0 + _CX1) / 2, bottom + 21, words["angle"], 7, 400, "var(--ea-ink-2)", "middle"))
    if off:
        parts.append(_polyline(want, bottom, top, "var(--ea-ink-2)", "4 3"))
    parts.append(_polyline(got, bottom, top, color))
    parts += [f'<circle cx="{_cx(a):.1f}" cy="{_cy(v, bottom, top):.1f}" r="2" style="fill:{color}"/>'
              for a, v in zip(ANGLES, got)]
    parts += _dots(bottom, top)
    legend = [(words["legend"][0], "var(--ea-data)", ""), (words["legend"][1], color, "")]
    if off:
        legend.append((words["legend"][2], "var(--ea-ink-2)", "4 3"))
    x = _CX0
    for label, stroke, dash in legend:
        if dash or label == words["legend"][1]:
            parts.append(_line(x, 10, x + 14, 10, stroke, 1.6, dash))
        else:
            parts.append(f'<circle cx="{x + 7:.1f}" cy="10" r="2.6" style="fill:{stroke}"/>')
        parts.append(_t(x + 18, 13, label, 7.5, 400, "var(--ea-ink-2)"))
        x += 30 + 4.2 * len(label)
    values = ", ".join(_num(v, lang, 1) for v in got)
    return _svg(184, words["alt_rotation"].format(values=values), parts), off


def rotation_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["rotation"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: _number_list(fn(list(ANGLES), START, PICTURE_SPEED)))
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = rotation_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def speed_svg(got: int, words: dict, lang: str) -> str:
    """The loss of each speed as bars, the learner's pick in orange, and its line on the dots with the residuals."""
    losses = _losses(SPEEDS, ANGLES, TIMES, START)
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    parts = [_t(_CX0, 12, words["losses"], 7.5, 600, ink2)]
    base, height = 92.0, 62.0
    step = (_CX1 - _CX0) / len(SPEEDS)
    tallest = losses[0]
    for x in losses:
        tallest = x if x > tallest else tallest
    parts.append(_line(_CX0, base, _CX1, base, "var(--ea-axis)"))
    for k, (speed, loss) in enumerate(zip(SPEEDS, losses)):
        x = _CX0 + step * k + step * 0.2
        h = height * loss / tallest
        mine = speed == got
        fill, stroke = ("var(--ea-param-wash)", "var(--ea-param)") if mine else ("var(--ea-loss-wash)", "var(--ea-loss)")
        parts.append(_rect(x, base - h, step * 0.6, h, fill, stroke, rx=1))
        parts.append(_t(x + step * 0.3, base - h - 3, _num(loss, lang), 7, 400, "var(--ea-loss-text)", "middle"))
        parts.append(_t(x + step * 0.3, base + 10, str(speed), 7.5, 700 if mine else 400,
                        "var(--ea-param-text)" if mine else ink2, "middle"))
    parts.append(_t((_CX0 + _CX1) / 2, base + 21, words["speeds"], 7, 400, ink2, "middle"))
    parts.append(_rect(_CX1 - 70, 4, 9, 8, "var(--ea-param-wash)", "var(--ea-param)", rx=1))
    parts.append(_t(_CX1 - 57, 11.5, words["yours"], 7.5, 400, "var(--ea-param-text)"))
    # below: the line at the learner's speed over the dots, with the residuals
    bottom, top = 236.0, 140.0
    parts.append(_t(_CX0, 130, words["below"], 7.5, 600, ink2))
    parts += _time_axes(words, bottom, top)
    line = rotation_times(ANGLES, START, got)
    for a, t, v in zip(ANGLES, TIMES, line):
        parts.append(_line(_cx(a), _cy(t, bottom, top), _cx(a), _cy(v, bottom, top), "var(--ea-residual)", 1.4))
    parts.append(_polyline(line, bottom, top, "var(--ea-pred)"))
    parts += _dots(bottom, top)
    parts.append(_t((_CX0 + _CX1) / 2, bottom + 21, words["angle"], 7, 400, ink2, "middle"))
    alt = words["alt_speed"].format(losses=", ".join(_num(x, lang) for x in losses), got=got)
    return _svg(262, alt, parts)


def speed_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["speed"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(list(SPEEDS), list(ANGLES), list(TIMES), START))
    if got is _STOPPED or not _real(got) or float(got) not in [float(s) for s in SPEEDS]:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pick = SPEEDS[[float(s) for s in SPEEDS].index(float(got))]
    best = best_speed(SPEEDS, ANGLES, TIMES, START)
    svg = speed_svg(pick, words, lang)
    note = _note(w["right"]) if pick == best else _note(w["off"].format(got=pick), _LOSS_UI)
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

# exercise 1: rotation_times
_R_HEAD = ("def rotation_times(angles, start, speed):\n"
           "    times = []\n"
           "    for angle in angles:\n")
_R_TAIL = "    return times\n"


def _ro(fill: str) -> str:
    return _R_HEAD + f"        times.append({fill})\n" + _R_TAIL


_R_START = _ro("...")
_R = _ro("start + angle / speed")
_R_TIMES = _ro("start + angle * speed")
_R_NOSTART = _ro("angle / speed")
_R_ORDER = _ro("(start + angle) / speed")

# exercise 2: best_speed
_S_HEAD = ("import numpy as np\n"
           "\n"
           "\n"
           "def best_speed(speeds, angles, times, start):\n"
           "    angles = np.array(angles)\n"
           "    times = np.array(times)\n"
           "    losses = []\n"
           "    for speed in speeds:\n")
_S_TAIL = ("        losses.append((residuals ** 2).mean())\n"
           "    losses = np.array(losses)\n"
           "    return speeds[losses.argmin()]\n")


def _sp(fill: str) -> str:
    return _S_HEAD + f"        residuals = {fill}\n" + _S_TAIL


_S_START = _sp("...")
_S = _sp("times - (start + angles / speed)")
_S_TIMES = _sp("times - (start + angles * speed)")
_S_NOSTART = _sp("times - angles / speed")
_S_BRACKETS = _sp("times - start + angles / speed")

EXERCISES = {
    "rotation": FunctionBox(
        name="rotation",
        function="rotation_times",
        start=_R_START,
        solution=_R,
        visible=[([0, 60, 120, 180], 1, 60), ([0, 90, 180], 0.5, 60)],
        hidden=[([0, 20, 40], 1, 50), ([30], 2, 30), ([], 1, 60), ([0, 180], 1.2, 45), ([100, 0], 0.8, 40),
                ([180], 1, 36), ([0, 45, 90], 0.6, 45)],
        python_values=True,
        first=[_DOTS],
        picture=rotation_picture,
        mistakes=[
            Mistake("times", wrong=_R_TIMES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your line multiplies the angle by the speed, so a faster turner gets slower. How many seconds do `angle` degrees take at `speed` degrees per second?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijn vermenigvuldigt de hoek met de snelheid, en wie sneller draait, wordt dan trager. Hoeveel seconden kosten `angle` graden bij `speed` graden per seconde?"),
            Mistake("nostart", wrong=_R_NOSTART,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your line has only the turning, so it predicts 0 seconds at 0 degrees. Which time comes on top of the turning, for seeing, comparing and answering?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijn heeft alleen het draaien, en voorspelt dus 0 seconden bij 0 graden. Welke tijd komt boven op het draaien, voor zien, vergelijken en antwoorden?"),
            Mistake("order", wrong=_R_ORDER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your parentheses divide the start by the speed too. Which part of the time depends on the speed, and which part does not?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je haakjes delen ook het begin door de snelheid. Welk deel van de tijd hangt af van de snelheid, en welk deel niet?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the time for one `angle`: the start, plus the time the turning takes.",
                      "nl": "Vervang de `...` door de tijd voor één `angle`: het begin, plus de tijd die het draaien kost."},
            "arguments": {"en": "The check calls `{call}`, with a list of angles, a start and a speed, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(angles, start, speed)`?",
                          "nl": "De check roept `{call}` aan, met een lijst hoeken, een begin en een snelheid, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(angles, start, speed)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your line give for each angle the start, plus the angle divided by the speed?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je lijn voor elke hoek het begin, plus de hoek gedeeld door de snelheid?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your line use the `speed` it gets, or a fixed number?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gebruikt je lijn de `speed` die de functie krijgt, of een vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return times`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return times`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how far does your line lie from the dots?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe ver ligt je lijn van de punten?"},
        },
    ),
    "speed": FunctionBox(
        name="speed",
        function="best_speed",
        start=_S_START,
        solution=_S,
        visible=[(SPEEDS, ANGLES, TIMES, 1), ([40, 50, 60], [0, 90, 180], [1.0, 2.6, 4.1], 1)],
        hidden=[([40, 50, 60, 70, 80], [0, 90, 180], [0.5, 2.0, 3.5], 0.5),
                ([20, 30, 40, 50], [0, 60, 120, 180], [2.0, 4.0, 6.1, 7.9], 2),
                ([45, 60, 75], [0, 90, 180], [0.8, 2.3, 3.9], 0.8),
                ([30, 60, 90], [0, 30, 60, 90], [1.5, 2.0, 2.4, 3.0], 1.5),
                ([50], [0, 180], [1.0, 4.6], 1),
                ([60, 50, 40], [0, 90, 180], [1.0, 2.6, 4.1], 1),
                ([30, 40, 50, 60, 70, 80], [180, 0, 90], [4.6, 1.2, 2.8], 1.2),
                ([40, 50, 60, 70, 80], [0, 60, 120, 180], [0.0, 1.0, 2.0, 3.0], 0)],
        python_values=True,
        first=[_DOTS],
        picture=speed_picture,
        mistakes=[
            Mistake("times", wrong=_S_TIMES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your line multiplies the angles by the speed, so the slowest speed always fits best. How many seconds do the angles take at `speed` degrees per second?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijn vermenigvuldigt de hoeken met de snelheid, en de laagste snelheid past dan altijd het best. Hoeveel seconden kosten de hoeken bij `speed` graden per seconde?"),
            Mistake("nostart", wrong=_S_NOSTART,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your residuals leave out `start`, so the line has to make up for the start with a slower speed. What does the line predict at 0 degrees?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je residuen laten `start` weg, en de lijn moet het begin dan goedmaken met een lagere snelheid. Wat voorspelt de lijn bij 0 graden?"),
            Mistake("brackets", wrong=_S_BRACKETS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: without parentheses, your residuals subtract the start and then add the angles divided by the speed. Which part of the line should be subtracted too?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zonder haakjes trekken je residuen het begin af en tellen daarna de hoeken gedeeld door de snelheid op. Welk deel van de lijn hoort er ook af?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the residuals: the times minus the line at this speed.",
                      "nl": "Vervang de `...` door de residuen: de tijden min de lijn bij deze snelheid."},
            "arguments": {"en": "The check calls `{call}`, with a list of speeds, the angles, the times and a start, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(speeds, angles, times, start)`?",
                          "nl": "De check roept `{call}` aan, met een lijst snelheden, de hoeken, de tijden en een begin, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(speeds, angles, times, start)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Are your residuals the times minus the whole line, the start plus the angles divided by the speed?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Zijn je residuen de tijden min de hele lijn, het begin plus de hoeken gedeeld door de snelheid?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your line use the `start` it gets, or a fixed number?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gebruikt je lijn de `start` die de functie krijgt, of een vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return speeds[losses.argmin()]`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return speeds[losses.argmin()]`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how much higher is the loss one speed step away from the best?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel hoger is de loss één snelheid naast de beste?"},
        },
    ),
}

# The lesson is done when these are correct. "method" is the choice question at the end.
REQUIRED = ["rotation", "speed", "method"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("rotation", _R_START, "empty", None),
    ("rotation", "", "empty", None),
    ("rotation", _R, "correct", None),
    ("rotation", _ro("angle / speed + start"), "correct", None),
    ("rotation", _ro("start + (angle / speed)"), "correct", None),
    ("rotation", _ro("float(start + angle / speed)"), "correct", None),
    ("rotation", _R_TIMES, "wrong", "times"),
    ("rotation", _R_NOSTART, "wrong", "nostart"),
    ("rotation", _R_ORDER, "wrong", "order"),
    ("rotation", _ro("start + angle / 60"), "almost", None),
    ("rotation", _ro("start - angle / speed"), "wrong", None),
    ("rotation", _ro("strt + angle / speed"), "error", None),
    ("rotation", _R.replace("def rotation_times(angles, start, speed):", "def rotation_times(angles, speed):"), "error", "arguments"),
    ("rotation", _R.replace("    return times\n", "    if start < -100:\n        return times\n"), "wrong", "unreached"),
    ("rotation", _R.replace("    return times\n", "    result = times\n"), "wrong", "no-return"),
    ("rotation", _R.replace("    return times\n", "    print(times)\n"), "wrong", "prints"),
    ("rotation", _R.replace("    return times\n", "    extra = ...\n    return times\n"), "wrong", "dots-left"),
    ("rotation", "x = 1\n", "wrong", "no-function"),
    ("speed", _S_START, "empty", None),
    ("speed", "", "empty", None),
    ("speed", _S, "correct", None),
    ("speed", _sp("(start + angles / speed) - times"), "correct", None),
    ("speed", _sp("times - start - angles / speed"), "correct", None),
    ("speed", _sp("times - (angles / speed + start)"), "correct", None),
    ("speed", _S_TIMES, "wrong", "times"),
    ("speed", _S_NOSTART, "wrong", "nostart"),
    ("speed", _S_BRACKETS, "wrong", "brackets"),
    ("speed", _sp("times - (1 + angles / speed)"), "almost", None),
    ("speed", _sp("times - (start * angles / speed)"), "wrong", None),
    ("speed", _sp("tims - (start + angles / speed)"), "error", None),
    ("speed", _S.replace("def best_speed(speeds, angles, times, start):", "def best_speed(speeds, angles, times):"), "error", "arguments"),
    ("speed", _S.replace("    return speeds[losses.argmin()]\n", "    if start < -100:\n        return speeds[losses.argmin()]\n"), "wrong", "unreached"),
    ("speed", _S.replace("    return speeds[losses.argmin()]\n", "    result = speeds[losses.argmin()]\n"), "wrong", "no-return"),
    ("speed", _S.replace("    return speeds[losses.argmin()]\n", "    print(speeds[losses.argmin()])\n"), "wrong", "prints"),
    ("speed", _S.replace("    return speeds[losses.argmin()]\n", "    extra = ...\n    return speeds[losses.argmin()]\n"), "wrong", "dots-left"),
    ("speed", "x = 1\n", "wrong", "no-function"),
]
