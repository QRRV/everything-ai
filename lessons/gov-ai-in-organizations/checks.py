# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-ai-in-organizations: shadow gives the AI tools in use that are not in the inventory;
users gives the teams that use one tool; conflicts gives the teams whose work mixes the third line with another line.

Sources, read on 3 December 2026.
- The Institute of Internal Auditors (IIA), The IIA's Three Lines Model: An Update of the Three Lines of Defense,
  position paper, July 2020 (press release of 20 July 2020),
  https://www.theiia.org/globalassets/documents/resources/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense-july-2020/three-lines-model-updated-english.pdf:
  the governing body "Accepts accountability to stakeholders for oversight of the organization." and "Establishes and
  oversees an independent, objective, and competent internal audit function." (page 7); first line roles: "Leads and
  directs actions (including managing risk) and application of resources" (page 7); second line roles: "Provides
  complementary expertise, support, monitoring, and challenge related to the management of risk" (page 7); internal
  audit, the third line: "Maintains primary accountability to the governing body and independence from the
  responsibilities of management." (page 8); "First and second line roles may be blended or separated." and "Internal
  audit’s independence from the responsibilities of management is critical to its objectivity" (page 5); "The
  numbering (first, second, third) should not be taken to imply sequential operations." and "Instead, all roles
  operate concurrently." (page 5, note 1); "However, independence does not imply isolation." (page 9). The press
  release: "Originally the Three Lines of Defense, the model has gained popularity for organizing governance and risk
  management in organizations."; the update acknowledges "that risk-based decision-making is as much about seizing
  opportunities as it is about defensive moves"; IIA president Richard F. Chambers: "Risk management goes beyond mere
  defense."
- Office of Management and Budget (OMB), memorandum M-25-21, Accelerating Federal Use of AI through Innovation,
  Governance, and Public Trust, 3 April 2025, signed by Russell T. Vought; it rescinds and replaces M-24-10,
  https://www.whitehouse.gov/wp-content/uploads/2025/02/M-25-21-Accelerating-Federal-Use-of-AI-through-Innovation-Governance-and-Public-Trust.pdf:
  within 60 days "the head of each agency must retain or designate a Chief AI Officer (CAIO)", to "promote AI
  innovation, adoption, and governance, in coordination with appropriate agency officials."; within 90 days each CFO
  Act agency convenes an AI governance board, chaired at the Deputy Secretary level, with the CAIO as vice-chair; each
  agency "must inventory its AI use cases at least annually" and posts "a public version on the agency's website"
  (the Department of Defense is exempt for individual use cases); within 270 days "agencies should develop a policy
  that sets the terms for acceptable use of generative AI".
- Microsoft and LinkedIn, press release of 8 May 2024 on the 2024 Work Trend Index,
  https://news.microsoft.com/source/2024/05/08/microsoft-and-linkedin-release-the-2024-work-trend-index-on-the-state-of-ai-at-work/:
  "based on a survey of 31,000 people across 31 countries"; "Seventy-five percent of knowledge workers now use AI at
  work."; "78% of AI users are bringing their own tools to work — Bring Your Own AI (BYOAI)"; of the leaders, "60% say
  their company lacks a vision and plan to implement it."
- Jude Karabus, Samsung puts ChatGPT back in the box after 'code leak', The Register, 2 May 2023,
  https://www.theregister.com/2023/05/02/samsung_generative_ai_ban/: a temporary ban on generative AI tools such as
  ChatGPT and Bard in a memo to one of Samsung's biggest divisions, which said "there are also growing concerns about
  security risks presented by generative AI."; unconfirmed reports from Korean media that staff "had entered corporate
  secrets into the chatbot in an attempt to iron out bugs"; an earlier ban had been lifted earlier that year.
- Kent Walker, An external advisory council to help advance the responsible development of AI, Google, 26 March
  2019, update of 4 April 2019,
  https://blog.google/technology/ai/external-advisory-council-help-advance-responsible-development-ai/: the "Advanced
  Technology External Advisory Council (ATEAC)", eight members, "holding four meetings starting in April"; the update:
  "It's become clear that in the current environment, ATEAC can't function as we wanted." and "So we're ending the
  council and going back to the drawing board."

The organization of the exercises, its tools, teams and roles are made up by the course. Not legal advice. The
pictures show the learner's names with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-ai-in-organizations"
LANGS = ("en", "nl")

# A made-up organization: the AI tools on its inventory, which team used which tool in a month, and the lines each
# team works in.
INVENTORY = {"ChatPal", "TransLite", "NoteTaker", "CodeMate"}
USAGE = [("sales", "ChatPal"), ("support", "ChatPal"), ("legal", "TransLite"), ("IT", "CodeMate"),
         ("marketing", "PixelDraw"), ("HR", "CVSorter"), ("sales", "SlideGen"), ("marketing", "SlideGen"),
         ("finance", "ChatPal"), ("HR", "NoteTaker"), ("support", "NoteTaker"), ("IT", "ChatPal")]
TEAMS = ["sales", "support", "legal", "IT", "marketing", "HR", "finance"]
ROLES = {"product team": {1}, "data science": {1, 2}, "risk office": {2}, "AI policy team": {2, 3},
         "internal audit": {3}}


def shadow(usage, inventory):
    used = set()
    for team, tool in usage:
        used.add(tool)
    return used - inventory


def users(usage, tool):
    teams = set()
    for team, name in usage:
        if name == tool:
            teams = teams | {team}
    return teams


def conflicts(roles):
    found = set()
    for team, lines in roles.items():
        if 3 in lines and len(lines) > 1:
            found.add(team)
    return found


TOOLS = sorted({tool for team, tool in USAGE} | INVENTORY)   # every tool of the organization, from A to Z


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up organization."""
    used = {tool for team, tool in USAGE}
    hidden = shadow(USAGE, INVENTORY)
    return {
        "uses": len(USAGE),
        "used": sorted(used),
        "shadow": sorted(hidden),
        "approved": sorted(used & INVENTORY),
        "users": {tool: sorted(users(USAGE, tool)) for tool in TOOLS},
        "shadow_teams": sorted(set().union(*[users(USAGE, t) for t in hidden])),
        "shadow_uses": sum(tool in hidden for team, tool in USAGE),
        "conflicts": sorted(conflicts(ROLES)),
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
        "title": "Three lines in one organization",
        "caption": "Doing the work, watching risk, and checking independently",
        "board": "Governing body",
        "board_note": "accountable to stakeholders for oversight",
        "management": "Management",
        "first": ["First line", "leads the work and", "manages its risk"],
        "second": ["Second line", "expertise, support", "and challenge"],
        "audit": ["Internal audit", "third line", "independent", "assurance, advice"],
        "down": "delegates",
        "up": "reports",
        "note": "IIA, 2020: roles, not steps; the first two lines may blend",
        "alt": "A box for the governing body, accountable to stakeholders for oversight. Under it, a box for management "
               "with two roles in it: the first line, which leads the work and manages its risk, and the second line, "
               "which gives expertise, support and challenge on risk. Beside management, a box for internal audit, "
               "the third line, which gives independent assurance and advice. Arrows go down from the governing body "
               "to management and internal audit, for delegation, and up, for reporting; a dashed line joins "
               "management and internal audit, for coordination.",
    },
    "nl": {
        "title": "Drie lijnen in één organisatie",
        "caption": "Het werk doen, risico bewaken en onafhankelijk toetsen",
        "board": "Bestuursorgaan",
        "board_note": "legt verantwoording af over het toezicht",
        "management": "Management",
        "first": ["Eerste lijn", "leidt het werk en", "beheert het risico"],
        "second": ["Tweede lijn", "expertise, steun", "en tegenspraak"],
        "audit": ["Interne audit", "derde lijn", "onafhankelijke", "zekerheid, advies"],
        "down": "delegeert",
        "up": "rapporteert",
        "note": "IIA, 2020: rollen, geen stappen; lijn 1 en 2 mogen mengen",
        "alt": "Een vak voor het bestuursorgaan, met verantwoording over het toezicht. Daaronder een vak voor het "
               "management met twee rollen: de eerste lijn, voor het werk en het risico van het werk, en de tweede "
               "lijn, met expertise, steun en tegenspraak over risico. Naast het management een vak voor interne "
               "audit, de derde lijn, met onafhankelijke zekerheid en advies. Pijlen gaan van het bestuursorgaan "
               "omlaag naar management en interne audit, voor delegeren, en omhoog, voor rapporteren; een "
               "streepjeslijn verbindt management en interne audit, voor afstemming.",
    },
}

_BOARD_Y, _BOARD_H = 40.0, 30.0           # the box of the governing body
_LOW_Y, _LOW_H = 98.0, 84.0               # the boxes of management and internal audit
_MAN_X, _MAN_W = 8.0, 200.0               # management
_AUD_X, _AUD_W = 226.0, 96.0              # internal audit


def _arrow(x: float, y1: float, y2: float, ink: str) -> list:
    """A vertical arrow from y1 to y2, with its head at y2."""
    d = 4.0 if y2 > y1 else -4.0
    head = f"{x - 3:.1f},{y2 - d:.1f} {x + 3:.1f},{y2 - d:.1f} {x:.1f},{y2:.1f}"
    return [_line(x, y1, x, y2 - d, ink, 1), f'<polygon points="{head}" style="fill:{ink}"/>']


def idea_picture(lang: str) -> str:
    """The three lines model: the governing body above management, with the first and second line in it, and internal
    audit, the third line, beside it. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    inset = "var(--ea-inset)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    parts += [_rect(8, _BOARD_Y, 314, _BOARD_H, inset, ink2, rx=3),
              _t(165, _BOARD_Y + 13, w["board"], 9.5, 700, ink, "middle"),
              _t(165, _BOARD_Y + 25, w["board_note"], 8, 500, ink2, "middle")]
    bottom = _BOARD_Y + _BOARD_H
    for x in (70.0, 254.0):
        parts += _arrow(x, bottom, _LOW_Y, ink2) + _arrow(x + 26, _LOW_Y, bottom, ink2)
    parts += [_t(66, bottom + 17, w["down"], 8, 500, ink2, "end"), _t(100, bottom + 17, w["up"], 8, 500, ink2)]
    parts += [_rect(_MAN_X, _LOW_Y, _MAN_W, _LOW_H, "none", ink2, rx=3),
              _t(_MAN_X + 6, _LOW_Y + 13, w["management"], 9, 700, ink)]
    for k, lines in enumerate((w["first"], w["second"])):
        x = _MAN_X + 6 + k * 97
        parts.append(_rect(x, _LOW_Y + 20, 91, 56, inset, ink3, rx=2))
        parts.append(_t(x + 6, _LOW_Y + 34, lines[0], 8.5, 700, ink))
        parts += [_t(x + 6, _LOW_Y + 49 + 11 * j, line, 8, 500, ink2) for j, line in enumerate(lines[1:])]
    parts.append(_rect(_AUD_X, _LOW_Y, _AUD_W, _LOW_H, inset, ink2, rx=3))
    a = w["audit"]
    parts += [_t(_AUD_X + 6, _LOW_Y + 13, a[0], 9, 700, ink), _t(_AUD_X + 6, _LOW_Y + 34, a[1], 8.5, 700, ink)]
    parts += [_t(_AUD_X + 6, _LOW_Y + 49 + 11 * j, line, 8, 500, ink2) for j, line in enumerate(a[2:])]
    mid = _LOW_Y + _LOW_H / 2
    parts.append(_line(_MAN_X + _MAN_W, mid, _AUD_X, mid, ink3, 1, "3 2"))
    end = _LOW_Y + _LOW_H
    parts.append(_t(8, end + 16, w["note"], 8, 500, ink3))
    return _svg(end + 22, w["alt"], parts)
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
        "shadow": {
            "title": "Your shadow, tool by tool",
            "intro": "A row for each tool of the organization: how many teams use it, whether it is in the "
                     "inventory, and a filled cell when your `shadow(C.USAGE, C.INVENTORY)` gives it. A dashed "
                     "outline: what the course gives, where yours differs.",
            "none": "Here come the rows, once `shadow(usage, inventory)` gives back a set of names.",
            "right": "Right: three tools are in use without being in the inventory: CVSorter in HR, PixelDraw in "
                     "marketing, and SlideGen in sales and marketing. That is the shadow AI of this organization.",
            "approved": "Your set holds the tools that are in use and in the inventory: the approved ones. Which "
                        "tools in use does the inventory miss?",
            "empty": "Your set is empty, but three tools in use are missing from the inventory. Which way round "
                     "does the minus go?",
            "everything": "Your set holds all seven tools, approved or not. Which tools does the inventory know "
                          "already?",
            "off": "The rows with a dashed outline differ from what the course gives: the tools in use, minus the "
                   "tools in the inventory.",
            "elsewhere": "Right for this organization, in which every tool in the inventory is in use, but not for "
                         "the other cases of the check. What does your function give for a tool in the inventory "
                         "that nobody uses?",
            "heads": ["teams", "inventory", "your set"],
            "extra": "not tools of the organization: {names}",
            "count": "right for {n} of 7 tools",
        },
        "users": {
            "title": "Your users, tool by tool",
            "intro": "A row for each tool and a column for each team: a filled cell when your "
                     "`users(C.USAGE, tool)` gives the team. A dashed outline: what the course gives, where yours "
                     "differs.",
            "none": "Here come the cells, once `users(usage, tool)` gives back a set of names.",
            "right": "Right: ChatPal is in use in four teams. The three tools outside the inventory are in HR, "
                     "marketing and sales: those are the teams to talk to first.",
            "last": "Each row holds one team at most: the last team in `usage` with the tool. Does `teams` keep the "
                    "teams it had?",
            "tool": "Your cells hold the name of the tool, not of a team. Which name in the `for` holds the team?",
            "off": "The cells with a dashed outline differ from what the course gives: all teams that use the tool.",
            "elsewhere": "Right for this organization, but not for the other cases of the check. Does your function "
                         "use `usage` and `tool`, and keep every team it finds?",
            "extra": "not teams of the organization: {names}",
            "count": "right in {n} of 49 cells",
        },
        "conflicts": {
            "title": "Your conflicts, team by team",
            "intro": "A row for each team of `C.ROLES`, with the lines it works in, and a filled cell when your "
                     "`conflicts(C.ROLES)` gives the team. A dashed outline: what the course gives, where yours "
                     "differs.",
            "none": "Here come the rows, once `conflicts(roles)` gives back a set of names.",
            "right": "Right: only the AI policy team mixes the third line with the second. Data science works in two "
                     "lines as well, but both are roles of management, and the model allows that.",
            "alone": "Your set holds every team in the third line, internal audit as well, which works in that line "
                     "alone. When does a team in the third line lose its independence?",
            "off": "The rows with a dashed outline differ from what the course gives: the teams in the third line "
                   "that work in another line as well.",
            "elsewhere": "Right for these five teams, in which each mix with the third line holds the second line, "
                         "but not for the other cases of the check. What about a team in the first and the third "
                         "line?",
            "heads": ["line 1", "line 2", "line 3", "your set"],
            "extra": "not teams of C.ROLES: {names}",
            "count": "right for {n} of 5 teams",
        },
        "yours": {"shadow": "yours: shadow", "users": "yours: users", "conflicts": "yours: conflicts"},
        "alt": {"shadow": "Your shadow for the tools of the organization: {rows}.",
                "users": "Your users, tool by tool: {rows}.",
                "conflicts": "Your conflicts, team by team: {rows}."},
    },
    "nl": {
        "shadow": {
            "title": "Je shadow, tool voor tool",
            "intro": "Een rij voor elke tool van de organisatie: hoeveel teams de tool gebruiken, of de tool in de "
                     "inventaris staat, en een gevuld vak als je `shadow(C.USAGE, C.INVENTORY)` de tool geeft. Een "
                     "streepjesrand: wat de course geeft, waar het jouwe verschilt.",
            "none": "Hier komen de rijen, zodra `shadow(usage, inventory)` een set met namen teruggeeft.",
            "right": "Goed: drie tools zijn in gebruik zonder in de inventaris te staan: CVSorter bij HR, PixelDraw "
                     "bij marketing en SlideGen bij sales en marketing. Dat is de schaduw-AI van deze organisatie.",
            "approved": "Je set bevat de tools in gebruik én in de inventaris: de goedgekeurde. Welke tools in "
                        "gebruik mist de inventaris?",
            "empty": "Je set is leeg, maar drie tools in gebruik ontbreken in de inventaris. In welke volgorde horen "
                     "de twee sets bij het minteken?",
            "everything": "Je set bevat alle zeven tools, goedgekeurd of niet. Welke tools kent de inventaris al?",
            "off": "De rijen met een streepjesrand verschillen van wat de course geeft: de tools in gebruik, min de "
                   "tools in de inventaris.",
            "elsewhere": "Goed voor deze organisatie, waar elke tool uit de inventaris in gebruik is, maar niet voor "
                         "de andere gevallen van de check. Wat geeft je functie bij een tool in de inventaris zonder "
                         "gebruikers?",
            "heads": ["teams", "inventaris", "jouw set"],
            "extra": "geen tools van de organisatie: {names}",
            "count": "goed voor {n} van de 7 tools",
        },
        "users": {
            "title": "Je users, tool voor tool",
            "intro": "Een rij voor elke tool en een kolom voor elk team: een gevuld vak als je "
                     "`users(C.USAGE, tool)` het team geeft. Een streepjesrand: wat de course geeft, waar het jouwe "
                     "verschilt.",
            "none": "Hier komen de vakken, zodra `users(usage, tool)` een set met namen teruggeeft.",
            "right": "Goed: ChatPal is in gebruik bij vier teams. De drie tools buiten de inventaris zitten bij HR, "
                     "marketing en sales: met deze teams begint het gesprek.",
            "last": "Elke rij bevat hoogstens één team: het laatste team in `usage` met deze tool. Houdt `teams` de "
                    "teams van eerder vast?",
            "tool": "Je vakken bevatten de naam van de tool, geen team. Welke naam in de `for` bevat het team?",
            "off": "De vakken met een streepjesrand verschillen van wat de course geeft: alle teams met deze tool.",
            "elsewhere": "Goed voor deze organisatie, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `usage` en `tool`, en houdt de functie elk gevonden team vast?",
            "extra": "geen teams van de organisatie: {names}",
            "count": "goed in {n} van de 49 vakken",
        },
        "conflicts": {
            "title": "Je conflicts, team voor team",
            "intro": "Een rij voor elk team van `C.ROLES`, met de lijnen waarin het team werkt, en een gevuld vak als "
                     "je `conflicts(C.ROLES)` het team geeft. Een streepjesrand: wat de course geeft, waar het jouwe "
                     "verschilt.",
            "none": "Hier komen de rijen, zodra `conflicts(roles)` een set met namen teruggeeft.",
            "right": "Goed: alleen het AI policy team mengt de derde lijn met de tweede. Data science werkt ook in "
                     "twee lijnen, maar het zijn allebei rollen van het management, en dat mag in het model.",
            "alone": "Je set bevat elk team in de derde lijn, ook internal audit, en internal audit werkt alleen in de "
                     "derde lijn. Wanneer raakt een team in de derde lijn de onafhankelijkheid kwijt?",
            "off": "De rijen met een streepjesrand verschillen van wat de course geeft: de teams in de derde lijn met "
                   "ook werk in een andere lijn.",
            "elsewhere": "Goed voor deze vijf teams, waar elke mix met de derde lijn ook de tweede lijn bevat, maar "
                         "niet voor de andere gevallen van de check. Hoe zit het met een team in de eerste en de derde "
                         "lijn?",
            "heads": ["lijn 1", "lijn 2", "lijn 3", "jouw set"],
            "extra": "geen teams van C.ROLES: {names}",
            "count": "goed voor {n} van de 5 teams",
        },
        "yours": {"shadow": "jouw shadow", "users": "jouw users", "conflicts": "jouw conflicts"},
        "alt": {"shadow": "Je shadow voor de tools van de organisatie: {rows}.",
                "users": "Je users, tool voor tool: {rows}.",
                "conflicts": "Je conflicts, team voor team: {rows}."},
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
    its own order, anything else as Python prints it. Text with a backtick or a brace, such as a quoted
    `"teams | {team}"`, goes in a code element with the braces as entities, so it cannot read as a placeholder."""
    names = _members(v)
    if names is None or isinstance(v, str):
        text_ = check._as_value(v)
        if "`" not in text_ and "{" not in text_ and "}" not in text_:
            return f"`{text_}`"
        return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"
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


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _cell(x: float, y: float, mine: bool, good: bool) -> list:
    """One cell of a grid: filled when the learner's answer holds the name, with a dashed outline when it differs
    from the course's."""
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
    """A fact of the course's data in a grid, in ink: a box when it holds, a short dash when it does not."""
    if on:
        return [_rect(x, y, 26, 10, "var(--ea-inset)", "var(--ea-ink-2)", rx=2)]
    return [_line(x + 10, y + 5, x + 16, y + 5, "var(--ea-ink-3)", 1)]


def _extra_lines(w, extra: list, y: float) -> tuple:
    """The learner's names that the course does not know, escaped and cut, under the grid."""
    out = []
    lines = _wrap(w["extra"].format(names=", ".join(sorted(extra))), 70) if extra else []
    for j, line in enumerate(lines):
        out.append(_t(8, y + 10 * j, line, 8, 500, _COLORS[1]))
    return out, 10 * len(lines)


def _foot(w, parts: list, y: float, right_: int, off: bool, extra: list) -> float:
    """The rule, the count and the unknown names under a grid; gives the height of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    lines, height = _extra_lines(w, extra, y + 27)
    parts += lines
    return y + 22 + height


_SY0, _SROW = 42.0, 16.0                  # the grid of shadow: first row, row height
_SCOLS = (128.0, 190.0, 262.0)            # the columns of shadow: teams, inventory, the learner's set


def shadow_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["shadow"]
    fn = _fn(seen)
    got = _members(_call(lambda: fn(list(USAGE), set(INVENTORY)))) if fn else None
    if got is None:
        return _none(w)
    mine, want = set(got), shadow(USAGE, INVENTORY)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    parts = [_t(322, 12, words_["yours"]["shadow"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    for x, head in zip(_SCOLS, w["heads"]):
        parts.append(_t(x + 13, _SY0 - 6, head, 8, 700, ink2, "middle"))
    right_, alt_rows = 0, []
    for r, tool in enumerate(TOOLS):
        y = _SY0 + r * _SROW
        teams = len(users(USAGE, tool))
        good = (tool in mine) == (tool in want)
        right_ += good
        parts += [_t(8, y + 8.5, tool, 8.5, 500, ink2), _t(_SCOLS[0] + 13, y + 8.5, str(teams), 8.5, 500, ink2,
                                                          "middle")]
        parts += _mark(_SCOLS[1], y, tool in INVENTORY) + _cell(_SCOLS[2], y, tool in mine, good)
        if tool in mine:
            alt_rows.append(tool)
    extra = sorted(mine - set(TOOLS))
    height = _foot(w, parts, _SY0 + len(TOOLS) * _SROW + 6, right_, off, extra)
    used = {tool for team, tool in USAGE}
    if off:
        if mine == used & INVENTORY:
            note = _note(w["approved"], _LOSS_UI)
        elif not mine:
            note = _note(w["empty"], _LOSS_UI)
        elif mine == used | INVENTORY:
            note = _note(w["everything"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, shadow):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["shadow"].format(rows=", ".join(alt_rows + extra) or "-")
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])


_UX0, _USTEP, _UY0, _UROW = 76.0, 35.0, 54.0, 16.0   # the grid of users: first column, step, first row, row height


def users_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["users"]
    fn = _fn(seen)
    got = []
    for tool in TOOLS if fn else []:   # no more calls once one stops
        got.append(_members(_call(lambda tool=tool: fn(list(USAGE), tool))))
        if got[-1] is None:
            break
    if fn is None or len(got) < len(TOOLS):
        return _none(w)
    mine = [set(g) for g in got]
    want = [users(USAGE, tool) for tool in TOOLS]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or any(len(g) != len(set(g)) for g in got)
    parts = [_t(322, 12, words_["yours"]["users"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    for k, team in enumerate(TEAMS):
        parts.append(_t(_UX0 + k * _USTEP + 13, _UY0 - (16 if k % 2 == 0 else 6), team, 8, 700, ink2, "middle"))
    right_, alt_rows = 0, []
    for r, tool in enumerate(TOOLS):
        y = _UY0 + r * _UROW
        parts.append(_t(8, y + 8.5, tool, 8.5, 500, ink2))
        for k, team in enumerate(TEAMS):
            good = (team in mine[r]) == (team in want[r])
            right_ += good
            parts += _cell(_UX0 + k * _USTEP, y, team in mine[r], good)
        alt_rows.append(f"{tool}: {', '.join(sorted(mine[r])) or '-'}")
    extra = sorted(set().union(*mine) - set(TEAMS))
    height = _foot(w, parts, _UY0 + len(TOOLS) * _UROW + 6, right_, off, extra)
    last = {}
    for team, tool in USAGE:
        last[tool] = team
    if off:
        if all(m == ({last[tool]} if tool in last else set()) for m, tool in zip(mine, TOOLS)):
            note = _note(w["last"], _LOSS_UI)
        elif all(m == {tool} for m, tool in zip(mine, TOOLS)):
            note = _note(w["tool"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, users):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["users"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])


_CY0, _CROW = 42.0, 18.0                      # the grid of conflicts: first row, row height
_CCOLS = (128.0, 164.0, 200.0, 262.0)         # the columns of conflicts: the three lines, the learner's set


def conflicts_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["conflicts"]
    fn = _fn(seen)
    got = _members(_call(lambda: fn(copy.deepcopy(ROLES)))) if fn else None
    if got is None:
        return _none(w)
    mine, want = set(got), conflicts(ROLES)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    parts = [_t(322, 12, words_["yours"]["conflicts"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    for x, head in zip(_CCOLS, w["heads"]):
        parts.append(_t(x + 13, _CY0 - 6, head, 8, 700, ink2, "middle"))
    right_, alt_rows = 0, []
    for r, (team, lines) in enumerate(ROLES.items()):
        y = _CY0 + r * _CROW
        good = (team in mine) == (team in want)
        right_ += good
        parts.append(_t(8, y + 8.5, team, 8.5, 500, ink2))
        for k in range(3):
            parts += _mark(_CCOLS[k], y, k + 1 in lines)
        parts += _cell(_CCOLS[3], y, team in mine, good)
        if team in mine:
            alt_rows.append(team)
    extra = sorted(mine - set(ROLES))
    height = _foot(w, parts, _CY0 + len(ROLES) * _CROW + 4, right_, off, extra)
    if off:
        if mine == {team for team, lines in ROLES.items() if 3 in lines}:
            note = _note(w["alone"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, conflicts):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["conflicts"].format(rows=", ".join(alt_rows + extra) or "-")
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])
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
    """A list, set or dict of the lesson's, written in the check's messages by its name, such as C.USAGE or
    C.ROLES; the learner's function gets its own plain copy."""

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


_USAGE = Named(USAGE, "C.USAGE")
_INVENTORY = Named(INVENTORY, "C.INVENTORY")
_ROLES = Named(ROLES, "C.ROLES")


# exercise 1: shadow, the tools in use that are not in the inventory
def _sh(fill: str) -> str:
    return ("def shadow(usage, inventory):\n    used = set()\n    for team, tool in usage:\n        used.add(tool)\n"
            f"    return {fill}\n")


_SH_START = _sh("...")
_SH = _sh("used - inventory")
_SH_RETURN = "    return used - inventory\n"
_SH_BOTH = _sh("used ^ inventory")
_SH_REVERSE = _sh("inventory - used")
_SH_APPROVED = _sh("used & inventory")
_SH_ALL = _sh("used | inventory")
_SH_USED = _sh("used")
_SH_PLUS = _sh("used + inventory")
_SH_USAGE = _sh("usage - inventory")
_SH_QUOTED = _sh('"used - inventory"')


# exercise 2: users, the teams that use one tool
def _us(fill: str) -> str:
    return ("def users(usage, tool):\n    teams = set()\n    for team, name in usage:\n        if name == tool:\n"
            f"            teams = {fill}\n    return teams\n")


_US_START = _us("...")
_US = _us("teams | {team}")
_US_LAST = _us("{team}")
_US_PLUS = _us("teams + {team}")
_US_BRACES = _us("teams | team")
_US_TOOL = _us("teams | {tool}")
_US_BOTH = _us("teams & {team}")
_US_QUOTED = _us('"teams | {team}"')


# exercise 3: conflicts, the teams whose work mixes the third line with another line
def _cf(fill: str) -> str:
    return ("def conflicts(roles):\n    found = set()\n    for team, lines in roles.items():\n"
            f"        if 3 in lines and {fill}:\n            found.add(team)\n    return found\n")


_CF_START = _cf("...")
_CF = _cf("len(lines) > 1")
_CF_SECOND = _cf("2 in lines")
_CF_ALONE = _cf("len(lines) >= 1")
_CF_THREE = _cf("len(lines) > 2")
_CF_COUNT = _cf("lines > 1")
_CF_QUOTED = _cf('"len(lines) > 1"')

# The visible cases of shadow have every tool of the inventory in use, so that a function that gives the tools in one
# of the two sets but not in both (`^`) gives the same; in the hidden cases, the inventory has a tool that nobody uses.
# The visible cases of users ask for tools that one team uses, so that a function that keeps only the last team gives
# the same; in the hidden cases, SlideGen and ChatPal are in use in more teams. The visible cases of conflicts have
# every team that mixes the third line with another line in the second line as well, so that `2 in lines` gives the
# same; in the hidden cases, a team works in the first and the third line.


def _set_operand(sign: str):
    """A test on a TypeError from using `sign` with a set and something it cannot go with, such as two sets with `+`."""
    def test(e: BaseException) -> bool:
        return isinstance(e, TypeError) and f"unsupported operand type(s) for {sign}:" in str(e)
    return test


def _set_compare(e: BaseException) -> bool:
    """A TypeError from comparing a set with a number."""
    return isinstance(e, TypeError) and "not supported between instances of 'set' and 'int'" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "shadow": FunctionBox(
        name="shadow",
        function="shadow",
        start=_SH_START,
        solution=_SH,
        visible=[(_USAGE, _INVENTORY), (_named([("HR", "CVSorter"), ("IT", "CodeMate")]), _named({"CodeMate"}))],
        hidden=[(_named([("HR", "CVSorter")]), _named({"ChatPal"})), (_named([]), _INVENTORY),
                (_named([("sales", "ChatPal"), ("support", "ChatPal")]), _INVENTORY), (_USAGE, _named(set())),
                (_named([("a", "X"), ("b", "X"), ("c", "Y")]), _named({"Y", "Z"}))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=shadow_picture,
        mistakes=[
            Mistake("reverse", wrong=_SH_REVERSE,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the tools in the "
                       "inventory that nobody uses. Which set comes first, so that the minus takes the inventory "
                       "away from the tools in use?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de tools in de inventaris "
                       "zonder gebruikers. Welke set komt eerst, zodat het minteken de inventaris van de tools in "
                       "gebruik afhaalt?"),
            Mistake("approved", wrong=_SH_APPROVED,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the tools in use that are "
                       "in the inventory, the approved ones. Which sign keeps the tools in use without them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de tools in gebruik én in de "
                       "inventaris, de goedgekeurde. Welk teken houdt de tools in gebruik over zonder de "
                       "goedgekeurde?"),
            Mistake("all", wrong=_SH_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your function joins the two sets. Which sign "
                       "takes the inventory away?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie voegt de twee sets samen. Welk teken "
                       "haalt de inventaris eraf?"),
            Mistake("used", wrong=_SH_USED,
                    en="`{call}` gives {got}, and it should give {want}: your function gives every tool in use. "
                       "Which tools should it leave out?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft elke tool in gebruik. Welke "
                       "tools horen eruit?"),
            Mistake("quoted", wrong=_SH_QUOTED,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your function gives a piece of "
                       "text. What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens geeft je functie een stuk "
                       "tekst. Wat gebeurt er zonder de aanhalingstekens?"),
            Mistake("plus", error=_set_operand("+"),
                    en="With `{call}`, your function stops with a `TypeError`: Python cannot add two sets with `+`. "
                       "Which sign takes one set away from another?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: Python kan twee sets niet optellen met `+`. "
                       "Welk teken haalt de ene set van de andere af?"),
            Mistake("usage", error=_set_operand("-"),
                    en="With `{call}`, your function stops with a `TypeError`: `usage` is a list of pairs, and Python "
                       "cannot take a set away from a list. Which name holds the set of tools in use?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `usage` is een lijst met paren, en Python "
                       "kan geen set van een lijst afhalen. Welke naam bevat de set met tools in gebruik?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the tools in `used` that are not in `inventory`.",
                      "nl": "Vervang de `...` door de tools in `used` zonder plek in `inventory`."},
            "arguments": _args_text("usage, inventory", {"en": "a list of pairs of a team and a tool, and a set of "
                                                               "tools",
                                                         "nl": "een lijst met paren van een team en een tool, en een "
                                                               "set met tools"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function give the tools in "
                            "`used` without the tools in `inventory`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je functie de tools in `used` zonder "
                            "de tools in `inventory`?"},
            "almost": {"en": "Right for the cases the check shows first, in which every tool of the inventory is in "
                             "use. But `{call}` gives {got}, and it should give {want}. Does a tool that nobody uses "
                             "belong in your set?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met elke tool uit de inventaris "
                             "in gebruik. Maar `{call}` geeft {got}, en het moet {want} zijn. Hoort een tool zonder "
                             "gebruikers in je set?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which of the three shadow tools do two teams "
                              "use?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke van de drie tools buiten de "
                              "inventaris gebruiken twee teams?"},
        },
    ),
    "users": FunctionBox(
        name="users",
        function="users",
        start=_US_START,
        solution=_US,
        visible=[(_USAGE, "CVSorter"), (_USAGE, "PixelDraw")],
        hidden=[(_USAGE, "SlideGen"), (_USAGE, "ChatPal"), (_USAGE, "DocScan"), (_named([]), "ChatPal"),
                (_named([("IT", "X"), ("IT", "X"), ("HR", "X")]), "X")],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=users_picture,
        mistakes=[
            Mistake("tool", wrong=_US_TOOL,
                    en="`{call}` gives {got}, and it should give {want}: your set holds the name of the tool. Which "
                       "name in the `for` holds the team?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je set bevat de naam van de tool. Welke naam in "
                       "de `for` bevat het team?"),
            Mistake("both", wrong=_US_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: `&` keeps only the teams in both sets, and "
                       "`teams` starts empty. Which sign joins two sets?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `&` houdt alleen de teams in allebei de sets "
                       "over, en `teams` begint leeg. Welk teken voegt twee sets samen?"),
            Mistake("quoted", wrong=_US_QUOTED,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, `teams` becomes a piece of text. "
                       "What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens wordt `teams` een stuk "
                       "tekst. Wat gebeurt er zonder de aanhalingstekens?"),
            Mistake("plus", error=_set_operand("+"),
                    en="With `{call}`, your function stops with a `TypeError`: Python cannot add two sets with `+`. "
                       "Which sign joins two sets?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: Python kan twee sets niet optellen met `+`. "
                       "Welk teken voegt twee sets samen?"),
            Mistake("braces", error=_set_operand("|"),
                    en="With `{call}`, your function stops with a `TypeError`: `team` is a piece of text, and `|` "
                       "joins a set only with another set. How do you make a set of one team?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `team` is een stuk tekst, en `|` voegt een "
                       "set alleen samen met een andere set. Hoe maak je een set met één team?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with `teams` joined with a set of one name: `team`.",
                      "nl": "Vervang de `...` door `teams`, samengevoegd met een set met één naam: `team`."},
            "arguments": _args_text("usage, tool", {"en": "a list of pairs of a team and a tool, and the name of a "
                                                          "tool",
                                                    "nl": "een lijst met paren van een team en een tool, en de naam "
                                                          "van een tool"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `teams` grow by `team` each time "
                            "`name` is the tool?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit `teams` met `team`, telkens als "
                            "`name` de tool is?"},
            "almost": {"en": "Right for the cases the check shows first, with tools that one team uses. But `{call}` "
                             "gives {got}, and it should give {want}. Does `teams` keep the teams it had?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met tools van één team. Maar "
                             "`{call}` geeft {got}, en het moet {want} zijn. Houdt `teams` de teams van eerder vast?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which team uses the most tools?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk team gebruikt de meeste tools?"},
        },
    ),
    "conflicts": FunctionBox(
        name="conflicts",
        function="conflicts",
        start=_CF_START,
        solution=_CF,
        visible=[(_ROLES,), (_named({"lab": {2, 3}, "audit": {3}, "ops": {1}}),)],
        hidden=[(_named({"lab": {1, 3}, "audit": {3}}),), (_named({}),), (_named({"x": {1, 2, 3}}),),
                (_named({"IT": {1, 2}, "audit": {3}}),), (_named({"a": {3}, "b": {2, 3}, "c": {1, 3}}),)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=conflicts_picture,
        mistakes=[
            Mistake("alone", wrong=_CF_ALONE,
                    en="`{call}` gives {got}, and it should give {want}: your set holds every team in the third line, "
                       "also a team that works in that line alone. How many lines does a team with a conflict work "
                       "in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je set bevat elk team in de derde lijn, ook een "
                       "team met alleen werk in de derde lijn. In hoeveel lijnen werkt een team met een conflict?"),
            Mistake("three", wrong=_CF_THREE,
                    en="`{call}` gives {got}, and it should give {want}: your set holds only teams in all three lines. "
                       "Is the third line with one other line not enough for a conflict?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je set bevat alleen teams in alle drie de "
                       "lijnen. Is de derde lijn met één andere lijn geen conflict?"),
            Mistake("count", error=_set_compare,
                    en="With `{call}`, your function stops with a `TypeError`: `lines` is a set, and Python cannot "
                       "compare a set with a number. Which function counts the lines in it?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `lines` is een set, en Python kan een set "
                       "niet met een getal vergelijken. Welke functie telt de lijnen in de set?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition that `lines` holds more than one line.",
                      "nl": "Vervang de `...` door de voorwaarde dat `lines` meer dan één lijn bevat."},
            "arguments": _args_text("roles", {"en": "one dict of teams and the lines they work in",
                                              "nl": "één dict met teams en de lijnen van elk team"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold exactly when "
                            "`lines` holds more than one line?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde precies als `lines` "
                            "meer dan één lijn bevat?"},
            "almost": {"en": "Right for the cases the check shows first, in which each mix with the third line holds "
                             "the second line. But `{call}` gives {got}, and it should give {want}. Is the first line "
                             "with the third a conflict as well?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met de tweede lijn in elke mix "
                             "met de derde lijn. Maar `{call}` geeft {got}, en het moet {want} zijn. Is de eerste "
                             "lijn met de derde ook een conflict?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which team works in two lines without a "
                              "conflict?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk team werkt in twee lijnen zonder "
                              "conflict?"},
        },
    ),
}

REQUIRED = ["shadow", "users", "conflicts", "rename"]

CASES = [
    ("shadow", _SH_START, "empty", None),
    ("shadow", "", "empty", None),
    ("shadow", _SH, "correct", None),
    ("shadow", _sh("used.difference(inventory)"), "correct", None),
    ("shadow", _sh("{tool for tool in used if tool not in inventory}"), "correct", None),
    ("shadow", _sh("set(used) - set(inventory)"), "correct", None),
    ("shadow", _SH_BOTH, "almost", None),
    ("shadow", _SH_REVERSE, "wrong", "reverse"),
    ("shadow", _SH_APPROVED, "wrong", "approved"),
    ("shadow", _SH_ALL, "wrong", "all"),
    ("shadow", _SH_USED, "wrong", "used"),
    ("shadow", _SH_QUOTED, "wrong", "quoted"),
    ("shadow", _sh("set()"), "wrong", None),
    ("shadow", _SH_PLUS, "error", "plus"),
    ("shadow", _SH_USAGE, "error", "usage"),
    ("shadow", _sh("used - inventory)"), "error", None),
    ("shadow", _sh("used - inventry"), "error", None),
    ("shadow", _SH.replace("def shadow(usage, inventory):", "def shadow(usage):"), "error", "arguments"),
    ("shadow", _SH.replace(_SH_RETURN, "    if len(used) == -1:\n    " + _SH_RETURN), "wrong", "unreached"),
    ("shadow", _SH.replace("return ", "answer = "), "wrong", "no-return"),
    ("shadow", _SH.replace(_SH_RETURN, "    print(used - inventory)\n"), "wrong", "prints"),
    ("shadow", _SH + "    more = ...\n", "wrong", "dots-left"),
    ("shadow", "x = 1\n", "wrong", "no-function"),
    ("users", _US_START, "empty", None),
    ("users", "", "empty", None),
    ("users", _US, "correct", None),
    ("users", _us("teams.union({team})"), "correct", None),
    ("users", _us("{team} | teams"), "correct", None),
    ("users", _US.replace("teams = teams | {team}", "teams |= {team}"), "correct", None),
    ("users", _US_LAST, "almost", None),
    ("users", _US_TOOL, "wrong", "tool"),
    ("users", _US_BOTH, "wrong", "both"),
    ("users", _US_QUOTED, "wrong", "quoted"),
    ("users", _us("{team, tool}"), "wrong", None),
    ("users", _US_PLUS, "error", "plus"),
    ("users", _US_BRACES, "error", "braces"),
    ("users", _us("teams | set([team])]"), "error", None),
    ("users", _us("teams | set([teem])"), "error", None),
    ("users", _US.replace("def users(usage, tool):", "def users(usage):"), "error", "arguments"),
    ("users", _US.replace("    return teams\n", "    if len(teams) == -1:\n        return teams\n"), "wrong",
     "unreached"),
    ("users", _US.replace("return ", "answer = "), "wrong", "no-return"),
    ("users", _US.replace("    return teams\n", "    print(teams)\n"), "wrong", "prints"),
    ("users", _US + "    more = ...\n", "wrong", "dots-left"),
    ("users", "x = 1\n", "wrong", "no-function"),
    ("conflicts", _CF_START, "empty", None),
    ("conflicts", "", "empty", None),
    ("conflicts", _CF, "correct", None),
    ("conflicts", _cf("len(lines) >= 2"), "correct", None),
    ("conflicts", _cf("lines != {3}"), "correct", None),
    ("conflicts", _cf("1 < len(lines)"), "correct", None),
    ("conflicts", _CF_SECOND, "almost", None),
    ("conflicts", _CF_ALONE, "wrong", "alone"),
    ("conflicts", _CF_QUOTED, "wrong", "alone"),
    ("conflicts", _CF_THREE, "wrong", "three"),
    ("conflicts", _cf("1 in lines"), "wrong", None),
    ("conflicts", _CF_COUNT, "error", "count"),
    ("conflicts", _cf("len(lines) > 1)"), "error", None),
    ("conflicts", _cf("len(line) > 1"), "error", None),
    ("conflicts", _CF.replace("def conflicts(roles):", "def conflicts():"), "error", "arguments"),
    ("conflicts", _CF.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("conflicts", _CF.replace("return ", "answer = "), "wrong", "no-return"),
    ("conflicts", _CF.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("conflicts", _CF + "    more = ...\n", "wrong", "dots-left"),
    ("conflicts", "x = 1\n", "wrong", "no-function"),
]
