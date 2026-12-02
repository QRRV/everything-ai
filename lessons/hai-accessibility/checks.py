# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-accessibility: contrast gives the contrast ratio of WCAG for two relative luminances, in
either order, and luminance gives the relative luminance of WCAG for a color [r, g, b], each from 0 to 255.

Sources, read for this lesson:
- World Health Organization, "Disability", fact sheet of 7 March 2023, read on who.int: "An estimated 1.3 billion
  people experience significant disability." and "This represents 16% of the world's population, or 1 in 6 of us."
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation of 5 October 2023, edition of 12 December
  2024, read on w3.org/TR/WCAG22: Success Criterion 1.4.3 Contrast (Minimum) (Level AA): "The visual presentation of text
  and images of text has a contrast ratio of at least 4.5:1, except for the following:" with "Large-scale text and
  images of large-scale text have a contrast ratio of at least 3:1;"; Success Criterion 1.4.6 Contrast (Enhanced) (Level
  AAA): "The visual presentation of text and images of text has a contrast ratio of at least 7:1, except for the
  following:"; Success Criterion 1.4.11 Non-text Contrast (Level AA) asks 3:1 for parts of a user interface. The WCAG 2
  Overview of the W3C (read on w3.org/WAI): "WCAG 2.0 was published on 11 December 2008." and "WCAG 2.2 was published on
  5 October 2023, and an update was published on 12 December 2024."
- W3C, Understanding SC 1.4.3: Contrast (Minimum), part of Understanding WCAG 2.2, read on w3.org/WAI, with the key
  terms of WCAG: contrast ratio "(L1 + 0.05) / (L2 + 0.05), where" "L1 is the relative luminance of the lighter of the
  colors, and" "L2 is the relative luminance of the darker of the colors."; "Contrast ratios can range from 1 to 21
  (commonly written 1:1 to 21:1)."; relative luminance: "the relative brightness of any point in a colorspace,
  normalized to 0 for darkest black and 1 for lightest white", with "L = 0.2126 * R + 0.7152 * G + 0.0722 * B", "if
  RsRGB <= 0.04045 then R = RsRGB/12.92 else R = ((RsRGB+0.055)/1.055) ^ 2.4" and "RsRGB = R8bit/255", and the note
  "Before May 2021 the value of 0.04045 in the definition was different (0.03928)." which "has no practical effect on
  the calculations in the context of these guidelines."; large scale text: "with at least 18 point or 14 point bold";
  why 4.5: "The contrast ratio of 4.5:1 was chosen for level AA because it compensated for the loss in contrast
  sensitivity usually experienced by users with vision loss equivalent to approximately 20/40 vision." and "20/40 is
  commonly reported as typical visual acuity of elders at roughly age 80."; and the thresholds are not rounded:
  "(e.g., 4.499:1 would not meet the 4.5:1 threshold)".
- WebAIM, The WebAIM Million: The 2026 report on the accessibility of the top 1,000,000 home pages, last updated 30
  March 2026, results from February 2026, read on webaim.org: low contrast text on 83.9% of the home pages and missing
  alternative text for images on 53.1%, the two most common failures; "On average, each home page had 34 distinct
  instances of low-contrast text, up 15% from 2025."; "95.9% of home pages had detected WCAG 2 failures". The 2025
  report gave 79.1% for low contrast text.
- European Accessibility Act: Directive (EU) 2019/882 of the European Parliament and of the Council of 17 April 2019 on
  the accessibility requirements for products and services, title read on EUR-Lex; the date read on the page of the
  Council of the EU (last review 26 June 2025): "The act is applicable as of 28 June 2025."
- Tijdelijk besluit digitale toegankelijkheid overheid, Besluit van 3 mei 2018, Staatsblad 2018, 141, read on
  officielebekendmakingen.nl: government bodies make websites and mobile apps accessible by the standard EN 301 549
  (Artikel 3), a set of technical requirements "waaronder de WCAG 2.0 richtlijnen" (Artikel 1), in force from 1 July
  2018 (Artikel 7). The lesson dates the decree and does not say whether it still holds today.
- YouTube Official Blog, "Innovation in accessibility", Hiroto Tokusei, 19 November 2009, read on blog.youtube:
  "Creating captions for your videos on YouTube becomes much easier today, thanks to automatic speech recognition (ASR)
  technology." and "The technology works best for videos with good sound quality and clear spoken English."
- Microsoft Accessibility Blog, "What's new with Seeing AI", Saqib Shaikh, 12 March 2019, read on blogs.microsoft.com:
  "Seeing AI helps users read printed text in books, restaurant menus, street signs and handwritten notes." and "Since
  the app's launch in 2017".
- Be My Eyes, "Introducing Be My AI (formerly Virtual Volunteer) for People who are Blind or Have Low Vision, Powered by
  OpenAI's GPT-4", 14 March 2023, read on bemyeyes.com: "Users can send images via the app to an AI-powered Virtual
  Volunteer, which will answer any question about that image and provide instantaneous visual assistance for a wide
  variety of tasks." and "If and when the tool is unable to answer a question, it will automatically offer users the
  option to be connected via the app to a sighted volunteer for assistance".
- Shor and Emanuel, "Project Euphonia's Personalized Speech Recognition for Non-Standard Speech", Google Research Blog,
  13 August 2019, read on research.google: "However, ASR systems are most often trained from 'typical' speech, which
  means that underrepresented groups, such as those with speech impairments or heavy accents, don't experience the same
  degree of utility."; "about 25% of people with ALS experiencing slurred speech as their first symptom."; and current
  models fail for "speakers with only a moderate speech impairment from ALS, effectively barring access to ASR reliant
  technologies."
- Gonzalez, Collins, Bennett and Azenkot, "Investigating Use Cases of AI-Powered Scene Description Applications for
  Blind and Low Vision People", CHI 2024, DOI 10.1145/3613904.3642211, read on arXiv (2403.15604v2): "a two-week diary
  study where 16 BLV participants used an AI-powered scene description application we designed"; "We also found users
  scored the descriptions relatively low on average, 2.76 out of 5 (SD=1.49) for satisfaction and 2.43 out of 4
  (SD=1.16) for trust, showing that descriptions still need significant improvements to deliver satisfying and
  trustworthy experiences."

The bus app with its six color pairs, the grays of the worked example and the museum of Exercise 3 are made up by the
course. Everything that comes from the learner's code and goes into a picture is shown as numbers or passed through
html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-accessibility"
LANGS = ("en", "nl")


# ======== the course's own functions and the made-up data ================================================================

def contrast(l1, l2):
    """The contrast ratio of WCAG for two colors with relative luminances l1 and l2, in either order: the lighter one
    plus 0.05, divided by the darker one plus 0.05. It runs from 1 (the same color) to 21 (black and white)."""
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def luminance(rgb):
    """The relative luminance of WCAG for an sRGB color [r, g, b], each from 0 to 255: each channel from 0 to 1 is
    made linear, and the three are weighed 0.2126, 0.7152 and 0.0722. It runs from 0 (black) to 1 (white)."""
    weights = [0.2126, 0.7152, 0.0722]
    total = 0
    for i in range(3):
        c = rgb[i] / 255
        if c <= 0.04045:
            c = c / 12.92
        else:
            c = ((c + 0.055) / 1.055) ** 2.4
        total = total + weights[i] * c
    return total


WHITE = [255, 255, 255]
# Six made-up color pairs of a made-up bus app: the color of the text, the color of its background, and whether the
# text is large (WCAG asks 3 to 1 for large text, 4.5 to 1 for normal text).
PAIRS = {
    "a": ([51, 51, 51], WHITE, False),      # body text
    "b": ([153, 153, 153], WHITE, False),   # hint in the search box
    "c": ([0, 102, 204], WHITE, False),     # link
    "d": (WHITE, [230, 80, 0], True),       # large label of a button
    "e": ([255, 204, 0], WHITE, False),     # warning of a delay
    "f": ([119, 119, 119], WHITE, False),   # time of the next bus
}
NORMAL, LARGE, ENHANCED = 4.5, 3, 7   # the contrast ratios of WCAG 1.4.3 and 1.4.6

# The worked example: gray text on white, for four grays.
GRAYS = [117, 118, 119, 120]


def _gray_ratio(gray: int) -> float:
    c = gray / 255
    c = ((c + 0.055) / 1.055) ** 2.4
    return (1 + 0.05) / (c + 0.05)


def numbers() -> dict:
    """The numbers the text uses."""
    ratios = {k: contrast(luminance(fg), luminance(bg)) for k, (fg, bg, _) in PAIRS.items()}
    passes = {k: ratios[k] >= (LARGE if large else NORMAL) for k, (_, _, large) in PAIRS.items()}
    return {
        "luminances": {k: luminance(fg) for k, (fg, _, _) in PAIRS.items()},
        "ratios": ratios,
        "shown": {k: round(v, 2) for k, v in ratios.items()},
        "passes": passes,
        "passing": sum(passes.values()),
        "failing": len(passes) - sum(passes.values()),
        "example": [(g, round(_gray_ratio(g), 2)) for g in GRAYS],
        "most": contrast(luminance([0, 0, 0]), luminance(WHITE)),
    }

# The numbers of the sources, as the docstring records them.
STUDY = {"people": 1.3, "share": 16, "low_contrast": 83.9, "low_contrast_2025": 79.1, "missing_alt": 53.1,
         "instances": 34, "failures": 95.9, "pages": 1000000, "wcag20": 2008, "wcag22": 2023, "eaa_year": 2019,
         "dutch_decree": 2018, "youtube": 2009, "seeing_ai": 2017, "be_my_ai": 2023, "euphonia": 2019, "als": 25,
         "participants": 16, "satisfaction": 2.76, "trust": 2.43}
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:580px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "title": "The contrast ratio, from 1 to 21",
        "caption": "what WCAG asks of the contrast between text and its background",
        "levels": {"large": "3: large text, level AA", "normal": "4.5: normal text, level AA",
                   "enhanced": "7: normal text, level AAA"},
        "low": "the same color",
        "high": "black on white",
        "alt": "A scale in ink from 1 to 21 for the contrast ratio between text and its background. At 1, the same "
               "color. At 3, large text at level AA. At 4.5, normal text at level AA. At 7, normal text at level AAA. "
               "At 21, black on white.",
    },
    "nl": {
        "title": "De contrastverhouding, van 1 tot 21",
        "caption": "wat WCAG vraagt van het contrast tussen tekst en achtergrond",
        "levels": {"large": "3: grote tekst, niveau AA", "normal": "4,5: gewone tekst, niveau AA",
                   "enhanced": "7: gewone tekst, niveau AAA"},
        "low": "dezelfde kleur",
        "high": "zwart op wit",
        "alt": "Een schaal in inkt van 1 tot 21 voor de contrastverhouding tussen tekst en achtergrond. Bij 1 dezelfde "
               "kleur. Bij 3 grote tekst op niveau AA. Bij 4,5 gewone tekst op niveau AA. Bij 7 gewone tekst op niveau "
               "AAA. Bij 21 zwart op wit.",
    },
}

_IX0, _IX1, _IY = 20.0, 310.0, 100.0   # the scale of the idea picture: left, right and the height of its line


def _ix(ratio: float) -> float:
    return _IX0 + (_IX1 - _IX0) * (ratio - 1) / 20


def idea_picture(lang: str) -> str:
    """The contrast ratio as a scale from 1 to 21, with the three levels of WCAG for text: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2),
             _line(_IX0, _IY, _IX1, _IY, ink, 1.2)]
    for ratio in (1, LARGE, NORMAL, ENHANCED, 21):
        x = _ix(ratio)
        parts.append(_line(x, _IY - 4, x, _IY + 4, ink, 1.2))
        label = str(ratio).replace(".", ",") if _lang(lang) == "nl" else str(ratio)
        parts.append(_t(x, _IY + 14, label, 6.3, 700, ink, "middle"))
    for key, ratio, top in (("large", LARGE, 40), ("normal", NORMAL, 58), ("enhanced", ENHANCED, 76)):
        x = _ix(ratio)
        parts += [_line(x, _IY - 4, x, top + 3, ink3, 0.8), _t(x + 3, top, w["levels"][key], 6.5, 600, ink)]
    parts += [_t(_IX0 - 4, _IY + 24, w["low"], 6.0, 500, ink2), _t(_IX1 + 4, _IY + 24, w["high"], 6.0, 500, ink2, "end")]
    return _svg(_IY + 30, w["alt"], parts)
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



# ======== the pictures of the learner's own functions ====================================================================

YOURS_TEXT = {
    "en": {
        "contrast": {
            "title": "Your contrast() on six color pairs",
            "intro": "Six made-up color pairs of a made-up bus app, each as a sample of text on its background. The "
                     "bar is the contrast ratio that your `contrast` gives, and the lines mark 3 and 4.5.",
            "none": "Your `contrast` does not give a number for each pair yet, so there is nothing to draw.",
            "right": "Right: the body text has the most contrast, 12.63 to 1, and the warning the least, 1.51. Three "
                     "pairs pass and three fail, among them the time of the next bus, with 4.48: just under 4.5. "
                     "Which color would you change for the time?",
            "offset": "Your ratios are too large. What does WCAG add to both luminances before it divides?",
            "flipped": "Your ratios are below 1, so the more contrast, the smaller your number. Which luminance "
                       "should be on top of the division?",
            "brackets": "Your ratios differ from those of the course. Which part does Python divide first, without "
                        "brackets?",
            "order": "Right for pairs in which the first color is the lighter one, but not for dark text on a light "
                     "background. Which names hold the lighter and the darker luminance?",
            "odd": "Some of your ratios lie outside 1 to 21. What is the least and the most that two colors can "
                   "give?",
            "off": "Your ratios differ from those of the course for some pairs. What does WCAG divide by what?",
            "elsewhere": "Right for the six pairs, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "luminance": {
            "title": "Your luminance() on six colors",
            "intro": "The six colors of the made-up bus app that are not white, with their red, green and blue. The "
                     "bar is the relative luminance that your `luminance` gives, and the line marks 0.183: only text "
                     "darker than that reaches 4.5 to 1 on white.",
            "none": "Your `luminance` does not give a number for each color yet, so there is nothing to draw.",
            "right": "Right: the yellow of the warning is the lightest, 0.644, and the dark gray of the body text "
                     "the darkest, 0.033. The gray of the time lies just right of the line, at 0.184. Why does the "
                     "blue of the link come out darker than the gray of the hint?",
            "even": "Your function weighs red, green and blue the same. Which of the three looks lightest to the "
                    "eye?",
            "raw": "Your colors come out too light, apart from black and white. What happens to each channel "
                   "before the weights?",
            "weight": "Your function gives 1 for every color. What should each weight be multiplied by?",
            "odd": "Some of your luminances lie outside 0 to 1. What do black and white give?",
            "off": "Your luminances differ from those of the course for some colors. Which weight belongs to which "
                   "channel?",
            "elsewhere": "Right for the six colors, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "pairs": {"a": "body text", "b": "hint in the search box", "c": "link", "d": "button label",
                  "e": "warning of a delay", "f": "time of the next bus"},
        "large": "large",
        "pass": "passes",
        "fail": "fails",
        "line": "on white: 4.5",
        "yours": {"contrast": "your contrast()", "luminance": "your luminance()"},
        "course": "course",
        "alt_contrast": "your contrast gives: {rows}",
        "alt_luminance": "your luminance gives: {rows}",
    },
    "nl": {
        "contrast": {
            "title": "Je contrast() op zes kleurparen",
            "intro": "Zes verzonnen kleurparen van een verzonnen busapp, elk als voorbeeld van tekst op de eigen "
                     "achtergrond. De balk is de contrastverhouding die je `contrast` geeft, en de lijnen staan bij "
                     "3 en 4,5.",
            "none": "Je `contrast` geeft nog geen getal voor elk paar, dus er is niets te tekenen.",
            "right": "Goed: de lopende tekst heeft het meeste contrast, 12,63 op 1, en de waarschuwing het minste, "
                     "1,51. Drie paren halen de grens en drie niet, waaronder de tijd van de volgende bus, met 4,48: "
                     "net onder 4,5. Welke kleur zou je voor de tijd veranderen?",
            "offset": "Je verhoudingen zijn te groot. Wat telt WCAG bij allebei de luminanties op, voordat WCAG "
                      "deelt?",
            "flipped": "Je verhoudingen liggen onder 1: hoe meer contrast, hoe kleiner je getal. Welke luminantie "
                       "hoort boven de deelstreep?",
            "brackets": "Je verhoudingen wijken af van de course. Welk deel deelt Python eerst, zonder haakjes?",
            "order": "Goed voor paren waarin de eerste kleur de lichtste is, maar niet voor donkere tekst op een "
                     "lichte achtergrond. Welke namen bevatten de lichtste en de donkerste luminantie?",
            "odd": "Sommige verhoudingen liggen buiten 1 tot 21. Wat geven twee kleuren minstens en hoogstens?",
            "off": "Je verhoudingen wijken voor sommige paren af van de course. Wat deelt WCAG door wat?",
            "elsewhere": "Goed voor de zes paren, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "luminance": {
            "title": "Je luminance() op zes kleuren",
            "intro": "De zes kleuren van de verzonnen busapp behalve wit, elk met rood, groen en blauw. De balk is "
                     "de relatieve luminantie die je `luminance` geeft, en de lijn staat bij 0,183: alleen tekst "
                     "donkerder dan dat haalt 4,5 op 1 op wit.",
            "none": "Je `luminance` geeft nog geen getal voor elke kleur, dus er is niets te tekenen.",
            "right": "Goed: het geel van de waarschuwing is het lichtst, 0,644, en het donkergrijs van de lopende "
                     "tekst het donkerst, 0,033. Het grijs van de tijd ligt net rechts van de lijn, bij 0,184. Waarom "
                     "komt het blauw van de link donkerder uit dan het grijs van de hint?",
            "even": "Je functie weegt rood, groen en blauw even zwaar. Welke van de drie ziet het oog als het "
                    "lichtst?",
            "raw": "Je kleuren komen te licht uit, behalve zwart en wit. Wat gebeurt er met elk kanaal voordat de "
                   "weegfactoren meetellen?",
            "weight": "Je functie geeft 1 voor elke kleur. Waarmee moet elke weegfactor vermenigvuldigd worden?",
            "odd": "Sommige luminanties liggen buiten 0 tot 1. Wat geven zwart en wit?",
            "off": "Je luminanties wijken voor sommige kleuren af van de course. Welke weegfactor hoort bij welk kanaal?",
            "elsewhere": "Goed voor de zes kleuren, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "pairs": {"a": "lopende tekst", "b": "hint in het zoekvak", "c": "link", "d": "knoptekst",
                  "e": "vertragingsmelding", "f": "tijd van de volgende bus"},
        "large": "groot",
        "pass": "gehaald",
        "fail": "niet gehaald",
        "line": "op wit: 4,5",
        "yours": {"contrast": "je contrast()", "luminance": "je luminance()"},
        "course": "course",
        "alt_contrast": "je contrast geeft: {rows}",
        "alt_luminance": "je luminance geeft: {rows}",
    },
}


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _numbers_of(fn, args_of):
    """fn(*args) for each key of args_of, stopping with an error when one is not a finite number."""
    def run_():
        found_ = {}
        for key, args in args_of.items():
            v = fn(*copy.deepcopy(args))
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
                raise ValueError("not a number")
            found_[key] = v
        return found_
    return run_


def _num(v: float, lang: str, digits: int = 2) -> str:
    """A number as the text writes it, rounded: 12.63 and 1e+20, with a decimal comma in Dutch."""
    text_ = f"{round(v, digits):.{digits}f}" if abs(v) < 1e6 else f"{v:.3g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _png(pixels) -> str:
    """An array of [r, g, b] rows as the data of a PNG image: the colors of the data, not of the page."""
    import base64
    import io
    import numpy as np
    from PIL import Image
    buffer = io.BytesIO()
    Image.fromarray(np.asarray(pixels, dtype=np.uint8)).save(buffer, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


def _sample(fg: list, bg: list) -> str:
    """Two lines of text, as bars in the text color, on the background color: 88 by 36 pixels."""
    import numpy as np
    a = np.empty((36, 88, 3), dtype=np.uint8)
    a[:, :] = bg
    a[9:15, 10:72] = fg
    a[21:27, 10:52] = fg
    return _png(a)


def _block(color: list) -> str:
    import numpy as np
    a = np.empty((32, 32, 3), dtype=np.uint8)
    a[:, :] = color
    return _png(a)


def _image(x: float, y: float, w: float, h: float, data: str) -> str:
    return (f'<image x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" href="{data}" '
            f'preserveAspectRatio="none"/>')


def _ringed(text_svg: str) -> str:
    """A label with a ring of the page's color around its letters, so that it stays readable over a line."""
    return text_svg.replace(";fill:", ";paint-order:stroke;stroke:var(--ea-page);stroke-width:2.5px;fill:", 1)


def _near(a: float, b: float) -> bool:
    return abs(a - b) <= 1e-9 * max(1.0, abs(b))


_BAR_X, _BAR_W = 140.0, 150.0   # where the bars start, and how wide the whole scale is


def _rx(ratio: float) -> float:
    return _BAR_X + _BAR_W * (min(max(ratio, 1), 21) - 1) / 20


def contrast_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["contrast"]
    fn = _fn(seen)
    args = {k: (luminance(fg), luminance(bg)) for k, (fg, bg, _) in PAIRS.items()}
    got = _STOPPED if fn is None else _call(_numbers_of(fn, args))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {k: contrast(*a) for k, a in args.items()}
    off = any(not _near(got[k], want[k]) for k in PAIRS)
    odd = any(v < 1 - 1e-9 or v > 21 + 1e-9 for v in got.values())

    def like(make):
        return off and all(_near(got[k], make(*a)) for k, a in args.items())

    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["contrast"], 6.3, 700, loss if off else pred, "end")]
    for v in (1, LARGE, NORMAL, 21):
        label = str(v).replace(".", ",") if lang == "nl" else str(v)
        parts.append(_t(_rx(v), 22, label, 5.8, 600, ink2, "middle"))
    y, rows = 28.0, []
    for k, (fg, bg, large) in PAIRS.items():
        mine, should = got[k], want[k]
        differs = not _near(mine, should)
        limit = LARGE if large else NORMAL
        name = words_["pairs"][k] + (f' ({words_["large"]})' if large else "")
        parts += [_image(8, y, 44, 18, _sample(fg, bg)), _rect(8, y, 44, 18, "none", ink3, rx=1),
                  _t(57, y + 8, name, 6.3, 700, ink),
                  _t(57, y + 16, words_["pass"] if mine >= limit else words_["fail"], 5.8, 600, ink2)]
        tone = loss if differs else pred
        width = _rx(mine) - _BAR_X
        parts.append(_rect(_BAR_X, y + 4, width, 9, tone, rx=1))
        parts.append(_ringed(_t(_BAR_X + width + 3, y + 11.4, _num(mine, lang), 6.3, 700, tone)))
        if differs:
            course_w = _rx(should) - _BAR_X
            parts += [_rect(_BAR_X, y + 21, course_w, 8, "none", ink, "2 1.5", rx=1),
                      _ringed(_t(_BAR_X + course_w + 3, y + 27.5, f'{words_["course"]}: {_num(should, lang)}', 5.8, 600, ink2))]
        rows.append(f'{words_["pairs"][k]}: {_num(mine, lang)}')
        y += 34 if differs else 24
    for v in (LARGE, NORMAL):
        parts.insert(1, _line(_rx(v), 25, _rx(v), y - 2, ink3, 0.8))
    alt = words_["alt_contrast"].format(rows="; ".join(rows))
    note = (_note(w["flipped"], _LOSS_UI) if like(lambda a, b: (min(a, b) + 0.05) / (max(a, b) + 0.05)) else
            _note(w["order"], _LOSS_UI) if like(lambda a, b: (a + 0.05) / (b + 0.05)) else
            _note(w["offset"], _LOSS_UI) if like(lambda a, b: max(a, b) / min(a, b)) else
            _note(w["brackets"], _LOSS_UI) if like(lambda a, b: (max(a, b) + 0.05) / min(a, b) + 0.05) else
            _note(w["odd"], _LOSS_UI) if odd else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, contrast) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 4, alt, parts) + note, alt=w["title"])


def _color(k: str) -> list:
    """The color of a pair that is not white."""
    fg, bg, _ = PAIRS[k]
    return bg if fg == WHITE else fg


def _luminance_with(rgb: list, part) -> float:
    """The luminance with part(weight, c, channel) as what each channel adds: for a known mistake."""
    weights = [0.2126, 0.7152, 0.0722]
    total = 0
    for i in range(3):
        c = rgb[i] / 255
        c = c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
        total = total + part(weights[i], c, rgb[i])
    return total


ON_WHITE = 1.05 / NORMAL - 0.05   # the highest luminance of text that reaches 4.5 to 1 on white


def luminance_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["luminance"]
    fn = _fn(seen)
    args = {k: (_color(k),) for k in PAIRS}
    got = _STOPPED if fn is None else _call(_numbers_of(fn, args))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {k: luminance(*a) for k, a in args.items()}
    off = any(not _near(got[k], want[k]) for k in PAIRS)
    odd = any(v < -1e-9 or v > 1 + 1e-9 for v in got.values())

    def like(part):
        return off and all(_near(got[k], _luminance_with(a[0], part)) for k, a in args.items())

    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["luminance"], 6.3, 700, loss if off else pred, "end")]
    for v in (0, 0.5, 1):
        label = str(v).replace(".", ",") if lang == "nl" else str(v)
        parts.append(_t(_BAR_X + _BAR_W * v, 22, label, 5.8, 600, ink2, "middle"))
    x_line = _BAR_X + _BAR_W * ON_WHITE
    parts.append(_t(x_line, 14, words_["line"], 5.8, 600, ink2, "middle"))
    y, rows = 28.0, []
    for k in PAIRS:
        color = _color(k)
        mine, should = got[k], want[k]
        differs = not _near(mine, should)
        parts += [_image(8, y, 16, 16, _block(color)), _rect(8, y, 16, 16, "none", ink3, rx=1),
                  _t(30, y + 7, words_["pairs"][k], 6.3, 700, ink),
                  _t(30, y + 15, " ".join(str(c) for c in color), 5.8, 600, ink2, font=_MONO)]
        tone = loss if differs else pred
        width = _BAR_W * min(max(mine, 0), 1)
        parts.append(_rect(_BAR_X, y + 4, width, 9, tone, rx=1))
        parts.append(_ringed(_t(_BAR_X + width + 3, y + 11.4, _num(mine, lang, 3), 6.3, 700, tone)))
        if differs:
            course_w = _BAR_W * should
            parts += [_rect(_BAR_X, y + 19, course_w, 8, "none", ink, "2 1.5", rx=1),
                      _ringed(_t(_BAR_X + course_w + 3, y + 25.5, f'{words_["course"]}: {_num(should, lang, 3)}', 5.8,
                                 600, ink2))]
        rows.append(f'{words_["pairs"][k]}: {_num(mine, lang, 3)}')
        y += 32 if differs else 22
    parts.insert(1, _line(x_line, 17, x_line, y - 2, ink3, 0.8))
    alt = words_["alt_luminance"].format(rows="; ".join(rows))
    note = (_note(w["weight"], _LOSS_UI) if like(lambda wt, c, raw: wt) else
            _note(w["even"], _LOSS_UI) if like(lambda wt, c, raw: c / 3) else
            _note(w["raw"], _LOSS_UI) if like(lambda wt, c, raw: wt * raw / 255) else
            _note(w["odd"], _LOSS_UI) if odd else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, luminance) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 4, alt, parts) + note, alt=w["title"])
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
    """A value in a check message: a list or text as the lesson writes code, and anything else as Python writes it."""
    if type(v) in (dict, list, str):
        return check._as_code(v)
    return check._as_python(v)


# exercise 1: contrast, the contrast ratio of two relative luminances
def _ct(fill: str) -> str:
    return f"def contrast(l1, l2):\n    lighter = max(l1, l2)\n    darker = min(l1, l2)\n    return {fill}\n"


_CT_START = _ct("...")
_CT = _ct("(lighter + 0.05) / (darker + 0.05)")
_CT_OFFSET = _ct("lighter / darker")
_CT_FLIPPED = _ct("(darker + 0.05) / (lighter + 0.05)")
_CT_BRACKETS = _ct("(lighter + 0.05) / darker + 0.05")
_CT_ORDER = _ct("(l1 + 0.05) / (l2 + 0.05)")


# exercise 2: luminance, the relative luminance of an sRGB color
def _lu(fill: str) -> str:
    return ("def luminance(rgb):\n    weights = [0.2126, 0.7152, 0.0722]\n    total = 0\n    for i in range(3):\n"
            "        c = rgb[i] / 255\n        if c <= 0.04045:\n            c = c / 12.92\n        else:\n"
            f"            c = ((c + 0.055) / 1.055) ** 2.4\n        total = total + {fill}\n    return total\n")


_LU_START = _lu("...")
_LU = _lu("weights[i] * c")
_LU_EVEN = _lu("c / 3")
_LU_WEIGHT = _lu("weights[i]")
_LU_BYTES = _lu("weights[i] * rgb[i]")
_LU_RAW = _lu("weights[i] * rgb[i] / 255")

# In the visible cases of contrast, the first luminance is always the lighter one, so that dividing l1 by l2 gives the
# same; the hidden cases have dark text on a light background, among them the six pairs of the bus app.
# In the visible cases of luminance, each channel is 0 or 255, which stay 0 and 1 when made linear, so that skipping
# that step gives the same; the hidden cases have the colors of the bus app and grays in between.
_CT_VISIBLE = [(0.45, 0.05), (0.7, 0.2), (1.0, 0.0)]
_LU_VISIBLE = [([255, 0, 0],), ([0, 255, 0],), ([255, 255, 0],)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "contrast": FunctionBox(
        name="contrast",
        function="contrast",
        start=_CT_START,
        solution=_CT,
        visible=_CT_VISIBLE,
        hidden=[(luminance(fg), luminance(bg)) for fg, bg, _ in PAIRS.values()] + [
            (0.0, 1.0), (0.5, 0.5), (0.2, 0.7), (0.05, 0.45), (luminance([118, 118, 118]), 1.0), (0.0, 0.0)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=contrast_picture,
        mistakes=[
            Mistake("offset", wrong=_CT_OFFSET,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the luminances "
                       "as they are. What does WCAG add to each of them first?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt de luminanties zonder iets "
                       "op te tellen. Wat telt WCAG eerst bij elk van de twee op?"),
            Mistake("flipped", wrong=_CT_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your ratio is below 1. Which luminance "
                       "should be on top of the division?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je verhouding ligt onder 1. Welke "
                       "luminantie hoort boven de deelstreep?"),
            Mistake("brackets", wrong=_CT_BRACKETS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: Python divides before it adds, so the "
                       "second 0.05 comes after the division. Where do the brackets go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: Python deelt voordat Python optelt, en de "
                       "tweede `0.05` komt dan na het delen. Waar horen de haakjes?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the contrast ratio of `lighter` and `darker`.",
                      "nl": "Vervang de `...` door de contrastverhouding van `lighter` en `darker`."},
            "arguments": _args_text("l1, l2", {"en": "two luminances", "nl": "twee luminanties"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function divide the "
                            "lighter luminance plus 0.05 by the darker one plus 0.05?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Deelt je functie de lichtste "
                            "luminantie `+ 0.05` door de donkerste `+ 0.05`?"},
            "almost": {"en": "Right for the cases the check shows first, in which the first luminance is the "
                             "lighter one. But `{call}` gives `{got}`, and it should give `{want}`. Which names hold "
                             "the lighter and the darker luminance, whatever the order?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de eerste luminantie "
                             "de lichtste is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Welke namen "
                             "bevatten de lichtste en de donkerste luminantie, in welke volgorde ook?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which pairs reach their line?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke paren halen de eigen lijn?"},
        },
    ),
    "luminance": FunctionBox(
        name="luminance",
        function="luminance",
        start=_LU_START,
        solution=_LU,
        visible=_LU_VISIBLE,
        hidden=[(_color(k),) for k in PAIRS] + [
            ([255, 255, 255],), ([0, 0, 0],), ([118, 118, 118],), ([119, 119, 119],), ([128, 128, 128],),
            ([255, 128, 0],), ([0, 0, 255],), ([10, 20, 30],)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=luminance_picture,
        mistakes=[
            Mistake("even", wrong=_LU_EVEN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function weighs red, green and "
                       "blue the same. Which weight belongs to channel `i`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie weegt rood, groen en blauw "
                       "even zwaar. Welke weegfactor hoort bij kanaal `i`?"),
            Mistake("weight", wrong=_LU_WEIGHT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds the weights alone, "
                       "so every color gives 1. What should each weight be multiplied by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt alleen de weegfactoren op, "
                       "en elke kleur geeft dan 1. Waarmee moet elke weegfactor vermenigvuldigd worden?"),
            Mistake("bytes", wrong=_LU_BYTES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function uses the channel from 0 "
                       "to 255, so the luminance goes far above 1. Which name holds the channel after the steps "
                       "above?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie gebruikt het kanaal van 0 tot "
                       "255, en de luminantie komt dan ver boven 1. Welke naam bevat het kanaal na de stappen "
                       "erboven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what channel `i` adds to `total`.",
                      "nl": "Vervang de `...` door wat kanaal `i` bij `total` optelt."},
            "arguments": _args_text("rgb", {"en": "a list of three channels", "nl": "een lijst van drie kanalen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does each channel add its weight "
                            "times its linear value?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt elk kanaal de eigen weegfactor "
                            "keer de lineaire waarde op?"},
            "almost": {"en": "Right for the cases the check shows first, in which each channel is 0 or 255. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Does your line use the channel "
                             "after it was made linear?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elk kanaal 0 of 255 "
                             "is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gebruikt je regel het "
                             "kanaal nadat het lineair gemaakt is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which colors lie left of the line?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke kleuren liggen links van de lijn?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["contrast", "luminance", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("contrast", _CT_START, "empty", None),
    ("contrast", "", "empty", None),
    ("contrast", _CT, "correct", None),
    ("contrast", _ct("(darker + 0.05) ** -1 * (lighter + 0.05)"), "correct", None),
    ("contrast", _ct("(max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)"), "correct", None),
    ("contrast", _ct("((lighter + 0.05) / (darker + 0.05))"), "correct", None),
    ("contrast", _CT_OFFSET, "wrong", "offset"),
    ("contrast", _ct("(lighter) / (darker)"), "wrong", "offset"),
    ("contrast", _CT_FLIPPED, "wrong", "flipped"),
    ("contrast", _ct("1 / ((lighter + 0.05) / (darker + 0.05))"), "wrong", "flipped"),
    ("contrast", _CT_BRACKETS, "wrong", "brackets"),
    ("contrast", _ct("0.05 + (lighter + 0.05) / darker"), "wrong", "brackets"),
    ("contrast", _CT_ORDER, "almost", None),
    ("contrast", _ct("(0.05 + l1) / (0.05 + l2)"), "almost", None),
    ("contrast", _ct("lighter - darker"), "wrong", None),
    ("contrast", _ct("(lighter + 0.05) / (darker + 0.05"), "error", None),
    ("contrast", _CT.replace("def contrast(l1, l2):", "def contrast(l1):"), "error", "arguments"),
    ("contrast", _CT.replace("    return (lighter", "    if l1 == -1:\n        return (lighter"), "wrong", "unreached"),
    ("contrast", _CT.replace("    return (lighter", "    ratio = (lighter"), "wrong", "no-return"),
    ("contrast", _CT.replace("    return (lighter + 0.05) / (darker + 0.05)\n",
                             "    print((lighter + 0.05) / (darker + 0.05))\n"), "wrong", "prints"),
    ("contrast", _CT.replace("    return (lighter", "    more = ...\n    return (lighter"), "wrong", "dots-left"),
    ("contrast", "x = 1\n", "wrong", "no-function"),
    ("luminance", _LU_START, "empty", None),
    ("luminance", "", "empty", None),
    ("luminance", _LU, "correct", None),
    ("luminance", _lu("c * weights[i]"), "correct", None),
    ("luminance", _lu("[0.2126, 0.7152, 0.0722][i] * c"), "correct", None),
    ("luminance", _lu("(weights[i] * c)"), "correct", None),
    ("luminance", _LU_EVEN, "wrong", "even"),
    ("luminance", _lu("c * (1 / 3)"), "wrong", "even"),
    ("luminance", _LU_WEIGHT, "wrong", "weight"),
    ("luminance", _lu("(weights[i])"), "wrong", "weight"),
    ("luminance", _LU_BYTES, "wrong", "bytes"),
    ("luminance", _lu("rgb[i] * weights[i]"), "wrong", "bytes"),
    ("luminance", _LU_RAW, "almost", None),
    ("luminance", _lu("rgb[i] / 255 * weights[i]"), "almost", None),
    ("luminance", _lu("c"), "wrong", None),
    ("luminance", _lu("weights[i] * c)"), "error", None),
    ("luminance", _LU.replace("def luminance(rgb):", "def luminance():"), "error", "arguments"),
    ("luminance", _LU.replace("    return total\n", "    if total == -1:\n        return total\n"), "wrong",
     "unreached"),
    ("luminance", _LU.replace("    return total", "    light = total"), "wrong", "no-return"),
    ("luminance", _LU.replace("    return total", "    print(total)"), "wrong", "prints"),
    ("luminance", _LU.replace("    return total", "    more = ...\n    return total"), "wrong", "dots-left"),
    ("luminance", "x = 1\n", "wrong", "no-function"),
]
