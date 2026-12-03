"""Checks of the lesson law-project-ai-act, the second step of the project society: the learner answers the questions
of the AI Act about their own AI application in a dictionary, facts; level takes those facts through the questions of
the module and gives the level of the risk pyramid where they stop; duties gives the duties that the level and the
learner's role bring. All three go into the project, as society/facts.py, society/level.py and society/duties.py, next
to society/application.py of the first step, and the report of the lesson reads all four.

The rules come from the lessons before this one, with the sources read there on 2 December 2026, mostly the AI Act
as consolidated by the AI Act Service Desk "as at 27 July 2026": Article 3, points 1 (AI system), 3 (provider) and
4 (deployer, not "in the course of a personal non-professional activity"), from law-ai-act-scope and
law-ai-act-roles; Article 2, paragraphs 1, 3, 6 and 10 (the EU, military purposes, scientific research, a purely personal
non-professional activity), from law-ai-act-scope and law-ai-act-roles; Article 5, paragraph 1, points (a) to (h) and the new points (ba) and (bb) from 2 December 2026, from
soc-people-and-machines and law-ai-act-biometrics; Article 6, paragraphs 2 and 3, and Annex III, from
law-ai-act-high-risk, with the rules for Annex III from 2 December 2027; Articles 16, 43 and 47 (conformity
assessment, EU declaration of conformity, CE marking), from law-ce-marking; Article 26 (deployers: instructions for
use, human oversight by people with the competence, training and authority, logs kept for at least six months), from
law-ai-act-roles; Article 50, paragraphs 1 and 2, from 2 August 2026, from law-ai-act-transparency; and the GDPR,
Article 6 (six lawful bases), Article 5(1)(b) (purpose limitation) and Article 17 (right to erasure), from rai-gdpr,
with the EDPB's Opinion 28/2024 on anonymous models from law-gdpr-and-ai.

Read for this lesson, on 2 December 2026:
- appliedAI Initiative, "AI Act: Risk Classification of AI Systems from a Practical Perspective", March 2023,
  https://www.appliedai.de/en/ai-resources/white-papers/ai-act-risk-classification-of-ai-systems-from-a-practical-perspective/
  and the white paper itself: 106 AI systems from companies, classified by the Commission's draft of April 2021;
  19 high-risk (18%), 44 low-risk (42%), 42 unclear (40%), 1 prohibited (1%). "Thus, the percentage of high-risk
  systems in this sample ranges from 18% to 58%." "Unclear risk classifications slow down investment and innovation."
  The unclear cases were mostly in critical infrastructure, employment, law enforcement and product safety; among the
  causes, what counts as a task in hiring, and which definition of critical infrastructure applies.

This lesson is not legal advice; the course paraphrases the sources. The order of the questions, the ten facts, the
five levels as the outcome of level, and the six duties are the course's simplification: it leaves out the route of
Annex I (products such as toys and medical devices), the exception for open-source systems, importers and
distributors, the deployer duties of Article 50(3) and (4), and the general-purpose models; a high-risk system can
have duties of transparency as well, which duties gives and level does not. TownBot, its facts and the other ten
applications are made up by the course. Everything that comes from the learner's project and goes into a picture or
the report is shown as fixed labels, or passed through html.escape.
"""
import ast
import copy
import html
import re

from everything_ai import check, projects, yours
from everything_ai.check import CodeBox, FunctionBox, Mistake, run_code

LESSON = "law-project-ai-act"
LANGS = ("en", "nl")

# ======== the course's facts, functions and made-up applications ======================================================

# The words that facts may hold, key by key. The prohibited practices of Article 5, as the course writes them:
# (a) manipulation, (b) exploiting age, disability or a hard situation, (c) social scoring, (d) predicting a crime from a
# profile alone, (e) scraping face images, (f) emotions at work or in education, (g) sorting people by their body into
# sensitive groups, (h) real-time remote identification for the police, and from 2 December 2026 (ba) sexual pictures
# of a real person without consent and (bb) material of child sexual abuse.
PURPOSES = ["military", "research", "other"]
ROLES = ["provider", "deployer"]
PRACTICES = ["manipulation", "exploitation", "social scoring", "crime prediction", "face scraping",
             "emotions at work", "sensitive sorting", "remote identification", "sexual deepfakes", "abuse material"]
ANNEX_III = ["biometrics", "critical infrastructure", "education", "employment", "essential services",
             "law enforcement", "migration", "justice"]
KEYS = ("infers", "eu", "purpose", "role", "practice", "area", "narrow", "talks", "makes", "personal")
YES_NO = ("infers", "eu", "narrow", "talks", "makes", "personal")
WORDS = {"purpose": PURPOSES, "role": ROLES, "practice": PRACTICES + ["none"], "area": ANNEX_III + ["none"]}
LEVELS = ["outside", "unacceptable", "high", "limited", "minimal"]
DUTIES = ["stop", "conformity", "oversight", "tell", "mark", "lawful basis"]

# TownBot of the first step of the project, as the course describes it there, and its facts: the town uses a chatbot
# that a company made.
APPLICATION = {
    "name": "TownBot",
    "purpose": "answers questions about waste collection and permits on the website of a town",
    "users": "people who live in the town, from teenagers to people in their eighties",
    "data": "the questions people type, and the postcode that some of them give",
    "decisions": "none on its own: it points people to the right form, and an official decides on a permit",
    "tasks": ["find out on which day the paper bin is emptied", "find the form for a parking permit",
              "report a broken streetlight"],
}
FACTS = {"infers": True, "eu": True, "purpose": "other", "role": "deployer", "practice": "none", "area": "none",
         "narrow": False, "talks": True, "makes": True, "personal": True}


def _app(infers, eu, purpose, role, practice, area, narrow, talks, makes, personal) -> dict:
    return {"infers": infers, "eu": eu, "purpose": purpose, "role": role, "practice": practice, "area": area,
            "narrow": narrow, "talks": talks, "makes": makes, "personal": personal}


# Eleven applications, made up by the course, each with its facts.
SYSTEMS = {
    "TownBot": dict(FACTS),
    "shop chatbot": _app(True, True, "other", "provider", "none", "none", False, True, True, True),
    "cv ranker": _app(True, True, "other", "provider", "none", "employment", False, False, False, True),
    "exam grader": _app(True, True, "other", "deployer", "none", "education", False, False, False, True),
    "mood camera": _app(True, True, "other", "provider", "emotions at work", "none", False, False, False, True),
    "image maker": _app(True, True, "other", "provider", "none", "none", False, False, True, False),
    "form sorter": _app(True, True, "other", "provider", "none", "essential services", True, False, False, True),
    "spell checker": _app(True, True, "other", "provider", "none", "none", False, False, False, False),
    "drone planner": _app(True, True, "military", "provider", "none", "none", False, False, False, False),
    "help desk bot": _app(True, False, "other", "provider", "none", "none", False, True, True, True),
    "tax calculator": _app(False, True, "other", "provider", "none", "none", False, False, False, True),
}


def level(facts):
    if not facts["infers"] or not facts["eu"]:
        return "outside"
    if facts["purpose"] != "other":
        return "outside"
    if facts["practice"] != "none":
        return "unacceptable"
    if facts["area"] != "none" and not facts["narrow"]:
        return "high"
    if facts["talks"] or facts["makes"]:
        return "limited"
    return "minimal"


def duties(facts, rank):
    if rank == "unacceptable":
        return ["stop"]
    found = []
    provider = facts["role"] == "provider"
    if rank == "high" and provider:
        found.append("conformity")
    if rank == "high" and not provider:
        found.append("oversight")
    if rank != "outside" and provider and facts["talks"]:
        found.append("tell")
    if rank != "outside" and provider and facts["makes"]:
        found.append("mark")
    if facts["eu"] and facts["personal"]:
        found.append("lawful basis")
    return found


def facts_problem(facts):
    """None when facts can be read, else (what is wrong, the key or keys to look at)."""
    if not isinstance(facts, dict):
        return "not-a-dictionary", ""
    lacking = [k for k in KEYS if k not in facts]
    if lacking:
        return "key-lacking", lacking
    quoted = [k for k in YES_NO if facts[k] in ("True", "False", "true", "false")]
    if quoted:
        return "quoted", quoted
    not_bool = [k for k in YES_NO if type(facts[k]) is not bool]
    if not_bool:
        return "not-bool", not_bool
    for k, allowed in WORDS.items():
        if facts[k] not in allowed:
            return "unknown-word", [k]
    return None


def numbers() -> dict:
    """The numbers the lesson's texts use."""
    levels = {name: level(f) for name, f in SYSTEMS.items()}
    found = {name: duties(f, levels[name]) for name, f in SYSTEMS.items()}
    return {
        "levels": levels,
        "per_level": {x: list(levels.values()).count(x) for x in LEVELS},
        "duties": found,
        "per_duty": {d: sum(d in f for f in found.values()) for d in DUTIES},
        "none": [n for n, f in found.items() if not f],
        "townbot": (level(FACTS), duties(FACTS, level(FACTS))),
        "as_provider": duties(FACTS | {"role": "provider"}, level(FACTS)),
        "classified": 106, "high": 19, "low": 44, "unclear": 42, "prohibited": 1,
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



IDEA_TEXT = {
    "en": {
        "title": "Five questions, one level",
        "caption": "the AI Act's questions in the order of this lesson",
        "steps": [("Is it an AI system?", ["does it infer from its input how", "to make its output?"],
                   "no", ["outside", "Article 3, point 1"]),
                  ("Is it in scope?", ["used in the EU, and not for military", "purposes or research?"],
                   "no", ["outside", "Article 2"]),
                  ("A prohibited practice?", ["one of the practices", "that Article 5 lists"],
                   "yes", ["unacceptable", "it may not be used"]),
                  ("High-risk?", ["an area of Annex III, and more", "than a narrow task"],
                   "yes", ["high", "rules from Dec 2027"]),
                  ("Duties of transparency?", ["it talks with people, or it", "makes text, images or sound"],
                   "yes", ["limited", "Article 50"])],
        "end": "minimal",
        "end_note": "no new duties; the role and the GDPR come after",
        "alt": "Five questions from top to bottom: is it an AI system, is it in scope, a prohibited practice, "
               "high-risk, duties of transparency. A no on the first two gives outside; a yes on the next three gives "
               "unacceptable, high or limited; past all five, minimal.",
    },
    "nl": {
        "title": "Vijf vragen, één niveau",
        "caption": "de vragen van de AI Act in de volgorde van deze les",
        "steps": [("Is het een AI-systeem?", ["leidt het uit zijn invoer af hoe", "het zijn uitvoer maakt?"],
                   "nee", ["outside", "artikel 3, punt 1"]),
                  ("Valt het onder de wet?", ["gebruikt in de EU, en niet voor", "militaire doelen of onderzoek?"],
                   "nee", ["outside", "artikel 2"]),
                  ("Een verboden praktijk?", ["een van de praktijken", "uit artikel 5"],
                   "ja", ["unacceptable", "niet toegestaan"]),
                  ("Hoog risico?", ["een gebied uit bijlage III, en meer", "dan een beperkte taak"],
                   "ja", ["high", "regels vanaf dec 2027"]),
                  ("Transparantie?", ["het praat met mensen, of het", "maakt tekst, beelden of geluid"],
                   "ja", ["limited", "artikel 50"])],
        "end": "minimal",
        "end_note": "geen nieuwe plichten; daarna je rol en de AVG",
        "alt": "Vijf vragen van boven naar beneden: is het een AI-systeem, valt het onder de wet, een verboden "
               "praktijk, hoog risico, transparantie. Nee bij de eerste twee geeft outside; ja bij de volgende drie "
               "geeft unacceptable, high of limited; voorbij alle vijf: minimal.",
    },
}

_BX, _BW, _BH, _BTOP, _BSTEP = 8.0, 184.0, 48.0, 46.0, 62.0   # the boxes: left, width, height, first top, step


def _down(x: float, y1: float, y2: float, color: str) -> list:
    """An arrow from (x, y1) down to (x, y2)."""
    head = f"{x - 3:.1f},{y2 - 4.5:.1f} {x + 3:.1f},{y2 - 4.5:.1f} {x:.1f},{y2:.1f}"
    return [_line(x, y1, x, y2 - 4.5, color, 1.1), f'<polygon points="{head}" style="fill:{color}"/>']


def _right(x1: float, x2: float, y: float, color: str) -> list:
    """An arrow from (x1, y) to the right, to (x2, y)."""
    head = f"{x2 - 4.5:.1f},{y - 3:.1f} {x2 - 4.5:.1f},{y + 3:.1f} {x2:.1f},{y:.1f}"
    return [_line(x1, y, x2 - 4.5, y, color, 1.1), f'<polygon points="{head}" style="fill:{color}"/>']


def idea_picture(lang: str) -> str:
    """The five questions of the lesson as boxes from top to bottom, each with the level it gives to the right. Ink
    only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    mid = _BX + _BW / 2
    for k, (question, lines, answer, out) in enumerate(w["steps"]):
        top = _BTOP + _BSTEP * k
        parts += [_rect(_BX, top, _BW, _BH, "var(--ea-page)", ink3, rx=4),
                  _t(_BX + 8, top + 16, f"{k + 1}  {question}", 10, 700, ink)]
        parts += [_t(_BX + 8, top + 30 + 11 * j, line, 9, 500, ink2) for j, line in enumerate(lines)]
        y = top + _BH / 2
        parts += _right(_BX + _BW, 222, y, ink2)
        parts += [_t(_BX + _BW + 5, y - 5, answer, 9, 600, ink2),
                  _t(226, y - 3, out[0], 10, 700, ink, font=_MONO), _t(226, y + 9, out[1], 9, 500, ink2)]
        parts += _down(mid, top + _BH, top + _BSTEP, ink2)
    top = _BTOP + _BSTEP * len(w["steps"])
    parts += [_rect(_BX, top, _BW + 130, 38, "var(--ea-inset)", ink, rx=4),
              _t(_BX + 8, top + 16, w["end"], 11, 700, ink, font=_MONO), _t(_BX + 8, top + 30, w["end_note"], 9, 500, ink2)]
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


# ======== the pictures of the learner's own facts and functions ==========================================================

YOURS_TEXT = {
    "en": {
        "facts": {
            "title": "Your application through the questions",
            "intro": "The five questions of the lesson, each with the facts that answer it. The course's `level` "
                     "finds where your facts stop, and that box gets the level; the questions after it fade.",
            "none": "Here come the five questions, once `facts` holds the ten keys, each with a value the lesson "
                    "allows.",
            "right": "Your facts stop at {level}. Below the boxes: your role and whether your application uses "
                     "personal data, which decide your duties in Exercise 3.",
        },
        "level": {
            "title": "Your levels of the eleven applications",
            "intro": "A row for each application in `C.SYSTEMS`, and a column for each level, with a filled cell at "
                     "the level that your `level` gives.",
            "none": "Here comes a row for each application, once `level(facts)` gives back one of the five levels as "
                    "a text.",
            "right": "Right: three of the eleven applications are outside the AI Act, one is unacceptable, two are "
                     "high-risk, three are limited and two are minimal. The form sorter works in an area of Annex "
                     "III, but does only a narrow task.",
            "off": "The dashed frames differ from what the course gives: the first question with an answer that "
                   "stops the application decides its level.",
            "elsewhere": "Right for these eleven applications, but not in the other cases of the check. Does your "
                         "function work for any facts?",
            "narrow": "Your function makes the form sorter high-risk: it works in an area of Annex III, but does "
                      "only a narrow task. Does your condition look at `facts[\"narrow\"]`?",
            "inverted": "Your function makes only the form sorter high-risk, the one application with a narrow task. "
                        "Does `not` come before `facts[\"narrow\"]`?",
            "or": "Your function makes nearly every application high-risk: with `or`, a task that is more than "
                  "narrow is enough, even without an area of Annex III. Which word asks for both?",
        },
        "duties": {
            "title": "Your duties of the eleven applications",
            "intro": "A row for each application in `C.SYSTEMS`, with the level that the course's `level` gives, "
                     "and a column for each duty, with a filled cell where the list of your `duties` holds it.",
            "none": "Here comes a row for each application, once `duties(facts, rank)` gives back a list.",
            "right": "Right: six of the eleven applications need a lawful basis under the GDPR, among them the tax "
                     "calculator, which is not an AI system. Only the shop chatbot must tell people that they talk "
                     "with an AI: TownBot's town is a deployer, and telling is the provider's duty.",
            "off": "The dashed frames differ from what the course gives: the duties of the level, for the role in "
                   "`facts`, and a lawful basis for personal data used in the EU.",
            "elsewhere": "Right for these eleven applications, but not in the other cases of the check. Does your "
                         "function work for any facts and level?",
            "outside": "Your function gives the help desk bot `\"tell\"`, and the help desk bot is outside the AI Act, "
                       "since it is not used in the EU. Does your condition look at `rank`?",
            "deployer": "Your function gives TownBot `\"tell\"`, and the town is a deployer: telling people that they "
                        "talk with an AI is the provider's duty. Does your condition look at `provider`?",
            "inverted": "Your function takes `\"tell\"` away from the shop chatbot and gives it to the help desk bot, "
                        "which is outside the AI Act. Should `rank` be `\"outside\"`, or not?",
        },
        "questions": ["AI system?", "In scope?", "Prohibited practice?", "High-risk?", "Transparency?"],
        "yours": {"facts": "yours: facts", "level": "yours: level", "duties": "yours: duties"},
        "role": "role",
        "personal": "personal data",
        "level_of": "level",
        "passed": "past all five: minimal",
        "alt": {"facts": "Your facts through the five questions: {rows}. They stop at {level}.",
                "level": "Your level for each application: {rows}.",
                "duties": "Your duties for each application: {rows}."},
        "nothing": "nothing",
        "yes": "yes",
        "no": "no",
        "stopped": "stopped",
    },
    "nl": {
        "facts": {
            "title": "Je toepassing langs de vragen",
            "intro": "De vijf vragen van de les, elk met de feiten die het antwoord geven. De `level` van de course "
                     "zoekt waar je feiten stoppen, en dat vak krijgt het niveau; de vragen erna vervagen.",
            "none": "Hier komen de vijf vragen, zodra `facts` de tien keys heeft, elk met een waarde die de les "
                    "toestaat.",
            "right": "Je feiten stoppen bij {level}. Onder de vakken: je rol en of je toepassing persoonsgegevens "
                     "gebruikt. Rol en gegevens bepalen samen je plichten in oefening 3.",
        },
        "level": {
            "title": "Je niveaus van de elf toepassingen",
            "intro": "Een rij voor elke toepassing in `C.SYSTEMS`, en een kolom voor elk niveau, met een gevuld "
                     "vakje bij het niveau dat je `level` geeft.",
            "none": "Hier komt een rij voor elke toepassing, zodra `level(facts)` een van de vijf niveaus als tekst "
                    "teruggeeft.",
            "right": "Goed: drie van de elf toepassingen vallen buiten de AI Act, één is `\"unacceptable\"`, twee "
                     "hebben een hoog risico, drie zijn `\"limited\"` en twee `\"minimal\"`. De `form sorter` werkt "
                     "in een gebied uit bijlage III, maar doet alleen een beperkte taak.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: het niveau hangt af van de eerste vraag "
                   "met een antwoord dat de toepassing stopt.",
            "elsewhere": "Goed voor deze elf toepassingen, maar niet in de andere gevallen van de check. Werkt je "
                         "functie bij alle feiten?",
            "narrow": "Je functie geeft de `form sorter` een hoog risico: de `form sorter` werkt in een gebied uit "
                      "bijlage III, maar doet alleen een beperkte taak. Kijkt je voorwaarde naar `facts[\"narrow\"]`?",
            "inverted": "Je functie geeft alleen de `form sorter` een hoog risico, de enige toepassing met een beperkte "
                        "taak. Staat `not` voor `facts[\"narrow\"]`?",
            "or": "Je functie geeft bijna elke toepassing een hoog risico: met `or` is een taak die meer dan beperkt is "
                  "al genoeg, ook zonder gebied uit bijlage III. Welk woord vraagt om allebei?",
        },
        "duties": {
            "title": "Je plichten van de elf toepassingen",
            "intro": "Een rij voor elke toepassing in `C.SYSTEMS`, met het niveau dat de `level` van de course "
                     "geeft, en een kolom voor elke plicht, met een gevuld vakje waar de lijst van je `duties` de "
                     "plicht bevat.",
            "none": "Hier komt een rij voor elke toepassing, zodra `duties(facts, rank)` een lijst teruggeeft.",
            "right": "Goed: zes van de elf toepassingen hebben een grondslag nodig volgens de AVG, ook de `tax "
                     "calculator`, en dat is geen AI-systeem. Alleen de `shop chatbot` moet de gebruiker vertellen "
                     "dat een AI praat: de gemeente van TownBot is gebruiksverantwoordelijke, en vertellen is de "
                     "plicht van de aanbieder.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: de plichten van het niveau, voor de rol "
                   "in `facts`, en een grondslag als de toepassing persoonsgegevens in de EU gebruikt.",
            "elsewhere": "Goed voor deze elf toepassingen, maar niet in de andere gevallen van de check. Werkt je "
                         "functie bij alle feiten en niveaus?",
            "outside": "Je functie geeft de `help desk bot` `\"tell\"`, en de `help desk bot` valt buiten de AI Act, "
                       "want niemand gebruikt de `help desk bot` in de EU. Kijkt je voorwaarde naar `rank`?",
            "deployer": "Je functie geeft TownBot `\"tell\"`, en de gemeente is gebruiksverantwoordelijke: de "
                        "gebruiker vertellen dat een AI praat, is de plicht van de aanbieder. Kijkt je voorwaarde naar "
                        "`provider`?",
            "inverted": "Je functie neemt `\"tell\"` af van de `shop chatbot` en geeft `\"tell\"` aan de `help desk "
                        "bot`, en de `help desk bot` valt buiten de AI Act. Moet `rank` `\"outside\"` zijn, of juist "
                        "niet?",
        },
        "questions": ["AI-systeem?", "Valt het onder de wet?", "Verboden praktijk?", "Hoog risico?",
                      "Transparantie?"],
        "yours": {"facts": "jij: facts", "level": "jij: level", "duties": "jij: duties"},
        "role": "rol",
        "personal": "persoonsgegevens",
        "level_of": "niveau",
        "passed": "voorbij alle vijf: minimal",
        "alt": {"facts": "Je feiten langs de vijf vragen: {rows}. De feiten stoppen bij {level}.",
                "level": "Je niveau voor elke toepassing: {rows}.",
                "duties": "Je plichten voor elke toepassing: {rows}."},
        "nothing": "niets",
        "yes": "ja",
        "no": "nee",
        "stopped": "gestopt",
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _shown(v):
    """{got} and {want} in a message, as the check writes them."""
    return check._as_value(v)


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(check.same_value(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _frame(x: float, y: float, w: float, h: float) -> str:
    """The dashed frame around something the learner got wrong."""
    return _rect(x, y, w, h, "none", "var(--ea-ink)", "2 1.5", rx=3)


def _cell(cx: float, top_: float, have: bool, should: bool, w: float = 26.0) -> list:
    """A cell of a grid: filled when the learner's answer holds it, framed when that differs from the course."""
    pred, loss, ink, ink2, ink3 = _COLORS
    fill = ("var(--ea-pred-wash)" if have == should else "var(--ea-loss-wash)") if have else "none"
    stroke = (pred if have == should else loss) if have else ink3
    parts = [_rect(cx - w / 2, top_ + 1, w, 12, fill, stroke, rx=2)]
    if have != should:
        parts.append(_frame(cx - w / 2 - 3, top_ - 1, w + 6, 16))
    return parts


def _steps(facts: dict) -> list:
    """The five questions with the facts that answer them, as (facts shown, answer yes or no, stops here)."""
    in_scope = facts["eu"] and facts["purpose"] == "other"
    high = facts["area"] != "none" and not facts["narrow"]
    open_ = facts["talks"] or facts["makes"]
    return [
        (f"infers = {facts['infers']}", facts["infers"], not facts["infers"]),
        (f"eu = {facts['eu']}, purpose = \"{facts['purpose']}\"", in_scope, not in_scope),
        (f"practice = \"{facts['practice']}\"", facts["practice"] != "none", facts["practice"] != "none"),
        (f"area = \"{facts['area']}\", narrow = {facts['narrow']}", high, high),
        (f"talks = {facts['talks']}, makes = {facts['makes']}", open_, open_),
    ]


_FROW, _FY0 = 30.0, 22.0   # facts: the step between the boxes, and the top of the first


def facts_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["facts"]
    run_ = seen.mine
    got = run_.value if run_ is not None else None
    if facts_problem(got) is not None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    rank = level(got)
    parts = [_t(322, 11, words_["yours"]["facts"], 10.5, 700, pred, "end")]
    alt_rows = []
    stopped = False
    y = _FY0
    for question, (shown, answer, stops) in zip(words_["questions"], _steps(got)):
        here = stops and not stopped
        color = ink3 if stopped else ink
        parts += [_rect(8, y, 314, 25, "var(--ea-pred-wash)" if here else "var(--ea-page)", pred if here else ink3,
                        rx=3),
                  _t(14, y + 10, question, 9, 700, color), _t(14, y + 20.5, shown, 8, 500, ink3 if stopped else ink2,
                                                               font=_MONO),
                  _t(205, y + 15, words_["yes"] if answer else words_["no"], 9, 600, ink3 if stopped else ink2,
                     "middle")]
        if here:
            parts.append(_t(316, y + 15, rank, 9.5, 700, pred, "end", font=_MONO))
        alt_rows.append(f"{question} {words_['yes'] if answer else words_['no']}")
        stopped = stopped or stops
        y += _FROW
    if not stopped:
        parts += [_rect(8, y, 314, 18, "var(--ea-pred-wash)", pred, rx=3),
                  _t(14, y + 12, words_["passed"], 9, 700, pred)]
        y += 24
    personal = words_["yes"] if got["personal"] else words_["no"]
    parts += [_t(8, y + 9, f"{words_['role']}: {got['role']}", 9, 600, ink2),
              _t(150, y + 9, f"{words_['personal']}: {personal}", 9, 600, ink2)]
    alt = words_["alt"]["facts"].format(rows="; ".join(alt_rows), level=rank)
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 14, alt, parts) +
                        _note(w["right"].format(level=f"`{rank}`")), alt=w["title"])


_LROW, _LY0 = 16.0, 38.0
_LX = (110.0, 160.0, 210.0, 260.0, 310.0)   # level: the column of each level


def level_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["level"]
    fn = _fn(seen)
    got = {}
    for name, facts in SYSTEMS.items():
        v = _STOPPED if fn is None else _call(lambda f=facts: fn(dict(f)))
        if v not in LEVELS:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[name] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    for k, (x, head) in enumerate(zip(_LX, LEVELS)):
        parts.append(_t(x, 21 + 9 * (k % 2), head, 8, 600, ink2, "middle", font=_MONO))
    y = _LY0
    for name, facts in SYSTEMS.items():
        want, mine = level(facts), got[name]
        off = off or mine != want
        parts += [_line(8, y - 2, 322, y - 2, ink3, 0.5), _t(8, y + 9, name, 8.5, 600, ink)]
        for x, head in zip(_LX, LEVELS):
            parts += _cell(x, y, mine == head, want == head, 22.0)
        alt_rows.append(f"{name}: {mine}")
        y += _LROW
    parts.insert(0, _t(322, 11, words_["yours"]["level"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like_high(rule) -> bool:
            out = []
            for n, f in SYSTEMS.items():
                course = level(f)
                if course in ("outside", "unacceptable"):
                    out.append(got[n] == course)
                elif rule(f):
                    out.append(got[n] == "high")
                else:
                    out.append(got[n] == ("limited" if f["talks"] or f["makes"] else "minimal"))
            return all(out)

        if like_high(lambda f: f["area"] != "none"):
            note = _note(w["narrow"], _LOSS_UI)
        elif like_high(lambda f: f["area"] != "none" and f["narrow"]):
            note = _note(w["inverted"], _LOSS_UI)
        elif like_high(lambda f: f["area"] != "none" or not f["narrow"]):
            note = _note(w["or"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, level):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["level"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


_DROW, _DY0 = 16.0, 38.0
_DX = (140.0, 174.0, 208.0, 242.0, 276.0, 310.0)   # duties: the column of each duty


def duties_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["duties"]
    fn = _fn(seen)
    got = {}
    for name, facts in SYSTEMS.items():
        v = _STOPPED if fn is None else _call(lambda f=facts: fn(dict(f), level(f)))
        if not isinstance(v, list):
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[name] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    for k, (x, head) in enumerate(zip(_DX, DUTIES)):
        last = k == len(DUTIES) - 1   # the last head ends at the right edge, so that it stays inside the picture
        parts.append(_t(322 if last else x, 21 + 9 * (k % 2), head, 8, 600, ink2, "end" if last else "middle",
                        font=_MONO))
    y = _DY0
    for name, facts in SYSTEMS.items():
        rank = level(facts)
        want, mine = duties(facts, rank), got[name]
        off = off or not check.same_value(mine, want)
        parts += [_line(8, y - 2, 322, y - 2, ink3, 0.5), _t(8, y + 9, name, 8.5, 600, ink),
                  _t(126, y + 9, rank, 8, 500, ink3, "end", font=_MONO)]
        for x, head in zip(_DX, DUTIES):
            parts += _cell(x, y, head in mine, head in want, 20.0)
        alt_rows.append(f"{name}: {', '.join(str(d) for d in mine) or words_['nothing']}")
        y += _DROW
    parts.insert(0, _t(322, 11, words_["yours"]["duties"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(fill) -> bool:
            out = []
            for n, f in SYSTEMS.items():
                rank = level(f)
                want = duties(f, rank)
                tells = fill(f, rank, f["role"] == "provider") and rank != "unacceptable"
                expect = [d for d in want if d != "tell"]
                if tells:
                    expect.insert(len([d for d in expect if d in ("conformity", "oversight")]), "tell")
                out.append(check.same_value(got[n], expect))
            return all(out)

        if like(lambda f, r, p: p and f["talks"]):
            note = _note(w["outside"], _LOSS_UI)
        elif like(lambda f, r, p: r != "outside" and f["talks"]):
            note = _note(w["deployer"], _LOSS_UI)
        elif like(lambda f, r, p: r == "outside" and p and f["talks"]):
            note = _note(w["inverted"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, duties):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["duties"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


# ======== the report of the learner's project ==========================================================================

DEMO_TEXT = {
    "en": {
        "intro": "Your application under the AI Act and the GDPR, on 2 December 2026. The answers come from your "
                 "`facts`, the level from your `level` and the duties from your `duties`; the reasons are the "
                 "course's. This is not legal advice.",
        "course": "Your project does not have these parts yet, so the report uses the course's: {names}.",
        "broken": "Python cannot use `{name}` in `{file}`. Look at the file, or delete it and check its exercise "
                  "again.",
        "bad_facts": "The `facts` in `{file}` cannot be read: look at {keys}. Delete the file and check Exercise 1 "
                     "again.",
        "head": ["Question", "Your answer", "Why"],
        "q": ["AI system?", "In scope?", "Your role", "Prohibited practice?", "High-risk?", "Transparency?",
              "Personal data?"],
        "yes": "yes",
        "no": "no",
        "infers": {True: "it infers from its input how to make its output (Article 3, point 1)",
                   False: "it follows only rules that people wrote, so the AI Act does not apply"},
        "scope": {"in": "it is used in the EU, for neither military purposes nor research (Article 2)",
                  "eu": "it is not used in the EU, and its output is not used there either",
                  "military": "a system only for military purposes is outside the AI Act (Article 2)",
                  "research": "a system only for scientific research is outside the AI Act (Article 2)"},
        "role": {"provider": "you make it, and offer it under your own name",
                 "deployer": "you use it under your own authority, at work"},
        "practice": {"none": "none of the practices of Article 5",
                     "some": "Article 5 forbids it in the EU"},
        "high": {"yes": "an area of Annex III, and more than a narrow task (Article 6)",
                 "narrow": "an area of Annex III, but only a narrow task (Article 6(3))",
                 "none": "its use is in no area of Annex III"},
        "open": {True: "it talks with people or makes content (Article 50)",
                 False: "it neither talks with people nor makes content"},
        "personal": {True: "the GDPR asks which of its six lawful bases you use",
                     False: "it uses no personal data"},
        "level": "Level, by your `level`: {level}.",
        "duties": "Duties, by your `duties`, and what each means for the design:",
        "design": {
            "stop": "It may not be offered or used in the EU. Change what it does, or drop it.",
            "conformity": "Before it goes on the market: a conformity assessment, an EU declaration of conformity "
                          "and the CE marking. The rules apply from 2 December 2027.",
            "oversight": "Use it as its instructions say, let people with the right training watch over it, and keep "
                         "its logs for at least six months. The rules apply from 2 December 2027.",
            "tell": "Say at the start of each conversation that people are talking with an AI.",
            "mark": "Give every text, image or sound it makes a mark that a machine can read.",
            "lawful basis": "Pick one of the six lawful bases, use the data only for the purpose you named, and let "
                            "people have their data erased.",
        },
        "unknown": "The course does not know this duty: {duty}.",
        "no_duties": "No duties under the AI Act for your role, and no personal data under the GDPR.",
        "stopped": "Your `{name}` stopped with an error on your facts. Run its check again: what does it say?",
        "odd": "Your `level` gives `{got}`, and the report needs one of the five levels.",
        "odd_duties": "Your `duties` gives `{got}`, and the report needs a list.",
        "townbot": "answers questions about waste collection and permits on the website of a town",
    },
    "nl": {
        "intro": "Je toepassing onder de AI Act en de AVG, op 2 december 2026. De antwoorden komen uit je `facts`, "
                 "het niveau uit je `level` en de plichten uit je `duties`; de redenen komen van de course. Dit is "
                 "geen juridisch advies.",
        "course": "Je project heeft deze delen nog niet, dus gebruikt het rapport de versie van de course: "
                  "{names}.",
        "broken": "Python kan `{name}` in `{file}` niet gebruiken. Kijk naar het bestand, of verwijder het en "
                  "check de oefening opnieuw.",
        "bad_facts": "De `facts` in `{file}` zijn niet te lezen: kijk naar {keys}. Verwijder het bestand en check "
                     "oefening 1 opnieuw.",
        "head": ["Vraag", "Jouw antwoord", "Waarom"],
        "q": ["AI-systeem?", "Valt het onder de wet?", "Je rol", "Verboden praktijk?", "Hoog risico?",
              "Transparantie?", "Persoonsgegevens?"],
        "yes": "ja",
        "no": "nee",
        "infers": {True: "het leidt uit zijn invoer af hoe het zijn uitvoer maakt (artikel 3, punt 1)",
                   False: "het volgt alleen regels van mensen, dus geldt de AI Act niet"},
        "scope": {"in": "het wordt in de EU gebruikt, niet voor militaire doelen of onderzoek (artikel 2)",
                  "eu": "niemand gebruikt het in de EU, ook de uitvoer niet",
                  "military": "een systeem alleen voor militaire doelen valt buiten de AI Act (artikel 2)",
                  "research": "een systeem alleen voor wetenschappelijk onderzoek valt buiten de AI Act (artikel 2)"},
        "role": {"provider": "je maakt het, en biedt het aan onder je eigen naam",
                 "deployer": "je gebruikt het onder je eigen verantwoordelijkheid, op je werk"},
        "practice": {"none": "geen van de praktijken uit artikel 5",
                     "some": "artikel 5 verbiedt deze praktijk in de EU"},
        "high": {"yes": "een gebied uit bijlage III, en meer dan een beperkte taak (artikel 6)",
                 "narrow": "een gebied uit bijlage III, met alleen een beperkte taak (artikel 6, lid 3)",
                 "none": "het gebruik valt in geen enkel gebied uit bijlage III"},
        "open": {True: "het praat met mensen of maakt content (artikel 50)",
                 False: "het praat niet met mensen en maakt geen content"},
        "personal": {True: "de AVG vraagt welke van de zes grondslagen je gebruikt",
                     False: "het gebruikt geen persoonsgegevens"},
        "level": "Niveau, volgens je `level`: {level}.",
        "duties": "Plichten, volgens je `duties`, en wat elke plicht betekent voor het ontwerp:",
        "design": {
            "stop": "Het mag in de EU niet aangeboden of gebruikt worden. Verander wat het doet, of stop ermee.",
            "conformity": "Voordat het op de markt komt: een conformiteitsbeoordeling, een EU-conformiteitsverklaring "
                          "en de CE-markering. De regels gelden vanaf 2 december 2027.",
            "oversight": "Gebruik het volgens de gebruiksaanwijzing, laat mensen met de juiste opleiding toezicht "
                         "houden, en bewaar de logs minstens zes maanden. De regels gelden vanaf 2 december 2027.",
            "tell": "Zeg aan het begin van elk gesprek dat mensen met een AI praten.",
            "mark": "Geef elke tekst, elk beeld en elk geluid van het systeem een markering die een machine kan "
                    "lezen.",
            "lawful basis": "Kies een van de zes grondslagen, gebruik de gegevens alleen voor het doel dat je noemde, "
                            "en laat iemand de eigen gegevens wissen.",
        },
        "unknown": "Deze plicht kent de course niet: {duty}.",
        "no_duties": "Geen plichten volgens de AI Act voor je rol, en geen persoonsgegevens onder de AVG.",
        "stopped": "Je `{name}` stopte met een fout bij je feiten. Check de oefening opnieuw: wat zegt de check?",
        "odd": "Je `level` geeft `{got}`, en het rapport heeft een van de vijf niveaus nodig.",
        "odd_duties": "Je `duties` geeft `{got}`, en het rapport heeft een lijst nodig.",
        "townbot": "beantwoordt vragen over afvalinzameling en vergunningen op de website van een gemeente",
    },
}

_PARTS = (("application", "application"), ("facts", "facts"), ("level", "level"), ("duties", "duties"))


def project_parts():
    """The application of society/application.py, the facts of society/facts.py, and level and duties of
    society/level.py and society/duties.py when they are there, else the course's TownBot and functions: a dict with
    which of them are yours; or (what is wrong, file, name, keys) for a file of yours that Python cannot use."""
    out = {"application": APPLICATION, "facts": FACTS, "level": level, "duties": duties, "yours": []}
    for module, name in _PARTS:
        if not (projects.folder() / "society" / f"{module}.py").exists():
            continue
        got = run_code(f"from society.{module} import {name}")
        value = got.names.get(name)
        file_ = f"work/projects/society/{module}.py"
        if got.error is not None or not (isinstance(value, dict) if name in ("application", "facts") else
                                         callable(value)):
            return ("broken", file_, name, "")
        if name == "facts" and facts_problem(value) is not None:
            return ("bad_facts", file_, name, ", ".join(f"`{k}`" for k in facts_problem(value)[1]))
        out[name] = value
        out["yours"].append(name)
    return out


def _cell_html(text_: str, style: str = "") -> str:
    return f'<td style="padding:0.2rem 0.6rem 0.2rem 0;text-align:left;vertical-align:top;{style}">{text_}</td>'


def _answers(facts: dict, w: dict) -> list:
    """The seven rows of the report: (question, the learner's answer, the course's reason)."""
    yes, no = w["yes"], w["no"]
    if not facts["eu"]:
        scope = w["scope"]["eu"]
    elif facts["purpose"] != "other":
        scope = w["scope"][facts["purpose"]]
    else:
        scope = w["scope"]["in"]
    in_scope = facts["eu"] and facts["purpose"] == "other"
    if facts["area"] == "none":
        high, high_text = False, w["high"]["none"]
    elif facts["narrow"]:
        high, high_text = False, w["high"]["narrow"]
    else:
        high, high_text = True, w["high"]["yes"]
    open_ = facts["talks"] or facts["makes"]
    practice = facts["practice"]
    return [
        (w["q"][0], yes if facts["infers"] else no, w["infers"][facts["infers"]]),
        (w["q"][1], yes if in_scope else no, scope),
        (w["q"][2], facts["role"], w["role"][facts["role"]]),
        (w["q"][3], practice if practice != "none" else no, w["practice"]["none" if practice == "none" else "some"]),
        (w["q"][4], (yes if high else no) + ("" if facts["area"] == "none" else f" ({facts['area']})"), high_text),
        (w["q"][5], yes if open_ else no, w["open"][open_]),
        (w["q"][6], yes if facts["personal"] else no, w["personal"][facts["personal"]]),
    ]


def report(lang: str) -> str:
    """The report of the learner's application: the seven questions with the answers of their facts and the course's
    reasons, the level of their level, and the duties of their duties, each with what it means for the design."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    parts = project_parts()
    if isinstance(parts, tuple):
        what, file_, name, keys = parts
        return _note(w[what].format(file=file_, name=name, keys=keys), _LOSS_UI)
    course = [n for _, n in _PARTS if n not in parts["yours"]]
    app = parts["application"]
    facts = parts["facts"]
    name = app.get("name") if isinstance(app.get("name"), str) and app.get("name").strip() else "TownBot"
    if "application" not in parts["yours"]:
        purpose = w["townbot"]   # TownBot of the course, in the lesson's language
    else:
        purpose = app.get("purpose") if isinstance(app.get("purpose"), str) else ""
    out = [_note(w["intro"])]
    if course:
        out.append(_note(w["course"].format(names=" / ".join(f"`{n}`" for n in course))))
    head = (f'<div style="font-family:var(--ea-font-ui);margin:0.4rem 0 0.2rem;color:var(--ea-ink)">'
            f'<span style="font-weight:700;font-size:1.05rem">{html.escape(name.strip())}</span>'
            f'<span style="color:var(--ea-ink-2);font-size:0.88rem">{" — " + html.escape(purpose.strip()) if purpose.strip() else ""}'
            f'</span></div>')
    out.append(head)
    th = "".join(f'<th style="padding:0.2rem 0.6rem 0.2rem 0;text-align:left;color:var(--ea-ink-2);font-weight:600">'
                 f'{html.escape(h)}</th>' for h in w["head"])
    rows = "".join(f"<tr>{_cell_html(html.escape(q))}"
                   f"{_cell_html(html.escape(a), 'color:var(--ea-pred-text);font-weight:700')}"
                   f"{_cell_html(html.escape(r), 'color:var(--ea-ink-2)')}</tr>" for q, a, r in _answers(facts, w))
    out.append(f'<table style="border-collapse:collapse;font-family:var(--ea-font-ui);font-size:0.86rem;'
               f'color:var(--ea-ink);margin:0.2rem 0 0.5rem"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>')
    rank = _call(lambda: parts["level"](copy.deepcopy(facts)))
    if rank is _STOPPED:
        out.append(_note(w["stopped"].format(name="level"), _LOSS_UI))
        return "".join(out)
    if rank not in LEVELS:
        out.append(_note(w["odd"].format(got=_short(repr(rank))), _LOSS_UI))
        return "".join(out)
    out.append(_note(w["level"].format(level=f"`{rank}`")))
    found = _call(lambda: parts["duties"](copy.deepcopy(facts), rank))
    if found is _STOPPED:
        out.append(_note(w["stopped"].format(name="duties"), _LOSS_UI))
        return "".join(out)
    if not isinstance(found, list):
        out.append(_note(w["odd_duties"].format(got=_short(repr(found))), _LOSS_UI))
        return "".join(out)
    if not found:
        out.append(_note(w["no_duties"]))
        return "".join(out)
    out.append(_note(w["duties"]))
    items = []
    for duty in found:
        if isinstance(duty, str) and duty in w["design"]:
            items.append(f'<li style="margin:0.15rem 0"><code>{html.escape(duty)}</code>: '
                         f'{html.escape(w["design"][duty])}</li>')
        else:
            items.append(f'<li style="margin:0.15rem 0;color:var(--ea-loss-text)">'
                         f'{html.escape(w["unknown"].format(duty=_short(repr(duty))))}</li>')
    out.append(f'<ul style="font-family:var(--ea-font-ui);font-size:0.88rem;color:var(--ea-ink);margin:0.2rem 0 0.5rem;'
               f'padding-left:1.2rem;max-width:var(--ea-measure)">{"".join(items)}</ul>')
    return "".join(out)


def _short(text_: str, n: int = 60) -> str:
    return text_ if len(text_) <= n else text_[:n - 1].rstrip() + "…"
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
    """A value of the lesson's, written in the check's messages by its name, such as C.SYSTEMS["TownBot"]; the
    learner's function gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_SYSTEM = {name: Named(facts, f'C.SYSTEMS["{name}"]') for name, facts in SYSTEMS.items()}


def _as_code(value) -> Named:
    """A value of the check's own, written in its messages as Python would write it."""
    return Named(value, repr(value).replace("'", '"'))


# exercise 1: facts, the answers of the learner's own application to the questions of the AI Act
_FACTS_START = ("facts = {\n" + "".join(f'    "{k}": ...,\n' for k in KEYS) + "}\nfacts\n")


def _facts(**changed) -> str:
    """The course's solution, TownBot's facts, with some lines changed: a key gives the new value, as code; None
    leaves the line out."""
    lines = {k: (repr(v) if type(v) is bool else f'"{v}"') for k, v in FACTS.items()}
    lines.update(changed)
    body = "".join(f'    "{k}": {v},\n' for k, v in lines.items() if v is not None)
    return "facts = {\n" + body + "}\nfacts\n"


_FACTS = _facts()


def _problem_is(kind: str):
    return lambda got, text_: facts_problem(got) is not None and facts_problem(got)[0] == kind


def _keys_of(got, text_) -> dict:
    return {"keys": ", ".join(f"`{k}`" for k in facts_problem(got)[1])}


def _word_of(got, text_) -> dict:
    key = facts_problem(got)[1][0]
    return {"key": key, "allowed": ", ".join(f'`"{w}"`' for w in WORDS[key])}


_FACTS_DOTS = Mistake("dots-left", matches=_dots_left,
                      en="There is still a `...` in your dictionary. Replace each `...` with `True`, `False` or a word "
                         "between quotes, as the table above the box says.",
                      nl="Er staat nog een `...` in je dictionary. Vervang elke `...` door `True`, `False` of een "
                         "woord tussen aanhalingstekens, zoals de tabel boven het vak zegt.")


# exercise 2: level, where the facts of an application stop in the questions of the lesson
def _lv(fill: str) -> str:
    return ('def level(facts):\n    if not facts["infers"] or not facts["eu"]:\n        return "outside"\n'
            '    if facts["purpose"] != "other":\n        return "outside"\n    if facts["practice"] != "none":\n'
            f'        return "unacceptable"\n    if {fill}:\n        return "high"\n'
            '    if facts["talks"] or facts["makes"]:\n        return "limited"\n    return "minimal"\n')


_LV_START = _lv("...")
_LV = _lv('facts["area"] != "none" and not facts["narrow"]')
_LV_AREA = _lv('facts["area"] != "none"')
_LV_INVERTED = _lv('facts["area"] != "none" and facts["narrow"]')
_LV_OR = _lv('facts["area"] != "none" or not facts["narrow"]')
_LV_NONE = _lv('facts["area"] == "none" and not facts["narrow"]')


# exercise 3: duties, the duties that a level and a role bring
def _dt(fill: str) -> str:
    return ('def duties(facts, rank):\n    if rank == "unacceptable":\n        return ["stop"]\n    found = []\n'
            '    provider = facts["role"] == "provider"\n    if rank == "high" and provider:\n'
            '        found.append("conformity")\n    if rank == "high" and not provider:\n'
            f'        found.append("oversight")\n    if {fill}:\n        found.append("tell")\n'
            '    if rank != "outside" and provider and facts["makes"]:\n        found.append("mark")\n'
            '    if facts["eu"] and facts["personal"]:\n        found.append("lawful basis")\n    return found\n')


_DT_START = _dt("...")
_DT = _dt('rank != "outside" and provider and facts["talks"]')
_DT_ANY_RANK = _dt('provider and facts["talks"]')
_DT_DEPLOYER = _dt('rank != "outside" and facts["talks"]')
_DT_INVERTED = _dt('rank == "outside" and provider and facts["talks"]')

# In the visible cases of level, no application has a narrow task in an area of Annex III, so that leaving out narrow
# gives the same; the hidden cases have the form sorter. In the visible cases of duties, both applications are inside
# the AI Act, so that leaving out the rank gives the same; the hidden cases have the help desk bot, outside.


def _unknown(e: BaseException) -> bool:
    """A NameError from a name that the function does not have, such as narrow without facts[...]."""
    return isinstance(e, NameError)


def _key_error(e: BaseException) -> bool:
    """A KeyError from a key that facts does not have."""
    return isinstance(e, KeyError)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _kept(name: str) -> dict:
    return {"en": f"Your `{name}` is right. You changed `{{saved}}` yourself, so the check leaves that file as it is. "
                  "To save this version, delete the file and check again.",
            "nl": f"Je `{name}` klopt. Je hebt `{{saved}}` zelf veranderd, en de check laat dat bestand zoals het "
                  "is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."}


_BAD_KEY = Mistake("key", error=_key_error,
                   en="With `{call}`, your function stops with a `KeyError`: it asks `facts` for a key that `facts` "
                      "does not have. Is each key spelled as in the table of Exercise 1?",
                   nl="Met `{call}` stopt je functie met een `KeyError`: je functie vraagt `facts` om een key die "
                      "`facts` niet heeft. Staat elke key gespeld zoals in de tabel van oefening 1?")

EXERCISES = {
    "facts": CodeBox(
        name="facts",
        start=_FACTS_START,
        solution=_FACTS,
        compare=lambda got, want: facts_problem(got) is None,
        save_as=("society", "facts"),
        first=[_FACTS_DOTS],
        picture=facts_picture,
        mistakes=[
            Mistake("no-comma", syntax=r'(True|False|")[ \t]*\n[ \t]*"\w+"[ \t]*:',
                    en="Python cannot read your dictionary: a comma is missing after the pair on the line before "
                       "`{line}`. Does every pair end with a comma?",
                    nl="Python kan je dictionary niet lezen: er ontbreekt een komma na het paar op de regel boven "
                       "`{line}`. Eindigt elk paar met een komma?"),
            Mistake("not-a-dictionary", matches=_problem_is("not-a-dictionary"),
                    en="Your last line does not give a dictionary. Did you keep the curly brackets of `facts`, with "
                       "`facts` on the last line?",
                    nl="Je laatste regel geeft geen dictionary. Heb je de accolades van `facts` gehouden, met `facts` "
                       "op de laatste regel?"),
            Mistake("key-lacking", matches=_problem_is("key-lacking"), detail=_keys_of,
                    en="Your dictionary has no value yet for {keys}. Is each key spelled as in the start of the box, "
                       "between quotes, with a colon after it?",
                    nl="Je dictionary heeft nog geen waarde voor {keys}. Staat elke key gespeld zoals aan het begin "
                       "van het vak, tussen aanhalingstekens, met een dubbele punt erachter?"),
            Mistake("quoted", matches=_problem_is("quoted"), detail=_keys_of,
                    en="For {keys}, your dictionary holds the text `\"True\"` or `\"False\"`, between quotes. A yes "
                       "or no is `True` or `False` without quotes: can you take the quotes away?",
                    nl="Bij {keys} staat in je dictionary de tekst `\"True\"` of `\"False\"`, tussen "
                       "aanhalingstekens. Ja of nee is `True` of `False` zonder aanhalingstekens: kun je de "
                       "aanhalingstekens weghalen?"),
            Mistake("not-bool", matches=_problem_is("not-bool"), detail=_keys_of,
                    en="{keys} should be `True` or `False`, a yes or a no. Which of the two fits your application?",
                    nl="{keys} moet `True` of `False` zijn, een ja of een nee. Welke van de twee past bij je "
                       "toepassing?"),
            Mistake("unknown-word", matches=_problem_is("unknown-word"), detail=_word_of,
                    en="The lesson does not know the value of `{key}` in your dictionary. Which of {allowed} fits "
                       "your application, spelled the same way, between quotes?",
                    nl="De les kent de waarde van `{key}` in je dictionary niet. Welke van {allowed} past bij je "
                       "toepassing, precies zo gespeld, tussen aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace each `...` with `True`, `False` or a word between quotes, as the table above the "
                            "box says, for your own application.",
                      "nl": "Vervang elke `...` door `True`, `False` of een woord tussen aanhalingstekens, zoals de "
                            "tabel boven het vak zegt, voor je eigen toepassing."},
            "no_value": {"en": "The last line of the box shows nothing. Put `facts` on the last line, so the check "
                               "can see it.",
                         "nl": "De laatste regel van het vak laat niets zien. Zet `facts` op de laatste regel, zodat "
                               "de check het resultaat kan zien."},
            "wrong": {"en": "Your last line gives `{got}`, and it should be a dictionary with the ten keys of the "
                            "table, each with a value the table allows.",
                      "nl": "Je laatste regel geeft `{got}`, en dat moet een dictionary zijn met de tien keys van de "
                            "tabel, elk met een waarde die de tabel toestaat."},
            "correct": {"en": "Your facts can be read, and they are now in your project, as `{saved}`. The check "
                              "reads only whether each value is one the table allows: the answers are yours. In the "
                              "picture: where do your facts stop?",
                        "nl": "Je feiten zijn te lezen, en staan nu in je project, als `{saved}`. De check kijkt "
                              "alleen of de tabel elke waarde toestaat: de antwoorden kies je zelf. In "
                              "de afbeelding: waar stoppen je feiten?"},
            "kept": {"en": "Your facts are right. You changed `{saved}` yourself, so the check leaves that file as it "
                           "is. To save this version, delete the file and check again.",
                     "nl": "Je feiten kloppen. Je hebt `{saved}` zelf veranderd, en de check laat dat bestand zoals "
                           "het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."},
        },
    ),
    "level": FunctionBox(
        name="level",
        function="level",
        start=_LV_START,
        solution=_LV,
        visible=[(_SYSTEM["TownBot"],), (_SYSTEM["cv ranker"],)],
        hidden=[(_SYSTEM["form sorter"],), (_SYSTEM["shop chatbot"],), (_SYSTEM["exam grader"],),
                (_SYSTEM["mood camera"],), (_SYSTEM["image maker"],), (_SYSTEM["spell checker"],),
                (_SYSTEM["drone planner"],), (_SYSTEM["help desk bot"],), (_SYSTEM["tax calculator"],),
                (_as_code(_app(True, True, "other", "deployer", "none", "migration", True, True, False, True)),),
                (_as_code(_app(True, True, "research", "provider", "none", "justice", False, False, False, False)),)],
        show=_shown,
        first=[_DOTS],
        picture=level_picture,
        save_as=("society", "level"),
        mistakes=[
            Mistake("bare", error=_unknown,
                    en="With `{call}`, your function stops with a `NameError`: it uses a name that it does not have, "
                       "such as `narrow` without `facts[...]` around it. How do you get a value out of `facts`?",
                    nl="Met `{call}` stopt je functie met een `NameError`: je functie gebruikt een naam die je "
                       "functie niet heeft, zoals `narrow` zonder `facts[...]` eromheen. Hoe haal je een waarde uit "
                       "`facts`?"),
            _BAD_KEY,
            Mistake("narrow", wrong=_LV_AREA, state="almost",
                    en="Almost: right when an application in an area of Annex III does more than a narrow task. But "
                       "`{call}` gives `{got}`, and it should give `{want}`: this application does only a narrow "
                       "task. Which key of `facts` says so?",
                    nl="Bijna: goed als een toepassing in een gebied uit bijlage III meer doet dan een beperkte taak. "
                       "Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: deze toepassing doet alleen een "
                       "beperkte taak. Welke key van `facts` zegt dat?"),
            Mistake("inverted", wrong=_LV_INVERTED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your condition, only an application "
                       "with a narrow task is high-risk, and it is the other way round. Which word turns `True` into "
                       "`False`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je voorwaarde heeft alleen een "
                       "toepassing met een beperkte taak een hoog risico, en het is andersom. Welk woord maakt van "
                       "`True` `False`?"),
            Mistake("or", wrong=_LV_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, a task that is more than "
                       "narrow is enough, even without an area of Annex III. Which word asks for both?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` is een taak die meer dan beperkt is "
                       "al genoeg, ook zonder gebied uit bijlage III. Welk woord vraagt om allebei?"),
            Mistake("none", wrong=_LV_NONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your condition, an application is "
                       "high-risk when its area is `\"none\"`. Which comparison asks whether the area is not "
                       "`\"none\"`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je voorwaarde heeft een toepassing "
                       "een hoog risico als het gebied `\"none\"` is. Welke vergelijking vraagt of het gebied niet "
                       "`\"none\"` is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the area in `facts` is not "
                            "`\"none\"`, and the task is not narrow.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als het gebied in `facts` niet "
                            "`\"none\"` is, en de taak niet beperkt is."},
            "arguments": _args_text("facts", {"en": "the facts of one application",
                                              "nl": "de feiten van één toepassing"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when the "
                            "area is not `\"none\"`, and the task is not narrow?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als het gebied "
                            "niet `\"none\"` is, en de taak niet beperkt is?"},
            "almost": {"en": "Right for TownBot and the cv ranker. But `{call}` gives `{got}`, and it should give "
                             "`{want}`. Can an application in an area of Annex III escape the high level?",
                       "nl": "Goed voor TownBot en de `cv ranker`. Maar `{call}` geeft `{got}`, en het moet `{want}` "
                             "zijn. Kan een toepassing in een gebied uit bijlage III aan het hoge niveau ontsnappen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. Your `level` is now in your project, as `{saved}`. In the "
                              "picture: which level holds the most applications?",
                        "nl": "Goed in alle {n} gevallen. Je `level` staat nu in je project, als `{saved}`. In de "
                              "afbeelding: welk niveau heeft de meeste toepassingen?"},
            "kept": _kept("level"),
        },
    ),
    "duties": FunctionBox(
        name="duties",
        function="duties",
        start=_DT_START,
        solution=_DT,
        visible=[(_SYSTEM["shop chatbot"], "limited"), (_SYSTEM["TownBot"], "limited")],
        hidden=[(_SYSTEM["help desk bot"], "outside"), (_SYSTEM["cv ranker"], "high"),
                (_SYSTEM["exam grader"], "high"), (_SYSTEM["mood camera"], "unacceptable"),
                (_SYSTEM["image maker"], "limited"), (_SYSTEM["form sorter"], "minimal"),
                (_SYSTEM["spell checker"], "minimal"), (_SYSTEM["drone planner"], "outside"),
                (_SYSTEM["tax calculator"], "outside"), (_SYSTEM["shop chatbot"], "outside"),
                (_as_code(_app(True, True, "other", "deployer", "none", "employment", False, True, True, True)), "high"),
                (_as_code(_app(True, True, "other", "provider", "none", "education", False, True, False, False)), "high")],
        show=_shown,
        first=[_DOTS],
        picture=duties_picture,
        save_as=("society", "duties"),
        mistakes=[
            Mistake("bare", error=_unknown,
                    en="With `{call}`, your function stops with a `NameError`: it uses a name that it does not have, "
                       "such as `talks` without `facts[...]` around it. How do you get a value out of `facts`?",
                    nl="Met `{call}` stopt je functie met een `NameError`: je functie gebruikt een naam die je "
                       "functie niet heeft, zoals `talks` zonder `facts[...]` eromheen. Hoe haal je een waarde uit "
                       "`facts`?"),
            _BAD_KEY,
            Mistake("outside", wrong=_DT_ANY_RANK, state="almost",
                    en="Almost: right for an application inside the AI Act. But `{call}` gives `{got}`, and it should "
                       "give `{want}`: with this `rank`, the AI Act does not apply, and asks nothing. What should "
                       "your condition say about `rank`?",
                    nl="Bijna: goed bij een toepassing binnen de AI Act. Maar `{call}` geeft `{got}`, en het moet "
                       "`{want}` zijn: bij deze `rank` geldt de AI Act niet, en vraagt de wet niets. Wat moet je "
                       "voorwaarde over `rank` zeggen?"),
            Mistake("deployer", wrong=_DT_DEPLOYER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your condition, a deployer must tell "
                       "people as well, and Article 50(1) gives that duty to the provider. Which name says whether "
                       "the role is provider?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je voorwaarde moet ook een "
                       "gebruiksverantwoordelijke het vertellen, en artikel 50, lid 1, geeft deze plicht aan de "
                       "aanbieder. Welke naam zegt of de rol aanbieder is?"),
            Mistake("inverted", wrong=_DT_INVERTED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your condition, only an application "
                       "outside the AI Act must tell people, and it is the other way round. Which comparison asks "
                       "whether `rank` is not `\"outside\"`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je voorwaarde moet alleen een "
                       "toepassing buiten de AI Act het vertellen, en het is andersom. Welke vergelijking vraagt of "
                       "`rank` niet `\"outside\"` is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `rank` is not `\"outside\"`, the "
                            "role is provider, and the application talks with people.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `rank` niet `\"outside\"` is, de "
                            "rol aanbieder is, en de toepassing met mensen praat."},
            "arguments": _args_text("facts, rank", {"en": "the facts of one application and its level",
                                                    "nl": "de feiten van één toepassing en het niveau"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when "
                            "`rank` is not `\"outside\"`, the role is provider, and the application talks with "
                            "people?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als `rank` "
                            "niet `\"outside\"` is, de rol aanbieder is, en de toepassing met mensen praat?"},
            "almost": {"en": "Right for the shop chatbot and TownBot. But `{call}` gives `{got}`, and it should give "
                             "`{want}`. Does the AI Act ask anything when `rank` is `\"outside\"`?",
                       "nl": "Goed voor de `shop chatbot` en TownBot. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Vraagt de AI Act iets als `rank` `\"outside\"` is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. Your `duties` is now in your project, as `{saved}`. In the "
                              "picture: which duty comes back most often, and from which law?",
                        "nl": "Goed in alle {n} gevallen. Je `duties` staat nu in je project, als `{saved}`. In de "
                              "afbeelding: welke plicht komt het vaakst terug, en uit welke wet?"},
            "kept": _kept("duties"),
        },
    ),
}

# The lesson is done when these are correct. "tell" is the choice question at the end.
REQUIRED = ["facts", "level", "duties", "tell"]

_OWN = ('facts = {\n    "infers": True,\n    "eu": True,\n    "purpose": "other",\n    "role": "provider",\n'
        '    "practice": "none",\n    "area": "none",\n    "narrow": False,\n    "talks": False,\n    "makes": True,\n'
        '    "personal": False,\n}\nfacts\n')

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("facts", _FACTS_START, "empty", None),
    ("facts", "", "empty", None),
    ("facts", _FACTS, "correct", None),
    ("facts", _OWN, "correct", None),
    ("facts", _facts(area='"employment"', role='"provider"'), "correct", None),
    ("facts", _facts(narrow="..."), "wrong", "dots-left"),
    ("facts", _facts().replace('"role": "deployer",', '"role": "deployer"'), "error", "no-comma"),
    ("facts", _facts().replace('"eu": True,', '"eu": True'), "error", "no-comma"),
    ("facts", _facts().replace('"purpose": "other",', '"purpose": "other,'), "error", None),
    ("facts", _facts().replace("}\nfacts\n", '}\nfacts["eu"]\n'), "wrong", "not-a-dictionary"),
    ("facts", _facts().replace("}\nfacts\n", "}\nprint(facts)\n"), "wrong", "print-last"),
    ("facts", _facts().replace("}\nfacts\n", "}\n"), "wrong", "no-value"),
    ("facts", _facts(narrow=None), "wrong", "key-lacking"),
    ("facts", _facts(infers=None).replace('"eu":', '"infer": True,\n    "eu":'), "wrong", "key-lacking"),
    ("facts", _facts(eu='"True"'), "wrong", "quoted"),
    ("facts", _facts(eu='"yes"'), "wrong", "not-bool"),
    ("facts", _facts(talks="1"), "wrong", "not-bool"),
    ("facts", _facts(role='"user"'), "wrong", "unknown-word"),
    ("facts", _facts(area='"hiring"'), "wrong", "unknown-word"),
    ("facts", _facts(practice="None"), "wrong", "unknown-word"),
    ("level", _LV_START, "empty", None),
    ("level", "", "empty", None),
    ("level", _LV, "correct", None),
    ("level", _lv('not facts["narrow"] and facts["area"] != "none"'), "correct", None),
    ("level", _lv('facts["area"] in C.ANNEX_III and facts["narrow"] == False'.replace("C.ANNEX_III", str(ANNEX_III).replace("'", '"'))),
     "correct", None),
    ("level", _LV_AREA, "almost", "narrow"),
    ("level", _lv('not facts["area"] == "none"'), "almost", "narrow"),
    ("level", _LV_INVERTED, "wrong", "inverted"),
    ("level", _LV_OR, "wrong", "or"),
    ("level", _LV_NONE, "wrong", "none"),
    ("level", _lv('facts["area"] != "none" and not narrow'), "error", "bare"),
    ("level", _lv('facts["areas"] != "none" and not facts["narrow"]'), "error", "key"),
    ("level", _lv('facts["talks"]'), "wrong", None),
    ("level", _lv('facts["area"] != "none" and not facts["narrow"])'), "error", None),
    ("level", _LV.replace("def level(facts):", "def level():"), "error", "arguments"),
    ("level", _LV.replace("return ", "answer = "), "wrong", "no-return"),
    ("level", re.sub(r"return (.*)", r"print(\1)", _LV), "wrong", "prints"),
    ("level", _LV.replace('    return "minimal"\n', '    more = ...\n    return "minimal"\n'), "wrong", "dots-left"),
    ("level", "x = 1\n", "wrong", "no-function"),
    ("duties", _DT_START, "empty", None),
    ("duties", "", "empty", None),
    ("duties", _DT, "correct", None),
    ("duties", _dt('provider and facts["talks"] and rank != "outside"'), "correct", None),
    ("duties", _dt('facts["role"] == "provider" and facts["talks"] and not rank == "outside"'), "correct", None),
    ("duties", _DT_ANY_RANK, "almost", "outside"),
    ("duties", _dt('facts["talks"] and provider'), "almost", "outside"),
    ("duties", _DT_DEPLOYER, "wrong", "deployer"),
    ("duties", _DT_INVERTED, "wrong", "inverted"),
    ("duties", _dt('rank != "outside" and provider and talks'), "error", "bare"),
    ("duties", _dt('rank != "outside" and provider and facts["talk"]'), "error", "key"),
    ("duties", _dt('facts["makes"]'), "wrong", None),
    ("duties", _dt('rank != "outside" and provider and facts["talks"])'), "error", None),
    ("duties", _DT.replace("def duties(facts, rank):", "def duties(facts):"), "error", "arguments"),
    ("duties", _DT.replace("return ", "answer = "), "wrong", "no-return"),
    ("duties", re.sub(r"return (.*)", r"print(\1)", _DT), "wrong", "prints"),
    ("duties", _DT.replace("    return found\n", "    more = ...\n    return found\n"), "wrong", "dots-left"),
    ("duties", "x = 1\n", "wrong", "no-function"),
]
