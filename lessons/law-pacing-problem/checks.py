"""Checks of the lesson law-pacing-problem: known gives for each year the share of the needed evidence about a
technology's harms that its use has brought so far, window gives the years in which enough is known and a change still
costs no more than a budget, and start_by gives the last year in which work on a law can start and still take effect
inside that window.

Sources, read on 1 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, with the changes of the Digital Omnibus on AI, on the AI Act Service Desk of the European
Commission.
- David Collingridge, The Social Control of Technology, London: Frances Pinter, and New York: St. Martin's Press, 1980.
  On page 19, as quoted by Marvin J. Croy, "Collingridge and the Control of Educational Computer Technology", in the
  electronic journal of the Society for Philosophy and Technology, 1:3-4, 1996, note 2, and, cited as "1980: 19", by Alan Genus and Andy
  Stirling, "Collingridge and the dilemma of control: Towards responsible and accountable innovation", Research Policy
  47 (2018) 61-69: "Attempting to control a technology is difficult, and not rarely impossible, because during its
  early stages, when it can be controlled, not enough can be known about its harmful social consequences to warrant
  controlling its development; but by the time these consequences are apparent, control has become costly and slow."
- Edward A. Parson, "Social Control of Technological Risks: The Dilemma of Knowledge and Control in Practice, and Ways
  to Surmount It", UCLA Law Review Discourse, 2 November 2016: "Regulation thus often lags behind innovation, even for
  these cases of well-understood risks. We put millions of dirty cars on the road first, and only then start cleaning
  them up."
- Gary E. Marchant, "The Growing Gap Between Emerging Technologies and the Law", in G. E. Marchant, B. R. Allenby and
  J. R. Herkert (eds.), The Growing Gap Between Emerging Technologies and Legal-Ethical Oversight: The Pacing Problem,
  Springer, 2011, pp. 19-33, from its abstract: "Emerging technologies are developing at an ever accelerating pace,
  whereas legal mechanisms for potential oversight are, if anything, slowing down." "Legislation is often gridlocked,
  regulation is frequently ossified, and judicial proceedings are sometimes described as proceeding at a glacial
  pace." And in ASU News, 7 September 2018: "We call it the pacing problem, where the speed of technology outpaces the
  speed of governance and regulation".
- OECD, Practical Guidance on Agile Regulatory Governance to Harness Innovation (Regulatory Policy Committee, 20 July
  2021): "Addressing any “pacing problem” requires, in particular, shortening timeframes throughout the policymaking
  process".
- Rio Declaration on Environment and Development, June 1992, Principle 15, on the page of the Secretariat of the
  Convention on Biological Diversity: "Where there are threats of serious or irreversible damage, lack of full
  scientific certainty shall not be used as a reason for postponing cost-effective measures to prevent environmental
  degradation."
- Treaty on the Functioning of the European Union, Article 191(2), on environmental policy: "It shall be based on the
  precautionary principle".
- European Commission, Communication on the precautionary principle, COM(2000) 1, 2 February 2000, section 3: the
  principle covers circumstances "where scientific evidence is insufficient, inconclusive or uncertain".
- European Commission, Directorate-General for Research and Innovation, page "Ensuring EU legislation supports
  innovation" (no date shown): "The Innovation Principle requires that the innovation dimension is considered when
  preparing and implementing EU legislation". The Council of the EU, conclusions on regulatory sandboxes and
  experimentation clauses of 16 November 2020 (13026/20), recall the precautionary principle and the Innovation
  Principle in one paragraph.
- AI Act, Article 3(55): "'AI regulatory sandbox' means a controlled framework set up by a competent authority which
  offers providers or prospective providers of AI systems the possibility to develop, train, validate and test, where
  appropriate in real-world conditions, an innovative AI system, pursuant to a sandbox plan for a limited time under
  regulatory supervision;". Article 57(1), as changed by the Digital Omnibus: "Member States shall ensure that their
  competent authorities establish at least one AI regulatory sandbox at national level, which shall be operational by
  2 August 2027."; before, the date was 2 August 2026. The Council of the EU, press release of 30 June 2026: "The new
  regulation postpones the deadline for the establishment of AI regulatory sandboxes by competent authorities at
  national level until 2 August 2027".
- UK Financial Conduct Authority, Regulatory sandbox lessons learned report, October 2017: the sandbox "took effect from
  June 2016 when we first opened for applications."; it "allows firms to test innovative products, services and
  business models in a live market environment, while ensuring that appropriate safeguards are in place."

The technology and its numbers are made up by the course: the users per year, the test use in a sandbox, the evidence
that use brings, how much evidence is enough, what a change costs each year and the budget, and how long a law takes.
Everything that comes from the learner's code and goes into a picture is shown as fixed labels, numbers the course
formats, or passed through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-pacing-problem"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def known(uses, needed):
    shares = []
    total = 0
    for u in uses:
        total = total + u
        shares.append(min(1, total / needed))
    return shares


def window(known, cost, enough, budget):
    years = []
    for t in range(len(known)):
        if known[t] >= enough and cost[t] <= budget:
            years.append(t)
    return years


def start_by(window, lag):
    latest = None
    for year in window:
        start = year - lag
        if start >= 0:
            latest = start
    return latest


# A made-up technology over eleven years, year 0 to year 10: thousands of users in each year.
USERS = [1, 3, 8, 20, 40, 70, 100, 120, 130, 135, 140]
# Thousands of user-years of test use in a sandbox, in years 1 and 2, without the technology spreading.
TESTS = [0, 40, 60, 0, 0, 0, 0, 0, 0, 0, 0]
NEEDED = 160    # thousands of user-years of use that show the harms well enough
ENOUGH = 0.8    # the share of the needed evidence at which a lawmaker knows enough to act
COST = [0.1, 0.3, 0.8, 2, 4, 7, 10, 12, 13, 13.5, 14]   # millions of euros that a change would cost each year
BUDGET = 5      # millions of euros that a change may cost
LAGS = [1, 2, 3, 4, 5]   # years that a law takes, from the start of the work until it takes effect


def with_tests() -> list:
    """The use in each year with the sandbox: the users plus the test use."""
    return [u + t for u, t in zip(USERS, TESTS)]


def numbers() -> dict:
    """The numbers the lesson's text names."""
    plain = known(USERS, NEEDED)
    tested = known(with_tests(), NEEDED)
    first = {name: next((t for t, k in enumerate(shares) if k >= ENOUGH), None)
             for name, shares in (("plain", plain), ("tested", tested))}
    win = {"plain": window(plain, COST, ENOUGH, BUDGET), "tested": window(tested, COST, ENOUGH, BUDGET)}
    return {
        "plain": plain,
        "tested": tested,
        "first": first,
        "window": win,
        "start": {lag: start_by(win["tested"], lag) for lag in LAGS},
        "start_plain": {lag: start_by(win["plain"], lag) for lag in LAGS},
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:640px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "title": "Too early or too late",
        "caption": "what is known about a new technology, and what a change to it costs, over time",
        "known": "what is known",
        "cost": "what a change costs",
        "time": "time",
        "early": ("early: easy to change,", "little known"),
        "late": ("late: much known,", "hard to change"),
        "sandbox": ("a sandbox:", "learn earlier, at small scale"),
        "law": "a law takes years",
        "pacing": "the pacing problem",
        "alt": "Two curves over time. What is known about a new technology's harms rises fast at first and then levels "
               "off near the top. What a change to the technology costs starts near zero and rises ever faster as it "
               "spreads. Early on, a change is easy but little is known; late, much is known but a change is hard. An "
               "arrow between the curves points to the left, at the curve of what is known: a sandbox lets a "
               "regulator learn earlier, at small scale. Below the axis, a bar shows that a law takes years to make: the pacing problem.",
    },
    "nl": {
        "title": "Te vroeg of te laat",
        "caption": "wat er bekend is over een nieuwe technologie, en wat een wijziging kost, door de tijd",
        "known": "wat bekend is",
        "cost": "wat een wijziging kost",
        "time": "tijd",
        "early": ("vroeg: makkelijk te wijzigen,", "weinig bekend"),
        "late": ("laat: veel bekend,", "moeilijk te wijzigen"),
        "sandbox": ("een sandbox:", "eerder leren, op kleine schaal"),
        "law": "een wet kost jaren",
        "pacing": "het pacing problem",
        "alt": "Twee krommen door de tijd. Wat er bekend is over de schade van een nieuwe technologie stijgt eerst snel "
               "en vlakt dan af bij de top. Wat een wijziging van de technologie kost begint bij nul en stijgt steeds "
               "sneller naarmate de technologie zich verspreidt. In het begin is een wijziging makkelijk, maar is er "
               "weinig bekend; later is er veel bekend, maar is een wijziging moeilijk. Een pijl tussen de krommen "
               "wijst naar links, naar de kromme van wat bekend is: met een sandbox leert een toezichthouder eerder, op kleine schaal. "
               "Onder de as laat een balk zien dat een wet jaren kost: het pacing problem.",
    },
}

_IX0, _IX1, _IY0, _IY1 = 40.0, 296.0, 44.0, 140.0   # the plane: x for time 0 to 10, y for 1 (top) to 0 (bottom)


def _ix(t: float) -> float:
    return _IX0 + (_IX1 - _IX0) * t / 10


def _iy(v: float) -> float:
    return _IY1 - (_IY1 - _IY0) * v


def _idea_known(t: float) -> float:
    return 1 - math.exp(-t / 2.2)


def _idea_cost(t: float) -> float:
    return 0.85 * (t / 10) ** 2


def idea_picture(lang: str) -> str:
    """Two curves over time, what is known and what a change costs, with a sandbox that learns earlier and the time a
    law takes: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2)]
    parts += [_line(_IX0, _IY1, _IX1 + 6, _IY1, ink2, 0.8), _line(_IX0, _IY0 - 6, _IX0, _IY1, ink2, 0.8),
              _t(_IX1 + 8, _IY1 + 2, w["time"], 5.8, 500, ink2)]
    for curve, width, color in ((_idea_known, 1.6, ink), (_idea_cost, 1.6, ink2)):
        points = " ".join(f"{_ix(k / 4):.1f},{_iy(curve(k / 4)):.1f}" for k in range(41))
        parts.append(f'<polyline points="{points}" style="fill:none;stroke:{color};stroke-width:{width}"/>')
    parts += [_t(_IX1, _iy(_idea_known(10)) - 4, w["known"], 6.3, 700, ink, "end"),
              _t(_ix(8.6) - 6, _iy(_idea_cost(8.6)) + 2, w["cost"], 6.3, 700, ink2, "end")]
    # a sandbox moves what is known to the left: an arrow between the two curves that points at what is known
    y = _iy(0.5)
    parts += [_line(_ix(3.6), y, _ix(1.8) + 4, y, ink, 1.0),
              f'<polygon points="{_ix(1.8) + 4:.1f},{y - 3:.1f} {_ix(1.8) + 4:.1f},{y + 3:.1f} {_ix(1.8):.1f},{y:.1f}" '
              f'style="fill:{ink}"/>',
              _t(_ix(3.6) + 4, y + 2, w["sandbox"][0], 5.6, 600, ink),
              _t(_ix(3.6) + 4, y + 9, w["sandbox"][1], 5.6, 500, ink)]
    # early and late, under the axis
    parts += [_t(_IX0, _IY1 + 12, w["early"][0], 5.8, 600, ink2), _t(_IX0, _IY1 + 20, w["early"][1], 5.8, 600, ink2),
              _t(_IX1, _IY1 + 12, w["late"][0], 5.8, 600, ink2, "end"),
              _t(_IX1, _IY1 + 20, w["late"][1], 5.8, 600, ink2, "end")]
    # a law takes years
    y = _IY1 + 32
    parts += [_rect(_ix(5.5), y, _ix(8.5) - _ix(5.5), 8, "none", ink, rx=2),
              _t(_ix(5.5) - 5, y + 6.5, w["law"], 5.8, 600, ink, "end"),
              _t((_ix(5.5) + _ix(8.5)) / 2, y + 19, w["pacing"], 5.8, 500, ink2, "middle")]
    return _svg(y + 26, w["alt"], parts)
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
        "known": {
            "title": "Your known() for the made-up technology",
            "intro": "For each year, the share of the needed evidence that your `known` gives: without a sandbox, "
                     "and with the test use of a sandbox in years 1 and 2. The line marks 0.8, the share at which the "
                     "course says enough is known. The technology and its numbers are made up by the course.",
            "none": "Your `known` does not give a list with a number for each year yet, so there is nothing to draw.",
            "right": "Right: enough is known from year 5 without a sandbox, and from year 3 with one, since the tests "
                     "in years 1 and 2 add 100 thousand user-years of use without new users. Who carries the risk of "
                     "the tests in a sandbox?",
            "nocap": "Your `known` goes above 1 once the use adds up to more than `needed`, so it says that more than "
                     "all of the needed evidence is in. Where should a share stop?",
            "this_year": "Your `known` looks only at the use of each year, so it can fall from one year to the next. "
                         "Can evidence that came in once be lost again?",
            "off": "Some of your dots differ from the course's, drawn in the color of a mistake beside a dashed line "
                   "where the course puts them. Does your `known` add up the use of all years so far?",
            "elsewhere": "Right for the made-up technology, but not on the other cases of the check. What does the "
                         "check say?",
        },
        "window": {
            "title": "Your window() for the made-up technology",
            "intro": "For each year, a dot on top when enough is known and a dot below when a change costs at most 5 "
                     "million euros, filled when it holds, and a box around each year that your `window` gives.",
            "none": "Your `window` does not give a list of years from 0 to 10 yet, so there is nothing to draw.",
            "right": "Right: without a sandbox, no year has both enough known and a change that costs at most 5 "
                     "million euros; by year 5, when enough is known, a change costs 7 million. With the sandbox, "
                     "years 3 and 4 are open. What could a lawmaker do when no window opens at all?",
            "nocost": "Your `window` looks only at what is known, so it keeps years in which a change already costs "
                      "more than the budget. Which second thing must hold?",
            "or": "Your `window` keeps a year when enough is known or a change is affordable, so one of the two is "
                  "enough. Must both hold, or one of the two?",
            "cost": "Your `window` looks only at the cost, so it keeps years in which too little is known to act. "
                    "Which second thing must hold?",
            "flipped": "Your `window` keeps the years in which too little is known. In which years does a lawmaker "
                       "know enough?",
            "off": "Some of your boxes differ from the course's, drawn in the color of a mistake, with a dashed box "
                   "where the course has a year you left out. Which two things must hold in a year?",
            "elsewhere": "Right for the made-up technology, but not on the other cases of the check. What does the "
                         "check say?",
        },
        "start_by": {
            "title": "Your start_by() for laws that take 1 to 5 years",
            "intro": "The window of the made-up technology with a sandbox, years 3 and 4, and for each length of a "
                     "law the start that your `start_by` gives, with a bar to the year in which the law takes effect.",
            "none": "Your `start_by` does not give a whole number or `None` for each length yet, so there is nothing "
                    "to draw.",
            "right": "Right: a law that takes 2 years must be started by year 2, when only 70% of the needed "
                     "evidence is in, and one that takes 5 years comes too late, since it would have to start before "
                     "year 0. On what evidence must a lawmaker then decide?",
            "strict": "Your `start_by` does not let a law start in year 0, so the law that takes 4 years comes too "
                      "late. Is year 0 a year in which work can start?",
            "flipped": "Your `start_by` keeps the starts before year 0, and none of the others. Which starts are "
                       "possible?",
            "first": "Your `start_by` keeps the first possible start, not the last one. By which year must work start "
                     "at the latest?",
            "off": "Some of your starts differ from the course's, drawn in the color of a mistake beside a dashed "
                   "bar where the course puts them. When does a law that starts in year `start` take effect?",
            "elsewhere": "Right for the made-up technology, but not on the other cases of the check. What does the "
                         "check say?",
        },
        "yours": {"known": "your known()", "window": "your window()", "start_by": "your start_by()"},
        "scenarios": ("without a sandbox", "with a sandbox"),
        "enough": "enough",
        "year": "year",
        "first": "enough known: {a} without a sandbox, {b} with one",
        "from": "from year {t}",
        "never": "never",
        "legend": ("enough known", "change within budget"),
        "win": "window: {a} without a sandbox, {b} with one",
        "no_window": "none",
        "one": "year {a}",
        "two": "years {a} and {b}",
        "range": "years {a} to {b}",
        "many": "years {a} and {b}",
        "window_label": "window with a sandbox",
        "lag": "a law of {n} years",
        "lag_one": "a law of 1 year",
        "too_late": "too late",
        "starts": "latest start: {rows}",
        "alt_known": "your known gives: without a sandbox {a}; with a sandbox {b}",
        "alt_window": "your window gives: without a sandbox {a}; with a sandbox {b}",
        "alt_start": "your start_by gives, for laws of 1 to 5 years: {rows}",
    },
    "nl": {
        "known": {
            "title": "Je known() voor de verzonnen technologie",
            "intro": "Per jaar het deel van het benodigde bewijs dat je `known` geeft: zonder sandbox, en met het "
                     "testgebruik van een sandbox in jaar 1 en 2. De lijn staat bij 0,8, het deel waarbij volgens de "
                     "course genoeg bekend is. De technologie en de getallen zijn verzonnen door de course.",
            "none": "Je `known` geeft nog geen lijst met een getal voor elk jaar, dus er is niets te tekenen.",
            "right": "Goed: zonder sandbox is er genoeg bekend vanaf jaar 5, en met een sandbox vanaf jaar 3, omdat "
                     "de tests in jaar 1 en 2 honderdduizend gebruikersjaren aan gebruik toevoegen zonder nieuwe "
                     "gebruikers. Wie draagt het risico van de tests in een sandbox?",
            "nocap": "Je `known` komt boven 1 zodra het gebruik samen meer is dan `needed`, en zegt dan dat er meer "
                     "dan al het benodigde bewijs binnen is. Waar hoort een deel op te houden?",
            "this_year": "Je `known` kijkt alleen naar het gebruik van elk jaar, zodat de waarde van jaar op jaar kan "
                         "dalen. Kan bewijs dat eenmaal binnen is weer verdwijnen?",
            "off": "Sommige stippen wijken af van de course: getekend in de kleur van een fout, naast een gestreepte "
                   "lijn waar de course de stippen zet. Telt je `known` het gebruik van alle jaren tot nu toe op?",
            "elsewhere": "Goed voor de verzonnen technologie, maar niet bij de andere gevallen van de check. Wat zegt "
                         "de check?",
        },
        "window": {
            "title": "Je window() voor de verzonnen technologie",
            "intro": "Per jaar een stip boven als er genoeg bekend is en een stip onder als een wijziging hooguit 5 "
                     "miljoen euro kost, gevuld als dat zo is, en een vak om elk jaar dat je `window` geeft.",
            "none": "Je `window` geeft nog geen lijst van jaren van 0 tot en met 10, dus er is niets te tekenen.",
            "right": "Goed: zonder sandbox is er geen jaar waarin genoeg bekend is en een wijziging hooguit 5 miljoen "
                     "euro kost; in jaar 5, als er genoeg bekend is, kost een wijziging 7 miljoen. Met de sandbox "
                     "staan jaar 3 en 4 open. Wat kan een wetgever doen als er helemaal geen venster is?",
            "nocost": "Je `window` kijkt alleen naar wat er bekend is, en houdt zo jaren over waarin een wijziging al "
                      "meer kost dan het budget. Welk tweede ding moet gelden?",
            "or": "Je `window` houdt een jaar over als er genoeg bekend is of als een wijziging betaalbaar is, zodat "
                  "een van de twee genoeg is. Moeten allebei gelden, of een van de twee?",
            "cost": "Je `window` kijkt alleen naar de kosten, en houdt zo jaren over waarin te weinig bekend is om in "
                    "te grijpen. Welk tweede ding moet gelden?",
            "flipped": "Je `window` houdt de jaren over waarin te weinig bekend is. In welke jaren weet een wetgever "
                       "genoeg?",
            "off": "Sommige vakken wijken af van de course: getekend in de kleur van een fout, met een gestreept vak "
                   "waar de course een jaar heeft dat je wegliet. Welke twee dingen moeten in een jaar gelden?",
            "elsewhere": "Goed voor de verzonnen technologie, maar niet bij de andere gevallen van de check. Wat zegt "
                         "de check?",
        },
        "start_by": {
            "title": "Je start_by() voor wetten van 1 tot 5 jaar",
            "intro": "Het venster van de verzonnen technologie met een sandbox, jaar 3 en 4, en bij elke duur van een "
                     "wet de start die je `start_by` geeft, met een balk tot het jaar waarin de wet gaat gelden.",
            "none": "Je `start_by` geeft nog niet bij elke duur een heel getal of `None`, dus er is niets te "
                    "tekenen.",
            "right": "Goed: aan een wet van 2 jaar moet het werk uiterlijk in jaar 2 beginnen, als slechts 70% van "
                     "het benodigde bewijs binnen is, en een wet van 5 jaar komt te laat, omdat het werk dan eerder "
                     "dan jaar 0 had moeten beginnen. Op welk bewijs moet een wetgever dan beslissen?",
            "strict": "Je `start_by` laat geen wet in jaar 0 beginnen, zodat de wet van 4 jaar te laat komt. Is jaar "
                      "0 een jaar waarin het werk kan beginnen?",
            "flipped": "Je `start_by` houdt de starts eerder dan jaar 0 over, en geen van de andere. Welke starts zijn "
                       "mogelijk?",
            "first": "Je `start_by` houdt de eerste mogelijke start over, niet de laatste. Uiterlijk in welk jaar "
                     "moet het werk beginnen?",
            "off": "Sommige starts wijken af van de course: getekend in de kleur van een fout, naast een gestreepte "
                   "balk waar de course de start zet. Wanneer gaat een wet die in jaar `start` begint gelden?",
            "elsewhere": "Goed voor de verzonnen technologie, maar niet bij de andere gevallen van de check. Wat zegt "
                         "de check?",
        },
        "yours": {"known": "je known()", "window": "je window()", "start_by": "je start_by()"},
        "scenarios": ("zonder sandbox", "met een sandbox"),
        "enough": "genoeg",
        "year": "jaar",
        "first": "genoeg bekend: {a} zonder sandbox, {b} met een sandbox",
        "from": "vanaf jaar {t}",
        "never": "nooit",
        "legend": ("genoeg bekend", "wijziging binnen budget"),
        "win": "venster: {a} zonder sandbox, {b} met een sandbox",
        "no_window": "geen",
        "one": "jaar {a}",
        "two": "jaar {a} en {b}",
        "range": "jaar {a} tot en met {b}",
        "many": "jaar {a} en {b}",
        "window_label": "venster met een sandbox",
        "lag": "een wet van {n} jaar",
        "lag_one": "een wet van 1 jaar",
        "too_late": "te laat",
        "starts": "uiterlijke start: {rows}",
        "alt_known": "je known geeft: zonder sandbox {a}; met een sandbox {b}",
        "alt_window": "je window geeft: zonder sandbox {a}; met een sandbox {b}",
        "alt_start": "je start_by geeft, voor wetten van 1 tot 5 jaar: {rows}",
    },
}


_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _num(x: float, lang: str, digits: int = 2) -> str:
    """x with at most `digits` decimals, without trailing zeros, in the language's notation."""
    out = f"{x:.{digits}f}".rstrip("0").rstrip(".") if digits else f"{x:.0f}"
    return out.replace(".", ",") if lang == "nl" else out


def _is_number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _like(got, args: list, make) -> bool:
    """True when got is what make gives on each of args."""
    return check.same_value(got, [make(*copy.deepcopy(a)) for a in args])


def _years(years: list, lang: str) -> str:
    """A list of years as words: none, year 3, years 3 and 4, years 5 to 10."""
    w = YOURS_TEXT[lang]
    years = sorted(set(years))
    if not years:
        return w["no_window"]
    if len(years) == 1:
        return w["one"].format(a=years[0])
    if len(years) == 2:
        return w["two"].format(a=years[0], b=years[1])
    if years == list(range(years[0], years[-1] + 1)):
        return w["range"].format(a=years[0], b=years[-1])
    return w["many"].format(a=", ".join(str(y) for y in years[:-1]), b=years[-1])


_KX0, _KX1, _KY0, _KY1 = 52.0, 300.0, 44.0, 134.0   # the plane of known(): years 0 to 10, shares 1 (top) to 0


def _kx(t: float) -> float:
    return _KX0 + (_KX1 - _KX0) * t / 10


def _ky(v: float) -> float:
    return _KY1 - (_KY1 - _KY0) * min(max(v, 0.0), 1.12)


def known_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["known"]
    fn = _fn(seen)
    args = [(list(USERS), NEEDED), (with_tests(), NEEDED)]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if (type(got) is not list or not all(isinstance(g, (list, tuple)) and len(g) == len(USERS)
                                         and all(_is_number(v) for v in g) for g in got)):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    got = [list(g) for g in got]
    want = [known(*a) for a in args]
    off = not check.same_value(got, want)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["known"], 6.3, 700, loss if off else pred, "end")]
    # the legend: an open dot without a sandbox, a filled dot with one
    for k, name in enumerate(words_["scenarios"]):
        x = 8 + 110 * k
        fill = "var(--ea-page)" if k == 0 else pred
        parts += [f'<circle cx="{x + 3:.1f}" cy="24" r="2.4" style="fill:{fill};stroke:{pred};stroke-width:1"/>',
                  _t(x + 9, 26, name, 5.8, 600, ink)]
    parts += [_line(_KX0, _KY1, _KX1, _KY1, ink3, 0.6)]
    for t in (0, 5, 10):
        parts.append(_t(_kx(t), _KY1 + 9, f"{words_['year']} {t}", 5.2, 500, ink2, "middle"))
    for v in (0, ENOUGH, 1):
        parts.append(_t(_KX0 - 6, _ky(v) + 2, _num(v, lang), 5.2, 500, ink2, "end"))
    parts += [_line(_KX0, _ky(ENOUGH), _KX1, _ky(ENOUGH), ink3, 0.8),
              _t(_KX1 + 3, _ky(ENOUGH) + 2, words_["enough"], 5.2, 500, ink2)]
    for k, (g, c) in enumerate(zip(got, want)):
        same = check.same_value(g, c)
        if not same:
            points = " ".join(f"{_kx(t):.1f},{_ky(v):.1f}" for t, v in enumerate(c))
            parts.append(f'<polyline points="{points}" style="fill:none;stroke:{ink};stroke-width:1;'
                         f'stroke-dasharray:2 1.5"/>')
        points = " ".join(f"{_kx(t):.1f},{_ky(v):.1f}" for t, v in enumerate(g))
        parts.append(f'<polyline points="{points}" style="fill:none;stroke:{pred if same else loss};'
                     f'stroke-width:1.2"/>')
        for t, (v, cv) in enumerate(zip(g, c)):
            color = pred if math.isclose(v, cv, abs_tol=1e-9) else loss
            fill = "var(--ea-page)" if k == 0 else color
            parts.append(f'<circle cx="{_kx(t):.1f}" cy="{_ky(v):.1f}" r="2.4" style="fill:{fill};stroke:{color};'
                         f'stroke-width:1"/>')

    def first(shares):
        t = next((t for t, v in enumerate(shares) if v >= ENOUGH), None)
        return words_["never"] if t is None else words_["from"].format(t=t)

    y = _KY1 + 24
    parts.append(_t(8, y, words_["first"].format(a=first(got[0]), b=first(got[1])), 6.3, 700, loss if off else pred))

    def no_cap(uses, needed):
        out, total = [], 0
        for u in uses:
            total += u
            out.append(total / needed)
        return out

    def this_year(uses, needed):
        return [min(1, u / needed) for u in uses]

    note = (_note(w["nocap"], _LOSS_UI) if off and _like(got, args, no_cap) else
            _note(w["this_year"], _LOSS_UI) if off and _like(got, args, this_year) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, known) else _note(w["right"]))
    rows = ["[" + ", ".join(_num(v, lang) for v in g) + "]" for g in got]
    alt = words_["alt_known"].format(a=rows[0], b=rows[1])
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_WX0, _WCELL = 96.0, 20.0   # where the cells of the years start, and their width


def window_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["window"]
    fn = _fn(seen)
    f = numbers()
    args = [(f["plain"], list(COST), ENOUGH, BUDGET), (f["tested"], list(COST), ENOUGH, BUDGET)]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if (type(got) is not list or not all(isinstance(g, (list, tuple)) and all(
            isinstance(v, int) and not isinstance(v, bool) and 0 <= v < len(USERS) for v in g) for g in got)):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    got = [list(g) for g in got]
    want = [window(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["window"], 6.3, 700, loss if off else pred, "end")]
    # the legend: a dot on top for what is known, a dot below for the cost
    for k, label in enumerate(words_["legend"]):
        x = 8 + 100 * k
        for row in (0, 1):
            filled = row == k
            parts.append(f'<circle cx="{x + 3:.1f}" cy="{20 + 6 * row:.1f}" r="1.8" style="fill:'
                         f'{ink if filled else "none"};stroke:{ink if filled else ink3};stroke-width:0.8"/>')
        parts.append(_t(x + 9, 25, label, 5.6, 500, ink2))
    for t in range(len(USERS)):
        parts.append(_t(_WX0 + _WCELL * t + _WCELL / 2, 38, str(t), 5.4, 600, ink2, "middle"))
    y = 42.0
    for k, (name, a, g, c) in enumerate(zip(words_["scenarios"], args, got, want)):
        parts.append(_t(8, y + 14, name, 6.0, 700, ink))
        for t in range(len(USERS)):
            x = _WX0 + _WCELL * t
            for row, holds in ((0, a[0][t] >= ENOUGH), (1, a[1][t] <= BUDGET)):
                parts.append(f'<circle cx="{x + _WCELL / 2:.1f}" cy="{y + 7 + 10 * row:.1f}" r="2" '
                             f'style="fill:{ink if holds else "none"};stroke:{ink if holds else ink3};'
                             f'stroke-width:0.8"/>')
            if t in g:
                parts.append(_rect(x + 2, y + 1, _WCELL - 4, 22, "none", pred if t in c else loss, rx=3))
            elif t in c:
                parts.append(_rect(x + 2, y + 1, _WCELL - 4, 22, "none", ink, "2 1.5", rx=3))
        y += 30
    y += 8
    parts.append(_t(8, y, words_["win"].format(a=_years(got[0], lang), b=_years(got[1], lang)), 6.3, 700,
                    loss if off else pred))

    def make(cond):
        return lambda k, c, e, b: [t for t in range(len(k)) if cond(k[t], c[t], e, b)]

    note = (_note(w["nocost"], _LOSS_UI) if off and _like(got, args, make(lambda k, c, e, b: k >= e)) else
            _note(w["or"], _LOSS_UI) if off and _like(got, args, make(lambda k, c, e, b: k >= e or c <= b)) else
            _note(w["cost"], _LOSS_UI) if off and _like(got, args, make(lambda k, c, e, b: c <= b)) else
            _note(w["flipped"], _LOSS_UI) if off and _like(got, args, make(lambda k, c, e, b: k < e and c <= b)) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, window) else _note(w["right"]))
    alt = words_["alt_window"].format(a=_years(got[0], lang), b=_years(got[1], lang))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_SX0, _SSTEP = 110.0, 19.0   # where year 0 of a timeline sits, and the step from one year to the next


def _sx(t: float) -> float:
    return _SX0 + _SSTEP * min(max(t, -0.5), 10.5)


def start_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["start_by"]
    fn = _fn(seen)
    win = numbers()["window"]["tested"]
    args = [(list(win), lag) for lag in LAGS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not all(g is None or (isinstance(g, int) and not isinstance(g, bool)) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [start_by(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["start_by"], 6.3, 700, loss if off else pred, "end")]
    for t in (0, 5, 10):
        parts.append(_t(_sx(t), 26, f"{words_['year']} {t}", 5.2, 500, ink2, "middle"))
    top, row = 32.0, 18.0
    bottom = top + row * len(LAGS)
    parts += [_rect(_sx(win[0]) - _SSTEP / 2, top, _SSTEP * len(win), bottom - top, "none", ink3, rx=2),
              _t(_sx(win[0]) - _SSTEP / 2, bottom + 7, words_["window_label"], 5.2, 500, ink2)]
    rows = []
    for i, (lag, g, c) in enumerate(zip(LAGS, got, want)):
        y = top + row * i + row / 2
        label = words_["lag_one"] if lag == 1 else words_["lag"].format(n=lag)
        parts += [_t(8, y + 2, label, 5.9, 600, ink), _line(_sx(0), y, _sx(10), y, ink3, 0.4)]
        color = pred if g == c else loss
        if g != c:
            if c is None:
                parts.append(_rect(_sx(0) - 33, y - 6, 31, 11, "none", ink, "2 1.5", rx=3))
            else:
                parts.append(_rect(_sx(c) - 3, y - 4, _sx(c + lag) - _sx(c) + 6, 8, "none", ink, "2 1.5", rx=3))
        if g is None:
            parts.append(_t(_sx(0) - 5, y + 2, words_["too_late"], 5.6, 700, color, "end"))
        else:
            parts += [_line(_sx(g), y, _sx(g + lag), y, color, 2.0),
                      f'<circle cx="{_sx(g):.1f}" cy="{y:.1f}" r="2.8" style="fill:{color}"/>',
                      f'<circle cx="{_sx(g + lag):.1f}" cy="{y:.1f}" r="2" style="fill:var(--ea-page);'
                      f'stroke:{color};stroke-width:1"/>']
        rows.append(words_["too_late"] if g is None else str(g))
    y = bottom + 16
    parts.append(_t(8, y, words_["starts"].format(rows=", ".join(rows)), 6.3, 700, loss if off else pred))

    def make(cond, first=False):
        def run(window_, lag):
            latest = None
            for year in window_:
                start = year - lag
                if cond(start) and not (first and latest is not None):
                    latest = start
            return latest
        return run

    note = (_note(w["strict"], _LOSS_UI) if off and _like(got, args, make(lambda s: s > 0)) else
            _note(w["flipped"], _LOSS_UI) if off and _like(got, args, make(lambda s: s <= 0)) else
            _note(w["first"], _LOSS_UI) if off and _like(got, args, make(lambda s: s >= 0, True)) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, start_by) else _note(w["right"]))
    alt = words_["alt_start"].format(rows=", ".join(rows))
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

# exercise 1: known, the share of the needed evidence that the use so far has brought, at most 1
def _kn(fill: str) -> str:
    return ("def known(uses, needed):\n    shares = []\n    total = 0\n    for u in uses:\n        total = total + u\n"
            f"        shares.append({fill})\n    return shares\n")


_KN_START = _kn("...")
_KN = _kn("min(1, total / needed)")
_KN_NOCAP = _kn("total / needed")
_KN_THIS_YEAR = _kn("min(1, u / needed)")
_KN_UNITS = _kn("min(total, needed)")
_KN_MAX = _kn("max(1, total / needed)")
_KN_LIST = _kn("min(1, uses / needed)")


# exercise 2: window, the years in which enough is known and a change is affordable
def _wi(fill: str) -> str:
    return ("def window(known, cost, enough, budget):\n    years = []\n    for t in range(len(known)):\n"
            f"        if {fill}:\n            years.append(t)\n    return years\n")


_WI_START = _wi("...")
_WI = _wi("known[t] >= enough and cost[t] <= budget")
_WI_NOCOST = _wi("known[t] >= enough")
_WI_OR = _wi("known[t] >= enough or cost[t] <= budget")
_WI_COST = _wi("cost[t] <= budget")
_WI_FLIPPED = _wi("known[t] < enough and cost[t] <= budget")
_WI_LIST = _wi("known >= enough and cost <= budget")


# exercise 3: start_by, the last start of a law that still takes effect inside the window
def _sb(fill: str) -> str:
    return ("def start_by(window, lag):\n    latest = None\n    for year in window:\n        start = year - lag\n"
            f"        if {fill}:\n            latest = start\n    return latest\n")


_SB_START = _sb("...")
_SB = _sb("start >= 0")
_SB_STRICT = _sb("start > 0")
_SB_FLIPPED = _sb("start <= 0")
_SB_FIRST = _sb("start >= 0 and latest == None")
_SB_NONE = _sb("start >= latest")

# In the visible cases of known, the use never adds up to more than needed, so that a function without the cap of 1
# gives the same; the hidden cases have the made-up technology, whose use adds up to more.
# In the visible cases of window, a change is affordable in every year, so that a function that forgets the cost gives
# the same; the hidden cases have the made-up technology, whose cost rises above the budget.
# In the visible cases of start_by, only one start is possible, so that a function that keeps the first possible start
# gives the same; the hidden cases have the window of the made-up technology, with two possible starts.


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _list_math(e: BaseException) -> bool:
    """A TypeError from arithmetic on the whole list: `uses / needed`."""
    return isinstance(e, TypeError) and "'list'" in str(e) and "/" in str(e)


def _list_compare(e: BaseException) -> bool:
    """A TypeError from comparing the whole list with a number: `known >= enough`."""
    return isinstance(e, TypeError) and "'list'" in str(e) and ("<" in str(e) or ">" in str(e))


def _none_compare(e: BaseException) -> bool:
    """A TypeError from comparing a number with None: `start >= latest` while latest is still None."""
    return isinstance(e, TypeError) and "NoneType" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "known": FunctionBox(
        name="known",
        function="known",
        start=_KN_START,
        solution=_KN,
        visible=[([10, 20], 40), ([5, 5, 10], 40), ([], 10)],
        hidden=[(list(USERS), NEEDED), (with_tests(), NEEDED), ([30, 20], 40), ([0, 0, 8], 4), ([50], 10)],
        first=[_DOTS],
        picture=known_picture,
        mistakes=[
            Mistake("this_year", wrong=_KN_THIS_YEAR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the use of one "
                       "year by `needed`, and not the use of all years so far. Which name holds the use so far?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt het gebruik van één jaar "
                       "door `needed`, en niet het gebruik van alle jaren tot nu toe. Welke naam houdt het gebruik "
                       "tot nu toe bij?"),
            Mistake("units", wrong=_KN_UNITS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the use itself, in "
                       "thousands of user-years, and not a share of `needed`. How do you turn the use into a share?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het gebruik zelf, in "
                       "duizenden gebruikersjaren, en geen deel van `needed`. Hoe maak je van het gebruik een deel?"),
            Mistake("max", wrong=_KN_MAX,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `max` gives the larger of the two, so "
                       "every share is at least 1. Which of `min` and `max` keeps a share from going above 1?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `max` geeft de grootste van de twee, zodat "
                       "elk deel minstens 1 is. Welke van `min` en `max` houdt een deel onder of op 1?"),
            Mistake("list", error=_list_math,
                    en="With `{call}`, your function stops with a `TypeError`: `uses` is the whole list, and a list "
                       "cannot be divided by a number. Which name holds the use so far, as one number?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `uses` is de hele lijst, en een lijst kun "
                       "je niet door een getal delen. Welke naam houdt het gebruik tot nu toe bij, als één getal?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of `needed` that the use so far has brought, at most 1.",
                      "nl": "Vervang de `...` door het deel van `needed` dat het gebruik tot nu toe opleverde, "
                            "hooguit 1."},
            "arguments": _args_text("uses, needed", {"en": "a list of uses and a number",
                                                     "nl": "een lijst met gebruik en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function divide the use "
                            "so far by `needed`, and stop at 1?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Deelt je functie het gebruik tot nu "
                            "toe door `needed`, en stopt het deel bij 1?"},
            "almost": {"en": "Right for the cases the check shows first, in which the use never adds up to more than "
                             "`needed`. But `{call}` gives `{got}`, and it should give `{want}`. Can more than all of "
                             "the needed evidence be in?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin het gebruik samen nooit "
                             "meer is dan `needed`. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Kan er "
                             "meer dan al het benodigde bewijs binnen zijn?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: from which year is enough known, without a "
                              "sandbox and with one?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: vanaf welk jaar is er genoeg bekend, "
                              "zonder sandbox en met een sandbox?"},
        },
    ),
    "window": FunctionBox(
        name="window",
        function="window",
        start=_WI_START,
        solution=_WI,
        visible=[([0.5, 0.9, 1], [1, 2, 3], 0.8, 5), ([0.9, 1], [1, 2], 0.8, 5), ([0.1, 0.5], [1, 2], 0.8, 5)],
        hidden=[(known(USERS, NEEDED), list(COST), ENOUGH, BUDGET), (known(with_tests(), NEEDED), list(COST), ENOUGH,
                                                                    BUDGET),
                ([0.8, 0.9], [5, 6], 0.8, 5), ([1, 1], [9, 9], 0.8, 5), ([], [], 0.8, 5)],
        first=[_DOTS],
        picture=window_picture,
        mistakes=[
            Mistake("or", wrong=_WI_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps a year when enough "
                       "is known or when a change is affordable, so one of the two is enough. Must both hold, or one "
                       "of the two?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt een jaar over als er "
                       "genoeg bekend is of als een wijziging betaalbaar is, zodat een van de twee genoeg is. Moeten "
                       "allebei gelden, of een van de twee?"),
            Mistake("cost", wrong=_WI_COST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function looks only at the cost, so "
                       "it keeps years in which too little is known. Which second thing must hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie kijkt alleen naar de kosten, en "
                       "houdt zo jaren over waarin te weinig bekend is. Welk tweede ding moet gelden?"),
            Mistake("flipped", wrong=_WI_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the years in which "
                       "too little is known. In which years does a lawmaker know enough?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt de jaren over waarin te "
                       "weinig bekend is. In welke jaren weet een wetgever genoeg?"),
            Mistake("list", error=_list_compare,
                    en="With `{call}`, your function stops with a `TypeError`: `known` and `cost` are whole lists, "
                       "and a list cannot be compared with a number. Which item of each list belongs to year `t`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `known` en `cost` zijn hele lijsten, en "
                       "een lijst kun je niet met een getal vergelijken. Welk element van elke lijst hoort bij jaar "
                       "`t`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: in year `t`, enough is known, and a change costs no "
                            "more than the budget.",
                      "nl": "Vervang de `...` door een voorwaarde: in jaar `t` is er genoeg bekend, en kost een "
                            "wijziging niet meer dan het budget."},
            "arguments": _args_text("known, cost, enough, budget", {"en": "two lists and two numbers",
                                                                    "nl": "twee lijsten en twee getallen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep a year only "
                            "when enough is known and a change is affordable?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie een jaar alleen over "
                            "als er genoeg bekend is en een wijziging betaalbaar is?"},
            "almost": {"en": "Right for the cases the check shows first, in which a change is affordable in every "
                             "year. But `{call}` gives `{got}`, and it should give `{want}`. What happens to a year "
                             "in which a change costs more than the budget?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin een wijziging elk jaar "
                             "betaalbaar is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat gebeurt er "
                             "met een jaar waarin een wijziging meer kost dan het budget?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: why is there no window without a sandbox?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waarom is er zonder sandbox geen "
                              "venster?"},
        },
    ),
    "start_by": FunctionBox(
        name="start_by",
        function="start_by",
        start=_SB_START,
        solution=_SB,
        visible=[([5], 1), ([2, 6], 3), ([1, 7], 2)],
        hidden=[([3, 4], lag) for lag in LAGS] + [([], 2), ([4], 4), ([1, 2], 3), ([0, 1, 2], 0)],
        first=[_DOTS],
        picture=start_picture,
        mistakes=[
            Mistake("flipped", wrong=_SB_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the starts before "
                       "year 0, and none of the others. Which starts are possible?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt de starts eerder dan jaar "
                       "0 over, en geen van de andere. Welke starts zijn mogelijk?"),
            Mistake("strict", wrong=_SB_STRICT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function leaves out a start in year "
                       "0, so it says that the law comes too late. Can work on a law start in year 0?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat een start in jaar 0 weg, en "
                       "zegt zo dat de wet te laat komt. Kan het werk aan een wet in jaar 0 beginnen?"),
            Mistake("none", error=_none_compare,
                    en="With `{call}`, your function stops with a `TypeError`: in the first round, `latest` is still "
                       "`None`, and a number cannot be compared with `None`. With which number should `start` be "
                       "compared?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: in de eerste ronde is `latest` nog `None`, "
                       "en een getal kun je niet met `None` vergelijken. Met welk getal moet je `start` "
                       "vergelijken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the start is not before year 0.",
                      "nl": "Vervang de `...` door een voorwaarde: de start ligt niet eerder dan jaar 0."},
            "arguments": _args_text("window, lag", {"en": "a list of years and a number",
                                                    "nl": "een lijst van jaren en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep every start "
                            "from year 0 on, so that the last one stays?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie elke start vanaf "
                            "jaar 0 over, zodat de laatste blijft staan?"},
            "almost": {"en": "Right for the cases the check shows first, in which only one start is possible. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. By which year must work start at "
                             "the latest: the first possible start, or the last?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin slechts één start mogelijk "
                             "is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Uiterlijk in welk jaar moet "
                             "het werk beginnen: bij de eerste mogelijke start, of bij de laatste?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how much was known in the year in which work on "
                              "a law of 2 years must start?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel was er bekend in het jaar waarin "
                              "het werk aan een wet van 2 jaar moet beginnen?"},
        },
    ),
}

# The lesson is done when these are correct. "sandbox" is the choice question at the end.
REQUIRED = ["known", "window", "start_by", "sandbox"]

_KN_RETURN = "    return shares"
_WI_RETURN = "    return years"
_SB_RETURN = "    return latest"

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("known", _KN_START, "empty", None),
    ("known", "", "empty", None),
    ("known", _KN, "correct", None),
    ("known", _kn("min(total / needed, 1)"), "correct", None),
    ("known", _kn("total / needed if total < needed else 1"), "correct", None),
    ("known", _KN_NOCAP, "almost", None),
    ("known", _kn("total / needed * 1"), "almost", None),
    ("known", _KN_THIS_YEAR, "wrong", "this_year"),
    ("known", _KN_UNITS, "wrong", "units"),
    ("known", _KN_MAX, "wrong", "max"),
    ("known", _KN_LIST, "error", "list"),
    ("known", _kn("total"), "wrong", None),
    ("known", _kn("min(1, total /"), "error", None),
    ("known", _KN.replace("def known(uses, needed):", "def known(uses):"), "error", "arguments"),
    ("known", _KN.replace(_KN_RETURN, "    if total == -1:\n        return shares"), "wrong", "unreached"),
    ("known", _KN.replace(_KN_RETURN, "    found = shares"), "wrong", "no-return"),
    ("known", _KN.replace(_KN_RETURN, "    print(shares)"), "wrong", "prints"),
    ("known", _KN.replace(_KN_RETURN, "    more = ...\n" + _KN_RETURN), "wrong", "dots-left"),
    ("known", "x = 1\n", "wrong", "no-function"),
    ("window", _WI_START, "empty", None),
    ("window", "", "empty", None),
    ("window", _WI, "correct", None),
    ("window", _wi("cost[t] <= budget and known[t] >= enough"), "correct", None),
    ("window", _wi("not known[t] < enough and not cost[t] > budget"), "correct", None),
    ("window", _WI_NOCOST, "almost", None),
    ("window", _wi("enough <= known[t]"), "almost", None),
    ("window", _WI_OR, "wrong", "or"),
    ("window", _WI_COST, "wrong", "cost"),
    ("window", _WI_FLIPPED, "wrong", "flipped"),
    ("window", _WI_LIST, "error", "list"),
    ("window", _wi("t == 1"), "wrong", None),
    ("window", _wi("known[t] >="), "error", None),
    ("window", _WI.replace("def window(known, cost, enough, budget):", "def window(known, cost):"), "error",
     "arguments"),
    ("window", _WI.replace(_WI_RETURN, "    if t == -1:\n        return years"), "wrong", "unreached"),
    ("window", _WI.replace(_WI_RETURN, "    found = years"), "wrong", "no-return"),
    ("window", _WI.replace(_WI_RETURN, "    print(years)"), "wrong", "prints"),
    ("window", _WI.replace(_WI_RETURN, "    more = ...\n" + _WI_RETURN), "wrong", "dots-left"),
    ("window", "x = 1\n", "wrong", "no-function"),
    ("start_by", _SB_START, "empty", None),
    ("start_by", "", "empty", None),
    ("start_by", _SB, "correct", None),
    ("start_by", _sb("year >= lag"), "correct", None),
    ("start_by", _sb("not start < 0"), "correct", None),
    ("start_by", _SB_FIRST, "almost", None),
    ("start_by", _sb("latest == None and year >= lag"), "almost", None),
    ("start_by", _SB_STRICT, "wrong", "strict"),
    ("start_by", _sb("year > lag"), "wrong", "strict"),
    ("start_by", _SB_FLIPPED, "wrong", "flipped"),
    ("start_by", _SB_NONE, "error", "none"),
    ("start_by", _sb("start < 5"), "wrong", None),
    ("start_by", _sb("start >="), "error", None),
    ("start_by", _SB.replace("def start_by(window, lag):", "def start_by(window):"), "error", "arguments"),
    ("start_by", _SB.replace(_SB_RETURN, "    if lag == -1:\n        return latest"), "wrong", "unreached"),
    ("start_by", _SB.replace(_SB_RETURN, "    found = latest"), "wrong", "no-return"),
    ("start_by", _SB.replace(_SB_RETURN, "    print(latest)"), "wrong", "prints"),
    ("start_by", _SB.replace(_SB_RETURN, "    more = ...\n" + _SB_RETURN), "wrong", "dots-left"),
    ("start_by", "x = 1\n", "wrong", "no-function"),
]
