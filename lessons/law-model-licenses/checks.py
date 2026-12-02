"""Checks of the lesson law-model-licenses: allowed says whether a license allows one use of a model, open_source says
whether a release meets the Open Source AI Definition, and open_washing gives the releases that call themselves open
source without meeting it, as the course simplifies five licenses and the definition.

Sources, read on 2 December 2026. This lesson is not legal advice: licenses change from version to version, and the
course keeps only a few of the terms of each.
- The Open Source AI Definition 1.0 of the Open Source Initiative, announced on 28 October 2024 at All Things Open 2024
  in Raleigh (opensource.org, the announcement and the definition). An Open Source AI is made available under terms that
  grant the freedoms to use, study, modify and share it; for use: "Use the system for any purpose and without having to
  ask for permission." The preferred form to make modifications must include Data Information, "Sufficiently detailed
  information about the data used to train the system so that a skilled person can build a substantially equivalent
  system", with a listing of public and third-party data and a description of unshareable data, but not the data
  itself; Code, "The complete source code used to train and run the system."; and Parameters, "The model parameters,
  such as weights or other configuration settings.", each under OSI-approved terms. The page of the definition says that
  companies are calling AI systems "Open Source" even though their licenses contain restrictions.
- Llama 3.1 Community License, "Llama 3.1 Version Release Date: July 23, 2024" (the license as copied in
  Mozilla/Meta-Llama-3.1-8B-llamafile on Hugging Face): if, on the release date, the products or services of the licensee
  or its affiliates had more than 700 million monthly active users in the preceding calendar month, the licensee "must
  request a license from Meta", which Meta may grant in its sole discretion; a distributor shows "Built with Llama" and
  includes "Llama" at the beginning of the name of a model made with it; the Acceptable Use Policy is part of the
  agreement. The Acceptable Use Policy of Llama 3.1 (meta-llama/llama-models on GitHub) lists "Guns and illegal weapons
  (including weapon development)" and "Military, warfare, nuclear industries or applications, espionage". Hugging Face,
  25 September 2024: under Llama 3.2, individuals domiciled in the EU and companies with their principal place of
  business there are not granted the rights to use its multimodal models, except as end users of a product.
- BigScience Open RAIL-M License, dated 18 August 2022 (the text on scancode-licensedb; licenses.ai, 26 August 2022):
  a "royalty-free, irrevocable copyright license" to reproduce, share and change the model; paragraph 4.a: "Use-based
  restrictions as referenced in paragraph 5 MUST be included as an enforceable provision" in any agreement for the model
  or its derivatives; Attachment A lists 13 restricted uses, among them "To provide medical advice and medical results
  interpretation", "For fully automated decision making that adversely impacts an individual's legal rights", and
  "To impersonate or attempt to impersonate (e.g. deepfakes) others without their consent". licenses.ai: Open RAIL
  licenses allow re-use and distribution of derivatives "as long as the behavioral-use restrictions always apply
  (including to derivative works)"; "M" stands for "Model".
- Radboud University, 3 July 2024: Andreas Liesenfeld and Mark Dingemanse (Centre for Language Studies) surveyed 45 text
  and text-to-image models, in "Rethinking Open Source Generative AI: Open-Washing and the EU AI Act" (FAccT 2024, Rio
  de Janeiro). Open-washing: "claiming brownie points for openness while evading actual scrutiny"; the AI Act gives
  exemptions to open source models without a clear definition, and "This creates an incentive for open-washing".
- Article 53(2) of the AI Act (artificialintelligenceact.eu; Article 53 applies from 2 August 2025): the obligations of
  paragraph 1, points (a) and (b), technical documentation and information for downstream providers, do not apply to
  providers of models "released under a free and open-source licence" whose parameters, including the weights, are made
  publicly available; "This exception shall not apply to general-purpose AI models with systemic risks."
- OpenAI, 5 August 2025: gpt-oss-120b and gpt-oss-20b, "open-weight language models", "Available under the flexible
  Apache 2.0 license". data/README.md of this course: Qwen3-0.6B-Base is Apache-2.0 (Alibaba Cloud); the course's own
  models are CC BY 4.0, trained on Cosmopedia (Apache-2.0, by Hugging Face); the stories of TinyStories that the course
  hosts are CDLA-Sharing-1.0, by Ronen Eldan and Yuanzhi Li, and whoever shares the file on shares it under that
  agreement.
The uses and the seven releases are made up by the course; the license names are real, and the course keeps one or two
of the terms of each. The pictures show the learner's text with html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-model-licenses"
LANGS = ("en", "nl")

# five licenses, as the course simplifies them on 2 December 2026: may a use make money, and which purposes are banned
LICENSES = {
    "MIT": {"commercial": True, "banned": []},
    "Apache-2.0": {"commercial": True, "banned": []},
    "Llama-3.1": {"commercial": True, "banned": ["weapons"]},                          # its Acceptable Use Policy
    "OpenRAIL-M": {"commercial": True, "banned": ["medical advice", "automated decisions"]},   # its Attachment A
    "CC-BY-NC-4.0": {"commercial": False, "banned": []},
}
# the licenses with a limit on the monthly active users of the licensee: above it, ask the maker
LIMITS = {"Llama-3.1": 700_000_000}
# five uses made up by the course: a purpose, whether it makes money, and its monthly active users
USES = [
    {"purpose": "chat", "commercial": True, "users": 2_000_000},           # the chatbot of a web shop
    {"purpose": "medical advice", "commercial": True, "users": 40_000},    # a health app
    {"purpose": "chat", "commercial": True, "users": 900_000_000},         # the assistant of a giant platform
    {"purpose": "translation", "commercial": False, "users": 300},         # a school project
    {"purpose": "automated decisions", "commercial": True, "users": 10_000},   # a loan check without a person
]
# the licenses of the course that grant the freedoms of the Open Source AI Definition: no banned use, no limit
FREE = ["MIT", "Apache-2.0"]
# what the definition asks to share: the weights, the code, and enough information about the training data
PARTS = ["weights", "code", "data info"]
# seven releases made up by the course: a name, a license, what is shared, and what the maker calls it
RELEASES = [
    {"name": "pico", "license": "Apache-2.0", "shares": ["weights", "code", "data info"], "says": "open source"},
    {"name": "bolt", "license": "Llama-3.1", "shares": ["weights"], "says": "open source"},
    {"name": "mira", "license": "OpenRAIL-M", "shares": ["weights", "code"], "says": "open source"},
    {"name": "kite", "license": "MIT", "shares": ["weights"], "says": "open weights"},
    {"name": "lumen", "license": "CC-BY-NC-4.0", "shares": ["weights", "code", "data info"], "says": "open source"},
    {"name": "nova", "license": "Apache-2.0", "shares": ["weights", "code"], "says": "open source"},
    {"name": "echo", "license": "MIT", "shares": ["code", "data info"], "says": "open source"},
]


def allowed(name, use):
    terms = LICENSES[name]
    if use["commercial"] and not terms["commercial"]:
        return False
    if name in LIMITS and use["users"] > LIMITS[name]:
        return False
    return use["purpose"] not in terms["banned"]


def open_source(release):
    if release["license"] not in FREE:
        return False
    for part in PARTS:
        if part not in release["shares"]:
            return False
    return True


def open_washing(releases):
    found = []
    for release in releases:
        if release["says"] == "open source" and not open_source(release):
            found.append(release["name"])
    return found


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "allowed": {name: [allowed(name, use) for use in USES] for name in LICENSES},
        "open_source": [release["name"] for release in RELEASES if open_source(release)],
        "open_washing": open_washing(RELEASES),
        "honest": [release["name"] for release in RELEASES
                   if release["says"] == "open weights" or open_source(release)],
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


# ======== the picture of the idea =====================================================================================

IDEA_TEXT = {
    "en": {
        "title": "From a license to open source AI",
        "caption": "Four kinds of terms for a model, as of 2 December 2026",
        "bands": [("Permissive: MIT and Apache-2.0", [
                      "almost any use, for money too; keep the license text",
                      "gpt-oss (2025) and Qwen3: Apache-2.0",
                      "open weights, but no promise about the data"]),
                  ("Llama 3.1 Community License (2024)", [
                      "over 700 million monthly users: ask Meta first",
                      "show Built with Llama; follow its use policy",
                      "Llama 3.2: its image models not for the EU"]),
                  ("RAIL licenses: OpenRAIL-M (2022)", [
                      "free to use, share and change, for money too",
                      "a list of banned uses, such as medical advice",
                      "every derivative has to keep that list"]),
                  ("Open Source AI Definition 1.0 (2024)", [
                      "use, study, change and share, for any purpose",
                      "weights, code and enough about the data",
                      "open weights alone is not open source AI"])],
        "alt": "From a license to open source AI: four kinds of terms for a model, as of 2 December 2026. Permissive, "
               "MIT and Apache-2.0: almost any use, for money too, as long as the license text stays with it; gpt-oss, "
               "2025, and Qwen3 use Apache-2.0; open weights, but no promise about the data. The Llama 3.1 Community "
               "License, 2024: with over 700 million monthly users, ask Meta first; show Built with Llama and follow "
               "its use policy; under Llama 3.2, its image models are not for the EU. RAIL licenses, OpenRAIL-M, "
               "2022: free to use, share and change, for money too; a list of banned uses, such as medical advice; "
               "every derivative has to keep that list. The Open Source AI Definition 1.0, 2024: use, study, change "
               "and share, for any purpose; weights, code and enough about the data; open weights alone is not open "
               "source AI.",
    },
    "nl": {
        "title": "Van een licentie naar open source AI",
        "caption": "Vier soorten voorwaarden, stand op 2 december 2026",
        "bands": [("Permissief: MIT en Apache-2.0", [
                      "bijna elk gebruik, ook om geld te verdienen",
                      "gpt-oss (2025) en Qwen3: Apache-2.0",
                      "open weights, maar geen belofte over de data"]),
                  ("Llama 3.1 Community License (2024)", [
                      "meer dan 700 miljoen gebruikers per maand: vraag Meta",
                      "toon Built with Llama; volg het gebruiksbeleid",
                      "Llama 3.2: de beeldmodellen niet voor de EU"]),
                  ("RAIL-licenties: OpenRAIL-M (2022)", [
                      "vrij gebruiken, delen en aanpassen, ook voor geld",
                      "een lijst verboden toepassingen, zoals medisch advies",
                      "elke afgeleide versie houdt de lijst"]),
                  ("Open Source AI Definition 1.0 (2024)", [
                      "gebruiken, bestuderen, aanpassen en delen, voor elk doel",
                      "weights, code en genoeg over de data",
                      "alleen open weights is geen open source AI"])],
        "alt": "Van een licentie naar open source AI: vier soorten voorwaarden voor een model, stand op 2 december "
               "2026. Permissief, MIT en Apache-2.0: bijna elk gebruik, ook om geld te verdienen, als de licentietekst "
               "erbij blijft; gpt-oss, 2025, en Qwen3 gebruiken Apache-2.0; open weights, maar geen belofte over de "
               "data. De Llama 3.1 Community License, 2024: met meer dan 700 miljoen gebruikers per maand vraag je "
               "eerst Meta; toon Built with Llama en volg het gebruiksbeleid; onder Llama 3.2 zijn de beeldmodellen "
               "niet voor de EU. RAIL-licenties, OpenRAIL-M, 2022: vrij gebruiken, delen en aanpassen, ook voor geld; "
               "een lijst verboden toepassingen, zoals medisch advies; elke afgeleide versie houdt de lijst. De Open "
               "Source AI Definition 1.0, 2024: gebruiken, bestuderen, aanpassen en delen, voor elk doel; weights, code "
               "en genoeg over de data; alleen open weights is geen open source AI.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """Permissive licenses, the Llama license, RAIL licenses, and the Open Source AI Definition. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top = _BTOP
    for head, lines in w["bands"]:
        h = _band_height(lines)
        parts += [_rect(8, top, 314, h, "var(--ea-page)", ink3, rx=4), _t(16, top + 15, head, 10, 700, ink)]
        for j, line in enumerate(lines):
            parts.append(_t(16, top + 28 + 11 * j, line, 9, 500, ink2))
        top += h + _BGAP
    return _svg(top, w["alt"], parts)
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
        "allowed": {
            "title": "Your allowed on five licenses and five uses",
            "intro": "For each license, a row with what your `allowed` gives for each use of `C.USES`, listed under "
                     "the grid. A wash means `True`, the use is allowed; a plain chip means `False`.",
            "none": "Here comes your grid, once `allowed(name, use)` gives back `True` or `False`.",
            "right": "Right: MIT and Apache-2.0 allow all five uses, Llama 3.1 all but the giant platform, OpenRAIL-M "
                     "all but medical advice and automated decisions, and CC BY-NC only the school project.",
            "off": "The chips with a dashed line differ from what the course gives: is the purpose of the use in the "
                   "banned list of the license?",
            "everything": "Your function allows every purpose, so OpenRAIL-M allows medical advice and automated "
                          "decisions too. Does it look in the banned list of the license?",
            "opposite": "Your function allows only the banned purposes, and bans all others. Is there a `not` too few?",
            "any": "Your function bans every use of a license that has a banned list, the chats of OpenRAIL-M "
                   "included. Does it ask about the purpose of this use?",
            "medical": "Your function bans medical advice under every license, and allows automated decisions under "
                       "OpenRAIL-M. Does it look in the banned list of the license?",
            "elsewhere": "Right for these licenses and uses, but not for the other cases of the check. Does your "
                         "function use `name` and `use`, and nothing fixed?",
        },
        "open_source": {
            "title": "Your open_source on the seven releases",
            "intro": "For each release, its license and the parts it shares, with what your `open_source` gives. A "
                     "wash means `True`, open source AI; a plain chip means `False`.",
            "none": "Here come your answers, once `open_source(release)` gives back `True` or `False`.",
            "right": "Right: only pico is open source AI, with a free license and all three parts. Kite and nova "
                     "share weights under a free license, but not all parts.",
            "off": "The chips with a dashed line differ from what the course gives: does the release share every "
                   "part of `PARTS`?",
            "never": "Your function gives `False` to every release, pico too, which shares all three parts. Does "
                     "it stop only when a part is missing from `release[\"shares\"]`?",
            "weights": "Your function only asks for the weights, so kite and nova count as open source AI. Does it "
                       "check every part of `PARTS`?",
            "elsewhere": "Right for these releases, but not for the other cases of the check. Does your function "
                         "check `part` for each part of `PARTS`, and nothing fixed?",
        },
        "open_washing": {
            "title": "Your open_washing on the seven releases",
            "intro": "For each release, its license and what its maker calls it. A wash marks a name in the list "
                     "that your `open_washing` gives.",
            "none": "Here comes your list, once `open_washing(releases)` gives back a list of names.",
            "right": "Right: bolt, mira, lumen, nova and echo say open source and do not meet the definition. Kite "
                     "says open weights, which is true, and pico is open source AI.",
            "off": "The names with a dashed line differ from what the course gives: does the maker say open source, "
                   "and does `open_source` say no?",
            "all": "Your list holds kite too, which says open weights and nothing more. Does your function ask what "
                   "the maker says?",
            "opposite": "Your list holds pico, the one release that meets the definition. Is there a `not` too few?",
            "says": "Your list holds every release that says open source, pico included. Does your function also "
                    "ask `open_source`?",
            "license": "Your list misses nova and echo, which have a free license but do not share every part. Does "
                       "your function ask `open_source` instead of only the license?",
            "twice": "A name comes into your list more than once, as the ×2 shows. Does each release come once?",
            "order": "Your list holds the right names, in another order. Does your function keep the order of "
                     "`releases`?",
            "elsewhere": "Right for these releases, but not for the other cases of the check. Does your function "
                         "look at each release of `releases`, and nothing fixed?",
        },
        "yours": {"allowed": "yours: allowed(name, use)",
                  "open_source": "yours: open_source(release)",
                  "open_washing": "yours: open_washing(C.RELEASES)"},
        "yes": "yes",
        "no": "no",
        "commercial": "commercial",
        "not_commercial": "not commercial",
        "users": "{n} users",
        "thousands": ",",
        "count": "{n} open-washed",
        "alt": {"allowed": "Your allowed on five licenses and five uses: {rows}.",
                "open_source": "Your open_source on the seven releases: {rows}.",
                "open_washing": "Your open_washing on the seven releases: {rows}."},
    },
    "nl": {
        "allowed": {
            "title": "Je allowed op vijf licenties en vijf toepassingen",
            "intro": "Voor elke licentie een rij met wat je `allowed` geeft bij elke toepassing van `C.USES`, onder "
                     "het rooster beschreven. Gekleurd betekent `True`, de toepassing mag; zonder kleur betekent "
                     "`False`.",
            "none": "Hier komt je rooster, zodra `allowed(name, use)` `True` of `False` teruggeeft.",
            "right": "Goed: MIT en Apache-2.0 laten alle vijf toepassingen toe, Llama 3.1 alles behalve het reusachtige "
                     "platform, OpenRAIL-M alles behalve medisch advies en automatische beslissingen, en CC BY-NC "
                     "alleen het schoolproject.",
            "off": "De vakjes met een stippellijn wijken af van wat de course geeft: staat het doel van de toepassing "
                   "in de lijst met verboden doelen van de licentie?",
            "everything": "Je functie laat elk doel toe, zodat OpenRAIL-M ook medisch advies en automatische "
                          "beslissingen toelaat. Kijkt je functie in de lijst met verboden doelen van de licentie?",
            "opposite": "Je functie laat alleen de verboden doelen toe, en verbiedt alle andere. Ontbreekt er een "
                        "`not`?",
            "any": "Je functie verbiedt elke toepassing bij een licentie met een lijst verboden doelen, ook de chats "
                   "bij OpenRAIL-M. Vraagt je functie naar het doel van deze toepassing?",
            "medical": "Je functie verbiedt medisch advies bij elke licentie, en laat automatische beslissingen toe "
                       "bij OpenRAIL-M. Kijkt je functie in de lijst met verboden doelen van de licentie?",
            "elsewhere": "Goed voor deze licenties en toepassingen, maar niet voor de andere gevallen van de check. "
                         "Gebruikt je functie `name` en `use`, en niets vasts?",
        },
        "open_source": {
            "title": "Je open_source op de zeven releases",
            "intro": "Voor elke release de licentie en de delen in de release, met wat je `open_source` geeft. "
                     "Gekleurd betekent `True`, open source AI; zonder kleur betekent `False`.",
            "none": "Hier komen je antwoorden, zodra `open_source(release)` `True` of `False` teruggeeft.",
            "right": "Goed: alleen pico is open source AI, met een vrije licentie en alle drie de delen. Kite en nova "
                     "delen weights onder een vrije licentie, maar niet alle delen.",
            "off": "De vakjes met een stippellijn wijken af van wat de course geeft: deelt de release elk deel van "
                   "`PARTS`?",
            "never": "Je functie geeft bij elke release `False`, ook bij pico, met alle drie de delen. Stopt je "
                     "functie alleen als een deel ontbreekt in `release[\"shares\"]`?",
            "weights": "Je functie vraagt alleen naar de weights, zodat kite en nova als open source AI tellen. "
                       "Controleert je functie elk deel van `PARTS`?",
            "elsewhere": "Goed voor deze releases, maar niet voor de andere gevallen van de check. Controleert je "
                         "functie `part` voor elk deel van `PARTS`, en niets vasts?",
        },
        "open_washing": {
            "title": "Je open_washing op de zeven releases",
            "intro": "Voor elke release de licentie en hoe de maker de release noemt. Gekleurd is een naam in de "
                     "lijst van je `open_washing`.",
            "none": "Hier komt je lijst, zodra `open_washing(releases)` een lijst met namen teruggeeft.",
            "right": "Goed: bolt, mira, lumen, nova en echo noemen zich open source en voldoen niet aan de definitie. "
                     "Kite noemt zich open weights, en dat klopt, en pico is open source AI.",
            "off": "De namen met een stippellijn wijken af van wat de course geeft: zegt de maker open source, en "
                   "zegt `open_source` nee?",
            "all": "Je lijst bevat ook kite, met alleen de claim open weights. Vraagt je functie wat de maker zegt?",
            "opposite": "Je lijst bevat pico, de enige release volgens de definitie. Ontbreekt er een `not`?",
            "says": "Je lijst bevat elke release met de claim open source, ook pico. Vraagt je functie ook "
                    "`open_source`?",
            "license": "Je lijst mist nova en echo, met een vrije licentie maar zonder alle delen. Vraagt je functie "
                       "`open_source`, en niet alleen naar de licentie?",
            "twice": "Een naam staat meer dan één keer in je lijst, zoals de ×2 laat zien. Komt elke release één "
                     "keer?",
            "order": "Je lijst bevat de goede namen, in een andere volgorde. Houdt je functie de volgorde van "
                     "`releases` aan?",
            "elsewhere": "Goed voor deze releases, maar niet voor de andere gevallen van de check. Bekijkt je functie "
                         "elke release van `releases`, en niets vasts?",
        },
        "yours": {"allowed": "jouw antwoord: allowed(name, use)",
                  "open_source": "jouw antwoord: open_source(release)",
                  "open_washing": "jouw antwoord: open_washing(C.RELEASES)"},
        "yes": "ja",
        "no": "nee",
        "commercial": "commercieel",
        "not_commercial": "niet commercieel",
        "users": "{n} gebruikers",
        "thousands": ".",
        "count": "{n} met open-washing",
        "alt": {"allowed": "Je allowed op vijf licenties en vijf toepassingen: {rows}.",
                "open_source": "Je open_source op de zeven releases: {rows}.",
                "open_washing": "Je open_washing op de zeven releases: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_CW8 = 4.8   # the width of one character of the code font at 8 px
_COL = 80.0  # where the first column of chips starts in the grid of allowed
_CHIP = 44.0  # the width of a chip in the grid of allowed


def _bools(v) -> bool:
    return type(v) is list and all(type(x) is bool for x in v)


def _texts(v) -> bool:
    return isinstance(v, list) and all(isinstance(x, str) for x in v)


def _elsewhere(seen, fn, course, compare) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(compare(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _chip(x: float, y: float, w: float, text_: str, mine: bool, right_: bool) -> list:
    """A chip of an answer or a name: plain when neither the learner's answer nor the course's has it, in the color of
    the learner's answer when the answer is right, in the color of a mistake with a dashed box around it when it is
    not."""
    pred, loss, ink, ink2, ink3 = _COLORS
    if right_ and not mine:
        return [_rect(x, y, w, 14, "none", ink3, rx=2), _t(x + w / 2, y + 10, text_, 8, 500, ink2, "middle", _MONO)]
    out = [_rect(x, y, w, 14, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)", pred if right_ else loss,
                 rx=2)]
    if not right_:
        out.append(_rect(x - 2, y - 2, w + 4, 18, "none", ink, "2 1.5", rx=3))
    out.append(_t(x + w / 2, y + 10, text_, 8, 700, pred if right_ else loss, "middle", _MONO))
    return out


def _number(n: int, sep: str) -> str:
    return f"{n:,}".replace(",", sep)


def _grid(fn) -> list:
    """For each license, what fn gives for each use."""
    return [[fn(name, copy.deepcopy(use)) for use in USES] for name in LICENSES]


def _rest(last):
    """allowed with the course's first two checks, and `last(terms, use)` as its last line."""
    def fn(name, use):
        terms = LICENSES[name]
        if use["commercial"] and not terms["commercial"]:
            return False
        if name in LIMITS and use["users"] > LIMITS[name]:
            return False
        return last(terms, use)
    return fn


def allowed_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["allowed"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        rows = _call(lambda: _grid(fn))
        got = rows if type(rows) is list and all(_bools(r) for r in rows) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _grid(allowed)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["allowed"], 10.5, 700, loss if off else pred, "end")]
    for j in range(len(USES)):
        parts.append(_t(_COL + j * (_CHIP + 4) + _CHIP / 2, 34, f"[{j}]", 9, 700, ink, "middle", _MONO))
    y = 42.0
    alt_rows = []
    for name, mine, should in zip(LICENSES, got, want):
        parts.append(_t(10, y + 10, name, 8.5, 600, ink2, "start", _MONO))
        for j, (value, right_value) in enumerate(zip(mine, should)):
            parts += _chip(_COL + j * (_CHIP + 4), y, _CHIP, words_["yes"] if value else words_["no"], value,
                           value == right_value)
        alt_rows.append(f"{name}: " + ", ".join(words_["yes"] if v else words_["no"] for v in mine))
        y += 20
    y += 6
    for j, use in enumerate(USES):
        kind = words_["commercial"] if use["commercial"] else words_["not_commercial"]
        users = words_["users"].format(n=_number(use["users"], words_["thousands"]))
        parts.append(_t(10, y + 9, f"[{j}] {use['purpose']}, {kind}, {users}", 8.5, 500, ink2, "start", _MONO))
        y += 13
    if off:
        if got == _grid(_rest(lambda terms, use: True)):
            note = _note(w["everything"], _LOSS_UI)
        elif got == _grid(_rest(lambda terms, use: use["purpose"] in terms["banned"])):
            note = _note(w["opposite"], _LOSS_UI)
        elif got == _grid(_rest(lambda terms, use: terms["banned"] == [])):
            note = _note(w["any"], _LOSS_UI)
        elif got == _grid(_rest(lambda terms, use: use["purpose"] != "medical advice")):
            note = _note(w["medical"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, allowed, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["allowed"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 4, alt, parts) + note, alt=w["title"])


def _verdicts(fn) -> list:
    return [fn(copy.deepcopy(release)) for release in RELEASES]


def open_source_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["open_source"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: _verdicts(fn))
        got = found_ if _bools(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _verdicts(open_source)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["open_source"], 10.5, 700, loss if off else pred, "end")]
    y = 22.0
    alt_rows = []
    for release, mine, should in zip(RELEASES, got, want):
        parts += [_t(10, y + 10, release["name"], 9, 700, ink if mine == should else loss, "start", _MONO),
                  _t(56, y + 10, release["license"], 8.5, 500, ink2, "start", _MONO),
                  _t(56, y + 22, ", ".join(release["shares"]), 8, 500, ink3, "start", _MONO)]
        parts += _chip(262, y + 1, 56, words_["yes"] if mine else words_["no"], mine, mine == should)
        alt_rows.append(f'{release["name"]}, {release["license"]}, {", ".join(release["shares"])}: '
                        + (words_["yes"] if mine else words_["no"]))
        y += 30
    if off:
        free = [release["license"] in FREE for release in RELEASES]
        if got == [False] * len(RELEASES):
            note = _note(w["never"], _LOSS_UI)
        elif got == [f and "weights" in r["shares"] for f, r in zip(free, RELEASES)]:
            note = _note(w["weights"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, open_source, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["open_source"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


def open_washing_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["open_washing"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: fn(copy.deepcopy(RELEASES)))
        got = found_ if _texts(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = open_washing(RELEASES)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["open_washing"], 10.5, 700, loss if off else pred, "end"),
             _t(10, 11, words_["count"].format(n=len(got)), 9, 700, loss if off else pred)]
    y = 22.0
    for release in RELEASES:
        k = got.count(release["name"])
        label = release["name"] if k <= 1 else f'{release["name"]} ×{k}'
        cw = max(len(label) * _CW8 + 8, 56.0)
        parts += _chip(14, y, cw, label, k > 0, k == (1 if release["name"] in want else 0))
        parts.append(_t(88, y + 10, f'{release["license"]}: "{release["says"]}"', 8.5, 500, ink2, "start", _MONO))
        y += 20
    says = [r["name"] for r in RELEASES if r["says"] == "open source"]
    if off:
        if got == [r["name"] for r in RELEASES if not open_source(r)]:
            note = _note(w["all"], _LOSS_UI)
        elif got == [r["name"] for r in RELEASES if r["says"] == "open source" and open_source(r)]:
            note = _note(w["opposite"], _LOSS_UI)
        elif got == says:
            note = _note(w["says"], _LOSS_UI)
        elif got == [r["name"] for r in RELEASES if r["says"] == "open source" and r["license"] not in FREE]:
            note = _note(w["license"], _LOSS_UI)
        elif [x for i, x in enumerate(got) if x not in got[:i]] == want:
            note = _note(w["twice"], _LOSS_UI)
        elif sorted(got) == sorted(want):
            note = _note(w["order"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, open_washing, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["open_washing"].format(rows=check._as_value(got))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])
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

# ======== the exercises ===============================================================================================

class Named:
    """A value of the lesson's, written in the check's messages by its name, such as C.USES[1]; the learner's function
    gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_USE = [Named(use, f"C.USES[{i}]") for i, use in enumerate(USES)]
_RELEASE = [Named(release, f"C.RELEASES[{i}]") for i, release in enumerate(RELEASES)]
_RELEASES = Named(RELEASES, "C.RELEASES")
_FIRST4 = Named(RELEASES[:4], "C.RELEASES[:4]")
_KITE_LUMEN = Named(RELEASES[3:5], "C.RELEASES[3:5]")
_REVERSED = Named(RELEASES[::-1], "C.RELEASES[::-1]")
_WEAPONS = {"purpose": "weapons", "commercial": True, "users": 500}                       # a small weapons maker
_MIXED = {"name": "zest", "license": "Apache-2.0", "shares": ["data info", "code", "weights"], "says": "open source"}
_BARE = {"name": "void", "license": "MIT", "shares": [], "says": "open source"}           # a name and nothing more
_SHY = {"name": "moss", "license": "Llama-3.1", "shares": ["weights"], "says": "open weights"}


# exercise 1: allowed, whether a license allows one use
def _al(fill: str) -> str:
    return ('def allowed(name, use):\n    terms = LICENSES[name]\n    if use["commercial"] and not terms["commercial"]:\n'
            '        return False\n    if name in LIMITS and use["users"] > LIMITS[name]:\n        return False\n'
            f'    return {fill}\n')


_AL_START = _al("...")
_AL = _al('use["purpose"] not in terms["banned"]')
_AL_RETURN = '    return use["purpose"] not in terms["banned"]\n'
_AL_MEDICAL = _al('use["purpose"] != "medical advice"')
_AL_ALL = _al("True")
_AL_IN = _al('use["purpose"] in terms["banned"]')
_AL_ANY = _al('terms["banned"] == []')


# exercise 2: open_source, whether a release meets the definition
def _os(fill: str) -> str:
    return ('def open_source(release):\n    if release["license"] not in FREE:\n        return False\n'
            f'    for part in PARTS:\n        if {fill}:\n            return False\n    return True\n')


_OS_START = _os("...")
_OS = _os('part not in release["shares"]')
_OS_IF = '        if part not in release["shares"]:\n'
_OS_WEIGHTS = _os('"weights" not in release["shares"]')
_OS_IN = _os('part in release["shares"]')
_OS_KEYS = _os("part not in release")


# exercise 3: open_washing, the releases that say open source and do not meet the definition
def _ow(fill: str) -> str:
    return ('def open_washing(releases):\n    found = []\n    for release in releases:\n'
            f'        if {fill}:\n            found.append(release["name"])\n    return found\n')


_OW_START = _ow("...")
_OW = _ow('release["says"] == "open source" and not open_source(release)')
_OW_IF = '        if release["says"] == "open source" and not open_source(release):\n'
_OW_LICENSE = _ow('release["says"] == "open source" and release["license"] not in FREE')
_OW_ALL = _ow("not open_source(release)")
_OW_OPPOSITE = _ow('release["says"] == "open source" and open_source(release)')
_OW_SAYS = _ow('release["says"] == "open source"')

# The visible cases of allowed are all about the banned list of OpenRAIL-M and MIT, where the only banned use is medical
# advice, so that banning medical advice everywhere gives the same; the hidden cases have automated decisions and
# weapons. The visible cases of open_source are pico and bolt, so that asking only for the weights gives the same; the
# hidden cases have kite, nova and echo. In the visible cases of open_washing, every open-washed release has a license
# that is not free, so that asking only for the license gives the same; the hidden cases have nova and echo.


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "allowed": FunctionBox(
        name="allowed",
        function="allowed",
        start=_AL_START,
        solution=_AL,
        visible=[("OpenRAIL-M", _USE[1]), ("OpenRAIL-M", _USE[0]), ("MIT", _USE[0])],
        hidden=[("Llama-3.1", _USE[2]), ("Llama-3.1", _USE[0]), ("Llama-3.1", _WEAPONS), ("CC-BY-NC-4.0", _USE[0]),
                ("CC-BY-NC-4.0", _USE[3]), ("OpenRAIL-M", _USE[4]), ("MIT", _USE[1]), ("Apache-2.0", _USE[4]),
                ("MIT", _USE[2])],
        names={"LICENSES": LICENSES, "LIMITS": LIMITS},
        first=[_DOTS],
        picture=allowed_picture,
        mistakes=[
            Mistake("everything", wrong=_AL_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function allows every purpose that "
                       "gets past the first two checks. Does it look at what the license bans?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat elk doel toe dat langs de "
                       "eerste twee controles komt. Kijkt je functie naar wat de licentie verbiedt?"),
            Mistake("opposite", wrong=_AL_IN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function allows the banned purposes, "
                       "and bans the others. Is there a `not` too few?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat de verboden doelen toe, en "
                       "verbiedt de andere. Ontbreekt er een `not`?"),
            Mistake("any", wrong=_AL_ANY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function bans every use of a license "
                       "that bans anything at all. Does it ask about the purpose of this use?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie verbiedt elke toepassing bij een "
                       "licentie die iets verbiedt. Vraagt je functie naar het doel van deze toepassing?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the license `terms` does not ban "
                            "the purpose of `use`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als de licentie `terms` het doel van "
                            "`use` niet verbiedt."},
            "arguments": _args_text("name, use", {"en": "the name of a license and one use",
                                                  "nl": "de naam van een licentie en één toepassing"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function look up the "
                            "purpose of the use in the list of what the license bans?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Zoekt je functie het doel van de "
                            "toepassing op in de lijst met wat de licentie verbiedt?"},
            "almost": {"en": "Right for the cases the check shows first, where medical advice is the only banned use. "
                             "But `{call}` gives `{got}`, and it should give `{want}`. Does your function look in the "
                             "banned list of the license?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met medisch advies als enige "
                             "verboden toepassing. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Kijkt je "
                             "functie in de lijst met verboden doelen van de licentie?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which use does only Llama 3.1 ban, and why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke toepassing verbiedt alleen Llama "
                              "3.1, en waarom?"},
        },
    ),
    "open_source": FunctionBox(
        name="open_source",
        function="open_source",
        start=_OS_START,
        solution=_OS,
        visible=[(_RELEASE[0],), (_RELEASE[1],)],
        hidden=[(_RELEASE[2],), (_RELEASE[3],), (_RELEASE[4],), (_RELEASE[5],), (_RELEASE[6],), (_MIXED,), (_BARE,)],
        names={"FREE": FREE, "PARTS": PARTS},
        first=[_DOTS],
        picture=open_source_picture,
        mistakes=[
            Mistake("opposite", wrong=_OS_IN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function stops as soon as a part is "
                       "there, so only a release that shares nothing gets through. Is there a `not` too few?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stopt zodra een deel er is, "
                       "zodat alleen een release zonder delen erdoor komt. Ontbreekt er een `not`?"),
            Mistake("keys", wrong=_OS_KEYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `in` on a dictionary looks at its keys, "
                       "such as `\"shares\"`, and no part is a key. Where does a release keep the parts it shares?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `in` kijk je bij een dictionary naar "
                       "de keys, zoals `\"shares\"`, en geen deel is een key. Waar staan de delen van een release?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the release does not share `part`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `part` niet in de release zit."},
            "arguments": _args_text("release", {"en": "one release", "nl": "één release"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function stop with `False` "
                            "when the release does not share a part?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Stopt je functie met `False` als een "
                            "deel niet in de release zit?"},
            "almost": {"en": "Right for the cases the check shows first, pico and bolt. But `{call}` gives `{got}`, and "
                             "it should give `{want}`. Does your function check every part of `PARTS`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, pico en bolt. Maar `{call}` "
                             "geeft `{got}`, en het moet `{want}` zijn. Controleert je functie elk deel van `PARTS`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which part do kite and nova both leave out?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk deel laten kite en nova allebei weg?"},
        },
    ),
    "open_washing": FunctionBox(
        name="open_washing",
        function="open_washing",
        start=_OW_START,
        solution=_OW,
        visible=[(_FIRST4,), (_KITE_LUMEN,)],
        hidden=[(_RELEASES,), ([],), ([_RELEASE[5]],), (_REVERSED,), ([_RELEASE[6], _RELEASE[0]],), ([_SHY, _BARE],),
                ([_MIXED, _RELEASE[3]],)],
        names={"FREE": FREE, "open_source": open_source},
        first=[_DOTS],
        picture=open_washing_picture,
        mistakes=[
            Mistake("all", wrong=_OW_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your list also holds releases whose "
                       "makers never say open source. Does your function ask what the maker says?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijst bevat ook releases waarvan de "
                       "maker nergens open source zegt. Vraagt je functie wat de maker zegt?"),
            Mistake("opposite", wrong=_OW_OPPOSITE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your list holds the releases that say "
                       "open source and meet the definition. Is there a `not` too few?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijst bevat de releases die open source "
                       "zeggen en aan de definitie voldoen. Ontbreekt er een `not`?"),
            Mistake("says", wrong=_OW_SAYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your list holds every release that says "
                       "open source, the ones that meet the definition too. Does your function ask `open_source`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijst bevat elke release met de claim "
                       "open source, ook als de release aan de definitie voldoet. Vraagt je functie het aan "
                       "`open_source`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the maker of `release` says open "
                            "source and the release does not meet the definition.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als de maker van `release` open source "
                            "zegt en de release niet aan de definitie voldoet."},
            "arguments": _args_text("releases", {"en": "one list of releases", "nl": "één lijst met releases"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep the name of "
                            "each release that says open source and does not meet the definition?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie de naam over van elke "
                            "release die open source zegt en niet aan de definitie voldoet?"},
            "almost": {"en": "Right for the cases the check shows first, where each open-washed release has a license "
                             "that is not free. But `{call}` gives `{got}`, and it should give `{want}`. Does your "
                             "function ask `open_source`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke release met "
                             "open-washing een niet-vrije licentie heeft. Maar `{call}` geeft `{got}`, en het "
                             "moet `{want}` zijn. Vraagt je functie het aan `open_source`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which two releases have a free license and "
                              "still do open-washing?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke twee releases hebben een vrije "
                              "licentie en doen toch aan open-washing?"},
        },
    ),
}

REQUIRED = ["allowed", "open_source", "open_washing", "basis"]

CASES = [
    ("allowed", _AL_START, "empty", None),
    ("allowed", "", "empty", None),
    ("allowed", _AL, "correct", None),
    ("allowed", _al('not use["purpose"] in terms["banned"]'), "correct", None),
    ("allowed", _al('terms["banned"].count(use["purpose"]) == 0'), "correct", None),
    ("allowed", _AL.replace(_AL_RETURN, '    for banned in terms["banned"]:\n        if banned == use["purpose"]:\n'
                                        '            return False\n    return True\n'), "correct", None),
    ("allowed", _AL_MEDICAL, "almost", None),
    ("allowed", _al('use["purpose"] == "chat"'), "almost", None),
    ("allowed", _AL_ALL, "wrong", "everything"),
    ("allowed", _al('use["purpose"] not in LICENSES'), "wrong", "everything"),
    ("allowed", _AL_IN, "wrong", "opposite"),
    ("allowed", _AL_ANY, "wrong", "any"),
    ("allowed", _al("False"), "wrong", None),
    ("allowed", _al('use["purpose"] not in terms["Banned"]'), "error", None),
    ("allowed", _al('use[purpose] not in terms["banned"]'), "error", None),
    ("allowed", _al('use["purpose"] not in terms["banned"'), "error", None),
    ("allowed", _AL.replace("def allowed(name, use):", "def allowed(use):"), "error", "arguments"),
    ("allowed", 'def allowed(name, use):\n    if name == -1:\n        return False\n', "wrong", "unreached"),
    ("allowed", _AL.replace("return ", "answer = "), "wrong", "no-return"),
    ("allowed", _AL.replace(_AL_RETURN, '    print(use["purpose"] not in terms["banned"])\n'), "wrong", "prints"),
    ("allowed", _AL + "    more = ...\n", "wrong", "dots-left"),
    ("allowed", "x = 1\n", "wrong", "no-function"),
    ("open_source", _OS_START, "empty", None),
    ("open_source", "", "empty", None),
    ("open_source", _OS, "correct", None),
    ("open_source", _os('not part in release["shares"]'), "correct", None),
    ("open_source", _os('release["shares"].count(part) == 0'), "correct", None),
    ("open_source", 'def open_source(release):\n    if release["license"] not in FREE:\n        return False\n'
                    '    return all(part in release["shares"] for part in PARTS)\n', "correct", None),
    ("open_source", _OS_WEIGHTS, "almost", None),
    ("open_source", _os('release["shares"] == []'), "almost", None),
    ("open_source", _OS_IN, "wrong", "opposite"),
    ("open_source", _OS_KEYS, "wrong", "keys"),
    ("open_source", _os('"code" in release["shares"]'), "wrong", None),
    ("open_source", _os('part not in release["Shares"]'), "error", None),
    ("open_source", _os('part not in release[shares]'), "error", None),
    ("open_source", _os('part not in release["shares"'), "error", None),
    ("open_source", _OS.replace("def open_source(release):", "def open_source(release, parts):"), "error",
     "arguments"),
    ("open_source", _OS.replace("    return True\n", "    if release == -1:\n        return True\n"), "wrong",
     "unreached"),
    ("open_source", _OS.replace("return ", "answer = "), "wrong", "no-return"),
    ("open_source", 'def open_source(release):\n    if release["license"] not in FREE:\n        print(False)\n'
                    '    else:\n        print(all(part in release["shares"] for part in PARTS))\n', "wrong",
     "prints"),
    ("open_source", _OS + "    more = ...\n", "wrong", "dots-left"),
    ("open_source", "x = 1\n", "wrong", "no-function"),
    ("open_washing", _OW_START, "empty", None),
    ("open_washing", "", "empty", None),
    ("open_washing", _OW, "correct", None),
    ("open_washing", _ow('not open_source(release) and release["says"] == "open source"'), "correct", None),
    ("open_washing", 'def open_washing(releases):\n    return [release["name"] for release in releases\n'
                     '            if release["says"] == "open source" and not open_source(release)]\n', "correct",
     None),
    ("open_washing", _OW_LICENSE, "almost", None),
    ("open_washing", _OW_ALL, "wrong", "all"),
    ("open_washing", _OW_OPPOSITE, "wrong", "opposite"),
    ("open_washing", _OW_SAYS, "wrong", "says"),
    ("open_washing", _ow('release["says"] == "open weights"'), "wrong", None),
    ("open_washing", _ow('release["says"] == "open source" and not open_source(releases)'), "error", None),
    ("open_washing", _ow('release["Says"] == "open source" and not open_source(release)'), "error", None),
    ("open_washing", _ow('release["says"] == "open source" and not open_source(release'), "error", None),
    ("open_washing", _OW.replace("def open_washing(releases):", "def open_washing(releases, free):"), "error",
     "arguments"),
    ("open_washing", _OW.replace("    return found\n", "    if releases == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("open_washing", _OW.replace("    return found\n", "    answer = found\n"), "wrong", "no-return"),
    ("open_washing", _OW.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("open_washing", _OW + "    more = ...\n", "wrong", "dots-left"),
    ("open_washing", "x = 1\n", "wrong", "no-function"),
]
