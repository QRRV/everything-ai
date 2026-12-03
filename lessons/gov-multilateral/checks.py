# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-multilateral: in_none gives the countries that take part in none of a set of
international AI efforts; how_many counts for each country in how many efforts it takes part; spread counts how many
countries take part in 0, 1, 2 and more efforts.

Sources, read on 3 December 2026. The lists are the course's copies of the official lists, with short names (South
Korea for the Republic of Korea, United States for the United States of America, and so on).
- The 193 member states of the United Nations, https://research.un.org/en/unmembers/currentmembers ("There are
  currently 193 UN Member States.").
- United Nations, High-level Advisory Body on Artificial Intelligence, Governing AI for Humanity: Final Report,
  September 2024, https://www.un.org/sites/un2.un.org/files/governing_ai_for_humanity_final_report_en.pdf: "There is,
  today, a global governance deficit with respect to AI." (p. 7); "Seven countries are parties to all the sampled AI
  governance efforts, whereas 118 countries are parties to none (primarily in the global South)." (p. 8); figure (a),
  p. 9: the seven are Canada, France, Germany, Italy, Japan, the United Kingdom and the United States; the sample is the
  OECD AI Principles (2019), the G20 AI principles (2019), the Council of Europe AI Convention drafting group
  (2022-2024), the GPAI Ministerial Declaration (2022), the G7 Ministers' Statement (2023), the Bletchley Declaration
  (2023) and the Seoul Ministerial Declaration (2024); countries do not count as parties through the EU or the African
  Union alone. The report describes gaps in representation, coordination and implementation. Seven recommendations,
  among them an international scientific panel on AI and a policy dialogue.
- General Assembly resolution A/RES/79/325, adopted on 26 August 2025,
  https://www.un.org/pga/wp-content/uploads/sites/110/2025/12/A_RES_79_325-EN.pdf: an Independent International
  Scientific Panel on AI of 40 members for three years, with "one annual policy-relevant but non-prescriptive summary
  report", and a Global Dialogue on AI Governance. The panel's questions and answers,
  https://www.un.org/independent-international-scientific-panel-ai/en/faq: adopted by consensus; the dialogue
  launched on 25 September 2025, first session in Geneva on 6-7 July 2026, then New York in 2027; co-chairs Yoshua
  Bengio and Maria Ressa, elected on 3 March 2026. UNRIC, https://unric.org/en/general-assembly-appoints-artificial-intelligence-panel/:
  the General Assembly appointed the 40 members on 12 February 2026, by 117 votes to 2 (Paraguay and the United
  States), with 2 abstentions. The Global Digital Compact is the annex of resolution 79/1, The Pact for the Future, of
  22 September 2024, https://www.un.org/pact-for-the-future/en/node/49: objective 5 asks for "a balanced, inclusive and
  risk-based approach to the governance of artificial intelligence (AI)", and commits to the panel and the dialogue.
- OECD AI Principles, https://oecd.ai/en/principles: adopted in May 2019, updated in May 2024, "Today, there are 47
  adherents to the Principles.": the 38 members of the OECD, 8 other countries and the European Union; the G20 AI
  Principles of June 2019 are drawn from them, and "G20 members not mentioned above are: China, India, Indonesia,
  Russia, Saudi Arabia, South Africa." The African Union became a permanent member of the G20 at the summit in New
  Delhi in September 2023 (Jurist, https://www.jurist.org/news/2023/09/g20-announces-african-unions-permanent-member-status-at-india-summit/).
- GPAI, https://oecd.ai/en/about/about-gpai and https://oecd.ai/en/about/background: launched in June 2020 with fifteen
  founding members; joined forces with the OECD in July 2024; the list of members on the page, 47 countries and the
  European Union (the background page gives 46 countries after Malta and Saudi Arabia joined in February 2026; the
  course follows the list).
- Hiroshima AI Process, https://www.japan.go.jp/kizuna/2024/02/hiroshima_ai_process.html, https://www.mofa.go.jp/ecm/ec/page5e_000076.html
  and https://www.soumu.go.jp/hiroshimaaiprocess/en/supporters.html: launched by the G7 in May 2023; on 30 October 2023
  the G7 leaders welcomed the International Guiding Principles and the International Code of Conduct for Organizations
  Developing Advanced AI Systems; the Friends Group, "a voluntary framework of countries supporting the spirit of the
  Hiroshima AI Process", launched in May 2024, 69 countries and the European Union "(as of August 2026)".
- Bletchley Declaration (1-2 November 2023) and Seoul Ministerial Statement (22 May 2024), on gov.uk, as in the lesson
  gov-ai-summits.
- UNESCO Recommendation on the Ethics of Artificial Intelligence, UN News, 25 November 2021,
  https://news.un.org/en/story/2021/11/1106612: adopted by 193 member states; it "explicitly bans the use of AI
  systems for social scoring and mass surveillance". The United States announced on 22 July 2025 that it would leave
  UNESCO again, from December 2026 (AP on PBS, https://www.pbs.org/newshour/world/u-s-to-leave-unesco-again-2-years-after-rejoining).
- African Union, https://au.int/en/pressreleases/20240828/african-union-committed-developing-ai-capabilities-africa:
  the Executive Council endorsed the Continental AI Strategy at its 45th Ordinary Session in Accra, Ghana, on 18-19
  July 2024, "an Africa-centric, development-focused approach to AI"; the ministers had endorsed it in June 2024
  (https://www.au.int/en/pressreleases/20240617/african-ministers-adopt-landmark-continental-artificial-intelligence-strategy).
- Carnegie Endowment: Emma Klein and Stewart Patrick, Envisioning a Global Regime Complex to Govern Artificial
  Intelligence, 21 March 2024, https://carnegieendowment.org/research/2024/03/envisioning-a-global-regime-complex-to-govern-artificial-intelligence:
  "A regime complex is a collage of overlapping multilateral arrangements involving different actors, functions, and
  principles that facilitate international cooperation."; "Regime complexes are nonhierarchical and modular". Aubra
  Anthony, Lakshmee Sharma and Elina Noor, Advancing a More Global Agenda for Trustworthy Artificial Intelligence, 30
  April 2024, https://carnegieendowment.org/research/2024/04/advancing-a-more-global-agenda-for-trustworthy-artificial-intelligence:
  the Global Majority "refers to the demographic majority of the world's population"; the Global South is often treated
  "as a market of users and consumers rather than as an equal partner".

None of these efforts is a treaty: they bind no one. The pictures show the learner's names with html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-multilateral"
LANGS = ("en", "nl")

# The 193 member states of the United Nations, with short names.
UN = frozenset([
    "Afghanistan", "Albania", "Algeria", "Andorra", "Angola", "Antigua and Barbuda", "Argentina", "Armenia",
    "Australia", "Austria", "Azerbaijan", "Bahamas", "Bahrain", "Bangladesh", "Barbados", "Belarus", "Belgium",
    "Belize", "Benin", "Bhutan", "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil", "Brunei", "Bulgaria",
    "Burkina Faso", "Burundi", "Cabo Verde", "Cambodia", "Cameroon", "Canada", "Central African Republic", "Chad",
    "Chile", "China", "Colombia", "Comoros", "Congo", "Costa Rica", "Croatia", "Cuba", "Cyprus", "Czechia",
    "Côte d'Ivoire", "DR Congo", "Denmark", "Djibouti", "Dominica", "Dominican Republic", "Ecuador", "Egypt",
    "El Salvador", "Equatorial Guinea", "Eritrea", "Estonia", "Eswatini", "Ethiopia", "Fiji", "Finland", "France",
    "Gabon", "Gambia", "Georgia", "Germany", "Ghana", "Greece", "Grenada", "Guatemala", "Guinea", "Guinea-Bissau",
    "Guyana", "Haiti", "Honduras", "Hungary", "Iceland", "India", "Indonesia", "Iran", "Iraq", "Ireland", "Israel",
    "Italy", "Jamaica", "Japan", "Jordan", "Kazakhstan", "Kenya", "Kiribati", "Kuwait", "Kyrgyzstan", "Laos",
    "Latvia", "Lebanon", "Lesotho", "Liberia", "Libya", "Liechtenstein", "Lithuania", "Luxembourg", "Madagascar",
    "Malawi", "Malaysia", "Maldives", "Mali", "Malta", "Marshall Islands", "Mauritania", "Mauritius", "Mexico",
    "Micronesia", "Moldova", "Monaco", "Mongolia", "Montenegro", "Morocco", "Mozambique", "Myanmar", "Namibia",
    "Nauru", "Nepal", "Netherlands", "New Zealand", "Nicaragua", "Niger", "Nigeria", "North Korea", "North Macedonia",
    "Norway", "Oman", "Pakistan", "Palau", "Panama", "Papua New Guinea", "Paraguay", "Peru", "Philippines", "Poland",
    "Portugal", "Qatar", "Romania", "Russia", "Rwanda", "Saint Kitts and Nevis", "Saint Lucia",
    "Saint Vincent and the Grenadines", "Samoa", "San Marino", "Saudi Arabia", "Senegal", "Serbia", "Seychelles",
    "Sierra Leone", "Singapore", "Slovakia", "Slovenia", "Solomon Islands", "Somalia", "South Africa", "South Korea",
    "South Sudan", "Spain", "Sri Lanka", "Sudan", "Suriname", "Sweden", "Switzerland", "Syria",
    "São Tomé and Príncipe", "Tajikistan", "Tanzania", "Thailand", "Timor-Leste", "Togo", "Tonga",
    "Trinidad and Tobago", "Tunisia", "Turkmenistan", "Tuvalu", "Türkiye", "Uganda", "Ukraine",
    "United Arab Emirates", "United Kingdom", "United States", "Uruguay", "Uzbekistan", "Vanuatu", "Venezuela",
    "Vietnam", "Yemen", "Zambia", "Zimbabwe",
])
# Seven international AI efforts outside the United Nations, each with who takes part, as its own list gives it.
CLUBS = {
    "G7": frozenset([   # the G7, with the EU
        "Canada", "European Union", "France", "Germany", "Italy", "Japan", "United Kingdom", "United States",
    ]),
    "G20": frozenset([   # the G20, with the EU and the African Union
        "African Union", "Argentina", "Australia", "Brazil", "Canada", "China", "European Union", "France", "Germany",
        "India", "Indonesia", "Italy", "Japan", "Mexico", "Russia", "Saudi Arabia", "South Africa", "South Korea",
        "Türkiye", "United Kingdom", "United States",
    ]),
    "OECD principles": frozenset([   # the adherents to the OECD AI Principles
        "Argentina", "Australia", "Austria", "Belgium", "Brazil", "Canada", "Chile", "Colombia", "Costa Rica",
        "Czechia", "Denmark", "Egypt", "Estonia", "European Union", "Finland", "France", "Germany", "Greece",
        "Hungary", "Iceland", "Ireland", "Israel", "Italy", "Japan", "Latvia", "Lithuania", "Luxembourg", "Malta",
        "Mexico", "Netherlands", "New Zealand", "Norway", "Peru", "Poland", "Portugal", "Romania", "Singapore",
        "Slovakia", "Slovenia", "South Korea", "Spain", "Sweden", "Switzerland", "Türkiye", "Ukraine",
        "United Kingdom", "United States",
    ]),
    "GPAI": frozenset([   # the members of GPAI
        "Argentina", "Australia", "Austria", "Belgium", "Brazil", "Canada", "Chile", "Colombia", "Costa Rica",
        "Czechia", "Denmark", "Egypt", "Estonia", "European Union", "Finland", "France", "Germany", "Greece",
        "Hungary", "Iceland", "India", "Ireland", "Israel", "Italy", "Japan", "Latvia", "Lithuania", "Luxembourg",
        "Malta", "Mexico", "Netherlands", "New Zealand", "Norway", "Poland", "Portugal", "Saudi Arabia", "Senegal",
        "Serbia", "Singapore", "Slovakia", "Slovenia", "South Korea", "Spain", "Sweden", "Switzerland", "Türkiye",
        "United Kingdom", "United States",
    ]),
    "Bletchley": frozenset([   # the Bletchley Declaration, 1-2 November 2023
        "Australia", "Brazil", "Canada", "Chile", "China", "European Union", "France", "Germany", "India",
        "Indonesia", "Ireland", "Israel", "Italy", "Japan", "Kenya", "Netherlands", "Nigeria", "Philippines",
        "Rwanda", "Saudi Arabia", "Singapore", "South Korea", "Spain", "Switzerland", "Türkiye", "Ukraine",
        "United Arab Emirates", "United Kingdom", "United States",
    ]),
    "Seoul": frozenset([   # the Seoul Ministerial Statement, 22 May 2024
        "Australia", "Canada", "Chile", "European Union", "France", "Germany", "India", "Indonesia", "Israel",
        "Italy", "Japan", "Kenya", "Mexico", "Netherlands", "New Zealand", "Nigeria", "Philippines", "Rwanda",
        "Saudi Arabia", "Singapore", "South Korea", "Spain", "Switzerland", "Türkiye", "Ukraine",
        "United Arab Emirates", "United Kingdom", "United States",
    ]),
    "Hiroshima friends": frozenset([   # the Friends Group of the Hiroshima AI Process, as of August 2026
        "Argentina", "Australia", "Austria", "Belgium", "Brunei", "Bulgaria", "Cambodia", "Canada", "Chile",
        "Colombia", "Costa Rica", "Croatia", "Cyprus", "Czechia", "Denmark", "Egypt", "Estonia", "European Union",
        "Finland", "France", "Germany", "Greece", "Hungary", "Iceland", "India", "Indonesia", "Ireland", "Israel",
        "Italy", "Japan", "Kazakhstan", "Kenya", "Kyrgyzstan", "Laos", "Latvia", "Lithuania", "Luxembourg",
        "Malaysia", "Malta", "Mexico", "Moldova", "Morocco", "Netherlands", "New Zealand", "Nigeria", "Norway",
        "Papua New Guinea", "Peru", "Philippines", "Poland", "Portugal", "Romania", "Rwanda", "Senegal", "Serbia",
        "Singapore", "Slovakia", "Slovenia", "South Korea", "Spain", "Sweden", "Switzerland", "Thailand", "Türkiye",
        "Ukraine", "United Arab Emirates", "United Kingdom", "United States", "Uzbekistan", "Vietnam",
    ]),
}
ORGANIZATIONS = frozenset(["European Union", "African Union"])


def in_none(countries, clubs):
    inside = set()
    for members in clubs.values():
        inside = inside | members
    return countries - inside


def how_many(countries, clubs):
    counts = {}
    for country in countries:
        counts[country] = 0
        for members in clubs.values():
            if country in members:
                counts[country] = counts[country] + 1
    return counts


def spread(counts):
    bars = {}
    for number in counts.values():
        if number in bars:
            bars[number] = bars[number] + 1
        else:
            bars[number] = 1
    return bars


COUNTS = how_many(UN, CLUBS)   # for each member state of the UN: in how many of the seven efforts it takes part


def numbers() -> dict:
    """The numbers and names the text uses, worked out from the lists."""
    none = in_none(UN, CLUBS)
    return {
        "sizes": {name: len(members) for name, members in CLUBS.items()},
        "countries": {name: len(members - ORGANIZATIONS) for name, members in CLUBS.items()},
        "none": len(none),
        "all": sorted(c for c, n in COUNTS.items() if n == len(CLUBS)),
        "spread": dict(sorted(spread(COUNTS).items())),
        "g20_not_oecd": sorted(CLUBS["G20"] - CLUBS["OECD principles"]),
        "anywhere": len(set().union(*CLUBS.values()) - ORGANIZATIONS),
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
        "title": "Who takes part in AI governance",
        "caption": "Countries in ten efforts on AI; none stands above the rest",
        "rows": ["G7, Hiroshima process (2023)", "G20 AI Principles (2019)", "Seoul statement (2024)",
                 "Bletchley Declaration (2023)", "OECD AI Principles (2019)", "GPAI (2020)",
                 "African Union strategy (2024)", "Hiroshima Friends Group (2024)", "New Delhi Declaration (2026)",
                 "UN: UNESCO, panel, dialogue"],
        "all": "all 193 members of the UN",
        "note": "countries only; the EU and the African Union are not counted",
        "alt": "Bars for ten efforts on AI, each as long as the number of countries in it: the G7 with its Hiroshima "
               "process, 7; the G20 AI Principles, 19; the Seoul statement, 27; the Bletchley Declaration, 28; the OECD "
               "AI Principles, 46; GPAI, 47; the strategy of the African Union, 55; the Friends Group of the Hiroshima "
               "process, 69; the New Delhi Declaration, 90; and the UN with UNESCO, its scientific panel and its "
               "dialogue, all 193 members. None of them stands above the others.",
    },
    "nl": {
        "title": "Wie doet mee aan AI-governance",
        "caption": "Landen in tien initiatieven; geen enkel staat erboven",
        "rows": ["G7, Hiroshima-proces (2023)", "AI-principes G20 (2019)", "verklaring van Seoul (2024)",
                 "Bletchley Declaration (2023)", "AI-principes OESO (2019)", "GPAI (2020)",
                 "strategie van de AU (2024)", "Friends Group Hiroshima (2024)", "verklaring New Delhi (2026)",
                 "VN: UNESCO, panel, dialoog"],
        "all": "alle 193 leden van de VN",
        "note": "alleen landen; de EU en de Afrikaanse Unie tellen niet mee",
        "alt": "Balken voor tien initiatieven over AI, elk zo lang als het aantal deelnemende landen: de G7 met het "
               "Hiroshima-proces, 7; de AI-principes van de G20, 19; de verklaring van Seoul, 27; de Bletchley "
               "Declaration, 28; de AI-principes van de OESO, 46; GPAI, 47; de strategie van de Afrikaanse Unie, 55; de "
               "Friends Group van het Hiroshima-proces, 69; de verklaring van New Delhi, 90; en de VN met UNESCO, het "
               "wetenschappelijke panel en de dialoog, alle 193 leden. Geen enkel initiatief staat boven de andere.",
    },
}

# the number of countries in each row of the picture, in the order of the rows: the clubs of C.CLUBS, the African
# Union with its 55 member states, New Delhi with 90 countries, and the 193 member states of the UN
IDEA_COUNTS = [len(CLUBS["G7"] - ORGANIZATIONS), len(CLUBS["G20"] - ORGANIZATIONS), len(CLUBS["Seoul"] - ORGANIZATIONS),
               len(CLUBS["Bletchley"] - ORGANIZATIONS), len(CLUBS["OECD principles"] - ORGANIZATIONS),
               len(CLUBS["GPAI"] - ORGANIZATIONS), 55, len(CLUBS["Hiroshima friends"] - ORGANIZATIONS), 90, len(UN)]
_IBX, _IBW = 150.0, 150.0   # the bars: the left side, and the width of a bar of 193 countries
_IY0, _IROW = 44.0, 17.0    # the first row, and the height of a row


def idea_picture(lang: str) -> str:
    """A bar for each of ten efforts on AI, as long as the number of countries in it, from the G7 to the UN, with a
    dashed line at all 193 member states of the UN. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    full = _IBX + _IBW
    bottom = _IY0 + len(IDEA_COUNTS) * _IROW
    parts.append(_line(full, _IY0 - 4, full, bottom, ink3, 1, "3 2"))
    for k, (label, n) in enumerate(zip(w["rows"], IDEA_COUNTS)):
        y = _IY0 + k * _IROW
        width = _IBW * n / len(UN)
        parts += [_t(8, y + 9.5, label, 8.5, 500, ink2),
                  _rect(_IBX, y + 2, width, 10, "var(--ea-inset)", ink2, rx=2),
                  _t(_IBX + width + 4 if n < len(UN) else full - 4, y + 10.5 if n < len(UN) else y + 10.5,
                     str(n), 9, 700, ink, "start" if n < len(UN) else "end")]
    parts += [_t(full, bottom + 11, w["all"], 8, 500, ink3, "end"),
              _t(8, bottom + 25, w["note"], 8, 500, ink3)]
    return _svg(bottom + 32, w["alt"], parts)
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
        "in_none": {
            "title": "Your in_none, for all 193",
            "intro": "A square for each member state of the UN, from A to Z, row by row. A filled square: your "
                     "`in_none(C.UN, C.CLUBS)` gives the country.",
            "none": "Here come the 193 squares, once `in_none(countries, clubs)` gives back a set of names.",
            "right": "Right: 119 of the 193 member states take part in none of the seven efforts. The UN report "
                     "counted 118 with its own seven, most of them in the Global South.",
            "off": "The squares with a red edge differ from what the course gives: the countries of `countries` "
                   "in no set of `clubs`.",
            "elsewhere": "Right for all 193, but not for the other cases of the check. Does your function use "
                         "`countries` and `clubs`, and not fixed sets?",
            "reversed": "Your set holds names in an effort that are not member states, such as the European Union. "
                        "From which of the two sets should the names come?",
            "both": "Your set holds the countries that take part in at least one effort. Which countries are in "
                    "`countries` but not in `inside`?",
            "either": "Your set holds every name, in an effort or not. Which countries are in `countries` but not "
                      "in `inside`?",
            "last": "Your set leaves out only the countries in the last effort of `C.CLUBS`, the Friends Group of "
                    "Hiroshima. Which set holds the members of every effort, after the loop?",
            "key": ["in none, in your set", "in none, not in your set", "in an effort, in your set",
                    "in an effort"],
            "count": "your set: {n} countries; in none: {want}",
            "missing": "missing: {names}",
            "wrong": "in an effort: {names}",
        },
        "how_many": {
            "title": "Your how_many, country by country",
            "intro": "A row for each of ten countries, with a cell for each effort in `C.CLUBS`: a filled cell "
                     "when the country takes part. On the right, the number your `how_many(C.UN, C.CLUBS)` gives.",
            "none": "Here come the rows, once `how_many(countries, clubs)` gives back a dict with a number for each "
                    "country.",
            "right": "Right: the United States takes part in all seven, India in five, China in two, South Africa "
                     "only in the G20, and Bolivia in none.",
            "off": "The rows with a dashed line differ from what the course gives: the number of filled cells.",
            "elsewhere": "Right for all 193, but not for the other cases of the check. Does your function use "
                         "`countries` and `clubs`, and not fixed sets?",
            "zero": "Every number of yours is 0. When is `country` one of the names in `members`?",
            "every": "Every number of yours is 7, the number of efforts. Does your condition look at `country` and "
                     "`members`?",
            "flipped": "Your numbers count the efforts in which the country does not take part. Which efforts should "
                       "count?",
            "one": "Your numbers stop at 1. Does the count go up by 1 for each effort, from what it was?",
            "heads": ["G7", "G20", "OECD", "GPAI", "Bl.", "Seoul", "Hir."],
            "yours_col": "yours",
            "count": "right for {n} of the 193 countries",
            "missing": "missing",
        },
        "spread": {
            "title": "Your spread of C.COUNTS",
            "intro": "A bar for each number of efforts, 0 to 7: how many member states your `spread(C.COUNTS)` "
                     "gives for it. A dashed bar: what the course gives, where yours differs.",
            "none": "Here come the bars, once `spread(counts)` gives back a dict with a number for each number of "
                    "efforts.",
            "right": "Right: 119 countries in none, 17 in one, 27 in three, and only the 7 countries of the G7 in "
                     "all seven. The UN report found the same shape: 118 in none, 7 in all.",
            "off": "The bars with a dashed outline differ from what the course gives: how many countries take part "
                   "in that number of efforts.",
            "elsewhere": "Right for `C.COUNTS`, but not for the other cases of the check. Does your function use "
                         "`counts`, and not fixed numbers?",
            "ones": "Every bar of yours is 1 or 2. Does `bars[number]` go up by 1 each time the number comes by, "
                    "from what it was?",
            "shifted": "Your bars hold the number itself, plus 1. What should `bars[number]` count?",
            "down": "Your bars go down each time a number comes by again. Should the count go up or down?",
            "axis": "number of efforts",
            "countries": "countries",
            "un": "UN report, 2024: 118 in none, 7 in all",
        },
        "yours": {"in_none": "yours: in_none", "how_many": "yours: how_many", "spread": "yours: spread"},
        "alt": {"in_none": "Your in_none for the 193 member states of the UN: {rows}.",
                "how_many": "Your how_many, country by country: {rows}.",
                "spread": "Your spread of C.COUNTS, bar by bar: {rows}."},
    },
    "nl": {
        "in_none": {
            "title": "Je in_none, voor alle 193",
            "intro": "Een vierkant per lidstaat van de VN, van A tot Z, rij voor rij. Een gevuld vierkant: je "
                     "`in_none(C.UN, C.CLUBS)` geeft het land.",
            "none": "Hier komen de 193 vierkanten, zodra `in_none(countries, clubs)` een set met namen teruggeeft.",
            "right": "Goed: 119 van de 193 lidstaten doen mee aan geen enkel van de zeven initiatieven. Het "
                     "VN-rapport telde er 118 met een eigen zevental, vooral in het mondiale Zuiden.",
            "off": "De vierkanten met een rode rand wijken af van de uitkomst van de course: de landen uit "
                   "`countries` in geen enkele set van `clubs`.",
            "elsewhere": "Goed voor alle 193, maar niet voor de andere gevallen van de check. Gebruikt je functie "
                         "`countries` en `clubs`, en geen vaste sets?",
            "reversed": "Je set bevat namen uit een initiatief zonder plek in de VN, zoals de Europese Unie. Uit "
                        "welke van de twee sets moeten de namen komen?",
            "both": "Je set bevat de landen met minstens één initiatief. Welke landen staan in `countries` en niet in "
                    "`inside`?",
            "either": "Je set bevat elke naam, met of zonder initiatief. Welke landen staan in `countries` en niet "
                      "in `inside`?",
            "last": "Je set laat alleen de landen uit het laatste initiatief van `C.CLUBS` weg, de Friends Group van "
                    "Hiroshima. Welke set bevat na de loop de leden van elk initiatief?",
            "key": ["in geen enkel, in jouw set", "in geen enkel, niet in jouw set", "in een initiatief, in jouw set",
                    "in een initiatief"],
            "count": "jouw set: {n} landen; in geen enkel: {want}",
            "missing": "ontbreekt: {names}",
            "wrong": "wel in een initiatief: {names}",
        },
        "how_many": {
            "title": "Je how_many, land voor land",
            "intro": "Een rij voor elk van tien landen, met een vak per initiatief in `C.CLUBS`: een gevuld vak als "
                     "het land meedoet. Rechts het getal uit je `how_many(C.UN, C.CLUBS)`.",
            "none": "Hier komen de rijen, zodra `how_many(countries, clubs)` een dict met een getal per land "
                    "teruggeeft.",
            "right": "Goed: de Verenigde Staten doen mee aan alle zeven, India aan vijf, China aan twee, Zuid-Afrika "
                     "alleen aan de G20, en Bolivia aan geen enkel.",
            "off": "De rijen met een streepjeslijn wijken af van de uitkomst van de course: het aantal gevulde vakken.",
            "elsewhere": "Goed voor alle 193, maar niet voor de andere gevallen van de check. Gebruikt je functie "
                         "`countries` en `clubs`, en geen vaste sets?",
            "zero": "Elk getal van jou is 0. Wanneer is `country` een van de namen in `members`?",
            "every": "Elk getal van jou is 7, het aantal initiatieven. Kijkt je voorwaarde naar `country` en "
                     "`members`?",
            "flipped": "Je getallen tellen de initiatieven zonder het land. Welke initiatieven moeten meetellen?",
            "one": "Je getallen stoppen bij 1. Gaat de telling bij elk initiatief met 1 omhoog, vanaf de vorige "
                   "stand?",
            "heads": ["G7", "G20", "OESO", "GPAI", "Bl.", "Seoul", "Hir."],
            "yours_col": "jouw",
            "count": "goed voor {n} van de 193 landen",
            "missing": "ontbreekt",
        },
        "spread": {
            "title": "Je spread van C.COUNTS",
            "intro": "Een balk per aantal initiatieven, 0 tot 7: hoeveel lidstaten je `spread(C.COUNTS)` daarbij "
                     "geeft. Een balk met streepjes: de uitkomst van de course, waar jouw balk afwijkt.",
            "none": "Hier komen de balken, zodra `spread(counts)` een dict met een getal per aantal initiatieven "
                    "teruggeeft.",
            "right": "Goed: 119 landen in geen enkel, 17 in één, 27 in drie, en alleen de 7 landen van de G7 in alle "
                     "zeven. Het VN-rapport vond dezelfde vorm: 118 in geen enkel, 7 in alle.",
            "off": "De balken met een streepjesrand wijken af van de uitkomst van de course: het aantal landen met "
                   "dit aantal initiatieven.",
            "elsewhere": "Goed voor `C.COUNTS`, maar niet voor de andere gevallen van de check. Gebruikt je functie "
                         "`counts`, en geen vaste getallen?",
            "ones": "Elke balk van jou is 1 of 2. Gaat `bars[number]` bij elke keer met 1 omhoog, vanaf de vorige "
                    "stand?",
            "shifted": "Je balken bevatten het getal zelf, plus 1. Wat moet `bars[number]` tellen?",
            "down": "Je balken gaan omlaag bij elke herhaling van een getal. Moet de telling omhoog of omlaag?",
            "axis": "aantal initiatieven",
            "countries": "landen",
            "un": "VN-rapport, 2024: 118 in geen enkel, 7 in alle",
        },
        "yours": {"in_none": "jouw in_none", "how_many": "jouw how_many", "spread": "jouw spread"},
        "alt": {"in_none": "Je in_none voor de 193 lidstaten van de VN: {rows}.",
                "how_many": "Je how_many, land voor land: {rows}.",
                "spread": "Je spread van C.COUNTS, balk voor balk: {rows}."},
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


def _counts(v) -> dict | None:
    """The learner's dict of whole numbers, keyed by names or by numbers; None for anything else."""
    if isinstance(v, dict) and all(type(n) is int for n in v.values()):
        return v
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
    its own order, a dict by its keys in order, each cut after a few items."""
    if isinstance(v, dict):
        try:
            keys = sorted(v)
        except TypeError:
            keys = list(v)
        if not keys:
            return "`{}`"
        inner = ", ".join(f"{check._as_code(k)}: {check._as_code(v[k])}" for k in keys[:_SHOWN])
        if len(keys) <= _SHOWN:
            return f"`{{{inner}}}`"
        return {"en": f"`{{{inner}, …}}` ({len(keys)} keys in all)",
                "nl": f"`{{{inner}, …}}` ({len(keys)} keys in totaal)"}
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


def _count_text(n: int) -> str:
    """A number of the learner's in a picture, cut when it would not fit: 9999+ or -999-."""
    return str(n) if -1000 < n < 10000 else ("9999+" if n > 0 else "-999-")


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


def _clubs() -> dict:
    """A copy of C.CLUBS with plain sets, for the learner's function."""
    return {name: set(members) for name, members in CLUBS.items()}


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _square(x: float, y: float, kind: int, name: str) -> str:
    """One square of the picture of in_none: 0 right in none, 1 missing, 2 wrongly in, 3 in an effort."""
    pred, loss, ink, ink2, ink3 = _COLORS
    style = ["fill:var(--ea-pred-wash);stroke:" + pred, f"fill:none;stroke:{loss};stroke-dasharray:2 1.5",
             "fill:var(--ea-loss-wash);stroke:" + loss, f"fill:var(--ea-inset);stroke:{ink3}"][kind]
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="13" height="13" rx="2" style="{style};stroke-width:1">'
            f'<title>{html.escape(name)}</title></rect>')


_NCOLS, _NSTEP, _NX0, _NY0 = 17, 18.0, 13.0, 26.0   # the picture of in_none: columns, step, left side, top


def in_none_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["in_none"]
    fn = _fn(seen)
    names = None if fn is None else _members(_call(lambda: fn(set(UN), _clubs())))
    if names is None:
        return _none(w)
    got = set(names)
    want = in_none(UN, CLUBS)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    parts = [_t(322, 12, words_["yours"]["in_none"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    for i, name in enumerate(sorted(UN)):
        row, col = divmod(i, _NCOLS)
        kind = (0 if name in got else 1) if name in want else (2 if name in got else 3)
        parts.append(_square(_NX0 + col * _NSTEP, _NY0 + row * _NSTEP, kind, name))
    y = _NY0 + (len(UN) // _NCOLS + 1) * _NSTEP + 6
    for k, label in enumerate(w["key"]):
        x = 8 + 160 * (k % 2)
        yy = y + 15 * (k // 2)
        parts += [_square(x, yy, k, label).replace('width="13" height="13"', 'width="9" height="9"'),
                  _t(x + 14, yy + 8, label, 8, 500, ink2)]
    y += 38
    parts.append(_t(8, y, w["count"].format(n=len(got), want=len(want)), 9, 700, loss if off else _PRED_TEXT))
    lines = []
    missing, wrong = sorted(want - got), sorted(got - want)
    if missing:
        lines += _wrap(w["missing"].format(names=", ".join(missing)), 70)
    if wrong:
        lines += _wrap(w["wrong"].format(names=", ".join(wrong)), 70)
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 13 + 10 * j, line, 8, 500, loss))
    y += 10 * len(lines) + 6
    if off:
        inside = set().union(*CLUBS.values())
        if got == inside - UN:
            note = _note(w["reversed"], _LOSS_UI)
        elif got == UN & inside:
            note = _note(w["both"], _LOSS_UI)
        elif got == UN | inside:
            note = _note(w["either"], _LOSS_UI)
        elif got == UN - CLUBS["Hiroshima friends"]:
            note = _note(w["last"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, in_none):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["in_none"].format(rows=f"{len(got)} / {len(want)}")
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 4, alt, parts) + note, alt=w["title"])


_PANEL = ["United States", "Japan", "India", "Brazil", "Kenya", "China", "Senegal", "Morocco", "South Africa",
          "Bolivia"]   # the rows of the picture of how_many
_HX0, _HSTEP, _HROW = 100.0, 25.0, 15.0   # the cells: left side, step, height of a row


def how_many_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["how_many"]
    fn = _fn(seen)
    got = None if fn is None else _counts(_call(lambda: fn(set(UN), _clubs())))
    if got is None:
        return _none(w)
    want = COUNTS
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    parts = [_t(322, 12, words_["yours"]["how_many"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    for k, head in enumerate(w["heads"]):
        parts.append(_t(_HX0 + k * _HSTEP + 9, 32, head, 8, 700, ink2, "middle"))
    parts.append(_t(300, 32, w["yours_col"], 8, 700, ink2, "middle"))
    alt_rows = []
    y = 38.0
    for name in _PANEL:
        mine = got.get(name)
        ok = mine == want[name]
        parts.append(_t(8, y + 10, name, 8.5, 500, ink2 if ok else loss))
        for k, members in enumerate(CLUBS.values()):
            x = _HX0 + k * _HSTEP
            if name in members:
                parts.append(_rect(x, y + 3, 18, 9, "var(--ea-inset)", ink2, rx=2))
            else:
                parts.append(f'<circle cx="{x + 9:.1f}" cy="{y + 7.5:.1f}" r="1.3" style="fill:{ink3}"/>')
        parts.append(_t(300, y + 11, w["missing"] if mine is None else _count_text(mine), 10 if mine is not None else 8, 700,
                        _PRED_TEXT if ok else loss, "middle"))
        if not ok:
            parts.append(_rect(4, y + 0.5, 322, _HROW - 1, "none", ink, "2 1.5", rx=3))
        alt_rows.append(f"{name}: {mine}")
        y += _HROW
    right_ = sum(1 for c in UN if got.get(c) == want[c])
    y += 6
    parts += [_line(8, y, 322, y, ink3, 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, _PRED_TEXT if right_ == len(UN) and not off else loss)]
    y += 22
    if off:
        if all(got.get(c) == 0 for c in UN):
            note = _note(w["zero"], _LOSS_UI)
        elif all(got.get(c) == len(CLUBS) for c in UN):
            note = _note(w["every"], _LOSS_UI)
        elif all(got.get(c) == len(CLUBS) - want[c] for c in UN):
            note = _note(w["flipped"], _LOSS_UI)
        elif all(got.get(c) == min(want[c], 1) for c in UN):
            note = _note(w["one"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, how_many):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["how_many"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


_SX0, _SSTEP, _SBAR, _SBASE, _SH = 40.0, 35.0, 24.0, 160.0, 120.0   # the bars: left, step, width, base, height


def spread_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["spread"]
    fn = _fn(seen)
    got = None if fn is None else _counts(_call(lambda: fn(dict(COUNTS))))
    if got is None:
        return _none(w)
    want = spread(COUNTS)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    top = max([1] + list(want.values()) + [n for n in got.values() if n > 0])
    parts = [_t(322, 12, words_["yours"]["spread"], 10.5, 700, loss if off else _PRED_TEXT, "end"),
             _line(_SX0 - 6, _SBASE, _SX0 + 8 * _SSTEP - 6, _SBASE, ink3, 1)]
    alt_rows = []
    for k in range(len(CLUBS) + 1):
        x = _SX0 + k * _SSTEP
        mine, should = got.get(k, 0), want.get(k, 0)
        ok = mine == should
        height = _SH * max(mine, 0) / top
        if not ok:
            parts.append(_rect(x, _SBASE - _SH * should / top, _SBAR, _SH * should / top, "none", ink2, "2 1.5", rx=2))
        parts += [_rect(x, _SBASE - height, _SBAR, height, "var(--ea-pred-wash)" if ok else "var(--ea-loss-wash)",
                        pred if ok else loss, rx=2),
                  _t(x + _SBAR / 2, _SBASE - max(height, _SH * should / top) - 4, _count_text(mine), 9, 700,
                     _PRED_TEXT if ok else loss, "middle"),
                  _t(x + _SBAR / 2, _SBASE + 12, str(k), 9, 500, ink2, "middle")]
        alt_rows.append(f"{k}: {mine}")
    parts += [_t(_SX0 + 4 * _SSTEP - 6, _SBASE + 26, w["axis"], 8.5, 500, ink2, "middle"),
              _t(8, 16, w["countries"], 8.5, 500, ink2),
              _t(8, _SBASE + 42, w["un"], 8.5, 500, ink3)]
    extra = sorted(k for k in got if k not in want and got[k])
    if off:
        if all(n in (1, 2) for n in got.values()):
            note = _note(w["ones"], _LOSS_UI)
        elif all(got.get(k) == k + 1 for k in want):
            note = _note(w["shifted"], _LOSS_UI)
        elif all(got.get(k, 0) < 1 for k in want if want[k] > 1):
            note = _note(w["down"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif extra or _elsewhere(seen, fn, spread):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["spread"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(_SBASE + 50, alt, parts) + note, alt=w["title"])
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
    """A set or a dict of the lesson's, written in the check's messages by its name, such as C.CLUBS; the learner's
    function gets its own copy, with plain sets."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        if isinstance(self.value, dict):
            return {k: set(v) if isinstance(v, (set, frozenset)) else v for k, v in self.value.items()}
        return set(self.value)


def _names(*names: str) -> Named:
    """A small set of names, written from A to Z."""
    text_ = "{" + ", ".join(f'"{n}"' for n in sorted(names)) + "}" if names else "set()"
    return Named(frozenset(names), text_)


def _numbers(**pairs) -> Named:
    """A small dict of counts, keyed by country, written as given."""
    return Named(dict(pairs), "{" + ", ".join(f'"{k}": {v}' for k, v in pairs.items()) + "}")


_UN = Named(UN, "C.UN")
_CL = Named(CLUBS, "C.CLUBS")
_CO = Named(COUNTS, "C.COUNTS")
_NO_CLUBS = Named({}, "{}")
_TWO = Named({"A": frozenset(["Chile"]), "B": frozenset(["Peru"])}, '{"A": {"Chile"}, "B": {"Peru"}}')
_G7 = Named({"G7": CLUBS["G7"]}, '{"G7": C.CLUBS["G7"]}')


# exercise 1: in_none, the countries in no set of clubs
def _in(fill: str) -> str:
    return ("def in_none(countries, clubs):\n    inside = set()\n    for members in clubs.values():\n"
            f"        inside = inside | members\n    return {fill}\n")


_IN_START = _in("...")
_IN = _in("countries - inside")
_IN_RETURN = "    return countries - inside\n"
_IN_LAST = _in("countries - members")
_IN_REVERSED = _in("inside - countries")
_IN_BOTH = _in("countries & inside")
_IN_EITHER = _in("countries | inside")
_IN_LENGTHS = _in("len(countries) - len(inside)")
_IN_QUOTED = _in('countries - "inside"')


# exercise 2: how_many, for each country the number of sets of clubs it is in
def _hm(fill: str, add: str = "counts[country] + 1") -> str:
    return ("def how_many(countries, clubs):\n    counts = {}\n    for country in countries:\n"
            "        counts[country] = 0\n        for members in clubs.values():\n"
            f"            if {fill}:\n                counts[country] = {add}\n    return counts\n")


_HM_START = _hm("...")
_HM = _hm("country in members")
_HM_ONE = _hm("country in members", "1")
_HM_REVERSED = _hm("members in country")
_HM_EQUAL = _hm("country == members")
_HM_NOT = _hm("country not in members")
_HM_QUOTED = _hm('"country in members"')


# exercise 3: spread, for each count the number of countries with it
def _sp(fill: str) -> str:
    return ("def spread(counts):\n    bars = {}\n    for number in counts.values():\n        if number in bars:\n"
            f"            bars[number] = {fill}\n        else:\n            bars[number] = 1\n    return bars\n")


_SP_START = _sp("...")
_SP = _sp("bars[number] + 1")
_SP_TWO = _sp("2")
_SP_NUMBER = _sp("number + 1")
_SP_DOWN = _sp("bars[number] - 1")
_SP_QUOTED = _sp('"bars[number] + 1"')

# The visible cases of in_none hold countries that take part in no effort or in the Friends Group of Hiroshima, the
# last set of C.CLUBS, so that taking away `members`, which still holds that set after the loop, gives the same; the
# hidden cases hold China and South Africa, and all of C.UN. The visible cases of how_many hold countries in one effort
# at most, so that setting the count to 1 gives the same; in the hidden cases, India takes part in five. The visible
# cases of spread have each number twice at most, so that writing 2 gives the same; in C.COUNTS, 119 countries have 0.


def _text_operand(e: BaseException) -> bool:
    """A TypeError from combining a set with a piece of text, such as "inside" in quotes."""
    return isinstance(e, TypeError) and "unsupported operand" in str(e) and "'str'" in str(e)


def _text_container(e: BaseException) -> bool:
    """A TypeError from asking whether a set is in a piece of text."""
    return isinstance(e, TypeError) and "requires string as left operand" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "in_none": FunctionBox(
        name="in_none",
        function="in_none",
        start=_IN_START,
        solution=_IN,
        visible=[(_names("Bolivia", "Kenya", "Morocco", "Nepal"), _CL), (_names("Cuba", "India", "Vietnam"), _CL)],
        hidden=[(_UN, _CL), (_names("China", "Haiti", "South Africa"), _CL), (_names("Peru"), _NO_CLUBS),
                (_names(), _CL), (_names("Chile", "Peru"), _TWO), (_UN, _G7)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=in_none_picture,
        mistakes=[
            Mistake("quoted", error=_text_operand,
                    en="With `{call}`, your function stops with a `TypeError`: with quotes, `\"inside\"` is a piece "
                       "of text, and Python cannot take a piece of text away from a set. How do you use the set in "
                       "`inside`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: met aanhalingstekens is `\"inside\"` een "
                       "stuk tekst, en Python kan een stuk tekst niet van een set aftrekken. Hoe gebruik je de set in "
                       "`inside`?"),
            Mistake("reversed", wrong=_IN_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the names in an effort "
                       "that are missing from `countries`. From which set should the names come?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de namen in een initiatief "
                       "zonder plek in `countries`. Uit welke set moeten de namen komen?"),
            Mistake("both", wrong=_IN_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the countries that take "
                       "part in at least one effort. Which countries of `countries` are missing from `inside`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de landen met minstens één "
                       "initiatief. Welke landen van `countries` ontbreken in `inside`?"),
            Mistake("either", wrong=_IN_EITHER,
                    en="`{call}` gives {got}, and it should give {want}: your function gives every name of the two "
                       "sets together. Which countries of `countries` are missing from `inside`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft alle namen van de twee sets "
                       "samen. Welke landen van `countries` ontbreken in `inside`?"),
            Mistake("lengths", wrong=_IN_LENGTHS,
                    en="`{call}` gives {got}, and it should give {want}: your function subtracts the numbers of "
                       "names, and the check asks for the countries themselves. What does `-` give for two sets?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie trekt de aantallen namen van elkaar "
                       "af, en de check vraagt om de landen zelf. Wat geeft `-` bij twee sets?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the set of the countries in `countries` that are missing from "
                            "`inside`.",
                      "nl": "Vervang de `...` door de set van de landen in `countries` zonder plek in `inside`."},
            "arguments": _args_text("countries, clubs", {"en": "a set of names and a dict of sets",
                                                         "nl": "een set met namen en een dict met sets"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function keep the countries "
                            "of `countries` that are in no set of `clubs`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt je functie de landen van "
                            "`countries` over zonder plek in een set van `clubs`?"},
            "almost": {"en": "Right for the cases the check shows first, in which every country in an effort is in "
                             "the Friends Group of Hiroshima. But `{call}` gives {got}, and it should give {want}. "
                             "Does your function look at the members of every effort?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met elk land met een "
                             "initiatief in de Friends Group van Hiroshima. Maar `{call}` geeft {got}, en het moet "
                             "{want} zijn. Kijkt je functie naar de leden van elk initiatief?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the 193 squares are filled?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de 193 vierkanten zijn "
                              "gevuld?"},
        },
    ),
    "how_many": FunctionBox(
        name="how_many",
        function="how_many",
        start=_HM_START,
        solution=_HM,
        visible=[(_names("Nepal", "Thailand"), _CL), (_names("Haiti", "Kazakhstan", "Uzbekistan"), _CL)],
        hidden=[(_UN, _CL), (_names("China", "India"), _CL), (_names("African Union", "European Union"), _CL),
                (_names(), _CL), (_names("Peru"), _NO_CLUBS), (_names("Russia", "United States"), _CL)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=how_many_picture,
        mistakes=[
            Mistake("reversed", error=_text_container,
                    en="With `{call}`, your function stops with a `TypeError`: `members in country` asks whether a "
                       "set is in a piece of text. Which of the two should come before `in`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `members in country` vraagt of een set in "
                       "een stuk tekst staat. Welke van de twee hoort voor `in`?"),
            Mistake("equal", wrong=_HM_EQUAL,
                    en="`{call}` gives {got}, and it should give {want}: a piece of text is never equal to a set, so "
                       "no count goes up. How do you ask whether `country` is one of the names in `members`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een stuk tekst is nooit gelijk aan een set, dus "
                       "geen enkele telling gaat omhoog. Hoe vraag je of `country` een van de namen in `members` is?"),
            Mistake("not", wrong=_HM_NOT,
                    en="`{call}` gives {got}, and it should give {want}: your function counts the efforts in which "
                       "the country does not take part. Which efforts should count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie telt de initiatieven zonder het "
                       "land. Welke initiatieven moeten meetellen?"),
            Mistake("quoted", wrong=_HM_QUOTED,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your condition is a piece of "
                       "text, and `if` counts every piece of text that is not empty as true. What happens without "
                       "the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je voorwaarde een stuk "
                       "tekst, en `if` telt elk stuk tekst dat niet leeg is als waar. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition that `country` is one of the names in `members`.",
                      "nl": "Vervang de `...` door de voorwaarde dat `country` een van de namen in `members` is."},
            "arguments": _args_text("countries, clubs", {"en": "a set of names and a dict of sets",
                                                         "nl": "een set met namen en een dict met sets"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold exactly when "
                            "`country` is one of the names in `members`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde precies als "
                            "`country` een van de namen in `members` is?"},
            "almost": {"en": "Right for the cases the check shows first, with each country in one effort at most. "
                             "But `{call}` gives {got}, and it should give {want}. Does the count go up by 1 for each "
                             "effort, from what it was?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met elk land in hooguit één "
                             "initiatief. Maar `{call}` geeft {got}, en het moet {want} zijn. Gaat de telling bij "
                             "elk initiatief met 1 omhoog, vanaf de vorige stand?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which country takes part only in the G20?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk land doet alleen mee aan de G20?"},
        },
    ),
    "spread": FunctionBox(
        name="spread",
        function="spread",
        start=_SP_START,
        solution=_SP,
        visible=[(_numbers(Bolivia=0, Cuba=0, India=5),), (_numbers(Egypt=3, Kenya=3, Morocco=1),)],
        hidden=[(_CO,), (_numbers(Haiti=0, Nepal=0, Cuba=0),), (Named({}, "{}"),), (_numbers(India=5),),
                (_numbers(Chile=3, Peru=4, Egypt=3, Kenya=3, Japan=7),)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=spread_picture,
        mistakes=[
            Mistake("number", wrong=_SP_NUMBER,
                    en="`{call}` gives {got}, and it should give {want}: your function writes the number itself, "
                       "plus 1, and the check asks how many countries have it. What did `bars[number]` hold before?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie schrijft het getal zelf op, plus 1, "
                       "en de check vraagt hoeveel landen dit getal hebben. Wat stond er al in `bars[number]`?"),
            Mistake("down", wrong=_SP_DOWN,
                    en="`{call}` gives {got}, and it should give {want}: your count goes down each time a number "
                       "comes by again. Should it go up or down?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telling gaat omlaag bij elke herhaling van "
                       "een getal. Moet de telling omhoog of omlaag?"),
            Mistake("quoted", wrong=_SP_QUOTED,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your new value is a piece of "
                       "text, not a number. What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je nieuwe waarde een "
                       "stuk tekst, geen getal. Wat gebeurt er zonder de aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the new value of `bars[number]`: one more than it was.",
                      "nl": "Vervang de `...` door de nieuwe waarde van `bars[number]`: één meer dan eerst."},
            "arguments": _args_text("counts", {"en": "one dict of counts", "nl": "één dict met tellingen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `bars[number]` go up by 1 each "
                            "time the number comes by again?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat `bars[number]` met 1 omhoog bij "
                            "elke herhaling van het getal?"},
            "almost": {"en": "Right for the cases the check shows first, in which a number comes by twice at most. "
                             "But `{call}` gives {got}, and it should give {want}. Does `bars[number]` go up by 1, "
                             "from what it was?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met elk getal hooguit twee "
                             "keer. Maar `{call}` geeft {got}, en het moet {want} zijn. Gaat `bars[number]` met 1 "
                             "omhoog, vanaf de vorige stand?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which bar is the tallest, and what does it "
                              "say about who has a voice?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke balk is het hoogst, en wat zegt "
                              "deze balk over wie er meepraat?"},
        },
    ),
}

REQUIRED = ["in_none", "how_many", "spread", "regime"]

CASES = [
    ("in_none", _IN_START, "empty", None),
    ("in_none", "", "empty", None),
    ("in_none", _IN, "correct", None),
    ("in_none", _in("countries.difference(inside)"), "correct", None),
    ("in_none", _in("set(countries) - inside"), "correct", None),
    ("in_none", _in("sorted(countries - inside)"), "correct", None),
    ("in_none", _in("{country for country in countries if country not in inside}"), "correct", None),
    ("in_none", _IN_LAST, "almost", None),
    ("in_none", _IN_REVERSED, "wrong", "reversed"),
    ("in_none", _IN_BOTH, "wrong", "both"),
    ("in_none", _IN_EITHER, "wrong", "either"),
    ("in_none", _IN_LENGTHS, "wrong", "lengths"),
    ("in_none", _in("countries"), "wrong", None),
    ("in_none", _IN_QUOTED, "error", "quoted"),
    ("in_none", _in("countries - inside)"), "error", None),
    ("in_none", _IN.replace("def in_none(countries, clubs):", "def in_none(countries):"), "error", "arguments"),
    ("in_none", _IN.replace(_IN_RETURN, "    if len(countries) == -1:\n    " + _IN_RETURN), "wrong", "unreached"),
    ("in_none", _IN.replace("return ", "answer = "), "wrong", "no-return"),
    ("in_none", _IN.replace(_IN_RETURN, "    print(countries - inside)\n"), "wrong", "prints"),
    ("in_none", _IN + "    more = ...\n", "wrong", "dots-left"),
    ("in_none", "x = 1\n", "wrong", "no-function"),
    ("how_many", _HM_START, "empty", None),
    ("how_many", "", "empty", None),
    ("how_many", _HM, "correct", None),
    ("how_many", _hm("country in set(members)"), "correct", None),
    ("how_many", _hm("members.__contains__(country)"), "correct", None),
    ("how_many", _hm("not country not in members"), "correct", None),
    ("how_many", _HM.replace("counts[country] = counts[country] + 1", "counts[country] += 1"), "correct", None),
    ("how_many", _HM_ONE, "almost", None),
    ("how_many", _HM_EQUAL, "wrong", "equal"),
    ("how_many", _HM_NOT, "wrong", "not"),
    ("how_many", _HM_QUOTED, "wrong", "quoted"),
    ("how_many", _hm("country in members", "counts[country] + 2"), "wrong", None),
    ("how_many", _HM_REVERSED, "error", "reversed"),
    ("how_many", _hm("country in members)"), "error", None),
    ("how_many", _HM.replace("def how_many(countries, clubs):", "def how_many(countries):"), "error", "arguments"),
    ("how_many", _HM.replace("    return counts\n", "    if len(counts) == -1:\n        return counts\n"), "wrong",
     "unreached"),
    ("how_many", _HM.replace("return ", "answer = "), "wrong", "no-return"),
    ("how_many", _HM.replace("    return counts\n", "    print(counts)\n"), "wrong", "prints"),
    ("how_many", _HM + "    more = ...\n", "wrong", "dots-left"),
    ("how_many", "x = 1\n", "wrong", "no-function"),
    ("spread", _SP_START, "empty", None),
    ("spread", "", "empty", None),
    ("spread", _SP, "correct", None),
    ("spread", _sp("1 + bars[number]"), "correct", None),
    ("spread", _sp("bars.get(number) + 1"), "correct", None),
    ("spread", _SP.replace("bars[number] = bars[number] + 1", "bars[number] += 1"), "correct", None),
    ("spread", _SP_TWO, "almost", None),
    ("spread", _SP_NUMBER, "wrong", "number"),
    ("spread", _SP_DOWN, "wrong", "down"),
    ("spread", _SP_QUOTED, "wrong", "quoted"),
    ("spread", _sp("bars[number] * 2"), "almost", None),
    ("spread", _sp("bars[number] + 1)"), "error", None),
    ("spread", _sp("bars[count] + 1"), "error", None),
    ("spread", _SP.replace("def spread(counts):", "def spread(counts, clubs):"), "error", "arguments"),
    ("spread", _SP.replace("    return bars\n", "    if len(bars) == -1:\n        return bars\n"), "wrong",
     "unreached"),
    ("spread", _SP.replace("return ", "answer = "), "wrong", "no-return"),
    ("spread", _SP.replace("    return bars\n", "    print(bars)\n"), "wrong", "prints"),
    ("spread", _SP + "    more = ...\n", "wrong", "dots-left"),
    ("spread", "x = 1\n", "wrong", "no-function"),
]
