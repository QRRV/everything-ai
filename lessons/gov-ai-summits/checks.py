# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-ai-summits: dropped gives the names that signed one declaration of an AI summit but not
a later one; everywhere gives the names that signed every declaration of a list; came_back gives the names that
signed a first declaration, skipped a second and signed a third.

Sources, read on 3 December 2026. The lists of signatories are the course's copies of the official lists, with short
names (South Korea for the Republic of Korea, United States for the United States of America, and so on).
- The Bletchley Declaration by Countries Attending the AI Safety Summit, 1-2 November 2023,
  https://www.gov.uk/government/publications/ai-safety-summit-2023-the-bletchley-declaration/the-bletchley-declaration-by-countries-attending-the-ai-safety-summit-1-2-november-2023:
  "The countries represented were:" 28 countries and the European Union. "There is potential for serious, even
  catastrophic, harm, either deliberate or unintentional"; many risks "are inherently international in nature, and so
  are best addressed through international cooperation". "On 23 October 2024, New Zealand joined the commitment to the
  Bletchley Declaration"; BLETCHLEY keeps the list as signed at the summit.
- Seoul Declaration for safe, innovative and inclusive AI by participants attending the Leaders' Session, AI Seoul
  Summit, 21 May 2024, https://gov.uk/government/publications/seoul-declaration-for-safe-innovative-and-inclusive-ai-ai-seoul-summit-2024/seoul-declaration-for-safe-innovative-and-inclusive-ai-by-participants-attending-the-leaders-session-ai-seoul-summit-21-may-2024:
  10 countries and the European Union.
- Seoul Ministerial Statement for advancing AI safety, innovation and inclusivity, 22 May 2024,
  https://www.gov.uk/government/publications/seoul-ministerial-statement-for-advancing-ai-safety-innovation-and-inclusivity-ai-seoul-summit-2024/seoul-ministerial-statement-for-advancing-ai-safety-innovation-and-inclusivity-ai-seoul-summit-2024:
  27 countries and the representative of the European Union, without China; it speaks of thresholds at which the
  risks of frontier AI would be severe.
- Statement on Inclusive and Sustainable Artificial Intelligence for People and the Planet, AI Action Summit, Paris,
  10 and 11 February 2025, https://www.elysee.fr/en/emmanuel-macron/2025/02/11/statement-on-inclusive-and-sustainable-artificial-intelligence-for-people-and-the-planet
  ("Posted on 11 February 2025"): "Signatory countries:" 63 countries, the African Union Commission and the European
  Union; the United States and the United Kingdom did not sign (also TechCrunch, 11 February 2025,
  https://techcrunch.com/2025/02/11/as-us-and-uk-refuse-to-sign-ai-action-summit-statement-countries-fail-to-agree-on-the-basics,
  where the counts of other reports differ: 58, 61 or 62 countries). Priorities: "Promoting AI accessibility to reduce
  digital divides;" and "Making AI sustainable for people and the planet".
- New Delhi Declaration on AI Impact, AI Impact Summit, New Delhi, 18-19 February 2026, Press Information Bureau of
  India, 21 February 2026, https://www.pib.gov.in/PressReleasePage.aspx?PRID=2231208, with its annex of endorsements "as
  of 5th March 2026": 90 countries, the European Union and IFAD; 88 had endorsed it "as on 21 February, 2026"
  (https://www.pib.gov.in/PressReleasePage.aspx?PRID=2232005, 24 February 2026). Seven "chakras", among them
  Democratizing AI Resources, Secure & Trusted AI and Human Capital Development. ThePrint (21 February 2026,
  https://theprint.in/tech/ai-summit-ends-with-88-nations-adopting-new-delhi-declaration-calls-for-cooperation-sovereignty/2860446/)
  gives the summit as 16-20 February with the expo; the course follows the PIB dates.
- IDAIS, the International Dialogues on AI Safety, Beijing, 10-11 March 2024, https://far.ai/post/2024-03-idais-beijing/
  and the consensus statement as copied by AGORA, https://agora.eto.tech/instrument/1195 ("non-exhaustive"): red lines on
  autonomous replication or improvement ("No AI system should be able to copy or improve itself without explicit human
  approval and assistance."), power seeking, assisting weapon development, cyberattacks and deception; among the
  scientists Yoshua Bengio, Geoffrey Hinton and Andrew Yao.
- Global Call for AI Red Lines, https://red-lines.ai/ and https://en.wikipedia.org/wiki/Global_call_for_AI_red_lines: an
  open letter of 22 September 2025, announced at the opening of the high-level week of the 80th UN General Assembly;
  "We urge governments to reach an international agreement on red lines for AI" ... "by the end of 2026"; signed at
  launch by more than 200 people, among them 10 Nobel Prize winners, and now by "300+ prominent figures" and "90+
  organizations"; the letter names no list of red lines of its own. Days later, at the United Nations (the Security
  Council in the Wikipedia article, the General Assembly in the title of its source, NBC News, 27 September 2025),
  Michael Kratsios, director of the White House Office of Science and Technology Policy, said: "We totally reject all
  efforts by international bodies to assert centralized control and global governance of AI."

None of the declarations binds the countries that sign it. The pictures show the learner's names with html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-ai-summits"
LANGS = ("en", "nl")

# The signatories of five declarations, as the official lists give them, with short names.
BLETCHLEY = frozenset([
    "Australia", "Brazil", "Canada", "Chile", "China", "European Union", "France", "Germany", "India", "Indonesia",
    "Ireland", "Israel", "Italy", "Japan", "Kenya", "Saudi Arabia", "Netherlands", "Nigeria", "Philippines",
    "South Korea", "Rwanda", "Singapore", "Spain", "Switzerland", "Türkiye", "Ukraine", "United Arab Emirates",
    "United Kingdom", "United States",
])
SEOUL_LEADERS = frozenset([
    "Australia", "Canada", "European Union", "France", "Germany", "Italy", "Japan", "South Korea", "Singapore",
    "United Kingdom", "United States",
])
SEOUL = frozenset([   # the ministerial statement of 22 May 2024
    "Australia", "Canada", "Chile", "France", "Germany", "India", "Indonesia", "Israel", "Italy", "Japan", "Kenya",
    "Mexico", "Netherlands", "Nigeria", "New Zealand", "Philippines", "South Korea", "Rwanda", "Saudi Arabia",
    "Singapore", "Spain", "Switzerland", "Türkiye", "Ukraine", "United Arab Emirates", "United Kingdom",
    "United States", "European Union",
])
PARIS = frozenset([
    "Armenia", "Australia", "Austria", "Belgium", "Brazil", "Bulgaria", "Cambodia", "Canada", "Chile", "China",
    "Colombia", "Côte d'Ivoire", "Croatia", "Cyprus", "Czech Republic", "Denmark", "Djibouti", "Egypt", "Estonia",
    "Finland", "France", "Germany", "Greece", "Hungary", "Iceland", "India", "Indonesia", "Ireland", "Italy", "Japan",
    "Kazakhstan", "Kenya", "Latvia", "Liechtenstein", "Lithuania", "Luxembourg", "Malta", "Mexico", "Moldova",
    "Monaco", "Morocco", "Netherlands", "New Zealand", "Nigeria", "Norway", "Peru", "Poland", "Portugal",
    "South Korea", "Romania", "Rwanda", "Senegal", "Serbia", "Singapore", "Slovakia", "Slovenia", "Spain", "Sweden",
    "Switzerland", "Thailand", "Ukraine", "Uruguay", "Zimbabwe", "African Union Commission", "European Union",
])
NEW_DELHI = frozenset([   # as of 5 March 2026
    "Albania", "Armenia", "Australia", "Austria", "Bangladesh", "Belgium", "Bhutan", "Bolivia", "Botswana", "Brazil",
    "Bulgaria", "Cambodia", "Canada", "Chile", "China", "Croatia", "Colombia", "Costa Rica", "Cuba", "Cyprus",
    "Czech Republic", "Denmark", "Egypt", "Estonia", "Ethiopia", "Fiji", "Finland", "France", "Gambia", "Germany",
    "Greece", "Guatemala", "Guyana", "Hungary", "Iceland", "India", "Indonesia", "Iran", "Ireland", "Israel", "Italy",
    "Japan", "Kazakhstan", "Kenya", "Kyrgyzstan", "Latvia", "Liechtenstein", "Lithuania", "Luxembourg", "Maldives",
    "Malta", "Mauritius", "Mexico", "Morocco", "Mozambique", "Myanmar", "Nepal", "Netherlands", "New Zealand",
    "Norway", "Oman", "Paraguay", "Peru", "Philippines", "Poland", "Portugal", "Romania", "Russia", "Rwanda",
    "Saudi Arabia", "Senegal", "Serbia", "Seychelles", "Singapore", "Slovakia", "Slovenia", "South Korea", "Spain",
    "Sri Lanka", "Suriname", "Sweden", "Switzerland", "Tajikistan", "Tanzania", "Trinidad and Tobago",
    "United Arab Emirates", "Ukraine", "United Kingdom", "United States", "Uzbekistan", "European Union", "IFAD",
])
ORGANIZATIONS = frozenset(["European Union", "African Union Commission", "IFAD"])
# the four summits, in order, with the declaration the lesson follows for each
SUMMITS = [("Bletchley Park", "BLETCHLEY", BLETCHLEY), ("Seoul", "SEOUL", SEOUL), ("Paris", "PARIS", PARIS),
           ("New Delhi", "NEW_DELHI", NEW_DELHI)]
LATER = [("SEOUL", SEOUL), ("PARIS", PARIS), ("NEW_DELHI", NEW_DELHI)]   # the declarations after Bletchley


def dropped(before, after):
    return before - after


def everywhere(declarations):
    common = set(declarations[0])
    for declaration in declarations[1:]:
        common = common & declaration
    return common


def came_back(first, middle, last):
    return (first - middle) & last


def countries(signed) -> int:
    """How many countries signed, without the organizations."""
    return len(set(signed) - ORGANIZATIONS)


def numbers() -> dict:
    """The numbers and names the text uses, worked out from the lists."""
    four = [s for _, _, s in SUMMITS]
    return {
        "sizes": {name: len(s) for name, _, s in SUMMITS} | {"Seoul leaders": len(SEOUL_LEADERS)},
        "countries": {name: countries(s) for name, _, s in SUMMITS} | {"Seoul leaders": countries(SEOUL_LEADERS)},
        "bletchley_paris": sorted(dropped(BLETCHLEY, PARIS)),
        "bletchley_seoul": sorted(dropped(BLETCHLEY, SEOUL)),
        "joined_seoul": sorted(dropped(SEOUL, BLETCHLEY)),
        "bletchley_delhi": sorted(dropped(BLETCHLEY, NEW_DELHI)),
        "paris_delhi": sorted(dropped(PARIS, NEW_DELHI)),
        "leaders_paris": sorted(everywhere([SEOUL_LEADERS, PARIS])),
        "steps": [len(everywhere(four[:k])) for k in range(1, 5)],
        "all_four": sorted(everywhere(four)),
        "came_back": sorted(came_back(BLETCHLEY, PARIS, NEW_DELHI)),
        "came_back_seoul": sorted(came_back(BLETCHLEY, SEOUL, PARIS)),
        "both": len(BLETCHLEY & PARIS),
        "either": len(BLETCHLEY | PARIS),
        "anywhere": len(BLETCHLEY | SEOUL_LEADERS | SEOUL | PARIS | NEW_DELHI),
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
        "title": "AI summits and red lines, 2023 to 2026",
        "caption": "Four summits, each with a declaration, and two calls",
        "summits": [("Bletchley Park", "Nov 2023", ["AI Safety", "Summit"], "with US, China"),
                    ("Seoul", "May 2024", ["AI Seoul", "Summit"], "without China"),
                    ("Paris", "Feb 2025", ["AI Action", "Summit"], "without US, UK"),
                    ("New Delhi", "Feb 2026", ["AI Impact", "Summit"], "with US, China")],
        "signed": "signed",
        "focus": "the focus moves from safety to action and impact",
        "calls": [("IDAIS, Beijing", ["March 2024", "scientists name", "five red lines"]),
                  ("Global Call", ["UN, September 2025", "agree red lines", "by the end of 2026"])],
        "alt": "A timeline of AI summits and red lines, 2023 to 2026. Four summits, each with the number of signatories "
               "of its declaration: Bletchley Park, November 2023, AI Safety Summit, 29, with the United States and "
               "China; Seoul, May 2024, AI Seoul Summit, 28 for the ministerial statement, without China; Paris, "
               "February 2025, AI Action Summit, 65, without the United States and the United Kingdom; New Delhi, "
               "February 2026, AI Impact Summit, 92, with the United States and China. The focus moves from safety to "
               "action and impact. Below the line: IDAIS in Beijing, March 2024, where scientists name five red "
               "lines, and the Global Call at the UN, September 2025, which asks governments to agree red lines by "
               "the end of 2026.",
    },
    "nl": {
        "title": "AI-toppen en rode lijnen, 2023 tot 2026",
        "caption": "Vier toppen, elk met een verklaring, en twee oproepen",
        "summits": [("Bletchley Park", "nov 2023", ["AI Safety", "Summit"], "met VS, China"),
                    ("Seoul", "mei 2024", ["AI Seoul", "Summit"], "zonder China"),
                    ("Parijs", "feb 2025", ["AI Action", "Summit"], "zonder VS, VK"),
                    ("New Delhi", "feb 2026", ["AI Impact", "Summit"], "met VS, China")],
        "signed": "getekend",
        "focus": "de nadruk verschuift van veiligheid naar handelen en impact",
        "calls": [("IDAIS, Beijing", ["maart 2024", "vijf rode lijnen", "van wetenschappers"]),
                  ("Global Call", ["VN, september 2025", "rode lijnen eind", "2026 afspreken"])],
        "alt": "Een tijdlijn van AI-toppen en rode lijnen, 2023 tot 2026. Vier toppen, elk met het aantal "
               "ondertekenaars van de verklaring: Bletchley Park, november 2023, AI Safety Summit, 29, met de "
               "Verenigde Staten en China; Seoul, mei 2024, AI Seoul Summit, 28 voor de ministeriële verklaring, zonder "
               "China; Parijs, februari 2025, AI Action Summit, 65, zonder de Verenigde Staten en het Verenigd "
               "Koninkrijk; New Delhi, februari 2026, AI Impact Summit, 92, met de Verenigde Staten en China. De "
               "nadruk verschuift van veiligheid naar handelen en impact. Onder de lijn: IDAIS in Beijing, maart 2024, "
               "met vijf rode lijnen van wetenschappers, en de Global Call bij de VN, september 2025, met de oproep "
               "om eind 2026 rode lijnen af te spreken.",
    },
}

_IX0, _IW, _ISTEP = 9.0, 74.0, 77.0   # the boxes of the summits: left side of the first, width, step
_ITOP = 40.0                         # the top of the boxes


def idea_picture(lang: str) -> str:
    """The four summits as boxes along a line, each with its date, name, number of signatories and who was missing;
    under the line, the two calls for red lines at their place in time. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    box_h = 104.0
    axis = _ITOP + box_h + 12
    for k, ((city, when, name, note), (_, _, signed)) in enumerate(zip(w["summits"], SUMMITS)):
        x = _IX0 + k * _ISTEP
        mid = x + _IW / 2
        parts += [_rect(x, _ITOP, _IW, box_h, "var(--ea-inset)", ink3, rx=4),
                  _t(mid, _ITOP + 14, city, 9, 700, ink, "middle"),
                  _t(mid, _ITOP + 26, when, 8.5, 500, ink2, "middle"),
                  _t(mid, _ITOP + 39, name[0], 8.5, 500, ink2, "middle"),
                  _t(mid, _ITOP + 49, name[1], 8.5, 500, ink2, "middle"),
                  _t(mid, _ITOP + 72, str(len(signed)), 17, 700, ink, "middle"),
                  _t(mid, _ITOP + 83, w["signed"], 8, 500, ink2, "middle"),
                  _t(mid, _ITOP + 97, note, 8, 500, ink3, "middle"),
                  _line(mid, _ITOP + box_h, mid, axis, ink3, 1),
                  f'<circle cx="{mid:.1f}" cy="{axis:.1f}" r="3" style="fill:{ink}"/>']
    parts.append(_line(_IX0, axis, _IX0 + 3 * _ISTEP + _IW, axis, ink2, 1.4))
    top = axis + 24
    for k, (head, lines) in enumerate(w["calls"]):
        at = _IX0 + (k * 2) * _ISTEP + _IW + 1.5   # between the first two summits, and between the last two
        x = at - 60
        parts += [_line(at, axis, at, top, ink3, 1),
                  _rect(x, top, 120, 52, "var(--ea-page)", ink2, rx=4),
                  _t(at, top + 13, head, 9, 700, ink, "middle")]
        for j, line in enumerate(lines):
            parts.append(_t(at, top + 25 + 10 * j, line, 8.5, 500, ink2, "middle"))
    # the focus under the line, on a strip of page so that the lines to the calls pass behind it
    parts += [_rect(40, axis + 5, 250, 12, "var(--ea-page)", rx=0),
              _t(165, axis + 14, w["focus"], 8.5, 500, ink2, "middle")]
    return _svg(top + 58, w["alt"], parts)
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
        "dropped": {
            "title": "Your dropped, after Bletchley",
            "intro": "A row for each name of `C.BLETCHLEY` that skips a later declaration, by your `dropped` or by "
                     "the course. A filled cell: your `dropped(C.BLETCHLEY, …)` gives the name for the declaration at "
                     "the top of its column.",
            "none": "Here comes a row for each name that skips a later declaration, once `dropped(before, after)` "
                    "gives back a set of names.",
            "right": "Right: Brazil, China and Ireland skip Seoul's ministerial statement, seven names skip Paris, "
                     "among them the United States and the United Kingdom, and in New Delhi only Nigeria and Türkiye "
                     "are missing.",
            "off": "The rows with a dashed line differ from what the course gives: the names in the first set that "
                   "the second set lacks.",
            "elsewhere": "Right for Bletchley, but not for the other cases of the check. Does your function use "
                         "`before` and `after`, and not fixed sets?",
            "reversed": "Your sets hold names of the later declaration that were not at Bletchley. From which of the "
                        "two sets should the names come?",
            "both": "Your sets hold the names that signed both declarations. Which names are in `before` but not in "
                    "`after`?",
            "either": "Your sets hold every name of the two declarations together. Which names are in `before` but "
                      "not in `after`?",
            "columns": ["Seoul", "Paris", "New Delhi"],
            "number": "number of names",
            "others": "names of Bletchley in none of your sets: {n}",
            "more": "+{n} more names of yours",
            "nowhere": "in none",
        },
        "everywhere": {
            "title": "Your everywhere, summit by summit",
            "intro": "A bar for each step: the names your `everywhere` gives for the first declaration, then for the "
                     "first two, and so on. Under each bar, the names that drop out at that step; below, the names "
                     "left after all four.",
            "none": "Here come the steps, once `everywhere(declarations)` gives back a set of names.",
            "right": "Right: of the 29 names at Bletchley, 18 signed every declaration up to New Delhi. Paris costs "
                     "the most: seven names, among them the United States and the United Kingdom.",
            "off": "The rows with a dashed line differ from what the course gives: the names in every declaration up "
                   "to that step.",
            "elsewhere": "Right for the four summits, but not for the other cases of the check. Does your function "
                         "use `declarations`, and not fixed sets?",
            "last": "Your function keeps the names of the first declaration that are in the last one too, and "
                    "forgets the ones in between. Does `common` carry what it kept from one round of the loop to the "
                    "next?",
            "union": "Your bars grow: your function adds the names of each declaration. Which names are left when "
                     "you keep only the shared ones?",
            "minus": "Your function takes the names of each later declaration away from the first one. Which names "
                     "are in all of them?",
            "steps": ["Bletchley", "+ Seoul", "+ Paris", "+ New Delhi"],
            "out": "out: {names}",
            "in": "in: {names}",
            "left": "in all four, by your function: {n}",
            "more": "+{n} more",
        },
        "came_back": {
            "title": "Your came_back, in two rounds",
            "intro": "A row for each name that skips the middle declaration, by the course or by your `came_back`. "
                     "A filled dot: signed that declaration. A filled dot under your set: your function gives the "
                     "name.",
            "none": "Here come the rows, once `came_back(first, middle, last)` gives back a set of names.",
            "right": "Right: six of the seven names that skip Paris sign again in New Delhi, the United States and "
                     "the United Kingdom among them; only Türkiye stays away. Brazil, China and Ireland skip Seoul's "
                     "statement and sign in Paris.",
            "off": "The rows with a dashed line differ from what the course gives: the names in the first set, not "
                   "in the middle one, and back in the last.",
            "elsewhere": "Right for these two rounds, but not for the other cases of the check. Does your function "
                         "use `first`, `middle` and `last`, and not fixed sets?",
            "skipped": "Your set also holds names that skip the middle declaration and stay away, such as Türkiye. "
                       "Which of those names are in `last`?",
            "all_three": "Your set holds the names that signed all three. Which names skipped the middle one?",
            "union": "Your set also holds every name of the last declaration. Which names skipped the middle one and "
                     "are in `last` as well?",
            "cities": {"BLETCHLEY": "Bletchley", "SEOUL": "Seoul", "PARIS": "Paris", "NEW_DELHI": "New Delhi"},
            "yours_col": "your set",
            "count": "your set: {n} names",
            "more": "+{n} more names of yours",
        },
        "yours": {"dropped": "yours: dropped", "everywhere": "yours: everywhere", "came_back": "yours: came_back"},
        "alt": {"dropped": "Your dropped after Bletchley, name by name: {rows}.",
                "everywhere": "Your everywhere, step by step: {rows}.",
                "came_back": "Your came_back in two rounds: {rows}."},
    },
    "nl": {
        "dropped": {
            "title": "Je dropped, na Bletchley",
            "intro": "Een rij per naam van `C.BLETCHLEY` zonder handtekening onder een latere verklaring, volgens je "
                     "`dropped` of volgens de course. Een gevuld vak: je `dropped(C.BLETCHLEY, …)` geeft de naam voor "
                     "de verklaring boven de kolom.",
            "none": "Hier komt een rij per naam zonder handtekening onder een latere verklaring, zodra "
                    "`dropped(before, after)` een set met namen teruggeeft.",
            "right": "Goed: Brazilië, China en Ierland ontbreken onder de ministeriële verklaring van Seoul, zeven "
                     "namen ontbreken in Parijs, onder andere de Verenigde Staten en het Verenigd Koninkrijk, en in "
                     "New Delhi ontbreken alleen Nigeria en Turkije.",
            "off": "De rijen met een streepjeslijn wijken af van de uitkomst van de course: de namen in de eerste set "
                   "en niet in de tweede set.",
            "elsewhere": "Goed voor Bletchley, maar niet voor de andere gevallen van de check. Gebruikt je functie "
                         "`before` en `after`, en geen vaste sets?",
            "reversed": "Je sets bevatten namen uit de latere verklaring zonder handtekening in Bletchley. Uit welke "
                        "van de twee sets moeten de namen komen?",
            "both": "Je sets bevatten de namen onder allebei de verklaringen. Welke namen staan in `before` en niet "
                    "in `after`?",
            "either": "Je sets bevatten alle namen van de twee verklaringen samen. Welke namen staan in `before` en "
                      "niet in `after`?",
            "columns": ["Seoul", "Parijs", "New Delhi"],
            "number": "aantal namen",
            "others": "namen van Bletchley in geen van je sets: {n}",
            "more": "nog {n} namen uit je sets",
            "nowhere": "nergens",
        },
        "everywhere": {
            "title": "Je everywhere, top voor top",
            "intro": "Een balk per stap: de namen uit je `everywhere` voor de eerste verklaring, daarna voor de "
                     "eerste twee, enzovoort. Onder elke balk staan de afvallers van deze stap; onderaan de namen in "
                     "alle vier de verklaringen.",
            "none": "Hier komen de stappen, zodra `everywhere(declarations)` een set met namen teruggeeft.",
            "right": "Goed: van de 29 namen in Bletchley tekenden 18 elke verklaring tot en met New Delhi. Parijs "
                     "kost de meeste namen: zeven, onder andere de Verenigde Staten en het Verenigd Koninkrijk.",
            "off": "De rijen met een streepjeslijn wijken af van de uitkomst van de course: de namen in elke "
                   "verklaring tot en met deze stap.",
            "elsewhere": "Goed voor de vier toppen, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `declarations`, en geen vaste sets?",
            "last": "Je functie houdt de namen van de eerste verklaring over met een plek in de laatste, en vergeet "
                    "de verklaringen ertussen. Neemt `common` het resultaat van de vorige ronde van de loop mee naar "
                    "de volgende?",
            "union": "Je balken groeien: je functie voegt de namen van elke verklaring toe. Welke namen blijven over "
                     "als je alleen de gedeelde namen houdt?",
            "minus": "Je functie haalt de namen van elke latere verklaring weg uit de eerste. Welke namen staan in "
                     "allemaal?",
            "steps": ["Bletchley", "+ Seoul", "+ Parijs", "+ New Delhi"],
            "out": "eruit: {names}",
            "in": "erbij: {names}",
            "left": "in alle vier, volgens je functie: {n}",
            "more": "nog {n}",
        },
        "came_back": {
            "title": "Je came_back, in twee rondes",
            "intro": "Een rij per naam zonder handtekening onder de middelste verklaring, volgens de course of "
                     "volgens je `came_back`. Een gevulde stip: getekend. Een gevulde stip onder jouw set: je functie "
                     "geeft de naam.",
            "none": "Hier komen de rijen, zodra `came_back(first, middle, last)` een set met namen teruggeeft.",
            "right": "Goed: zes van de zeven afwezigen in Parijs tekenen weer in New Delhi, onder andere de Verenigde "
                     "Staten en het Verenigd Koninkrijk; alleen Turkije blijft weg. Brazilië, China en Ierland "
                     "ontbreken onder de verklaring van Seoul en tekenen in Parijs.",
            "off": "De rijen met een streepjeslijn wijken af van de uitkomst van de course: de namen in de eerste "
                   "set, niet in de middelste, en weer in de laatste.",
            "elsewhere": "Goed voor deze twee rondes, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `first`, `middle` en `last`, en geen vaste sets?",
            "skipped": "Je set bevat ook namen zonder terugkeer na de middelste verklaring, zoals Turkije. Welke van "
                       "deze namen staan in `last`?",
            "all_three": "Je set bevat de namen onder alle drie de verklaringen. Welke namen ontbreken onder de "
                         "middelste?",
            "union": "Je set bevat ook alle namen van de laatste verklaring. Welke namen ontbreken onder de middelste "
                     "en staan ook in `last`?",
            "cities": {"BLETCHLEY": "Bletchley", "SEOUL": "Seoul", "PARIS": "Parijs", "NEW_DELHI": "New Delhi"},
            "yours_col": "jouw set",
            "count": "jouw set: {n} namen",
            "more": "nog {n} namen uit je set",
        },
        "yours": {"dropped": "jouw dropped", "everywhere": "jouw everywhere", "came_back": "jouw came_back"},
        "alt": {"dropped": "Je dropped na Bletchley, naam voor naam: {rows}.",
                "everywhere": "Je everywhere, stap voor stap: {rows}.",
                "came_back": "Je came_back in twee rondes: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"
_SHOWN = 8   # the most names a message writes out


def _members(v) -> list | None:
    """The learner's names as a list: a set, list or tuple of pieces of text; None for anything else."""
    if isinstance(v, (set, frozenset, list, tuple)) and all(isinstance(x, str) for x in v):
        return list(v)
    return None


def _same(a, b) -> bool:
    """The same names in any container: a set, a list or a tuple, each name once; anything else compares as a
    value."""
    na, nb = _members(a), _members(b)
    if na is not None and nb is not None:
        return len(na) == len(set(na)) and set(na) == set(nb)
    return check.same_value(a, b)


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a set by its names from A to Z, a list or tuple in
    its own order, both cut after a few names."""
    names = _members(v)
    if names is None:
        text_ = check._as_value(v)
        return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"
    if isinstance(v, (set, frozenset)):
        names, open_, close = sorted(names), "{", "}"
    elif isinstance(v, tuple):
        open_, close = "(", ")"
    else:
        open_, close = "[", "]"
    if not names:
        return "`set()`" if open_ == "{" else f"`{open_}{close}`"
    inner = ", ".join(check._as_code(n) for n in names[:_SHOWN])
    if len(names) <= _SHOWN:
        return f"`{open_}{inner}{close}`"
    return {"en": f"`{open_}{inner}, …{close}` ({len(names)} names in all)",
            "nl": f"`{open_}{inner}, …{close}` ({len(names)} namen in totaal)"}


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(_same(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _wrap(text_: str, width: int = 64, lines: int = 2) -> list:
    """text_ in lines of at most `width` characters, broken at spaces; at most `lines` lines, the last one cut with
    an ellipsis when more is left."""
    out, line = [], ""
    for word in text_.split(" "):
        if line and len(line) + 1 + len(word) > width:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}" if line else word
    out.append(line)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1][:width - 1] + "…"
    return out


def _dot(x: float, y: float, filled: bool, color: str = "var(--ea-ink-2)", r: float = 3.0) -> str:
    style = f"fill:{color};stroke:{color}" if filled else "fill:none;stroke:var(--ea-ink-3)"
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="{style};stroke-width:1"/>'


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


_DCOL = (166.0, 228.0, 290.0)   # the picture of dropped: the middle of each column
_DY0, _DROW, _DMAX = 44.0, 13.0, 13   # the first row, the height of a row, the most rows


def dropped_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["dropped"]
    fn = _fn(seen)
    got = []
    for _, later in LATER:
        names = None if fn is None else _members(_call(lambda later=later: fn(set(BLETCHLEY), set(later))))
        if names is None:
            return _none(w)
        got.append(set(names))
    want = [BLETCHLEY - later for _, later in LATER]
    rows: list = []
    for wanted in want:   # first the names that skip Seoul, then Paris, then New Delhi
        rows += sorted(wanted - set(rows))
    extra = sorted(set().union(*got) - set(rows))
    room = max(_DMAX - len(rows), 0)
    rows += extra[:room]
    more = len(extra) - room
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    parts = [_t(322, 12, words_["yours"]["dropped"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    for k, x in enumerate(_DCOL):
        parts.append(_t(x, _DY0 - 8, w["columns"][k], 9, 700, ink2, "middle"))
    alt_rows = []
    for i, name in enumerate(rows):
        y = _DY0 + i * _DROW
        row_right = all((name in g) == (name in wanted) for g, wanted in zip(got, want))
        parts.append(_t(8, y + 9, name, 8.5, 500, ink2 if row_right else loss))
        for k, x in enumerate(_DCOL):
            mine, should = name in got[k], name in want[k]
            if mine:
                parts.append(_rect(x - 20, y + 2, 40, 9, "var(--ea-pred-wash)" if should else "var(--ea-loss-wash)",
                                   pred if should else loss, rx=2))
            elif should:
                parts.append(_rect(x - 20, y + 2, 40, 9, "none", loss, "2 1.5", rx=2))
            else:
                parts.append(f'<circle cx="{x:.1f}" cy="{y + 6.5:.1f}" r="1.3" style="fill:{ink3}"/>')
        if not row_right:
            parts.append(_rect(4, y, 322, _DROW, "none", ink, "2 1.5", rx=3))
        skipped = [w["columns"][k] for k in range(3) if name in got[k]]
        alt_rows.append(f"{name}: {', '.join(skipped) if skipped else w['nowhere']}")
    y = _DY0 + len(rows) * _DROW
    if more > 0:
        parts.append(_t(8, y + 9, w["more"].format(n=more), 8.5, 500, loss))
        y += _DROW
    y += 5
    parts += [_line(8, y, 322, y, ink3, 0.8), _t(8, y + 14, w["number"], 9, 700, ink2)]
    for k, x in enumerate(_DCOL):
        parts.append(_t(x, y + 14, str(len(got[k])), 10.5, 700, _PRED_TEXT if got[k] == want[k] else loss,
                        "middle"))
    parts.append(_t(8, y + 31, w["others"].format(n=len(BLETCHLEY - set().union(*got))), 8.5, 500, ink2))
    if off:
        if all(g == set(later) - BLETCHLEY for g, (_, later) in zip(got, LATER)):
            note = _note(w["reversed"], _LOSS_UI)
        elif all(g == BLETCHLEY & later for g, (_, later) in zip(got, LATER)):
            note = _note(w["both"], _LOSS_UI)
        elif all(g == BLETCHLEY | later for g, (_, later) in zip(got, LATER)):
            note = _note(w["either"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, dropped):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["dropped"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 38, alt, parts) + note, alt=w["title"])


_EX, _EW = 84.0, 200.0   # the picture of everywhere: the left side of the bars, and the width of a bar of 29 names


def everywhere_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["everywhere"]
    fn = _fn(seen)
    four = [s for _, _, s in SUMMITS]
    got = []
    for k in range(1, 5):
        names = None if fn is None else _members(_call(lambda k=k: fn([set(s) for s in four[:k]])))
        if names is None:
            return _none(w)
        got.append(set(names))
    want = [everywhere(four[:k]) for k in range(1, 5)]
    top = max([len(BLETCHLEY)] + [len(g) for g in got])
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    parts = [_t(322, 12, words_["yours"]["everywhere"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    alt_rows = []
    y = 26.0
    for k in range(4):
        right_ = got[k] == want[k]
        color = _PRED_TEXT if right_ else loss
        parts += [_t(8, y + 10, w["steps"][k], 9, 700, ink2),
                  _rect(_EX, y + 2, _EW * len(got[k]) / top, 10, "var(--ea-pred-wash)" if right_ else
                        "var(--ea-loss-wash)", pred if right_ else loss, rx=2),
                  _t(322, y + 11, str(len(got[k])), 10.5, 700, color, "end")]
        lines = []
        if k:
            out = sorted(got[k - 1] - got[k])
            new = sorted(got[k] - got[k - 1])
            if out:
                lines += _wrap(w["out"].format(names=", ".join(out)))
            if new:
                lines += _wrap(w["in"].format(names=", ".join(new)))
        for j, line in enumerate(lines):
            parts.append(_t(_EX, y + 23 + 9.5 * j, line, 8, 500, ink2 if right_ else loss))
        height = 17 + 9.5 * len(lines)
        if not right_:
            parts.append(_rect(4, y - 1, 322, height + 1, "none", ink, "2 1.5", rx=3))
        alt_rows.append(f"{w['steps'][k]}: {len(got[k])}" + (f" ({'; '.join(lines)})" if lines else ""))
        y += height + 4
    y += 4
    last = sorted(got[3])
    parts += [_line(8, y, 322, y, ink3, 0.8),
              _t(8, y + 14, w["left"].format(n=len(last)), 9, 700, _PRED_TEXT if got[3] == want[3] else loss)]
    y += 20
    shown = last[:21]
    for i, name in enumerate(shown):
        col, row = divmod(i, 7)
        parts.append(_t(8 + 106 * col, y + 9 + 10.5 * row, name, 8.5, 500, ink2 if name in want[3] else loss))
    y += 10.5 * min(7, max(len(shown), 1)) + 4
    if len(last) > len(shown):
        parts.append(_t(8, y + 8, w["more"].format(n=len(last) - len(shown)), 8.5, 500, loss))
        y += 12
    if off:
        if all(g == set(four[0]) & four[k] for k, g in enumerate(got)):
            note = _note(w["last"], _LOSS_UI)
        elif all(g == set().union(*four[:k + 1]) for k, g in enumerate(got)):
            note = _note(w["union"], _LOSS_UI)
        elif all(g == set(four[0]).difference(*four[1:k + 1]) for k, g in enumerate(got)):
            note = _note(w["minus"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, everywhere):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["everywhere"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 4, alt, parts) + note, alt=w["title"])


_ROUNDS = [("BLETCHLEY", "PARIS", "NEW_DELHI"), ("BLETCHLEY", "SEOUL", "PARIS")]   # the two rounds of came_back
_BY_NAME = {"BLETCHLEY": BLETCHLEY, "SEOUL": SEOUL, "PARIS": PARIS, "NEW_DELHI": NEW_DELHI}
_CCOL = (160.0, 206.0, 252.0, 300.0)   # the picture of came_back: first, middle, last, and the learner's set
_CROW, _CMAX = 12.0, 10                # the height of a row, the most rows per round


def came_back_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["came_back"]
    fn = _fn(seen)
    sets = [[_BY_NAME[n] for n in names] for names in _ROUNDS]
    got = []
    for a, b, c in sets:
        names = None if fn is None else _members(_call(lambda a=a, b=b, c=c: fn(set(a), set(b), set(c))))
        if names is None:
            return _none(w)
        got.append(set(names))
    want = [came_back(a, b, c) for a, b, c in sets]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    parts = [_t(322, 12, words_["yours"]["came_back"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    alt_rows = []
    y = 30.0
    for (a, b, c), names, mine, wanted in zip(sets, _ROUNDS, got, want):
        parts.append(_t(8, y, f"came_back({', '.join('C.' + n for n in names)})", 8.5, 700, ink, font=_MONO))
        for x, head in zip(_CCOL, [w["cities"][n] for n in names] + [w["yours_col"]]):
            parts.append(_t(x, y + 13, head, 8, 700, ink2, "middle"))
        rows = sorted(a - b)
        extra = sorted(mine - set(rows))
        room = max(_CMAX - len(rows), 0)
        rows += extra[:room]
        y += 18
        for name in rows:
            ok = (name in mine) == (name in wanted)
            parts.append(_t(8, y + 8.5, name, 8.5, 500, ink2 if ok else loss))
            for x, signed in zip(_CCOL, (name in a, name in b, name in c)):
                parts.append(_dot(x, y + 5.5, signed))
            if name in mine:
                parts.append(_dot(_CCOL[3], y + 5.5, True, pred if ok else loss, 3.5))
            elif not ok:
                parts.append(f'<circle cx="{_CCOL[3]:.1f}" cy="{y + 5.5:.1f}" r="3.5" style="fill:none;'
                             f'stroke:{loss};stroke-width:1;stroke-dasharray:2 1.5"/>')
            else:
                parts.append(_dot(_CCOL[3], y + 5.5, False, r=3.5))
            if not ok:
                parts.append(_rect(4, y - 0.5, 322, _CROW, "none", ink, "2 1.5", rx=3))
            y += _CROW
        if len(extra) > room:
            parts.append(_t(8, y + 8.5, w["more"].format(n=len(extra) - room), 8.5, 500, loss))
            y += _CROW
        parts.append(_t(322, y + 10, w["count"].format(n=len(mine)), 9, 700,
                        _PRED_TEXT if mine == wanted else loss, "end"))
        alt_rows.append(f"came_back({', '.join('C.' + n for n in names)}): "
                        f"{', '.join(sorted(mine)) if mine else 'set()'}")
        y += 26
    if off:
        if all(g == a - b for g, (a, b, c) in zip(got, sets)):
            note = _note(w["skipped"], _LOSS_UI)
        elif all(g == a & b & c for g, (a, b, c) in zip(got, sets)):
            note = _note(w["all_three"], _LOSS_UI)
        elif all(g == (a - b) | c for g, (a, b, c) in zip(got, sets)):
            note = _note(w["union"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, came_back):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["came_back"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y - 10, alt, parts) + note, alt=w["title"])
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
    """A set of the lesson's, written in the check's messages by its name, such as C.BLETCHLEY; the learner's
    function gets its own copy, as a plain set."""

    def __init__(self, members, name: str):
        self.members, self.name = frozenset(members), name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return set(self.members)


_B = Named(BLETCHLEY, "C.BLETCHLEY")
_SL = Named(SEOUL_LEADERS, "C.SEOUL_LEADERS")
_S = Named(SEOUL, "C.SEOUL")
_P = Named(PARIS, "C.PARIS")
_D = Named(NEW_DELHI, "C.NEW_DELHI")
_CKP = Named(["Chile", "Kenya", "Peru"], '{"Chile", "Kenya", "Peru"}')
_K = Named(["Kenya"], '{"Kenya"}')
_KP = Named(["Kenya", "Peru"], '{"Kenya", "Peru"}')
_CP = Named(["Chile", "Peru"], '{"Chile", "Peru"}')
_MP = Named(["Mexico", "Peru"], '{"Mexico", "Peru"}')


# exercise 1: dropped, the names that signed the first declaration but not the second
def _dr(fill: str) -> str:
    return f"def dropped(before, after):\n    return {fill}\n"


_DR_START = _dr("...")
_DR = _dr("before - after")
_DR_RETURN = "    return before - after\n"
_DR_REVERSED = _dr("after - before")
_DR_BOTH = _dr("before & after")
_DR_EITHER = _dr("before | after")
_DR_LENGTHS = _dr("len(before) - len(after)")
_DR_QUOTED = _dr('before - "after"')
_DR_LISTS = _dr("sorted(before) - sorted(after)")
_DR_CUT = _dr("set(sorted(before - after)[:7])")


# exercise 2: everywhere, the names in every declaration of a list
def _ev(fill: str) -> str:
    return (f"def everywhere(declarations):\n    common = set(declarations[0])\n"
            f"    for declaration in declarations[1:]:\n        common = {fill}\n    return common\n")


_EV_START = _ev("...")
_EV = _ev("common & declaration")
_EV_FIRST = _ev("set(declarations[0]) & declaration")
_EV_UNION = _ev("common | declaration")
_EV_MINUS = _ev("common - declaration")
_EV_REPLACE = _ev("declaration")
_EV_QUOTED = _ev('common & "declaration"')


# exercise 3: came_back, the names in the first declaration, not in the middle one, and in the last one again
def _cb(fill: str) -> str:
    return f"def came_back(first, middle, last):\n    return {fill}\n"


_CB_START = _cb("...")
_CB = _cb("(first - middle) & last")
_CB_RETURN = "    return (first - middle) & last\n"
_CB_SKIPPED = _cb("first - middle")
_CB_ALL = _cb("(first & middle) & last")
_CB_UNION = _cb("(first - middle) | last")
_CB_GONE = _cb("first - middle - last")
_CB_QUOTED = _cb('(first - middle) & "last"')

# The visible cases of dropped both start from Bletchley. The visible cases of everywhere have one and two
# declarations, so that keeping only what the first and the last share gives the same; the hidden cases have three and
# four. The visible cases of came_back are rounds in which every name that skipped the middle declaration came back,
# so that leaving out `last` gives the same; in the hidden cases, Türkiye or others stay away.


def _text_operand(e: BaseException) -> bool:
    """A TypeError from combining a set with a piece of text, such as "after" in quotes."""
    return isinstance(e, TypeError) and "unsupported operand" in str(e) and "'str'" in str(e)


def _list_operand(e: BaseException) -> bool:
    """A TypeError from taking one list away from another."""
    return isinstance(e, TypeError) and "unsupported operand" in str(e) and "'list'" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _quoted(name: str) -> Mistake:
    return Mistake("quoted", error=_text_operand,
                   en=f"With `{{call}}`, your function stops with a `TypeError`: with quotes, `\"{name}\"` is a piece "
                      f"of text, and Python cannot combine a set with a piece of text. How do you use the set in "
                      f"`{name}`?",
                   nl=f"Met `{{call}}` stopt je functie met een `TypeError`: met aanhalingstekens is `\"{name}\"` een "
                      f"stuk tekst, en Python kan een set niet met een stuk tekst combineren. Hoe gebruik je de set in "
                      f"`{name}`?")


EXERCISES = {
    "dropped": FunctionBox(
        name="dropped",
        function="dropped",
        start=_DR_START,
        solution=_DR,
        visible=[(_B, _P), (_B, _S)],
        hidden=[(_B, _D), (_P, _D), (_SL, _B), (_D, _D), (_S, _B), (_CKP, _K)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=dropped_picture,
        mistakes=[
            _quoted("after"),
            Mistake("lists", error=_list_operand,
                    en="With `{call}`, your function stops with a `TypeError`: `-` works on two sets, and your "
                       "function uses it on two lists. What happens when you leave `before` and `after` as sets?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `-` werkt op twee sets, en je functie "
                       "gebruikt het teken op twee lijsten. Wat gebeurt er als je `before` en `after` als sets laat?"),
            Mistake("reversed", wrong=_DR_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the names in `after` "
                       "that are missing from `before`, the newcomers. From which set should the names come?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de namen in `after` zonder "
                       "plek in `before`, de nieuwkomers. Uit welke set moeten de namen komen?"),
            Mistake("both", wrong=_DR_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the names in both sets, "
                       "the ones that stayed. Which names of `before` are missing from `after`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de namen in allebei de sets, "
                       "de blijvers. Welke namen van `before` ontbreken in `after`?"),
            Mistake("either", wrong=_DR_EITHER,
                    en="`{call}` gives {got}, and it should give {want}: your function gives every name of the two "
                       "sets together. Which names of `before` are missing from `after`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft alle namen van de twee sets "
                       "samen. Welke namen van `before` ontbreken in `after`?"),
            Mistake("lengths", wrong=_DR_LENGTHS,
                    en="`{call}` gives {got}, and it should give {want}: your function subtracts the numbers of "
                       "names, and the check asks for the names themselves. What does `-` give for two sets?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie trekt de aantallen namen van elkaar "
                       "af, en de check vraagt om de namen zelf. Wat geeft `-` bij twee sets?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the set of the names in `before` that are missing from `after`.",
                      "nl": "Vervang de `...` door de set van de namen in `before` zonder plek in `after`."},
            "arguments": _args_text("before, after", {"en": "two sets of names", "nl": "twee sets met namen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function keep the names of "
                            "`before` that are missing from `after`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt je functie de namen van `before` "
                            "over zonder plek in `after`?"},
            "almost": {"en": "Right for the cases the check shows first, with Bletchley as `before`. But `{call}` "
                             "gives {got}, and it should give {want}. Does your function keep every name of `before` "
                             "that is missing from `after`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met Bletchley als `before`. "
                             "Maar `{call}` geeft {got}, en het moet {want} zijn. Houdt je functie elke naam van "
                             "`before` over zonder plek in `after`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which later declaration lost the most names "
                              "of Bletchley?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke latere verklaring verloor de meeste "
                              "namen van Bletchley?"},
        },
    ),
    "everywhere": FunctionBox(
        name="everywhere",
        function="everywhere",
        start=_EV_START,
        solution=_EV,
        visible=[([_SL, _P],), ([_SL],)],
        hidden=[([_B, _S, _P, _D],), ([_SL, _P, _D],), ([_B, _S],), ([_P, _D],), ([_CKP, _KP, _CP],)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=everywhere_picture,
        mistakes=[
            _quoted("declaration"),
            Mistake("union", wrong=_EV_UNION,
                    en="`{call}` gives {got}, and it should give {want}: your function adds the names of each "
                       "declaration, so `common` grows. Which names should `common` keep?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie voegt de namen van elke verklaring "
                       "toe, dus groeit `common`. Welke namen moet `common` houden?"),
            Mistake("minus", wrong=_EV_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: your function takes the names of each "
                       "declaration away, so only the names missing from the others are left. Which names are in "
                       "every declaration?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie haalt de namen van elke verklaring "
                       "weg, dus blijven alleen de namen zonder plek in de andere over. Welke namen staan in elke "
                       "verklaring?"),
            Mistake("replace", wrong=_EV_REPLACE,
                    en="`{call}` gives {got}, and it should give {want}: `common` becomes each declaration in turn, so "
                       "only the last one is left. How do you keep just the names that `common` and `declaration` "
                       "share?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `common` wordt elke verklaring om de beurt, dus "
                       "blijft alleen de laatste over. Hoe houd je alleen de gedeelde namen van `common` en "
                       "`declaration` over?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what `common` holds after this declaration: the names of `common` "
                            "that are in `declaration` too.",
                      "nl": "Vervang de `...` door de inhoud van `common` na deze verklaring: de namen van `common` "
                            "met ook een plek in `declaration`."},
            "arguments": _args_text("declarations", {"en": "one list of sets", "nl": "één lijst met sets"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function keep, in each round "
                            "of the loop, only the names of `common` that are in `declaration` as well?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt je functie in elke ronde van de "
                            "loop alleen de namen van `common` over met ook een plek in `declaration`?"},
            "almost": {"en": "Right for the cases the check shows first, with one or two declarations. But `{call}` "
                             "gives {got}, and it should give {want}. Does each round start from what `common` kept "
                             "in the round before?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met één of twee verklaringen. "
                             "Maar `{call}` geeft {got}, en het moet {want} zijn. Begint elke ronde met de inhoud van "
                             "`common` uit de vorige ronde?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: at which summit do the most names drop out?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke top vallen de meeste namen af?"},
        },
    ),
    "came_back": FunctionBox(
        name="came_back",
        function="came_back",
        start=_CB_START,
        solution=_CB,
        visible=[(_B, _S, _P), (_SL, _P, _D)],
        hidden=[(_B, _P, _D), (_B, _D, _P), (_S, _P, _D), (_P, _B, _S), (_CKP, _K, _MP)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=came_back_picture,
        mistakes=[
            _quoted("last"),
            Mistake("all-three", wrong=_CB_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the names that signed "
                       "all three, the ones that never left. Which names are missing from `middle`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de namen onder alle drie, de "
                       "blijvers. Welke namen ontbreken in `middle`?"),
            Mistake("union", wrong=_CB_UNION,
                    en="`{call}` gives {got}, and it should give {want}: your function adds every name of `last`. "
                       "Which of the names missing from `middle` are in `last` too?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie voegt alle namen van `last` toe. "
                       "Welke van de namen zonder plek in `middle` staan ook in `last`?"),
            Mistake("gone", wrong=_CB_GONE,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the names missing from "
                       "`middle` that stayed away. Which of them came back in `last`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de namen zonder plek in "
                       "`middle` en zonder terugkeer. Welke van deze namen kwamen terug in `last`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the set of the names in `first` that are missing from `middle`, "
                            "and are in `last` again.",
                      "nl": "Vervang de `...` door de set van de namen in `first` zonder plek in `middle`, en weer "
                            "met een plek in `last`."},
            "arguments": _args_text("first, middle, last", {"en": "three sets of names", "nl": "drie sets met namen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function take the names of "
                            "`first` that are missing from `middle`, and keep the ones in `last`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt je functie de namen van `first` "
                            "zonder plek in `middle`, en houdt je functie de namen in `last` over?"},
            "almost": {"en": "Right for the cases the check shows first, where every name missing from the middle "
                             "declaration came back. But `{call}` gives {got}, and it should give {want}. Does your "
                             "function look at `last` too?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met een terugkeer van elke naam "
                             "zonder plek in de middelste verklaring. Maar `{call}` geeft {got}, en het moet {want} "
                             "zijn. Kijkt je functie ook naar `last`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which name skipped Paris and stayed away in "
                              "New Delhi?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke naam ontbrak in Parijs en bleef weg "
                              "in New Delhi?"},
        },
    ),
}

REQUIRED = ["dropped", "everywhere", "came_back", "redline"]

CASES = [
    ("dropped", _DR_START, "empty", None),
    ("dropped", "", "empty", None),
    ("dropped", _DR, "correct", None),
    ("dropped", _dr("before.difference(after)"), "correct", None),
    ("dropped", _dr("set(before) - set(after)"), "correct", None),
    ("dropped", _dr("sorted(before - after)"), "correct", None),
    ("dropped", _dr("{name for name in before if name not in after}"), "correct", None),
    ("dropped", _DR_CUT, "almost", None),
    ("dropped", _DR_REVERSED, "wrong", "reversed"),
    ("dropped", _DR_BOTH, "wrong", "both"),
    ("dropped", _DR_EITHER, "wrong", "either"),
    ("dropped", _DR_LENGTHS, "wrong", "lengths"),
    ("dropped", _dr("before"), "wrong", None),
    ("dropped", _DR_QUOTED, "error", "quoted"),
    ("dropped", _DR_LISTS, "error", "lists"),
    ("dropped", _dr("before - after)"), "error", None),
    ("dropped", _DR.replace("def dropped(before, after):", "def dropped(before):"), "error", "arguments"),
    ("dropped", _DR.replace(_DR_RETURN, "    if len(before) == -1:\n    " + _DR_RETURN), "wrong", "unreached"),
    ("dropped", _DR.replace("return ", "answer = "), "wrong", "no-return"),
    ("dropped", _DR.replace(_DR_RETURN, "    print(before - after)\n"), "wrong", "prints"),
    ("dropped", _DR + "    more = ...\n", "wrong", "dots-left"),
    ("dropped", "x = 1\n", "wrong", "no-function"),
    ("everywhere", _EV_START, "empty", None),
    ("everywhere", "", "empty", None),
    ("everywhere", _EV, "correct", None),
    ("everywhere", _ev("declaration & common"), "correct", None),
    ("everywhere", _ev("common.intersection(declaration)"), "correct", None),
    ("everywhere", _ev("{name for name in common if name in declaration}"), "correct", None),
    ("everywhere", _EV.replace("        common = common & declaration\n", "        common &= declaration\n"),
     "correct", None),
    ("everywhere", _EV_FIRST, "almost", None),
    ("everywhere", _EV_UNION, "wrong", "union"),
    ("everywhere", _EV_MINUS, "wrong", "minus"),
    ("everywhere", _EV_REPLACE, "wrong", "replace"),
    ("everywhere", _ev("common & declarations[0]"), "wrong", None),
    ("everywhere", _EV_QUOTED, "error", "quoted"),
    ("everywhere", _ev("common & declaration)"), "error", None),
    ("everywhere", _EV.replace("def everywhere(declarations):", "def everywhere(declarations, more):"), "error",
     "arguments"),
    ("everywhere", _EV.replace("    return common\n", "    if len(common) == -1:\n        return common\n"),
     "wrong", "unreached"),
    ("everywhere", _EV.replace("return ", "answer = "), "wrong", "no-return"),
    ("everywhere", _EV.replace("    return common\n", "    print(common)\n"), "wrong", "prints"),
    ("everywhere", _EV + "    more = ...\n", "wrong", "dots-left"),
    ("everywhere", "x = 1\n", "wrong", "no-function"),
    ("came_back", _CB_START, "empty", None),
    ("came_back", "", "empty", None),
    ("came_back", _CB, "correct", None),
    ("came_back", _cb("last & (first - middle)"), "correct", None),
    ("came_back", _cb("(first & last) - middle"), "correct", None),
    ("came_back", _cb("first.difference(middle).intersection(last)"), "correct", None),
    ("came_back", _cb("{name for name in first if name not in middle and name in last}"), "correct", None),
    ("came_back", _CB_SKIPPED, "almost", None),
    ("came_back", _CB_ALL, "wrong", "all-three"),
    ("came_back", _CB_UNION, "wrong", "union"),
    ("came_back", _CB_GONE, "wrong", "gone"),
    ("came_back", _cb("first & last"), "wrong", None),
    ("came_back", _CB_QUOTED, "error", "quoted"),
    ("came_back", _cb("(first - middle & last"), "error", None),
    ("came_back", _CB.replace("def came_back(first, middle, last):", "def came_back(first, last):"), "error",
     "arguments"),
    ("came_back", _CB.replace(_CB_RETURN, "    if len(first) == -1:\n    " + _CB_RETURN), "wrong", "unreached"),
    ("came_back", _CB.replace("return ", "answer = "), "wrong", "no-return"),
    ("came_back", _CB.replace(_CB_RETURN, "    print((first - middle) & last)\n"), "wrong", "prints"),
    ("came_back", _CB + "    more = ...\n", "wrong", "dots-left"),
    ("came_back", "x = 1\n", "wrong", "no-function"),
]
