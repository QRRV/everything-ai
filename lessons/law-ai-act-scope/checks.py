"""Checks of the lesson law-ai-act-scope: reaches says whether the AI Act reaches a system, from where it is placed on
the market, where its user is and where its output is used; exception gives the exception of Article 2 that puts a
system outside the Act; covered gives the systems in a list that the Act covers.

Sources, read on 2 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, after the changes of the Digital Omnibus on AI (Regulation (EU) 2026/1744).
- Regulation (EU) 2024/1689, Article 3(1), read at the AI Act Service Desk of the European Commission, consolidated
  "as at 27 July 2026", with no change marked on point (1): "'AI system' means a machine-based system that is designed
  to operate with varying levels of autonomy and that may exhibit adaptiveness after deployment, and that, for explicit
  or implicit objectives, infers, from the input it receives, how to generate outputs such as predictions, content,
  recommendations, or decisions that can influence physical or virtual environments;"
- OECD.AI, Explanatory memorandum on the updated OECD definition of an AI system (5 March 2024): "In November 2023, OECD
  member countries approved a revised version of the Organisation's definition of an AI system."
- Regulation (EU) 2024/1689, Article 2, same consolidation; the Digital Omnibus changed paragraphs 2 and 7 and added
  paragraph 13, which lets some requirements for high-risk systems in products be limited and is not an exception from
  the scope. Paragraph 1: (a) "providers placing on the market or putting into service AI systems or placing on the
  market general-purpose AI models in the Union, irrespective of whether those providers are established or located
  within the Union or in a third country;" (b) "deployers of AI systems that have their place of establishment or are
  located within the Union;" (c) "providers and deployers of AI systems that have their place of establishment or are
  located in a third country, where the output produced by the AI system is used in the Union;" (d) "importers and
  distributors of AI systems;" (e) product manufacturers that place an AI system on the market with their product under
  their own name; (f) "authorised representatives of providers, which are not established in the Union;" (g) "affected
  persons that are located in the Union." Paragraph 3: "This Regulation does not apply to areas outside the scope of
  Union law", and not to AI systems placed on the market, put into service or used "exclusively for military, defence
  or national security purposes, regardless of the type of entity carrying out those activities." Paragraph 4: not to
  public authorities of a third country or international organisations that use AI in cooperation with the EU on law
  enforcement and the courts, with adequate safeguards. Paragraph 6: not to AI systems or models "specifically developed
  and put into service for the sole purpose of scientific research and development." Paragraph 7: the Act does not
  affect the GDPR. Paragraph 8: not to research, testing or development "prior to their being placed on the market or
  put into service. Testing in real world conditions shall not be covered by that exclusion." Paragraph 10: not to the
  obligations of deployers who are natural persons using AI systems "in the course of a purely personal non-professional
  activity." Paragraph 12: not to "AI systems released under free and open-source licences, unless they are placed on
  the market or put into service as high-risk AI systems or as an AI system that falls under Article 5 or 50."
- Recital 22, read at the AI Act Service Desk: the Act should apply to providers and deployers in a third country "to
  the extent the output produced by those systems is intended to be used in the Union", "To prevent the circumvention of
  this Regulation and to ensure an effective protection of natural persons located in the Union"; its example is an
  operator in the Union that contracts services to an operator in a third country.
The twelve systems, their countries and their purposes are made up by the course; the keys and the five purposes are
the course's simplification of Article 2. Everything that comes from the learner's code and goes into a picture is
shown as fixed labels, or passed through html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-ai-act-scope"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def reaches(system, eu):
    for key in ["market", "user", "output"]:
        if system[key] in eu:
            return True
    return False


def exception(system):
    if system["purpose"] in ["military", "research"]:
        return system["purpose"]
    if system["open_source"] and system["risk"] == "minimal":
        return "open source"
    return "no exception"


def covered(systems, eu):
    names = []
    for system in systems:
        if system["infers"] and reaches(system, eu) and exception(system) == "no exception":
            names.append(system["name"])
    return names


# The 27 member states of the EU, as they stood on 2 December 2026, in English, from A to Z.
EU = ["Austria", "Belgium", "Bulgaria", "Croatia", "Cyprus", "Czechia", "Denmark", "Estonia", "Finland", "France",
      "Germany", "Greece", "Hungary", "Ireland", "Italy", "Latvia", "Lithuania", "Luxembourg", "Malta", "Netherlands",
      "Poland", "Portugal", "Romania", "Slovakia", "Slovenia", "Spain", "Sweden"]


def _system(name, maker, market, user, output, infers, purpose, open_source, risk):
    return {"name": name, "maker": maker, "market": market, "user": user, "output": output, "infers": infers,
            "purpose": purpose, "open_source": open_source, "risk": risk}


# Twelve systems, made up by the course. "maker" is the country where the firm that makes the system is established,
# "market" where the system is placed on the market or put into service, "user" where the one who uses it at work is,
# and "output" where its output is used. "purpose" is "military" (only military, defense or national security),
# "research" (only scientific research), or "mixed" (military and civilian), "police" or "work"; "risk" is the level of the risk pyramid.
SYSTEMS = [
    _system("CV screener", "United States", "Netherlands", "Netherlands", "Netherlands", True, "work", False, "high"),
    _system("credit scores", "Canada", "Canada", "Canada", "Spain", True, "work", False, "high"),
    _system("export chatbot", "Italy", "Canada", "Canada", "Canada", True, "work", False, "limited"),
    _system("target finder", "France", "France", "France", "France", True, "military", False, "high"),
    _system("drone camera", "Germany", "Germany", "Germany", "Germany", True, "mixed", False, "minimal"),
    _system("protein model", "Belgium", "Belgium", "Belgium", "Belgium", True, "research", True, "minimal"),
    _system("photo tagger", "Japan", "Italy", "Italy", "Italy", True, "work", True, "minimal"),
    _system("open chatbot", "France", "France", "France", "France", True, "work", True, "limited"),
    _system("police risk score", "Poland", "Poland", "Poland", "Poland", True, "police", False, "high"),
    _system("route planner", "United States", "United States", "Portugal", "Brazil", True, "work", False, "minimal"),
    _system("translation app", "South Korea", "Austria", "Switzerland", "Switzerland", True, "work", False, "minimal"),
    _system("thermostat", "Sweden", "Sweden", "Sweden", "Sweden", False, "work", False, "minimal"),
]

PLACES = ["maker", "market", "user", "output"]
PURPOSES = ["military", "research", "mixed", "police", "work"]
RISKS = ["unacceptable", "high", "limited", "minimal"]


def verdict(system, eu) -> str:
    """Where a system leaves the three questions: "not an AI system", "outside the EU", an exception, or "covered"."""
    if not system["infers"]:
        return "not an AI system"
    if not reaches(system, eu):
        return "outside the EU"
    found = exception(system)
    return "covered" if found == "no exception" else found


def numbers() -> dict:
    """The numbers the lesson's text names."""
    names = [s["name"] for s in SYSTEMS]
    return {
        "states": len(EU),
        "systems": len(SYSTEMS),
        "reached": [s["name"] for s in SYSTEMS if reaches(s, EU)],
        "maker_outside": [s["name"] for s in SYSTEMS if s["maker"] not in EU and reaches(s, EU)],
        "verdicts": {s["name"]: verdict(s, EU) for s in SYSTEMS},
        "covered": covered(SYSTEMS, EU),
        "index": {n: names.index(n) for n in names},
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
        "title": "Three questions before the AI Act applies",
        "caption": "the definition, the territorial scope and the exceptions",
        "steps": [("Is it an AI system?", ["it infers how to make its output"], "no", "not an AI system",
                   "Article 3(1)"),
                  ("Does it reach the EU?", ["placed on the market, used, or its", "output used in the EU"], "no",
                   "outside the Act", "Article 2(1)"),
                  ("Does an exception apply?", ["only military · only research ·", "open source at minimal risk"],
                   "yes", "outside the Act", "Art. 2(3) to (12)")],
        "end": "Covered",
        "end_note": "the risk level says which rules hold",
        "alt": "Three questions from top to bottom. First: is it an AI system, does it infer how to make its output? "
               "If not, it is not an AI system. Second: does it reach the EU, is it placed on the market, used, or is "
               "its output used in the EU? If not, it is outside the Act. Third: does an exception apply, only "
               "military, only research, or open source at minimal risk? If so, it is outside the Act. Otherwise, the "
               "Act covers the system, and the risk level says which rules hold.",
    },
    "nl": {
        "title": "Drie vragen voordat de AI Act geldt",
        "caption": "de definitie, de territoriale reikwijdte en de uitzonderingen",
        "steps": [("Is het een AI-systeem?", ["het leidt af hoe het output maakt"], "nee", "geen AI-systeem",
                   "artikel 3, punt 1"),
                  ("Bereikt het de EU?", ["op de markt gebracht, gebruikt of", "output gebruikt in de EU"], "nee",
                   "buiten de wet", "artikel 2, lid 1"),
                  ("Geldt er een uitzondering?", ["alleen militair · onderzoek ·", "open source met minimaal risico"],
                   "ja", "buiten de wet", "art. 2, lid 3 tot 12")],
        "end": "Valt eronder",
        "end_note": "het risiconiveau zegt welke regels gelden",
        "alt": "Drie vragen van boven naar beneden. Eerst: is het een AI-systeem, leidt het af hoe het output maakt? "
               "Zo niet, dan is het geen AI-systeem. Dan: bereikt het de EU, wordt het in de EU op de markt gebracht "
               "of gebruikt, of wordt de output in de EU gebruikt? Zo niet, dan valt het buiten de wet. Dan: geldt er "
               "een uitzondering, alleen militair, alleen onderzoek, of open source met minimaal risico? Zo ja, dan "
               "valt het buiten de wet. Anders valt het systeem onder de wet, en het risiconiveau zegt welke regels "
               "gelden.",
    },
}

_BX, _BW, _BH, _BTOP, _BSTEP = 8.0, 190.0, 48.0, 46.0, 66.0   # the boxes: left, width, height, first top, step


def _down(x: float, y1: float, y2: float, color: str) -> list:
    """An arrow from (x, y1) down to (x, y2)."""
    head = f"{x - 3:.1f},{y2 - 4.5:.1f} {x + 3:.1f},{y2 - 4.5:.1f} {x:.1f},{y2:.1f}"
    return [_line(x, y1, x, y2 - 4.5, color, 1.1), f'<polygon points="{head}" style="fill:{color}"/>']


def _right(x1: float, x2: float, y: float, color: str) -> list:
    """An arrow from (x1, y) to the right, to (x2, y)."""
    head = f"{x2 - 4.5:.1f},{y - 3:.1f} {x2 - 4.5:.1f},{y + 3:.1f} {x2:.1f},{y:.1f}"
    return [_line(x1, y, x2 - 4.5, y, color, 1.1), f'<polygon points="{head}" style="fill:{color}"/>']


def idea_picture(lang: str) -> str:
    """The three questions of the lesson as boxes from top to bottom, each with the way out of the Act to its right.
    Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    mid = _BX + _BW / 2
    for k, (question, lines, answer, out, note) in enumerate(w["steps"]):
        top = _BTOP + _BSTEP * k
        parts += [_rect(_BX, top, _BW, _BH, "var(--ea-page)", ink3, rx=4),
                  _t(_BX + 10, top + 17, f"{k + 1}  {question}", 10.5, 700, ink)]
        parts += [_t(_BX + 10, top + 31 + 11 * j, line, 9.5, 500, ink2) for j, line in enumerate(lines)]
        y = top + _BH / 2
        parts += _right(_BX + _BW, 226, y, ink2)
        parts += [_t(_BX + _BW + 6, y - 5, answer, 9.5, 600, ink2), _t(230, y - 1, out, 10, 700, ink),
                  _t(230, y + 11, note, 9, 500, ink2)]
        parts += _down(mid, top + _BH, top + _BSTEP, ink2)
    top = _BTOP + _BSTEP * len(w["steps"])
    parts += [_rect(_BX, top, _BW, 38, "var(--ea-inset)", ink, rx=4),
              _t(_BX + 10, top + 16, w["end"], 11, 700, ink), _t(_BX + 10, top + 30, w["end_note"], 9.5, 500, ink2)]
    return _svg(top + 46, w["alt"], parts)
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
        "reaches": {
            "title": "Your reaches() on twelve systems",
            "intro": "For each system of `C.SYSTEMS`, where its maker, its market, its user and its output are: a "
                     "filled square for a country in the EU, an open square for a country outside it. On the right, "
                     "what your `reaches` says.",
            "none": "Your `reaches` does not give `True` or `False` for each system yet, so there is nothing to draw.",
            "right": "Right: eleven of the twelve systems reach the EU, five of them with a maker outside it, such as "
                     "the CV screener from the United States. Only the export chatbot does not: its maker is in "
                     "Italy, but it is sold, used and read in Canada. Why would a law look at where a system is used, "
                     "and not at where its maker sits?",
            "maker": "Your `reaches` also looks at where the maker is: it says that the export chatbot reaches the "
                     "EU, since its maker is in Italy, but nothing of it is sold, used or read in the EU. Is the "
                     "maker's country one of the places in Article 2(1)?",
            "output": "Your `reaches` misses the credit scores: the firm and its servers are in Canada, but a bank in "
                      "Spain uses the scores. What does point (c) of Article 2(1) say about output?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. Which three places bring a system under the Act?",
            "elsewhere": "Right for the twelve systems, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "exception": {
            "title": "Your exception() on forty kinds of system",
            "intro": "What your `exception` gives for each purpose, closed or open source, at each level of risk: "
                     "U unacceptable, H high, L limited, M minimal. A dash means no exception.",
            "none": "Your `exception` does not give a piece of text for each kind of system yet, so there is nothing "
                    "to draw.",
            "right": "Right: military and research put a system outside the Act at every level of risk. Open source "
                     "does so only at minimal risk: an open chatbot still has to say that it is an AI, and an open "
                     "system for hiring is still high-risk. Why would a law keep its rules for open systems that can "
                     "do harm?",
            "always": "Your `exception` lets every open-source system go, also an open chatbot with a duty to say it "
                      "is an AI, and an open system with high risk. What does the word unless add in Article 2(12)?",
            "minimal": "Your `exception` lets every system with minimal risk go, also one that is not open source. "
                       "Which kind of system does Article 2(12) name?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. When does open source put a system outside the Act?",
            "elsewhere": "Right for these forty kinds, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "covered": {
            "title": "Your covered() on the twelve systems",
            "intro": "Each system of `C.SYSTEMS` goes through the three questions until one of them stops it: the "
                     "course's answers, as a line. On the right, a dot for each name in the list of your `covered`.",
            "none": "Your `covered` does not give a list of names yet, so there is nothing to draw.",
            "right": "Right: the Act covers seven of the twelve systems. The thermostat is not an AI system, the "
                     "export chatbot does not reach the EU, and the target finder, the protein model and the photo "
                     "tagger fall under an exception. Which of the seven has the most rules to follow?",
            "definition": "Your `covered` also lists the thermostat, which follows a rule a person wrote and infers "
                          "nothing. Which question comes first?",
            "reach": "Your `covered` also lists the export chatbot, which is sold, used and read only in Canada. "
                     "Which question does `reaches` answer?",
            "exceptions": "Your `covered` also lists systems that an exception puts outside, such as the target "
                          "finder. What does `exception` give for them?",
            "off": "Some of your dots differ from the course's: drawn in the color of a mistake, with a dashed ring "
                   "where the course puts a dot. Which three things must all hold?",
            "elsewhere": "Right for the twelve systems, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"reaches": "your reaches()", "exception": "your exception()", "covered": "your covered()"},
        "places": ["maker", "market", "user", "output"],
        "reached": "reached",
        "outside": "outside",
        "count_reached": "{n} of 12 reached",
        "eu": "in the EU",
        "not_eu": "outside the EU",
        "purposes": {"military": "military", "research": "research", "mixed": "mixed", "police": "police",
                     "work": "work"},
        "closed": "closed",
        "open": "open source",
        "risks": ["U", "H", "L", "M"],
        "short": {"military": "mil", "research": "res", "open source": "open", "no exception": "–"},
        "legend": "mil military · res research · open open source",
        "gates": [("AI", "system"), ("reaches", "the EU"), ("no", "exception")],
        "list": ("your", "list"),
        "count_list": "your list: {n} systems",
        "alt_reaches": "your reaches gives: {rows}",
        "alt_exception": "your exception gives: {rows}",
        "alt_covered": "your covered gives: {rows}",
    },
    "nl": {
        "reaches": {
            "title": "Je reaches() op twaalf systemen",
            "intro": "Voor elk systeem van `C.SYSTEMS` waar de maker, de markt, de gebruiker en de output zijn: een "
                     "gevuld vierkant voor een land in de EU, een open vierkant voor een land erbuiten. Rechts wat je "
                     "`reaches` zegt.",
            "none": "Je `reaches` geeft nog niet voor elk systeem `True` of `False`, dus er is niets te tekenen.",
            "right": "Goed: elf van de twaalf systemen bereiken de EU, vijf daarvan met een maker buiten de EU, zoals "
                     "de cv-screener uit de Verenigde Staten. Alleen de exportchatbot niet: de maker zit in Italië, "
                     "en toch wordt de chatbot alleen in Canada verkocht, gebruikt en gelezen. Waarom zou een wet kijken waar "
                     "een systeem wordt gebruikt, en niet waar de maker zit?",
            "maker": "Je `reaches` kijkt ook waar de maker zit: volgens je functie bereikt de exportchatbot de EU, "
                     "omdat de maker in Italië zit, terwijl niets van de chatbot in de EU wordt verkocht, gebruikt of "
                     "gelezen. Is het land van de maker een van de plaatsen in artikel 2, lid 1?",
            "output": "Je `reaches` mist de kredietscores: het bedrijf en de servers staan in Canada, terwijl een "
                      "bank in Spanje de scores gebruikt. Wat zegt punt c van artikel 2, lid 1, over output?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Welke drie plaatsen brengen een systeem onder de wet?",
            "elsewhere": "Goed voor de twaalf systemen, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "exception": {
            "title": "Je exception() op veertig soorten systemen",
            "intro": "Wat je `exception` geeft voor elk doel, gesloten of open source, bij elk risiconiveau: O "
                     "onaanvaardbaar, H hoog, B beperkt, M minimaal. Een streepje is geen uitzondering.",
            "none": "Je `exception` geeft nog geen stuk tekst voor elke soort systeem, dus er is niets te tekenen.",
            "right": "Goed: militair gebruik en onderzoek zetten een systeem buiten de wet, bij elk risiconiveau. Open "
                     "source doet dat alleen bij minimaal risico: een open chatbot moet nog steeds zeggen dat het een "
                     "AI is, en een open systeem voor sollicitaties heeft nog steeds een hoog risico. Waarom zou een "
                     "wet de regels houden voor open systemen die schade kunnen doen?",
            "always": "Je `exception` laat elk opensourcesysteem gaan, ook een open chatbot die moet zeggen dat het "
                      "een AI is, en een open systeem met een hoog risico. Wat voegt het woord unless toe in artikel "
                      "2, lid 12?",
            "minimal": "Je `exception` laat elk systeem met minimaal risico gaan, ook een systeem dat geen open source "
                       "is. Welke soort systemen noemt artikel 2, lid 12?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Wanneer zet open source een systeem buiten de wet?",
            "elsewhere": "Goed voor deze veertig soorten, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "covered": {
            "title": "Je covered() op de twaalf systemen",
            "intro": "Elk systeem van `C.SYSTEMS` gaat door de drie vragen, tot een van de vragen het systeem "
                     "tegenhoudt: de antwoorden van de course, als een lijn. Rechts een stip voor elke naam in de "
                     "lijst van je `covered`.",
            "none": "Je `covered` geeft nog geen lijst met namen, dus er is niets te tekenen.",
            "right": "Goed: de wet geldt voor zeven van de twaalf systemen. De thermostaat is geen AI-systeem, de "
                     "exportchatbot bereikt de EU niet, en voor de doelzoeker, het eiwitmodel en de fototagger geldt "
                     "een uitzondering. Welk van de zeven systemen moet aan de meeste regels voldoen?",
            "definition": "Je `covered` noemt ook de thermostaat, en de thermostaat volgt een regel van een mens en "
                          "leidt niets af. Welke vraag komt eerst?",
            "reach": "Je `covered` noemt ook de exportchatbot, en de exportchatbot wordt alleen in Canada verkocht, "
                     "gebruikt en gelezen. Op welke vraag geeft `reaches` antwoord?",
            "exceptions": "Je `covered` noemt ook systemen die buiten de wet vallen door een uitzondering, zoals de "
                          "doelzoeker. Wat geeft `exception` voor deze systemen?",
            "off": "Sommige stippen wijken af van de course: getekend in de kleur van een fout, met een gestreepte "
                   "ring waar de course een stip zet. Welke drie dingen moeten allemaal kloppen?",
            "elsewhere": "Goed voor de twaalf systemen, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "yours": {"reaches": "je reaches()", "exception": "je exception()", "covered": "je covered()"},
        "places": ["maker", "markt", "gebruiker", "output"],
        "reached": "bereikt",
        "outside": "buiten",
        "count_reached": "{n} van 12 bereikt",
        "eu": "in de EU",
        "not_eu": "buiten de EU",
        "purposes": {"military": "militair", "research": "onderzoek", "mixed": "gemengd",
                     "police": "politie", "work": "werk"},
        "closed": "gesloten",
        "open": "open source",
        "risks": ["O", "H", "B", "M"],
        "short": {"military": "mil", "research": "ond", "open source": "open", "no exception": "–"},
        "legend": "mil militair · ond onderzoek · open open source",
        "gates": [("AI-", "systeem"), ("bereikt", "de EU"), ("geen uit-", "zondering")],
        "list": ("je", "lijst"),
        "count_list": "je lijst: {n} systemen",
        "alt_reaches": "je reaches geeft: {rows}",
        "alt_exception": "je exception geeft: {rows}",
        "alt_covered": "je covered geeft: {rows}",
    },
}

# the names of the twelve systems in the pictures, in each language
SYSTEM_NAMES = {
    "en": {s["name"]: s["name"] for s in SYSTEMS},
    "nl": {"CV screener": "cv-screener", "credit scores": "kredietscores", "export chatbot": "exportchatbot",
           "target finder": "doelzoeker", "drone camera": "dronecamera", "protein model": "eiwitmodel",
           "photo tagger": "fototagger", "open chatbot": "open chatbot", "police risk score": "risicoscore politie",
           "route planner": "routeplanner", "translation app": "vertaalapp", "thermostat": "thermostaat"},
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_KNOWN = ("military", "research", "open source", "no exception")
# every kind of system the picture of exception() draws: each purpose, closed and open, at each level of risk
KINDS = [{"purpose": p, "open_source": o, "risk": r} for p in PURPOSES for o in (False, True) for r in RISKS]


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*copy.deepcopy(c)) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _like(got, args: list, make) -> bool:
    """True when got is what make gives on each of args."""
    return check.same_value(got, [make(*copy.deepcopy(a)) for a in args])


def _row_mark(x: float, y: float, w: float, h: float, right_: bool, text_: str, size: float = 9.5,
              pad: float = 2.5) -> list:
    """The learner's answer in a small box: blue when it is the course's, in the color of a mistake with a dashed
    box around it when it is not."""
    pred, loss, ink = _COLORS[:3]
    out = [_rect(x, y, w, h, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)", pred if right_ else loss,
                 rx=2)]
    if not right_:
        out.append(_rect(x - pad, y - pad, w + 2 * pad, h + 2 * pad, "none", ink, "2 1.5", rx=3))
    out.append(_t(x + w / 2, y + h / 2 + size * 0.36, text_, size, 700, pred if right_ else loss, "middle"))
    return out


_RX0, _RCOL, _RY0, _RROW = 118.0, 32.0, 42.0, 18.0   # reaches(): first column, column width, first row, row height


def reaches_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["reaches"]
    fn = _fn(seen)
    args = [(copy.deepcopy(s), list(EU)) for s in SYSTEMS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(type(g) is bool for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [reaches(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["reaches"], 10.5, 700, loss if off else pred, "end")]
    for j, place in enumerate(words_["places"]):
        parts.append(_t(_RX0 + _RCOL * j + 6, 32, place, 9, 600, ink2, "middle"))
    for i, s in enumerate(SYSTEMS):
        y = _RY0 + _RROW * i
        parts.append(_t(8, y + 9, SYSTEM_NAMES[lang][s["name"]], 10, 600, ink))
        for j, key in enumerate(PLACES):
            x = _RX0 + _RCOL * j
            inside = s[key] in EU
            parts.append(_rect(x + 1, y + 1, 10, 10, ink2 if inside else "var(--ea-page)", ink2, rx=1))
        parts += _row_mark(262, y, 58, 13, got[i] == want[i], words_["reached"] if got[i] else words_["outside"])
    y = _RY0 + _RROW * len(SYSTEMS) + 10
    parts += [_rect(8, y - 9, 10, 10, ink2, ink2, rx=1), _t(22, y, words_["eu"], 9, 500, ink2),
              _rect(92, y - 9, 10, 10, "var(--ea-page)", ink2, rx=1), _t(106, y, words_["not_eu"], 9, 500, ink2),
              _t(320, y, words_["count_reached"].format(n=sum(got)), 10, 700, loss if off else pred, "end")]

    def with_maker(system, eu):
        return any(system[k] in eu for k in PLACES)

    def no_output(system, eu):
        return system["market"] in eu or system["user"] in eu

    note = (_note(w["maker"], _LOSS_UI) if off and _like(got, args, with_maker) else
            _note(w["output"], _LOSS_UI) if off and _like(got, args, no_output) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, reaches) else _note(w["right"]))
    alt = words_["alt_reaches"].format(rows=", ".join(
        f"{SYSTEM_NAMES[lang][s['name']]} {words_['reached'] if g else words_['outside']}" for s, g in zip(SYSTEMS, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_EX0, _ECOL, _EGAP, _EY0, _EROW = 96.0, 27.0, 10.0, 44.0, 20.0   # exception(): first column, width, gap, rows


def exception_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["exception"]
    fn = _fn(seen)
    args = [(dict(k),) for k in KINDS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(isinstance(g, str) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [exception(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS

    def col_x(open_: bool, r: int) -> float:
        return _EX0 + (len(RISKS) * _ECOL + _EGAP) * open_ + _ECOL * r

    parts = [_t(322, 11, words_["yours"]["exception"], 10.5, 700, loss if off else pred, "end")]
    for open_ in (False, True):
        left, right_ = col_x(open_, 0), col_x(open_, len(RISKS) - 1) + _ECOL - 4
        parts += [_t((left + right_) / 2, 25, words_["open"] if open_ else words_["closed"], 9.5, 700, ink, "middle"),
                  _line(left, 29, right_, 29, ink3, 0.8)]
        for r, risk in enumerate(words_["risks"]):
            parts.append(_t(col_x(open_, r) + (_ECOL - 4) / 2, 39, risk, 9, 600, ink2, "middle"))
    k = 0
    for i, purpose in enumerate(PURPOSES):
        y = _EY0 + _EROW * i
        parts.append(_t(8, y + 10, words_["purposes"][purpose], 10, 600, ink))
        for open_ in (False, True):
            for r in range(len(RISKS)):
                x, mine, course_ = col_x(open_, r), got[k], want[k]
                text_ = words_["short"].get(mine, "?") if mine in _KNOWN else "?"
                if mine == course_ and mine == "no exception":
                    parts.append(_t(x + (_ECOL - 4) / 2, y + 10, text_, 9.5, 500, ink3, "middle"))
                else:
                    parts += _row_mark(x, y + 1, _ECOL - 4, 13, mine == course_, text_, 8.5, 1.2)
                k += 1
    y = _EY0 + _EROW * len(PURPOSES) + 8
    parts.append(_t(8, y, words_["legend"], 9, 500, ink2))

    def always(system):
        if system["purpose"] in ["military", "research"]:
            return system["purpose"]
        return "open source" if system["open_source"] else "no exception"

    def minimal(system):
        if system["purpose"] in ["military", "research"]:
            return system["purpose"]
        return "open source" if system["risk"] == "minimal" else "no exception"

    note = (_note(w["always"], _LOSS_UI) if off and _like(got, args, always) else
            _note(w["minimal"], _LOSS_UI) if off and _like(got, args, minimal) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, exception) else _note(w["right"]))
    alt = words_["alt_exception"].format(rows=", ".join(
        f"{words_['purposes'][a[0]['purpose']]} {words_['open'] if a[0]['open_source'] else words_['closed']} "
        f"{a[0]['risk']}: {g[:20]}" for a, g in zip(args, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_CG, _CY0, _CROW, _CLIST = (128.0, 176.0, 224.0), 46.0, 18.0, 290.0   # covered(): the gates, rows, the list


def covered_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["covered"]
    fn = _fn(seen)
    args = [(copy.deepcopy(SYSTEMS), list(EU))]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or type(got[0]) is not list or not all(isinstance(n, str) for n in got[0]):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [covered(*a) for a in args]
    off = got != want
    mine = set(got[0])
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["covered"], 10.5, 700, loss if off else pred, "end")]
    for x, (top, bottom) in zip(_CG + (_CLIST,), words_["gates"] + [words_["list"]]):
        parts += [_t(x, 25, top, 9, 600, ink2, "middle"), _t(x, 35, bottom, 9, 600, ink2, "middle")]
    bottom_ = _CY0 + _CROW * len(SYSTEMS) - 8
    for x in _CG:
        parts.append(_line(x, _CY0 - 6, x, bottom_, "var(--ea-line)", 0.8))
    for i, s in enumerate(SYSTEMS):
        y = _CY0 + _CROW * i
        name = s["name"]
        parts.append(_t(8, y + 4, SYSTEM_NAMES[lang][name], 10, 600, ink))
        passed = [s["infers"], reaches(s, EU), exception(s) == "no exception"]
        stop = passed.index(False) if False in passed else len(passed)
        end = _CG[stop] if stop < len(passed) else _CLIST - 10
        parts.append(_line(_CG[0] - 14, y, end, y, ink3, 1.4))
        if stop < len(passed):
            parts.append(_line(end, y - 5, end, y + 5, ink2, 1.6))
        if name in mine:
            right_ = stop == len(passed)
            parts.append(f'<circle cx="{_CLIST:.1f}" cy="{y:.1f}" r="4.2" style="fill:{pred if right_ else loss}"/>')
            if not right_:
                parts.append(f'<circle cx="{_CLIST:.1f}" cy="{y:.1f}" r="7" '
                             f'style="fill:none;stroke:{ink};stroke-width:1;stroke-dasharray:2 1.5"/>')
        elif stop == len(passed):
            parts.append(f'<circle cx="{_CLIST:.1f}" cy="{y:.1f}" r="5" '
                         f'style="fill:none;stroke:{ink};stroke-width:1;stroke-dasharray:2 1.5"/>')
    y = bottom_ + 20
    parts.append(_t(320, y, words_["count_list"].format(n=len(got[0])), 10, 700, loss if off else pred, "end"))

    def no_infers(systems, eu):
        return [s["name"] for s in systems if reaches(s, eu) and exception(s) == "no exception"]

    def no_reach(systems, eu):
        return [s["name"] for s in systems if s["infers"] and exception(s) == "no exception"]

    def no_exception(systems, eu):
        return [s["name"] for s in systems if s["infers"] and reaches(s, eu)]

    note = (_note(w["definition"], _LOSS_UI) if off and _like(got, args, no_infers) else
            _note(w["reach"], _LOSS_UI) if off and _like(got, args, no_reach) else
            _note(w["exceptions"], _LOSS_UI) if off and _like(got, args, no_exception) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, covered) else _note(w["right"]))
    alt = words_["alt_covered"].format(rows=", ".join(str(n)[:30] for n in got[0]) or "[]")
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])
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

class Shown(dict):
    """A dictionary of the lesson's, written in the check's messages by its name, such as C.SYSTEMS[0]."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


class Named(list):
    """A list of the lesson's, written in the check's messages by its name, such as C.EU."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return [copy.deepcopy(x, memo) for x in self]


def _eu() -> Named:
    return Named(EU, "C.EU")


def _systems(start: int, stop: int) -> Named:
    shown = "C.SYSTEMS" if (start, stop) == (0, len(SYSTEMS)) else \
        f"C.SYSTEMS[{start or ''}:{stop if stop < len(SYSTEMS) else ''}]"
    return Named(SYSTEMS[start:stop], shown)


# exercise 1: reaches, whether the AI Act reaches a system
def _re(fill: str) -> str:
    return (f"def reaches(system, eu):\n    for key in {fill}:\n        if system[key] in eu:\n"
            "            return True\n    return False\n")


_RE_START = _re("...")
_RE = _re('["market", "user", "output"]')
_RE_MAKER = _re('["maker", "market", "user", "output"]')
_RE_NO_OUTPUT = _re('["market", "user"]')
_RE_NO_USER = _re('["market", "output"]')
_RE_NO_MARKET = _re('["user", "output"]')
_RE_BARE = _re("[market, user, output]")
_RE_KEY = _re('["market", "deployer", "output"]')


# exercise 2: exception, the exception of Article 2 that puts a system outside the Act
def _ex(fill: str) -> str:
    return ('def exception(system):\n    if system["purpose"] in ["military", "research"]:\n'
            f'        return system["purpose"]\n    if {fill}:\n        return "open source"\n'
            '    return "no exception"\n')


_EX_START = _ex("...")
_EX = _ex('system["open_source"] and system["risk"] == "minimal"')
_EX_ALWAYS = _ex('system["open_source"]')
_EX_MINIMAL = _ex('system["risk"] == "minimal"')
_EX_OR = _ex('system["open_source"] or system["risk"] == "minimal"')
_EX_NOT_HIGH = _ex('system["open_source"] and system["risk"] != "high"')
_EX_BARE = _ex('system[open_source] and system["risk"] == "minimal"')
_EX_SPACE = _ex('system["open source"] and system["risk"] == "minimal"')


# exercise 3: covered, the systems in a list that the Act covers
def _co(fill: str) -> str:
    return ("def covered(systems, eu):\n    names = []\n    for system in systems:\n"
            f'        if {fill}:\n            names.append(system["name"])\n    return names\n')


_CO_START = _co("...")
_CO = _co('system["infers"] and reaches(system, eu) and exception(system) == "no exception"')
_CO_NO_INFERS = _co('reaches(system, eu) and exception(system) == "no exception"')
_CO_NO_REACH = _co('system["infers"] and exception(system) == "no exception"')
_CO_NO_EXCEPTION = _co('system["infers"] and reaches(system, eu)')
_CO_FLIPPED = _co('system["infers"] and reaches(system, eu) and exception(system) != "no exception"')
_CO_OR = _co('system["infers"] or reaches(system, eu) or exception(system) == "no exception"')
_CO_C = _co('system["infers"] and C.reaches(system, eu) and C.exception(system) == "no exception"')
_CO_ARGS = _co('system["infers"] and reaches(system) and exception(system) == "no exception"')

# In the visible cases of reaches, the market and the user of a system are in the same country, so that a function
# that leaves out one of the two gives the same; the hidden cases have the route planner (only its user is in the EU)
# and the translation app (only its market is). In the visible cases of exception, an open system has minimal or high
# risk, so that a function that only leaves out high risk gives the same; the hidden cases have the open chatbot,
# with limited risk. In the visible cases of covered, every system infers; the hidden cases have the thermostat.


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _bare_place(e: BaseException) -> bool:
    """A NameError from a key without quotes: `[market, user, output]`."""
    return isinstance(e, NameError) and any(f"'{p}'" in str(e) for p in PLACES)


def _bare_word(e: BaseException) -> bool:
    """A NameError from a key or a level without quotes: `system[open_source]`, `== minimal`."""
    return isinstance(e, NameError) and any(f"'{w}'" in str(e) for w in ("open_source", "risk", "minimal", "purpose"))


def _missing_key(e: BaseException) -> bool:
    return isinstance(e, KeyError)


def _c_prefix(e: BaseException) -> bool:
    return isinstance(e, NameError) and "'C'" in str(e)


def _call_args(e: BaseException) -> bool:
    """A TypeError from calling reaches or exception with the wrong number of arguments."""
    return isinstance(e, TypeError) and ("reaches()" in str(e) or "exception()" in str(e))


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "reaches": FunctionBox(
        name="reaches",
        function="reaches",
        start=_RE_START,
        solution=_RE,
        visible=[({"maker": "Japan", "market": "Italy", "user": "Italy", "output": "Italy"}, ["Italy", "Spain"]),
                 ({"maker": "Canada", "market": "Canada", "user": "Canada", "output": "Spain"}, ["Italy", "Spain"]),
                 ({"maker": "Italy", "market": "Canada", "user": "Canada", "output": "Canada"}, ["Italy", "Spain"])],
        hidden=[(Shown(s, f"C.SYSTEMS[{i}]"), _eu()) for i, s in enumerate(SYSTEMS)]
        + [({"maker": "Japan", "market": "Japan", "user": "Japan", "output": "Japan"}, _eu()),
           ({"maker": "Italy", "market": "Italy", "user": "Italy", "output": "Italy"}, [])],
        first=[_DOTS],
        picture=reaches_picture,
        mistakes=[
            Mistake("quotes", error=_bare_place,
                    en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads a key as "
                       "a name, and that name does not exist. How do you write a key as a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python een "
                       "key als een naam, en deze naam bestaat niet. Hoe schrijf je een key als een stuk tekst?"),
            Mistake("key", error=_missing_key,
                    en="With `{call}`, your function stops with a `KeyError`: one of your keys is not in the "
                       "dictionary. The places of a system are under `\"maker\"`, `\"market\"`, `\"user\"` and "
                       "`\"output\"`. Which three of them do you need?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: een van je keys staat niet in de "
                       "dictionary. De plaatsen van een systeem staan onder `\"maker\"`, `\"market\"`, `\"user\"` en "
                       "`\"output\"`. Welke drie heb je nodig?"),
            Mistake("maker", wrong=_RE_MAKER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function also looks at where the "
                       "maker is. Is the country of the maker one of the three places of Article 2(1)?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie kijkt ook waar de maker zit. Is "
                       "het land van de maker een van de drie plaatsen van artikel 2, lid 1?"),
            Mistake("output", wrong=_RE_NO_OUTPUT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function leaves out where the output "
                       "is used. What does point (c) of Article 2(1) say about a firm outside the EU whose output is "
                       "used in the EU?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat weg waar de output wordt "
                       "gebruikt. Wat zegt punt c van artikel 2, lid 1, over een bedrijf buiten de EU met output die "
                       "in de EU wordt gebruikt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the list of the three keys whose country brings a system under the "
                            "Act.",
                      "nl": "Vervang de `...` door de lijst met de drie keys waarvan het land een systeem onder de wet "
                            "brengt."},
            "arguments": _args_text("system, eu", {"en": "a dictionary and a list",
                                                   "nl": "een dictionary en een lijst"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your list hold the three places "
                            "of Article 2(1): where the system is placed on the market, where its user is, and where "
                            "its output is used?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Staan in je lijst de drie plaatsen van "
                            "artikel 2, lid 1: waar het systeem op de markt komt, waar de gebruiker zit, en waar de "
                            "output wordt gebruikt?"},
            "almost": {"en": "Right for the cases the check shows first, in which the market and the user of a system "
                             "are in the same country. But `{call}` gives `{got}`, and it should give `{want}`. Does "
                             "your list hold both the market and the user?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de markt en de gebruiker "
                             "van een systeem in hetzelfde land zitten. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Staan zowel de markt als de gebruiker in je lijst?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which system does not reach the EU, and how "
                              "many reach it with a maker outside the EU?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk systeem bereikt de EU niet, en hoeveel "
                              "systemen bereiken de EU met een maker buiten de EU?"},
        },
    ),
    "exception": FunctionBox(
        name="exception",
        function="exception",
        start=_EX_START,
        solution=_EX,
        visible=[({"purpose": "work", "open_source": True, "risk": "minimal"},),
                 ({"purpose": "work", "open_source": True, "risk": "high"},),
                 ({"purpose": "work", "open_source": False, "risk": "minimal"},)],
        hidden=[(Shown(s, f"C.SYSTEMS[{i}]"),) for i, s in enumerate(SYSTEMS)]
        + [({"purpose": "research", "open_source": True, "risk": "minimal"},),
           ({"purpose": "mixed", "open_source": True, "risk": "limited"},),
           ({"purpose": "police", "open_source": True, "risk": "unacceptable"},),
           ({"purpose": "military", "open_source": True, "risk": "minimal"},)],
        first=[_DOTS],
        picture=exception_picture,
        mistakes=[
            Mistake("quotes", error=_bare_word,
                    en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads a key or "
                       "a level as a name, and that name does not exist. How do you write `\"open_source\"` and "
                       "`\"minimal\"` as pieces of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python een "
                       "key of een niveau als een naam, en deze naam bestaat niet. Hoe schrijf je `\"open_source\"` "
                       "en `\"minimal\"` als stukken tekst?"),
            Mistake("key", error=_missing_key,
                    en="With `{call}`, your function stops with a `KeyError`: that key is not in the dictionary. The "
                       "keys here are `\"purpose\"`, `\"open_source\"` and `\"risk\"`, with an underscore in "
                       "`\"open_source\"`. Which two do you need?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: deze key staat niet in de dictionary. De "
                       "keys zijn hier `\"purpose\"`, `\"open_source\"` en `\"risk\"`, met een liggend streepje in "
                       "`\"open_source\"`. Welke twee heb je nodig?"),
            Mistake("always", wrong=_EX_ALWAYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lets every open-source "
                       "system go, whatever its risk. What comes after the word unless in Article 2(12)?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat elk opensourcesysteem gaan, "
                       "bij elk risico. Wat komt er na het woord unless in artikel 2, lid 12?"),
            Mistake("minimal", wrong=_EX_MINIMAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lets every system with "
                       "minimal risk go, also one that is not open source. Which systems does Article 2(12) name?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat elk systeem met minimaal "
                       "risico gaan, ook een systeem dat geen open source is. Welke systemen noemt artikel 2, lid 12?"),
            Mistake("or", wrong=_EX_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, your function lets a system go "
                       "when only one of the two holds. Which two things must both hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` laat je functie een systeem gaan "
                       "als een van de twee klopt. Welke twee dingen moeten allebei kloppen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for the open-source exception of Article 2(12).",
                      "nl": "Vervang de `...` door de voorwaarde voor de uitzondering voor open source uit artikel 2, "
                            "lid 12."},
            "arguments": _args_text("system", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your condition ask both things: "
                            "is the system open source, and is its risk minimal?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je voorwaarde beide dingen: is "
                            "het systeem open source, en is het risico minimaal?"},
            "almost": {"en": "Right for the cases the check shows first, in which an open system has minimal or high "
                             "risk. But `{call}` gives `{got}`, and it should give `{want}`. Does open source help a "
                             "system with limited risk, such as a chatbot that must say it is an AI, or a prohibited "
                             "practice?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin een open systeem een "
                             "minimaal of een hoog risico heeft. Maar `{call}` geeft `{got}`, en het moet `{want}` "
                             "zijn. Helpt open source bij een systeem met beperkt risico, zoals een chatbot die moet "
                             "zeggen dat het een AI is, of bij een verboden praktijk?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: for which kinds of open-source system does your "
                              "function give no exception?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: voor welke soorten opensourcesystemen geeft "
                              "je functie geen uitzondering?"},
        },
    ),
    "covered": FunctionBox(
        name="covered",
        function="covered",
        start=_CO_START,
        solution=_CO,
        names={"reaches": reaches, "exception": exception},
        visible=[(_systems(0, 4), _eu()), (_systems(4, 8), _eu()), (_systems(8, 11), ["Poland"])],
        hidden=[(_systems(0, len(SYSTEMS)), _eu()), (_systems(11, len(SYSTEMS)), _eu()), ([], _eu())],
        first=[_DOTS],
        picture=covered_picture,
        mistakes=[
            Mistake("c-prefix", error=_c_prefix,
                    en="In the box, the course's functions are called just `reaches` and `exception`, without `C.` in "
                       "front of them. Which part of your calls can go?",
                    nl="In het vak heten de functies van de course gewoon `reaches` en `exception`, zonder `C.` "
                       "vooraan. Welk deel van je aanroepen kan weg?"),
            Mistake("call-args", error=_call_args,
                    en="With `{call}`, your function stops with a `TypeError`: `reaches` needs two things, the system "
                       "and the list of EU countries, and `exception` one, the system. Do your calls give each "
                       "function what it needs?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `reaches` heeft twee dingen nodig, het "
                       "systeem en de lijst met EU-landen, en `exception` één, het systeem. Geven je aanroepen elke "
                       "functie wat de functie nodig heeft?"),
            Mistake("reach", wrong=_CO_NO_REACH,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function also takes a system that "
                       "does not reach the EU, such as the export chatbot. Which of the two course functions answers "
                       "that question?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie neemt ook een systeem dat de EU "
                       "niet bereikt, zoals de exportchatbot. Welke van de twee functies van de course beantwoordt "
                       "deze vraag?"),
            Mistake("exceptions", wrong=_CO_NO_EXCEPTION,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function also takes a system that an "
                       "exception puts outside, such as the target finder. What should `exception(system)` give for "
                       "a system the Act covers?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie neemt ook een systeem dat door "
                       "een uitzondering buiten de wet valt, zoals de doelzoeker. Wat moet `exception(system)` geven "
                       "voor een systeem waarvoor de wet geldt?"),
            Mistake("flipped", wrong=_CO_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function takes the systems that an "
                       "exception puts outside, and leaves the others. Which answer of `exception(system)` belongs to "
                       "a system the Act covers?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie neemt de systemen die door een "
                       "uitzondering buiten de wet vallen, en laat de andere liggen. Welk antwoord van "
                       "`exception(system)` hoort bij een systeem waarvoor de wet geldt?"),
            Mistake("or", wrong=_CO_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, one yes is enough for your "
                       "function. Which word makes all three questions count?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` is één ja genoeg voor je functie. "
                       "Met welk woord tellen alle drie de vragen mee?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a system that the Act covers: it infers, the Act "
                            "reaches it, and no exception applies.",
                      "nl": "Vervang de `...` door de voorwaarde voor een systeem waarvoor de wet geldt: het systeem "
                            "leidt af, de wet bereikt het systeem, en er geldt geen uitzondering."},
            "arguments": _args_text("systems, eu", {"en": "two lists", "nl": "twee lijsten"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your condition ask all three "
                            "questions, joined with `and`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Stelt je voorwaarde alle drie de "
                            "vragen, verbonden met `and`?"},
            "almost": {"en": "Right for the cases the check shows first, in which every system infers. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. Is a system that follows rules a person "
                             "wrote an AI system?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elk systeem afleidt. Maar "
                             "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is een systeem dat regels van een "
                             "mens volgt een AI-systeem?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: at which question does each of the five "
                              "systems outside the Act stop?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke vraag stopt elk van de vijf "
                              "systemen buiten de wet?"},
        },
    ),
}

# The lesson is done when these are correct. "basis" is the choice question at the end.
REQUIRED = ["reaches", "exception", "covered", "basis"]

_RE_RETURN = "    return False\n"
_EX_RETURN = '    return "no exception"\n'
_CO_RETURN = "    return names\n"

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("reaches", _RE_START, "empty", None),
    ("reaches", "", "empty", None),
    ("reaches", _RE, "correct", None),
    ("reaches", _re('("market", "user", "output")'), "correct", None),
    ("reaches", _re('["output", "market", "user"]'), "correct", None),
    ("reaches", _re('"market", "user", "output"'), "correct", None),
    ("reaches", _RE_NO_USER, "almost", None),
    ("reaches", _RE_NO_MARKET, "almost", None),
    ("reaches", _RE_MAKER, "wrong", "maker"),
    ("reaches", _re('["user", "market", "maker", "output"]'), "wrong", "maker"),
    ("reaches", _RE_NO_OUTPUT, "wrong", "output"),
    ("reaches", _re('["user", "market"]'), "wrong", "output"),
    ("reaches", _re('["maker"]'), "wrong", None),
    ("reaches", _RE_BARE, "error", "quotes"),
    ("reaches", _RE_KEY, "error", "key"),
    ("reaches", _re('["market", "user", "output"'), "error", None),
    ("reaches", _RE.replace("def reaches(system, eu):", "def reaches(system):"), "error", "arguments"),
    ("reaches", _RE.replace(_RE_RETURN, "    if eu == -1:\n        return False\n"), "wrong", "unreached"),
    ("reaches", _RE.replace("            return True\n", "            found = True\n").replace(_RE_RETURN, "    found = False\n"),
     "wrong", "no-return"),
    ("reaches", _RE.replace(_RE_RETURN, "    print(False)\n"), "wrong", "prints"),
    ("reaches", _RE.replace(_RE_RETURN, "    more = ...\n" + _RE_RETURN), "wrong", "dots-left"),
    ("reaches", "x = 1\n", "wrong", "no-function"),
    ("exception", _EX_START, "empty", None),
    ("exception", "", "empty", None),
    ("exception", _EX, "correct", None),
    ("exception", _ex('system["risk"] == "minimal" and system["open_source"]'), "correct", None),
    ("exception", _ex('system["open_source"] and system["risk"] not in ["unacceptable", "high", "limited"]'),
     "correct", None),
    ("exception", _EX_NOT_HIGH, "almost", None),
    ("exception", _ex('system["open_source"] and system["risk"] not in ["high"]'), "almost", None),
    ("exception", _EX_ALWAYS, "wrong", "always"),
    ("exception", _ex('system["open_source"] == True'), "wrong", "always"),
    ("exception", _EX_MINIMAL, "wrong", "minimal"),
    ("exception", _EX_OR, "wrong", "or"),
    ("exception", _ex('system["open_source"] and system["risk"] == "high"'), "wrong", None),
    ("exception", _EX_BARE, "error", "quotes"),
    ("exception", _ex('system["open_source"] and system["risk"] == minimal'), "error", "quotes"),
    ("exception", _EX_SPACE, "error", "key"),
    ("exception", _ex('system["open_source"] and'), "error", None),
    ("exception", _EX.replace("def exception(system):", "def exception():"), "error", "arguments"),
    ("exception", _EX.replace(_EX_RETURN, '    if system == -1:\n        return "no exception"\n'), "wrong",
     "unreached"),
    ("exception", _EX.replace("        return system[\"purpose\"]\n", "        found = system[\"purpose\"]\n")
     .replace('        return "open source"\n', '        found = "open source"\n')
     .replace(_EX_RETURN, '    found = "no exception"\n'), "wrong", "no-return"),
    ("exception", _EX.replace(_EX_RETURN, '    print("no exception")\n'), "wrong", "prints"),
    ("exception", _EX.replace(_EX_RETURN, "    more = ...\n" + _EX_RETURN), "wrong", "dots-left"),
    ("exception", "x = 1\n", "wrong", "no-function"),
    ("covered", _CO_START, "empty", None),
    ("covered", "", "empty", None),
    ("covered", _CO, "correct", None),
    ("covered", _co('exception(system) == "no exception" and reaches(system, eu) and system["infers"]'), "correct",
     None),
    ("covered", _co('system["infers"] == True and reaches(system, eu) == True and exception(system) == "no exception"'),
     "correct", None),
    ("covered", _CO_NO_INFERS, "almost", None),
    ("covered", _CO_NO_REACH, "wrong", "reach"),
    ("covered", _CO_NO_EXCEPTION, "wrong", "exceptions"),
    ("covered", _CO_FLIPPED, "wrong", "flipped"),
    ("covered", _CO_OR, "wrong", "or"),
    ("covered", _CO_C, "error", "c-prefix"),
    ("covered", _CO_ARGS, "error", "call-args"),
    ("covered", _co('system["infers"] and reaches(system, eu) and exception(system, eu) == "no exception"'), "error",
     "call-args"),
    ("covered", _co('system["infers"] and'), "error", None),
    ("covered", _CO.replace("def covered(systems, eu):", "def covered(systems):"), "error", "arguments"),
    ("covered", _CO.replace(_CO_RETURN, "    if len(names) == -1:\n        return names\n"), "wrong", "unreached"),
    ("covered", _CO.replace(_CO_RETURN, "    result = names\n"), "wrong", "no-return"),
    ("covered", _CO.replace(_CO_RETURN, "    print(names)\n"), "wrong", "prints"),
    ("covered", _CO.replace(_CO_RETURN, "    more = ...\n" + _CO_RETURN), "wrong", "dots-left"),
    ("covered", "x = 1\n", "wrong", "no-function"),
]
