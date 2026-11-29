# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-edge-iot: the megabytes a sensor makes in a day, the days its battery lasts, and the
closest place where a model fits and answers in time; the pictures of the learner's functions, the picture of the
idea, and the demo that weighs the sensor, the edge gateway and the cloud.

The numbers. The sensor, its battery and the three places are made up, of a realistic size. A MB is 1,000,000 bytes.
The pump's sensor measures its vibrations 1,000 times a second, 2 bytes each; its model looks at each second and
answers in 1 byte. The battery holds 20,000 J, roughly two AA batteries; the radio needs 10 J for each MB it sends;
measuring and staying awake take 20 J a day; a model on the sensor takes 20 J a day for each MB of model, with one
answer a second. The sensor has 0.25 MB of memory for a model, the gateway 4,000 MB, the cloud 80,000 MB; an answer
takes the round trip to the place (0, 5 and 80 ms) plus the compute (100, 1 and 0.05 ms for each MB of model). Every
value a learner's code gives back is shown through html.escape."""
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-edge-iot"
LANGS = ("en", "nl")

PICTURE_SECONDS = 3            # what the learner's function gets for all calls of a picture together
SECONDS_PER_DAY = 24 * 60 * 60
BYTES_PER_MB = 1_000_000
# Exercise 1: the pump's sensor, and its model's answer.
PUMP_RATE, PUMP_BYTES = 1000, 2
ANSWER_BYTES = 1               # one answer of 1 byte a second
# The picture of exercise 1: (key, measurements per second, bytes per measurement).
SENSORS = [("thermometer", 1, 2), ("pump", 1000, 2), ("microphone", 16000, 2), ("camera", 30, 100_000)]
# Exercise 2: the battery of the made-up sensor.
BATTERY_J = 20_000
J_PER_MB = 10                  # the radio, for each MB it sends
BASE_J = 20                    # measuring and staying awake, a day
MODEL_J_PER_MB = 20            # a model on the sensor, a day for each MB of model
PUMP_MODEL_MB = 0.1
# Exercise 3 and the demo: the three places, from the closest to the farthest.
PLACES = ["sensor", "gateway", "cloud"]
MEMORY_MB = [0.25, 4000, 80_000]
LINK_MS = [0, 5, 80]           # the round trip from the sensor to the place and back
MS_PER_MB = [100, 1, 0.05]     # the compute of an answer, for each MB of model
# The picture of exercise 3: (key, model in MB, the most ms an answer may take).
TASKS = [("pump", 0.1, 1000), ("voice", 1, 200), ("camera", 20, 50), ("language", 16_000, 2000), ("stop", 20, 10)]
NOWHERE = "nowhere"
# The demo.
RATE_STEPS = [1, 10, 100, 1000, 16000]
MODEL_STEPS = [0.1, 0.2, 1, 20, 500, 16000]
DEADLINE_STEPS = [10, 50, 200, 1000, 5000]
DEMO_RATE, DEMO_MODEL, DEMO_DEADLINE = 1000, 0.1, 1000


# ======== the course's answers ===============================================================================================

def raw_megabytes(samples_per_second, bytes_per_sample):
    bytes_per_second = samples_per_second * bytes_per_sample
    seconds_per_day = 24 * 60 * 60
    return bytes_per_second * seconds_per_day / 1000000


def battery_days(battery_j, mb_per_day, j_per_mb, other_j_per_day):
    radio_j = mb_per_day * j_per_mb
    return battery_j / (radio_j + other_j_per_day)


def closest_place(model_mb, deadline_ms, names, memory_mb, answer_ms):
    for k in range(len(names)):
        if model_mb <= memory_mb[k] and answer_ms[k] <= deadline_ms:
            return names[k]
    return "nowhere"


def answer_times(model_mb: float) -> list:
    """The ms of an answer at each place: the round trip plus the compute."""
    return [LINK_MS[k] + model_mb * MS_PER_MB[k] for k in range(len(PLACES))]


ANSWER_MB = raw_megabytes(1, ANSWER_BYTES)


def place_numbers(rate: float, model_mb: float, deadline_ms: float) -> dict:
    """What each place means for a pump-like sensor with `rate` measurements of 2 bytes a second and a model of
    `model_mb`: whether the model fits, the ms of an answer, the days of the sensor's battery, the MB a day that go
    over the internet, and whether the measurements leave the building; and the closest place that will do."""
    raw = raw_megabytes(rate, PUMP_BYTES)
    times = answer_times(model_mb)
    out = {"raw": raw, "places": [], "chosen": closest_place(model_mb, deadline_ms, PLACES, MEMORY_MB, times)}
    for k, name in enumerate(PLACES):
        fits = model_mb <= MEMORY_MB[k]
        if name == "sensor":
            days = battery_days(BATTERY_J, ANSWER_MB, J_PER_MB, BASE_J + MODEL_J_PER_MB * model_mb)
        else:
            days = battery_days(BATTERY_J, raw, J_PER_MB, BASE_J)
        out["places"].append({"name": name, "fits": fits, "ms": times[k], "in_time": times[k] <= deadline_ms,
                              "days": days, "internet": raw if name == "cloud" else ANSWER_MB,
                              "leaves": name == "cloud"})
    return out


def facts() -> dict:
    """The numbers the texts and the tests use."""
    out = {"raw": {key: raw_megabytes(rate, size) for key, rate, size in SENSORS}, "answer": ANSWER_MB}
    pump_raw = out["raw"]["pump"]
    out["battery"] = {"thermometer": battery_days(BATTERY_J, out["raw"]["thermometer"], J_PER_MB, BASE_J),
                      "pump_raw": battery_days(BATTERY_J, pump_raw, J_PER_MB, BASE_J),
                      "pump_model": battery_days(BATTERY_J, ANSWER_MB, J_PER_MB, BASE_J + MODEL_J_PER_MB * PUMP_MODEL_MB)}
    out["tasks"] = {key: {"ms": answer_times(mb), "place": closest_place(mb, limit, PLACES, MEMORY_MB, answer_times(mb))}
                    for key, mb, limit in TASKS}
    out["demo"] = {setting: place_numbers(*setting) for setting in
                   ((DEMO_RATE, DEMO_MODEL, DEMO_DEADLINE), (1000, 20, 1000), (1000, 20, 10), (1000, 16000, 1000),
                    (1, 0.1, 1000), (16000, 20, 50))}
    return out


# ======== drawing ===========================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _local(text_: str, lang: str) -> str:
    """1,234.5 as Dutch writes it: 1.234,5."""
    return text_.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else text_


def whole(n: float, lang: str) -> str:
    """A whole number with its thousands marked: 1,287, in Dutch 1.287."""
    return _local(f"{int(round(n)):,}", lang).replace("-", "−")


def number(x: float, lang: str, digits: int = 1) -> str:
    """A number with `digits` decimals and its thousands marked: 21.6, in Dutch 21,6."""
    return _local(f"{x:,.{digits}f}", lang).replace("-", "−")


def amount(x: float, lang: str) -> str:
    """A number as the pictures write it: whole from 100 on, one decimal from 1, two below 1, and more where two
    would round it to 0; without zeros at the end: 20, 0.1."""
    if abs(x) >= 100:
        return whole(x, lang)
    if abs(x) >= 1:
        return _trimmed(number(x, lang, 1), lang)
    digits = 2
    while digits < 6 and x != 0 and round(abs(x), digits) == 0:
        digits += 1
    return _trimmed(number(x, lang, digits), lang)


def _trimmed(text_: str, lang: str) -> str:
    """A number without zeros at the end of its decimals: 20.0 as 20, 0.10 as 0.1; 1,000 stays 1,000."""
    point = "," if _lang(lang) == "nl" else "."
    return text_.rstrip("0").rstrip(point) if point in text_ else text_


def megabytes(x: float, lang: str) -> str:
    """Megabytes as the pictures write them: as amount() does, but with one decimal from 100 to 1,000: 172.8."""
    return _trimmed(number(x, lang, 1), lang) if 100 <= abs(x) < 1000 else amount(x, lang)


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


_HALO = ";paint-order:stroke;stroke:var(--ea-page);stroke-width:3px;stroke-linejoin:round"


def _t(x: float, y: float, text_: str, size_: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", halo: bool = False) -> str:
    """A text; with a halo, a line drawn before it stops short of the letters."""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size_}px;'
            f'font-weight:{weight};fill:{fill};white-space:pre{_HALO if halo else ""}" '
            f'xml:space="preserve">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, style: str, rx: float = 1.5) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" rx="{rx}" style="{style}"/>'


def _arrow(x1: float, x2: float, y: float, stroke: str = "var(--ea-ink-2)") -> str:
    """A line from x1 to x2 with a head at x2."""
    d = 5 if x2 > x1 else -5
    head = f'<path d="M{x2:.1f},{y:.1f} L{x2 - d:.1f},{y - 3:.1f} L{x2 - d:.1f},{y + 3:.1f} Z" style="fill:{stroke}"/>'
    return _line(x1, y, x2 - d, y, stroke, 1.2) + head


_INK = "fill:var(--ea-ink)"
_INK_2 = "fill:var(--ea-ink-2)"
_OFF = "fill:var(--ea-loss)"
_BOX = "fill:none;stroke:var(--ea-ink-2);stroke-width:1"
_PICKED = "fill:none;stroke:var(--ea-ink);stroke-width:1.8"
_PICKED_OFF = "fill:none;stroke:var(--ea-loss);stroke-width:1.8"
_SOFT = "fill:var(--ea-ink-2);opacity:0.12"

IDEA_TEXT = {
    "en": {"names": {"sensor": "sensor", "gateway": "edge gateway", "cloud": "cloud"},
           "memory": "{mb} MB memory", "rows": {"cloud": "the model in the cloud", "sensor": "the model on the sensor"},
           "flow": "{mb} MB a day", "model": "model",
           "alt": "Three places from left to right: the sensor with 0.25 MB of memory, the edge gateway with 4,000 MB and the cloud with 80,000 MB. With the model in the cloud, 172.8 MB a day go from the sensor to the gateway and from the gateway to the cloud; with the model on the sensor, 0.09 MB a day."},
    "nl": {"names": {"sensor": "sensor", "gateway": "edge gateway", "cloud": "cloud"},
           "memory": "{mb} MB geheugen", "rows": {"cloud": "het model in de cloud", "sensor": "het model op de sensor"},
           "flow": "{mb} MB per dag", "model": "model",
           "alt": "Drie plekken van links naar rechts: de sensor met 0,25 MB geheugen, de edge gateway met 4.000 MB en de cloud met 80.000 MB. Met het model in de cloud gaat er 172,8 MB per dag van de sensor naar de gateway en van de gateway naar de cloud; met het model op de sensor 0,09 MB per dag."},
}

_X = [42, 165, 286]            # the middle of each place in the picture of the idea


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    parts = []
    for k, name in enumerate(PLACES):
        parts.append(_rect(_X[k] - 36, 4, 72, 26, _BOX, 3))
        parts.append(_t(_X[k], 21, w["names"][name], 9.5, 600, "var(--ea-ink)", "middle"))
        parts.append(_t(_X[k], 42, w["memory"].format(mb=amount(MEMORY_MB[k], lang)), 8.5, 400, "var(--ea-ink-3)",
                        "middle"))
    raw = raw_megabytes(PUMP_RATE, PUMP_BYTES)
    y = 64
    for row, mb, at in (("cloud", raw, 2), ("sensor", ANSWER_MB, 0)):
        parts.append(_t(6, y, w["rows"][row], 9.5, 600, "var(--ea-ink)"))
        line_y = y + 22
        for k in range(2):
            parts.append(_arrow(_X[k] + 8, _X[k + 1] - 8, line_y))
            parts.append(_t((_X[k] + _X[k + 1]) / 2, line_y - 5, w["flow"].format(mb=megabytes(mb, lang)), 8.5, 600,
                            "var(--ea-ink-2)", "middle", halo=True))
        for k in range(3):
            style = _INK if k == at else "fill:var(--ea-page);stroke:var(--ea-ink-3);stroke-width:1"
            parts.append(f'<circle cx="{_X[k]}" cy="{line_y:.1f}" r="5" style="{style}"/>')
        parts.append(_t(_X[at], line_y + 16, w["model"], 8.5, 600, "var(--ea-ink)", "middle"))
        y = line_y + 30
    return _svg(y - 6, w["alt"], parts)


# ======== the pictures of the learner's functions =============================================================================

YOURS_TEXT = {
    "en": {
        "raw": {"title": "Your megabytes a day",
                "intro": "Your `raw_megabytes` for four sensors, on a log scale: a thermometer (1 measurement a second of 2 bytes), the pump (1,000 of 2 bytes), a microphone (16,000 of 2 bytes) and a camera on a production line (30 pictures a second of 100,000 bytes). The dashed line is the pump's answer: 1 byte a second.",
                "names": {"thermometer": "thermometer", "pump": "pump", "microphone": "microphone", "camera": "camera"},
                "answer": "answer: {mb} MB", "unit": "MB a day",
                "none": "Your `raw_megabytes` gives no number for these sensors yet.",
                "right": "From 0.17 MB a day for the thermometer to 259,200 MB for the camera, 1.5 million times as much. The pump's answer, 0.09 MB a day, is 2,000 times less than its measurements.",
                "off": "For the {name}, your function gives {got}, and it should give {want}.",
                "alt": "Bars on a log scale with the megabytes a day of a thermometer, a pump's sensor, a microphone and a camera, as your function gives them, and a dashed line at the pump's answer of 0.09 MB a day."},
        "battery": {"title": "Your battery days",
                    "intro": "Your `battery_days` for the made-up sensor with 20,000 J: a thermometer that sends every measurement, the pump's sensor that sends every measurement, and the pump's sensor that runs its model and sends only the answer.",
                    "names": {"thermometer": "thermometer, everything", "pump_raw": "pump, everything",
                              "pump_model": "pump, only answers"},
                    "days": "{days} days", "unit": "days the battery lasts",
                    "none": "Your `battery_days` gives no number for these sensors yet.",
                    "right": "The pump's sensor lasts 11.4 days when it sends everything, and 874.7 days with its model. The thermometer sends everything and lasts 920.5 days: for so little data, a model saves nothing.",
                    "off": "For the {name}, your function gives {got}, and it should give {want}.",
                    "alt": "Three bars with the days the battery lasts, as your function gives them: a thermometer that sends everything, the pump's sensor that sends everything, and the pump's sensor that sends only its answers."},
        "place": {"title": "Your places",
                  "intro": "Your `closest_place` for five models: a pump check of 0.1 MB within 1,000 ms, a voice command of 1 MB within 200 ms, a camera check of 20 MB within 50 ms, a language model of 16,000 MB within 2,000 ms, and an emergency stop of 20 MB within 10 ms. Each cell gives the ms of an answer at that place; the frame is the place your function picks.",
                  "names": {"pump": "pump check", "voice": "voice command", "camera": "camera check", "language": "language model",
                            "stop": "emergency stop"},
                  "task": "{mb} MB, {ms} ms", "places": {"sensor": "sensor", "gateway": "gateway", "cloud": "cloud",
                                                        "nowhere": "nowhere"},
                  "big": "too big", "slow": "too slow", "ms": "{ms} ms",
                  "none": "Your `closest_place` gives no place for these models yet.",
                  "right": "The pump check runs on the sensor, the voice command and the camera check on the gateway, and the language model only fits in the cloud. The emergency stop is in time nowhere: it needs a smaller model, or a quicker computer next to the machine.",
                  "off": "For the {name}, your function gives {got}, and it should give {want}.",
                  "alt": "A grid with five models in rows and the sensor, the gateway, the cloud and nowhere in columns: each cell gives the ms of an answer, or that the model is too big, and a frame marks the place your function picks."},
    },
    "nl": {
        "raw": {"title": "Jouw megabytes per dag",
                "intro": "Je `raw_megabytes` voor vier sensoren, op een logschaal: een thermometer (1 meting per seconde van 2 bytes), de pomp (1.000 van 2 bytes), een microfoon (16.000 van 2 bytes) en een camera boven een productielijn (30 foto's per seconde van 100.000 bytes). De streepjeslijn is het antwoord van de pomp: 1 byte per seconde.",
                "names": {"thermometer": "thermometer", "pump": "pomp", "microphone": "microfoon", "camera": "camera"},
                "answer": "antwoord: {mb} MB", "unit": "MB per dag",
                "none": "Je `raw_megabytes` geeft nog geen getal voor deze sensoren.",
                "right": "Van 0,17 MB per dag voor de thermometer tot 259.200 MB voor de camera, 1,5 miljoen keer zoveel. Met 0,09 MB per dag is het antwoord van de pomp 2.000 keer zo klein als de metingen.",
                "off": "Voor de {name} geeft je functie {got}, en het moet {want} zijn.",
                "alt": "Balken op een logschaal met de megabytes per dag van een thermometer, de sensor van een pomp, een microfoon en een camera, volgens je functie, en een streepjeslijn bij het antwoord van de pomp van 0,09 MB per dag."},
        "battery": {"title": "Jouw batterijdagen",
                    "intro": "Je `battery_days` voor de verzonnen sensor met 20.000 J: een thermometer die elke meting verstuurt, de pompsensor die elke meting verstuurt, en de pompsensor die het model draait en alleen het antwoord verstuurt.",
                    "names": {"thermometer": "thermometer, alles", "pump_raw": "pomp, alles",
                              "pump_model": "pomp, alleen antwoorden"},
                    "days": "{days} dagen", "unit": "dagen dat de batterij meegaat",
                    "none": "Je `battery_days` geeft nog geen getal voor deze sensoren.",
                    "right": "De sensor van de pomp gaat 11,4 dagen mee als de sensor alles verstuurt, en 874,7 dagen met het model. De thermometer verstuurt alles en gaat 920,5 dagen mee: bij zo weinig data levert een model niets op.",
                    "off": "Voor de {name} geeft je functie {got}, en het moet {want} zijn.",
                    "alt": "Drie balken met de dagen dat de batterij meegaat, volgens je functie: een thermometer die alles verstuurt, de pompsensor die alles verstuurt, en de pompsensor die alleen de antwoorden verstuurt."},
        "place": {"title": "Jouw plekken",
                  "intro": "Je `closest_place` voor vijf modellen: een pompcheck van 0,1 MB binnen 1.000 ms, een spraakopdracht van 1 MB binnen 200 ms, een cameracheck van 20 MB binnen 50 ms, een language model van 16.000 MB binnen 2.000 ms, en een noodstop van 20 MB binnen 10 ms. Elk vakje geeft de ms van een antwoord op de plek; het kader is de plek die je functie kiest.",
                  "names": {"pump": "pompcheck", "voice": "spraakopdracht", "camera": "cameracheck", "language": "language model",
                            "stop": "noodstop"},
                  "task": "{mb} MB, {ms} ms", "places": {"sensor": "sensor", "gateway": "gateway", "cloud": "cloud",
                                                        "nowhere": "nergens"},
                  "big": "te groot", "slow": "te traag", "ms": "{ms} ms",
                  "none": "Je `closest_place` geeft nog geen plek voor deze modellen.",
                  "right": "De pompcheck draait op de sensor, de spraakopdracht en de cameracheck op de gateway, en het language model past alleen in de cloud. De noodstop is nergens op tijd: met een kleiner model, of een snellere computer naast de machine, lukt het wel.",
                  "off": "Voor de {name} geeft je functie {got}, en het moet {want} zijn.",
                  "alt": "Een rooster met vijf modellen in de rijen en de sensor, de gateway, de cloud en nergens in de kolommen: elk vakje geeft de ms van een antwoord, of dat het model te groot is, en een kader geeft de plek die je functie kiest."},
    },
}


_STOPPED = object()   # what _call gives for a function that stopped with an error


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


def _real(v):
    """v as a float when it is one finite number (not a bool), else None."""
    if isinstance(v, bool):
        return None
    if hasattr(v, "item") and not isinstance(v, (int, float)):
        try:
            v = v.item()
        except (ValueError, TypeError, AttributeError):
            return None
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        return None
    try:
        v = float(v)
    except (OverflowError, ValueError, TypeError):
        return None
    return v if math.isfinite(v) else None


def _code_number(v) -> str:
    """A number the way code writes it, rounded to 10 figures: 172.8, not 172.79999999999998; anything else the way
    the check writes a value."""
    r = _real(v)
    if r is None:
        text_ = check._as_value(v)
        return text_ if len(text_) <= 60 else text_[:57] + "..."
    if isinstance(v, int) and not isinstance(v, bool) and abs(v) < 10 ** 30:
        return str(v)
    if r.is_integer() and abs(r) < 1e15:
        return str(int(r)) + ".0"
    return f"{r:.10g}"


def _shown(v) -> str:
    text_ = _code_number(v)
    if len(text_) > 80:
        text_ = text_[:77] + "..."
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _close(a, b) -> bool:
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _closing(w, said) -> str:
    return _note(said, _UI if said == w["right"] else _LOSS_UI)


def _numbers(seen, calls: list):
    """The learner's numbers for `calls`, as floats, and what the function gave; None when any is not one finite
    number."""
    fn = _fn(seen)
    got = _call(lambda: [fn(*copy.deepcopy(c)) for c in calls]) if fn else _STOPPED
    if not isinstance(got, list):
        return None, got
    values = [_real(v) for v in got]
    return (None, got) if any(v is None for v in values) else (values, got)


LOG_LOW, LOG_HIGH = -2, 6      # the log scale of the picture of exercise 1: 0.01 to 1,000,000 MB


def raw_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["raw"]
    calls = [(rate, size) for _, rate, size in SENSORS]
    values, got = _numbers(seen, calls)
    if values is None:
        return _none(w)
    wants = [raw_megabytes(*c) for c in calls]
    left, right_, row = 78, 300, 22
    scale = (right_ - left) / (LOG_HIGH - LOG_LOW)

    def x_of(mb):
        if mb <= 10 ** LOG_LOW:
            return left
        return left + min(math.log10(mb) - LOG_LOW, LOG_HIGH - LOG_LOW + 0.6) * scale

    parts, said, y = [], None, 4
    for e in range(LOG_LOW, LOG_HIGH + 1, 2):
        x = left + (e - LOG_LOW) * scale
        parts.append(_line(x, y, x, y + row * len(SENSORS), "var(--ea-line)", 0.6))
    for k, (key, _, _) in enumerate(SENSORS):
        off = not _close(values[k], wants[k])
        yy = y + k * row
        parts.append(_t(6, yy + 13, w["names"][key], 9.5, 600, "var(--ea-ink)"))
        end = max(x_of(values[k]), left + 1.2)
        parts.append(_rect(left, yy + 5, end - left, 11, _OFF if off else _INK_2, 1.5))
        label = megabytes(values[k], lang) if -1e9 < values[k] < 1e9 else _code_number(got[k])
        fits = end + 4 + 5.2 * len(label) <= 326
        parts.append(_t(end + 4 if fits else 324, yy + 14, label, 9, 600,
                        "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "start" if fits else "end", halo=not fits))
        if off and said is None:
            said = w["off"].format(name=w["names"][key], got=_shown(got[k]), want=_shown(wants[k]))
    bottom = y + row * len(SENSORS) + 2
    xa = x_of(ANSWER_MB)
    parts.append(_line(xa, y, xa, bottom, "var(--ea-ink-3)", 1, "3 2"))
    parts.append(_t(xa + 3, bottom + 10, w["answer"].format(mb=megabytes(ANSWER_MB, lang)), 8.5, 600, "var(--ea-ink-3)",
                    halo=True))
    for e in range(LOG_LOW, LOG_HIGH + 1, 2):
        x = left + (e - LOG_LOW) * scale
        parts.append(_t(x, bottom + 24, _local(f"{10 ** e:,}" if e >= 0 else f"{10 ** e:.2f}", lang), 8.5, 400,
                        "var(--ea-ink-3)", "middle"))
    parts.append(_t(left, bottom + 37, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = _note(w["intro"]) + _svg(bottom + 42, w["alt"], parts) + _closing(w, said or w["right"])
    return yours.figure(w["title"], body, alt=w["title"])


def battery_calls() -> list:
    """The three sensors of the picture of exercise 2: (key, the call)."""
    f_raw = {key: raw_megabytes(rate, size) for key, rate, size in SENSORS}
    return [("thermometer", (BATTERY_J, f_raw["thermometer"], J_PER_MB, BASE_J)),
            ("pump_raw", (BATTERY_J, f_raw["pump"], J_PER_MB, BASE_J)),
            ("pump_model", (BATTERY_J, ANSWER_MB, J_PER_MB, BASE_J + MODEL_J_PER_MB * PUMP_MODEL_MB))]


def battery_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["battery"]
    named = battery_calls()
    values, got = _numbers(seen, [c for _, c in named])
    if values is None:
        return _none(w)
    wants = [battery_days(*c) for _, c in named]
    left, width, row = 120, 150, 22
    most = max(wants) * 1.15
    parts, said, y = [], None, 4
    for k, (key, _) in enumerate(named):
        off = not _close(values[k], wants[k])
        yy = y + k * row
        parts.append(_t(6, yy + 13, w["names"][key], 9, 600, "var(--ea-ink)"))
        b_w = max(min(max(values[k], 0), most) / most * width, 1.2)
        parts.append(_rect(left, yy + 5, b_w, 11, _OFF if off else _INK_2, 1.5))
        label = w["days"].format(days=number(values[k], lang, 1)) if -1e9 < values[k] < 1e9 else _code_number(got[k])
        fits = left + b_w + 4 + 5.2 * len(label) <= 326
        parts.append(_t(left + b_w + 4 if fits else 324, yy + 14, label, 9, 600,
                        "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "start" if fits else "end", halo=not fits))
        if off and said is None:
            said = w["off"].format(name=w["names"][key], got=_shown(got[k]), want=_shown(wants[k]))
    bottom = y + row * len(named) + 4
    parts.append(_line(left, y, left, bottom - 2, "var(--ea-line)", 0.8))
    parts.append(_t(left, bottom + 10, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = _note(w["intro"]) + _svg(bottom + 16, w["alt"], parts) + _closing(w, said or w["right"])
    return yours.figure(w["title"], body, alt=w["title"])


def place_calls() -> list:
    """The five models of the picture of exercise 3: (key, the call)."""
    return [(key, (mb, limit, list(PLACES), list(MEMORY_MB), answer_times(mb))) for key, mb, limit in TASKS]


def place_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["place"]
    named = place_calls()
    fn = _fn(seen)
    got = _call(lambda: [fn(*copy.deepcopy(c)) for _, c in named]) if fn else _STOPPED
    if not isinstance(got, list) or not all(isinstance(g, str) for g in got):
        return _none(w)
    wants = [closest_place(*c) for _, c in named]
    columns = PLACES + [NOWHERE]
    left, col, row = 96, 58, 32
    parts, said, y = [], None, 4
    for j, name in enumerate(columns):
        parts.append(_t(left + j * col + col / 2, y + 10, w["places"][name], 9, 600, "var(--ea-ink-2)", "middle"))
    y += 16
    for k, (key, c) in enumerate(named):
        mb, limit, _, _, times = c
        yy = y + k * row
        off = got[k] != wants[k]
        parts.append(_t(6, yy + 13, w["names"][key], 9.5, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)"))
        parts.append(_t(6, yy + 25, w["task"].format(mb=amount(mb, lang), ms=whole(limit, lang)), 8.5, 400,
                        "var(--ea-ink-3)"))
        for j, name in enumerate(columns):
            x = left + j * col
            parts.append(_rect(x + 2, yy + 2, col - 4, row - 4, "fill:none;stroke:var(--ea-line);stroke-width:0.7", 2))
            if name == NOWHERE:
                continue
            if mb > MEMORY_MB[j]:
                parts.append(_t(x + col / 2, yy + 19, w["big"], 8.5, 400, "var(--ea-ink-3)", "middle"))
            else:
                parts.append(_t(x + col / 2, yy + 15, w["ms"].format(ms=amount(times[j], lang)), 9, 600,
                                "var(--ea-ink)", "middle"))
                if times[j] > limit:
                    parts.append(_t(x + col / 2, yy + 26, w["slow"], 8, 400, "var(--ea-ink-3)", "middle"))
        if got[k] in columns:
            j = columns.index(got[k])
            parts.append(_rect(left + j * col + 1, yy + 1, col - 2, row - 2, _PICKED_OFF if off else _PICKED, 3))
        if off and said is None:
            said = w["off"].format(name=w["names"][key], got=_shown(got[k]), want=_shown(wants[k]))
    bottom = y + row * len(named)
    body = _note(w["intro"]) + _svg(bottom + 4, w["alt"], parts) + _closing(w, said or w["right"])
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: the sensor, the edge gateway and the cloud ===============================================================

DEMO_TEXT = {
    "en": {"rate": "Measurements per second", "model": "Model in MB", "deadline": "Answer within ms",
           "names": {"sensor": "sensor", "gateway": "edge gateway", "cloud": "cloud"},
           "memory": "memory {mb} MB", "fits": "fits", "big": "too big",
           "answer": "answer", "ms": "{ms} ms", "slow": "{ms} ms, too slow",
           "battery": "sensor battery", "days": "{days} days",
           "internet": "to the internet", "mb": "{mb} MB a day",
           "leave": "measurements", "stay": "stay inside", "go": "leave the building",
           "here": "runs here", "nowhere": "Nowhere: the model is too big or too slow at every place.",
           "none": "—",
           "alt": "Three columns for the sensor, the edge gateway and the cloud: whether the model fits, how long an answer takes, how many days the sensor's battery lasts, how many MB a day go to the internet, and whether the measurements leave the building; a frame marks the closest place where the model fits and answers in time."},
    "nl": {"rate": "Metingen per seconde", "model": "Model in MB", "deadline": "Antwoord binnen ms",
           "names": {"sensor": "sensor", "gateway": "edge gateway", "cloud": "cloud"},
           "memory": "geheugen {mb} MB", "fits": "past", "big": "te groot",
           "answer": "antwoord", "ms": "{ms} ms", "slow": "{ms} ms, te traag",
           "battery": "batterij sensor", "days": "{days} dagen",
           "internet": "naar internet", "mb": "{mb} MB per dag",
           "leave": "metingen", "stay": "blijven binnen", "go": "gaan het gebouw uit",
           "here": "draait hier", "nowhere": "Nergens: het model is op elke plek te groot of te traag.",
           "none": "—",
           "alt": "Drie kolommen voor de sensor, de edge gateway en de cloud: of het model past, hoe lang een antwoord duurt, hoeveel dagen de batterij van de sensor meegaat, hoeveel MB per dag naar internet gaat, en of de metingen het gebouw uit gaan; een kader geeft de dichtstbijzijnde plek waar het model past en op tijd antwoordt."},
}


def demo_picture(rate: float, model_mb: float, deadline_ms: float, lang: str) -> str:
    """The demo: what each place means for a sensor with `rate` measurements a second and a model of `model_mb`
    that must answer within `deadline_ms`."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    n = place_numbers(rate, model_mb, deadline_ms)
    col, parts = 104, []
    top_ = 4
    for k, p in enumerate(n["places"]):
        x = 6 + k * (col + 3)
        mid = x + col / 2
        picked = n["chosen"] == p["name"]
        parts.append(_rect(x, top_, col, 30, _SOFT if picked else "fill:none", 3))
        parts.append(_t(mid, top_ + 13, w["names"][p["name"]], 9.5, 600, "var(--ea-ink)", "middle"))
        if picked:
            parts.append(_t(mid, top_ + 25, w["here"], 8.5, 600, "var(--ea-ink-2)", "middle"))
        rows = [(w["memory"].format(mb=amount(MEMORY_MB[k], lang)), w["fits" if p["fits"] else "big"], True)]
        if p["fits"]:
            ms = amount(p["ms"], lang)
            rows.append((w["answer"], w["ms" if p["in_time"] else "slow"].format(ms=ms), p["in_time"]))
        else:
            rows.append((w["answer"], w["none"], True))
        if p["fits"]:
            rows.append((w["battery"], w["days"].format(days=amount(p["days"], lang)), True))
            rows.append((w["internet"], w["mb"].format(mb=megabytes(p["internet"], lang)), True))
            rows.append((w["leave"], w["go" if p["leaves"] else "stay"], True))
        else:   # the model cannot run here: nothing to say about what it would cost
            rows += [(w["battery"], w["none"], True), (w["internet"], w["none"], True), (w["leave"], w["none"], True)]
        y = top_ + 46
        for label, value, plain in rows:
            parts.append(_t(x + 4, y, label, 8, 400, "var(--ea-ink-3)"))
            parts.append(_t(x + 4, y + 12, value, 8.5, 600, "var(--ea-ink)" if plain else "var(--ea-ink-2)"))
            y += 28
        if picked:
            parts.append(_rect(x, top_, col, y - top_ - 6, _PICKED, 3))
    end = top_ + 46 + 28 * 5 - 4
    if n["chosen"] == NOWHERE:
        parts.append(_t(6, end + 10, w["nowhere"], 9, 600, "var(--ea-ink)"))
        end += 16
    return _svg(end + 2, w["alt"], parts)


# ======== the exercises =======================================================================================================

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


def _same(a, b) -> bool:
    """The same number within one part in a billion, or the same text."""
    ra, rb = _real(a), _real(b)
    if ra is None or rb is None:
        return check.same_value(a, b)
    return math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-12)


def _raw(line: str) -> str:
    return ("def raw_megabytes(samples_per_second, bytes_per_sample):\n"
            "    bytes_per_second = samples_per_second * bytes_per_sample\n"
            "    seconds_per_day = 24 * 60 * 60\n"
            f"    return {line}\n")


_R_START = _raw("...")
_R = _raw("bytes_per_second * seconds_per_day / 1000000")
_R_SECOND = _raw("bytes_per_second / 1000000")
_R_HOUR = _raw("bytes_per_second * 60 * 60 / 1000000")
_R_BYTES = _raw("bytes_per_second * seconds_per_day")
_R_MIB = _raw("bytes_per_second * seconds_per_day / 1024 / 1024")
_R_SAMPLES = _raw("samples_per_second * seconds_per_day / 1000000")


def _battery(line: str) -> str:
    return ("def battery_days(battery_j, mb_per_day, j_per_mb, other_j_per_day):\n"
            "    radio_j = mb_per_day * j_per_mb\n"
            f"    return {line}\n")


_B_START = _battery("...")
_B = _battery("battery_j / (radio_j + other_j_per_day)")
_B_RADIO = _battery("battery_j / radio_j")
_B_ORDER = _battery("battery_j / radio_j + other_j_per_day")
_B_UPSIDE = _battery("(radio_j + other_j_per_day) / battery_j")
_B_LEFT = _battery("battery_j - radio_j - other_j_per_day")


def _place(test: str) -> str:
    return ("def closest_place(model_mb, deadline_ms, names, memory_mb, answer_ms):\n"
            "    for k in range(len(names)):\n"
            f"        if {test}:\n"
            "            return names[k]\n"
            '    return "nowhere"\n')


_P_START = _place("...")
_P = _place("model_mb <= memory_mb[k] and answer_ms[k] <= deadline_ms")
_P_FITS = _place("model_mb <= memory_mb[k]")
_P_TIME = _place("answer_ms[k] <= deadline_ms")
_P_OR = _place("model_mb <= memory_mb[k] or answer_ms[k] <= deadline_ms")
_P_STRICT = _place("model_mb < memory_mb[k] and answer_ms[k] < deadline_ms")
_P_BIGGER = _place("model_mb >= memory_mb[k] and answer_ms[k] <= deadline_ms")

_CHECK_PLACE = (40, 5000, list(PLACES), list(MEMORY_MB), [4000, 45, 82])
_PLACE_SETS = [
    (0.1, 1000, list(PLACES), list(MEMORY_MB), [10, 5.1, 80.005]),
    (20, 50, list(PLACES), list(MEMORY_MB), [2000, 25, 81]),
    (16000, 2000, list(PLACES), list(MEMORY_MB), [1600000, 16005, 880]),
    (20, 10, list(PLACES), list(MEMORY_MB), [2000, 25, 81]),
    (0.25, 25, list(PLACES), list(MEMORY_MB), [25, 5.25, 80.0125]),
    (4000, 4005, list(PLACES), list(MEMORY_MB), [400000, 4005, 280]),
    (500, 100, list(PLACES), list(MEMORY_MB), [50000, 505, 105]),
    (0.1, 8, list(PLACES), list(MEMORY_MB), [10, 5.1, 80.005]),
    (1, 50, ["phone", "laptop"], [8, 16000], [30, 60]),
    (12, 50, ["phone", "laptop"], [8, 16000], [30, 60]),
]

EXERCISES = {
    "raw": FunctionBox(
        name="raw",
        function="raw_megabytes",
        start=_R_START,
        solution=_R,
        show=_shown,
        compare=_same,
        visible=[(PUMP_RATE, PUMP_BYTES)],
        hidden=[(1, 2), (16000, 2), (30, 100000), (1000, 4), (0, 2), (1000, 1), (2.5, 2)],
        first=[_DOTS],
        picture=raw_picture,
        mistakes=[
            Mistake("second", wrong=_R_SECOND,
                    en="`{call}` gives {got}, and it should give {want}: that is the MB of one second. How many seconds does a day have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de MB van één seconde. Hoeveel seconden heeft een dag?"),
            Mistake("hour", wrong=_R_HOUR,
                    en="`{call}` gives {got}, and it should give {want}: that is the MB of one hour. How many hours does a day have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de MB van één uur. Hoeveel uur heeft een dag?"),
            Mistake("bytes", wrong=_R_BYTES,
                    en="`{call}` gives {got}, and it should give {want}: that is the number of bytes. How many bytes go into a MB?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is het aantal bytes. Hoeveel bytes gaan er in een MB?"),
            Mistake("mib", wrong=_R_MIB,
                    en="`{call}` gives {got}, and it should give {want}: that counts a MB as 1,048,576 bytes. How many bytes does this lesson count in a MB?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je een MB als 1.048.576 bytes. Hoeveel bytes telt deze les in een MB?"),
            Mistake("samples", wrong=_R_SAMPLES,
                    en="`{call}` gives {got}, and it should give {want}: that counts one byte for each measurement. How many bytes does a measurement take?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je één byte per meting. Hoeveel bytes neemt een meting in?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the MB the sensor makes in a day: the bytes of a second, times the seconds of a day, in MB.",
                      "nl": "Vervang de `...` door de MB die de sensor op een dag maakt: de bytes van een seconde, keer de seconden van een dag, in MB."},
            "arguments": {"en": "The check calls `{call}`, with two numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(samples_per_second, bytes_per_sample)`?",
                          "nl": "De check roept `{call}` aan, met twee getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(samples_per_second, bytes_per_sample)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you multiply the bytes of a second by the seconds of a day, and turn the bytes into MB?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldig je de bytes van een seconde met de seconden van een dag, en maak je van de bytes MB?"},
            "almost": {"en": "Right for the pump. But `{call}` gives {got}, and it should give {want}. Does your function use its arguments, and give no fixed number?",
                       "nl": "Goed voor de pomp. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de argumenten, en geeft de functie geen vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its last line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. The pump's sensor makes 172.8 MB a day, 2,000 times as much as its answer of 1 byte a second. In the picture: which sensor makes the most?",
                        "nl": "Goed in alle {n} gevallen. De sensor van de pomp maakt 172,8 MB per dag, 2.000 keer zoveel als het antwoord van 1 byte per seconde. In het plaatje: welke sensor maakt het meest?"},
        },
    ),
    "battery": FunctionBox(
        name="battery",
        function="battery_days",
        start=_B_START,
        solution=_B,
        show=_shown,
        compare=_same,
        visible=[(BATTERY_J, 172.8, J_PER_MB, BASE_J)],
        hidden=[(20000, 0.0864, 10, 22), (20000, 0.1728, 10, 20), (1000, 1, 5, 5), (20000, 2764.8, 10, 20),
                (500, 0.1728, 10, 0), (3600, 10, 2, 10)],
        first=[_DOTS],
        picture=battery_picture,
        mistakes=[
            Mistake("radio", wrong=_B_RADIO,
                    en="`{call}` gives {got}, and it should give {want}: that leaves out the joules of everything else. What else does the sensor spend in a day?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo laat je de joules van al het andere weg. Wat gebruikt de sensor nog meer op een dag?"),
            Mistake("order", wrong=_B_ORDER,
                    en="`{call}` gives {got}, and it should give {want}: Python divides before it adds, so that adds `other_j_per_day` to the days. Where do the parentheses go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: Python deelt eerst en telt pas daarna op, dus tel je `other_j_per_day` bij de dagen op. Waar komen de haakjes?"),
            Mistake("upside", wrong=_B_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: that divides the joules of a day by the battery, the share of the battery one day takes. How many days does the whole battery last?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo deel je de joules van een dag door de batterij, het deel van de batterij dat één dag kost. Hoeveel dagen gaat de hele batterij mee?"),
            Mistake("left", wrong=_B_LEFT,
                    en="`{call}` gives {got}, and it should give {want}: that is the joules left after one day. How many days does the whole battery last?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de joules die na één dag over blijven. Hoeveel dagen gaat de hele batterij mee?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the days the battery lasts: the joules in the battery, divided by the joules of a day.",
                      "nl": "Vervang de `...` door de dagen dat de batterij meegaat: de joules in de batterij, gedeeld door de joules van een dag."},
            "arguments": {"en": "The check calls `{call}`, with four numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(battery_j, mb_per_day, j_per_mb, other_j_per_day)`?",
                          "nl": "De check roept `{call}` aan, met vier getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(battery_j, mb_per_day, j_per_mb, other_j_per_day)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you divide the battery by all the joules of a day, the radio's and the rest?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deel je de batterij door alle joules van een dag, van de radio en van de rest?"},
            "almost": {"en": "Right for the pump. But `{call}` gives {got}, and it should give {want}. Does your function use its arguments, and give no fixed number?",
                       "nl": "Goed voor de pomp. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de argumenten, en geeft de functie geen vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its last line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. Sending everything costs the radio 1,728 J a day, and the battery lasts 11.4 days. In the picture: how long does it last when the sensor sends only its answers?",
                        "nl": "Goed in alle {n} gevallen. Alles versturen kost de radio 1.728 J per dag, en de batterij gaat 11,4 dagen mee. In het plaatje: hoe lang gaat de batterij mee als de sensor alleen de antwoorden verstuurt?"},
        },
    ),
    "place": FunctionBox(
        name="place",
        function="closest_place",
        start=_P_START,
        solution=_P,
        show=_shown,
        compare=_same,
        visible=[_CHECK_PLACE],
        hidden=_PLACE_SETS,
        first=[_DOTS],
        picture=place_picture,
        mistakes=[
            Mistake("fits", wrong=_P_FITS,
                    en="`{call}` gives {got}, and it should give {want}: that looks only at the memory. Does the answer of that place come in time?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo kijk je alleen naar het geheugen. Komt het antwoord van deze plek op tijd?"),
            Mistake("time", wrong=_P_TIME,
                    en="`{call}` gives {got}, and it should give {want}: that looks only at the time of the answer. Does the model fit in the memory of that place?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo kijk je alleen naar de tijd van het antwoord. Past het model in het geheugen van deze plek?"),
            Mistake("or", wrong=_P_OR,
                    en="`{call}` gives {got}, and it should give {want}: that takes a place where only one of the two holds. Should both hold?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo neem je een plek waar één van de twee klopt. Moeten beide kloppen?"),
            Mistake("strict", wrong=_P_STRICT,
                    en="`{call}` gives {got}, and it should give {want}: that leaves out a model exactly as big as the memory, and an answer exactly on time. Do those count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo valt een model af dat precies zo groot is als het geheugen, en een antwoord dat precies op tijd komt. Telt zo'n model mee, en zo'n antwoord?"),
            Mistake("bigger", wrong=_P_BIGGER,
                    en="`{call}` gives {got}, and it should give {want}: that takes a place where the model is at least as big as the memory. Which way round does the test of the memory go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo neem je een plek waar het model minstens zo groot is als het geheugen. Welke kant op gaat de test van het geheugen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test of place `k`: the model fits in its memory, and its answer comes in time.",
                      "nl": "Vervang de `...` door de test van plek `k`: het model past in het geheugen, en het antwoord komt op tijd."},
            "arguments": {"en": "The check calls `{call}`, with two numbers and three lists, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(model_mb, deadline_ms, names, memory_mb, answer_ms)`?",
                          "nl": "De check roept `{call}` aan, met twee getallen en drie lijsten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(model_mb, deadline_ms, names, memory_mb, answer_ms)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your test hold only where the model fits and the answer comes in time?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je test alleen waar het model past en het antwoord op tijd komt?"},
            "almost": {"en": "Right for the model of 40 MB. But `{call}` gives {got}, and it should give {want}. Does your function use its arguments, and does its test hold only where the model fits and the answer comes in time?",
                       "nl": "Goed voor het model van 40 MB. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de argumenten, en klopt de test alleen waar het model past en het antwoord op tijd komt?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return \"nowhere\"`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return \"nowhere\"`?"},
            "correct": {"en": "Right in all {n} cases. The model of 40 MB is too big for the sensor, and the gateway answers in 45 ms. In the picture: which model fits nowhere in time?",
                        "nl": "Goed in alle {n} gevallen. Het model van 40 MB is te groot voor de sensor, en de gateway antwoordt in 45 ms. In het plaatje: welk model is nergens op tijd?"},
        },
    ),
}

# The lesson is done when these are correct. "where" is the choice question at the end.
REQUIRED = ["raw", "battery", "place", "where"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("raw", _R_START, "empty", None),
    ("raw", "", "empty", None),
    ("raw", _R, "correct", None),
    ("raw", _raw("seconds_per_day * bytes_per_second / 1000000"), "correct", None),
    ("raw", _raw("samples_per_second * bytes_per_sample * 86400 / 1000000"), "correct", None),
    ("raw", _R_SECOND, "wrong", "second"),
    ("raw", _R_HOUR, "wrong", "hour"),
    ("raw", _R_BYTES, "wrong", "bytes"),
    ("raw", _R_MIB, "wrong", "mib"),
    ("raw", _R_SAMPLES, "wrong", "samples"),
    ("raw", "def raw_megabytes(samples_per_second, bytes_per_sample):\n    return 172.8\n", "almost", None),
    ("raw", _raw("bytes_per_second * seconds_per_days / 1000000"), "error", None),
    ("raw", _raw("bytes_per_second * seconds_per_day / 100000"), "wrong", None),
    ("raw", _R.replace("(samples_per_second, bytes_per_sample)", "(samples_per_second)"), "error", "arguments"),
    ("raw", _R.replace("    return bytes_per_second", "    total = bytes_per_second"), "wrong", "no-return"),
    ("raw", _R.replace("    return bytes_per_second * seconds_per_day / 1000000\n",
                       "    print(bytes_per_second * seconds_per_day / 1000000)\n"), "wrong", "prints"),
    ("raw", _R.replace("    return bytes_per_second", "    extra = ...\n    return bytes_per_second"), "wrong", "dots-left"),
    ("raw", "x = 1\n", "wrong", "no-function"),
    ("battery", _B_START, "empty", None),
    ("battery", "", "empty", None),
    ("battery", _B, "correct", None),
    ("battery", _battery("battery_j / (other_j_per_day + radio_j)"), "correct", None),
    ("battery", _battery("battery_j / (mb_per_day * j_per_mb + other_j_per_day)"), "correct", None),
    ("battery", _B_RADIO, "wrong", "radio"),
    ("battery", _B_ORDER, "wrong", "order"),
    ("battery", _B_UPSIDE, "wrong", "upside"),
    ("battery", _B_LEFT, "wrong", "left"),
    ("battery", "def battery_days(battery_j, mb_per_day, j_per_mb, other_j_per_day):\n    return "
                + repr(battery_days(BATTERY_J, 172.8, J_PER_MB, BASE_J)) + "\n", "almost", None),
    ("battery", _battery("battery_j / (radio + other_j_per_day)"), "error", None),
    ("battery", _battery("battery_j / (radio_j + other_j_per_day) / 24"), "wrong", None),
    ("battery", _B.replace("(battery_j, mb_per_day, j_per_mb, other_j_per_day)", "(battery_j, mb_per_day, j_per_mb)"),
     "error", "arguments"),
    ("battery", _B.replace("    return battery_j", "    days = battery_j"), "wrong", "no-return"),
    ("battery", _B.replace("    return battery_j / (radio_j + other_j_per_day)\n",
                           "    print(battery_j / (radio_j + other_j_per_day))\n"), "wrong", "prints"),
    ("battery", _B.replace("    return battery_j", "    extra = ...\n    return battery_j"), "wrong", "dots-left"),
    ("battery", "x = 1\n", "wrong", "no-function"),
    ("place", _P_START, "empty", None),
    ("place", "", "empty", None),
    ("place", _P, "correct", None),
    ("place", _place("answer_ms[k] <= deadline_ms and model_mb <= memory_mb[k]"), "correct", None),
    ("place", _place("memory_mb[k] >= model_mb and deadline_ms >= answer_ms[k]"), "correct", None),
    ("place", _P_FITS, "wrong", "fits"),
    ("place", _P_TIME, "wrong", "time"),
    ("place", _P_OR, "wrong", "or"),
    ("place", _P_STRICT, "wrong", "strict"),
    ("place", _P_BIGGER, "wrong", "bigger"),
    ("place", "def closest_place(model_mb, deadline_ms, names, memory_mb, answer_ms):\n    return 'gateway'\n",
     "almost", None),
    ("place", _place("model_mb <= memory[k] and answer_ms[k] <= deadline_ms"), "error", None),
    ("place", _place("model_mb <= memory_mb[k] and answer_ms[k] <= 2 * deadline_ms"), "almost", None),
    ("place", _place("model_mb <= memory_mb[k] and answer_ms[k] <= deadline_ms / 1000"), "wrong", None),
    ("place", _P.replace("(model_mb, deadline_ms, names, memory_mb, answer_ms)", "(model_mb, deadline_ms, names)"),
     "error", "arguments"),
    ("place", _P.replace("            return names[k]\n", "            found = names[k]\n").replace(
        '    return "nowhere"\n', ""), "wrong", "no-return"),
    ("place", _P.replace("            return names[k]\n", "            print(names[k])\n").replace(
        '    return "nowhere"\n', '    print("nowhere")\n'), "wrong", "prints"),
    ("place", _P.replace('    return "nowhere"\n', '    extra = ...\n    return "nowhere"\n'), "wrong", "dots-left"),
    ("place", "x = 1\n", "wrong", "no-function"),
]
