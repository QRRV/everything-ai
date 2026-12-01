# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-user-centred-design: sus gives the score of the System Usability Scale for the ten answers
of one tester, with a skipped answer counted as the middle of the scale, and testers_needed gives how many test users
find a share of the usability problems of a design, by the model of Nielsen and Landauer.

Sources, read for this lesson:
- ISO 9241-210:2019, "Ergonomics of human-system interaction - Part 210: Human-centred design for interactive systems",
  second edition, 2019-07, read in the free sample of the standard (iTeh): "Human-centred design is an approach to
  interactive systems development that aims to make systems usable and useful by focusing on the users, their needs and
  requirements, and by applying human factors/ergonomics, and usability knowledge and techniques." (Introduction); the
  principles of 5.1: "the design is based upon an explicit understanding of users, tasks and environments", "users are
  involved throughout design and development", "the design is driven and refined by user-centred evaluation", "the
  process is iterative", "the design addresses the whole user experience" and "the design team includes
  multidisciplinary skills and perspectives".
- Gould and Lewis, "Designing for usability: key principles and what designers think", Communications of the ACM 28(3):
  300-311, 1985, read in the abstract (cacm.acm.org): "early and continual focus on users", "empirical measurement of
  usage", and "iterative design whereby the system (simulated, prototype, and real) is modified, tested, modified again,
  tested again".
- Cooper, The Inmates Are Running the Asylum, Sams, 1999, p. 124, read as quoted in lecture slides of Saarland
  University (Goal-Directed Design, Personas): "Personas are not real people, but they represent them throughout the
  design process." and "They are hypothetical archetypes of actual users."; Pruitt and Grudin, "Personas: Practice and
  Theory", DUX 2003, DOI 10.1145/997078.997089, read in the PDF on microsoft.com: "their greatest value is in providing
  a shared basis for communication."; on early failed attempts at personas: "either they were obviously designed by
  committee (not based on data) or the relationship to data was not clear."
- Kelley, "An iterative design methodology for user-friendly natural language office information applications", ACM
  Transactions on Office Information Systems 2(1): 26-41, 1984, DOI 10.1145/357417.357420, read in the PDF of a course
  of the University of Waterloo, with the author at the IBM Thomas J. Watson Research Center: "Central to the
  methodology is an experimental simulation which I call the OZ paradigm, in which experimental participants are given
  the impression that they are interacting with a program that understands English as well as another human would." (p.
  27); "The experimenter surreptitiously intercepts communications between participant and program, supplying answers
  and new inputs as needed." (p. 27); "Fifteen participants used the program, and the experimenter intervened as
  necessary to keep the dialog flowing." (p. 28); "the experimenter was phased out of the communications loop" (p. 28).
- Dahlbäck, Jönsson and Ahrenberg, "Wizard of Oz studies: why and how", IUI 1993, read in the PDF on media.mit.edu:
  "subjects are told that they are interacting with a computer system through a natural-language interface" and "Instead
  the interaction is mediated by a human operator, the wizard" (p. 194); in the preprint on ida.liu.se: "a debriefing
  session afterwards, explaining what you have done and why you found it necessary to do so" (p. 21).
- Brooke, "SUS: A Retrospective", Journal of Usability Studies 8(2): 29-40, 2013, read on uxpa.org: Brooke built SUS "at
  Digital Equipment Co. Ltd (DEC; where I developed SUS)"; "So, in 1986, I made SUS freely available to a number of
  colleagues"; "We assembled a pool of 50 potential questionnaire statements."; "We selected 10 statements from the
  original pool;"; "We alternated the items in order to avoid response biases,"; "For items 1, 3, 5, 7, and 9 (the
  positively worded items) the score contribution is the scale position minus 1."; "For items 2, 4, 6, 8, and 10 (the
  negatively worded items), the contribution is 5 minus the scale position."; "You then multiply the sum of the scores
  by 2.5 to obtain the overall value of SUS."; the 0 to 100 "was a marketing strategy within DEC, rather than anything
  scientific."; "SUS scores are not percentages, despite returning a value between 0 and 100." The ten statements, as
  Brooke (1996) gives them, read on Wikipedia (System usability scale) and in the HRI scale database of George Mason
  University.
- Sauro, "10 Things to Know About the System Usability Scale (SUS)", MeasuringU, 18 June 2013: "When looking at scores
  from 500 products, we found the average SUS score to be a 68."; "Eleven percent of researchers mis-scored the SUS,
  because they forgot to reverse the even items."
- Bangor, Kortum and Miller, "Determining What Individual SUS Scores Mean: Adding an Adjective Rating Scale", Journal of
  Usability Studies 4(3): 114-123, 2009, read in the PDF on uxpajournal.org: 3463 surveys, mean 69.5 (Table 1); "The
  overall mean of about 70 has remained constant for some time now." (p. 117).
- Nielsen and Landauer, "A mathematical model of the finding of usability problems", INTERCHI 1993, pp. 206-213, DOI
  10.1145/169059.169166, read in a scan for a course of Northeastern University: Found(i) = N(1 - (1 - lambda)^i), with
  lambda "the probability of finding the average usability problem when running a single, average subject" (p. 208); 11
  studies, and the mean values "N=41" and lambda = .31 (p. 211).
- Nielsen, "Why You Only Need to Test with 5 Users", Nielsen Norman Group, 18 March 2000: "The typical value of L is
  31%, averaged across a large number of projects we studied."; "zero users give zero insights"; "After the fifth user,
  you are wasting your time by observing the same findings repeatedly but not learning much new."; "you need to test
  with at least 15 users to discover all the usability problems in the design."; "As you add more and more users, you
  learn less and less because you will keep seeing the same things again and again."; "You need to test additional users
  when a website has several highly distinct groups of users."; "Spend this budget on 3 studies with 5 users each!";
  "After the first study with five participants has found 85% of the usability problems, you will want to fix these
  problems in a redesign." The formula gives 1 - 0.69 ** 5 = 0.844 for five users, which Nielsen rounds to 85%.

The library chatbot with its six testers, their answers, the rule for a skipped answer, the worked example and the
team of Exercise 3 are made up by the course; the numbers of the studies are theirs. The quick checks lean on
hai-conversation-design (fallback strategies) and stats-describe (mean and median). The learner's numbers in the
pictures go through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-user-centred-design"
LANGS = ("en", "nl")

# ======== the course's own functions and the made-up data ================================================================

def sus(answers):
    """The score of the System Usability Scale for the ten answers of one tester, each from 1 (strongly disagree) to 5
    (strongly agree): the odd statements, which are positive, count the answer minus 1, the even statements, which are
    negative, count 5 minus the answer, and the sum times 2.5 gives a score from 0 to 100. The made-up app saves a
    skipped statement as 0, and the course counts it as 3, the middle of the scale."""
    total = 0
    for i in range(10):
        answer = answers[i]
        if answer == 0:
            answer = 3
        if i in [0, 2, 4, 6, 8]:
            total = total + answer - 1
        else:
            total = total + 5 - answer
    return total * 2.5


def testers_needed(rate, goal):
    """How many test users find at least the share goal of the usability problems of a design, when one test user
    finds the share rate of them: by the model of Nielsen and Landauer (1993), n users find 1 - (1 - rate) ** n."""
    n = 0
    share = 0
    while share < goal:
        n = n + 1
        share = 1 - (1 - rate) ** n
    return n


# The ten statements of the System Usability Scale, as Brooke (1996) gives them; odd ones are positive, even ones
# negative.
STATEMENTS = [
    "I think that I would like to use this system frequently.",
    "I found the system unnecessarily complex.",
    "I thought the system was easy to use.",
    "I think that I would need the support of a technical person to be able to use this system.",
    "I found the various functions in this system were well integrated.",
    "I thought there was too much inconsistency in this system.",
    "I would imagine that most people would learn to use this system very quickly.",
    "I found the system very cumbersome to use.",
    "I felt very confident using the system.",
    "I needed to learn a lot of things before I could get going with this system.",
]

# Six made-up testers of a made-up chatbot of a town library, each with ten answers; tester e skipped statements 3
# and 8, which the made-up app saves as 0.
TESTERS = {
    "a": [4, 2, 4, 2, 4, 1, 5, 2, 4, 2],
    "b": [5, 1, 4, 1, 5, 2, 5, 1, 5, 1],
    "c": [3, 3, 3, 4, 3, 3, 4, 3, 3, 3],
    "d": [2, 4, 2, 5, 3, 4, 2, 4, 2, 5],
    "e": [4, 2, 0, 2, 4, 2, 4, 0, 4, 2],
    "f": [4, 3, 4, 2, 3, 2, 4, 3, 4, 2],
}
AVERAGE = 68   # the average SUS score of 500 products in the data of Sauro (2013)

RATE = 0.31   # the share of the problems that one test user finds, on average over 11 studies (Nielsen and Landauer)
GOALS = [0.5, 0.75, 0.8, 0.9, 0.95, 0.99]   # the shares found that the picture of Exercise 2 asks for

# The numbers of the studies, as the sources give them.
STUDY = {"statements": 10, "pool": 50, "free": 1986, "products": 500, "average": 68, "misscored": 11,
         "surveys": 3463, "mean_bangor": 69.5, "studies": 11, "problems": 41, "rate": 0.31, "five": 85, "all": 15,
         "kelley_users": 15, "kelley_final": 6, "year_kelley": 1984, "year_cooper": 1999}


def _example_curve() -> list:
    """The worked example: the share found by 1 to 5 test users, rounded to three decimals."""
    rows = []
    rate = 0.31
    n = 1
    while n <= 5:
        share = 1 - (1 - rate) ** n
        rows.append((n, round(share, 3)))
        n = n + 1
    return rows


def _median(values: list) -> float:
    s = sorted(values)
    k = len(s) // 2
    return s[k] if len(s) % 2 else (s[k - 1] + s[k]) / 2


def numbers() -> dict:
    """The numbers the text uses."""
    scores = {k: sus(v) for k, v in TESTERS.items()}
    values = list(scores.values())
    needed = {g: testers_needed(RATE, g) for g in GOALS}
    return {
        "scores": scores,
        "mean": round(sum(values) / len(values), 1),
        "median": _median(values),
        "above": sum(1 for v in values if v > AVERAGE),
        "below": sum(1 for v in values if v < AVERAGE),
        "lowest": min(scores, key=scores.get),
        "highest": max(scores, key=scores.get),
        "needed": needed,
        "five": round(1 - (1 - RATE) ** 5, 3),
        "fifteen": round(1 - (1 - RATE) ** 15, 3),
        "example": _example_curve(),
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
        "title": "Designing with users, round after round",
        "caption": "human-centered design for a made-up library chatbot",
        "kind": {"users": "1  users and their context", "needs": "2  what they need", "prototype": "3  a prototype",
                 "test": "4  a test with users"},
        "says": {"users": "personas, scenarios", "needs": "tasks and goals", "prototype": "Wizard of Oz",
                 "test": "usability test, SUS"},
        "again": "again, until it works",
        "alt": "A diagram in ink of four steps in a circle, for a made-up library chatbot. 1, users and their context: "
               "personas and scenarios. An arrow goes to 2, what they need: tasks and goals. An arrow goes to 3, a "
               "prototype: Wizard of Oz. An arrow goes to 4, a test with users: a usability test and the SUS. An "
               "arrow goes back to 1. In the middle: again, until it works.",
    },
    "nl": {
        "title": "Ontwerpen met gebruikers, ronde na ronde",
        "caption": "human-centered design voor een verzonnen bibliotheekchatbot",
        "kind": {"users": "1  gebruikers en de context", "needs": "2  wat gebruikers nodig hebben",
                 "prototype": "3  een prototype", "test": "4  een test met gebruikers"},
        "says": {"users": "persona's, scenario's", "needs": "taken en doelen", "prototype": "Wizard of Oz",
                 "test": "usabilitytest, SUS"},
        "again": "opnieuw, tot het werkt",
        "alt": "Een schema in inkt van vier stappen in een kring, voor een verzonnen bibliotheekchatbot. 1, gebruikers "
               "en de context: persona's en scenario's. Een pijl gaat naar 2, wat gebruikers nodig hebben: taken en "
               "doelen. Een pijl gaat naar 3, een prototype: Wizard of Oz. Een pijl gaat naar 4, een test met "
               "gebruikers: een usabilitytest en de SUS. Een pijl gaat terug naar 1. In het midden: opnieuw, tot het "
               "werkt.",
    },
}


def _polygon(points: list, fill: str, stroke: str = "none") -> str:
    xy = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{xy}" style="fill:{fill};stroke:{stroke};stroke-width:1"/>'


def _arrow(x1: float, y1: float, x2: float, y2: float, tone: str) -> list:
    """A line from (x1, y1) to (x2, y2) with a small filled head at the end."""
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy) or 1.0
    ux, uy = dx / n, dy / n
    bx, by = x2 - 5 * ux, y2 - 5 * uy
    return [_line(x1, y1, bx, by, tone, 1.1),
            _polygon([(x2, y2), (bx - 2.6 * uy, by + 2.6 * ux), (bx + 2.6 * uy, by - 2.6 * ux)], tone)]


def _box(x: float, y: float, w: float, kind: str, says: str, strong: bool) -> list:
    ink, ink2, page, inset = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-page)", "var(--ea-inset)"
    return [_rect(x, y, w, 28, inset if strong else page, ink, rx=4), _t(x + 6, y + 10, kind, 6.3, 700, ink2),
            _t(x + 6, y + 22, says, 7.4, 600, ink)]


def idea_picture(lang: str) -> str:
    """In ink: four steps of human-centered design in a circle, with the methods of this lesson in each step."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    parts = [_t(8, 14, w["title"], 8.5, 700, ink), _t(8, 25, w["caption"], 6.5, 600, ink2)]
    parts += _box(10, 36, 140, w["kind"]["users"], w["says"]["users"], False)
    parts += _box(180, 36, 140, w["kind"]["needs"], w["says"]["needs"], False)
    parts += _box(180, 112, 140, w["kind"]["prototype"], w["says"]["prototype"], True)
    parts += _box(10, 112, 140, w["kind"]["test"], w["says"]["test"], True)
    parts += _arrow(150, 50, 179, 50, ink) + _arrow(250, 64, 250, 111, ink)
    parts += _arrow(180, 126, 151, 126, ink) + _arrow(80, 112, 80, 65, ink)
    parts.append(_t(165, 92, w["again"], 6.8, 600, ink2, "middle"))
    return _svg(150, w["alt"], parts)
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
        "sus": {
            "title": "Your sus() on six testers",
            "intro": "Six made-up testers of a made-up library chatbot, with their ten answers. The bar is the score "
                     "that your `sus` gives, and the line marks 68, the average that Sauro found across 500 products.",
            "none": "Your `sus` does not give a number for each tester yet, so there is nothing to draw.",
            "right": "Right: tester b gives the highest score, 95, and tester d the lowest, 22.5. Three testers score "
                     "above 68 and three below, the mean of the six is 64.2, and the median 68.75. Whom would you ask "
                     "first what went wrong?",
            "same": "Your scores count the even statements like the odd ones. Sauro found that 11% of researchers "
                    "made this mistake. In which direction do the even statements point?",
            "skipped": "Right for the testers who answered every statement, but not for tester e, who skipped two. "
                       "What does a skipped statement count as?",
            "odd": "Some of your scores lie outside 0 to 100. What is the least and the most that one statement can "
                   "add?",
            "off": "Your scores differ from those of the course for some testers. What does an even statement add?",
            "elsewhere": "Right for the six testers, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "testers_needed": {
            "title": "Your testers_needed() for six goals",
            "intro": "One test user finds 31% of the problems, as in the studies of Nielsen and Landauer. The curve "
                     "is the share that 0 to 16 users find, and each dot is the number of users that your function "
                     "gives for a goal.",
            "none": "Your `testers_needed` does not give a number for each goal yet, so there is nothing to draw.",
            "right": "Right: 5 users find 84% of the problems, and the last percents cost the most users: 13 for "
                     "99%. Why would Nielsen test three times with five users, instead of once with fifteen?",
            "five": "Your function gives 5 users for every goal. Five users find about 85%: how many does a goal "
                    "of 99% take?",
            "never": "Your function gives 0 users for every goal, so the loop never runs. As long as what is true "
                     "should the loop go on?",
            "odd": "Some of your numbers are not a whole number of users from 0 up. What does `n` count?",
            "off": "Your numbers differ from those of the course for some goals. When should the loop stop?",
            "elsewhere": "Right for the six goals, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "tester": "tester {k}",
        "average": "average {a}",
        "yours": {"sus": "your sus()", "testers_needed": "your testers_needed()"},
        "course": "course",
        "users": "users",
        "found": "found",
        "alt_sus": "your sus gives: {rows}",
        "alt_testers": "your testers_needed gives: {rows}",
        "nothing": "nothing",
    },
    "nl": {
        "sus": {
            "title": "Je sus() op zes testers",
            "intro": "Zes verzonnen testers van een verzonnen bibliotheekchatbot, elk met tien antwoorden. De balk is "
                     "de score die je `sus` geeft, en de lijn staat bij 68, het gemiddelde dat Sauro vond over 500 "
                     "producten.",
            "none": "Je `sus` geeft nog geen getal voor elke tester, dus er is niets te tekenen.",
            "right": "Goed: tester b geeft de hoogste score, 95, en tester d de laagste, 22,5. Drie testers scoren "
                     "boven 68 en drie eronder, het gemiddelde van de zes is 64,2, en de mediaan 68,75. Wie zou je "
                     "als eerste vragen wat er misging?",
            "same": "Je scores tellen de even stellingen net als de oneven stellingen. Sauro zag 11% van de "
                    "onderzoekers deze fout maken. Welke kant wijzen de even stellingen op?",
            "skipped": "Goed voor de testers die elke stelling beantwoordden, maar niet voor tester e: tester e "
                       "sloeg twee stellingen over. Wat telt een overgeslagen stelling?",
            "odd": "Sommige scores liggen buiten 0 tot 100. Wat kan één stelling minstens en hoogstens bijdragen?",
            "off": "Je scores wijken voor sommige testers af van de scores van de course. Wat telt een even "
                   "stelling?",
            "elsewhere": "Goed voor de zes testers, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "testers_needed": {
            "title": "Je testers_needed() voor zes doelen",
            "intro": "Eén testgebruiker vindt 31% van de problemen, zoals in de studies van Nielsen en Landauer. De "
                     "curve is het deel dat 0 tot 16 gebruikers vinden, en elke stip is het aantal gebruikers dat je "
                     "functie voor een doel geeft.",
            "none": "Je `testers_needed` geeft nog geen getal voor elk doel, dus er is niets te tekenen.",
            "right": "Goed: 5 gebruikers vinden 84% van de problemen, en de laatste procenten kosten de meeste "
                     "gebruikers: 13 voor 99%. Waarom zou Nielsen drie keer met vijf gebruikers testen, in plaats van "
                     "één keer met vijftien?",
            "five": "Je functie geeft 5 gebruikers voor elk doel. Vijf gebruikers vinden ongeveer 85%: hoeveel "
                    "gebruikers kost een doel van 99%?",
            "never": "Je functie geeft 0 gebruikers voor elk doel, dus de loop draait nooit. Wat moet waar zijn, "
                     "zolang de loop doorgaat?",
            "odd": "Sommige getallen zijn geen heel aantal gebruikers vanaf 0. Wat telt `n`?",
            "off": "Je getallen wijken voor sommige doelen af van de getallen van de course. Wanneer moet de loop "
                   "stoppen?",
            "elsewhere": "Goed voor de zes doelen, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "tester": "tester {k}",
        "average": "gemiddeld {a}",
        "yours": {"sus": "je sus()", "testers_needed": "je testers_needed()"},
        "course": "course",
        "users": "gebruikers",
        "found": "gevonden",
        "alt_sus": "je sus geeft: {rows}",
        "alt_testers": "je testers_needed geeft: {rows}",
        "nothing": "niets",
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


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: 82.5, 50 and 1e+20, with a decimal comma in Dutch."""
    text_ = f"{v:.6g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _sus_with(answers: list, even) -> float:
    """The score of the ten answers with even(answer) as what an even statement adds: for a known mistake."""
    total = 0
    for i in range(10):
        answer = 3 if answers[i] == 0 else answers[i]
        total = total + (answer - 1 if i in [0, 2, 4, 6, 8] else even(answer))
    return total * 2.5


_BAR_X, _BAR_W = 128.0, 170.0   # where the bars of Exercise 1 start, and how wide 100 points are


def sus_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["sus"]
    fn = _fn(seen)
    args = {key: (answers,) for key, answers in TESTERS.items()}
    got = _STOPPED if fn is None else _call(_numbers_of(fn, args))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {key: sus(*a) for key, a in args.items()}

    def near(a, b):
        return abs(a - b) < 1e-9

    off = any(not near(got[k], want[k]) for k in TESTERS)
    odd = any(v < 0 or v > 100 for v in got.values())
    same = off and all(near(got[k], _sus_with(v, lambda a: a - 1)) for k, v in TESTERS.items())
    skipped = off and all(near(got[k], want[k]) for k, v in TESTERS.items() if 0 not in v)
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["sus"], 6.3, 700, loss if off else pred, "end")]
    for v in (0, 50, 100):
        parts.append(_t(_BAR_X + _BAR_W * v / 100, 22, str(v), 5.8, 600, ink2, "middle"))
    x68 = _BAR_X + _BAR_W * AVERAGE / 100
    parts.append(_t(x68, 14, words_["average"].format(a=AVERAGE), 5.8, 600, ink2, "middle"))
    y, rows = 28.0, []
    for k, answers in TESTERS.items():
        mine, should = got[k], want[k]
        differs = not near(mine, should)
        parts += [_t(8, y + 8, words_["tester"].format(k=k), 6.5, 700, ink),
                  _t(46, y + 8, " ".join(str(a) for a in answers), 6.0, 600, ink2, font=_MONO)]
        width = _BAR_W * min(max(mine, 0), 100) / 100
        tone = loss if differs else pred
        parts.append(_rect(_BAR_X, y + 1, width, 9, tone, rx=1))
        parts.append(_t(_BAR_X + width + 3, y + 8.4, _num(mine, lang), 6.3, 700, tone))
        if differs:
            course_w = _BAR_W * should / 100
            parts += [_rect(_BAR_X, y + 13.5, course_w, 8, "none", ink, "2 1.5", rx=1),
                      _t(_BAR_X + course_w + 3, y + 20, f'{words_["course"]}: {_num(should, lang)}', 5.8, 600, ink2)]
        rows.append(f'{words_["tester"].format(k=k)}: {_num(mine, lang)}')
        y += 26 if differs else 15
    parts.insert(1, _line(x68, 17, x68, y, ink3, 0.8))
    alt = words_["alt_sus"].format(rows="; ".join(rows))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["same"], _LOSS_UI) if same else
            _note(w["skipped"], _LOSS_UI) if skipped else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, sus) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 4, alt, parts) + note, alt=w["title"])


_CX, _CW, _CY, _CH = 34.0, 280.0, 132.0, 96.0   # the chart of Exercise 2: left, width, bottom and height
_MAX_USERS = 16


def _share(n: int) -> float:
    return 1 - (1 - RATE) ** n


def _at(n: float, share: float) -> tuple:
    return _CX + _CW * n / _MAX_USERS, _CY - _CH * share


def testers_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["testers_needed"]
    fn = _fn(seen)
    args = {goal: (RATE, goal) for goal in GOALS}
    got = _STOPPED if fn is None else _call(_numbers_of(fn, args))
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {goal: testers_needed(*a) for goal, a in args.items()}
    off = any(got[g] != want[g] for g in GOALS)
    odd = any(v != int(v) or v < 0 for v in got.values())
    five = off and all(v == 5 for v in got.values())
    never = off and all(v == 0 for v in got.values())
    pred, loss, ink, ink2, ink3, page = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                         "var(--ea-ink-3)", "var(--ea-page)")
    parts = [_t(322, 10, words_["yours"]["testers_needed"], 6.3, 700, loss if off else pred, "end"),
             _line(_CX, _CY, _CX + _CW, _CY, ink3, 0.8), _line(_CX, _CY, _CX, _CY - _CH, ink3, 0.8)]
    for v in (0, 50, 100):
        parts.append(_t(_CX - 4, _CY - _CH * v / 100 + 2, f"{v}%", 5.8, 600, ink2, "end"))
    for n in (0, 4, 8, 12, 16):
        parts.append(_t(_at(n, 0)[0], _CY + 9, str(n), 5.8, 600, ink2, "middle"))
    parts.append(_t(_CX + _CW, _CY + 18, words_["users"], 6.0, 600, ink2, "end"))
    parts.append(_t(_CX + 4, _CY - _CH - 4, words_["found"], 6.0, 600, ink2))
    for n in range(_MAX_USERS):
        (x1, y1), (x2, y2) = _at(n, _share(n)), _at(n + 1, _share(n + 1))
        parts.append(_line(x1, y1, x2, y2, ink2, 1.1))
    for g in GOALS:
        mine, should = got[g], want[g]
        good = mine == should
        if not good and mine == int(mine) and 0 <= should <= _MAX_USERS:
            x, y_ = _at(should, _share(should))
            parts.append(f'<circle cx="{x:.1f}" cy="{y_:.1f}" r="4.2" style="fill:none;stroke:{ink};'
                         f'stroke-width:1;stroke-dasharray:2 1.5"/>')
        if mine == int(mine) and 0 <= mine:
            shown = min(mine, _MAX_USERS)
            x, y_ = _at(shown, _share(shown))
            parts.append(f'<circle cx="{x:.1f}" cy="{y_:.1f}" r="2.6" style="fill:{pred if good else loss}"/>')
    y = _CY + 26
    chip_w = 48.0
    for j, g in enumerate(GOALS):
        x = 8 + (chip_w + 4) * j
        mine, should = got[g], want[g]
        good = mine == should
        parts += [_rect(x, y, chip_w, 11, pred if good else loss, rx=2),
                  _t(x + chip_w / 2, y + 8, f"{round(g * 100)}%: {_num(mine, lang)}", 6.0, 700, page, "middle")]
        if not good:
            parts += [_rect(x + 0.5, y + 14, chip_w - 1, 10, "none", ink, "2 1.5", rx=2),
                      _t(x + chip_w / 2, y + 21.4, f'{words_["course"]}: {should}', 5.6, 600, ink2, "middle")]
    height = y + (28 if off else 15)
    rows = "; ".join(f"{round(g * 100)}%: {_num(got[g], lang)}" for g in GOALS)
    alt = words_["alt_testers"].format(rows=rows)
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["five"], _LOSS_UI) if five else
            _note(w["never"], _LOSS_UI) if never else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, testers_needed) else _note(w["right"]))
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


# ======== the exercises ===================================================================================================

def _shown(v) -> str:
    """A value in a check message: a list or text as the lesson writes code, and anything else as Python writes it."""
    if type(v) in (dict, list, str):
        return check._as_code(v)
    return check._as_python(v)


# exercise 1: sus, the score of the System Usability Scale for the ten answers of one tester
def _sus(fill: str) -> str:
    return ('def sus(answers):\n    total = 0\n    for i in range(10):\n        answer = answers[i]\n'
            '        if answer == 0:\n            answer = 3\n        if i in [0, 2, 4, 6, 8]:\n'
            '            total = total + answer - 1\n        else:\n'
            f'            total = total + {fill}\n    return total * 2.5\n')


_SUS_START = _sus("...")
_SUS = _sus("5 - answer")
_SUS_SAME = _sus("answer - 1")
_SUS_FLIPPED = _sus("answer - 5")
_SUS_FOUR = _sus("4 - answer")
_SUS_RAW = _sus("5 - answers[i]")


# exercise 2: testers_needed, how many test users find a share of the problems
def _tn(fill: str) -> str:
    return ("def testers_needed(rate, goal):\n    n = 0\n    share = 0\n"
            f"    while {fill}:\n        n = n + 1\n        share = 1 - (1 - rate) ** n\n    return n\n")


_TN_START = _tn("...")
_TN = _tn("share < goal")
_TN_FIVE = _tn("n < 5")
_TN_NEVER = _tn("share > goal")
_TN_COUNT = _tn("n < goal")
_TN_AT = _tn("share <= goal")

# In the visible cases of sus, every tester answered every statement, so that a function that counts the even
# statements from answers[i] gives the same; the hidden cases have skipped statements, saved as 0, among them tester e.
# In the visible cases of testers_needed, no number of users finds the goal exactly, so that "at most the goal" gives
# the same; the hidden cases have rates for which two users find exactly the goal, and a goal of 0.
_SUS_VISIBLE = [([4, 2, 4, 1, 5, 2, 4, 2, 4, 1],), ([5, 1, 5, 1, 5, 1, 5, 1, 5, 1],), ([2, 4, 3, 4, 2, 5, 3, 3, 2, 4],)]
_TN_VISIBLE = [(0.31, 0.6), (0.12, 0.5), (0.58, 0.95)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "sus": FunctionBox(
        name="sus",
        function="sus",
        start=_SUS_START,
        solution=_SUS,
        visible=_SUS_VISIBLE,
        hidden=[(v,) for v in TESTERS.values()] + [
            ([0] * 10,), ([1] * 10,), ([5] * 10,), ([3, 0, 3, 0, 3, 0, 3, 0, 3, 0],),
            ([5, 0, 5, 1, 5, 1, 5, 1, 5, 1],), ([1, 5, 1, 5, 1, 5, 1, 5, 1, 5],)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=sus_picture,
        mistakes=[
            Mistake("same", wrong=_SUS_SAME,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the even statements "
                       "like the odd ones. In which direction do the even statements point, such as \"I found the "
                       "system unnecessarily complex\"?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de even stellingen net als "
                       "de oneven stellingen. Welke kant wijzen de even stellingen op, zoals: ik vond het systeem "
                       "onnodig ingewikkeld?"),
            Mistake("flipped", wrong=_SUS_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: an even statement takes points off "
                       "instead of adding 0 to 4. What should a 1, strongly disagree, add for a negative statement?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: een even stelling haalt punten weg, in "
                       "plaats van 0 tot 4 op te tellen. Wat moet een 1, helemaal oneens, opleveren bij een negatieve "
                       "stelling?"),
            Mistake("four", wrong=_SUS_FOUR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: an even statement adds at most 3 now. "
                       "What should a 1, strongly disagree, add for a negative statement?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: een even stelling levert nu hoogstens 3 "
                       "op. Wat moet een 1, helemaal oneens, opleveren bij een negatieve stelling?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what an even statement adds to `total`.",
                      "nl": "Vervang de `...` door wat een even stelling bij `total` optelt."},
            "arguments": _args_text("answers", {"en": "a list of ten answers", "nl": "een lijst van tien antwoorden"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does an even statement add 4 for a "
                            "1, and 0 for a 5?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Levert een even stelling 4 op bij een "
                            "1, en 0 bij een 5?"},
            "almost": {"en": "Right for the cases the check shows first, in which the tester answered every "
                             "statement. But `{call}` gives `{got}`, and it should give `{want}`. Does your line use "
                             "the answer after a skipped statement became 3?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de tester elke stelling "
                             "beantwoordde. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gebruikt je regel "
                             "het antwoord nadat een overgeslagen stelling 3 werd?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which testers score above the average of 68?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke testers scoren boven het "
                              "gemiddelde van 68?"},
        },
    ),
    "testers_needed": FunctionBox(
        name="testers_needed",
        function="testers_needed",
        start=_TN_START,
        solution=_TN,
        visible=_TN_VISIBLE,
        hidden=[(RATE, g) for g in GOALS] + [
            (0.5, 0.75), (0.5, 0.5), (0.31, 0), (0.75, 0.9375), (0.12, 0.8), (0.58, 0.8), (0.31, 0.85)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=testers_picture,
        mistakes=[
            Mistake("five", wrong=_TN_FIVE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function always takes five users. "
                       "Which share do five users find with this `rate`, and is that enough for `goal`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie neemt altijd vijf gebruikers. "
                       "Welk deel vinden vijf gebruikers met deze `rate`, en is dat genoeg voor `goal`?"),
            Mistake("never", wrong=_TN_NEVER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your loop does not run, since `share` "
                       "starts at 0. As long as what is true should the loop add a user?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je loop draait niet, want `share` begint "
                       "bij 0. Wat moet waar zijn, zolang de loop een gebruiker toevoegt?"),
            Mistake("count", wrong=_TN_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test compares `n`, a number of "
                       "users, with `goal`, a share from 0 to 1. Which name holds the share found so far?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test vergelijkt `n`, een aantal "
                       "gebruikers, met `goal`, een deel van 0 tot 1. Welke naam bevat het deel dat al gevonden is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that keeps the loop going.",
                      "nl": "Vervang de `...` door de test die de loop laat doorgaan."},
            "arguments": _args_text("rate, goal", {"en": "a share per user and a goal",
                                                   "nl": "een deel per gebruiker en een doel"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does the loop add a user as long as "
                            "the share found is below the goal?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Voegt de loop een gebruiker toe "
                            "zolang het gevonden deel onder het doel ligt?"},
            "almost": {"en": "Right for the cases the check shows first, in which no number of users finds exactly "
                             "the goal. But `{call}` gives `{got}`, and it should give `{want}`. Should the loop go on "
                             "when the share found is exactly the goal?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen aantal gebruikers "
                             "precies het doel vindt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Moet de "
                             "loop doorgaan als het gevonden deel precies het doel is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many users does each step of 5% cost "
                              "near the top?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel gebruikers kost elke stap van 5% "
                              "bij de top?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["sus", "testers_needed", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("sus", _SUS_START, "empty", None),
    ("sus", "", "empty", None),
    ("sus", _SUS, "correct", None),
    ("sus", _sus("-answer + 5"), "correct", None),
    ("sus", _sus("4 - (answer - 1)"), "correct", None),
    ("sus", _sus("(5 - answer)"), "correct", None),
    ("sus", _SUS_SAME, "wrong", "same"),
    ("sus", _sus("(answer - 1)"), "wrong", "same"),
    ("sus", _SUS_FLIPPED, "wrong", "flipped"),
    ("sus", _sus("-(5 - answer)"), "wrong", "flipped"),
    ("sus", _SUS_FOUR, "wrong", "four"),
    ("sus", _sus("-answer + 4"), "wrong", "four"),
    ("sus", _SUS_RAW, "almost", None),
    ("sus", _sus("-answers[i] + 5"), "almost", None),
    ("sus", _sus("answer"), "wrong", None),
    ("sus", _sus("5 - answer)"), "error", None),
    ("sus", _SUS.replace("def sus(answers):", "def sus():"), "error", "arguments"),
    ("sus", _SUS.replace("    return total * 2.5\n", "    if total == -1:\n        return total * 2.5\n"), "wrong",
     "unreached"),
    ("sus", _SUS.replace("    return total * 2.5", "    score = total * 2.5"), "wrong", "no-return"),
    ("sus", _SUS.replace("    return total * 2.5", "    print(total * 2.5)"), "wrong", "prints"),
    ("sus", _SUS.replace("    return total * 2.5", "    more = ...\n    return total * 2.5"), "wrong", "dots-left"),
    ("sus", "x = 1\n", "wrong", "no-function"),
    ("testers_needed", _TN_START, "empty", None),
    ("testers_needed", "", "empty", None),
    ("testers_needed", _TN, "correct", None),
    ("testers_needed", _tn("goal > share"), "correct", None),
    ("testers_needed", _tn("not share >= goal"), "correct", None),
    ("testers_needed", _tn("share - goal < 0"), "correct", None),
    ("testers_needed", _TN_FIVE, "wrong", "five"),
    ("testers_needed", _tn("n <= 4"), "wrong", "five"),
    ("testers_needed", _TN_NEVER, "wrong", "never"),
    ("testers_needed", _tn("goal < share"), "wrong", "never"),
    ("testers_needed", _TN_COUNT, "wrong", "count"),
    ("testers_needed", _tn("goal > n"), "wrong", "count"),
    ("testers_needed", _TN_AT, "almost", None),
    ("testers_needed", _tn("goal >= share"), "almost", None),
    ("testers_needed", _tn("n < 3"), "wrong", None),
    ("testers_needed", _tn("share < goal)"), "error", None),
    ("testers_needed", _TN.replace("def testers_needed(rate, goal):", "def testers_needed(rate):"), "error",
     "arguments"),
    ("testers_needed", _TN.replace("    return n\n", "    if n == -1:\n        return n\n"), "wrong", "unreached"),
    ("testers_needed", _TN.replace("    return n", "    users = n"), "wrong", "no-return"),
    ("testers_needed", _TN.replace("    return n", "    print(n)"), "wrong", "prints"),
    ("testers_needed", _TN.replace("    return n", "    more = ...\n    return n"), "wrong", "dots-left"),
    ("testers_needed", "x = 1\n", "wrong", "no-function"),
]
