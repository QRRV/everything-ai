"""Checks of the lesson law-united-states: active gives whether an executive order on AI was in force on a day; applies
gives the names of the state AI laws that apply to a company in some states on a day; large_frontier gives whether a
developer, made up by the course, is a large frontier developer under California's SB 53.

Sources, read on 2 December 2026. This lesson is not legal advice; the course paraphrases the sources.
- Executive Order 14148 of 20 January 2025, Initial Rescissions of Harmful Executive Orders and Actions,
  https://www.presidency.ucsb.edu/documents/executive-order-14148-initial-rescissions-harmful-executive-orders-and-actions:
  section 2(ggg) revokes "Executive Order 14110 of October 30, 2023 (Safe, Secure, and Trustworthy Development and Use
  of Artificial Intelligence)", among many other orders.
- Morrison Foerster, 7 November 2023,
  https://www.mofo.com/resources/insights/231107-the-ai-executive-order-presidential-authority: under Executive Order
  14110 and the Defense Production Act, companies that develop dual-use foundation models report their training plans
  and the results of red-team testing to the government; until the Secretary of Commerce sets the conditions, the duty
  covers models trained with "a quantity of computing power that exceeds 10^26 integer or floating-point operations".
- Executive Order 14179 of 23 January 2025, Removing Barriers to American Leadership in Artificial Intelligence,
  https://www.govinfo.gov/content/pkg/DCPD-202500170/html/DCPD-202500170.htm: the policy "to sustain and enhance
  America's global AI dominance".
- Executive Order 14141 of 14 January 2025, Advancing United States Leadership in Artificial Intelligence
  Infrastructure,
  https://www.presidency.ucsb.edu/documents/executive-order-14141-advancing-united-states-leadership-artificial-intelligence:
  sites on federal land for frontier AI data centers. Executive Order 14318 of 23 July 2025, Accelerating Federal
  Permitting of Data Center Infrastructure,
  https://www.presidency.ucsb.edu/documents/executive-order-14318-accelerating-federal-permitting-data-center-infrastructure,
  section 4: Executive Order 14141 "is hereby revoked".
- The White House, 23 July 2025, https://www.whitehouse.gov/releases/2025/07/white-house-unveils-americas-ai-action-plan/:
  America's AI Action Plan, with "over 90 Federal policy actions" in three pillars, Accelerating Innovation, Building
  American AI Infrastructure, and Leading in International Diplomacy and Security. Jones Day, August 2025,
  https://www.jonesday.com/en/insights/2025/08/white-house-issues-executive-orders-on-ai-action-plan: the same day,
  Executive Orders 14318, 14319 (Preventing Woke AI in the Federal Government: agencies buy only AI models that follow
  two principles, truth-seeking and ideological neutrality) and 14320 (Promoting the Export of the American
  AI Technology Stack); the plan asks the budget office to consider a state's AI regulatory climate in funding
  decisions, and does not explicitly preempt state laws.
- Executive Order 14365 of 11 December 2025, Ensuring a National Policy Framework for Artificial Intelligence,
  https://www.presidency.ucsb.edu/documents/executive-order-14365-ensuring-national-policy-framework-for-artificial-intelligence:
  a "minimally burdensome national policy framework for AI"; within 30 days an AI Litigation Task Force of the
  Attorney General to challenge state AI laws; within 90 days a list of onerous state AI laws by the Secretary of
  Commerce, and states on it lose broadband funds that are not for deployment; a proposal for a federal law that
  preempts conflicting state laws, but not state laws on child safety.
- BeevR, 13 November 2026, https://beevr.ai/blog/us-ai-preemption-state-laws-2026: no federal law preempts state AI
  laws yet; in July 2025, the Senate voted 99 to 1 to strip a ten-year freeze on state AI laws from a bill; the White
  House sent a national policy framework for AI to Congress on 20 March 2026, and Congress has not adopted it.
- Federal Trade Commission, 19 May 2026,
  https://ftc.gov/business-guidance/blog/2026/05/take-it-down-act-enforcement-starts-now-what-know-about-ftc-tida: the
  TAKE IT DOWN Act, signed on 19 May 2025; covered platforms must remove an intimate image shared without consent,
  real or a digital forgery, "within 48 hours" of a valid request, from 19 May 2026, enforced by the FTC.
- Future of Privacy Forum, updated 4 February 2026,
  https://fpf.org/blog/californias-sb-53-the-first-frontier-ai-law-explained/, and Cooley, 1 April 2026,
  https://www.cooley.com/news/insight/2026/2026-03-31-new-yorks-frontier-ai-law-gets-a-california-makeover-with-some-key-differences:
  California's SB 53, the Transparency in Frontier Artificial Intelligence Act, signed on 29 September 2025, in effect
  from 1 January 2026; a frontier model is trained with more than 10^26 integer or floating-point operations, fine-tuning
  included; a large frontier developer has annual gross revenues above 500 million dollars, with its affiliates; a
  large frontier developer publishes a frontier AI framework; every frontier developer publishes a transparency report
  and reports a critical safety incident to the Office of Emergency Services within 15 days, or within 24 hours when it
  poses an imminent danger of death or serious injury; whistleblowers are protected; the Attorney General can seek up
  to 1 million dollars per violation. New York's RAISE Act, signed on 19 December 2025 and amended on 27 March 2026, in
  effect from 1 January 2027, uses the same thresholds, asks for a report within 72 hours to a new office in the
  Department of Financial Services, and allows penalties up to 1 million dollars for a first violation and 3 million
  after.
- Colorado General Assembly, SB26-189 Automated Decision-Making Technology, https://leg.colorado.gov/bills/sb26-189, and
  Finnegan, 26 May 2026,
  https://www.finnegan.com/en/insights/articles/colorado-replaces-landmark-ai-act-an-overview-of-the-new-sb-26-189-framework.html:
  the Colorado AI Act of May 2024, SB 24-205, delayed to 30 June 2026, never took effect; SB 26-189, signed on 14 May
  2026, applies from 1 January 2027 to technology that materially influences consequential decisions, such as on
  education, employment, housing, lending, insurance and health care: a notice before it is used, within 30 days after
  an adverse decision a plain-language description of its role, correction of wrong data, and meaningful human review
  where commercially reasonable; only the Attorney General enforces it, and it creates no new private right of action.
- Latham & Watkins, 23 June 2025, https://www.lw.com/en/insights/2025/06/texas-signs-responsible-ai-governance-act-into-law:
  Texas's TRAIGA, signed on 22 June 2025, in effect from 1 January 2026, bans AI meant to encourage people to harm
  themselves or others or to commit crimes, AI meant to discriminate unlawfully, and some deepfakes; only the Attorney
  General enforces it, with up to 200,000 dollars for a violation that cannot be cured.
- MeshLaw, 22 September 2026, https://meshlaw.ai/en/blog/us-state-ai-laws-2026-guide-en: Illinois HB 3773, on AI in
  employment decisions, in force from 1 January 2026; laws such as the Equal Credit Opportunity Act, the Fair Credit
  Reporting Act and the Fair Housing Act already apply to AI.

ORDERS holds the orders as the course read them; "revoked" is None for an order in force on 2 December 2026. LAWS is the
course's choice of five state laws. DEVELOPERS are made up by the course, with revenues in millions of dollars. The
pictures show the learner's text with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-united-states"
LANGS = ("en", "nl")

# executive orders on AI: the president who signed it, what it is about, the day it was signed and the day it was
# revoked, or None for an order in force on 2 December 2026; a day is a piece of text, year-month-day
ORDERS = {
    14110: {"president": "Biden", "about": "safe and trustworthy AI", "signed": "2023-10-30", "revoked": "2025-01-20"},
    14141: {"president": "Biden", "about": "AI data centers", "signed": "2025-01-14", "revoked": "2025-07-23"},
    14179: {"president": "Trump", "about": "removing barriers", "signed": "2025-01-23", "revoked": None},
    14318: {"president": "Trump", "about": "data center permits", "signed": "2025-07-23", "revoked": None},
    14319: {"president": "Trump", "about": "AI that agencies buy", "signed": "2025-07-23", "revoked": None},
    14320: {"president": "Trump", "about": "AI exports", "signed": "2025-07-23", "revoked": None},
    14365: {"president": "Trump", "about": "a national framework", "signed": "2025-12-11", "revoked": None},
}
# the course's choice of five state AI laws, with the day from which each applies
LAWS = [
    {"name": "California SB 53", "state": "California", "about": "frontier models", "effective": "2026-01-01"},
    {"name": "Texas TRAIGA", "state": "Texas", "about": "harmful uses", "effective": "2026-01-01"},
    {"name": "Illinois HB 3773", "state": "Illinois", "about": "AI in hiring", "effective": "2026-01-01"},
    {"name": "Colorado SB 26-189", "state": "Colorado", "about": "automated decisions", "effective": "2027-01-01"},
    {"name": "New York RAISE Act", "state": "New York", "about": "frontier models", "effective": "2027-01-01"},
]
STATES = ["California", "Texas", "Illinois", "Colorado", "New York"]
# course-made developers: the operations of their largest training run, and their annual revenue in millions of dollars
DEVELOPERS = {
    "big lab": {"operations": 3 * 10**26, "revenue": 20000},
    "small lab": {"operations": 10**24, "revenue": 40},
    "app maker": {"operations": 2 * 10**25, "revenue": 90000},
    "startup": {"operations": 2 * 10**26, "revenue": 300},
    "cloud company": {"operations": 6 * 10**26, "revenue": 100000},
    "mid lab": {"operations": 10**26, "revenue": 5000},
}
# the days of the picture of active: the first day of each quarter, from July 2023 to October 2026
DAYS = [f"{y}-{m:02d}-01" for y in range(2023, 2027) for m in (1, 4, 7, 10)][2:]
TODAY = "2026-12-02"


# ======== the course's functions ======================================================================================

def active(order, day):
    if order["revoked"] is None:
        return order["signed"] <= day
    return order["signed"] <= day and day < order["revoked"]


def applies(laws, states, day):
    names = []
    for law in laws:
        if law["state"] in states and law["effective"] <= day:
            names.append(law["name"])
    return names


def large_frontier(developer):
    rich = developer["revenue"] > 500
    return developer["operations"] > 10**26 and rich


def numbers() -> dict:
    """The numbers the lesson's texts use."""
    in_force = {n: o for n, o in ORDERS.items() if active(o, TODAY)}
    return {
        "in_force": list(in_force),
        "revoked": [n for n, o in ORDERS.items() if o["revoked"] is not None],
        "days_14110": sum(active(ORDERS[14110], d) for d in DAYS),
        "applies_today": applies(LAWS, STATES, TODAY),
        "applies_2027": applies(LAWS, STATES, "2027-01-01"),
        "applies_2025": applies(LAWS, STATES, "2025-12-31"),
        "large": [n for n, d in DEVELOPERS.items() if large_frontier(d)],
        "frontier": [n for n, d in DEVELOPERS.items() if d["operations"] > 10**26],
        "rich": [n for n, d in DEVELOPERS.items() if d["revenue"] > 500],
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
        "title": "Who makes the AI rules in the US",
        "caption": "three sources of rules, on 2 December 2026",
        "bands": [("Congress: laws that already applied", [
                      "credit, housing and consumer laws apply to AI,",
                      "and one new law on intimate images: TAKE IT DOWN"]),
                  ("The president: executive orders", [
                      "14110 of 2023 revoked in January 2025; 14179,",
                      "the AI Action Plan and 14365 set a new course"]),
                  ("The states: laws of their own", [
                      "California SB 53 and Texas TRAIGA from 2026;",
                      "Colorado and the New York RAISE Act from 2027"])],
        "alt": "Who makes the AI rules in the US: three sources of rules, on 2 December 2026. Congress: laws that "
               "already applied, on credit, housing and consumers, apply to AI, and one new federal law, the TAKE IT "
               "DOWN Act, is about intimate images. The president: executive orders; order 14110 of 2023 was revoked "
               "in January 2025, and order 14179, the AI Action Plan and order 14365 set a new course. The states: "
               "laws of their own; California's SB 53 and Texas's TRAIGA apply from 2026, the laws of Colorado and "
               "New York's RAISE Act from 2027.",
    },
    "nl": {
        "title": "Wie maakt de AI-regels in de VS",
        "caption": "drie bronnen van regels, op 2 december 2026",
        "bands": [("Congres: wetten die al golden", [
                      "wetten over krediet, wonen en consumenten gelden,",
                      "en één nieuwe wet over intieme beelden: TAKE IT DOWN"]),
                  ("De president: executive orders", [
                      "14110 uit 2023 ingetrokken in januari 2025; 14179,",
                      "het AI Action Plan en 14365 kozen een nieuwe koers"]),
                  ("De staten: eigen wetten", [
                      "SB 53 in Californië en TRAIGA in Texas vanaf 2026;",
                      "Colorado en de RAISE Act van New York vanaf 2027"])],
        "alt": "Wie maakt de AI-regels in de VS: drie bronnen van regels, op 2 december 2026. Het Congres: bestaande "
               "wetten over krediet, wonen en consumenten gelden ook voor AI, en één nieuwe federale wet, de TAKE IT "
               "DOWN Act, gaat over intieme beelden. De president: executive orders; order 14110 uit 2023 werd in "
               "januari 2025 ingetrokken, en order 14179, het AI Action Plan en order 14365 kozen een nieuwe koers. "
               "De staten: eigen wetten; SB 53 in Californië en TRAIGA in Texas gelden vanaf 2026, de wet van "
               "Colorado en de RAISE Act van New York vanaf 2027.",
    },
}

_BTOP, _BGAP = 42.0, 7.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 9.0


def idea_picture(lang: str) -> str:
    """Who makes the AI rules in the US: a band for Congress, the president and the states. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top_ = _BTOP
    for head, lines in w["bands"]:
        h = _band_height(lines)
        parts += [_rect(8, top_, 314, h, "var(--ea-page)", ink3, rx=4), _t(16, top_ + 15, head, 10, 700, ink)]
        for j, line in enumerate(lines):
            parts.append(_t(16, top_ + 28 + 11 * j, line, 9, 500, ink2))
        top_ += h + _BGAP
    return _svg(top_, w["alt"], parts)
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
        "active": {
            "title": "Your executive orders, quarter by quarter",
            "intro": "A row for each order in `C.ORDERS`, and a column for the first day of each quarter, from July "
                     "2023 to October 2026, with a filled cell where your `active` says that the order is in force on "
                     "that day.",
            "none": "Here comes a row for each order, once `active(order, day)` gives back `True` or `False`.",
            "right": "Right: Executive Order 14110 was in force on five of these days, and on 2 December 2026 five "
                     "orders of the table are in force, all signed in 2025.",
            "off": "The dashed frames differ from what the course gives: `True` from the day an order is signed, up "
                   "to the day it is revoked.",
            "elsewhere": "Right on these days, but not in the other cases of the check. Does your function give "
                         "`False` on the day an order is revoked itself?",
            "signed": "Your cells stay filled after an order was revoked: by your function, order 14110 is still in "
                      "force in 2026. Does your function look at the day an order was revoked?",
            "revoked_only": "Your cells are filled before an order was signed, such as order 14110 in July 2023. Does "
                            "your function look at the day an order was signed?",
            "either": "By your function, orders 14110 and 14141 are in force on every day, before they were signed "
                      "and after they were revoked. Must both hold: signed, and not yet revoked?",
        },
        "applies": {
            "title": "Your state laws for two companies",
            "intro": "A row for each law in `C.LAWS`, and a column for three days, for a company in all five states "
                     "and for a company in California and New York, with a filled cell where the list that your "
                     "`applies` gives holds the law.",
            "none": "Here comes a row for each law, once `applies(laws, states, day)` gives back a list.",
            "right": "Right: on 31 December 2025, none of these laws applied yet; a day later, three applied to a "
                     "company in all five states, and from 1 January 2027 all five do.",
            "off": "The dashed frames differ from what the course gives: each law of a state in `states` that "
                   "applies on `day` or earlier.",
            "elsewhere": "Right for these two companies, but not in the other cases of the check. Does your function "
                         "work for any list of states and any day?",
            "state": "Your function gives the laws of the company's states before they apply: on 31 December 2025, "
                     "no law of the table applied yet. Does your condition look at `day` as well?",
            "every_state": "Your function gives laws of states where the company is not active, such as Texas TRAIGA "
                           "for a company in California and New York. Does your condition look at `states`?",
            "after": "Your function gives the laws that do not apply yet, and leaves out the ones that do. Which way "
                     "round should the comparison of the days go?",
        },
        "large_frontier": {
            "title": "Your large frontier developers",
            "intro": "A dot for each developer in `C.DEVELOPERS`, by the operations of its largest training run and "
                     "its revenue per year, on scales that grow ten times at each step. A filled dot is a developer "
                     "for which your `large_frontier` gives `True`; the shaded corner is more than 10**26 operations "
                     "and more than 500 million dollars.",
            "none": "Here comes a dot for each developer, once `large_frontier(developer)` gives back `True` or "
                    "`False`.",
            "right": "Right: two of the six developers are large frontier developers. The startup trained a frontier "
                     "model but earns 300 million dollars a year, the app maker earns a lot but trained no frontier "
                     "model, and the 10**26 operations of the mid lab are not more than 10**26.",
            "off": "The dashed frames differ from what the course gives: `True` for a developer with more than "
                   "10**26 operations and more than 500 million dollars a year, and `False` for any other.",
            "elsewhere": "Right for these six developers, but not in the other cases of the check. Does your "
                         "function work for every developer, whatever its operations and revenue?",
            "rich": "Your function marks the app maker as well, which earns a lot but trained no frontier model. "
                    "Does your condition compare the operations with ten to the power 26?",
            "either": "Your function marks the startup and the app maker as well, and each of the two meets only one "
                      "of the two thresholds. Must a large frontier developer meet both?",
            "at_least": "Your function marks the mid lab as well, whose largest run used 10**26 operations, no more. "
                        "SB 53 asks for more than 10**26: which comparison is that?",
            "frontier_only": "Your function marks the startup as well, which trained a frontier model but earns 300 "
                             "million dollars a year. Does your condition use `rich`?",
        },
        "yours": {"active": "yours: active", "applies": "yours: applies", "large_frontier": "yours: large_frontier"},
        "count": "how many",
        "everywhere": "all five states",
        "two": "California, New York",
        "days": [("Dec", "2025"), ("Dec", "2026"), ("Jan", "2027")],
        "x_title": "operations of the largest training run",
        "y_title": "revenue per year, millions of dollars",
        "revenues": ["10", "100", "1,000", "10,000", "100,000"],
        "alt": {"active": "Your orders in force on each day: {rows}.",
                "applies": "Your laws for each company and day: {rows}.",
                "large_frontier": "Your large frontier developers: {rows}."},
        "nothing": "nothing",
        "yes": "yes",
        "no": "no",
    },
    "nl": {
        "active": {
            "title": "Je executive orders, kwartaal na kwartaal",
            "intro": "Een rij voor elke order in `C.ORDERS`, en een kolom voor de eerste dag van elk kwartaal, van "
                     "juli 2023 tot oktober 2026, met een gevuld vakje waar je `active` zegt dat de order op deze dag "
                     "geldt.",
            "none": "Hier komt een rij voor elke order, zodra `active(order, day)` `True` of `False` teruggeeft.",
            "right": "Goed: Executive Order 14110 gold op vijf van deze dagen, en op 2 december 2026 gelden vijf "
                     "orders uit de tabel, allemaal getekend in 2025.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: `True` vanaf de dag waarop een order is "
                   "getekend, tot de dag waarop de order is ingetrokken.",
            "elsewhere": "Goed op deze dagen, maar niet in de andere gevallen van de check. Geeft je functie `False` "
                         "op de dag zelf waarop een order is ingetrokken?",
            "signed": "Je vakjes blijven gevuld nadat een order is ingetrokken: volgens je functie geldt order 14110 "
                      "in 2026 nog. Kijkt je functie naar de dag waarop een order is ingetrokken?",
            "revoked_only": "Je vakjes zijn gevuld voordat een order is getekend, zoals order 14110 in juli 2023. "
                            "Kijkt je functie naar de dag waarop een order is getekend?",
            "either": "Volgens je functie gelden de orders 14110 en 14141 op elke dag, voordat de orders zijn "
                      "getekend en nadat de orders zijn ingetrokken. Moet allebei gelden: getekend, en nog niet "
                      "ingetrokken?",
        },
        "applies": {
            "title": "Je staatswetten voor twee bedrijven",
            "intro": "Een rij voor elke wet in `C.LAWS`, en een kolom voor drie dagen, bij een bedrijf in alle vijf "
                     "staten en bij een bedrijf in Californië en New York, met een gevuld vakje waar de lijst van je "
                     "`applies` de wet bevat.",
            "none": "Hier komt een rij voor elke wet, zodra `applies(laws, states, day)` een lijst teruggeeft.",
            "right": "Goed: op 31 december 2025 gold nog geen van deze wetten; een dag later golden er drie voor een "
                     "bedrijf in alle vijf staten, en vanaf 1 januari 2027 gelden alle vijf.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: elke wet van een staat in `states` "
                   "die op `day` of eerder geldt.",
            "elsewhere": "Goed voor deze twee bedrijven, maar niet in de andere gevallen van de check. Werkt je "
                         "functie bij elke lijst van staten en elke dag?",
            "state": "Je functie geeft de wetten van de staten van het bedrijf al voordat de wetten gelden: op 31 "
                     "december 2025 gold nog geen wet uit de tabel. Kijkt je voorwaarde ook naar `day`?",
            "every_state": "Je functie geeft wetten van staten waar het bedrijf niet actief is, zoals Texas TRAIGA "
                           "bij een bedrijf in Californië en New York. Kijkt je voorwaarde naar `states`?",
            "after": "Je functie geeft de wetten die nog niet gelden, en laat de geldende wetten weg. Welke kant moet "
                     "de vergelijking van de dagen op?",
        },
        "large_frontier": {
            "title": "Je grote frontier-ontwikkelaars",
            "intro": "Een stip voor elke ontwikkelaar in `C.DEVELOPERS`, naar de operaties van de grootste "
                     "trainingsrun en de omzet per jaar, op schalen die bij elke stap tien keer groter worden. Een "
                     "gevulde stip is een ontwikkelaar waarvoor je `large_frontier` `True` geeft; de gekleurde hoek "
                     "is meer dan 10**26 operaties en meer dan 500 miljoen dollar.",
            "none": "Hier komt een stip voor elke ontwikkelaar, zodra `large_frontier(developer)` `True` of `False` "
                    "teruggeeft.",
            "right": "Goed: twee van de zes ontwikkelaars zijn grote frontier-ontwikkelaars. De startup trainde een "
                     "frontier-model maar verdient 300 miljoen dollar per jaar, de appmaker verdient veel maar "
                     "trainde geen frontier-model, en de 10**26 operaties van het middelgrote lab zijn niet meer dan "
                     "10**26.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: `True` bij een ontwikkelaar met meer dan "
                   "10**26 operaties en meer dan 500 miljoen dollar per jaar, en `False` bij elke andere.",
            "elsewhere": "Goed voor deze zes ontwikkelaars, maar niet in de andere gevallen van de check. Werkt je "
                         "functie bij elke ontwikkelaar, wat de operaties en de omzet ook zijn?",
            "rich": "Je functie markeert ook de appmaker, en de appmaker verdient veel maar trainde geen frontier-"
                    "model. Vergelijkt je voorwaarde de operaties met tien tot de macht 26?",
            "either": "Je functie markeert ook de startup en de appmaker, en elk van de twee haalt slechts één van de "
                      "twee drempels. Moet een grote frontier-ontwikkelaar allebei halen?",
            "at_least": "Je functie markeert ook het middelgrote lab, met precies 10**26 operaties in de grootste "
                        "run. SB 53 vraagt om meer dan 10**26: welke vergelijking is dat?",
            "frontier_only": "Je functie markeert ook de startup, en de startup trainde een frontier-model maar "
                             "verdient 300 miljoen dollar per jaar. Gebruikt je voorwaarde `rich`?",
        },
        "yours": {"active": "jouw antwoord: active", "applies": "jouw antwoord: applies",
                  "large_frontier": "jouw antwoord: large_frontier"},
        "count": "hoeveel",
        "everywhere": "alle vijf staten",
        "two": "Californië, New York",
        "days": [("dec", "2025"), ("dec", "2026"), ("jan", "2027")],
        "x_title": "operaties van de grootste trainingsrun",
        "y_title": "omzet per jaar, miljoenen dollars",
        "revenues": ["10", "100", "1.000", "10.000", "100.000"],
        "alt": {"active": "Je geldende orders op elke dag: {rows}.",
                "applies": "Je wetten voor elk bedrijf en elke dag: {rows}.",
                "large_frontier": "Je grote frontier-ontwikkelaars: {rows}."},
        "nothing": "niets",
        "yes": "ja",
        "no": "nee",
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _shown(v):
    """{got} and {want} in a message: a float rounded to three decimals, anything else as the check writes it."""
    if isinstance(v, float) and not isinstance(v, bool):
        return check._as_rounded(v, 3)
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
    parts = [_rect(cx - w / 2, top_ + 1, w, 13, fill, stroke, rx=2)]
    if have != should:
        parts.append(_frame(cx - w / 2 - 3, top_ - 1, w + 6, 17))
    return parts


def _dot(cx: float, cy: float, fill: str, stroke: str) -> str:
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.4"/>')


_VROW, _VY0, _VX0, _VDX = 18.0, 34.0, 132.0, 13.9   # active: rows, the first column, the step between columns


def active_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["active"]
    fn = _fn(seen)
    got = {}
    for number, order in ORDERS.items():
        for day in DAYS:
            v = _STOPPED if fn is None else _call(lambda o=order, d=day: fn(copy.deepcopy(o), d))
            if v is not True and v is not False:
                return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
            got[(number, day)] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    for k, day in enumerate(DAYS):
        if day.endswith("-01-01"):
            parts += [_t(_VX0 + _VDX * k, 28, day[:4], 8, 600, ink2, "middle"),
                      _line(_VX0 + _VDX * k - _VDX / 2, 31, _VX0 + _VDX * k - _VDX / 2, 34 + _VROW * len(ORDERS),
                            ink3, 0.5)]
    y = _VY0
    for number, order in ORDERS.items():
        parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5), _t(8, y + 10, str(number), 8.5, 700, ink, font=_MONO),
                  _t(44, y + 10, order["president"], 8.5, 500, ink2)]
        mine_days = []
        for k, day in enumerate(DAYS):
            want, mine = active(order, day), got[(number, day)]
            off = off or mine is not want
            parts += _cell(_VX0 + _VDX * k, y, mine, want, 10.0)
            if mine:
                mine_days.append(day)
        alt_rows.append(f"{number}: {', '.join(mine_days) or words_['nothing']}")
        y += _VROW
    parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5), _t(8, y + 10, words_["count"], 8.5, 600, ink2)]
    for k, day in enumerate(DAYS):
        mine = sum(got[(n, day)] for n in ORDERS)
        want = sum(active(o, day) for o in ORDERS.values())
        parts.append(_t(_VX0 + _VDX * k, y + 10, str(mine), 8.5, 700, pred if mine == want else loss, "middle"))
    y += 16
    parts.insert(0, _t(322, 11, words_["yours"]["active"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule) -> bool:
            return all(got[(n, d)] is rule(o, d) for n, o in ORDERS.items() for d in DAYS)

        if like(lambda o, d: o["signed"] <= d):
            note = _note(w["signed"], _LOSS_UI)
        elif like(lambda o, d: o["signed"] <= d if o["revoked"] is None else d < o["revoked"]):
            note = _note(w["revoked_only"], _LOSS_UI)
        elif like(lambda o, d: o["signed"] <= d if o["revoked"] is None else True):
            note = _note(w["either"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, active):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["active"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


_PDAYS = ["2025-12-31", "2026-12-02", "2027-01-01"]
_PCOMPANIES = [STATES, ["California", "New York"]]
_PROW, _PY0, _PX0, _PDX, _PGAP = 20.0, 52.0, 122.0, 33.0, 12.0   # applies: rows, columns, the gap between companies


def _px(company: int, k: int) -> float:
    return _PX0 + _PDX * (3 * company + k) + _PGAP * company


def applies_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["applies"]
    fn = _fn(seen)
    got = {}
    for c, states in enumerate(_PCOMPANIES):
        for day in _PDAYS:
            v = _STOPPED if fn is None else _call(lambda s=states, d=day: fn(copy.deepcopy(LAWS), list(s), d))
            if not isinstance(v, list):
                return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
            got[(c, day)] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    for c, head in enumerate((words_["everywhere"], words_["two"])):
        parts += [_t(_px(c, 1), 26, head, 8, 600, ink, "middle"),
                  _line(_px(c, 0) - 14, 30, _px(c, 2) + 14, 30, ink3, 0.8)]
        for k, (month, year) in enumerate(words_["days"]):
            parts += [_t(_px(c, k), 39, month, 8, 600, ink2, "middle"), _t(_px(c, k), 48, year, 8, 600, ink2,
                                                                          "middle")]
    y = _PY0
    for law in LAWS:
        parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5), _t(8, y + 10, law["name"], 8.5, 600, ink)]
        for c, states in enumerate(_PCOMPANIES):
            for k, day in enumerate(_PDAYS):
                want = law["name"] in applies(LAWS, states, day)
                mine = law["name"] in got[(c, day)]
                parts += _cell(_px(c, k), y, mine, want, 22.0)
        y += _PROW
    parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5), _t(8, y + 10, words_["count"], 8.5, 600, ink2)]
    for c, states in enumerate(_PCOMPANIES):
        for k, day in enumerate(_PDAYS):
            want, mine = applies(LAWS, states, day), got[(c, day)]
            right_ = check.same_value(mine, want)
            off = off or not right_
            parts.append(_t(_px(c, k), y + 10, str(len(mine)), 8.5, 700, pred if right_ else loss, "middle"))
            names_ = ", ".join(str(x) for x in mine) or words_["nothing"]
            alt_rows.append(f"{words_['two'] if c else words_['everywhere']}, {day}: {names_}")
    y += 16
    parts.insert(0, _t(322, 11, words_["yours"]["applies"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule) -> bool:
            return all(check.same_value(got[(c, d)], [x["name"] for x in LAWS if rule(x, s, d)])
                       for c, s in enumerate(_PCOMPANIES) for d in _PDAYS)

        if like(lambda x, s, d: x["state"] in s):
            note = _note(w["state"], _LOSS_UI)
        elif like(lambda x, s, d: x["effective"] <= d) or like(lambda x, s, d: x["state"] in s or x["effective"] <= d):
            note = _note(w["every_state"], _LOSS_UI)
        elif like(lambda x, s, d: x["state"] in s and x["effective"] > d):
            note = _note(w["after"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, applies):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["applies"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


# large_frontier: the plot, from 10**23 to 10**27 operations and from 10 to 100,000 million dollars, and where the name
# of each developer goes: to the right of its dot, to the left, above or below
_LX0, _LX1, _LY0, _LY1 = 70.0, 310.0, 196.0, 56.0
_LABEL = {"big lab": "right", "small lab": "right", "app maker": "left", "startup": "below", "cloud company": "above",
          "mid lab": "left"}


def _lx(operations: float) -> float:
    return _LX0 + (_LX1 - _LX0) * (math.log10(max(operations, 1.0)) - 23.0) / 4.0


def _ly(revenue: float) -> float:
    return _LY0 - (_LY0 - _LY1) * (math.log10(max(revenue, 1.0)) - 1.0) / 4.0


def large_frontier_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["large_frontier"]
    fn = _fn(seen)
    got = {}
    for name, developer in DEVELOPERS.items():
        v = _STOPPED if fn is None else _call(lambda d=developer: fn(copy.deepcopy(d)))
        if v is not True and v is not False:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[name] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts = [_rect(_lx(10**26), _LY1, _LX1 - _lx(10**26), _ly(500) - _LY1, "var(--ea-inset)", "none", rx=0),
             _t(8, 40, words_["y_title"], 8, 600, ink2)]
    for k in range(5):
        x = _LX0 + (_LX1 - _LX0) * k / 4
        parts += [_line(x, _LY1, x, _LY0, ink3, 0.5), _t(x, _LY0 + 11, f"10**{23 + k}", 8, 500, ink2,
                                                            "start" if k == 0 else "middle", font=_MONO)]
        y_ = _LY0 - (_LY0 - _LY1) * k / 4
        parts += [_line(_LX0, y_, _LX1, y_, ink3, 0.5), _t(_LX0 - 4, y_ + 3, words_["revenues"][k], 8, 500, ink2,
                                                           "end")]
    parts += [_line(_lx(10**26), _LY1, _lx(10**26), _LY0, ink2, 1.2), _line(_LX0, _ly(500), _LX1, _ly(500), ink2, 1.2),
              _t(_LX0 - 4, _ly(500) + 3, "500", 8, 700, ink, "end"),
              _t((_LX0 + _LX1) / 2, _LY0 + 24, words_["x_title"], 8, 600, ink2, "middle")]
    alt_rows = []
    for name, developer in DEVELOPERS.items():
        want, mine = large_frontier(developer), got[name]
        right_ = mine is want
        off = off or not right_
        x, y = _lx(developer["operations"]), _ly(developer["revenue"])
        color = pred if right_ else loss
        parts.append(_dot(x, y, ("var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)") if mine else "none",
                          color if mine else (ink3 if right_ else loss)))
        side = _LABEL[name]
        # the name stays clear of the dashed frame around a dot the learner got wrong
        if side == "right":
            parts.append(_t(x + 10, y + 3, name, 8, 600, ink))
        elif side == "left":
            parts.append(_t(x - 10, y + 3, name, 8, 600, ink, "end"))
        elif side == "above":
            parts.append(_t(x + 6, y - 10, name, 8, 600, ink, "end"))
        else:
            parts.append(_t(x, y + 17, name, 8, 600, ink, "middle"))
        if not right_:
            parts.append(_frame(x - 7.5, y - 7.5, 15, 15))
        alt_rows.append(f"{name}: {words_['yes'] if mine else words_['no']}")
    parts.insert(0, _t(322, 11, words_["yours"]["large_frontier"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule) -> bool:
            return all(got[n] is rule(d) for n, d in DEVELOPERS.items())

        if like(lambda d: d["revenue"] > 500):
            note = _note(w["rich"], _LOSS_UI)
        elif like(lambda d: d["operations"] > 10**26 or d["revenue"] > 500):
            note = _note(w["either"], _LOSS_UI)
        elif like(lambda d: d["operations"] >= 10**26 and d["revenue"] > 500):
            note = _note(w["at_least"], _LOSS_UI)
        elif like(lambda d: d["operations"] > 10**26):
            note = _note(w["frontier_only"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, large_frontier):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["large_frontier"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(_LY0 + 30, alt, parts) + note, alt=w["title"])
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
    """A value of the lesson's, written in the check's messages by its name, such as C.ORDERS[14110]; the learner's
    function gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_ORDER = {number: Named(order, f"C.ORDERS[{number}]") for number, order in ORDERS.items()}
_LAWS = Named(LAWS, "C.LAWS")
_DEVELOPER = {name: Named(developer, f'C.DEVELOPERS["{name}"]') for name, developer in DEVELOPERS.items()}
# a company that trains no model, and a developer of a frontier model with revenues of exactly 500 million dollars
_NO_MODEL = Named({"operations": 0, "revenue": 800}, '{"operations": 0, "revenue": 800}')
_EXACTLY_500 = Named({"operations": 4 * 10**26, "revenue": 500}, '{"operations": 4 * 10**26, "revenue": 500}')


# exercise 1: active, whether an order is in force on a day
def _ac(fill: str) -> str:
    return ('def active(order, day):\n    if order["revoked"] is None:\n        return order["signed"] <= day\n'
            f"    return {fill}\n")


_AC_START = _ac("...")
_AC = _ac('order["signed"] <= day and day < order["revoked"]')
_AC_RETURN = '    return order["signed"] <= day and day < order["revoked"]\n'
_AC_SIGNED = _ac('order["signed"] <= day')
_AC_UNTIL = _ac('order["signed"] <= day and day <= order["revoked"]')
_AC_REVOKED = _ac('day < order["revoked"]')
_AC_EITHER = _ac('order["signed"] <= day or day < order["revoked"]')
_AC_QUOTED = _ac('order["signed"] <= "day" and "day" < order["revoked"]')
_AC_BARE = _ac("order[signed] <= day and day < order[revoked]")

# exercise 2: applies, the state laws that apply to a company on a day
def _ap(fill: str) -> str:
    return (f"def applies(laws, states, day):\n    names = []\n    for law in laws:\n        if {fill}:\n"
            '            names.append(law["name"])\n    return names\n')


_AP_START = _ap("...")
_AP = _ap('law["state"] in states and law["effective"] <= day')
_AP_STATE = _ap('law["state"] in states')
_AP_EVERY = _ap('law["effective"] <= day')
_AP_EITHER = _ap('law["state"] in states or law["effective"] <= day')
_AP_AFTER = _ap('law["state"] in states and law["effective"] > day')
_AP_EQUAL = _ap('law["state"] == states and law["effective"] <= day')
_AP_LIST_IN = _ap('states in law["state"] and law["effective"] <= day')
_AP_BARE = _ap("law[state] in states and law[effective] <= day")

# exercise 3: large_frontier, whether a developer is a large frontier developer under SB 53
def _lf(fill: str) -> str:
    return f'def large_frontier(developer):\n    rich = developer["revenue"] > 500\n    return {fill}\n'


_LF_START = _lf("...")
_LF = _lf('developer["operations"] > 10**26 and rich')
_LF_RETURN = '    return developer["operations"] > 10**26 and rich\n'
_LF_RICH = _lf("rich")
_LF_CARET = _lf('developer["operations"] > 10^26 and rich')
_LF_EITHER = _lf('developer["operations"] > 10**26 or rich')
_LF_AT_LEAST = _lf('developer["operations"] >= 10**26 and rich')
_LF_FRONTIER = _lf('developer["operations"] > 10**26')
_LF_BARE = _lf("developer[operations] > 10**26 and rich")

# In the visible cases of active, the order is not revoked by the day, or not revoked at all, so that leaving out the
# revocation gives the same; the hidden cases have days after order 14110 was revoked. In the visible cases of applies,
# every law of the company's states applies by the day, so that leaving out the day gives the same; the hidden cases
# have days before Colorado's and New York's laws apply. In the visible cases of large_frontier, the developer is rich
# with a frontier model, or neither, so that rich alone gives the same; the hidden cases have the app maker, rich
# without a frontier model.


def _quoted_day(got, text_) -> bool:
    """The text "day" in quotes, instead of the day in the name day."""
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(node, ast.Constant) and node.value == "day" for node in ast.walk(tree))


def _unknown(e: BaseException) -> bool:
    """A NameError from a name that the function does not have, such as signed or operations."""
    return isinstance(e, NameError)


def _list_in(e: BaseException) -> bool:
    """A TypeError from in with a list on its left and a piece of text on its right."""
    return isinstance(e, TypeError) and "requires string as left operand" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "active": FunctionBox(
        name="active",
        function="active",
        start=_AC_START,
        solution=_AC,
        visible=[(_ORDER[14110], "2024-06-01"), (_ORDER[14365], "2025-06-01")],
        hidden=[(_ORDER[14110], "2025-06-01"), (_ORDER[14110], "2025-01-20"), (_ORDER[14110], "2025-01-19"),
                (_ORDER[14110], "2023-10-29"), (_ORDER[14141], "2025-03-01"), (_ORDER[14141], "2025-07-23"),
                (_ORDER[14179], "2026-12-02"), (_ORDER[14365], "2025-12-11")],
        show=_shown,
        first=[_DOTS],
        picture=active_picture,
        mistakes=[
            Mistake("bare", error=_unknown,
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `signed` is a name "
                       "that your function does not have. How do you write a key of a dict as a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `signed` een "
                       "naam die je functie niet heeft. Hoe schrijf je een key van een dict als stuk tekst?"),
            Mistake("quoted-day", matches=_quoted_day,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with quotes, `\"day\"` is the piece of "
                       "text day, not the day in the name `day`. How do you use the day that the check gives?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met aanhalingstekens is `\"day\"` het stuk "
                       "tekst day, niet de dag in de naam `day`. Hoe gebruik je de dag die de check geeft?"),
            Mistake("until", wrong=_AC_UNTIL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: on the day an order is revoked, it no "
                       "longer holds. Which comparison leaves that day out?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: op de dag waarop een order is ingetrokken, "
                       "geldt de order niet meer. Welke vergelijking laat deze dag weg?"),
            Mistake("revoked-only", wrong=_AC_REVOKED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your function, the order holds "
                       "before it was even signed. What else must hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je functie geldt de order al "
                       "voordat de order is getekend. Wat moet er nog meer gelden?"),
            Mistake("either", wrong=_AC_EITHER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your condition, one of the two is "
                       "enough, so a revoked order holds on every day. Which word asks for both?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je voorwaarde is een van de twee "
                       "genoeg, dus geldt een ingetrokken order op elke dag. Welk woord vraagt om allebei?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `day` falls on or after the day "
                            "`order` was signed, and before the day it was revoked.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `day` op of na de dag valt waarop "
                            "`order` is getekend, en voor de dag waarop de order is ingetrokken."},
            "arguments": _args_text("order, day", {"en": "an order and a day", "nl": "een order en een dag"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` from the "
                            "day `order` was signed, up to the day it was revoked?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` vanaf de dag "
                            "waarop `order` is getekend, tot de dag waarop de order is ingetrokken?"},
            "almost": {"en": "Right for order 14110 in 2024 and order 14365 in 2025. But `{call}` gives `{got}`, and "
                             "it should give `{want}`. Does your condition look at the day the order was revoked?",
                       "nl": "Goed voor order 14110 in 2024 en order 14365 in 2025. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn. Kijkt je voorwaarde naar de dag waarop de order is "
                             "ingetrokken?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which quarter did the orders in force "
                              "change the most?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welk kwartaal veranderden de geldende "
                              "orders het meest?"},
        },
    ),
    "applies": FunctionBox(
        name="applies",
        function="applies",
        start=_AP_START,
        solution=_AP,
        visible=[(_LAWS, ["California", "New York"], "2027-06-01"), (_LAWS, ["Texas"], "2026-12-02")],
        hidden=[(_LAWS, ["Colorado", "Texas"], "2026-12-02"), (_LAWS, ["California", "New York"], "2026-12-02"),
                (_LAWS, ["Illinois"], "2025-12-31"), (_LAWS, ["Illinois"], "2026-01-01"),
                (_LAWS, ["Ohio"], "2027-06-01"), (_LAWS, list(STATES), "2027-01-01"), (_LAWS, [], "2027-01-01")],
        show=_shown,
        first=[_DOTS],
        picture=applies_picture,
        mistakes=[
            Mistake("bare", error=_unknown,
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `state` is a name "
                       "that your function does not have. How do you write a key of a dict as a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `state` een "
                       "naam die je functie niet heeft. Hoe schrijf je een key van een dict als stuk tekst?"),
            Mistake("list-in", error=_list_in,
                    en="With `{call}`, your function stops with a `TypeError`: `in` asks whether the thing on its "
                       "left is in the thing on its right, and a list cannot be inside a piece of text. Which of the "
                       "two holds the other?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `in` vraagt of het ding links in het ding "
                       "rechts zit, en een lijst kan niet in een stuk tekst zitten. Welke van de twee bevat de "
                       "andere?"),
            Mistake("every-state", wrong=_AP_EVERY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the laws of every "
                       "state, even states where the company is not active. What else must hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de wetten van elke staat, "
                       "zelfs van staten waar het bedrijf niet actief is. Wat moet er nog meer gelden?"),
            Mistake("either", wrong=_AP_EITHER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your condition, one of the two is "
                       "enough, so a law of another state counts once it applies. Which word asks for both?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je voorwaarde is een van de twee "
                       "genoeg, dus telt een wet van een andere staat zodra de wet geldt. Welk woord vraagt om "
                       "allebei?"),
            Mistake("after", wrong=_AP_AFTER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the laws that apply "
                       "only after `day`. Which way round should the comparison of the days go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt de wetten die pas na "
                       "`day` gelden. Welke kant moet de vergelijking van de dagen op?"),
            Mistake("equal", wrong=_AP_EQUAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `==` compares the state with the whole "
                       "list `states`, and a piece of text never equals a list. How do you ask whether the state is "
                       "one of the list?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `==` vergelijkt de staat met de hele lijst "
                       "`states`, en een stuk tekst is nooit gelijk aan een lijst. Hoe vraag je of de staat in de "
                       "lijst staat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the state of `law` is in "
                            "`states` and `law` applies on `day` or earlier.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als de staat van `law` in `states` "
                            "staat en `law` op `day` of eerder geldt."},
            "arguments": _args_text("laws, states, day", {"en": "the laws, a list of states and a day",
                                                          "nl": "de wetten, een lijst van staten en een dag"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when the "
                            "state of `law` is in `states` and `law` applies on `day` or earlier?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als de staat "
                            "van `law` in `states` staat en `law` op `day` of eerder geldt?"},
            "almost": {"en": "Right for a company in California and New York in 2027, and one in Texas. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. Does your condition look at the day from "
                             "which each law applies?",
                       "nl": "Goed voor een bedrijf in Californië en New York in 2027, en een bedrijf in Texas. Maar "
                             "`{call}` geeft `{got}`, en het moet `{want}` zijn. Kijkt je voorwaarde naar de dag "
                             "waarop elke wet gaat gelden?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: on which day did the most laws start to "
                              "apply?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op welke dag gingen de meeste wetten "
                              "gelden?"},
        },
    ),
    "large_frontier": FunctionBox(
        name="large_frontier",
        function="large_frontier",
        start=_LF_START,
        solution=_LF,
        visible=[(_DEVELOPER["big lab"],), (_DEVELOPER["small lab"],)],
        hidden=[(_DEVELOPER["app maker"],), (_DEVELOPER["startup"],), (_DEVELOPER["cloud company"],),
                (_DEVELOPER["mid lab"],), (_NO_MODEL,), (_EXACTLY_500,)],
        show=_shown,
        first=[_DOTS],
        picture=large_frontier_picture,
        mistakes=[
            Mistake("bare", error=_unknown,
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `operations` is a "
                       "name that your function does not have. How do you write a key of a dict as a piece of "
                       "text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `operations` "
                       "een naam die je functie niet heeft. Hoe schrijf je een key van een dict als stuk tekst?"),
            Mistake("caret", wrong=_LF_CARET,
                    en="`{call}` gives `{got}`, and it should give `{want}`: in Python, `^` is not a power, and "
                       "`10^26` gives `16`. How do you write ten to the power 26 in Python?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: in Python is `^` geen macht, en `10^26` "
                       "geeft `16`. Hoe schrijf je tien tot de macht 26 in Python?"),
            Mistake("either", wrong=_LF_EITHER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your condition, one of the two "
                       "thresholds is enough. Which word asks for both?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je voorwaarde is een van de twee "
                       "drempels genoeg. Welk woord vraagt om allebei?"),
            Mistake("at-least", wrong=_LF_AT_LEAST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: SB 53 counts a model trained with more "
                       "than 10**26 operations, and 10**26 itself is not more. Which comparison is that?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: SB 53 telt een model dat met meer dan "
                       "10**26 operaties is getraind, en 10**26 zelf is niet meer. Welke vergelijking is dat?"),
            Mistake("frontier-only", wrong=_LF_FRONTIER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts every frontier "
                       "developer, even one with revenues below the threshold. What does the start code work out in "
                       "`rich`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt elke frontier-"
                       "ontwikkelaar, zelfs met een omzet onder de drempel. Wat rekent de startcode uit in `rich`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `developer` trained a model with "
                            "more than ten to the power 26 operations, and `rich` holds.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `developer` een model trainde met "
                            "meer dan tien tot de macht 26 operaties, en `rich` geldt."},
            "arguments": _args_text("developer", {"en": "one developer", "nl": "één ontwikkelaar"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when "
                            "`developer` trained with more than ten to the power 26 operations, and `rich` holds?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als "
                            "`developer` trainde met meer dan tien tot de macht 26 operaties, en `rich` geldt?"},
            "almost": {"en": "Right for the big lab and the small lab. But `{call}` gives `{got}`, and it should give "
                             "`{want}`. Does your condition look at the operations of the largest training run?",
                       "nl": "Goed voor het grote lab en het kleine lab. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Kijkt je voorwaarde naar de operaties van de grootste trainingsrun?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which developers meet only one of the two "
                              "thresholds?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke ontwikkelaars halen slechts één van "
                              "de twee drempels?"},
        },
    ),
}

REQUIRED = ["active", "applies", "large_frontier", "basis"]

CASES = [
    ("active", _AC_START, "empty", None),
    ("active", "", "empty", None),
    ("active", _AC, "correct", None),
    ("active", _ac('day >= order["signed"] and order["revoked"] > day'), "correct", None),
    ("active", _ac('order["signed"] <= day < order["revoked"]'), "correct", None),
    ("active", _AC_SIGNED, "almost", None),
    ("active", _AC_UNTIL, "wrong", "until"),
    ("active", _AC_REVOKED, "wrong", "revoked-only"),
    ("active", _AC_EITHER, "wrong", "either"),
    ("active", _AC_QUOTED, "wrong", "quoted-day"),
    ("active", _ac("False"), "wrong", None),
    ("active", _AC_BARE, "error", "bare"),
    ("active", _ac('order["signed"] <= day and day < order["revoked"])'), "error", None),
    ("active", _AC.replace("def active(order, day):", "def active(order):"), "error", "arguments"),
    ("active", _AC.replace(_AC_RETURN, "    if day == 0:\n    " + _AC_RETURN), "wrong", "unreached"),
    ("active", _AC.replace("return", "answer ="), "wrong", "no-return"),
    ("active", _AC.replace(_AC_RETURN, _AC_RETURN.replace("return ", "print(").rstrip() + ")\n"), "wrong", "prints"),
    ("active", _AC + "    more = ...\n", "wrong", "dots-left"),
    ("active", "x = 1\n", "wrong", "no-function"),
    ("applies", _AP_START, "empty", None),
    ("applies", "", "empty", None),
    ("applies", _AP, "correct", None),
    ("applies", _ap('day >= law["effective"] and law["state"] in states'), "correct", None),
    ("applies", _ap('law["effective"] <= day and states.count(law["state"]) > 0'), "correct", None),
    ("applies", _AP_STATE, "almost", None),
    ("applies", _AP_EVERY, "wrong", "every-state"),
    ("applies", _AP_EITHER, "wrong", "either"),
    ("applies", _AP_AFTER, "wrong", "after"),
    ("applies", _AP_EQUAL, "wrong", "equal"),
    ("applies", _ap('law["state"] in states and law["effective"] == day'), "wrong", None),
    ("applies", _AP_LIST_IN, "error", "list-in"),
    ("applies", _AP_BARE, "error", "bare"),
    ("applies", _ap('law["state"] in states and law["effective"] <= day)'), "error", None),
    ("applies", _AP.replace("def applies(laws, states, day):", "def applies(laws, states):"), "error", "arguments"),
    ("applies", _AP.replace("    return names\n", "    if day == 0:\n        return names\n"), "wrong", "unreached"),
    ("applies", _AP.replace("    return names\n", "    answer = names\n"), "wrong", "no-return"),
    ("applies", _AP.replace("    return names\n", "    print(names)\n"), "wrong", "prints"),
    ("applies", _AP + "    more = ...\n", "wrong", "dots-left"),
    ("applies", "x = 1\n", "wrong", "no-function"),
    ("large_frontier", _LF_START, "empty", None),
    ("large_frontier", "", "empty", None),
    ("large_frontier", _LF, "correct", None),
    ("large_frontier", _lf('rich and developer["operations"] > 10 ** 26'), "correct", None),
    ("large_frontier", _lf('developer["operations"] > 100000000000000000000000000 and rich'), "correct", None),
    ("large_frontier", _LF_RICH, "almost", None),
    ("large_frontier", _LF_CARET, "wrong", "caret"),
    ("large_frontier", _LF_EITHER, "wrong", "either"),
    ("large_frontier", _LF_AT_LEAST, "wrong", "at-least"),
    ("large_frontier", _LF_FRONTIER, "wrong", "frontier-only"),
    ("large_frontier", _lf("not rich"), "wrong", None),
    ("large_frontier", _LF_BARE, "error", "bare"),
    ("large_frontier", _lf('developer["operations"] > 10**26 and rich)'), "error", None),
    ("large_frontier", _LF.replace("def large_frontier(developer):", "def large_frontier():"), "error", "arguments"),
    ("large_frontier", _LF.replace(_LF_RETURN, "    if rich == 7:\n    " + _LF_RETURN), "wrong", "unreached"),
    ("large_frontier", _LF.replace(_LF_RETURN, _LF_RETURN.replace("return", "answer =")), "wrong", "no-return"),
    ("large_frontier", _LF.replace(_LF_RETURN, _LF_RETURN.replace("return ", "print(").rstrip() + ")\n"), "wrong",
     "prints"),
    ("large_frontier", _LF + "    more = ...\n", "wrong", "dots-left"),
    ("large_frontier", "x = 1\n", "wrong", "no-function"),
]
