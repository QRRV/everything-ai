"""Checks of the lesson hai-project-user-test, the first step of the project society: the learner describes an AI
application as a dictionary, application, with the tasks for a test with people, and writes success_rate (the share
of the attempts at one task that succeeded) and task_time (the median time of the attempts at one task that
succeeded). All three go into the project, as society/application.py, society/success.py and society/timing.py; the
second step of the project, in the module recht, takes the same application through the AI Act and the GDPR.

Sources, read for this lesson:
- ISO 9241-11:2018, "Ergonomics of human-system interaction - Part 11: Usability: Definitions and concepts", second
  edition, 2018-03, read in its abstract on iso.org: "ISO 9241-11:2018 provides a framework for understanding the
  concept of usability", and it "explains that usability is an outcome of use". The definition of the first edition,
  ISO 9241-11:1998, read as quoted by Maximilian Speicher, "What is Usability? A Characterization based on ISO 9241-11
  and ISO/IEC 25010", arXiv:1502.06792 (version 2, 2022): "The extent to which a product can be used by specified
  users to achieve specified goals with effectiveness, efficiency and satisfaction in a specified context of use."
- Jakob Nielsen, "Success Rate: The Simplest Usability Metric", Nielsen Norman Group, 17 February 2001: the success
  rate is "the percentage of users who were able to complete a task in a study", also called "the success (or
  task-completion) rate"; "we sometimes grant partial credit for a partially successful task", with four levels from
  complete success to failure; and "we strongly recommend that you assign word labels to levels of success instead of
  numbering them".
- Jeff Sauro, "What Is A Good Task-Completion Rate?", MeasuringU, 21 March 2011: "An analysis of almost 1200 usability
  tasks shows that the average task-completion rate is 78%."; "In total I have data from 1189 tasks"; "The data comes
  from 115 usability tests from 3472 users across over a dozen organizations."
- Jeff Sauro and James R. Lewis, "Average Task Times in Usability Tests: What to Report?", CHI 2010, Atlanta: "The
  distribution of task time data in usability studies is positively skewed." (abstract); "This skew comes from users
  who take an unusually long time to complete the task" (introduction); "In total this provided 61 tasks from 7
  distinct usability studies" (method); "When providing an estimate of the average task time for small sample studies
  (n<25), the geometric mean is the best estimate of the center of the population" (conclusion); for more than 25
  users, "the sample median does a good job".
- The System Usability Scale and the five test users come from the lesson hai-user-centred-design, with its sources:
  Brooke for the scoring, and Sauro (2013) for the average of 68 over 500 products.

Taking the time of the attempts that succeeded only is the course's choice, for the reason the lesson gives; the
sources above do not say which attempts to time. TownBot, its five testers, their attempts and answers, the worked
example and the sentences of Exercise 4 are made up by the course. Everything that comes from the learner's code or
test and goes into a picture is shown as numbers or fixed labels, or passed through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, projects, yours
from everything_ai.check import CodeBox, FunctionBox, Mistake, run_code

LESSON = "hai-project-user-test"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================
def success_rate(attempts, task):
    """The share of the attempts at `task` that succeeded, from 0 to 1; None when nobody tried it. Each attempt is
    (task number, done, seconds)."""
    tried = 0
    succeeded = 0
    for number, done, seconds in attempts:
        if number == task:
            tried = tried + 1
            if done:
                succeeded = succeeded + 1
    if tried == 0:
        return None
    return succeeded / tried


def task_time(attempts, task):
    """The median time in seconds of the attempts at `task` that succeeded; None when none succeeded."""
    times = []
    for number, done, seconds in attempts:
        if number == task and done:
            times.append(seconds)
    if len(times) == 0:
        return None
    times.sort()
    middle = len(times) // 2
    if len(times) % 2 == 1:
        return times[middle]
    return (times[middle - 1] + times[middle]) / 2


def sus(answers):
    """The score of the System Usability Scale for the ten answers of one tester, each 1 to 5 (Brooke): an odd
    statement gives the answer minus 1, an even one 5 minus the answer, and the sum times 2.5 runs from 0 to 100."""
    total = 0
    for i, answer in enumerate(answers):
        total = total + (answer - 1 if i % 2 == 0 else 5 - answer)
    return total * 2.5


def _median(values: list) -> float:
    s = sorted(values)
    m = len(s) // 2
    return s[m] if len(s) % 2 else (s[m - 1] + s[m]) / 2


# The course's example: TownBot, a made-up chatbot on the website of a town. The same text is the solution of
# Exercise 1, so that a learner who opens the solution sees it as code.
APPLICATION = {
    "name": "TownBot",
    "purpose": "answers questions about waste collection and permits on the website of a town",
    "users": "people who live in the town, from teenagers to people in their eighties",
    "data": "the questions people type, and the postcode that some of them give",
    "decisions": "none on its own: it points people to the right form, and an official decides on a permit",
    "tasks": ["find out on which day the paper bin is emptied", "find the form for a parking permit",
              "report a broken streetlight"],
}

# Five made-up testers, each trying the three tasks of TownBot: (task, done, seconds), in the order of the testers.
# Tester 2 gives up on task 2 after 30 seconds, tester 3 on task 3 after 200 seconds, and tester 5 is slow on task 1
# and gives up on task 2 after 45 seconds.
ATTEMPTS = [
    (1, True, 35), (2, True, 95), (3, True, 70),
    (1, True, 52), (2, False, 30), (3, True, 64),
    (1, True, 41), (2, True, 160), (3, False, 200),
    (1, True, 38), (2, True, 110), (3, True, 58),
    (1, True, 120), (2, False, 45), (3, True, 81),
]
# The ten answers of each of the five testers on the System Usability Scale, after the three tasks.
SUS_ANSWERS = [
    [4, 2, 4, 2, 4, 2, 4, 2, 4, 2],
    [3, 3, 3, 2, 4, 3, 3, 3, 3, 2],
    [5, 1, 4, 2, 5, 1, 4, 1, 5, 2],
    [4, 2, 4, 1, 4, 2, 4, 2, 3, 2],
    [2, 4, 3, 3, 3, 4, 2, 4, 3, 3],
]
TASKS = (1, 2, 3)
AVERAGE_RATE = 0.78   # the average task-completion rate over 1189 tasks (Sauro 2011)
AVERAGE_SUS = 68      # the average SUS score over 500 products (Sauro 2013), as in hai-user-centred-design
EXAMPLE = 2           # the task of the worked example: the parking permit


def numbers() -> dict:
    """Every number the lesson's texts give about TownBot's test."""
    scores = [sus(a) for a in SUS_ANSWERS]
    every = {t: _median([s for n, d, s in ATTEMPTS if n == t]) for t in TASKS}
    return {
        "attempts": len(ATTEMPTS),
        "done": sum(1 for a in ATTEMPTS if a[1]),
        "rate": {t: success_rate(ATTEMPTS, t) for t in TASKS},
        "time": {t: task_time(ATTEMPTS, t) for t in TASKS},
        "every": every,
        "times": {t: sorted(s for n, d, s in ATTEMPTS if n == t and d) for t in TASKS},
        "mean_time_1": sum(s for n, d, s in ATTEMPTS if n == 1) / 5,
        "sus": scores,
        "sus_mean": sum(scores) / len(scores),
        "sus_median": _median(scores),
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
        "title": "Three things to measure in a test with people",
        "caption": "the same tasks, seen in three ways",
        "kinds": [("effectiveness", "did the tester finish the task?"), ("efficiency", "how long did it take?"),
                  ("satisfaction", "how did it feel afterwards?")],
        "median": "median",
        "statements": "10 statements",
        "alt": "Three panels. Effectiveness: five marks in a row, four checks and one cross, one per tester. "
               "Efficiency: five dots on a time line, one far to the right, with a tick at the median. Satisfaction: "
               "three rows of five circles with one filled in each row, the start of a list of 10 statements.",
    },
    "nl": {
        "title": "Drie dingen om te meten in een test met mensen",
        "caption": "dezelfde taken, op drie manieren bekeken",
        "kinds": [("effectiviteit", "lukte de taak?"), ("efficiëntie", "hoe lang duurde het?"),
                  ("tevredenheid", "hoe voelde het achteraf?")],
        "median": "mediaan",
        "statements": "10 stellingen",
        "alt": "Drie vakken. Effectiviteit: vijf tekens op een rij, vier vinkjes en één kruisje, één per tester. "
               "Efficiëntie: vijf stippen op een tijdlijn, één ver naar rechts, met een streepje bij de mediaan. "
               "Tevredenheid: drie rijen van vijf rondjes met in elke rij één gevuld, het begin van een lijst van 10 "
               "stellingen.",
    },
}


def _tick(cx: float, cy: float, stroke: str) -> str:
    return (f'<path d="M{cx - 4:.1f} {cy:.1f} L{cx - 1:.1f} {cy + 3.5:.1f} L{cx + 4.5:.1f} {cy - 4:.1f}" '
            f'style="fill:none;stroke:{stroke};stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round"/>')


def _cross(cx: float, cy: float, stroke: str) -> str:
    return (_line(cx - 3.5, cy - 3.5, cx + 3.5, cy + 3.5, stroke, 1.6)
            + _line(cx - 3.5, cy + 3.5, cx + 3.5, cy - 3.5, stroke, 1.6))


def idea_picture(lang: str) -> str:
    """Success, time and satisfaction, each as a small panel: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2)]
    top, bw = 34.0, 96.0
    for k, (name, gloss) in enumerate(w["kinds"]):
        x0 = 9 + k * 108
        parts.append(_rect(x0, top, bw, 46, "none", ink3, rx=3))
        if k == 0:
            for j in range(5):
                cx = x0 + 16 + 16 * j
                parts.append(_cross(cx, top + 23, ink2) if j == 2 else _tick(cx, top + 23, ink))
        if k == 1:
            y = top + 26
            parts.append(_line(x0 + 8, y, x0 + bw - 8, y, ink3, 1))
            for s in (12, 17, 21, 26, 70):
                parts.append(f'<circle cx="{x0 + 8 + s:.1f}" cy="{y:.1f}" r="3" style="fill:{ink2}"/>')
            parts.append(_line(x0 + 29, y - 9, x0 + 29, y + 9, ink, 1.6))
            parts.append(_t(x0 + 29, y - 12, w["median"], 5.8, 700, ink, "middle"))
        if k == 2:
            for r, chosen in enumerate((4, 2, 4)):
                for v in range(5):
                    on = v == chosen - 1
                    parts.append(f'<circle cx="{x0 + 26 + 11 * v:.1f}" cy="{top + 10 + 9 * r:.1f}" r="3.2" '
                                 f'style="fill:{ink if on else "none"};stroke:{ink if on else ink3};stroke-width:1"/>')
                parts.append(_line(x0 + 8, top + 10 + 9 * r, x0 + 18, top + 10 + 9 * r, ink3, 2.2))
            parts.append(_t(x0 + bw / 2, top + 41, w["statements"], 5.6, 600, ink2, "middle"))
        parts += [_t(x0 + bw / 2, top + 58, name, 6.8, 700, ink, "middle"),
                  _t(x0 + bw / 2, top + 67, gloss, 5.9, 500, ink2, "middle")]
    return _svg(top + 76, w["alt"], parts)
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


# ======== the pictures of the learner's own work ========================================================================

FIELDS = ("name", "purpose", "users", "data", "decisions", "tasks")

YOURS_TEXT = {
    "en": {
        "application": {
            "title": "Your application, as your project holds it",
            "intro": "The card shows each key of your `application` with its text, the way the next step of the "
                     "project reads it.",
            "none": "Your last line does not give a dictionary yet, so the picture has nothing to show.",
            "right": "Each field has a text, and there are {n} tasks. Could a tester who has never seen the "
                     "application do each task without your help?",
            "lacking": "The fields marked with a dash have no text yet. Which text belongs there?",
            "few": "A test needs at least three tasks, and the card shows {n}. Which task would a real user do next?",
        },
        "success": {
            "title": "Your success_rate() on the test of TownBot",
            "intro": "Five made-up testers each try the three tasks of TownBot: a check for an attempt that "
                     "succeeded, a cross for one that did not. The bar is what your `success_rate` gives for the "
                     "task; the thin line marks 0.78, the average Sauro found over 1189 tasks.",
            "none": "Your `success_rate` does not give a number of 0 or more for each task yet, so there is nothing "
                    "to draw.",
            "right": "Right: all five testers finish task 1, three of the five task 2, and four task 3. Which task "
                     "would you work on first?",
            "all": "Your `success_rate` divides by all 15 attempts, not by the 5 at the task, so no task gets above "
                   "1 in 3. How many testers tried this task?",
            "flipped": "Your `success_rate` divides the testers who tried by those who succeeded, so a task that "
                       "fails more scores higher. Which number goes on top?",
            "failed": "Your `success_rate` gives the share of the attempts that failed: the best task gets 0. Which "
                      "attempts should it count?",
            "percent": "Your `success_rate` gives a percentage, such as 60 for task 2. The check wants a share from "
                       "0 to 1: what do you divide by?",
            "off": "Some of your bars differ from the course's share, drawn as dashed marks. Which attempts go into "
                   "each share?",
            "elsewhere": "Right for TownBot's test, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "timing": {
            "title": "Your task_time() on the test of TownBot",
            "intro": "Each dot is one attempt: filled when the tester succeeded, open when the tester gave up. The "
                     "line is what your `task_time` gives for the task.",
            "none": "Your `task_time` does not give a number of 0 or more for each task yet, so there is nothing to "
                    "draw.",
            "right": "Right: task 2 takes 110 seconds for the three testers who found the form. With the two who "
                     "gave up after 30 and 45 seconds, the median would drop to 95. Is a task faster when people "
                     "give up?",
            "with-failed": "Your `task_time` also times the testers who gave up, so task 2 looks faster: 95 seconds "
                           "against 110. Which attempts does the time of a task belong to?",
            "all-tasks": "Your `task_time` gives the same time for every task: it takes the attempts that succeeded "
                         "at any task. Which task does each time belong to?",
            "off": "Some of your lines differ from the course's time, drawn as dashed marks. Which attempts does "
                   "the time of a task belong to?",
            "elsewhere": "Right for TownBot's test, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"success": "your success_rate()", "timing": "your task_time()"},
        "task": "task {n}",
        "keys": {"name": "name", "purpose": "purpose", "users": "users", "data": "data",
                 "decisions": "decisions", "tasks": "tasks"},
        "average": "average 0.78",
        "seconds": "seconds",
        "gave_up": "open: gave up",
        "alt_success": "your success_rate gives: {rows}",
        "alt_timing": "your task_time gives: {rows}",
    },
    "nl": {
        "application": {
            "title": "Je toepassing, zoals je project de toepassing bewaart",
            "intro": "De kaart laat elke key van je `application` zien met de tekst erbij, zoals de volgende stap van "
                     "het project de toepassing leest.",
            "none": "Je laatste regel geeft nog geen dictionary, en zo valt er geen kaart te tekenen.",
            "right": "Elk veld heeft een tekst, en er staan {n} taken. Kan een tester voor wie de toepassing nieuw "
                     "is elke taak doen zonder je hulp?",
            "lacking": "De velden met een streepje hebben nog geen tekst. Welke tekst hoort erbij?",
            "few": "Een test heeft minstens drie taken nodig, en de kaart laat er {n} zien. Welke taak zou een echte "
                   "gebruiker hierna doen?",
        },
        "success": {
            "title": "Je success_rate() op de test van TownBot",
            "intro": "Vijf verzonnen testers proberen elk de drie taken van TownBot: een vinkje voor een geslaagde "
                     "poging, een kruisje voor een mislukte poging. De balk is wat je `success_rate` voor de "
                     "taak geeft; de dunne lijn staat bij 0,78, het gemiddelde dat Sauro vond over 1189 taken.",
            "none": "Je `success_rate` geeft nog niet voor elke taak een getal van 0 of meer, en zo valt er niets "
                    "te tekenen.",
            "right": "Goed: alle vijf testers ronden taak 1 af, drie van de vijf taak 2, en vier taak 3. Aan welke "
                     "taak zou je als eerste werken?",
            "all": "Je `success_rate` deelt door alle 15 pogingen, niet door de 5 pogingen bij de taak, en zo komt "
                   "geen taak boven 1 op 3. Hoeveel testers probeerden deze taak?",
            "flipped": "Je `success_rate` deelt het aantal testers dat de taak probeerde door het aantal dat slaagde, "
                       "en zo scoort een taak hoger naarmate meer pogingen mislukken. Welk getal hoort boven de "
                       "deelstreep?",
            "failed": "Je `success_rate` geeft het deel van de pogingen dat mislukte: de beste taak krijgt 0. Welke "
                      "pogingen moet je functie tellen?",
            "percent": "Je `success_rate` geeft een percentage, zoals 60 voor taak 2. De check wil een deel van 0 "
                       "tot 1: waardoor deel je?",
            "off": "Sommige balken wijken af van het deel van de course, getekend als gestippelde streepjes. Welke "
                   "pogingen horen bij elk deel?",
            "elsewhere": "Goed voor de test van TownBot, maar niet voor de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "timing": {
            "title": "Je task_time() op de test van TownBot",
            "intro": "Elke stip is één poging: gevuld als de tester slaagde, open als de tester opgaf. De lijn is "
                     "wat je `task_time` voor de taak geeft.",
            "none": "Je `task_time` geeft nog niet voor elke taak een getal van 0 of meer, en zo valt er niets te "
                    "tekenen.",
            "right": "Goed: taak 2 duurt 110 seconden voor de drie testers die het formulier vonden. Tel je de twee "
                     "mislukte pogingen na 30 en 45 seconden mee, dan zakt de mediaan naar 95. Wordt een taak sneller "
                     "als mensen opgeven?",
            "with-failed": "Je `task_time` meet ook de testers die opgaven, en zo lijkt taak 2 sneller: 95 seconden "
                           "tegen 110. Bij welke pogingen hoort de tijd van een taak?",
            "all-tasks": "Je `task_time` geeft voor elke taak dezelfde tijd: je functie neemt de geslaagde pogingen "
                         "bij elke taak. Bij welke taak hoort elke tijd?",
            "off": "Sommige lijnen wijken af van de tijd van de course, getekend als gestippelde streepjes. Bij welke "
                   "pogingen hoort de tijd van een taak?",
            "elsewhere": "Goed voor de test van TownBot, maar niet voor de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "yours": {"success": "je success_rate()", "timing": "je task_time()"},
        "task": "taak {n}",
        "keys": {"name": "name", "purpose": "purpose", "users": "users", "data": "data",
                 "decisions": "decisions", "tasks": "tasks"},
        "average": "gemiddeld 0,78",
        "seconds": "seconden",
        "gave_up": "open: opgegeven",
        "alt_success": "je success_rate geeft: {rows}",
        "alt_timing": "je task_time geeft: {rows}",
    },
}


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _num(x: float, lang: str, digits: int = 2) -> str:
    """A number as the lesson writes it: whole when it is whole, else with up to two decimals, a comma in Dutch."""
    text_ = f"{x:.0f}" if abs(x - round(x)) < 1e-9 else f"{x:.{digits}f}".rstrip("0")
    return text_.replace(".", ",") if lang == "nl" else text_


def _text_of(value) -> str:
    """A text of the learner's dictionary, or "" when the field has none."""
    return value.strip() if isinstance(value, str) else ""


def _task_texts(value) -> list:
    return [_text_of(t) for t in value] if isinstance(value, list) else []


def application_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["application"]
    run_ = seen.mine
    got = run_.value if run_ is not None else None
    if not isinstance(got, dict):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink2 = "var(--ea-pred-text)", "var(--ea-loss-text)", "var(--ea-ink-2)"
    cell = "padding:0.18rem 0.5rem 0.18rem 0;vertical-align:top;"
    rows, lacking = [], False
    for key in FIELDS[1:5]:
        text_ = _text_of(got.get(key))
        lacking = lacking or not text_
        value = (f'<span style="color:{pred}">{html.escape(text_)}</span>' if text_ else
                 f'<span style="color:{loss};font-weight:700">—</span>')
        rows.append(f'<tr><td style="{cell}color:{ink2};font-family:var(--ea-font-code);font-size:0.8rem">'
                    f'{html.escape(words_["keys"][key])}</td><td style="{cell}">{value}</td></tr>')
    tasks = _task_texts(got.get("tasks"))
    named = [t for t in tasks if t]
    lacking = lacking or not named or len(named) < len(tasks)
    items = "".join(f'<li style="color:{pred if t else loss}">{html.escape(t) if t else "—"}</li>' for t in tasks)
    task_cell = (f'<ol style="margin:0;padding-left:1.2rem">{items}</ol>' if tasks else
                 f'<span style="color:{loss};font-weight:700">—</span>')
    rows.append(f'<tr><td style="{cell}color:{ink2};font-family:var(--ea-font-code);font-size:0.8rem">'
                f'{html.escape(words_["keys"]["tasks"])}</td><td style="{cell}">{task_cell}</td></tr>')
    name = _text_of(got.get("name"))
    lacking = lacking or not name
    head = (f'<div style="font-weight:700;font-size:1.05rem;color:{pred if name else loss};margin-bottom:0.3rem">'
            f'{html.escape(name) if name else "—"}</div>')
    card = (f'<div style="border:1px solid var(--ea-line);border-radius:6px;padding:0.6rem 0.75rem;'
            f'font-family:var(--ea-font-ui);font-size:0.88rem;color:var(--ea-ink);max-width:30rem">{head}'
            f'<table style="border-collapse:collapse">{"".join(rows)}</table></div>')
    note = (_note(w["lacking"], _LOSS_UI) if lacking else
            _note(w["few"].format(n=len(named)), _LOSS_UI) if len(named) < 3 else
            _note(w["right"].format(n=len(named))))
    return yours.figure(w["title"], _note(w["intro"]) + card + note, alt=w["title"])


_R0, _R1 = 120.0, 296.0   # where a share of 0 and of 1 is drawn


def _rx(v: float) -> float:
    return _R0 + (_R1 - _R0) * min(max(v, 0.0), 1.0)


def _marks_row(x: float, y: float, task: int, ink: str, ink2: str) -> list:
    parts = []
    for k, (number, done, seconds) in enumerate(a for a in ATTEMPTS if a[0] == task):
        parts.append(_tick(x + 12 * k, y - 3, ink) if done else _cross(x + 12 * k, y - 3, ink2))
    return parts


def success_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["success"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(copy.deepcopy(ATTEMPTS), t) for t in TASKS])
    if type(got) is not list or not all(type(v) in (int, float) and math.isfinite(v) and v >= 0 for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [success_rate(ATTEMPTS, t) for t in TASKS]
    differs = [abs(g - c) > 1e-6 for g, c in zip(got, want)]
    off = any(differs)
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["success"], 6.3, 700, loss if off else pred, "end")]
    rows, y = [], 16.0
    for i, task in enumerate(TASKS):
        y += 22
        color = loss if differs[i] else pred
        parts.append(_t(8, y, words_["task"].format(n=task), 7.0, 700, ink))
        parts += _marks_row(44, y, task, ink, ink2)
        parts.append(_rect(_R0, y - 8, _rx(got[i]) - _R0, 9, color, rx=1))
        label = _num(got[i], lang)
        parts.append(_t(min(_rx(got[i]), _R1) + 4 if got[i] <= 1 else _R1 - 2, y - 0.5 if got[i] <= 1 else y - 11,
                        label, 6.2, 700, color, "start" if got[i] <= 1 else "end"))
        if differs[i]:
            parts.append(_line(_rx(want[i]), y - 11, _rx(want[i]), y + 4, ink, 1.0, "2 1.5"))
        rows.append(f"{words_['task'].format(n=task)} {label}")
    y += 9
    parts.append(_line(_rx(AVERAGE_RATE), 26, _rx(AVERAGE_RATE), y, ink3, 0.6))
    parts.append(_t(_rx(AVERAGE_RATE), 24, words_["average"], 5.6, 600, ink2, "middle"))
    parts.append(_line(_R0, y, _R1, y, ink3, 0.5))
    for v in (0, 0.5, 1):
        parts.append(_t(_rx(v), y + 8, _num(v, lang), 5.6, 600, ink2, "middle"))

    def like(make):
        return off and all(abs(g - make(t)) < 1e-6 for g, t in zip(got, TASKS))

    def tried(t):
        return sum(1 for a in ATTEMPTS if a[0] == t)

    def done(t):
        return sum(1 for a in ATTEMPTS if a[0] == t and a[1])

    note = (_note(w["all"], _LOSS_UI) if like(lambda t: done(t) / len(ATTEMPTS)) else
            _note(w["flipped"], _LOSS_UI) if like(lambda t: tried(t) / done(t)) else
            _note(w["failed"], _LOSS_UI) if like(lambda t: (tried(t) - done(t)) / tried(t)) else
            _note(w["percent"], _LOSS_UI) if like(lambda t: 100 * done(t) / tried(t)) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, success_rate) else _note(w["right"]))
    alt = words_["alt_success"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 16, alt, parts) + note, alt=w["title"])


_S0, _S1, _SMAX = 70.0, 300.0, 200.0   # where 0 and 200 seconds are drawn


def _sx(v: float) -> float:
    return _S0 + (_S1 - _S0) * min(max(v, 0.0), _SMAX) / _SMAX


def timing_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["timing"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(copy.deepcopy(ATTEMPTS), t) for t in TASKS])
    if type(got) is not list or not all(type(v) in (int, float) and math.isfinite(v) and v >= 0 for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [task_time(ATTEMPTS, t) for t in TASKS]
    differs = [abs(g - c) > 1e-6 for g, c in zip(got, want)]
    off = any(differs)
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["timing"], 6.3, 700, loss if off else pred, "end")]
    rows, y = [], 14.0
    for i, task in enumerate(TASKS):
        y += 26
        color = loss if differs[i] else pred
        parts.append(_t(8, y + 2, words_["task"].format(n=task), 7.0, 700, ink))
        parts.append(_line(_S0, y, _S1, y, ink3, 0.5))
        for number, done, seconds in ATTEMPTS:
            if number == task:
                parts.append(f'<circle cx="{_sx(seconds):.1f}" cy="{y:.1f}" r="3.2" style="fill:'
                             f'{ink2 if done else "none"};stroke:{ink2};stroke-width:1"/>')
        parts.append(_line(_sx(got[i]), y - 9, _sx(got[i]), y + 9, color, 2.0))
        label = _num(got[i], lang, 1)
        parts.append(_t(_sx(got[i]), y - 11, label, 6.2, 700, color, "middle"))
        if differs[i]:
            parts.append(_line(_sx(want[i]), y - 9, _sx(want[i]), y + 9, ink, 1.0, "2 1.5"))
        rows.append(f"{words_['task'].format(n=task)} {label}")
    y += 14
    parts.append(_line(_S0, y, _S1, y, ink3, 0.5))
    for v in range(0, 201, 50):
        parts.append(_t(_sx(v), y + 8, str(v), 5.6, 600, ink2, "middle"))
    parts.append(_t(_S1, y + 17, words_["seconds"], 5.6, 600, ink2, "end"))
    parts.append(_t(_S0, y + 17, words_["gave_up"], 5.6, 600, ink2))

    def like(make):
        return off and all(abs(g - make(t)) < 1e-6 for g, t in zip(got, TASKS))

    note = (_note(w["with-failed"], _LOSS_UI) if like(lambda t: _median([s for n, d, s in ATTEMPTS if n == t])) else
            _note(w["all-tasks"], _LOSS_UI) if like(lambda t: _median([s for n, d, s in ATTEMPTS if d])) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, task_time) else _note(w["right"]))
    alt = words_["alt_timing"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 24, alt, parts) + note, alt=w["title"])


# ======== what the project can do now: the report of a test ==============================================================

DEMO_TEXT = {
    "en": {
        "title": "The report of your test",
        "intro": "Per task: how many attempts succeeded, the share from your `success_rate`, and the time from your "
                 "`task_time`. Under it, the SUS score of each tester.",
        "course": "Your {names} is not in your project yet, so the report uses the course's version. Finish the "
                  "exercise, and the report uses yours.",
        "broken": "Python cannot use `{file}` in your project: it stops with an error, or it has no `{name}`. Did "
                  "you change it? Delete the file and check the exercise again.",
        "head": ("task", "succeeded", "share", "median time"),
        "none_time": "nobody succeeded",
        "of": "{done} of {tried}",
        "seconds": "{s} s",
        "sus": "SUS per tester: {scores}. Mean {mean}; the average Sauro found over 500 products is 68.",
        "no_sus": "No SUS answers yet: add a list of ten answers per tester to `my_sus`.",
        "sus_axis": "SUS score",
        "alt": "The SUS score of each tester as a dot on a line from 0 to 100, with the mean and the average of 68: "
               "{scores}",
        "bad_attempts": "`my_attempts` should be a list of attempts, each `(task, done, seconds)`: a task number "
                        "from 1, `True` or `False`, and a number of seconds of 0 or more. Look at: `{item}`.",
        "bad_sus": "`my_sus` should be a list with, for each tester, a list of ten answers, each a whole number from "
                   "1 to 5. Look at: `{item}`.",
        "empty": "`my_attempts` holds no attempts yet.",
        "townbot": ["find out on which day the paper bin is emptied", "find the form for a parking permit",
                    "report a broken streetlight"],
    },
    "nl": {
        "title": "Het verslag van je test",
        "intro": "Per taak: hoeveel pogingen slaagden, het deel uit je `success_rate`, en de tijd uit je "
                 "`task_time`. Daaronder de SUS-score van elke tester.",
        "course": "Je {names} staat nog niet in je project, en het verslag gebruikt de versie van de course. "
                  "Maak de oefening af, en het verslag gebruikt je eigen versie.",
        "broken": "Python kan `{file}` in je project niet gebruiken: het bestand stopt met een fout, of heeft geen "
                  "`{name}`. Heb je het bestand veranderd? Verwijder het bestand en check de oefening opnieuw.",
        "head": ("taak", "geslaagd", "deel", "mediane tijd"),
        "none_time": "niemand slaagde",
        "of": "{done} van {tried}",
        "seconds": "{s} s",
        "sus": "SUS per tester: {scores}. Gemiddeld {mean}; het gemiddelde dat Sauro vond over 500 producten is 68.",
        "no_sus": "Nog geen SUS-antwoorden: zet per tester een lijst van tien antwoorden in `my_sus`.",
        "sus_axis": "SUS-score",
        "alt": "De SUS-score van elke tester als een stip op een lijn van 0 tot 100, met het gemiddelde en het "
               "gemiddelde van 68: {scores}",
        "bad_attempts": "`my_attempts` moet een lijst van pogingen zijn, elk `(task, done, seconds)`: een taaknummer "
                        "vanaf 1, `True` of `False`, en een aantal seconden van 0 of meer. Kijk naar: `{item}`.",
        "bad_sus": "`my_sus` moet een lijst zijn met voor elke tester een lijst van tien antwoorden, elk een heel "
                   "getal van 1 tot 5. Kijk naar: `{item}`.",
        "empty": "`my_attempts` heeft nog geen pogingen.",
        "townbot": ["uitzoeken op welke dag de papierbak geleegd wordt", "het formulier voor een parkeervergunning vinden",
                    "een kapotte straatlantaarn melden"],
    },
}

_PARTS = (("success", "success_rate"), ("timing", "task_time"))


def project_parts():
    """success_rate of society/success.py and task_time of society/timing.py when they are there, else the
    course's, and the application of society/application.py when it is there, else TownBot: a dict with which of
    them are yours; or (file, name) of a file of yours that Python cannot use."""
    out = {"success_rate": success_rate, "task_time": task_time, "application": APPLICATION, "yours": []}
    for module, name in _PARTS + (("application", "application"),):
        if not (projects.folder() / "society" / f"{module}.py").exists():
            continue
        got = run_code(f"from society.{module} import {name}")
        value = got.names.get(name)
        if got.error is not None or not (isinstance(value, dict) if name == "application" else callable(value)):
            return (f"work/projects/society/{module}.py", name)
        out[name] = value
        out["yours"].append(name)
    return out


def _is_number(v) -> bool:
    return type(v) in (int, float) and math.isfinite(v)


def test_problem(attempts, answers):
    """None when the learner's test can be read, else ("bad_attempts" or "bad_sus" or "empty", the item to look at)."""
    if not isinstance(attempts, list):
        return "bad_attempts", attempts
    if not attempts:
        return "empty", None
    for a in attempts:
        if not (isinstance(a, tuple) and len(a) == 3 and type(a[0]) is int and a[0] >= 1 and type(a[1]) is bool
                and _is_number(a[2]) and a[2] >= 0):
            return "bad_attempts", a
    if not isinstance(answers, list):
        return "bad_sus", answers
    for row in answers:
        if not (isinstance(row, list) and len(row) == 10 and all(type(v) is int and 1 <= v <= 5 for v in row)):
            return "bad_sus", row
    return None


def _short(text_: str, n: int = 60) -> str:
    return text_ if len(text_) <= n else text_[:n - 1].rstrip() + "…"


def _sus_strip(scores: list, lang: str) -> str:
    w = DEMO_TEXT[lang]
    pred, ink, ink2, ink3 = "var(--ea-pred)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    x0, x1 = 20.0, 310.0

    def x(v):
        return x0 + (x1 - x0) * v / 100

    mean = sum(scores) / len(scores)
    parts = [_line(x0, 30, x1, 30, ink3, 0.6), _t(x0, 10, w["sus_axis"], 6.0, 600, ink2)]
    for v in range(0, 101, 25):
        parts.append(_t(x(v), 42, str(v), 5.6, 600, ink2, "middle"))
    parts.append(_line(x(AVERAGE_SUS), 18, x(AVERAGE_SUS), 34, ink2, 0.8))
    parts.append(_t(x(AVERAGE_SUS), 15, "68", 5.6, 600, ink2, "middle"))
    for s in scores:
        parts.append(f'<circle cx="{x(s):.1f}" cy="30" r="3.4" style="fill:{pred};fill-opacity:0.75"/>')
    parts.append(_line(x(mean), 22, x(mean), 38, pred, 2.0))
    alt = w["alt"].format(scores="; ".join(_num(s, lang, 1) for s in scores))
    return _svg(48, alt, parts)


def report(attempts, answers, lang: str) -> str:
    """The report of a test with the parts of the learner's project: a table per task, and the SUS of each tester."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    problem = test_problem(attempts, answers)
    if problem is not None:
        key, item = problem
        return _note(w[key].format(item=_short(repr(item), 80)), _LOSS_UI)
    parts = project_parts()
    if isinstance(parts, tuple):
        return _note(w["broken"].format(file=parts[0], name=parts[1]), _LOSS_UI)
    course = [n for _, n in _PARTS if n not in parts["yours"]]
    # the tasks of the learner's application, or TownBot's in the lesson's language
    tasks = parts["application"].get("tasks") if "application" in parts["yours"] else w["townbot"]
    tasks = tasks if isinstance(tasks, list) else []
    cell = "padding:0.2rem 0.6rem 0.2rem 0;text-align:left;vertical-align:top;"
    head = "".join(f'<th style="{cell}color:var(--ea-ink-2);font-weight:600">{html.escape(h)}</th>' for h in w["head"])
    rows = []
    for task in sorted({a[0] for a in attempts}):
        tried = sum(1 for a in attempts if a[0] == task)
        done = sum(1 for a in attempts if a[0] == task and a[1])
        share = _call(lambda: parts["success_rate"](copy.deepcopy(attempts), task))
        time_ = _call(lambda: parts["task_time"](copy.deepcopy(attempts), task))
        name = YOURS_TEXT[lang]["task"].format(n=task)
        if task <= len(tasks) and _text_of(tasks[task - 1]):
            name += ": " + _short(_text_of(tasks[task - 1]))
        share_text = _num(share, lang) if _is_number(share) else "—"
        time_text = (w["seconds"].format(s=_num(time_, lang, 1)) if _is_number(time_) else
                     w["none_time"] if time_ is None and done == 0 else "—")
        rows.append(f'<tr><td style="{cell}">{html.escape(name)}</td>'
                    f'<td style="{cell}">{html.escape(w["of"].format(done=done, tried=tried))}</td>'
                    f'<td style="{cell}color:var(--ea-pred-text);font-weight:700">{html.escape(share_text)}</td>'
                    f'<td style="{cell}color:var(--ea-pred-text);font-weight:700">{html.escape(time_text)}</td></tr>')
    table = (f'<table style="border-collapse:collapse;font-family:var(--ea-font-ui);font-size:0.88rem;'
             f'color:var(--ea-ink);margin:0.3rem 0 0.5rem"><thead><tr>{head}</tr></thead>'
             f'<tbody>{"".join(rows)}</tbody></table>')
    out = [_note(w["intro"])]
    if course:
        out.append(_note(w["course"].format(names=" / ".join(f"`{n}`" for n in course))))
    out.append(table)
    if answers:
        scores = [sus(a) for a in answers]
        mean = sum(scores) / len(scores)
        out.append(_sus_strip(scores, lang))
        out.append(_note(w["sus"].format(scores="; ".join(_num(s, lang, 1) for s in scores), mean=_num(mean, lang, 1))))
    else:
        out.append(_note(w["no_sus"]))
    return yours.figure(w["title"], "".join(out), alt=w["title"])


# The ten statements of the System Usability Scale, as Brooke (1996) gives them, as in hai-user-centred-design,
# and a Dutch translation made by the course. Odd ones are positive, even ones negative.
STATEMENTS = {
    "en": [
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
    ],
    "nl": [
        "Ik denk dat ik dit systeem vaak zou willen gebruiken.",
        "Ik vond het systeem onnodig ingewikkeld.",
        "Ik vond het systeem makkelijk te gebruiken.",
        "Ik denk dat ik hulp van iemand met technische kennis nodig zou hebben om dit systeem te kunnen gebruiken.",
        "Ik vond dat de verschillende functies van dit systeem goed op elkaar aansloten.",
        "Ik vond dat er te veel tegenstrijdigheden in dit systeem zaten.",
        "Ik denk dat de meeste mensen heel snel zouden leren om dit systeem te gebruiken.",
        "Ik vond het systeem erg omslachtig in gebruik.",
        "Ik voelde me erg zeker bij het gebruik van het systeem.",
        "Ik moest veel leren voordat ik met dit systeem aan de slag kon.",
    ],
}


def statements(lang: str) -> str:
    """The ten statements as a numbered list, for the learner's own test."""
    items = "".join(f'<li style="margin:0.15rem 0">{i}. {html.escape(s)}</li>'
                    for i, s in enumerate(STATEMENTS[_lang(lang)], start=1))
    return (f'<ol style="list-style:none;padding-left:0;font-family:var(--ea-font-ui);font-size:0.9rem;'
            f'color:var(--ea-ink);margin:0.2rem 0 0.6rem;max-width:var(--ea-measure)">{items}</ol>')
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

def _shown(v) -> str:
    """A value in a check message: a list as the lesson writes code, and anything else as Python writes it."""
    if type(v) is list:
        return check._as_code(v)
    return check._as_python(v)


# exercise 1: application, the description of the learner's own AI application, with the tasks for the test
_APP_START = ('application = {\n    "name": ...,\n    "purpose": ...,\n    "users": ...,\n    "data": ...,\n'
              '    "decisions": ...,\n    "tasks": [...],\n}\napplication\n')


def _app(**changed) -> str:
    """The course's solution, TownBot, with some lines changed: a key gives the new text of its value, as code."""
    lines = {k: repr(v).replace("'", '"') for k, v in APPLICATION.items() if k != "tasks"}
    lines["tasks"] = "[\n" + "".join(f'        "{t}",\n' for t in APPLICATION["tasks"]) + "    ]"
    lines.update(changed)
    body = "".join(f'    "{k}": {v},\n' for k, v in lines.items() if v is not None)
    return "application = {\n" + body + "}\napplication\n"


_APP = _app()


def _lacks(got) -> list:
    """The fields of a description without a text: a key that is missing, or not a text, or an empty text."""
    out = [f for f in FIELDS[:5] if not _text_of(got.get(f))]
    return out + (["tasks"] if "tasks" not in got else [])


def _lacking(got, text_) -> dict:
    return {"fields": ", ".join(f"`{n}`" for n in _lacks(got))}


def _tasks_ok(got) -> bool:
    tasks = got.get("tasks")
    return isinstance(tasks, list) and all(_text_of(t) for t in tasks)


def _app_ok(got, want) -> bool:
    """A description is right with a text for each field and a list of at least three tasks, each a text: what the
    texts say is the learner's own."""
    return (isinstance(got, dict) and not _lacks(got) and _tasks_ok(got) and len(got["tasks"]) >= 3)


def _app_dots(got, text_) -> bool:
    return _dots_left(got, text_)


_APP_DOTS = Mistake("dots-left", matches=_app_dots,
                    en="There is still a `...` in your dictionary. Replace each `...` with your own text between "
                       "quotes, such as `\"name\": \"TownBot\"`.",
                    nl="Er staat nog een `...` in je dictionary. Vervang elke `...` door je eigen tekst tussen "
                       "aanhalingstekens, zoals `\"name\": \"TownBot\"`.")


# exercise 2: success_rate, the share of the attempts at one task that succeeded
def _sr(fill: str) -> str:
    return ("def success_rate(attempts, task):\n    tried = 0\n    succeeded = 0\n"
            "    for number, done, seconds in attempts:\n        if number == task:\n            tried = tried + 1\n"
            "            if done:\n                succeeded = succeeded + 1\n    if tried == 0:\n        return None\n"
            f"    return {fill}\n")


_SR_START = _sr("...")
_SR = _sr("succeeded / tried")
_SR_ALL = _sr("succeeded / len(attempts)")
_SR_FLIPPED = _sr("tried / succeeded")
_SR_FAILED = _sr("(tried - succeeded) / tried")
_SR_PERCENT = _sr("100 * succeeded / tried")


# exercise 3: task_time, the median time of the attempts at one task that succeeded
def _tt(fill: str) -> str:
    return ("def task_time(attempts, task):\n    times = []\n    for number, done, seconds in attempts:\n"
            f"        if {fill}:\n            times.append(seconds)\n    if len(times) == 0:\n        return None\n"
            "    times.sort()\n    middle = len(times) // 2\n    if len(times) % 2 == 1:\n        return times[middle]\n"
            "    return (times[middle - 1] + times[middle]) / 2\n")


_TT_START = _tt("...")
_TT = _tt("number == task and done")
_TT_WITH_FAILED = _tt("number == task")
_TT_FAILED_ONLY = _tt("number == task and not done")
_TT_ALL_TASKS = _tt("done")


class _Attempts(list):
    """A list of attempts that a message writes the way the lesson's code does. The learner's code gets a plain copy."""

    def __repr__(self):
        return "[" + ", ".join(f"({n}, {d}, {s})" for n, d, s in self) + "]"

    def __deepcopy__(self, memo):
        return list(self)


# The visible cases each hold the attempts at one task only, so that a function that forgets to pick the task gives
# the same there; the hidden cases mix the tasks, with the test of TownBot among them.
_SR_VISIBLE = [(_Attempts([(1, True, 40), (1, False, 12), (1, True, 60), (1, True, 50)]), 1),
               (_Attempts([(2, True, 30), (2, True, 45)]), 2),
               (_Attempts([(3, False, 200)]), 3)]
_SR_HIDDEN = [(_Attempts(ATTEMPTS), t) for t in TASKS] + [
    (_Attempts([(1, True, 20), (2, False, 15), (2, True, 80), (1, False, 9)]), 2),
    (_Attempts([(1, True, 20), (2, False, 15), (2, True, 80), (1, True, 9)]), 1),
    (_Attempts([(4, True, 12), (4, True, 14), (2, False, 30)]), 4),
    (_Attempts([(1, True, 20)]), 2),
    (_Attempts([]), 1)]
_TT_VISIBLE = [(_Attempts([(1, True, 40), (1, False, 12), (1, True, 60), (1, True, 50)]), 1),
               (_Attempts([(2, True, 30), (2, True, 45)]), 2),
               (_Attempts([(3, False, 200)]), 3)]
_TT_HIDDEN = [(_Attempts(ATTEMPTS), t) for t in TASKS] + [
    (_Attempts([(1, True, 20), (2, False, 15), (2, True, 80), (1, False, 9)]), 2),
    (_Attempts([(1, True, 20), (2, True, 70), (2, True, 80), (1, True, 9)]), 1),
    (_Attempts([(4, True, 12.5), (4, True, 14), (4, True, 90), (2, True, 30)]), 4),
    (_Attempts([(1, True, 20)]), 2),
    (_Attempts([]), 1)]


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


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}
_ATTEMPTS_GIVEN = {"en": "a list of attempts and a task number", "nl": "een lijst van pogingen en een taaknummer"}

EXERCISES = {
    "application": CodeBox(
        name="application",
        start=_APP_START,
        solution=_APP,
        compare=_app_ok,
        save_as=("society", "application"),
        first=[_APP_DOTS],
        picture=application_picture,
        mistakes=[
            Mistake("no-comma", syntax=r'"[ \t]*\n[ \t]*"\w+"[ \t]*:',
                    en="Python cannot read your dictionary: a comma is missing after the pair on the line before "
                       "`{line}`. Does every pair end with a comma?",
                    nl="Python kan je dictionary niet lezen: er ontbreekt een komma na het paar op de regel boven "
                       "`{line}`. Eindigt elk paar met een komma?"),
            Mistake("not-a-dictionary", matches=lambda got, text_: not isinstance(got, dict),
                    en="Your last line does not give a dictionary. Did you keep the curly brackets of `application`, with "
                       "`application` on the last line?",
                    nl="Je laatste regel geeft geen dictionary. Heb je de accolades van `application` gehouden, met "
                       "`application` op de laatste regel?"),
            Mistake("field-lacking", matches=lambda got, text_: bool(_lacks(got)), detail=_lacking,
                    en="Your description has no text yet for {fields}. Each field gets a text between quotes, such "
                       "as `\"users\": \"a text\"`, with a comma after each pair. Is each key spelled as in the start "
                       "of the box?",
                    nl="Je beschrijving heeft nog geen tekst voor {fields}. Elk veld krijgt een tekst tussen "
                       "aanhalingstekens, zoals `\"users\": \"een tekst\"`, met een komma na elk paar. Staat elke key "
                       "gespeld zoals aan het begin van het vak?"),
            Mistake("tasks-not-list", matches=lambda got, text_: not isinstance(got.get("tasks"), list),
                    en="`tasks` does not hold a list. Put the tasks between square brackets, each between quotes, with "
                       "commas between them: `[\"a task\", \"a task\", \"a task\"]`. Can you make it a list?",
                    nl="Onder `tasks` staat geen lijst. Zet de taken tussen vierkante haken, elke taak tussen "
                       "aanhalingstekens, met komma's ertussen: `[\"een taak\", \"een taak\", \"een taak\"]`. Kun je er "
                       "een lijst van maken?"),
            Mistake("task-lacking", matches=lambda got, text_: not _tasks_ok(got),
                    en="One of your tasks has no text yet. Is each task a text between quotes?",
                    nl="Een van je taken heeft nog geen tekst. Staat elke taak als tekst tussen aanhalingstekens?"),
            Mistake("few-tasks", state="almost", matches=lambda got, text_: len(got["tasks"]) < 3,
                    en="Almost: a test needs at least three tasks, so that one task that goes wrong does not decide "
                       "everything. Which task would a real user do next?",
                    nl="Bijna: een test heeft minstens drie taken nodig, zodat niet één mislukte taak alles "
                       "bepaalt. Welke taak zou een echte gebruiker hierna doen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace each `...` with your own text between quotes, and the `...` in the list of "
                            "`tasks` with at least three tasks.",
                      "nl": "Vervang elke `...` door je eigen tekst tussen aanhalingstekens, en de `...` in de lijst "
                            "van `tasks` door minstens drie taken."},
            "no_value": {"en": "The last line of the box shows nothing. Put `application` on the last line, so the "
                               "check can see it.",
                         "nl": "De laatste regel van het vak laat niets zien. Zet `application` op de laatste regel, "
                               "zodat de check het resultaat kan zien."},
            "wrong": {"en": "Your last line gives `{got}`, and it should be a dictionary with a text for each of "
                            "`name`, `purpose`, `users`, `data` and `decisions`, and a list of at least three tasks "
                            "under `tasks`.",
                      "nl": "Je laatste regel geeft `{got}`, en dat moet een dictionary zijn met een tekst voor elk "
                            "van `name`, `purpose`, `users`, `data` en `decisions`, en een lijst van minstens drie "
                            "taken onder `tasks`."},
            "correct": {"en": "Your application is described, and it is now in your project, as `{saved}`. The check "
                              "reads only whether each field has a text: what the texts say is yours. In the "
                              "picture: could a tester who has never seen the application do each task?",
                        "nl": "Je toepassing is beschreven, en staat nu in je project, als `{saved}`. De check kijkt "
                              "alleen of elk veld een tekst heeft: wat de teksten zeggen, kies je zelf. In de "
                              "afbeelding: kan een tester voor wie de toepassing nieuw is elke taak doen?"},
            "kept": {"en": "Your description is right. You changed `{saved}` yourself, so the check leaves that file "
                           "as it is. To save this version, delete the file and check again.",
                     "nl": "Je beschrijving klopt. Je hebt `{saved}` zelf veranderd, en de check laat dat bestand "
                           "zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check "
                           "opnieuw."},
        },
    ),
    "success": FunctionBox(
        name="success",
        function="success_rate",
        start=_SR_START,
        solution=_SR,
        visible=_SR_VISIBLE,
        hidden=_SR_HIDDEN,
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=success_picture,
        save_as=("society", "success"),
        mistakes=[
            Mistake("all", wrong=_SR_ALL, state="almost",
                    en="Almost: right when every attempt is at the same task. But `{call}` gives `{got}`, and it "
                       "should give `{want}`: your function divides by all the attempts in the list. How many "
                       "attempts were at this task?",
                    nl="Bijna: goed als elke poging bij dezelfde taak hoort. Maar `{call}` geeft `{got}`, en het moet "
                       "`{want}` zijn: je functie deelt door alle pogingen in de lijst. Hoeveel pogingen hoorden bij "
                       "deze taak?"),
            Mistake("flipped", wrong=_SR_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the attempts by "
                       "the successes, so a task that fails more scores higher. Which number goes on top?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt de pogingen door de "
                       "geslaagde pogingen, en zo scoort een taak hoger naarmate meer pogingen mislukken. Welk getal "
                       "hoort boven de deelstreep?"),
            Mistake("failed", wrong=_SR_FAILED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the share of the "
                       "attempts that failed. Which attempts should it count?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het deel van de pogingen "
                       "dat mislukte. Welke pogingen moet je functie tellen?"),
            Mistake("percent", wrong=_SR_PERCENT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives a percentage. The "
                       "check wants a share from 0 to 1: can you leave out the 100?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een percentage. De check "
                       "wil een deel van 0 tot 1: kun je de 100 weglaten?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of the attempts at this task that succeeded.",
                      "nl": "Vervang de `...` door het deel van de pogingen bij deze taak dat slaagde."},
            "arguments": _args_text("attempts, task", _ATTEMPTS_GIVEN),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function divide the "
                            "attempts that succeeded by all the attempts at this task?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Deelt je functie de geslaagde "
                            "pogingen door alle pogingen bij deze taak?"},
            "almost": {"en": "Right for the cases the check shows first, each with one task. But `{call}` gives "
                             "`{got}`, and it should give `{want}`. Does your function count only the attempts at "
                             "`task`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, elk met één taak. Maar `{call}` "
                             "geeft `{got}`, en het moet `{want}` zijn. Telt je functie alleen de pogingen bij "
                             "`task`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. Your `success_rate` is now in your project, as `{saved}`. In "
                              "the picture: which task of TownBot would you work on first?",
                        "nl": "Goed in alle {n} gevallen. Je `success_rate` staat nu in je project, als `{saved}`. In "
                              "de afbeelding: aan welke taak van TownBot zou je als eerste werken?"},
            "kept": _kept("success_rate"),
        },
    ),
    "timing": FunctionBox(
        name="timing",
        function="task_time",
        start=_TT_START,
        solution=_TT,
        visible=_TT_VISIBLE,
        hidden=_TT_HIDDEN,
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=timing_picture,
        save_as=("society", "timing"),
        mistakes=[
            Mistake("all-tasks", wrong=_TT_ALL_TASKS, state="almost",
                    en="Almost: right when every attempt is at the same task. But `{call}` gives `{got}`, and it "
                       "should give `{want}`: your function also times the attempts at other tasks. Which task "
                       "does the call ask about?",
                    nl="Bijna: goed als elke poging bij dezelfde taak hoort. Maar `{call}` geeft `{got}`, en het moet "
                       "`{want}` zijn: je functie meet ook de pogingen bij andere taken. Naar welke taak vraagt de "
                       "aanroep?"),
            Mistake("with-failed", wrong=_TT_WITH_FAILED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function also times the attempts "
                       "that did not succeed. Is a task faster when someone gives up after 12 seconds?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie meet ook de mislukte "
                       "pogingen. Wordt een taak sneller als iemand na 12 seconden opgeeft?"),
            Mistake("failed-only", wrong=_TT_FAILED_ONLY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function times only the attempts "
                       "that did not succeed. Which attempts should it time?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie meet alleen de mislukte "
                       "pogingen. Welke pogingen moet je functie meten?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the attempt is at this task, and it succeeded.",
                      "nl": "Vervang de `...` door een voorwaarde: de poging hoort bij deze taak, en de poging "
                            "slaagde."},
            "arguments": _args_text("attempts, task", _ATTEMPTS_GIVEN),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep the time "
                            "of an attempt only when it is at this task and it succeeded?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Bewaart je functie de tijd van een "
                            "poging alleen als de poging bij deze taak hoort en slaagde?"},
            "almost": {"en": "Right for the cases the check shows first, each with one task. But `{call}` gives "
                             "`{got}`, and it should give `{want}`. Does your function keep only the attempts at "
                             "`task`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, elk met één taak. Maar `{call}` "
                             "geeft `{got}`, en het moet `{want}` zijn. Bewaart je functie alleen de pogingen bij "
                             "`task`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. Your `task_time` is now in your project, as `{saved}`. In the "
                              "picture: how does the time of task 2 change when you count the testers who gave up?",
                        "nl": "Goed in alle {n} gevallen. Je `task_time` staat nu in je project, als `{saved}`. In de "
                              "afbeelding: hoe verandert de tijd van taak 2 als je ook de mislukte pogingen meetelt?"},
            "kept": _kept("task_time"),
        },
    ),
}

# The lesson is done when these are correct. "claim" is the choice question at the end.
REQUIRED = ["application", "success", "timing", "claim"]

_OWN = ('application = {\n    "name": "PhotoSearch",\n    "purpose": "finds photos on a phone from a few words",\n'
        '    "users": "anyone with photos on a phone",\n    "data": "the photos, and the words people search with",\n'
        '    "decisions": "none",\n    "tasks": ["find a photo of a beach", "find a photo of a birthday cake",\n'
        '              "find the photos of last winter", "find a photo with text on it"],\n}\napplication\n')

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("application", _APP_START, "empty", None),
    ("application", "", "empty", None),
    ("application", _APP, "correct", None),
    ("application", _OWN, "correct", None),
    ("application", _app(decisions="..."), "wrong", "dots-left"),
    ("application", _app(tasks='["find the day of the paper bin", ...]'), "wrong", "dots-left"),
    ("application", _app().replace('"users": "people who live in the town, from teenagers to people in their eighties",',
                                   '"users": "people who live in the town, from teenagers to people in their eighties"'),
     "error", "no-comma"),
    ("application", _app().replace('"TownBot",', '"TownBot,'), "error", None),
    ("application", _app().replace("}\napplication\n", '}\napplication["name"]\n'), "wrong", "not-a-dictionary"),
    ("application", _app().replace("}\napplication\n", "}\nprint(application)\n"), "wrong", "print-last"),
    ("application", _app().replace("}\napplication\n", "}\n"), "wrong", "no-value"),
    ("application", _app(users='""'), "wrong", "field-lacking"),
    ("application", _app(users="5"), "wrong", "field-lacking"),
    ("application", _app(users=None).replace('"data":', '"user": "people in the town",\n    "data":'), "wrong",
     "field-lacking"),
    ("application", _app(tasks=None), "wrong", "field-lacking"),
    ("application", _app(tasks='"find the day of the paper bin, find the parking form"'), "wrong", "tasks-not-list"),
    ("application", _app(tasks='["find the day of the paper bin", "", "report a broken streetlight"]'), "wrong",
     "task-lacking"),
    ("application", _app(tasks='["find the day of the paper bin", "find the parking form"]'), "almost", "few-tasks"),
    ("success", _SR_START, "empty", None),
    ("success", "", "empty", None),
    ("success", _SR, "correct", None),
    ("success", _sr("succeeded / tried * 1"), "correct", None),
    ("success", _sr("1 - (tried - succeeded) / tried"), "correct", None),
    ("success", _SR_ALL, "almost", "all"),
    ("success", _SR_FLIPPED, "wrong", "flipped"),
    ("success", _SR_FAILED, "wrong", "failed"),
    ("success", _sr("1 - succeeded / tried"), "wrong", "failed"),
    ("success", _SR_PERCENT, "wrong", "percent"),
    ("success", _sr("succeeded * 100 / tried"), "wrong", "percent"),
    ("success", _sr("succeeded / 5"), "wrong", None),
    ("success", _sr("succeeded / tried)"), "error", None),
    ("success", _SR.replace("def success_rate(attempts, task):", "def success_rate(attempts):"), "error",
     "arguments"),
    ("success", _SR.replace("    return succeeded / tried", "    if tried == -1:\n        return succeeded / tried"),
     "wrong", "unreached"),
    ("success", _SR.replace("    if tried == 0:\n        return None\n", "").replace("    return succeeded / tried",
                                                                              "    share = succeeded / tried"),
     "wrong", "no-return"),
    ("success", _SR.replace("    return succeeded / tried", "    print(succeeded / tried)"), "wrong", "prints"),
    ("success", _SR.replace("    return succeeded / tried", "    more = ...\n    return succeeded / tried"), "wrong",
     "dots-left"),
    ("success", "x = 1\n", "wrong", "no-function"),
    ("timing", _TT_START, "empty", None),
    ("timing", "", "empty", None),
    ("timing", _TT, "correct", None),
    ("timing", _tt("done and number == task"), "correct", None),
    ("timing", _tt("number == task and done == True"), "correct", None),
    ("timing", _TT_ALL_TASKS, "almost", "all-tasks"),
    ("timing", _tt("done == True"), "almost", "all-tasks"),
    ("timing", _TT_WITH_FAILED, "wrong", "with-failed"),
    ("timing", _tt("task == number"), "wrong", "with-failed"),
    ("timing", _TT_FAILED_ONLY, "wrong", "failed-only"),
    ("timing", _tt("number == task and done == False"), "wrong", "failed-only"),
    ("timing", _tt("seconds > 30"), "wrong", None),
    ("timing", _tt("number == task and done)"), "error", None),
    ("timing", _TT.replace("def task_time(attempts, task):", "def task_time(attempts):"), "error", "arguments"),
    ("timing", _TT.replace("    return (times[middle - 1] + times[middle]) / 2",
                           "    if middle == -1:\n        return (times[middle - 1] + times[middle]) / 2"),
     "wrong", "unreached"),
    ("timing", _TT.replace("    if len(times) == 0:\n        return None\n", "").replace(
        "        return times[middle]", "        found = times[middle]").replace(
        "    return (times[middle - 1] + times[middle]) / 2", "    found = (times[middle - 1] + times[middle]) / 2"),
     "wrong", "no-return"),
    ("timing", _TT.replace("    return (times[middle - 1] + times[middle]) / 2",
                           "    print((times[middle - 1] + times[middle]) / 2)"), "wrong", "prints"),
    ("timing", _TT.replace("    times.sort()", "    more = ...\n    times.sort()"), "wrong", "dots-left"),
    ("timing", "x = 1\n", "wrong", "no-function"),
]
