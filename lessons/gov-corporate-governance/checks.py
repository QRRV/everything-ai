# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-corporate-governance: independent gives the directors with no job at the company and less
than 1 percent of its shares; majority gives the first year in which a trust elects a majority of the board;
catastrophic gives the concerns that cross a threshold for catastrophic risk of California's SB 53.

Sources, read on 3 December 2026.
- OpenAI, OpenAI announces leadership transition, 17 November 2023,
  https://openai.com/index/openai-announces-leadership-transition/: the board removed its CEO, Sam Altman, after a
  review in which it concluded that the CEO was "not consistently candid in" communications with the board; OpenAI,
  Inc. is "the 501(c)(3) that acts as the overall governing body for all OpenAI activities."; Mira Murati became interim
  CEO; the board then consisted of Ilya Sutskever, Adam D'Angelo, Tasha McCauley and Helen Toner; "it remains the
  fundamental governance responsibility of the board to advance OpenAI's mission"; "The majority of the board is
  independent, and the independent directors do not hold equity in OpenAI."
- OpenAI, Sam Altman returns as CEO, OpenAI has a new initial board, 29 November 2023,
  https://openai.com/index/sam-altman-returns-as-ceo-openai-has-a-new-initial-board/: "I am returning to OpenAI as
  CEO."; the new initial board, "Bret Taylor (Chair), Larry Summers, and Adam D'Angelo."; "this Board will include a
  non-voting observer for Microsoft."; "an independent committee of the Board to oversee a review of the recent
  events."
- OpenAI, Built to Benefit Everyone, Bret Taylor, 28 October 2025, https://openai.com/index/built-to-benefit-everyone:
  the nonprofit is "now called the OpenAI Foundation."; the for-profit is "now a public benefit corporation, called
  OpenAI Group PBC."; "The OpenAI Foundation controls the for-profit business."; after "nearly a year of engaging in
  constructive dialogue with the offices of the Attorneys General of California and Delaware." OpenAI, Our structure,
  https://openai.com/our-structure/: "the OpenAI Foundation appoints all members of the board of directors of OpenAI
  Group."; the Foundation holds a 26% stake in OpenAI Group, Microsoft "roughly 27%", and "the remaining 47% is held by
  current and former employees and investors."
- Anthropic, The Long-Term Benefit Trust, 19 September 2023, https://www.anthropic.com/news/the-long-term-benefit-trust:
  "Anthropic is a Delaware Public Benefit Corporation, or PBC."; its public benefit is "the responsible development and
  maintenance of advanced AI for the long-term benefit of humanity."; "The Trust is an independent body of five
  financially disinterested members with an authority to select and remove a portion of our Board"; "Trustees serve
  one-year terms."; "future Trustees will be elected by a vote of the Trustees."; "in any event, the Trust will elect a
  majority of the board within 4 years."; the arrangement can change "without the consent of the Trustees if
  sufficiently large supermajorities of the stockholders agree."; "The required supermajorities increase as the
  Trust's power phases in."; the PBC form "makes it legally permissible for directors to balance public interests with
  the maximization of stockholder value", and "it does not make the directors of the corporation directly accountable
  to other stakeholders". Harvard Law School Forum on Corporate Governance, 28 October 2023, by outside counsel of
  Anthropic, https://corpgov.law.harvard.edu/2023/10/28/anthropic-long-term-benefit-trust/: "The number will initially
  be one out of the company's five directors, and will increase to two and eventually three"; "upon the passage of time
  or the achievement of certain fundraising milestones."
- Delaware Code, title 8, chapter 1, subchapter XV, https://delcode.delaware.gov/title8/c001/sc15/index.html: section 362,
  a public benefit corporation is a for-profit corporation "that is intended to produce a public benefit or public
  benefits and to operate in a responsible and sustainable manner."; it "shall be managed in a manner that balances the
  stockholders' pecuniary interests", the best interests of those materially affected by its conduct, and its public
  benefit; section 366, it "shall no less than biennially provide its stockholders with a statement as to the
  corporation's promotion" of that benefit.
- The Institute of Internal Auditors (IIA), The IIA's Three Lines Model, July 2020,
  https://www.theiia.org/globalassets/documents/resources/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense-july-2020/three-lines-model-updated-english.pdf:
  the governing body "Accepts accountability to stakeholders for oversight of the organization."
- AI Act, Article 87, https://artificialintelligenceact.eu/article/87/: "Directive (EU) 2019/1937 shall apply to the
  reporting of infringements of this Regulation", and to the protection of the people who report them; the page: "Comes
  into force 2 August 2026, according to Article 113."
- California SB 53, signed on 29 September 2025. Greenberg Traurig, 22 October 2025,
  https://www.gtlaw.com/en/insights/2025/10/california-expands-whistleblower-retaliation-protections-for-employees-in-the-ai-sector:
  "The law takes effect Jan. 1, 2026."; "Covered employees include any employee responsible for assessing, managing, or
  addressing risk."; a catastrophic risk is "a foreseeable and material risk that a developer's development, storage,
  use or deployment of a frontier model" contributes to the death of or serious injury to more than 50 people, or to
  more than one billion dollars in damage, in a single incident; large frontier developers must "implement a
  reasonable internal process for covered employees to anonymously report concerns about catastrophic risks.";
  "Employers must provide monthly updates to the reporting employee on the status of investigations." Mayer Brown,
  1 October 2025,
  https://www.mayerbrown.com/en/insights/publications/2025/10/california-enacts-sb-53-creating-new-requirements-for-developers-of-frontier-artificial-intelligence-models-and-related-whistleblower-provisions:
  protected is a disclosure that the activities of a frontier developer "pose a specific and substantial danger to
  public health or safety resulting from catastrophic risk, or violate the Act."; "A frontier developer cannot prevent
  or retaliate against such employees for disclosing." The office of Senator Wiener, 29 September 2025,
  https://sd11.senate.ca.gov/node/1398: "Protects employees who reveal evidence of critical risk or violations of the
  act by AI developers."

The company Lumen AI, its board, its trust and the concerns are made up by the course. Not legal advice. The pictures
show the learner's values with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-corporate-governance"
LANGS = ("en", "nl")

# A made-up AI company, Lumen AI. Its board of directors: for each director, the job the director has at the company
# ("none" for no job) and the share of the company the director owns, in percent. By the company's rule, a director
# is independent with no job at the company and less than 1 percent of the shares.
BOARD = {
    "Rivera": {"job": "CEO", "shares": 6},
    "Chen": {"job": "none", "shares": 0},
    "Okafor": {"job": "none", "shares": 12},
    "Novak": {"job": "CTO", "shares": 0.5},
    "Haddad": {"job": "none", "shares": 0.2},
    "Lind": {"job": "none", "shares": 0},
    "Sato": {"job": "none", "shares": 2},
}

# A trust elects some of the directors, and the board grows: for each year, the year, the seats the trust elects and
# the seats on the board.
TRUST = [(2024, 1, 5), (2025, 2, 5), (2026, 3, 7), (2027, 4, 7)]

# Concerns that staff of a made-up frontier developer raised about a model: a name, the people who could die or be
# seriously injured, and the damage in millions of dollars, each for a single incident. By California's SB 53, a
# catastrophic risk means more than 50 people or more than 1000 million dollars.
CONCERNS = [("C-1", 0, 300), ("C-2", 120, 50), ("C-3", 10, 1500), ("C-4", 30, 600), ("C-5", 5, 20), ("C-6", 60, 2000)]
PEOPLE, MILLIONS = 50, 1000


def independent(board):
    found = []
    for name, entry in board.items():
        if entry["job"] == "none" and entry["shares"] < 1:
            found.append(name)
    return found


def majority(schedule):
    for year, trust, seats in schedule:
        if trust * 2 > seats:
            return year
    return 0


def catastrophic(concerns):
    found = []
    for name, harmed, damage in concerns:
        if harmed > 50 or damage > 1000:
            found.append(name)
    return found


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up data."""
    found = independent(BOARD)
    return {
        "directors": len(BOARD),
        "independent": found,
        "majority_independent": len(found) * 2 > len(BOARD),
        "years": len(TRUST),
        "majority": majority(TRUST),
        "three_of_five": 3 * 2 > 5,
        "concerns": len(CONCERNS),
        "catastrophic": catastrophic(CONCERNS),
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
        "title": "Who controls an AI company",
        "caption": "Owners elect the board; staff can report a risk",
        "owners": ["stockholders", "a foundation", "a trust"],
        "elect": "elect",
        "board": ["board of directors", "oversees the executives"],
        "hire": "hires and fires",
        "ceo": ["CEO and executives", "run the company day to day"],
        "lead": "lead",
        "staff": ["staff", "see risks first"],
        "report": "report a risk",
        "authority": ["an authority", "such as a regulator"],
        "bottom": "Whistleblower protection: no punishment for a lawful report",
        "alt": "Who controls an AI company. At the top, the owners: stockholders, a foundation or a trust, alone or "
               "together. They elect the board of directors, which oversees the executives. The board hires and "
               "fires the CEO, and the CEO and the other executives run the company day to day. They lead the staff, "
               "who see risks first. A member of staff can report a risk to an authority, such as a regulator. "
               "Under it all, whistleblower protection: no punishment for a lawful report.",
    },
    "nl": {
        "title": "Wie een AI-bedrijf bestuurt",
        "caption": "Eigenaren kiezen het bestuur; personeel kan melden",
        "owners": ["aandeelhouders", "een stichting", "een trust"],
        "elect": "kiezen",
        "board": ["raad van bestuur", "houdt toezicht op de directie"],
        "hire": "benoemt en ontslaat",
        "ceo": ["CEO en directie", "leiden het bedrijf elke dag"],
        "lead": "leiden",
        "staff": ["personeel", "ziet risico's als eerste"],
        "report": "meldt een risico",
        "authority": ["een autoriteit", "zoals een toezichthouder"],
        "bottom": "Klokkenluidersbescherming: geen straf voor een melding",
        "alt": "Wie een AI-bedrijf bestuurt. Bovenaan de eigenaren: aandeelhouders, een stichting of een trust, alleen "
               "of samen. De eigenaren kiezen de raad van bestuur. Het bestuur houdt toezicht op de directie, en "
               "benoemt en ontslaat de CEO; de CEO en de rest van de directie leiden het bedrijf elke dag. De "
               "directie leidt het personeel, dat risico's als eerste ziet. Iemand van het personeel kan een risico "
               "melden bij een autoriteit, zoals een toezichthouder. Onder alles staat klokkenluidersbescherming: "
               "geen straf voor een melding, zolang de melding binnen de wet blijft.",
    },
}

_OX = (8.0, 116.0, 224.0)   # the left edge of each owner's box
_OW = 98.0                  # the width of an owner's box


def _arrow_down(x: float, y1: float, y2: float, stroke: str) -> list:
    return [_line(x, y1, x, y2, stroke, 1.2), _line(x - 3, y2 - 4, x, y2, stroke, 1.2),
            _line(x + 3, y2 - 4, x, y2, stroke, 1.2)]


def _block(x: float, y: float, w: float, h: float, words: list, ink: str, ink2: str, ink3: str) -> list:
    """A box with a bold line and a small line under it, both in the middle."""
    return [_rect(x, y, w, h, "var(--ea-inset)", ink3, rx=4), _t(x + w / 2, y + 13, words[0], 9.5, 700, ink, "middle"),
            _t(x + w / 2, y + 24, words[1], 8, 500, ink2, "middle")]


def idea_picture(lang: str) -> str:
    """From top to bottom: the owners, who elect the board of directors; the board, which hires and fires the CEO; the
    executives, who lead the staff; and a member of staff reporting a risk to an authority, with whistleblower
    protection under it all. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    for k, x in enumerate(_OX):
        parts += [_rect(x, 40, _OW, 22, "var(--ea-inset)", ink3, rx=4),
                  _t(x + _OW / 2, 55, w["owners"][k], 9, 700, ink, "middle")]
        parts += _arrow_down(x + _OW / 2, 62, 84, ink2)
    parts.append(_t(_OX[1] + _OW / 2 + 6, 77, w["elect"], 8, 500, ink2))
    parts += _block(8, 86, 314, 30, w["board"], ink, ink2, ink3)
    parts += _arrow_down(165, 116, 134, ink2)
    parts.append(_t(171, 129, w["hire"], 8, 500, ink2))
    parts += _block(8, 136, 314, 30, w["ceo"], ink, ink2, ink3)
    parts += _arrow_down(68, 166, 184, ink2)
    parts.append(_t(74, 179, w["lead"], 8, 500, ink2))
    parts += _block(8, 186, 120, 30, w["staff"], ink, ink2, ink3)
    parts += _block(202, 186, 120, 30, w["authority"], ink, ink2, ink3)
    parts += [_line(129, 201, 200, 201, ink2, 1.2), _line(196, 198, 200, 201, ink2, 1.2),
              _line(196, 204, 200, 201, ink2, 1.2), _t(165, 196, w["report"], 8, 500, ink2, "middle")]
    y = 228
    parts += [_line(8, y, 322, y, ink3, 1), _line(8, y - 4, 8, y, ink3, 1), _line(322, y - 4, 322, y, ink3, 1),
              _t(165, y + 15, w["bottom"], 9, 700, ink, "middle")]
    return _svg(y + 24, w["alt"], parts)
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



# ======== the pictures of the learner's own functions ==================================================================

YOURS_TEXT = {
    "en": {
        "independent": {
            "title": "Your independent, director by director",
            "intro": "A row for each director of `C.BOARD`, with the job and the shares, a box when the director has "
                     "no job at the company and a box when the shares are under 1 percent; a filled cell for each "
                     "director your `independent(C.BOARD)` gives. A dashed outline: what the course gives, where "
                     "yours differs.",
            "none": "Here your function gives no list of directors. As soon as it gives one, the picture follows.",
            "right": "Right: Chen, Haddad and Lind have both boxes. Novak owns 0.5 percent and works at the company "
                     "as CTO; Okafor and Sato have no job there and own too much. Three of seven is not a majority.",
            "either": "Your list holds every director with at least one of the two boxes, Okafor with 12 percent "
                      "too. Should a director have both?",
            "job": "Your list holds every director with no job at the company, Okafor and Sato too. What about the "
                   "shares?",
            "shares": "Your list holds every director with under 1 percent, Novak too, the CTO. What about the job?",
            "zero": "Your list holds only Chen and Lind, with no shares at all. Does Haddad, with 0.2 percent, own 1 "
                    "percent or more?",
            "opposite": "Your list holds the directors who are not independent: Rivera, Okafor, Novak and Sato. "
                        "Which way round does your condition go?",
            "everything": "Your list holds every director, Rivera the CEO too. Who counts as independent?",
            "empty": "Your list is empty: no director is independent. Does Chen, Haddad or Lind miss a box?",
            "off": "Some cells differ from the course. Does your condition keep a director only with no job and "
                   "under 1 percent of the shares?",
            "elsewhere": "Right for these directors, but not in every case of the check. Is a director with exactly "
                         "1 percent under 1 percent?",
            "heads": ["director", "job", "shares", "no job", "under 1%", "yours"],
            "jobs": {"CEO": "CEO", "CTO": "CTO", "none": "none"},
            "extra": "Not a director of C.BOARD: {names}",
            "count": "right for {n} of 7 directors",
        },
        "majority": {
            "title": "Your majority, year by year",
            "intro": "A row for each year of `C.TRUST`, with a square for each seat on the board, filled for the "
                     "seats the trust elects, and a dashed line at half the board; a filled cell at the year your "
                     "`majority(C.TRUST)` gives. A dashed outline: what the course gives, where yours differs.",
            "none": "Here your function gives no year. As soon as it gives a number, the picture follows.",
            "right": "Right: in 2027 the trust elects 4 of the 7 seats, past the dashed line. In 2026 it elects 3, "
                     "which would have been a majority of the old board of 5, but the board grew to 7.",
            "minority": "Your function gives 2024, when the trust elects 1 of 5 seats. Is 1 of 5 a majority?",
            "three": "Your function gives 2026, when the trust elects 3 seats. Is 3 of 7 a majority?",
            "never": "Your function gives 0: never a majority. Does the trust pass the dashed line in 2027?",
            "off": "Your year differs from the course. Does your condition hold when the trust elects more than half "
                   "of the seats?",
            "elsewhere": "Right for these years, but not in every case of the check. Is exactly half of the seats a "
                         "majority?",
            "heads": ["year", "seats on the board", "yours"],
            "filled": "filled: elected by the trust",
            "half": "dashed: half of the board",
            "result": "your majority: {n}",
            "nothing": "your majority: none (0)",
        },
        "catastrophic": {
            "title": "Your catastrophic, concern by concern",
            "intro": "Each concern of `C.CONCERNS` as a point: the people who could die or be seriously injured "
                     "across, the damage in millions of dollars up. The dashed lines are the thresholds of 50 people "
                     "and 1000 million, and the gray area lies past at least one of them. A ring around each concern "
                     "your `catastrophic(C.CONCERNS)` gives; a dashed circle: what the course gives, where yours "
                     "differs.",
            "none": "Here your function gives no list of concerns. As soon as it gives one, the picture follows.",
            "right": "Right: C-2, C-3 and C-6 lie in the gray area. C-2 crosses only the line of people, C-3 only the "
                     "line of money, and one line is enough; C-4, with 30 people and 600 million, stays under both.",
            "both": "Your list holds only C-6, past both lines. Is one line not enough?",
            "people": "Your list holds only the concerns past the line of 50 people. What about C-3, with 1500 "
                      "million dollars?",
            "money": "Your list holds only the concerns past the line of 1000 million. What about C-2, with 120 "
                     "people?",
            "below": "Your list holds the concerns under both lines. Which way round do the comparisons go?",
            "everything": "Your list holds every concern, C-5 too, with 5 people and 20 million. When is a risk "
                          "catastrophic?",
            "empty": "Your list is empty: no concern crosses a line. Do C-2, C-3 and C-6 lie in the gray area?",
            "off": "Some rings differ from the course. Does your condition hold when `harmed` is more than 50, or "
                   "`damage` is more than 1000?",
            "elsewhere": "Right for these concerns, but not in every case of the check. Does a concern right on a "
                         "line cross it?",
            "people_axis": "people",
            "money_axis": "million dollars",
            "ring": "ring: in your list",
            "extra": "Not a concern of C.CONCERNS: {names}",
            "count": "right for {n} of 6 concerns",
        },
        "yours": {"independent": "your independent", "majority": "your majority",
                  "catastrophic": "your catastrophic"},
        "alt": {"independent": "Your independent for the directors of C.BOARD: {rows}.",
                "majority": "Your majority for the years of C.TRUST: {rows}.",
                "catastrophic": "Your catastrophic for the concerns of C.CONCERNS: {rows}."},
    },
    "nl": {
        "independent": {
            "title": "Jouw independent, per bestuurder",
            "intro": "Een rij voor elke bestuurder van `C.BOARD`, met de functie en de aandelen, een vakje als de "
                     "bestuurder geen functie in het bedrijf heeft en een vakje bij minder dan 1 procent van de "
                     "aandelen; een gevulde cel voor elke bestuurder in de uitkomst van jouw "
                     "`independent(C.BOARD)`. Een gestreepte rand: wat de course geeft, waar het jouwe verschilt.",
            "none": "Hier geeft je functie geen lijst met bestuurders. De afbeelding volgt zodra je functie er een "
                    "geeft.",
            "right": "Goed: Chen, Haddad en Lind hebben beide vakjes. Novak bezit 0,5 procent, en werkt als CTO in het "
                     "bedrijf; Okafor en Sato hebben geen functie in het bedrijf, en te veel aandelen. Drie van de "
                     "zeven is geen meerderheid.",
            "either": "Je lijst bevat elke bestuurder met minstens één van de twee vakjes, ook Okafor met 12 procent. "
                      "Hoort een bestuurder beide vakjes te hebben?",
            "job": "Je lijst bevat elke bestuurder zonder functie in het bedrijf, ook Okafor en Sato. Hoe zit het met "
                   "de aandelen?",
            "shares": "Je lijst bevat elke bestuurder met minder dan 1 procent, ook Novak, de CTO. Hoe zit het met de "
                      "functie?",
            "zero": "Je lijst bevat alleen Chen en Lind, zonder aandelen. Bezit Haddad, met 0,2 procent, 1 procent of "
                    "meer?",
            "opposite": "Je lijst bevat de afhankelijke bestuurders: Rivera, Okafor, Novak en Sato. Welke kant op "
                        "gaat je voorwaarde?",
            "everything": "Je lijst bevat elke bestuurder, ook Rivera, de CEO. Wie telt als onafhankelijk?",
            "empty": "Je lijst is leeg: geen enkele bestuurder is onafhankelijk. Mist Chen, Haddad of Lind een vakje?",
            "off": "Sommige cellen verschillen van de course. Houdt je voorwaarde een bestuurder alleen over zonder "
                   "functie en met minder dan 1 procent van de aandelen?",
            "elsewhere": "Goed voor deze bestuurders, maar niet in elk geval van de check. Zit een bestuurder met "
                         "precies 1 procent onder de 1 procent?",
            "heads": ["bestuurder", "functie", "aandelen", "geen functie", "onder 1%", "jouw"],
            "jobs": {"CEO": "CEO", "CTO": "CTO", "none": "geen"},
            "extra": "Geen bestuurder van C.BOARD: {names}",
            "count": "goed voor {n} van de 7 bestuurders",
        },
        "majority": {
            "title": "Jouw majority, per jaar",
            "intro": "Een rij voor elk jaar van `C.TRUST`, met een vierkantje voor elke zetel in het bestuur, gevuld "
                     "voor de zetels van de trust, en een gestreepte lijn op de helft van het bestuur; een gevulde cel "
                     "bij het jaar in de uitkomst van jouw `majority(C.TRUST)`. Een gestreepte rand: wat de course "
                     "geeft, waar het jouwe verschilt.",
            "none": "Hier geeft je functie geen jaar. De afbeelding volgt zodra je functie een getal geeft.",
            "right": "Goed: in 2027 kiest de trust 4 van de 7 zetels, voorbij de gestreepte lijn. In 2026 kiest de "
                     "trust er 3, een meerderheid in het oude bestuur van 5, maar het bestuur groeide naar 7.",
            "minority": "Je functie geeft 2024, met 1 van de 5 zetels voor de trust. Is 1 van de 5 een meerderheid?",
            "three": "Je functie geeft 2026, met 3 zetels voor de trust. Is 3 van de 7 een meerderheid?",
            "never": "Je functie geeft 0: nooit een meerderheid. Komt de trust in 2027 voorbij de gestreepte lijn?",
            "off": "Je jaar verschilt van de course. Klopt je voorwaarde als de trust meer dan de helft van de zetels "
                   "kiest?",
            "elsewhere": "Goed voor deze jaren, maar niet in elk geval van de check. Is precies de helft van de "
                         "zetels een meerderheid?",
            "heads": ["jaar", "zetels in het bestuur", "jouw"],
            "filled": "gevuld: gekozen door de trust",
            "half": "gestreept: de helft van het bestuur",
            "result": "jouw majority: {n}",
            "nothing": "jouw majority: geen (0)",
        },
        "catastrophic": {
            "title": "Jouw catastrophic, per zorgpunt",
            "intro": "Elk zorgpunt van `C.CONCERNS` als punt: naar rechts de mensen die zouden kunnen sterven of "
                     "ernstig gewond raken, naar boven de schade in miljoenen dollars. De gestreepte lijnen zijn de "
                     "drempels van 50 mensen en 1000 miljoen, en het grijze vlak ligt voorbij minstens één drempel. "
                     "Een ring om elk zorgpunt in de uitkomst van jouw `catastrophic(C.CONCERNS)`; een gestreepte "
                     "cirkel: wat de course geeft, waar het jouwe verschilt.",
            "none": "Hier geeft je functie geen lijst met zorgpunten. De afbeelding volgt zodra je functie er een "
                    "geeft.",
            "right": "Goed: C-2, C-3 en C-6 liggen in het grijze vlak. C-2 gaat alleen over de drempel voor mensen, "
                     "C-3 alleen over de drempel voor geld, en één drempel is genoeg; C-4, met 30 mensen en 600 "
                     "miljoen, blijft onder beide.",
            "both": "Je lijst bevat alleen C-6, voorbij beide drempels. Is één drempel niet genoeg?",
            "people": "Je lijst bevat alleen de zorgpunten voorbij de drempel van 50 mensen. Hoe zit het met C-3, met "
                      "1500 miljoen dollar?",
            "money": "Je lijst bevat alleen de zorgpunten voorbij de drempel van 1000 miljoen. Hoe zit het met C-2, "
                     "met 120 mensen?",
            "below": "Je lijst bevat de zorgpunten onder beide drempels. Welke kant op gaan de vergelijkingen?",
            "everything": "Je lijst bevat elk zorgpunt, ook C-5, met 5 mensen en 20 miljoen. Wanneer is een risico "
                          "catastrofaal?",
            "empty": "Je lijst is leeg: geen enkel zorgpunt gaat over een drempel. Liggen C-2, C-3 en C-6 in het "
                     "grijze vlak?",
            "off": "Sommige ringen verschillen van de course. Klopt je voorwaarde als `harmed` meer is dan 50, of "
                   "`damage` meer dan 1000?",
            "elsewhere": "Goed voor deze zorgpunten, maar niet in elk geval van de check. Gaat een zorgpunt precies "
                         "op een drempel er overheen?",
            "people_axis": "mensen",
            "money_axis": "miljoen dollar",
            "ring": "ring: in jouw lijst",
            "extra": "Geen zorgpunt van C.CONCERNS: {names}",
            "count": "goed voor {n} van de 6 zorgpunten",
        },
        "yours": {"independent": "jouw independent", "majority": "jouw majority",
                  "catastrophic": "jouw catastrophic"},
        "alt": {"independent": "Jouw independent voor de bestuurders van C.BOARD: {rows}.",
                "majority": "Jouw majority voor de jaren van C.TRUST: {rows}.",
                "catastrophic": "Jouw catastrophic voor de zorgpunten van C.CONCERNS: {rows}."},
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"
_SHOWN = 8   # the most items a message writes out


def _items(v) -> list | None:
    """The learner's answer as a list: a set, list or tuple of names, or of uses written as tuples of names; None for
    anything else."""
    if not isinstance(v, (set, frozenset, list, tuple)):
        return None
    if all(isinstance(x, str) for x in v):
        return list(v)
    if all(isinstance(x, tuple) and all(isinstance(p, str) for p in x) for x in v):
        return list(v)
    return None


def _same(a, b) -> bool:
    """The same items in any container: a set, a list or a tuple, each item once; anything else compares as a
    value."""
    ia, ib = _items(a), _items(b)
    if ia is not None and ib is not None:
        return len(ia) == len(set(ia)) and set(ia) == set(ib)
    return check.same_value(a, b)


def _item_code(x) -> str:
    """One name, or one use, as the lessons write it in code: ("voice team", "calls", "training")."""
    if isinstance(x, tuple):
        return "(" + ", ".join(check._as_code(p) for p in x) + ")"
    return check._as_code(x)


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a set by its items from A to Z, a list or tuple in
    its own order, anything else as Python prints it. Text with a backtick or a brace goes in a code element with the
    braces as entities, so it cannot read as a placeholder."""
    items = _items(v)
    if items is None or isinstance(v, str):
        text_ = check._as_value(v)
    else:
        if isinstance(v, (set, frozenset)):
            items, open_, close = sorted(items), "{", "}"
        elif isinstance(v, tuple):
            open_, close = "(", ")"
        else:
            open_, close = "[", "]"
        if not items:
            return "`set()`" if open_ == "{" else f"`{open_}{close}`"
        inner = ", ".join(_item_code(x) for x in items[:_SHOWN])
        if len(items) > _SHOWN:
            return {"en": f"`{open_}{inner}, …{close}` ({len(items)} items in all)",
                    "nl": f"`{open_}{inner}, …{close}` ({len(items)} items in totaal)"}
        text_ = f"{open_}{inner}{close}"
    if "`" not in text_ and "{" not in text_ and "}" not in text_:
        return f"`{text_}`"
    if isinstance(v, (set, frozenset)) and "`" not in text_ and not any("{" in x or "}" in x for x in items):
        return f"`{text_}`"
    return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"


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
    return [x[:width] for x in out]


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _cell(x: float, y: float, mine: bool, good: bool) -> list:
    """One cell for the learner's answer: filled when the answer holds the item, with a dashed outline when it
    differs from the course's."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = []
    if mine:
        out.append(_rect(x, y, 26, 10, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss,
                         rx=2))
    elif good:
        out.append(f'<circle cx="{x + 13:.1f}" cy="{y + 5:.1f}" r="1.3" style="fill:{ink3}"/>')
    if not good:
        out.append(_rect(x - 2, y - 2, 30, 14, "none", ink, "2 1.5", rx=3))
    return out


def _mark(x: float, y: float, on: bool) -> list:
    """A fact of the course's data, in ink: a box when it holds, a short dash when it does not."""
    if on:
        return [_rect(x, y, 26, 10, "var(--ea-inset)", "var(--ea-ink-2)", rx=2)]
    return [_line(x + 10, y + 5, x + 16, y + 5, "var(--ea-ink-3)", 1)]


def _item_text(x) -> str:
    return " / ".join(x) if isinstance(x, tuple) else x


def _foot(w, parts: list, y: float, right_: int, off: bool, extra: list) -> float:
    """The rule, the count and the learner's items that the course does not know, escaped and cut; gives the height
    of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    lines = _wrap(w["extra"].format(names=", ".join(sorted(_item_text(x) for x in extra))), 70) if extra else []
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 27 + 10 * j, line, 8, 500, _COLORS[1]))
    return y + 22 + 10 * len(lines)


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])




def _circle(x: float, y: float, r: float, fill: str, stroke: str = "none", width: float = 1.2, dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _pct(share: float, lang: str) -> str:
    """A share in percent as the lesson writes it: 6% and 0.5% in English, 0,5% in Dutch."""
    text_ = f"{share:g}%"
    return text_.replace(".", ",") if lang == "nl" else text_


_CX = 290.0   # the column of the learner's cells
_ICOLS = (8.0, 64.0, 108.0, 170.0, 226.0)   # the columns of independent: director, job, shares, the two boxes


def independent_picture(seen) -> str:
    """A row for each director, with the job, the shares, a box for no job and a box for under 1 percent, and a cell
    for each director the learner's independent gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["independent"]
    fn = _fn(seen)
    got = _items(_call(lambda: fn(copy.deepcopy(BOARD)))) if fn else None
    if got is None or any(not isinstance(x, str) for x in got):
        return _none(w)
    mine, want = set(got), set(independent(BOARD))
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    heads = w["heads"]
    parts = [_t(_ICOLS[0], 40, heads[0], 8, 700, ink2), _t(_ICOLS[1], 40, heads[1], 8, 700, ink2),
             _t(_ICOLS[2], 40, heads[2], 8, 700, ink2), _t(_ICOLS[3] + 13, 40, heads[3], 8, 700, ink2, "middle"),
             _t(_ICOLS[4] + 13, 40, heads[4], 8, 700, ink2, "middle"), _t(_CX + 13, 40, heads[5], 8, 700, ink2, "middle")]
    y0, row = 48.0, 17.0
    right_ = 0
    for r, (name, entry) in enumerate(BOARD.items()):
        y = y0 + r * row
        good = (name in mine) == (name in want)
        right_ += good
        parts += [_t(_ICOLS[0], y + 8.5, name, 8.5, 500, ink2), _t(_ICOLS[1], y + 8.5, w["jobs"][entry["job"]], 8.5, 500, ink2),
                  _t(_ICOLS[2], y + 8.5, _pct(entry["shares"], lang), 8.5, 500, ink2)]
        parts += _mark(_ICOLS[3], y, entry["job"] == "none")
        parts += _mark(_ICOLS[4], y, entry["shares"] < 1)
        parts += _cell(_CX, y, name in mine, good)
    height = _foot(w, parts, y0 + len(BOARD) * row + 6, right_, off, sorted(mine - set(BOARD)))
    if off:
        def where(test):
            return {n for n, e in BOARD.items() if test(e["job"] == "none", e["shares"])}
        if mine == where(lambda free, s: free or s < 1):
            key = "either"
        elif mine == where(lambda free, s: free):
            key = "job"
        elif mine == where(lambda free, s: s < 1):
            key = "shares"
        elif mine == where(lambda free, s: free and s == 0):
            key = "zero"
        elif mine == where(lambda free, s: not free or s >= 1):
            key = "opposite"
        elif mine >= set(BOARD):
            key = "everything"
        elif not mine:
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, independent):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("independent", lang, parts, height, off, [n for n in BOARD if n in mine], note)


_MX, _MS = 56.0, 22.0   # majority: the left edge of the seats and the width of one seat


def majority_picture(seen) -> str:
    """A row for each year, with a square for each seat on the board, filled for the seats of the trust, a dashed line
    at half the board, and a cell at the year the learner's majority gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["majority"]
    fn = _fn(seen)
    got = _call(lambda: fn(copy.deepcopy(TRUST))) if fn else None
    if type(got) is not int:
        return _none(w)
    want = majority(TRUST)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t(_MX, 40, heads[1], 8, 700, ink2),
             _t(_CX + 13, 40, heads[2], 8, 700, ink2, "middle")]
    y0, row = 50.0, 22.0
    for r, (year, trust, seats) in enumerate(TRUST):
        y = y0 + r * row
        parts.append(_t(8, y + 10, str(year), 8.5, 500, ink2))
        for k in range(seats):
            fill = ink2 if k < trust else "var(--ea-inset)"
            parts.append(_rect(_MX + k * _MS, y, _MS - 5, 13, fill, ink3, rx=2))
        half = _MX + seats / 2 * _MS - 2.5
        parts.append(_line(half, y - 4, half, y + 17, ink, 1.2, "3 2"))
        parts += _cell(_CX, y + 1.5, year == got, (year == got) == (year == want))
    y = y0 + len(TRUST) * row + 4
    parts += [_rect(8, y, 10, 8, ink2, ink3, rx=2), _t(24, y + 7.5, w["filled"], 8, 500, ink2),
              _line(170, y - 1, 170, y + 9, ink, 1.2, "3 2"), _t(178, y + 7.5, w["half"], 8, 500, ink2)]
    y += 18
    result = w["result"].format(n=got) if got else w["nothing"]
    parts += [_line(8, y, 322, y, ink3, 0.8), _t(8, y + 14, result, 9, 700, loss if off else _PRED_TEXT)]
    height = y + 22
    years = [year for year, trust, seats in TRUST]
    if off:
        if got == years[0]:
            key = "minority"
        elif got == years[2]:
            key = "three"
        elif got == 0:
            key = "never"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, majority):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("majority", lang, parts, height, off, [str(got)], note)


_PX0, _PX1, _PY0, _PY1 = 60.0, 300.0, 154.0, 48.0   # catastrophic: the x of 0 and 130 people, the y of 0 and 2200 million
_PAD = 8.0   # the gap between the axes and the points at 0


def _px(people: float) -> float:
    return _PX0 + (_PX1 - _PX0) * people / 130


def _py(millions: float) -> float:
    return _PY0 + (_PY1 - _PY0) * millions / 2200


def catastrophic_picture(seen) -> str:
    """Each concern as a point, people across and damage up, with the two thresholds as dashed lines, the area past
    at least one of them in gray, and a ring around each concern the learner's catastrophic gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["catastrophic"]
    fn = _fn(seen)
    got = _items(_call(lambda: fn(copy.deepcopy(CONCERNS)))) if fn else None
    if got is None or any(not isinstance(x, str) for x in got):
        return _none(w)
    mine, want = set(got), set(catastrophic(CONCERNS))
    names = [n for n, h, d in CONCERNS]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    xp, ym = _px(PEOPLE), _py(MILLIONS)
    left, bottom = _PX0 - _PAD, _PY0 + _PAD   # the axes, a little away from the points at 0
    parts = [_rect(left, _PY1, _PX1 - left, ym - _PY1, "var(--ea-inset)", rx=0),
             _rect(xp, ym, _PX1 - xp, bottom - ym, "var(--ea-inset)", rx=0),
             _line(left, bottom, _PX1, bottom, ink3, 0.8), _line(left, bottom, left, _PY1, ink3, 0.8),
             _line(xp, _PY1, xp, bottom, ink, 1, "4 3"), _line(left, ym, _PX1, ym, ink, 1, "4 3")]
    for people in (0, 50, 100):
        parts += [_line(_px(people), bottom, _px(people), bottom + 3, ink3, 0.8),
                  _t(_px(people), bottom + 13, str(people), 8, 500, ink2, "middle")]
    parts.append(_t(_PX1, bottom + 25, w["people_axis"], 8, 500, ink2, "end"))
    for millions in (0, 1000, 2000):
        parts += [_line(left - 3, _py(millions), left, _py(millions), ink3, 0.8),
                  _t(left - 5, _py(millions) + 3, str(millions), 8, 500, ink2, "end")]
    parts.append(_t(8, _PY1 - 10, w["money_axis"], 8, 500, ink2))
    right_ = 0
    for name, harmed, damage in CONCERNS:
        x, y = _px(harmed), _py(damage)
        good = (name in mine) == (name in want)
        right_ += good
        parts += [_circle(x, y, 3, ink, ink, 1.2), _t(x + 9, y + 3, name, 8, 500, ink2)]
        if name in mine:
            parts.append(_circle(x, y, 6.5, "none", pred if good else loss, 2))
        if not good:
            parts.append(_circle(x, y, 9.5, "none", ink, 1, "2 1.5"))
    y = bottom + 34
    parts += [_circle(12, y + 3, 4.5, "none", pred, 2), _t(22, y + 6, w["ring"], 8, 500, ink2)]
    height = _foot(w, parts, y + 16, right_, off, sorted(mine - set(names)))
    if off:
        def where(test):
            return {n for n, h, d in CONCERNS if test(h, d)}
        if mine == where(lambda h, d: h > PEOPLE and d > MILLIONS):
            key = "both"
        elif mine == where(lambda h, d: h > PEOPLE):
            key = "people"
        elif mine == where(lambda h, d: d > MILLIONS):
            key = "money"
        elif mine == where(lambda h, d: h < PEOPLE and d < MILLIONS):
            key = "below"
        elif mine >= set(names):
            key = "everything"
        elif not mine:
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, catastrophic):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("catastrophic", lang, parts, height, off, [n for n in names if n in mine], note)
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
    """A list or dict of the lesson's, written in the check's messages by its name, such as C.BOARD; the learner's
    function gets its own plain copy."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _written(value) -> str:
    """A value as Python writes it, with double quotes, and the names of a set from A to Z, so that a message reads
    the same in every run."""
    if isinstance(value, (set, frozenset)):
        return "{" + ", ".join(_written(v) for v in sorted(value)) + "}" if value else "set()"
    if isinstance(value, dict):
        return "{" + ", ".join(f"{_written(k)}: {_written(v)}" for k, v in value.items()) + "}"
    if isinstance(value, list):
        return "[" + ", ".join(_written(v) for v in value) + "]"
    if isinstance(value, tuple):
        return "(" + ", ".join(_written(v) for v in value) + ("," if len(value) == 1 else "") + ")"
    return repr(value).replace("'", '"')


def _named(value) -> Named:
    """A list, set or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_BOARD = Named(BOARD, "C.BOARD")
_TRUST = Named(TRUST, "C.TRUST")
_CONCERNS = Named(CONCERNS, "C.CONCERNS")


# exercise 1: independent, the directors with no job at the company and less than 1 percent of the shares
def _in(fill: str) -> str:
    return ("def independent(board):\n    found = []\n    for name, entry in board.items():\n"
            f"        if {fill}:\n            found.append(name)\n    return found\n")


_IN_START = _in("...")
_IN = _in('entry["job"] == "none" and entry["shares"] < 1')
_IN_ONE = _in('entry["job"] == "none" and entry["shares"] <= 1')
_IN_EITHER = _in('entry["job"] == "none" or entry["shares"] < 1')
_IN_JOB = _in('entry["job"] == "none"')
_IN_SHARES = _in('entry["shares"] < 1')
_IN_ZERO = _in('entry["job"] == "none" and entry["shares"] == 0')
_IN_OPPOSITE = _in('entry["job"] != "none" or entry["shares"] >= 1')
_IN_TEXT = _in("'entry[\"job\"] == \"none\" and entry[\"shares\"] < 1'")
_IN_BOARD = _in('board["job"] == "none" and board["shares"] < 1')
_IN_NAME = _in('name["job"] == "none" and name["shares"] < 1')
_IN_QUOTED = _in('entry["job"] == "none" and entry["shares"] < "1"')


# exercise 2: majority, the first year in which the trust elects more than half of the seats
def _ma(fill: str) -> str:
    return ("def majority(schedule):\n    for year, trust, seats in schedule:\n"
            f"        if {fill}:\n            return year\n    return 0\n")


_MA_START = _ma("...")
_MA = _ma("trust * 2 > seats")
_MA_HALF = _ma("trust * 2 >= seats")
_MA_MINORITY = _ma("trust * 2 < seats")
_MA_THREE = _ma("trust >= 3")
_MA_ALL = _ma("trust > seats")
_MA_TEXT = _ma('"trust * 2 > seats"')
_MA_LIST = _ma("schedule * 2 > seats")
_MA_WORD = _ma('trust * 2 > "seats"')


# exercise 3: catastrophic, the concerns past at least one threshold of SB 53
def _ca(fill: str) -> str:
    return ("def catastrophic(concerns):\n    found = []\n    for name, harmed, damage in concerns:\n"
            f"        if {fill}:\n            found.append(name)\n    return found\n")


_CA_START = _ca("...")
_CA = _ca("harmed > 50 or damage > 1000")
_CA_ON = _ca("harmed >= 50 or damage >= 1000")
_CA_BOTH = _ca("harmed > 50 and damage > 1000")
_CA_PEOPLE = _ca("harmed > 50")
_CA_MONEY = _ca("damage > 1000")
_CA_BELOW = _ca("harmed < 50 and damage < 1000")
_CA_TEXT = _ca('"harmed > 50 or damage > 1000"')
_CA_LIST = _ca("harmed > 50 or concerns > 1000")
_CA_WORD = _ca('harmed > "50" or damage > "1000"')

# The visible cases of independent have no director with exactly 1 percent, so that a function with <= 1 gives the
# same; a hidden case holds Reyes, with no job and exactly 1 percent. In the visible cases of majority, the trust never
# holds exactly half of the seats, so that a function with >= gives the same; a hidden case holds a board of four with
# two seats for the trust. The visible cases of catastrophic have no concern right on a threshold, so that a function
# with >= gives the same; a hidden case holds one concern with exactly 50 people and one with exactly 1000 million.


def _key_error(names: tuple):
    """A test on a KeyError for one of names, such as a key the dict does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and bool(e.args) and e.args[0] in names
    return test


def _type_error(*parts: str):
    """A test on a TypeError whose message holds all of parts, such as 'set' and 'str'."""
    def test(e: BaseException) -> bool:
        return isinstance(e, TypeError) and all(p in str(e) for p in parts)
    return test


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_TEXT_MISTAKE = {
    "en": "`{call}` gives {got}, and it should give {want}: with quotes, your condition is a piece of text, and Python "
          "takes any text that is not empty as true. What happens without the quotes?",
    "nl": "`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je voorwaarde een stuk tekst, en "
          "Python ziet elke tekst met inhoud als waar. Wat gebeurt er zonder de aanhalingstekens?",
}


EXERCISES = {
    "independent": FunctionBox(
        name="independent",
        function="independent",
        start=_IN_START,
        solution=_IN,
        visible=[(_BOARD,),
                 (_named({"Ito": {"job": "none", "shares": 0.4}, "Moss": {"job": "CFO", "shares": 0},
                          "Park": {"job": "none", "shares": 3}}),)],
        hidden=[(_named({"Reyes": {"job": "none", "shares": 1}, "Ford": {"job": "none", "shares": 0.9}}),),
                (_named({}),),
                (_named({"Ames": {"job": "none", "shares": 0}, "Bose": {"job": "none", "shares": 0.1}}),),
                (_named({"Cruz": {"job": "COO", "shares": 0}}),)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=independent_picture,
        mistakes=[
            Mistake("either", wrong=_IN_EITHER,
                    en="`{call}` gives {got}, and it should give {want}: with `or`, one of the two parts is enough for "
                       "a director to count as independent. Should a director meet both?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `or` is één van de twee delen genoeg voor "
                       "een onafhankelijke bestuurder. Hoort een bestuurder aan beide te voldoen?"),
            Mistake("job", wrong=_IN_JOB,
                    en="`{call}` gives {got}, and it should give {want}: your condition only looks at the job, so a "
                       "director with no job and a large stake counts too. What about `entry[\"shares\"]`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde kijkt alleen naar de functie, en "
                       "zo telt ook een bestuurder zonder functie met veel aandelen. Hoe zit het met "
                       "`entry[\"shares\"]`?"),
            Mistake("shares", wrong=_IN_SHARES,
                    en="`{call}` gives {got}, and it should give {want}: your condition only looks at the shares, so "
                       "a director who works at the company counts too. What about `entry[\"job\"]`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde kijkt alleen naar de aandelen, "
                       "en zo telt ook een bestuurder met een functie in het bedrijf. Hoe zit het met "
                       "`entry[\"job\"]`?"),
            Mistake("zero", wrong=_IN_ZERO,
                    en="`{call}` gives {got}, and it should give {want}: with `== 0`, a director with a small stake "
                       "under 1 percent drops out. Is a stake of 0.2 percent less than 1 percent?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `== 0` valt een bestuurder met een klein "
                       "belang onder 1 procent af. Is een belang van 0,2 procent kleiner dan 1 procent?"),
            Mistake("opposite", wrong=_IN_OPPOSITE,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the directors who are not "
                       "independent. Which way round do the comparisons go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de afhankelijke bestuurders. "
                       "Welke kant op gaan de vergelijkingen?"),
            Mistake("text", wrong=_IN_TEXT, **_TEXT_MISTAKE),
            Mistake("board", error=_key_error(("job",)),
                    en="With `{call}`, your function stops with a `KeyError`: `board` is the dict of all directors, "
                       "with their names as keys, and it has no key `\"job\"`. Which name in the `for` holds the "
                       "entry of one director?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `board` is de dict met alle bestuurders, met "
                       "de namen als keys, en heeft geen key `\"job\"`. Welke naam in de `for` bevat de gegevens van "
                       "één bestuurder?"),
            Mistake("name", error=_type_error("string indices"),
                    en="With `{call}`, your function stops with a `TypeError`: `name` is the name of a director, a "
                       "piece of text, and text takes no key in square brackets. Which name in the `for` holds the "
                       "dict with the job and the shares?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `name` is de naam van een bestuurder, een "
                       "stuk tekst, en tekst neemt geen key tussen vierkante haken. Welke naam in de `for` bevat de "
                       "dict met de functie en de aandelen?"),
            Mistake("quoted", error=_type_error("'<'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: with quotes, `\"1\"` is a piece of "
                       "text, and `<` cannot compare a number with text. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: met aanhalingstekens is `\"1\"` een stuk "
                       "tekst, en `<` kan een getal niet met tekst vergelijken. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `entry[\"job\"]` is `\"none\"`, and "
                            "`entry[\"shares\"]` is less than 1.",
                      "nl": "Vervang de `...` door een voorwaarde: `entry[\"job\"]` is `\"none\"`, en "
                            "`entry[\"shares\"]` is kleiner dan 1."},
            "arguments": _args_text("board",
                                    {"en": "a dict of directors, each with a dict of the job and the shares",
                                     "nl": "een dict met bestuurders, elk met een dict van de functie en de "
                                           "aandelen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each "
                            "director with no job at the company and less than 1 percent of the shares, and for no "
                            "other?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elke bestuurder "
                            "zonder functie in het bedrijf en met minder dan 1 procent van de aandelen, en voor geen "
                            "enkele andere?"},
            "almost": {"en": "Right for the cases the check shows first, in which no director owns exactly 1 "
                             "percent. But `{call}` gives {got}, and it should give {want}. Is exactly 1 percent less "
                             "than 1 percent?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder bestuurder met precies 1 "
                             "procent. Maar `{call}` geeft {got}, en het moet {want} zijn. Is precies 1 procent minder "
                             "dan 1 procent?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many more independent directors would "
                              "Lumen AI need for a majority of its seven seats?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel onafhankelijke bestuurders komt "
                              "Lumen AI tekort voor een meerderheid van de zeven zetels?"},
        },
    ),
    "majority": FunctionBox(
        name="majority",
        function="majority",
        start=_MA_START,
        solution=_MA,
        visible=[(_TRUST,), (_named([(2030, 1, 3), (2031, 2, 3)]),)],
        hidden=[(_named([(2030, 2, 4), (2031, 3, 4)]),), (_named([]),), (_named([(2024, 1, 5)]),),
                (_named([(2024, 5, 9)]),)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=majority_picture,
        mistakes=[
            Mistake("minority", wrong=_MA_MINORITY,
                    en="`{call}` gives {got}, and it should give {want}: your function finds the first year in which "
                       "the trust elects less than half of the seats. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vindt het eerste jaar waarin de "
                       "trust minder dan de helft van de zetels kiest. Welke kant op gaat de vergelijking?"),
            Mistake("three", wrong=_MA_THREE,
                    en="`{call}` gives {got}, and it should give {want}: with `trust >= 3`, three seats count as a "
                       "majority, whatever the size of the board. Which name holds the seats on the board?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `trust >= 3` tellen drie zetels als "
                       "meerderheid, hoe groot het bestuur ook is. Welke naam bevat het aantal zetels in het "
                       "bestuur?"),
            Mistake("all", wrong=_MA_ALL,
                    en="`{call}` gives {got}, and it should give {want}: with `trust > seats`, the trust would need "
                       "more seats than the board has. How many seats make more than half?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `trust > seats` heeft de trust meer zetels "
                       "nodig dan er in het bestuur zijn. Hoeveel zetels zijn meer dan de helft?"),
            Mistake("text", wrong=_MA_TEXT, **_TEXT_MISTAKE),
            Mistake("list", error=_type_error("'>'", "'list'", "'int'"),
                    en="With `{call}`, your function stops with a `TypeError`: `schedule` is the list of all years, "
                       "and `>` cannot compare a list with a number. Which name holds the seats of the trust in this "
                       "year?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `schedule` is de lijst met alle jaren, en "
                       "`>` kan een lijst niet met een getal vergelijken. Welke naam bevat de zetels van de trust in "
                       "dit jaar?"),
            Mistake("word", error=_type_error("'>'", "'int'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: with quotes, `\"seats\"` is the word "
                       "itself, and `>` cannot compare a number with a word. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: met aanhalingstekens is `\"seats\"` het "
                       "woord zelf, en `>` kan een getal niet met een woord vergelijken. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: twice `trust` is more than `seats`, more than half "
                            "of the board.",
                      "nl": "Vervang de `...` door een voorwaarde: twee keer `trust` is meer dan `seats`, meer dan de "
                            "helft van het bestuur."},
            "arguments": _args_text("schedule",
                                    {"en": "a list of years, each a year, the seats of the trust and the seats on the "
                                           "board",
                                     "nl": "een lijst met jaren, elk een jaar, de zetels van de trust en de zetels in "
                                           "het bestuur"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold when the trust "
                            "elects more than half of the seats, and only then?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde als de trust meer dan "
                            "de helft van de zetels kiest, en alleen dan?"},
            "almost": {"en": "Right for the cases the check shows first, in which the trust never holds exactly half "
                             "of the seats. But `{call}` gives {got}, and it should give {want}. Is half of the seats "
                             "a majority?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de trust nooit precies "
                             "de helft van de zetels heeft. Maar `{call}` geeft {got}, en het moet {want} zijn. Is de "
                             "helft van de zetels een meerderheid?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which year would the trust have had a "
                              "majority if the board had stayed at five seats?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welk jaar had de trust een meerderheid "
                              "gehad als het bestuur bij vijf zetels was gebleven?"},
        },
    ),
    "catastrophic": FunctionBox(
        name="catastrophic",
        function="catastrophic",
        start=_CA_START,
        solution=_CA,
        visible=[(_CONCERNS,), (_named([("D-1", 51, 0), ("D-2", 49, 999)]),)],
        hidden=[(_named([("E-1", 50, 0), ("E-2", 0, 1000)]),), (_named([]),),
                (_named([("F-1", 0, 1001), ("F-2", 200, 5000)]),)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=catastrophic_picture,
        mistakes=[
            Mistake("both", wrong=_CA_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: with `and`, a concern counts only when it "
                       "crosses both thresholds. Is one threshold enough?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `and` telt een zorgpunt alleen als het over "
                       "beide drempels gaat. Is één drempel genoeg?"),
            Mistake("people", wrong=_CA_PEOPLE,
                    en="`{call}` gives {got}, and it should give {want}: your condition only looks at the people, so "
                       "a concern with more than 1000 million in damage drops out. What about `damage`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde kijkt alleen naar de mensen, en "
                       "zo valt een zorgpunt met meer dan 1000 miljoen schade af. Hoe zit het met `damage`?"),
            Mistake("money", wrong=_CA_MONEY,
                    en="`{call}` gives {got}, and it should give {want}: your condition only looks at the damage, so "
                       "a concern with more than 50 people drops out. What about `harmed`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde kijkt alleen naar de schade, en "
                       "zo valt een zorgpunt met meer dan 50 mensen af. Hoe zit het met `harmed`?"),
            Mistake("below", wrong=_CA_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the concerns under both "
                       "thresholds. Which way round do the comparisons go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de zorgpunten onder beide "
                       "drempels. Welke kant op gaan de vergelijkingen?"),
            Mistake("text", wrong=_CA_TEXT, **_TEXT_MISTAKE),
            Mistake("list", error=_type_error("'>'", "'list'", "'int'"),
                    en="With `{call}`, your function stops with a `TypeError`: `concerns` is the list of all "
                       "concerns, and `>` cannot compare a list with a number. Which name holds the damage of this "
                       "concern?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `concerns` is de lijst met alle zorgpunten, "
                       "en `>` kan een lijst niet met een getal vergelijken. Welke naam bevat de schade van dit "
                       "zorgpunt?"),
            Mistake("word", error=_type_error("'>'", "'int'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: with quotes, `\"50\"` is a piece of "
                       "text, and `>` cannot compare a number with text. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: met aanhalingstekens is `\"50\"` een stuk "
                       "tekst, en `>` kan een getal niet met tekst vergelijken. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `harmed` is more than 50, or `damage` is more than "
                            "1000.",
                      "nl": "Vervang de `...` door een voorwaarde: `harmed` is meer dan 50, of `damage` is meer dan "
                            "1000."},
            "arguments": _args_text("concerns",
                                    {"en": "a list of concerns, each a name, the people in danger and the damage in "
                                           "millions",
                                     "nl": "een lijst met zorgpunten, elk een naam, het aantal mensen in gevaar en de "
                                           "schade in miljoenen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each "
                            "concern with more than 50 people or more than 1000 million, and for no other?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elk zorgpunt met "
                            "meer dan 50 mensen of meer dan 1000 miljoen, en voor geen enkel ander?"},
            "almost": {"en": "Right for the cases the check shows first, in which no concern lies right on a "
                             "threshold. But `{call}` gives {got}, and it should give {want}. Is exactly 50 more than "
                             "50?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder zorgpunt precies op een "
                             "drempel. Maar `{call}` geeft {got}, en het moet {want} zijn. Is precies 50 meer dan 50?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which concern would join the list if the "
                              "threshold for money were 500 million?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk zorgpunt komt er bij als de drempel "
                              "voor geld 500 miljoen is?"},
        },
    ),
}

REQUIRED = ["independent", "majority", "catastrophic", "foundation"]

CASES = [
    ("independent", _IN_START, "empty", None),
    ("independent", "", "empty", None),
    ("independent", _IN, "correct", None),
    ("independent", _in('entry["shares"] < 1 and entry["job"] == "none"'), "correct", None),
    ("independent", _in('not (entry["job"] != "none" or entry["shares"] >= 1)'), "correct", None),
    ("independent", _in('entry.get("job") == "none" and entry.get("shares") < 1'), "correct", None),
    ("independent", _in('entry["job"] == "none" and not entry["shares"] >= 1'), "correct", None),
    ("independent", _IN_ONE, "almost", None),
    ("independent", _IN_EITHER, "wrong", "either"),
    ("independent", _IN_JOB, "wrong", "job"),
    ("independent", _IN_SHARES, "wrong", "shares"),
    ("independent", _IN_ZERO, "wrong", "zero"),
    ("independent", _IN_OPPOSITE, "wrong", "opposite"),
    ("independent", _IN_TEXT, "wrong", "text"),
    ("independent", _in('name != "Chen"'), "wrong", None),
    ("independent", _IN_BOARD, "error", "board"),
    ("independent", _IN_NAME, "error", "name"),
    ("independent", _IN_QUOTED, "error", "quoted"),
    ("independent", _in('entry["job"] == "none" and entry["shares"] < 1)'), "error", None),
    ("independent", _in('entri["job"] == "none" and entri["shares"] < 1'), "error", None),
    ("independent", _IN.replace("def independent(board):", "def independent():"), "error", "arguments"),
    ("independent", _IN.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("independent", _IN.replace("return ", "answer = "), "wrong", "no-return"),
    ("independent", _IN.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("independent", _IN + "    more = ...\n", "wrong", "dots-left"),
    ("independent", "x = 1\n", "wrong", "no-function"),
    ("majority", _MA_START, "empty", None),
    ("majority", "", "empty", None),
    ("majority", _MA, "correct", None),
    ("majority", _ma("trust > seats / 2"), "correct", None),
    ("majority", _ma("2 * trust > seats"), "correct", None),
    ("majority", _ma("seats < trust * 2"), "correct", None),
    ("majority", _ma("trust > seats - trust"), "correct", None),
    ("majority", _MA_HALF, "almost", None),
    ("majority", _MA_MINORITY, "wrong", "minority"),
    ("majority", _MA_THREE, "wrong", "three"),
    ("majority", _MA_ALL, "wrong", "all"),
    ("majority", _MA_TEXT, "wrong", "text"),
    ("majority", _ma("year > 2026"), "wrong", None),
    ("majority", _MA_LIST, "error", "list"),
    ("majority", _MA_WORD, "error", "word"),
    ("majority", _ma("trust * 2 > seats)"), "error", None),
    ("majority", _ma("trusts * 2 > seats"), "error", None),
    ("majority", _MA.replace("def majority(schedule):", "def majority():"), "error", "arguments"),
    ("majority", _MA.replace("            return year\n", "            if year == -1:\n                return year\n")
     .replace("    return 0\n", "    if len(schedule) == -1:\n        return 0\n"), "wrong", "unreached"),
    ("majority", _MA.replace("return ", "answer = "), "wrong", "no-return"),
    ("majority", _MA.replace("return year", "print(year)").replace("    return 0\n", "    print(0)\n"), "wrong",
     "prints"),
    ("majority", _MA + "    more = ...\n", "wrong", "dots-left"),
    ("majority", "x = 1\n", "wrong", "no-function"),
    ("catastrophic", _CA_START, "empty", None),
    ("catastrophic", "", "empty", None),
    ("catastrophic", _CA, "correct", None),
    ("catastrophic", _ca("damage > 1000 or harmed > 50"), "correct", None),
    ("catastrophic", _ca("not (harmed <= 50 and damage <= 1000)"), "correct", None),
    ("catastrophic", _ca("max(harmed - 50, damage - 1000) > 0"), "correct", None),
    ("catastrophic", _CA_ON, "almost", None),
    ("catastrophic", _CA_BOTH, "wrong", "both"),
    ("catastrophic", _CA_PEOPLE, "wrong", "people"),
    ("catastrophic", _CA_MONEY, "wrong", "money"),
    ("catastrophic", _CA_BELOW, "wrong", "below"),
    ("catastrophic", _CA_TEXT, "wrong", "text"),
    ("catastrophic", _ca('name != "C-1"'), "wrong", None),
    ("catastrophic", _CA_LIST, "error", "list"),
    ("catastrophic", _CA_WORD, "error", "word"),
    ("catastrophic", _ca("harmed > 50 or damage > 1000)"), "error", None),
    ("catastrophic", _ca("harm > 50 or damage > 1000"), "error", None),
    ("catastrophic", _CA.replace("def catastrophic(concerns):", "def catastrophic():"), "error", "arguments"),
    ("catastrophic", _CA.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("catastrophic", _CA.replace("return ", "answer = "), "wrong", "no-return"),
    ("catastrophic", _CA.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("catastrophic", _CA + "    more = ...\n", "wrong", "dots-left"),
    ("catastrophic", "x = 1\n", "wrong", "no-function"),
]
