# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-transhumanism: transhumanism (Huxley 1957, More 1990, the Transhumanist Declaration of
1998) and its critic Fukuyama (2004); singularitarians (Yudkowsky 2000, Kurzweil 2005); the cyborg of Clynes and Kline
(1960) and of Haraway (1985), and posthumanism; and mind uploading as whole brain emulation (Sandberg and Bostrom
2008), which assumes multiple realizability, the premise of functionalism. The learner writes scale, which scales a
count from a sample of brain up to a whole brain, and shares, which lists the share of a brain that is still
biological after each day of a gradual replacement. The pictures show the learner's whole human brain beside the brains
and pieces of brain mapped so far, in synapses and in data, and the learner's days of replacement as a row of bars. And
a choice: an emulation copies the inner workings of a brain, a simulation only the outward results.

Sources, read on 30 November 2026. J. Huxley, "Transhumanism", in "New Bottles for New Wine", Chatto & Windus, 1957,
p. 17: "I believe in transhumanism". M. More, "Transhumanism: Toward a Futurist Philosophy", Extropy 6, 1990:
transhumanism as "a class of philosophies" with a posthuman condition as their aim. Humanity+, the Transhumanist
Declaration, written in 1998: "Humanity stands to be profoundly affected by science and technology in the future.";
"We believe that humanity's potential is still mostly unrealized." N. Bostrom, "A History of Transhumanist Thought",
Journal of Evolution and Technology 14 (1), 2005: "The World Transhumanist Association was founded in early 1998 by
Nick Bostrom and David Pearce"; uploading as "the transfer of a human mind to a computer". F. Fukuyama,
"Transhumanism", Foreign Policy, September/October 2004, an answer to the question "What idea, if embraced, would pose
the greatest threat to the welfare of humanity?" (as N. Bostrom, "Transhumanism: The World's Most Dangerous Idea?",
2004, reports): "For the last several decades, a strange liberation movement has grown within the developed world.";
"The seeming reasonableness of the project, particularly when considered in small increments, is part of its danger."
E. S. Yudkowsky, "The Singularitarian Principles", 2000: "A Singularitarian is someone who believes that
technologically creating a greater-than-human intelligence is desirable, and who works to that end." R. Kurzweil, "The
Singularity Is Near", Viking, 2005: chapter 7, "Ich bin ein Singularitarian", p. 369. M. E. Clynes and N. S. Kline,
"Cyborgs and Space", Astronautics, September 1960, p. 27: "For the exogenously extended organizational complex
functioning as an integrated homeostatic system unconsciously, we propose the term 'Cyborg.'"; a system "in which such
robot-like problems are taken care of automatically". NIDCD: "As of December 2019, approximately 736,900 registered
devices have been implanted worldwide." D. Haraway, "A Cyborg Manifesto", Socialist Review 80, 1985: "A cyborg is a
cybernetic organism, a hybrid of machine and organism, a creature of social reality as well as a creature of
fiction."; "The second leaky distinction is between animal-human (organism) and machine." N. K. Hayles, "How We Became
Posthuman", University of Chicago Press, 1999, read through others: a critique of the view that puts informational
pattern above its material body. A. Sandberg and N. Bostrom, "Whole Brain Emulation: A Roadmap", Technical Report
2008-3, Future of Humanity Institute, Oxford University: "The basic idea is to take a particular brain, scan its
structure in detail, and construct a software model of it that is so faithful to the original that, when run on
appropriate hardware, it will behave in essentially the same way as the original brain."; "While a simulation mimics
the outward results, an emulation mimics the internal causal dynamics (at some suitable level of description)."; eleven
levels of emulation in Table 2, with an informal poll at the workshop on levels 4-6; "Success criterion 6b emulation
assumes multiple realizability.", criterion 6b being "The emulation is truly conscious in the same way as a normal human
being."; in Table 4, synaptic adaptation and currently unknown neurotransmitters and neuromodulators "Very likely"
needed. F. A. C. Azevedo and others, J. Comp. Neurol. 513 (2009) 532-541: "86.1 ± 8.1 billion" neurons. B. Pakkenberg
and others, Exp. Gerontol. 38 (2003) 95-99, through BioNumbers: about 0.15 x 10^15 synapses in the neocortex. AI
Impacts, "Scale of the human brain", 2015: "1.8-3.2 x 10^14" synapses in a whole brain, an estimate. D. A. Drachman,
Neurology 64 (2005), through BioNumbers: "the liter and a half of human brain". A. Shapson-Coe and others, Science 384,
10 May 2024 (H01): "a cubic millimeter of human temporal cortex"; "It contains ~57,000 cells, ~230 millimeters of blood
vessels, ~150 million synapses, and comprises 1.4 petabytes." MICrONS Consortium, Nature 640, 9 April 2025: "more than
200,000 cells and 0.5 billion synapses", "2 Pb of raw data"; NIH: "about the size of a grain of sand". FlyWire
Consortium, Nature 634, 3 October 2024: "139,255 neurons" and 5 x 10^7 synapses. J. G. White and others, Phil. Trans.
R. Soc. B 314, 1986: the 302 neurons of C. elegans. M. Skuhersky, Asterisk 9, March 2025: "nematode simulation remains
an open problem", after more than 25 years of attempts. Wellcome, "Scaling up connectomics", 2023: "A whole mouse
connectome should be a goal on a 10-15 year timeline". C. Zanichelli and others, "State of Brain Emulation Report
2025", arXiv 2510.15745: a mouse brain "would require approximately 1 exabyte of storage", a human brain "2-2.8
zettabytes". D. J. Chalmers, "Mind Uploading: A Philosophical Analysis", in "Intelligence Unbound", Wiley-Blackwell,
2014: "will an uploaded version of me be conscious?"; "Will it be me?"; "My own view is that functionalist theories are
closer to the truth here."; "I am confident that the safest form of uploading is gradual uploading". The brain of 1.5
million cubic millimeters, the story of 2 billion neurons replaced a day, and the short names of the levels are the
course's own. Every value a learner's code gives back is shown through html.escape."""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-transhumanism"
LANGS = ("en", "nl")

BRAIN = 1500000                 # a human brain of about 1.5 liters, in cubic millimeters
H01 = {"synapses": 150000000, "terabytes": 1400}   # the cubic millimeter of human cortex H01 (2024): 1.4 petabytes
ESTIMATE = {"synapses": (1.8e14, 3.2e14),          # synapses in a whole human brain, AI Impacts (2015)
            "terabytes": (2e9, 2.8e9)}             # terabytes for a whole human brain: 2 to 2.8 zettabytes (2025)
MAPPED = {                      # what has been mapped so far, and an estimate for a whole mouse brain
    "synapses": [("fly", 5e7), ("human", 1.5e8), ("mouse", 5e8)],
    "terabytes": [("human", 1400), ("mouse", 2000), ("mouse_brain", 1e6)],
}
NEURONS = 86                    # billions of neurons in a human brain (Azevedo and others, 2009)
PER_DAY = 2                     # billions of neurons replaced a day in the course's story
LEVELS = 11                     # the levels of emulation of the roadmap (Sandberg and Bostrom, 2008)
POLL = (4, 6)                   # the levels the poll at its workshop agreed on


def scale(count, sample, brain):
    per_mm3 = count / sample
    return per_mm3 * brain


def shares(neurons, per_day):
    left = neurons
    result = []
    while left > 0:
        left = left - per_day
        result.append(left / neurons)
    return result


def numbers() -> dict:
    return {"synapses": scale(H01["synapses"], 1, BRAIN), "terabytes": scale(H01["terabytes"], 1, BRAIN),
            "days": len(shares(NEURONS, PER_DAY)), "half": [s < 0.5 for s in shares(NEURONS, PER_DAY)].index(True) + 1}
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:450px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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


def _num(x, lang: str, digits: int = 1) -> str:
    """A number as the lesson writes it: 0.5, in Dutch 0,5; a whole number without decimals; 1,000 or 1.000."""
    if not math.isfinite(x) or abs(x) >= 1e9:
        return f"{x:.3g}"
    if float(x).is_integer():
        text_ = f"{int(x):,}"
        return text_.replace(",", ".") if lang == "nl" else text_
    text_ = f"{x:.{digits}f}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _g(x: float, lang: str) -> str:
    """Three digits at most: 225, 1.5, 50; in Dutch 1,5."""
    text_ = f"{x:.3g}"
    return text_.replace(".", ",") if lang == "nl" else text_


_WORDS = {"en": [(1e15, "quadrillion"), (1e12, "trillion"), (1e9, "billion"), (1e6, "million")],
          "nl": [(1e15, "biljard"), (1e12, "biljoen"), (1e9, "miljard"), (1e6, "miljoen")]}


def _count(x: float, lang: str) -> str:
    """A count in words: 150 million, 225 trillion; in Dutch 150 miljoen, 225 biljoen."""
    if not math.isfinite(x) or abs(x) >= 1e18:
        return _g(x, lang)
    for value, word in _WORDS[_lang(lang)]:
        if abs(x) >= value:
            return f"{_g(x / value, lang)} {word}"
    return _num(x, lang)


_UNITS = [(1e24, "YB"), (1e21, "ZB"), (1e18, "EB"), (1e15, "PB"), (1e12, "TB"), (1e9, "GB"), (1e6, "MB"), (1e3, "kB")]


def _size(terabytes: float, lang: str) -> str:
    """Terabytes in the largest unit that fits: 1,400 terabytes is 1.4 PB, 2.1 billion terabytes 2.1 ZB."""
    if not math.isfinite(terabytes):
        return f"{_g(terabytes, lang)} TB"
    size = terabytes * 1e12
    if abs(size) >= 1e27:
        return f"{_g(size, lang)} bytes"
    for value, unit in _UNITS:
        if abs(size) >= value:
            return f"{_g(size / value, lang)} {unit}"
    return f"{_g(size, lang)} bytes"


def _short(text_: str, n: int) -> str:
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


# the idea picture: the eleven levels of emulation of the roadmap, with the levels of the poll marked
IDEA_TEXT = {
    "en": {
        "levels": ["computational modules", "brain regions and their links", "groups of neurons",
                   "neurons that send spikes", "electrical detail of each neuron", "chemistry in each cell",
                   "proteins", "states of protein complexes", "where the complexes are",
                   "single molecules, one by one", "quantum effects"],
        "coarse": "coarse: the brain in big blocks",
        "fine": "fine: down to molecules",
        "poll": "poll: likely level",
        "legend": "Each level down adds detail, and needs far more data.",
        "alt": "The eleven levels of detail of a brain emulation in the roadmap of Sandberg and Bostrom (2008), from coarse to fine: 1 computational modules, 2 brain regions and their links, 3 groups of neurons, 4 neurons that send spikes, 5 electrical detail of each neuron, 6 chemistry in each cell, 7 proteins, 8 states of protein complexes, 9 where the complexes are, 10 single molecules, 11 quantum effects. Levels 4 to 6 are marked: an informal poll at the workshop behind the roadmap agreed on them as the level an emulation likely needs.",
    },
    "nl": {
        "levels": ["rekenmodules", "hersengebieden en verbindingen", "groepen neuronen",
                   "neuronen die spikes sturen", "elektrische details van elk neuron", "chemie in elke cel",
                   "eiwitten", "vorm van eiwitcomplexen", "plaats van de eiwitcomplexen",
                   "losse moleculen, één voor één", "kwantumeffecten"],
        "coarse": "grof: de hersenen in grote blokken",
        "fine": "fijn: tot op moleculen",
        "poll": "peiling: waarschijnlijk",
        "legend": "Elk niveau lager voegt details toe, en vraagt veel meer data.",
        "alt": "De elf niveaus van detail van een emulatie van de hersenen in de roadmap van Sandberg en Bostrom (2008), van grof naar fijn: 1 rekenmodules, 2 hersengebieden en verbindingen, 3 groepen neuronen, 4 neuronen die spikes sturen, 5 elektrische details van elk neuron, 6 chemie in elke cel, 7 eiwitten, 8 vorm van eiwitcomplexen, 9 plaats van de eiwitcomplexen, 10 losse moleculen, 11 kwantumeffecten. Niveau 4 tot 6 is gemarkeerd: op de bijeenkomst achter de roadmap kwam een informele peiling uit op deze niveaus als het niveau dat een emulatie waarschijnlijk nodig heeft.",
    },
}

_LY0, _LPITCH = 32.0, 15.0   # the first level, and the room for each level


def idea_picture(lang: str) -> str:
    """The eleven levels from coarse to fine, one per row, with the rows of the poll on a shaded band."""
    w = IDEA_TEXT[_lang(lang)]
    lo, hi = POLL
    top = _LY0 + (lo - 1) * _LPITCH - 10
    parts = [_t(8, 14, w["coarse"], 8.5, 600, "var(--ea-ink-2)"),
             _rect(4, top, 322, (hi - lo + 1) * _LPITCH, "var(--ea-inset)", "var(--ea-ink-3)", rx=3)]
    for k, name in enumerate(w["levels"], start=1):
        y = _LY0 + (k - 1) * _LPITCH
        inside = lo <= k <= hi
        parts += [_t(22, y, str(k), 8, 600 if inside else 400, "var(--ea-ink-2)", "end"),
                  _t(30, y, name, 8.5, 600 if inside else 400, "var(--ea-ink)")]
    parts.append(_t(320, _LY0 + (lo - 1 + (hi - lo) / 2) * _LPITCH, w["poll"], 8, 600, "var(--ea-ink)", "end"))
    bottom = _LY0 + (LEVELS - 1) * _LPITCH
    parts += [_t(8, bottom + 18, w["fine"], 8.5, 600, "var(--ea-ink-2)"),
              _t(8, bottom + 34, w["legend"], 8, 400, "var(--ea-ink-2)")]
    return _svg(bottom + 42, w["alt"], parts)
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
        "scale": {
            "title": "Your scale() for a whole human brain",
            "intro": "Your `scale` takes the cubic millimeter H01 up to a brain of 1.5 million cubic millimeters, for its synapses and for its data. The gray bars are what has been mapped so far; the dashed box on your row is the range of other estimates. The scale is logarithmic: from one line to the next is a factor of 1,000.",
            "none": "Your `scale` does not give back a number yet. The picture appears when it does.",
            "right": "Right: about 225 trillion synapses and 2.1 zettabytes, both inside the estimates. The largest piece of human brain mapped so far is about 1.5 million times smaller.",
            "off": "A purple bar differs from the course. Does your `scale` take the count of one cubic millimeter, `per_mm3`, for every cubic millimeter of the brain?",
        },
        "shares": {
            "title": "Your shares() for 86 billion neurons",
            "intro": "The course's story: 86 billion neurons, of which 2 billion a day are replaced by chips that do the same job. Each bar is one day: the filled part is the share your `shares` gives, the part still biological; the empty part above it is chips.",
            "none": "Your `shares` does not give back a list of numbers yet. The picture appears when it does.",
            "right": "Right: after 43 days, no neuron of the original brain is left, and no single day made a big change. Was there a day on which the brain stopped being the same brain? Chalmers thinks this gradual way is the safest form of uploading.",
            "off": "A purple bar differs from the course. Does each day add to `result` the share of all `neurons` that is still `left`?",
        },
        "head_synapses": "synapses",
        "head_terabytes": "data",
        "rows": {"fly": "a whole fruit fly brain (FlyWire, 2024)", "human": "1 mm³ of human cortex (H01, 2024)",
                 "mouse": "1 mm³ of mouse cortex (MICrONS, 2025)",
                 "mouse_brain": "a whole mouse brain (estimate, 2025)"},
        "yours": "your scale(): a whole human brain",
        "head_share": "share still biological",
        "day": "day {n}",
        "bio": "biological",
        "chips": "chips",
        "alt_scale": "Your scale gives {synapses} synapses and {data} of data for a whole human brain, beside what has been mapped so far: {rows}.",
        "alt_shares": "The share of the brain still biological that your shares gives for {n} days: {first} after day 1, {last} after day {n}.",
    },
    "nl": {
        "scale": {
            "title": "Jouw scale() voor hele menselijke hersenen",
            "intro": "Je `scale` schaalt de kubieke millimeter H01 op naar hersenen van 1,5 miljoen kubieke millimeter, voor de synapsen en voor de data. De grijze balken laten zien wat tot nu toe in kaart is gebracht; het gestippelde kader op jouw rij is het bereik van andere schattingen. De schaal is logaritmisch: van de ene lijn naar de volgende is een factor 1.000.",
            "none": "Je `scale` geeft nog geen getal terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: ongeveer 225 biljoen synapsen en 2,1 zettabyte, allebei binnen de schattingen. Ongeveer 1,5 miljoen keer zo klein is het grootste stuk menselijke hersenen dat tot nu toe in kaart is gebracht.",
            "off": "Een paarse balk verschilt van de course. Neemt je `scale` het aantal van één kubieke millimeter, `per_mm3`, voor elke kubieke millimeter van de hersenen?",
        },
        "shares": {
            "title": "Jouw shares() voor 86 miljard neuronen",
            "intro": "Het verhaal van de course: 86 miljard neuronen, waarvan er elke dag 2 miljard vervangen worden door chips met dezelfde taak. Elke balk is één dag: het gevulde deel is het aandeel dat je `shares` geeft, het deel dat nog biologisch is; het lege deel erboven is chips.",
            "none": "Je `shares` geeft nog geen lijst met getallen terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: na 43 dagen is er geen neuron van de oorspronkelijke hersenen meer over, en geen enkele dag bracht een grote verandering. Was er een dag waarop de hersenen niet meer dezelfde hersenen waren? Volgens Chalmers is deze geleidelijke weg de veiligste vorm van uploaden.",
            "off": "Een paarse balk verschilt van de course. Voegt elke dag aan `result` het aandeel van alle `neurons` toe dat nog `left` is?",
        },
        "head_synapses": "synapsen",
        "head_terabytes": "data",
        "rows": {"fly": "de hersenen van een fruitvlieg (FlyWire, 2024)",
                 "human": "1 mm³ menselijke cortex (H01, 2024)", "mouse": "1 mm³ cortex van een muis (MICrONS, 2025)",
                 "mouse_brain": "de hersenen van een muis (schatting, 2025)"},
        "yours": "jouw scale(): hele menselijke hersenen",
        "head_share": "aandeel nog biologisch",
        "day": "dag {n}",
        "bio": "biologisch",
        "chips": "chips",
        "alt_scale": "Je scale geeft {synapses} synapsen en {data} aan data voor hele menselijke hersenen, naast wat tot nu toe in kaart is gebracht: {rows}.",
        "alt_shares": "Het aandeel van de hersenen dat nog biologisch is volgens je shares, voor {n} dagen: {first} na dag 1, {last} na dag {n}.",
    },
}


def _number(got) -> float:
    """A value of the learner's made into a float, or an error: a bool or a text is not a number."""
    if type(got) is bool or not isinstance(got, (int, float)):
        raise TypeError("not a number")
    return float(got)


def _numbers(got) -> list:
    """A list of the learner's made into floats, or an error."""
    if not isinstance(got, (list, tuple)):
        raise TypeError("not a list")
    return [_number(x) for x in got]


def _same(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)


# the picture of scale: two blocks, synapses and data, each with a bar per row on a log scale
_LX0, _LX1 = 8.0, 236.0   # where the bars begin, and where the scale ends
_RANGE = {"synapses": (1e6, 1e15), "terabytes": (1e2, 1e11)}
_TICKS = {"synapses": [(1e6, "10⁶"), (1e9, "10⁹"), (1e12, "10¹²"), (1e15, "10¹⁵")],
          "terabytes": [(1e3, "1 PB"), (1e6, "1 EB"), (1e9, "1 ZB")]}
_ROW = 26.0


def _log_x(value: float, kind: str) -> float:
    lo, hi = _RANGE[kind]
    if math.isnan(value) or value <= lo:
        return _LX0
    if value >= hi:
        return _LX1
    return _LX0 + (_LX1 - _LX0) * math.log10(value / lo) / math.log10(hi / lo)


def _value_text(value: float, kind: str, lang: str) -> str:
    return _short(_count(value, lang) if kind == "synapses" else _size(value, lang), 16)


def _block(top: float, kind: str, value: float, w: dict, lang: str) -> tuple:
    """One block: a heading, a gray bar for each brain mapped so far, and the learner's bar with the range of the
    estimates as a dashed box. Gives the parts, whether the learner's bar differs, and the rows as text."""
    parts = [_t(8, top + 10, w[f"head_{kind}"], 8.5, 600, "var(--ea-ink-2)")]
    rows = []
    y = top + 14
    for key, mapped in MAPPED[kind]:
        end = _log_x(mapped, kind)
        parts += [_t(8, y + 7, w["rows"][key], 7.5, 400, "var(--ea-ink-2)"),
                  _rect(_LX0, y + 11, end - _LX0, 8, "var(--ea-ink-3)", rx=1),
                  _t(end + 4, y + 18, _value_text(mapped, kind, lang), 7.5, 400, "var(--ea-ink)")]
        rows.append(f'{w["rows"][key]}: {_value_text(mapped, kind, lang)}')
        y += _ROW
    lo, hi = ESTIMATE[kind]
    bad = not _same(value, scale(H01[kind], 1, BRAIN))
    end = max(_log_x(value, kind), _LX0 + 2) if bad else _log_x(value, kind)
    box, box_end = _log_x(lo, kind), _log_x(hi, kind)
    # the number goes after the bar, or after the box when the bar ends close to it
    after = end if end < box - 50 else max(end, box_end)
    parts += [_t(8, y + 7, w["yours"], 7.5, 600, "var(--ea-ink)"),
              _rect(box, y + 9, box_end - box, 12, "none", "var(--ea-ink-2)", "2 2", rx=1),
              _rect(_LX0, y + 11, end - _LX0, 8, "var(--ea-page)" if bad else "var(--ea-inset)",
                    "var(--ea-loss)" if bad else "var(--ea-ink-2)", "3 2" if bad else "", rx=1),
              _t(after + 4, y + 18, _value_text(value, kind, lang), 7.5, 600 if bad else 400,
                 "var(--ea-loss-text)" if bad else "var(--ea-ink)")]
    y += _ROW
    parts.append(_line(_LX0, y + 2, _LX1, y + 2, "var(--ea-axis)", 1))
    for tick, label in _TICKS[kind]:
        x = _log_x(tick, kind)
        parts += [_line(x, y, x, y + 4, "var(--ea-axis)", 1), _t(x, y + 13, label, 7.5, 400, "var(--ea-ink-2)", "middle")]
    return parts, bad, rows, y + 16


def scale_svg(got: dict, w: dict, lang: str) -> tuple:
    """The learner's whole human brain beside what has been mapped so far, in synapses and in data. Gives the svg and
    the number of bars that differ."""
    parts, off, rows, top = [], 0, [], 0.0
    for kind in ("synapses", "terabytes"):
        block, bad, texts, top = _block(top, kind, got[kind], w, lang)
        parts += block
        off += bad
        rows += texts
        top += 8
    alt = w["alt_scale"].format(synapses=_value_text(got["synapses"], "synapses", lang),
                                data=_value_text(got["terabytes"], "terabytes", lang), rows="; ".join(rows))
    return _svg(top, alt, parts), off


# the picture of shares: a bar for each day, filled up to the share still biological
_SX0, _SX1, _STOP, _SH = 34.0, 318.0, 26.0, 80.0
_MAX_DAYS = 60


def shares_svg(got: list, w: dict, lang: str) -> tuple:
    """The learner's shares, one bar a day in a frame that stands for the chips; a bar that differs from the course is
    dashed in purple, and a day the learner's list lacks is a dashed frame. Gives the svg and the bars that differ."""
    want = shares(NEURONS, PER_DAY)
    n = max(1, min(max(len(got), len(want)), _MAX_DAYS))
    pitch = (_SX1 - _SX0) / n
    width = max(pitch * 0.72, 1.0)
    bottom = _STOP + _SH
    parts = [_t(8, 14, w["head_share"], 8.5, 600, "var(--ea-ink-2)"),
             _rect(_SX0, _STOP, _SX1 - _SX0, _SH, "var(--ea-page)", "var(--ea-line)", rx=0)]
    for share, label in ((1, "1"), (0.5, _num(0.5, lang)), (0, "0")):
        parts.append(_t(_SX0 - 4, bottom - share * _SH + 3, label, 7.5, 400, "var(--ea-ink-2)", "end"))
    parts.append(_line(_SX0, bottom - _SH / 2, _SX1, bottom - _SH / 2, "var(--ea-ink-3)", 0.8, "2 3"))
    off = 0
    for k in range(n):
        x = _SX0 + k * pitch + (pitch - width) / 2
        mine = got[k] if k < len(got) else None
        course = want[k] if k < len(want) else None
        bad = mine is None or course is None or not _same(mine, course)
        off += bad
        if mine is None:
            parts.append(_rect(x, _STOP, width, _SH, "none", "var(--ea-loss)", "3 2", rx=0))
            continue
        height = _SH * min(max(mine, 0.0), 1.0) if math.isfinite(mine) else _SH
        if bad:
            height = max(height, 2.0)
            parts.append(_rect(x, bottom - height, width, height, "var(--ea-page)", "var(--ea-loss)", "3 2", rx=0))
        elif height > 0:
            parts.append(_rect(x, bottom - height, width, height, "var(--ea-ink-3)", rx=0))
    days = {0, n - 1}
    half = numbers()["half"] - 1
    if n == len(want) and 0 < half < n - 1:
        days.add(half)
    for k in sorted(days):
        parts.append(_t(_SX0 + (k + 0.5) * pitch, bottom + 12, w["day"].format(n=k + 1), 7.5, 400, "var(--ea-ink-2)",
                        "middle"))
    y = bottom + 30
    parts += [_rect(_SX0, y - 7, 8, 8, "var(--ea-ink-3)", rx=0), _t(_SX0 + 12, y, w["bio"], 8, 400, "var(--ea-ink)"),
              _rect(_SX0 + 100, y - 7, 8, 8, "var(--ea-page)", "var(--ea-line)", rx=0),
              _t(_SX0 + 112, y, w["chips"], 8, 400, "var(--ea-ink)")]
    first = _num(got[0], lang, 2) if got else "—"
    last = _num(got[-1], lang, 2) if got else "—"
    alt = w["alt_shares"].format(n=len(got), first=first, last=last)
    return _svg(y + 8, alt, parts), off


def scale_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["scale"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(
        lambda: {kind: _number(fn(H01[kind], 1, BRAIN)) for kind in ("synapses", "terabytes")})
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = scale_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def shares_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["shares"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: _numbers(fn(NEURONS, PER_DAY)))
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = shares_svg(got, words, lang)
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



# exercise 1: scale
_C_HEAD = ("def scale(count, sample, brain):\n"
           "    per_mm3 = count / sample\n")


def _sc(fill: str) -> str:
    return _C_HEAD + f"    return {fill}\n"


_C_START = _sc("...")
_C = _sc("per_mm3 * brain")
_C_INVERTED = _sc("per_mm3 / brain")
_C_SAMPLE = _sc("per_mm3 * sample")
_C_ADDED = _sc("per_mm3 + brain")

# exercise 2: shares
_S_HEAD = ("def shares(neurons, per_day):\n"
           "    left = neurons\n"
           "    result = []\n"
           "    while left > 0:\n"
           "        left = left - per_day\n")
_S_TAIL = "    return result\n"


def _sh(fill: str) -> str:
    return _S_HEAD + f"        result.append({fill})\n" + _S_TAIL


_S_START = _sh("...")
_S = _sh("left / neurons")
_S_REPLACED = _sh("(neurons - left) / neurons")
_S_COUNT = _sh("left")
_S_DAYS = _sh("left / per_day")
_S_PERCENT = _sh("left * 100 / neurons")

EXERCISES = {
    "scale": FunctionBox(
        name="scale",
        function="scale",
        start=_C_START,
        solution=_C,
        visible=[(150000000, 1, 1500000), (1400, 1, 1500000)],
        hidden=[(75000000, 0.5, 1500000), (57000, 1, 1500000), (1000, 2, 10), (0, 1, 5), (3, 4, 8), (500000000, 1, 1)],
        python_values=True,
        first=[_DOTS],
        picture=scale_picture,
        mistakes=[
            Mistake("inverted", wrong=_C_INVERTED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `scale` divides by the size of the brain, so a bigger brain gives a smaller count. Should a whole brain hold more than one cubic millimeter does, or less?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `scale` deelt door de grootte van de hersenen, en grotere hersenen geven dan een kleiner aantal. Hoort een heel brein meer te bevatten dan één kubieke millimeter, of minder?"),
            Mistake("sample", wrong=_C_SAMPLE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `scale` multiplies by the size of the sample, and that only gives the count of the sample back. Which size should the count of one cubic millimeter be multiplied by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `scale` vermenigvuldigt met de grootte van het stukje, en zo krijg je alleen het aantal in het stukje terug. Met welke grootte hoort het aantal van één kubieke millimeter vermenigvuldigd te worden?"),
            Mistake("added", wrong=_C_ADDED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `scale` adds the size of the brain to the count of one cubic millimeter. If one cubic millimeter holds `per_mm3`, how much do `brain` cubic millimeters hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `scale` telt de grootte van de hersenen op bij het aantal van één kubieke millimeter. Als één kubieke millimeter `per_mm3` bevat, hoeveel bevatten `brain` kubieke millimeters dan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the count for the whole brain: the count of one cubic millimeter, for every cubic millimeter of the brain.",
                      "nl": "Vervang de `...` door het aantal voor de hele hersenen: het aantal van één kubieke millimeter, voor elke kubieke millimeter van de hersenen."},
            "arguments": {"en": "The check calls `{call}`, with the count, the size of the sample and the size of the brain, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(count, sample, brain)`?",
                          "nl": "De check roept `{call}` aan, met het aantal, de grootte van het stukje en de grootte van de hersenen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(count, sample, brain)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your `scale` take the count of one cubic millimeter, `per_mm3`, as many times as the brain has cubic millimeters?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neemt je `scale` het aantal van één kubieke millimeter, `per_mm3`, zo vaak als de hersenen kubieke millimeters hebben?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your `scale` work when the sample is not exactly one cubic millimeter, such as half a cubic millimeter?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Werkt je `scale` ook als het stukje niet precies één kubieke millimeter is, zoals een halve kubieke millimeter?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does its last line still begin with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel van je functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many times larger is your whole human brain than the largest piece of human brain mapped so far?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel keer zo groot zijn jouw hele menselijke hersenen als het grootste stuk menselijke hersenen dat tot nu toe in kaart is gebracht?"},
        },
    ),
    "shares": FunctionBox(
        name="shares",
        function="shares",
        start=_S_START,
        solution=_S,
        visible=[(10, 2), (86, 43)],
        hidden=[(3, 1), (86, 2), (1, 1), (100, 25), (6, 3), (0, 1), (7, 7)],
        python_values=True,
        first=[_DOTS],
        picture=shares_picture,
        mistakes=[
            Mistake("replaced", wrong=_S_REPLACED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `shares` gives the share already replaced by chips, which goes up each day. Which share goes down from 1 to 0?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `shares` geeft het aandeel dat al door chips vervangen is, en dat aandeel stijgt elke dag. Welk aandeel daalt van 1 naar 0?"),
            Mistake("count", wrong=_S_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `shares` adds the number of neurons still left, not their share. How do you turn a number of neurons into a share of all of them?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `shares` voegt het aantal neuronen toe dat nog over is, niet het aandeel. Hoe maak je van een aantal neuronen een aandeel van allemaal?"),
            Mistake("days", wrong=_S_DAYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `shares` divides by `per_day`, which gives the days still to go. What should the neurons still left be compared with?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `shares` deelt door `per_day`, en dat geeft het aantal dagen dat nog te gaan is. Waarmee horen de neuronen die nog over zijn vergeleken te worden?"),
            Mistake("percent", wrong=_S_PERCENT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `shares` gives percentages, from 100 down to 0. Can you give the share as a number from 1 down to 0?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `shares` geeft percentages, van 100 tot 0. Kun je het aandeel geven als een getal van 1 tot 0?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share still biological: the part of all `neurons` that is still `left`.",
                      "nl": "Vervang de `...` door het aandeel dat nog biologisch is: het deel van alle `neurons` dat nog `left` is."},
            "arguments": {"en": "The check calls `{call}`, with the number of neurons and the neurons replaced each day, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(neurons, per_day)`?",
                          "nl": "De check roept `{call}` aan, met het aantal neuronen en de neuronen die elke dag vervangen worden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(neurons, per_day)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does each day add to `result` the share of all `neurons` that is still `left`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Voegt elke dag aan `result` het aandeel van alle `neurons` toe dat nog `left` is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your `shares` keep every decimal, for a share such as one third?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je `shares` elke decimaal, ook bij een aandeel als een derde?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return result`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return result`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: after which day is more than half of the brain chips?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: na welke dag bestaat meer dan de helft van de hersenen uit chips?"},
        },
    ),
}

# The lesson is done when these are correct. "emulation" is the choice question at the end.
REQUIRED = ["scale", "shares", "emulation"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("scale", _C_START, "empty", None),
    ("scale", "", "empty", None),
    ("scale", _C, "correct", None),
    ("scale", _sc("brain * per_mm3"), "correct", None),
    ("scale", _sc("count / sample * brain"), "correct", None),
    ("scale", _sc("count * brain / sample"), "correct", None),
    ("scale", _C_INVERTED, "wrong", "inverted"),
    ("scale", _C_SAMPLE, "wrong", "sample"),
    ("scale", _C_ADDED, "wrong", "added"),
    ("scale", _sc("count * brain"), "almost", None),
    ("scale", _sc("per_mm3 * brain * 1000"), "wrong", None),
    ("scale", _sc("per_mm * brain"), "error", None),
    ("scale", _C.replace("def scale(count, sample, brain):", "def scale(count, brain):"), "error", "arguments"),
    ("scale", _C.replace("    return per_mm3 * brain\n", "    if per_mm3 == -1:\n        return per_mm3 * brain\n"),
     "wrong", "unreached"),
    ("scale", _C.replace("    return per_mm3 * brain\n", "    result = per_mm3 * brain\n"), "wrong", "no-return"),
    ("scale", _C.replace("    return per_mm3 * brain\n", "    print(per_mm3 * brain)\n"), "wrong", "prints"),
    ("scale", _C.replace("    return per_mm3 * brain\n", "    extra = ...\n    return per_mm3 * brain\n"), "wrong",
     "dots-left"),
    ("scale", "x = 1\n", "wrong", "no-function"),
    ("shares", _S_START, "empty", None),
    ("shares", "", "empty", None),
    ("shares", _S, "correct", None),
    ("shares", _sh("1 - (neurons - left) / neurons"), "correct", None),
    ("shares", _sh("left * 1.0 / neurons"), "correct", None),
    ("shares", _S.replace("    while left > 0:\n", "    while left >= per_day:\n"), "correct", None),
    ("shares", _S_REPLACED, "wrong", "replaced"),
    ("shares", _S_COUNT, "wrong", "count"),
    ("shares", _S_DAYS, "wrong", "days"),
    ("shares", _S_PERCENT, "wrong", "percent"),
    ("shares", _sh("round(left / neurons, 1)"), "almost", None),
    ("shares", _sh("left - neurons"), "wrong", None),
    ("shares", _sh("left / neuron"), "error", None),
    ("shares", _S.replace("def shares(neurons, per_day):", "def shares(neurons):"), "error", "arguments"),
    ("shares", _S.replace("    return result\n", "    if left == -1:\n        return result\n"), "wrong", "unreached"),
    ("shares", _S.replace("    return result\n", "    final = result\n"), "wrong", "no-return"),
    ("shares", _S.replace("    return result\n", "    print(result)\n"), "wrong", "prints"),
    ("shares", _S.replace("    return result\n", "    extra = ...\n    return result\n"), "wrong", "dots-left"),
    ("shares", "x = 1\n", "wrong", "no-function"),
]
