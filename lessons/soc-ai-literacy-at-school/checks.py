# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-ai-literacy-at-school: breaks counts the uses of AI that break the AI use policy of a
made-up school; share gives the percentage of made-up course syllabi of one year with one kind of rule; thin_ideas
gives the big ideas of AI that a made-up AI week covers in fewer than a number of lessons.

Sources, read on 3 December 2026.
- Duri Long and Brian Magerko, What is AI Literacy? Competencies and Design Considerations, CHI 2020,
  https://doi.org/10.1145/3313831.3376727; paper at
  https://aiunplugged.lmc.gatech.edu/wp-content/uploads/sites/36/2020/08/CHI-2020-AI-Literacy-Paper-Camera-Ready.pdf
  and https://aiunplugged.lmc.gatech.edu/ai-literacy: "We define AI literacy as a set of competencies that enables
  individuals to critically evaluate AI technologies; communicate and collaborate effectively with AI; and use AI as a
  tool online, at home, and in the workplace."; 17 competencies and 15 design considerations, from an exploratory
  review of 150 documents, grouped by the questions "What is AI?", "What can AI do?", "How does AI work?", "How should
  AI be used?" and "How do people perceive AI?"; "We present this framework as the start of a conversation";
  "Understand that data cannot be taken at face-value and requires interpretation."
- AI4K12, Five Big Ideas in Artificial Intelligence, poster version 2,
  https://ai4k12.org/wp-content/uploads/AI4K12_Five_Big_Ideas_Poster_v2.pdf: a joint project of AAAI and CSTA, funded
  by the NSF; "Computers perceive the world using sensors."; "Agents maintain representations of the world and use
  them for reasoning."; "Computers can learn from data."; "Intelligent agents require many kinds of knowledge to
  collaborate and interact naturally with humans."; "AI can impact society in both positive and negative ways."
  Carnegie Mellon University, Robotics Institute, What K-12 Students Should Know About Artificial Intelligence, 12
  December 2018, https://www.ri.cmu.edu/what-k-12-students-should-know-about-artificial-intelligence: AAAI and CSTA
  launched the working group in May 2018, with David Touretzky in its steering committee.
- Fengchun Miao, Kelly Shiohira and Natalie Lao, AI competency framework for students, UNESCO, 2024,
  https://doi.org/10.54675/JKJB9835, read at https://raise.mit.edu/wp-content/uploads/2025/04/391105eng.pdf: "outlining
  12 competencies across four dimensions"; the dimensions "Human-centred mindset", "Ethics of AI", "AI techniques and
  applications" and "AI system design", at the levels "Understand", "Apply" and "Create"; "Education, as a public
  sector, cannot be reduced to a testing ground for the passive adoption of AI."; "students are expected to move beyond
  the misconception that AI is a solution to everything."; "it should not be allowed to usurp or replace critical
  thinking."
- INEE, AI competency framework for teachers, https://inee.org/es/node/13027707, on the framework of UNESCO: it
  "outlines 15 competencies across five dimensions": human-centred mindset, ethics of AI, AI foundations and
  applications, AI pedagogy, and AI for professional learning, at the levels acquire, deepen and create.
- SLO, Functionele kerndoelen digitale geletterdheid, concept, May 2025,
  https://www.slo.nl/publish/pages/22576/functionele_kerndoelen_digitale_geletterdheid_concept_incl_toelichtingsdocument.pdf:
  for special schools, made "in opdracht van het ministerie van OCW"; six core goals, the fourth "Artificiële
  intelligentie (AI)": "De leerling verkent mogelijkheden van AI-systemen."; "de vraag bespreken of AI echt kan denken
  als een mens"; the ministry decides when schools must meet the new core goals.
- NBC News, New York City public schools remove ChatGPT ban, May 2023,
  https://www.nbcnews.com/tech/chatgpt-ban-dropped-new-york-city-public-schools-rcna85089, and Alyson Klein, Education
  Week, 23 May 2023, https://www.edweek.org/technology/new-york-city-does-about-face-on-chatgpt-in-schools/2023/05: the
  district blocked ChatGPT "shortly after it was released late last year", over cheating; chancellor David Banks
  lifted the ban in a piece of 18 May 2023: "The knee-jerk fear and risk overlooked the potential of generative AI to
  support students and teachers"; "While initial caution was justified, it has now evolved into an exploration and
  careful examination".
- Ping Xiao, Yuanyuan Chen and Weining Bao, Waiting, Banning, and Embracing: An Empirical Analysis of Adapting
  Policies for Generative AI in Higher Education, 25 May 2023, https://arxiv.org/abs/2305.18617v1: the 500 best
  universities of the QS ranking of 2022; "Less than one-third of the universities included in the study had
  implemented ChatGPT policies."; of those, "approximately 67 percent embraced ChatGPT in teaching and learning, more
  than twice the number of universities that banned it."; "The majority of the universities that ban the use of
  ChatGPT in assessments allow individual instructors to deviate from this restrictive policy."
- Nora McDonald, Aditya Johri, Areej Ali and Aayushi Hingle, Generative Artificial Intelligence in Higher Education:
  Evidence from an Analysis of Institutional Policies and Guidelines, 12 January 2024,
  https://arxiv.org/abs/2402.01659v1: 116 universities of high research activity in the US; "the majority of
  universities (N=73, 63%) encourage the use of GenAI".
- Jack Grove, Academics moving away from outright bans of AI, study finds, Times Higher Education, 10 February 2026,
  https://www.timeshighereducation.com/news/academics-moving-away-outright-bans-ai-study-finds: Igor Chirikov (UC
  Berkeley), How Instructors Regulate AI in College: Evidence from 31,000 Course Syllabi, 31,692 US syllabi from 2021
  to 2025; asking students to attribute their AI use "was cited in only 1 per cent of syllabi in early 2023", and "By
  the end of 2025, this figure was 29 per cent"; academic integrity was the main talking point in 63 per cent of
  course materials in spring 2023 and 49 per cent by autumn 2025; "When policies mention drafting or revising, 79 per
  cent of policies ban the use of AI"; for reasoning and problem-solving 65 per cent, coding or technical work 20 per
  cent, editing or proofreading 17 per cent; AI as a learning tool at 11 per cent by fall 2025; Chirikov: "Outright
  bans tend not to persist, possibly because they are hard to enforce."; "Instructors increasingly specify when AI use
  is acceptable and for which tasks".

The school, its policy, the uses of its pupils, the syllabi of the university and the AI week are made up by the
course: they show the ideas of the sources, not their measurements; the made-up share of syllabi that ask to cite AI
rises from 5 to 30 percent, in the direction of the 1 and 29 percent of Chirikov. The pictures show the learner's
values with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-ai-literacy-at-school"
LANGS = ("en", "nl")

# the AI use policy of a made-up secondary school, for each task: "banned" (no AI), "disclose" (AI allowed, if the
# pupil says so) or "allowed" (AI allowed, nothing to say); it follows the order of the shares of Chirikov
POLICY = {"drafting": "banned", "reasoning": "banned", "coding": "disclose", "research": "disclose",
          "editing": "allowed"}
# the made-up uses of AI in one class in one term, as (task, disclosed): whether the pupil said that AI helped
USES = [("editing", False), ("coding", True), ("drafting", False), ("research", True), ("coding", False),
        ("editing", True), ("reasoning", False), ("research", False), ("editing", False), ("coding", True),
        ("drafting", False), ("research", True), ("editing", False), ("coding", False), ("research", True),
        ("editing", True), ("coding", True), ("research", False), ("editing", False), ("coding", True)]
# the made-up rule on AI in 60 syllabi of a made-up university, 20 a year, as (year, kind): "ban" (no AI), "cite"
# (AI allowed, if the student says how) or "none" (the syllabus says nothing about AI)
_KINDS = {2023: "bbbbbbbbbcnnnnnnnnnn", 2024: "bbbbbbbccccnnnnnnnnn", 2025: "bbbbbccccccnnnnnnnnn"}
_NAMES = {"b": "ban", "c": "cite", "n": "none"}
SYLLABI = [(year, _NAMES[k]) for i in range(20) for year, ks in _KINDS.items() for k in ks[i]]
# the five big ideas of AI4K12, and the made-up AI week of a made-up school, as (title, big idea) for each lesson
BIG_IDEAS = ["perception", "representation and reasoning", "learning", "natural interaction", "societal impact"]
WEEK = [("Sort fruit by photo", "perception"), ("Train a model on drawings", "learning"),
        ("Find the spam", "learning"), ("A robot that listens", "perception"), ("Recommend a song", "learning"),
        ("Who decides?", "societal impact"), ("Talk to a chatbot", "natural interaction"),
        ("Fakes in the news", "societal impact")]


def breaks(policy, uses):
    """The number of uses of AI that break the policy: a banned task, or a task to disclose that the pupil did not
    disclose."""
    count = 0
    for task, disclosed in uses:
        rule = policy[task]
        if rule == "banned" or (rule == "disclose" and not disclosed):
            count += 1
    return count


def share(syllabi, year, kind):
    """The percentage of the syllabi of one year with one kind of rule, rounded to a whole number."""
    total = 0
    hits = 0
    for y, rule in syllabi:
        if y == year:
            total += 1
            if rule == kind:
                hits += 1
    return round(100 * hits / total)


def thin_ideas(lessons, ideas, least):
    """The ideas, in their own order, that fewer than least lessons cover."""
    covered = []
    for title, idea in lessons:
        covered.append(idea)
    thin = []
    for idea in ideas:
        if covered.count(idea) < least:
            thin.append(idea)
    return thin


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "breaks": breaks(POLICY, USES),
        "shares": {kind: [share(SYLLABI, year, kind) for year in _KINDS] for kind in ("ban", "cite", "none")},
        "thin": {least: thin_ideas(WEEK, BIG_IDEAS, least) for least in (1, 2, 3)},
        "counts": [[idea for _, idea in WEEK].count(idea) for idea in BIG_IDEAS],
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
        "title": "Rules on AI in US course syllabi",
        "sub_a": "Where a policy names a task: the share that bans AI for it",
        "rows_a": [("drafting or revising", "79%"), ("reasoning, problem-solving", "65%"),
                   ("coding, technical work", "20%"), ("editing, proofreading", "17%")],
        "sub_b": "Syllabi that ask students to attribute their AI use",
        "rows_b": [("early 2023", "1%"), ("end of 2025", "29%")],
        "sources": ["Chirikov (2026), 31,692 US syllabi from 2021 to 2025,",
                    "as reported by Times Higher Education."],
        "alt": "Above, four bars from Igor Chirikov's study of 31,692 US course syllabi from 2021 to 2025: where a "
               "policy mentions a task, 79 percent of the policies ban AI for drafting or revising, 65 percent for "
               "reasoning and problem-solving, 20 percent for coding and technical work, and 17 percent for editing "
               "or proofreading. Below, two bars: the share of syllabi that ask students to attribute their AI use "
               "rose from 1 percent in early 2023 to 29 percent by the end of 2025.",
    },
    "nl": {
        "title": "Regels voor AI in Amerikaanse syllabi",
        "sub_a": "Als een beleid een taak noemt: het aandeel met een verbod op AI",
        "rows_a": [("schrijven, herschrijven", "79%"), ("redeneren en oplossen", "65%"),
                   ("programmeren, techniek", "20%"), ("redigeren, corrigeren", "17%")],
        "sub_b": "Syllabi met de vraag om AI-gebruik te vermelden",
        "rows_b": [("begin 2023", "1%"), ("eind 2025", "29%")],
        "sources": ["Chirikov (2026), 31.692 Amerikaanse syllabi van 2021 tot 2025,",
                    "volgens Times Higher Education."],
        "alt": "Boven vier balken uit het onderzoek van Igor Chirikov naar 31.692 Amerikaanse syllabi van 2021 tot "
               "2025: als een beleid een taak noemt, verbiedt 79 procent van de beleidsregels AI bij schrijven of "
               "herschrijven, 65 procent bij redeneren en problemen oplossen, 20 procent bij programmeren en "
               "technisch werk, en 17 procent bij redigeren of corrigeren. Daaronder twee balken: het aandeel syllabi "
               "met de vraag om AI-gebruik te vermelden steeg van 1 procent begin 2023 naar 29 procent eind 2025.",
    },
}


def idea_picture(lang: str) -> str:
    """Ink only: four bars for the share of course policies that ban AI for a task they name, and two bars for the
    share of syllabi that ask students to attribute their AI use, early 2023 and the end of 2025 (Chirikov)."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 11, 700, ink), _t(8, 30, w["sub_a"], 8.5, 600, ink2)]
    x0, px = 132.0, 1.9
    for k, ((label, value), v) in enumerate(zip(w["rows_a"], (79, 65, 20, 17))):
        y = 46 + 14 * k
        parts += [_t(8, y + 3, label, 8.5, 500, ink),
                  _rect(x0, y - 4.5, v * px, 9, "var(--ea-inset)", ink2, rx=1),
                  _t(x0 + v * px + 4, y + 3, value, 8.5, 700, ink)]
    parts += [_line(x0, 38, x0, 96, ink3, 0.8), _line(8, 104, 322, 104, ink3, 0.6),
              _t(8, 118, w["sub_b"], 8.5, 600, ink2)]
    for k, ((label, value), v) in enumerate(zip(w["rows_b"], (1, 29))):
        y = 134 + 14 * k
        parts += [_t(8, y + 3, label, 8.5, 500, ink),
                  _rect(x0, y - 4.5, max(v * px, 1.5), 9, "var(--ea-inset)", ink2, rx=1),
                  _t(x0 + max(v * px, 1.5) + 4, y + 3, value, 8.5, 700, ink)]
    parts += [_line(x0, 126, x0, 156, ink3, 0.8), _line(8, 164, 322, 164, ink3, 0.8),
              _t(8, 176, w["sources"][0], 8, 500, ink3), _t(8, 187, w["sources"][1], 8, 500, ink3)]
    return _svg(194, w["alt"], parts)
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


# ======== the pictures of the learner's functions =======================================================================

YOURS_TEXT = {
    "en": {
        "yours": {"breaks": "your breaks", "share": "your share", "thin_ideas": "your thin_ideas"},
        "alt": {"breaks": "For each task of the made-up school's policy, its rule and the made-up uses of AI in one "
                          "class, with the uses your breaks counts as breaking the policy: {rows}.",
                "share": "For each kind of rule in 60 made-up syllabi, the percentage of the syllabi of 2023, 2024 "
                         "and 2025 with that rule, as your share gives it: {rows}.",
                "thin_ideas": "For each of the five big ideas, the lessons of the made-up AI week on it, the least "
                              "of 2, and whether your thin_ideas calls the idea thin: {rows}."},
        "breaks": {
            "title": "Your breaks, use by use",
            "intro": "For each task in `C.POLICY`, its rule and a square for each use in `C.USES`, with a dot when "
                     "the pupil disclosed it. A square is filled when your `breaks` counts that use on its own as a "
                     "break of the policy; on the right, your count for the task.",
            "none": "No picture yet: once your function gives a number for one use, it appears here.",
            "right": "Right: 7 of the 20 uses break the policy, 3 on a banned task and 4 on a task to disclose "
                     "without saying so. The 6 uses for editing are fine, disclosed or not.",
            "banned": "You fill only the banned tasks. What about a use of a task to disclose that the pupil kept "
                      "quiet about?",
            "silent": "You fill every square without a dot, even for editing, where AI is allowed. Does the rule of "
                      "the task count?",
            "disclose": "You fill only the tasks to disclose without a dot, and leave the banned tasks empty. Is a "
                        "banned task ever fine?",
            "any": "You fill every use outside editing, with a dot or without. Does saying so make a difference for a "
                   "task to disclose?",
            "flip": "For the tasks to disclose, you fill the squares with a dot. Which breaks the policy: saying so, "
                    "or keeping quiet?",
            "off": "Some squares differ from the course's. Does your condition hold for a banned task, and for a task "
                   "to disclose only without a dot?",
            "elsewhere": "Right for these uses, but not for every case of the check: one has a pupil who disclosed a "
                         "banned task. Is a banned task fine when the pupil says so?",
            "head": "task and rule; a square for each use, a dot when disclosed",
            "rules": {"banned": "banned", "disclose": "disclose", "allowed": "allowed"},
            "legend": "filled: counted as a break",
            "count": "right for {n} of 20 uses",
        },
        "share": {
            "title": "Your share, year by year",
            "intro": "For each kind of rule in `C.SYLLABI`, a bar for 2023, 2024 and 2025, as long as the "
                     "percentage your `share` gives for that year and kind. The gray line is the course's "
                     "percentage.",
            "none": "No picture yet: once your function gives a number for each year and kind, it appears here.",
            "right": "Right: at this made-up university, the share of syllabi that ask students to say how they used "
                     "AI rises from 5 to 30 percent, while the bans fall from 45 to 25 percent. Chirikov found the "
                     "same direction in 31,692 real syllabi: from 1 to 29 percent.",
            "flip": "Your bars show the syllabi with any other rule. Which comparison holds for the kind you look for?",
            "quote": "All your bars are empty: no syllabus has the rule `\"kind\"`. How do you use the argument?",
            "repeat": "All your bars are full: you count every syllabus of the year. Which name holds the rule?",
            "cite": "Your bars for ban and none are the same as for cite. Does your code use the `kind` of each call?",
            "off": "Some bars differ from the course's percentages. Does your condition compare `rule` with `kind`?",
            "elsewhere": "Right for these syllabi, but not for every case of the check. Does your code compare `rule` "
                         "with `kind`?",
            "head": "percentage of the 20 syllabi of the year",
            "kinds": {"ban": "ban", "cite": "cite", "none": "none"},
            "count": "right for {n} of 9 bars",
        },
        "thin_ideas": {
            "title": "Your thin_ideas, idea by idea",
            "intro": "For each big idea in `C.BIG_IDEAS`, a dot for each lesson of `C.WEEK` on it, and a line at the "
                     "least of 2 lessons. On the right, whether your `thin_ideas(C.WEEK, C.BIG_IDEAS, 2)` calls the "
                     "idea thin.",
            "none": "No picture yet: once your function gives a list of ideas, it appears here.",
            "right": "Right: the AI week has no lesson on `\"representation and reasoning\"`, and one on "
                     "`\"natural interaction\"`. `\"learning\"` gets three.",
            "strict": "You also mark the ideas with exactly 2 lessons. Which comparison leaves `least` itself out?",
            "flip": "You mark the ideas with enough lessons. Which way should the comparison point?",
            "zero": "You mark only the idea without any lesson. Where does `least` come in?",
            "ideas": "You mark every idea: each is in `ideas` once. Which list holds the idea of every lesson?",
            "len": "You mark no idea at all: the number of all lessons is 8, for every idea. How do you count the "
                   "lessons of one idea?",
            "off": "Some marks differ from the course's. Does your condition count the lessons of each idea in "
                   "`covered`?",
            "elsewhere": "Right for a least of 2, but not for every case of the check: some have another least. "
                         "Does your code use `least`?",
            "head": "big idea, a dot for each lesson of the week",
            "thin": "thin",
            "enough": "ok",
            "extra": "Your list also holds: {names}",
            "count": "right for {n} of 5 ideas",
        },
    },
    "nl": {
        "yours": {"breaks": "jouw breaks", "share": "jouw share", "thin_ideas": "jouw thin_ideas"},
        "alt": {"breaks": "Voor elke taak in het beleid van de verzonnen school de regel en het verzonnen gebruik van "
                          "AI in één groep, met het gebruik dat jouw breaks telt als overtreding: {rows}.",
                "share": "Voor elke soort regel in 60 verzonnen syllabi het percentage syllabi van 2023, 2024 en 2025 "
                         "met deze regel, zoals jouw share het geeft: {rows}.",
                "thin_ideas": "Voor elk van de vijf grote ideeën de lessen van de verzonnen AI-week, de grens van 2, "
                              "en of jouw thin_ideas het idee mager vindt: {rows}."},
        "breaks": {
            "title": "Jouw breaks, gebruik voor gebruik",
            "intro": "Voor elke taak in `C.POLICY` de regel en een vierkantje voor elk gebruik in `C.USES`, met een "
                     "stip als de leerling het gebruik meldde. Een vierkantje is gevuld als jouw `breaks` het gebruik "
                     "op zich telt als overtreding van het beleid; rechts staat je telling per taak.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor één gebruik, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: 7 van de 20 keer breekt het gebruik het beleid, 3 keer bij een verboden taak en 4 keer "
                     "bij een taak met meldplicht zonder melding. De 6 keer redigeren mag, met of zonder melding.",
            "banned": "Je vult alleen de verboden taken. Hoe zit het met een taak met meldplicht als de leerling "
                      "niets zei?",
            "silent": "Je vult elk vierkantje zonder stip, ook bij redigeren, waar AI mag. Telt de regel van de taak "
                      "mee?",
            "disclose": "Je vult alleen de taken met meldplicht zonder stip, en laat de verboden taken leeg. Mag een "
                        "verboden taak ooit wel?",
            "any": "Je vult elk gebruik buiten redigeren, met of zonder stip. Maakt een melding verschil bij een taak "
                   "met meldplicht?",
            "flip": "Bij de taken met meldplicht vul je de vierkantjes met een stip. Wat breekt het beleid: wel "
                    "melden, of niets zeggen?",
            "off": "Sommige vierkantjes wijken af van de course. Klopt je voorwaarde voor een verboden taak, en voor "
                   "een taak met meldplicht alleen zonder stip?",
            "elsewhere": "Goed voor dit gebruik, maar niet voor elk geval van de check: in één geval meldde een "
                         "leerling een verboden taak. Mag een verboden taak wel als de leerling het meldt?",
            "head": "taak en regel; een vierkantje per gebruik, een stip bij een melding",
            "rules": {"banned": "verboden", "disclose": "melden", "allowed": "toegestaan"},
            "legend": "gevuld: geteld als overtreding",
            "count": "goed voor {n} van de 20 keer",
        },
        "share": {
            "title": "Jouw share, jaar voor jaar",
            "intro": "Voor elke soort regel in `C.SYLLABI` een balk voor 2023, 2024 en 2025, zo lang als het "
                     "percentage dat jouw `share` geeft voor dit jaar en deze soort. De grijze lijn is het percentage "
                     "van de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor elk jaar en elke soort, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: op deze verzonnen universiteit stijgt het aandeel syllabi met de vraag om AI-gebruik te "
                     "vermelden van 5 naar 30 procent, terwijl de verboden zakken van 45 naar 25 procent. Chirikov "
                     "vond dezelfde richting in 31.692 echte syllabi: van 1 naar 29 procent.",
            "flip": "Je balken tonen de syllabi met een andere regel. Welke vergelijking klopt voor de soort waar je "
                    "naar zoekt?",
            "quote": "Al je balken zijn leeg: geen enkele syllabus heeft de regel `\"kind\"`. Hoe gebruik je het "
                     "argument?",
            "repeat": "Al je balken zijn vol: je telt elke syllabus van het jaar. Welke naam bevat de regel?",
            "cite": "Je balken voor ban en none zijn gelijk aan cite. Gebruikt je code de `kind` van elke aanroep?",
            "off": "Sommige balken wijken af van de percentages van de course. Vergelijkt je voorwaarde `rule` met "
                   "`kind`?",
            "elsewhere": "Goed voor deze syllabi, maar niet voor elk geval van de check. Vergelijkt je code `rule` "
                         "met `kind`?",
            "head": "percentage van de 20 syllabi van het jaar",
            "kinds": {"ban": "ban", "cite": "cite", "none": "none"},
            "count": "goed voor {n} van de 9 balken",
        },
        "thin_ideas": {
            "title": "Jouw thin_ideas, idee voor idee",
            "intro": "Voor elk groot idee in `C.BIG_IDEAS` een stip voor elke les in `C.WEEK` over het idee, en een "
                     "lijn bij de grens van 2 lessen. Rechts staat of jouw `thin_ideas(C.WEEK, C.BIG_IDEAS, 2)` het "
                     "idee mager vindt.",
            "none": "Nog geen afbeelding: zodra je functie een lijst met ideeën geeft, verschijnt de afbeelding hier.",
            "right": "Goed: de AI-week heeft geen les over `\"representation and reasoning\"`, en één over "
                     "`\"natural interaction\"`. `\"learning\"` krijgt er drie.",
            "strict": "Je markeert ook de ideeën met precies 2 lessen. Welke vergelijking laat `least` zelf buiten?",
            "flip": "Je markeert de ideeën met genoeg lessen. Welke kant hoort de vergelijking op te wijzen?",
            "zero": "Je markeert alleen het idee zonder één les. Waar gebruik je `least`?",
            "ideas": "Je markeert elk idee: elk idee staat één keer in `ideas`. Welke lijst bevat het idee van elke "
                     "les?",
            "len": "Je markeert geen enkel idee: het aantal van alle lessen is 8, voor elk idee. Hoe tel je de lessen "
                   "van één idee?",
            "off": "Sommige markeringen wijken af van de course. Telt je voorwaarde de lessen van elk idee in "
                   "`covered`?",
            "elsewhere": "Goed voor een grens van 2, maar niet voor elk geval van de check: sommige gevallen hebben "
                         "een andere grens. Gebruikt je code `least`?",
            "head": "groot idee, een stip voor elke les van de week",
            "thin": "mager",
            "enough": "ok",
            "extra": "Je lijst bevat ook: {names}",
            "count": "goed voor {n} van de 5 ideeën",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int, a float or a bool."""
    return v.item() if hasattr(v, "item") and not isinstance(v, (str, bytes)) else v


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a value as Python prints it, a float with its decimal point. Text with a backtick or a
    brace goes in a code element with the braces as entities, so it cannot read as a placeholder."""
    text_ = _written(_py(v)) if isinstance(_py(v), (dict, list, tuple, set, frozenset, float)) else check._as_value(_py(v))
    if "`" not in text_ and "{" not in text_ and "}" not in text_:
        return f"`{text_}`"
    return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(check.same_value(_py(g), course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _number_cell(x: float, y: float, text_: str, good: bool, w: float = 24.0) -> list:
    """The learner's value in a cell, in the colors of a model's answer: blue when right, purple with a dashed
    outline when it differs from the course's."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = [_rect(x, y, w, 11, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss, rx=2),
           _t(x + w / 2, y + 8.5, text_, 8, 700, _PRED_TEXT if good else _COLORS[1], "middle")]
    if not good:
        out.append(_rect(x - 2, y - 2, w + 4, 15, "none", ink, "2 1.5", rx=3))
    return out


def _cut(text_: str, n: int = 6) -> str:
    """A value of the learner's in a small cell: at most n characters, cut with an ellipsis."""
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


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


def _foot(w, parts: list, y: float, right_: int, off: bool, extra: list) -> float:
    """The rule, the count and the learner's items that the course does not know, escaped and cut; gives the height
    of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    lines = _wrap(w["extra"].format(names=", ".join(sorted(str(x) for x in extra))), 70) if extra else []
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 27 + 10 * j, line, 8, 500, _COLORS[1]))
    return y + 22 + 10 * len(lines)


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])
def _number(v) -> bool:
    """True for a finite number that is not True or False."""
    v = _py(v)
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _which(mine: list, variants: dict) -> str:
    """The key of the first known answer that gives the same picture as the learner's, or "off"."""
    for key, rows in variants.items():
        if len(mine) == len(rows) and all(check.same_value(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _learner(v) -> str:
    """A value of the learner's in a cell, with its decimal point in both languages."""
    return _cut(_written(v))


def _dot(x: float, y: float) -> str:
    """One lesson of the AI week as a small open circle, in ink: data the learner does not change."""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.1" style="fill:none;stroke:var(--ea-ink-3);'
            f'stroke-width:0.9"></circle>')


def _bar(x0: float, px: float, value, want, y: float, good: bool, top: float = 105.0) -> list:
    """The learner's percentage as a bar from x0, blue when right and purple when it differs from the course, with
    the course's percentage as a gray line."""
    pred, loss, ink, ink2, ink3 = _COLORS
    end = x0 + min(max(value, 0), top) * px
    return [_rect(x0, y - 4.5, max(end - x0, 0.8), 9, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                  pred if good else loss, rx=1),
            _line(x0 + want * px, y - 7, x0 + want * px, y + 7, ink3, 1.6)]


def _axis(parts: list, x0: float, px: float, top: float, bottom: float) -> None:
    """The ticks 0, 50 and 100 with their grid lines, from top to bottom."""
    ink3 = _COLORS[4]
    for v in (0, 50, 100):
        parts += [_t(x0 + v * px, top - 4, str(v), 8, 500, ink3, "middle"),
                  _line(x0 + v * px, top, x0 + v * px, bottom, ink3, 0.8 if v == 0 else 0.5, "" if v == 0 else "2 2")]


def _numbers_of(seen, calls: list):
    """The learner's function on each call, each a number: the function and the numbers, or None."""
    fn = _fn(seen)
    if fn is None:
        return None, None
    got = _call(lambda: [fn(*copy.deepcopy(c)) for c in calls])
    if type(got) is not list or not all(_number(g) for g in got):
        return fn, None
    return fn, [_py(g) for g in got]


_TASK_X, _SQ_X, _SQ = 8.0, 124.0, 18.0   # breaks: where the task, the first square and the step between squares go


def _breaks_variant(test) -> list:
    """breaks on each use of C.USES on its own, with test(rule, disclosed) in the place of the course's condition."""
    return [1 if test(POLICY[task], disclosed) else 0 for task, disclosed in USES]


def breaks_picture(seen) -> str:
    """For each task of the made-up policy, its rule and a square for each made-up use, with a dot when the pupil
    disclosed it; a square is filled when the learner's function counts that use on its own as a break, and on the
    right the learner's count for the task."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["breaks"]
    fn, got = _numbers_of(seen, [(POLICY, [use]) for use in USES])
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [breaks(POLICY, [use]) for use in USES]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t(8, 30, w["head"], 8, 600, ink2)]
    alt_rows = []
    for k, (task, rule) in enumerate(POLICY.items()):
        y = 52 + 20 * k
        parts += [_t(_TASK_X, y + 3, task, 8.5, 700, ink, font=_MONO), _t(70, y + 3, w["rules"][rule], 8, 500, ink2)]
        mine = 0
        j = 0
        for i, (t, disclosed) in enumerate(USES):
            if t != task:
                continue
            x = _SQ_X + _SQ * j
            j += 1
            filled = got[i] != 0
            if filled:
                parts.append(_rect(x, y - 6, 12, 12, "var(--ea-pred-wash)" if good[i] else "var(--ea-loss-wash)",
                                   pred if good[i] else loss, rx=2))
            else:
                parts.append(_rect(x, y - 6, 12, 12, "none", ink3 if good[i] else loss, rx=2))
            if not good[i]:
                parts.append(_rect(x - 2, y - 8, 16, 16, "none", ink, "2 1.5", rx=3))
            if disclosed:
                parts.append(f'<circle cx="{x + 6:.1f}" cy="{y:.1f}" r="2" style="fill:{ink}"></circle>')
            mine += got[i]
        row_good = all(good[i] for i, (t, _) in enumerate(USES) if t == task)
        parts += _number_cell(292, y - 5.5, _learner(mine), row_good, 30)
        alt_rows.append(f"{task} {w['rules'][rule]} {_written(mine)}")
    bottom = 52 + 20 * len(POLICY) - 6
    parts += [_rect(8, bottom + 2, 9, 9, "var(--ea-pred-wash)", pred, rx=2),
              _t(22, bottom + 10, w["legend"], 8, 500, ink2)]
    height = _foot(w, parts, bottom + 20, sum(good), off, [])
    if off:
        key = _which(got, {"banned": _breaks_variant(lambda r, d: r == "banned"),
                           "silent": _breaks_variant(lambda r, d: not d),
                           "disclose": _breaks_variant(lambda r, d: r == "disclose" and not d),
                           "any": _breaks_variant(lambda r, d: r != "allowed"),
                           "flip": _breaks_variant(lambda r, d: r == "banned" or (r == "disclose" and d))})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, breaks):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("breaks", lang, parts, height, off, alt_rows, note)


_SX, _SPX = 112.0, 1.6   # share: where the axis starts, and the pixels for a percent
_YEARS = (2023, 2024, 2025)
_RULES = ("ban", "cite", "none")


def share_picture(seen) -> str:
    """For each kind of rule in the made-up syllabi, a bar for each year as long as the learner's percentage and a
    cell with it, with the course's percentage as a gray line."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["share"]
    fn, got = _numbers_of(seen, [(SYLLABI, year, kind) for kind in _RULES for year in _YEARS])
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [share(SYLLABI, year, kind) for kind in _RULES for year in _YEARS]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t(8, 30, w["head"], 8, 600, ink2)]
    bottom = 46 + 15 * (len(_YEARS) + 1) * len(_RULES)
    _axis(parts, _SX, _SPX, 46, bottom)
    alt_rows, y, k = [], 46, 0
    for kind in _RULES:
        y += 15
        parts.append(_t(8, y + 3, w["kinds"][kind], 8.5, 700, ink, font=_MONO))
        for year in _YEARS:
            y += 15
            parts.append(_t(16, y + 3, str(year), 8, 500, ink2))
            parts += _bar(_SX, _SPX, got[k], want[k], y, good[k])
            parts += _number_cell(292, y - 5.5, _learner(got[k]), good[k], 30)
            alt_rows.append(f"{w['kinds'][kind]} {year} {_written(got[k])}")
            k += 1
    height = _foot(w, parts, bottom + 6, sum(good), off, [])
    if off:
        key = _which(got, {"flip": [100 - v for v in want],
                           "quote": [0] * len(want),
                           "repeat": [100] * len(want),
                           "cite": [share(SYLLABI, year, "cite") for kind in _RULES for year in _YEARS]})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, share):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("share", lang, parts, height, off, alt_rows, note)


_DOT_X, _DOT_STEP, _LEAST = 170.0, 13.0, 2   # thin_ideas: the first dot, the step between dots, the least shown


def _thin_variant(test) -> list:
    """thin_ideas on C.WEEK and C.BIG_IDEAS with a least of 2, with test(count) in the place of the course's
    condition."""
    covered = [idea for _, idea in WEEK]
    return [idea for idea in BIG_IDEAS if test(covered.count(idea))]


def thin_ideas_picture(seen) -> str:
    """For each big idea, a dot for each lesson of the made-up AI week on it and a line at the least of 2 lessons;
    on the right, whether the learner's function calls the idea thin."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["thin_ideas"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(lambda: fn(copy.deepcopy(WEEK), copy.deepcopy(BIG_IDEAS), _LEAST))
    if type(got) is not list:
        return _none(w)
    got = [_py(g) for g in got]
    extra = sorted({str(g) for g in got if g not in BIG_IDEAS})
    pred, loss, ink, ink2, ink3 = _COLORS
    want = thin_ideas(WEEK, BIG_IDEAS, _LEAST)
    good = [(idea in got) == (idea in want) for idea in BIG_IDEAS]
    off = not all(good) or bool(extra) or [g for g in got if g in BIG_IDEAS] != [i for i in BIG_IDEAS if i in got]
    parts = [_t(8, 30, w["head"], 8, 600, ink2)]
    covered = [idea for _, idea in WEEK]
    top, bottom = 42, 46 + 18 * len(BIG_IDEAS)
    least_x = _DOT_X + _DOT_STEP * (_LEAST - 0.5)
    parts += [_line(least_x, top, least_x, bottom, ink2, 1.2),
              _t(least_x, top - 2, f"least = {_LEAST}", 8, 600, ink2, "middle")]
    alt_rows = []
    for k, idea in enumerate(BIG_IDEAS):
        y = 56 + 18 * k
        parts.append(_t(8, y + 3, idea, 8.5, 600, ink))
        parts += [_dot(_DOT_X + _DOT_STEP * j, y) for j in range(covered.count(idea))]
        mark = w["thin"] if idea in got else w["enough"]
        parts += _number_cell(286, y - 5.5, mark, good[k], 36)
        alt_rows.append(f"{idea} {mark}")
    height = _foot(w, parts, bottom + 6, sum(good), off, extra)
    if off:
        key = _which(got, {"strict": _thin_variant(lambda n: n <= _LEAST),
                           "flip": _thin_variant(lambda n: n >= _LEAST),
                           "zero": _thin_variant(lambda n: n == 0),
                           "ideas": list(BIG_IDEAS),
                           "len": []})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, thin_ideas):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("thin_ideas", lang, parts, height, off, alt_rows, note)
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
    return repr(_py(value)).replace("'", '"')


def _named(value) -> Named:
    """A list, set or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_POLICY, _USES = Named(POLICY, "C.POLICY"), Named(USES, "C.USES")
_SYLLABI = Named(SYLLABI, "C.SYLLABI")
_WEEK, _IDEAS = Named(WEEK, "C.WEEK"), Named(BIG_IDEAS, "C.BIG_IDEAS")


def _br(fill: str) -> str:
    return ("def breaks(policy, uses):\n    count = 0\n    for task, disclosed in uses:\n        rule = policy[task]\n"
            f"        if {fill}:\n            count += 1\n    return count\n")


_BR_START = _br("...")
_BR = _br('rule == "banned" or (rule == "disclose" and not disclosed)')
_BR_FIXED = _br('rule != "allowed" and not disclosed')   # almost: no banned task is disclosed in the cases shown first
_BR_BANNED = _br('rule == "banned"')
_BR_SILENT = _br("not disclosed")
_BR_ANY = _br('rule != "allowed"')
_BR_DISCLOSE = _br('rule == "disclose" and not disclosed')
_BR_FLIP = _br('rule == "banned" or (rule == "disclose" and disclosed)')
_BR_QUOTES = _br('rule == banned or (rule == "disclose" and not disclosed)')


def _sh(fill: str) -> str:
    return ("def share(syllabi, year, kind):\n    total = 0\n    hits = 0\n    for y, rule in syllabi:\n"
            "        if y == year:\n            total += 1\n"
            f"            if {fill}:\n                hits += 1\n    return round(100 * hits / total)\n")


_SH_START = _sh("...")
_SH = _sh("rule == kind")
_SH_FIXED = _sh('rule == "cite"')   # almost: the kind of the cases the check shows first
_SH_FLIP = _sh("rule != kind")
_SH_QUOTE = _sh('rule == "kind"')
_SH_REPEAT = _sh("y == year")


def _ti(fill: str) -> str:
    return ("def thin_ideas(lessons, ideas, least):\n    covered = []\n    for title, idea in lessons:\n"
            "        covered.append(idea)\n    thin = []\n    for idea in ideas:\n"
            f"        if {fill}:\n            thin.append(idea)\n    return thin\n")


_TI_START = _ti("...")
_TI = _ti("covered.count(idea) < least")
_TI_FIXED = _ti("covered.count(idea) < 2")   # almost: the least of the cases the check shows first
_TI_STRICT = _ti("covered.count(idea) <= least")
_TI_FLIP = _ti("covered.count(idea) >= least")
_TI_ZERO = _ti("covered.count(idea) == 0")
_TI_IDEAS = _ti("ideas.count(idea) < least")
_TI_LEN = _ti("len(covered) < least")
_TI_CALL = _ti("covered.count < least")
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


def _attr_error(name: str):
    """A test on an AttributeError for the attribute name, such as a method a list does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, AttributeError) and f"'{name}'" in str(e)
    return test


def _name_error(names: tuple):
    """A test on a NameError for one of names, such as a key written without its quotes."""
    def test(e: BaseException) -> bool:
        return isinstance(e, NameError) and getattr(e, "name", None) in names
    return test


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}
EXERCISES = {
    "breaks": FunctionBox(
        name="breaks",
        function="breaks",
        start=_BR_START,
        solution=_BR,
        visible=[(_POLICY, _USES), (_named({"drafting": "banned", "editing": "allowed"}),
                                    _named([("drafting", False), ("editing", False)]))],
        hidden=[(_POLICY, _named([("drafting", True), ("reasoning", True)])),
                (_named({"coding": "disclose"}), _named([("coding", True), ("coding", False), ("coding", False)])),
                (_named({"editing": "allowed"}), _named([("editing", False)])), (_POLICY, _named([]))],
        show=_shown,
        first=[_DOTS],
        picture=breaks_picture,
        mistakes=[
            Mistake("banned", wrong=_BR_BANNED,
                    en="`{call}` gives {got}, and it should give {want}: you count the banned tasks, but not the uses "
                       "of a task to disclose that the pupil kept quiet about. When does a task with `\"disclose\"` "
                       "break the policy?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de verboden taken, maar niet het "
                       "gebruik bij een taak met meldplicht als de leerling niets zei. Wanneer breekt een taak met "
                       "`\"disclose\"` het beleid?"),
            Mistake("silent", wrong=_BR_SILENT,
                    en="`{call}` gives {got}, and it should give {want}: you count every use the pupil did not "
                       "disclose, even on a task where AI is simply allowed. Does the rule of the task play a part in "
                       "your condition?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt elk gebruik zonder melding, ook bij een "
                       "taak met AI gewoon toegestaan. Speelt de regel van de taak mee in je voorwaarde?"),
            Mistake("any", wrong=_BR_ANY,
                    en="`{call}` gives {got}, and it should give {want}: you count every use outside the allowed "
                       "tasks, even when the pupil disclosed a task to disclose. Does saying so make a difference for "
                       "a task with `\"disclose\"`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt elk gebruik buiten de toegestane taken, "
                       "ook als de leerling een taak met meldplicht netjes meldde. Maakt een melding verschil bij een "
                       "taak met `\"disclose\"`?"),
            Mistake("disclose", wrong=_BR_DISCLOSE,
                    en="`{call}` gives {got}, and it should give {want}: you count the tasks to disclose that the "
                       "pupil kept quiet about, but not the banned tasks. Is a banned task ever fine?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt het gebruik bij een taak met "
                       "meldplicht zonder melding, maar niet de verboden taken. Mag een verboden taak ooit wel?"),
            Mistake("flip", wrong=_BR_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: for a task to disclose, you count the uses "
                       "the pupil did disclose. Which of the two breaks the policy: saying so, or keeping quiet?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij een taak met meldplicht tel je het gebruik "
                       "met melding. Wat breekt het beleid: wel melden, of niets zeggen?"),
            Mistake("quotes", error=_name_error(("banned",)),
                    en="With `{call}`, your function stops with a `NameError`: Python reads `banned` as the name of "
                       "a variable, and no variable has that name. How do you write the text `\"banned\"`?",
                    nl="Met `{call}` stopt je functie met een `NameError`: Python leest `banned` als de naam van een "
                       "variabele, en een variabele met deze naam bestaat niet. Hoe schrijf je de tekst "
                       "`\"banned\"`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition: the task is banned, or it is a task to disclose "
                            "and the pupil did not disclose it.",
                      "nl": "Vervang de `...` door de voorwaarde: de taak is verboden, of de taak heeft een "
                            "meldplicht en de leerling meldde niets."},
            "arguments": _args_text("policy, uses", {"en": "a policy and a list of uses",
                                                    "nl": "een beleid en een lijst met gebruik"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for a banned "
                            "task, and for a task to disclose only when `disclosed` is `False`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor een verboden "
                            "taak, en voor een taak met meldplicht alleen als `disclosed` gelijk is aan `False`?"},
            "almost": {"en": "Right for the cases the check shows first, where no pupil disclosed a banned task. But "
                             "`{call}` gives {got}, and it should give {want}. Is a banned task fine when the pupil "
                             "says so?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar meldde geen leerling een "
                             "verboden taak. Alleen geeft `{call}` {got}, en het moet {want} zijn. Mag een verboden "
                             "taak wel als de leerling het meldt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which kind of slip is more common in this "
                              "class, a banned task, or a task to disclose without saying so?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wat komt in deze groep vaker voor, een "
                              "verboden taak, of een taak met meldplicht zonder melding?"},
        },
    ),
    "share": FunctionBox(
        name="share",
        function="share",
        start=_SH_START,
        solution=_SH,
        visible=[(_SYLLABI, 2023, "cite"), (_SYLLABI, 2025, "cite")],
        hidden=[(_SYLLABI, 2024, "ban"), (_named([(2023, "ban"), (2023, "cite"), (2024, "ban")]), 2023, "ban"),
                (_named([(2025, "cite"), (2025, "cite"), (2025, "none")]), 2025, "cite"),
                (_named([(2024, "none")]), 2024, "none")],
        show=_shown,
        first=[_DOTS],
        picture=share_picture,
        mistakes=[
            Mistake("flip", wrong=_SH_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: you count the syllabi with any other rule. "
                       "Which comparison holds when `rule` is the kind you look for?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de syllabi met een andere regel. Welke "
                       "vergelijking klopt als `rule` de soort is waar je naar zoekt?"),
            Mistake("quote", wrong=_SH_QUOTE,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, you compare `rule` with the "
                       "text `\"kind\"`, and no syllabus has that rule. How do you use the value of the argument "
                       "`kind`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens vergelijk je `rule` met de "
                       "tekst `\"kind\"`, en geen enkele syllabus heeft deze regel. Hoe gebruik je de waarde van het "
                       "argument `kind`?"),
            Mistake("repeat", wrong=_SH_REPEAT,
                    en="`{call}` gives {got}, and it should give {want}: inside the first `if`, the year always "
                       "matches, so you count every syllabus of the year. Which name holds the rule of one "
                       "syllabus?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: binnen de eerste `if` klopt het jaar altijd, "
                       "dus tel je elke syllabus van het jaar. Welke naam bevat de regel van één syllabus?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition: the rule of the syllabus is the kind you look for.",
                      "nl": "Vervang de `...` door de voorwaarde: de regel van de syllabus is de soort waar je naar "
                            "zoekt."},
            "arguments": _args_text("syllabi, year, kind", {"en": "a list of syllabi, a year and a kind of rule",
                                                           "nl": "een lijst met syllabi, een jaar en een soort "
                                                                 "regel"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition compare `rule` with "
                            "`kind`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je voorwaarde `rule` met "
                            "`kind`?"},
            "almost": {"en": "Right for the cases the check shows first, which both look for `\"cite\"`. But `{call}` "
                             "gives {got}, and it should give {want}. Does your code use the `kind` of each call?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: beide zoeken naar `\"cite\"`. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je code de `kind` van "
                             "elke aanroep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which kind of rule grows from 2023 to 2025, "
                              "and which one shrinks?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke soort regel groeit van 2023 tot "
                              "2025, en welke krimpt?"},
        },
    ),
    "thin_ideas": FunctionBox(
        name="thin_ideas",
        function="thin_ideas",
        start=_TI_START,
        solution=_TI,
        visible=[(_WEEK, _IDEAS, 2),
                 (_named([("Maps", "representation and reasoning"), ("Maps again", "representation and reasoning")]),
                  _named(["learning", "representation and reasoning"]), 2)],
        hidden=[(_WEEK, _IDEAS, 1), (_WEEK, _IDEAS, 3), (_named([]), _named(["perception"]), 1),
                (_named([("Ethics talk", "ethics")]), _named(["ethics", "design"]), 1)],
        show=_shown,
        first=[_DOTS],
        picture=thin_ideas_picture,
        mistakes=[
            Mistake("strict", wrong=_TI_STRICT,
                    en="`{call}` gives {got}, and it should give {want}: you also keep the ideas with exactly `least` "
                       "lessons. Which comparison holds for fewer than `least`, and not for `least` itself?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt ook de ideeën met precies `least` "
                       "lessen. Welke vergelijking klopt voor minder dan `least`, en niet voor `least` zelf?"),
            Mistake("flip", wrong=_TI_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the ideas with enough "
                       "lessons. Which way should the comparison point?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de ideeën met genoeg lessen. "
                       "Welke kant hoort de vergelijking op te wijzen?"),
            Mistake("zero", wrong=_TI_ZERO,
                    en="`{call}` gives {got}, and it should give {want}: you keep only the ideas without any lesson. "
                       "Where does `least` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt alleen de ideeën zonder één les. Waar "
                       "gebruik je `least`?"),
            Mistake("ideas", wrong=_TI_IDEAS,
                    en="`{call}` gives {got}, and it should give {want}: each idea is in `ideas` once, so you count "
                       "the list of ideas instead of the lessons. Which list holds the idea of every lesson?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk idee staat één keer in `ideas`, dus tel je "
                       "in de lijst met ideeën in plaats van in de lessen. Welke lijst bevat het idee van elke les?"),
            Mistake("len", wrong=_TI_LEN,
                    en="`{call}` gives {got}, and it should give {want}: `len(covered)` is the number of all "
                       "lessons, the same for every idea. How do you count the lessons of one idea?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len(covered)` is het aantal van alle lessen, "
                       "voor elk idee hetzelfde. Hoe tel je de lessen van één idee?"),
            Mistake("call", error=_type_error("builtin_function_or_method", "int"),
                    en="With `{call}`, your function stops with a `TypeError`: `covered.count` without parentheses is "
                       "the method itself, not its outcome, and Python cannot compare it with a number. What goes "
                       "between the parentheses after `count`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `covered.count` zonder haakjes is de "
                       "methode zelf, niet de uitkomst, en Python kan de methode niet met een getal vergelijken. Wat "
                       "hoort tussen de haakjes na `count`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition: fewer than `least` lessons in `covered` have the "
                            "idea.",
                      "nl": "Vervang de `...` door de voorwaarde: minder dan `least` lessen in `covered` hebben het "
                            "idee."},
            "arguments": _args_text("lessons, ideas, least", {"en": "a list of lessons, a list of ideas and a number",
                                                             "nl": "een lijst met lessen, een lijst met ideeën en een "
                                                                   "getal"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition count the lessons "
                            "of the idea in `covered`, and compare that number with `least`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt je voorwaarde de lessen van het idee "
                            "in `covered`, en vergelijkt je voorwaarde dit aantal met `least`?"},
            "almost": {"en": "Right for the cases the check shows first, where `least` is `2` both times. But "
                             "`{call}` gives {got}, and it should give {want}. Does your code use the `least` of each "
                             "call?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met beide keren `2` voor "
                             "`least`. Alleen geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je code de "
                             "`least` van elke aanroep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which big idea does this AI week leave out "
                              "altogether?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk groot idee laat deze AI-week "
                              "helemaal weg?"},
        },
    ),
}

REQUIRED = ["breaks", "share", "thin_ideas", "recall"]

CASES = [
    ("breaks", _BR_START, "empty", None),
    ("breaks", "", "empty", None),
    ("breaks", _BR, "correct", None),
    ("breaks", _br('rule == "banned" or rule == "disclose" and not disclosed'), "correct", None),
    ("breaks", _br('rule != "allowed" and (rule == "banned" or not disclosed)'), "correct", None),
    ("breaks", _BR_FIXED, "almost", None),
    ("breaks", _BR_BANNED, "wrong", "banned"),
    ("breaks", _BR_SILENT, "wrong", "silent"),
    ("breaks", _BR_ANY, "wrong", "any"),
    ("breaks", _BR_DISCLOSE, "wrong", "disclose"),
    ("breaks", _BR_FLIP, "wrong", "flip"),
    ("breaks", _br('task == "drafting"'), "wrong", None),
    ("breaks", _BR_QUOTES, "error", "quotes"),
    ("breaks", _br('rule == "banned" or (rule == "disclose" and not disclosed'), "error", None),
    ("breaks", _BR.replace("def breaks(policy, uses):", "def breaks(policy):"), "error", "arguments"),
    ("breaks", _BR.replace("    return count\n", "    answer = count\n"), "wrong", "no-return"),
    ("breaks", _BR.replace("    return count\n", "    print(count)\n"), "wrong", "prints"),
    ("breaks", _BR + "    more = ...\n", "wrong", "dots-left"),
    ("breaks", "x = 1\n", "wrong", "no-function"),
    ("share", _SH_START, "empty", None),
    ("share", "", "empty", None),
    ("share", _SH, "correct", None),
    ("share", _sh("kind == rule"), "correct", None),
    ("share", _sh("not rule != kind"), "correct", None),
    ("share", _SH_FIXED, "almost", None),
    ("share", _SH_FLIP, "wrong", "flip"),
    ("share", _SH_QUOTE, "wrong", "quote"),
    ("share", _SH_REPEAT, "wrong", "repeat"),
    ("share", _sh('rule == "ban"'), "wrong", None),
    ("share", _sh("rule == kind:"), "error", None),
    ("share", _SH.replace("def share(syllabi, year, kind):", "def share(syllabi, year):"), "error", "arguments"),
    ("share", _SH.replace("    return round(100 * hits / total)\n", "    answer = round(100 * hits / total)\n"),
     "wrong", "no-return"),
    ("share", _SH.replace("    return round(100 * hits / total)\n", "    print(round(100 * hits / total))\n"),
     "wrong", "prints"),
    ("share", _SH + "    more = ...\n", "wrong", "dots-left"),
    ("share", "x = 1\n", "wrong", "no-function"),
    ("thin_ideas", _TI_START, "empty", None),
    ("thin_ideas", "", "empty", None),
    ("thin_ideas", _TI, "correct", None),
    ("thin_ideas", _ti("least > covered.count(idea)"), "correct", None),
    ("thin_ideas", _ti("not covered.count(idea) >= least"), "correct", None),
    ("thin_ideas", _TI_FIXED, "almost", None),
    ("thin_ideas", _TI_STRICT, "wrong", "strict"),
    ("thin_ideas", _TI_FLIP, "wrong", "flip"),
    ("thin_ideas", _TI_ZERO, "wrong", "zero"),
    ("thin_ideas", _TI_IDEAS, "wrong", "ideas"),
    ("thin_ideas", _TI_LEN, "wrong", "len"),
    ("thin_ideas", _ti("covered.count(idea) < 2 * least"), "wrong", None),
    ("thin_ideas", _TI_CALL, "error", "call"),
    ("thin_ideas", _ti("covered.count(idea < least"), "error", None),
    ("thin_ideas", _TI.replace("def thin_ideas(lessons, ideas, least):", "def thin_ideas(lessons, ideas):"),
     "error", "arguments"),
    ("thin_ideas", _TI.replace("    return thin\n", "    answer = thin\n"), "wrong", "no-return"),
    ("thin_ideas", _TI.replace("    return thin\n", "    print(thin)\n"), "wrong", "prints"),
    ("thin_ideas", _TI + "    more = ...\n", "wrong", "dots-left"),
    ("thin_ideas", "x = 1\n", "wrong", "no-function"),
]
