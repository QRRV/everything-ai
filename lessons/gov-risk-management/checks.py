"""Checks of the lesson gov-risk-management: scores gives the score of each risk of a risk register, likelihood times
impact, for the two columns it is given; above gives the risks whose score after the measures stays above the risk
appetite; respond gives what an organization does with a risk of a given score: accept, treat or stop.

Sources, read on 3 December 2026. This lesson is not legal advice, and PickCV, its register and the webshop chatbot of
SHOP are made up by the course.
- NIST, Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1, released on 26 January 2023,
  https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf and https://airc.nist.gov/airmf-resources/airmf/1-sec-risk/.
  It is intended for voluntary use. Section 1.1: risk is "the composite measure of an event's probability of occurring
  and the magnitude or degree of the consequences". Section 1.2.2: risk tolerance is the readiness to bear the risk in
  order to achieve its objectives; the AI RMF can be used to prioritize risk, but it does not prescribe risk
  tolerance; where no guidelines exist, organizations should define a reasonable risk tolerance. Section 1.2.3 (page
  8): residual risk is risk remaining after risk treatment (source: ISO Guide 73), it directly affects end users or
  affected individuals and communities, and documenting it informs end users about potential negative impacts; when
  an AI system presents unacceptable negative risk levels, development and deployment should cease in a safe manner
  until the risks can be sufficiently managed; the highest risks call for the most urgent prioritization.
- The AI RMF Core, https://airc.nist.gov/airmf-resources/airmf/5-sec-core/: four functions, govern, map, measure and
  manage; govern is a cross-cutting function infused throughout AI risk management that enables the other functions;
  GOVERN cultivates and implements a culture of risk management; MAP establishes the context to frame the risks of an
  AI system; MAP 1.5: organizational risk tolerances are determined and documented.
- The AI RMF Playbook on MANAGE, https://airc.nist.gov/airmf-resources/playbook/manage/: MANAGE 1.1, whether the
  system achieves its intended purpose and whether its development or deployment should proceed; MANAGE 1.2,
  treatment of documented risks is prioritized based on impact, likelihood, or available resources or methods; MANAGE
  1.3, responses to the risks deemed high priority are developed, planned and documented, and the options can include
  mitigating, transferring, avoiding or accepting; MANAGE 1.4, negative residual risks (the sum of all unmitigated
  risks) to downstream acquirers of AI systems and to end users are documented.
- NIST, https://www.nist.gov/itl/ai-risk-management-framework: the Generative AI Profile, NIST AI 600-1, on 26 July
  2024; the AI RMF 1.0 is being revised as part of the White House AI Action Plan, without a date for the new version.
- AI Act, Article 9, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-9 (consolidated text as at 27 July
  2026): a risk management system for high-risk AI systems (9(1)), a continuous iterative process planned and run
  throughout the entire lifecycle (9(2)); the residual risk of each hazard and the overall residual risk must be
  judged acceptable (9(5)), with (a) elimination or reduction by design, (b) mitigation and control of risks that
  cannot be eliminated, and (c) information and, where appropriate, training for deployers.
- ISO/IEC 23894:2023, Information technology, Artificial intelligence, Guidance on risk management, first edition
  2023-02, from the preview at https://webstore.ansi.org/preview-pages/ISO/preview_ISO+IEC+23894-2023.pdf: to be used
  in connection with ISO 31000:2018, whose clause structure it mirrors: clause 4 principles, clause 5 framework, with
  leadership and commitment, clause 6 the risk management process: communication and consultation; scope, context
  and criteria; risk assessment (identification, analysis, evaluation); risk treatment; monitoring and review;
  recording and reporting. Annex C maps the process onto the life cycle of an AI system.
- ISO Guide 73:2009, as quoted by Wolters Kluwer (2021), https://www.wolterskluwer.com/en/expert-insights/risk-appetite-
  and-risk-tolerance-whats-the-difference: risk appetite is the "amount and type of risk that an organization is
  willing to pursue or retain"; risk tolerance is the readiness to bear the risk after risk treatment in order to
  achieve its objectives.
- MIT AI Risk Repository, https://ide.mit.edu/insights/mit-researchers-create-an-open-ai-risk-repository (21 August
  2024): 43 frameworks, 777 risks, 7 domains and 23 subdomains; the average framework covers only 34% of the
  subdomains, and even the most thorough 70%. https://airisk.mit.edu/blog/repository-update-december-2025: over 1,600
  risks from 65 frameworks in December 2025.
- AI Act, Article 5(1)(f): AI systems that infer the emotions of a person at the workplace are forbidden, except for
  medical or safety reasons.

REGISTER is the risk register of PickCV, a made-up AI system that ranks job applications for a company: one row per
risk, with its likelihood and its impact from 1 to 5, before the measures and after them. SHOP is a smaller register,
of a made-up chatbot in a webshop, with the same columns. A score is likelihood times impact, from 1 to 25; the
company's appetite is 6 and its limit 15. The pictures show the learner's numbers and names with html.escape.
"""
import ast
import copy
import html
import math

import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-risk-management"
LANGS = ("en", "nl")

COLUMNS = ["risk", "likelihood", "impact", "likelihood_after", "impact_after"]
# the risks of PickCV: likelihood and impact from 1 to 5, before the measures and after them
_PICKCV = [
    ("bias", 4, 5, 2, 4),
    ("overtrust", 4, 4, 3, 3),
    ("injection", 3, 4, 1, 4),
    ("leak", 2, 5, 1, 5),
    ("opaque", 5, 3, 2, 3),
    ("drift", 3, 3, 2, 2),
    ("outage", 2, 2, 2, 2),
    ("language", 3, 3, 2, 3),
    ("dates", 3, 2, 3, 2),
    ("vendor", 3, 3, 2, 2),
]
# the risks of a made-up chatbot in a webshop, in the same columns
_SHOPBOT = [
    ("price", 4, 3, 3, 3),
    ("leak", 2, 4, 1, 4),
    ("injection", 3, 3, 2, 3),
    ("rude", 3, 2, 3, 2),
    ("outage", 2, 2, 2, 2),
]
REGISTER = pd.DataFrame(_PICKCV, columns=COLUMNS)
SHOP = pd.DataFrame(_SHOPBOT, columns=COLUMNS)
RISKS = list(REGISTER["risk"])
APPETITE, LIMIT = 6, 15   # PickCV's company accepts a score up to 6, and stops at 15 or more
TOP = 25                  # the highest score: 5 times 5
RESPONSES = ["accept", "treat", "stop"]


def scores(register, likelihood, impact):
    return register[likelihood] * register[impact]


def above(register, appetite):
    return register[register["likelihood_after"] * register["impact_after"] > appetite]["risk"]


def respond(score, appetite, limit):
    if score >= limit:
        return "stop"
    if score > appetite:
        return "treat"
    return "accept"


def numbers() -> dict:
    """The numbers the text uses, worked out from the registers."""
    before = scores(REGISTER, "likelihood", "impact")
    after = scores(REGISTER, "likelihood_after", "impact_after")

    def tally(values) -> dict:
        found = [respond(int(v), APPETITE, LIMIT) for v in values]
        return {r: found.count(r) for r in RESPONSES}

    return {
        "risks": len(REGISTER),
        "before": dict(zip(RISKS, map(int, before))),
        "after": dict(zip(RISKS, map(int, after))),
        "before_total": int(before.sum()),
        "after_total": int(after.sum()),
        "after_lowest": int(after.min()),
        "responses_before": tally(before),
        "responses_after": tally(after),
        "above": {a: list(above(REGISTER, a)) for a in (4, 6, 8, 9)},
        "shop_before": list(map(int, scores(SHOP, "likelihood", "impact"))),
        "shop_after": list(map(int, scores(SHOP, "likelihood_after", "impact_after"))),
        "shop_above": list(above(SHOP, APPETITE)),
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
        "title": "The four functions of the NIST AI RMF",
        "caption": "GOVERN runs through all; in gray, the steps of ISO/IEC 23894",
        "govern": ("GOVERN", "culture, policies, who is accountable, the appetite",
                   "ISO: principles, framework, leadership and commitment"),
        "boxes": [("MAP", ["the system, its use", "who it affects", "list the risks"],
                   ["scope, context,", "criteria;", "identification"]),
                  ("MEASURE", ["likelihood, impact", "test and track", "a score for each"],
                   ["analysis,", "evaluation"]),
                  ("MANAGE", ["treat or accept", "stop if too high", "tell what is left"],
                   ["treatment,", "monitoring, review"])],
        "again": "again, through the whole life of the system",
        "alt": "The four functions of the NIST AI RMF. GOVERN runs through the other three: culture, policies, who is "
               "accountable, and the appetite; in ISO/IEC 23894, the principles, the framework, leadership and "
               "commitment. MAP: the system, its use, who it affects, list the risks; in ISO, scope, context and "
               "criteria, and identification. MEASURE: likelihood and impact, test and track, a score for each; in "
               "ISO, analysis and evaluation. MANAGE: treat or accept, stop if too high, tell what is left; in ISO, "
               "treatment, and monitoring and review. Then again, through the whole life of the system.",
    },
    "nl": {
        "title": "De vier functies van het NIST AI RMF",
        "caption": "GOVERN loopt overal door; grijs: de stappen van ISO/IEC 23894",
        "govern": ("GOVERN", "cultuur, beleid, wie verantwoordelijk is, risicobereidheid",
                   "ISO: principes, kader, leiderschap en betrokkenheid"),
        "boxes": [("MAP", ["systeem en gebruik", "wie het raakt", "risico's opsommen"],
                   ["scope, context,", "criteria;", "identificeren"]),
                  ("MEASURE", ["kans en impact", "testen en volgen", "elk een score"],
                   ["analyseren,", "evalueren"]),
                  ("MANAGE", ["behandelen of", "accepteren, stoppen", "restrisico melden"],
                   ["behandelen,", "monitoren"])],
        "again": "opnieuw, het hele leven van het systeem door",
        "alt": "De vier functies van het NIST AI RMF. GOVERN loopt door de andere drie heen: cultuur, beleid, wie "
               "verantwoordelijk is, en de risicobereidheid; in ISO/IEC 23894 de principes, het kader, leiderschap en "
               "betrokkenheid. MAP: systeem en gebruik, wie het raakt, risico's opsommen; in ISO scope, context en "
               "criteria, en identificeren. MEASURE: kans en impact, testen en volgen, elk een score; in ISO analyseren "
               "en evalueren. MANAGE: behandelen of accepteren, stoppen, restrisico melden; in ISO behandelen en "
               "monitoren. Daarna opnieuw, het hele leven van het systeem door.",
    },
}

_BX0, _BW, _BGAP = 15.0, 96.0, 8.0   # the boxes of MAP, MEASURE and MANAGE: left side of the first, width, gap
_BTOP = 86.0                          # the top of the three boxes


def _arrow(x1: float, x2: float, y: float, stroke: str) -> list:
    """A short arrow from x1 to x2 at height y, its head at x2."""
    d = 4.0 if x2 > x1 else -4.0
    return [_line(x1, y, x2 - d, y, stroke, 1.2),
            f'<path d="M{x2:.1f},{y:.1f} L{x2 - d:.1f},{y - 3:.1f} L{x2 - d:.1f},{y + 3:.1f} Z" '
            f'style="fill:{stroke}"/>']


def idea_picture(lang: str) -> str:
    """GOVERN as a frame around MAP, MEASURE and MANAGE, each with what it does and, in gray, the steps of ISO/IEC
    23894 that do the same; an arrow under the boxes goes back to MAP. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    name, line, iso = w["govern"]
    box_h = 20.0 + 11.0 * max(len(b[1]) for b in w["boxes"]) + 6.0 + 10.0 * max(len(b[2]) for b in w["boxes"]) + 4.0
    frame_bottom = _BTOP + box_h + 30.0
    parts += [_rect(8, 40, 314, frame_bottom - 40, "var(--ea-page)", ink2, rx=6),
              _t(16, 55, name, 10.5, 700, ink), _t(16, 67, line, 9, 500, ink2), _t(16, 78, iso, 8.5, 500, ink3)]
    for k, (head, lines, steps) in enumerate(w["boxes"]):
        x = _BX0 + k * (_BW + _BGAP)
        parts += [_rect(x, _BTOP, _BW, box_h, "var(--ea-inset)", ink3, rx=4), _t(x + 6, _BTOP + 14, head, 10, 700, ink)]
        y = _BTOP + 27
        for text_ in lines:
            parts.append(_t(x + 6, y, text_, 8.5, 500, ink2))
            y += 11
        y += 4
        for text_ in steps:
            parts.append(_t(x + 6, y, text_, 8, 500, ink3))
            y += 10
        if k:
            parts += _arrow(x - _BGAP + 1, x - 1, _BTOP + 10, ink2)
    back = _BTOP + box_h + 10
    first_mid, last_mid = _BX0 + _BW / 2, _BX0 + 2 * (_BW + _BGAP) + _BW / 2
    bottom = _BTOP + box_h
    parts += [_line(last_mid, bottom, last_mid, back, ink2, 1.2), _line(last_mid, back, first_mid, back, ink2, 1.2),
              _line(first_mid, back, first_mid, bottom + 4, ink2, 1.2),
              f'<path d="M{first_mid:.1f},{bottom:.1f} L{first_mid - 3:.1f},{bottom + 4:.1f} '
              f'L{first_mid + 3:.1f},{bottom + 4:.1f} Z" style="fill:{ink2}"/>',
              _t(165, back + 13, w["again"], 8.5, 500, ink2, "middle")]
    return _svg(frame_bottom + 6, w["alt"], parts)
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
        "scores": {
            "title": "Your scores on PickCV's register",
            "intro": "A row for each risk of `C.REGISTER`: the open bar is its score before the measures, the filled "
                     "bar its score after them, both by your `scores`. The dashed lines are the appetite, 6, and the "
                     "limit, 15.",
            "none": "Here comes a row for each risk, once `scores(register, likelihood, impact)` gives back a number "
                    "for each row of `register`.",
            "right": "Right: the measures bring the total from 110 to 56, but no risk ends below 4: some risk is "
                     "always left. Two risks stay above the appetite: bias, at 8, and overtrust, at 9.",
            "off": "The rows with a dashed line differ from what the course gives: likelihood times impact, row by "
                   "row.",
            "elsewhere": "Right for PickCV, but not for the other cases of the check. Does your function use the "
                         "columns named in `likelihood` and `impact`, of the table in `register`?",
            "plus": "Your scores are likelihood plus impact. The course combines the two by multiplying: what do 4 "
                    "and 5 give then?",
            "fixed": "Your bars after the measures are as long as the ones before. Does your function use the columns "
                     "named in `likelihood` and `impact`, and not fixed ones?",
            "before": "before",
            "after": "after the measures",
            "total": "total: {before} → {after}",
            "appetite": "appetite 6",
            "limit": "limit 15",
        },
        "above": {
            "title": "Your above on PickCV's register",
            "intro": "Each risk of `C.REGISTER` in the cell of its likelihood and impact after the measures; the "
                     "shaded cells, past the line, have a score above the appetite of 6. A filled label is a risk that your "
                     "`above(C.REGISTER, 6)` gives.",
            "none": "Here come the risks you pick, once `above(register, appetite)` gives back the names in the column "
                    "`\"risk\"`.",
            "right": "Right: after the measures, bias and overtrust stay above the appetite. The company treats them "
                     "further, or accepts them on purpose, and tells the recruiters what is left.",
            "off": "The labels in purple differ from what the course gives: the risks whose score after the measures "
                   "is above the appetite.",
            "elsewhere": "Right for PickCV with an appetite of 6, but not for the other cases of the check. Does your "
                         "function use `appetite`, and the table in `register`?",
            "before": "Your function picks the risks by their scores before the measures. Which columns hold the "
                      "likelihood and the impact after them?",
            "at": "Your function also picks the risks with a score of exactly 6. Is a score equal to the appetite "
                  "above it?",
            "likelihood": "likelihood",
            "impact": "impact",
            "yours_line": "yours: {names}",
            "nothing": "nothing",
        },
        "respond": {
            "title": "Your respond, score by score",
            "intro": "Each cell is a score from 1 to 25, with what your `respond` says for it: once with the appetite "
                     "and limit of PickCV's company, 6 and 15, and once with 10 and 20. Below, what it says for the "
                     "risks of `C.REGISTER`.",
            "none": "Here come the scores from 1 to 25, once `respond(score, appetite, limit)` gives back "
                    "`\"accept\"`, `\"treat\"` or `\"stop\"` for each.",
            "right": "Right: before the measures, 3 risks of PickCV call for a stop, 5 for treatment and 2 can be "
                     "accepted. After them, none calls for a stop: 2 need more treatment, and 8 can be accepted.",
            "off": "The cells with a dashed line differ from what the course gives: `\"stop\"` from `limit` up, "
                   "`\"treat\"` above `appetite`, and `\"accept\"` up to it.",
            "elsewhere": "Right for these scores, but not for the other cases of the check. Does your function use "
                         "`appetite` and `limit`, and not fixed numbers?",
            "boundary": "At exactly the limit, your function says `\"treat\"`. A score at the limit is too high to go "
                        "on with: which comparison counts the limit itself?",
            "row": "appetite {appetite}, limit {limit}",
            "before": "PickCV before the measures",
            "after": "PickCV after the measures",
        },
        "yours": {"scores": "yours: scores", "above": "yours: above", "respond": "yours: respond"},
        "alt": {"scores": "Your scores on PickCV's register, before and after the measures: {rows}.",
                "above": "Your above on PickCV's register, with an appetite of 6: {rows}.",
                "respond": "Your respond for the scores 1 to 25: {rows}."},
    },
    "nl": {
        "scores": {
            "title": "Je scores op het register van PickCV",
            "intro": "Een rij per risico van `C.REGISTER`: de open balk is de score voor de maatregelen, de gevulde "
                     "balk de score na de maatregelen, allebei volgens je `scores`. De streepjeslijnen zijn de "
                     "risicobereidheid, 6, en de grens, 15.",
            "none": "Hier komt een rij per risico, zodra `scores(register, likelihood, impact)` een getal teruggeeft "
                    "voor elke rij van `register`.",
            "right": "Goed: de maatregelen brengen het totaal van 110 naar 56, maar geen enkel risico komt onder 4: er "
                     "blijft altijd wat risico over. Twee risico's blijven boven de risicobereidheid: bias, op 8, en "
                     "overtrust, op 9.",
            "off": "De rijen met een streepjeslijn wijken af van de uitkomst van de course: kans maal impact, rij voor "
                   "rij.",
            "elsewhere": "Goed voor PickCV, maar niet voor de andere gevallen van de check. Gebruikt je functie de "
                         "kolommen met de namen in `likelihood` en `impact`, van de tabel in `register`?",
            "plus": "Je scores zijn kans plus impact. De course combineert de twee door te vermenigvuldigen: wat "
                    "geven 4 en 5 dan?",
            "fixed": "Je balken na de maatregelen zijn even lang als de balken van voor de maatregelen. Gebruikt je functie de kolommen "
                     "met de namen in `likelihood` en `impact`, en geen vaste kolommen?",
            "before": "voor",
            "after": "na de maatregelen",
            "total": "totaal: {before} → {after}",
            "appetite": "risicobereidheid 6",
            "limit": "grens 15",
        },
        "above": {
            "title": "Je above op het register van PickCV",
            "intro": "Elk risico van `C.REGISTER` in het vak van de kans en de impact na de maatregelen; de grijze "
                     "vakken voorbij de lijn hebben een score boven de risicobereidheid van 6. Een gevuld label is een risico uit je "
                     "`above(C.REGISTER, 6)`.",
            "none": "Hier komen de risico's van je keuze, zodra `above(register, appetite)` de namen in de kolom "
                    "`\"risk\"` teruggeeft.",
            "right": "Goed: na de maatregelen blijven bias en overtrust boven de risicobereidheid. Het bedrijf "
                     "behandelt deze twee risico's verder, of accepteert de twee bewust, en vertelt de "
                     "recruiters wat er overblijft.",
            "off": "De paarse labels wijken af van de uitkomst van de course: de risico's met een score boven de "
                   "risicobereidheid na de maatregelen.",
            "elsewhere": "Goed voor PickCV met een risicobereidheid van 6, maar niet voor de andere gevallen van de "
                         "check. Gebruikt je functie `appetite`, en de tabel in `register`?",
            "before": "Je functie kiest de risico's op de scores voor de maatregelen. In welke kolommen staan de kans "
                      "en de impact na de maatregelen?",
            "at": "Je functie kiest ook de risico's met een score van precies 6. Ligt een score van precies de "
                  "risicobereidheid erboven?",
            "likelihood": "kans",
            "impact": "impact",
            "yours_line": "jouw uitkomst: {names}",
            "nothing": "niets",
        },
        "respond": {
            "title": "Je respond, score voor score",
            "intro": "Elk vak is een score van 1 tot 25, met het antwoord van je `respond`: één keer met de "
                     "risicobereidheid en grens van het bedrijf achter PickCV, 6 en 15, en één keer met 10 en 20. "
                     "Daaronder het antwoord voor de risico's van `C.REGISTER`.",
            "none": "Hier komen de scores van 1 tot 25, zodra `respond(score, appetite, limit)` voor elke score "
                    "`\"accept\"`, `\"treat\"` of `\"stop\"` teruggeeft.",
            "right": "Goed: voor de maatregelen vragen 3 risico's van PickCV om een stop, 5 om behandeling, en 2 "
                     "kunnen geaccepteerd worden. Na de maatregelen vraagt geen enkel risico om een stop: 2 hebben meer "
                     "behandeling nodig, en 8 kunnen geaccepteerd worden.",
            "off": "De vakken met een streepjeslijn wijken af van de uitkomst van de course: `\"stop\"` vanaf `limit`, "
                   "`\"treat\"` boven `appetite`, en `\"accept\"` tot en met `appetite`.",
            "elsewhere": "Goed voor deze scores, maar niet voor de andere gevallen van de check. Gebruikt je functie "
                         "`appetite` en `limit`, en geen vaste getallen?",
            "boundary": "Precies op de grens zegt je functie `\"treat\"`. Een score op de grens is te hoog om mee door "
                        "te gaan: welke vergelijking telt de grens zelf mee?",
            "row": "risicobereidheid {appetite}, grens {limit}",
            "before": "PickCV voor de maatregelen",
            "after": "PickCV na de maatregelen",
        },
        "yours": {"scores": "jouw scores", "above": "jouw above", "respond": "jouw respond"},
        "alt": {"scores": "Je scores op het register van PickCV, voor en na de maatregelen: {rows}.",
                "above": "Je above op het register van PickCV, met een risicobereidheid van 6: {rows}.",
                "respond": "Je respond voor de scores 1 tot 25: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _plain_list(v) -> list | None:
    """A Series, list, tuple or array as a plain list of its values; None for anything else, such as a table."""
    if isinstance(v, pd.DataFrame) or isinstance(v, (str, bytes, dict)):
        return None
    if hasattr(v, "tolist"):
        v = v.tolist()
    if isinstance(v, (list, tuple)):
        return [x.item() if hasattr(x, "item") else x for x in v]
    return None


def _numbers(v) -> list | None:
    """The learner's scores as plain numbers, or None when they are not one number per row."""
    values = _plain_list(v)
    if values is None or any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in values):
        return None
    return [float(x) for x in values]


def _names(v) -> list | None:
    """The learner's names as plain text, or None when they are not names."""
    values = _plain_list(v)
    if values is None or any(not isinstance(x, str) for x in values):
        return None
    return values


def _same_names(a, b) -> bool:
    """The same names in any order: a Series, a list or a tuple of the same names; anything else compares as a
    value, so a table is never the same as names."""
    na, nb = _names(a), _names(b)
    if na is not None and nb is not None:
        return sorted(na) == sorted(nb)
    return check.same_value(a, b)


_SHOWN = 10   # the most values a message writes out


def _shown(v):
    """{got} and {want} in a message: a Series as the list of its values, a table by its number of rows."""
    if isinstance(v, pd.DataFrame):
        return {"en": f"a table of {len(v)} rows", "nl": f"een tabel van {len(v)} rijen"}
    if isinstance(v, pd.Series):
        values = [x.item() if hasattr(x, "item") else x for x in v.tolist()]
        values = [int(x) if isinstance(x, float) and x.is_integer() else x for x in values]
        if len(values) <= _SHOWN:
            return check._as_value(values)
        head = check._as_value(values[:_SHOWN])[:-2] + ", …]`"
        return {"en": f"{head} ({len(values)} values in all)", "nl": f"{head} ({len(values)} waarden in totaal)"}
    return check._as_value(v)


def _elsewhere(seen, fn, course, compare) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(compare(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _same_number(a, b) -> bool:
    return a is not None and b is not None and abs(a - b) <= 1e-6 * max(1.0, abs(b))


def _number(v: float) -> str:
    return str(int(v)) if float(v).is_integer() else f"{v:g}"


_SY0, _SROW = 52.0, 17.0     # the picture of scores: first row, row height
_SX, _SW = 92.0, 200.0       # the track: its left side, and its width for a score of 25


def _sx(score: float) -> float:
    return _SX + _SW * max(0.0, min(score, TOP)) / TOP


def scores_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["scores"]
    fn = _fn(seen)
    got = {}
    for when in ("before", "after"):
        cols = ("likelihood", "impact") if when == "before" else ("likelihood_after", "impact_after")
        values = None if fn is None else _numbers(_call(lambda cols=cols: fn(REGISTER.copy(), *cols)))
        if values is None or len(values) != len(REGISTER):
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[when] = values
    want = {"before": list(scores(REGISTER, "likelihood", "impact")),
            "after": list(scores(REGISTER, "likelihood_after", "impact_after"))}
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_line(_sx(APPETITE), 34, _sx(APPETITE), _SY0 + _SROW * len(REGISTER), ink2, 1, "3 2"),
             _line(_sx(LIMIT), 34, _sx(LIMIT), _SY0 + _SROW * len(REGISTER), ink2, 1, "3 2"),
             _t(_sx(APPETITE), 30, w["appetite"], 8.5, 500, ink2, "middle"),
             _t(_sx(LIMIT), 30, w["limit"], 8.5, 500, ink2, "middle")]
    off = False
    alt_rows = []
    for k, risk in enumerate(RISKS):
        y = _SY0 + k * _SROW
        b, a = got["before"][k], got["after"][k]
        right_ = _same_number(b, want["before"][k]) and _same_number(a, want["after"][k])
        off = off or not right_
        color = pred if right_ else loss
        parts += [_t(8, y + 9, risk, 9, 500, ink2, font=_MONO),
                  _rect(_SX, y + 1, _sx(b) - _SX, 10, "none", ink3, rx=2),
                  _rect(_SX, y + 3, _sx(a) - _SX, 6, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                        color, rx=1)]
        if not right_:
            parts.append(_rect(4, y - 1.5, 322, 14, "none", ink, "2 1.5", rx=3))
        shown = f"{_number(b)} → {_number(a)}"
        parts.append(_t(322, y + 9.5, shown, 9, 700, _PRED_TEXT if right_ else loss, "end"))
        alt_rows.append(f"{risk}: {shown}")
    y = _SY0 + len(REGISTER) * _SROW + 6
    parts += [_rect(_SX, y, 14, 9, "none", ink3, rx=2), _t(_SX + 18, y + 8, w["before"], 8.5, 500, ink2),
              _rect(_SX + 70, y + 1.5, 14, 6, "var(--ea-pred-wash)", pred, rx=1),
              _t(_SX + 88, y + 8, w["after"], 8.5, 500, ink2),
              _t(322, y + 22, w["total"].format(before=_number(sum(got["before"])), after=_number(sum(got["after"]))),
                 9, 700, ink, "end")]
    parts.insert(0, _t(322, 12, words_["yours"]["scores"], 10.5, 700, loss if off else _PRED_TEXT, "end"))
    if off:
        plus = [float(x) for x in REGISTER["likelihood"] + REGISTER["impact"]]
        plus_after = [float(x) for x in REGISTER["likelihood_after"] + REGISTER["impact_after"]]
        if all(map(_same_number, got["before"], plus)) and all(map(_same_number, got["after"], plus_after)):
            note = _note(w["plus"], _LOSS_UI)
        elif all(map(_same_number, got["before"], want["before"])) and \
                all(map(_same_number, got["after"], want["before"])):
            note = _note(w["fixed"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, scores, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["scores"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 30, alt, parts) + note, alt=w["title"])


_MX, _MY, _MW, _MH = 62.0, 34.0, 50.0, 40.0   # the matrix of above: left, top, cell width, cell height


def above_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["above"]
    fn = _fn(seen)
    names = None if fn is None else _names(_call(lambda: fn(REGISTER.copy(), APPETITE)))
    if names is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = set(above(REGISTER, APPETITE))
    mine = set(names)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = []
    for li in range(1, 6):
        for im in range(1, 6):
            x, y = _MX + (im - 1) * _MW, _MY + (5 - li) * _MH
            high = li * im > APPETITE
            parts += [_rect(x, y, _MW, _MH, "var(--ea-inset)" if high else "var(--ea-page)", ink3, rx=0),
                      _t(x + _MW - 3, y + 9, str(li * im), 8, 500, ink3, "end")]
    for li in range(1, 6):
        parts.append(_t(_MX - 6, _MY + (5 - li) * _MH + _MH / 2 + 3, str(li), 9, 500, ink2, "end"))
        for im in range(1, 6):
            x, y = _MX + (im - 1) * _MW, _MY + (5 - li) * _MH
            if li * im > APPETITE and im > 1 and li * (im - 1) <= APPETITE:
                parts.append(_line(x, y, x, y + _MH, ink2, 1.8))
            if li * im > APPETITE and li > 1 and (li - 1) * im <= APPETITE:
                parts.append(_line(x, y + _MH, x + _MW, y + _MH, ink2, 1.8))
    for im in range(1, 6):
        parts.append(_t(_MX + (im - 0.5) * _MW, _MY + 5 * _MH + 12, str(im), 9, 500, ink2, "middle"))
    parts += [_t(_MX - 6, _MY - 6, w["likelihood"], 9, 700, ink2, "end"),
              _t(_MX + 5 * _MW, _MY + 5 * _MH + 26, w["impact"], 9, 700, ink2, "end")]
    off = False
    alt_rows = []
    filled: dict = {}
    for risk, li, im in zip(RISKS, REGISTER["likelihood_after"], REGISTER["impact_after"]):
        li, im = int(li), int(im)
        k = filled.get((li, im), 0)
        filled[(li, im)] = k + 1
        x, y = _MX + (im - 1) * _MW + 2, _MY + (5 - li) * _MH + 12 + k * 9.5
        picked, should = risk in mine, risk in want
        right_ = picked == should
        off = off or not right_
        color = _PRED_TEXT if right_ else loss
        if picked:
            parts.append(_rect(x, y - 1, _MW - 4, 9.5, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                               pred if right_ else loss, rx=2))
        elif not right_:
            parts.append(_rect(x, y - 1, _MW - 4, 9.5, "none", loss, "2 1.5", rx=2))
        parts.append(_t(x + 2, y + 6.5, risk, 8, 700 if picked else 500, color if (picked or not right_) else ink2,
                        font=_MONO))
        alt_rows.append(f"{risk} {li}×{im}{' ✓' if picked else ''}")
    extra = [n for n in names if n not in RISKS]
    off = off or bool(extra) or len(names) != len(mine)
    line = w["yours_line"].format(names=", ".join(names) if names else w["nothing"])
    y_end = _MY + 5 * _MH + 44
    parts.append(_t(8, y_end, line if len(line) <= 60 else line[:59] + "…", 9, 700, loss if off else _PRED_TEXT))
    parts.insert(0, _t(322, 12, words_["yours"]["above"], 10.5, 700, loss if off else _PRED_TEXT, "end"))
    if off:
        before_ = set(REGISTER[scores(REGISTER, "likelihood", "impact") > APPETITE]["risk"])
        at_ = set(REGISTER[scores(REGISTER, "likelihood_after", "impact_after") >= APPETITE]["risk"])
        if mine == before_:
            note = _note(w["before"], _LOSS_UI)
        elif mine == at_:
            note = _note(w["at"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, above, _same_names):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["above"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y_end + 6, alt, parts) + note, alt=w["title"])


_RX, _RC = 13.0, 12.0   # the strips of respond: left side, width of the cell of one score
_ROWS = [(APPETITE, LIMIT), (10, 20)]


def respond_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["respond"]
    fn = _fn(seen)
    if fn is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    got = {}
    for appetite, limit in _ROWS:
        found_ = _call(lambda a=appetite, b=limit: [fn(s, a, b) for s in range(1, TOP + 1)])
        if type(found_) is not list or not all(isinstance(x, str) for x in found_):
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[(appetite, limit)] = found_
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = []
    off = False
    alt_rows = []
    y = 28.0
    for appetite, limit in _ROWS:
        mine = got[(appetite, limit)]
        want = [respond(s, appetite, limit) for s in range(1, TOP + 1)]
        parts.append(_t(8, y + 2, w["row"].format(appetite=appetite, limit=limit), 9, 700, ink2))
        top_ = y + 8
        start = 0
        while start < TOP:
            end = start
            while end + 1 < TOP and mine[end + 1] == mine[start]:
                end += 1
            right_ = all(mine[i] == want[i] for i in range(start, end + 1))
            x0, x1 = _RX + start * _RC, _RX + (end + 1) * _RC
            fill = {"accept": "var(--ea-page)", "treat": "var(--ea-pred-wash)", "stop": "var(--ea-inset)"}.get(
                mine[start], "var(--ea-loss-wash)")
            parts.append(_rect(x0, top_, x1 - x0, 18, fill, pred if right_ else loss, rx=2))
            label = mine[start] if len(mine[start]) <= 12 else mine[start][:11] + "…"
            if x1 - x0 >= 6 * len(label) + 6:
                parts.append(_t((x0 + x1) / 2, top_ + 12.5, label, 8.5, 700, _PRED_TEXT if right_ else loss,
                                "middle", _MONO))
            alt_rows.append(f"{w['row'].format(appetite=appetite, limit=limit)}, {start + 1} to {end + 1}: "
                            f"{mine[start]}")
            start = end + 1
        for i in range(TOP):
            if mine[i] != want[i]:
                off = True
                parts.append(_rect(_RX + i * _RC - 1, top_ - 2, _RC + 2, 22, "none", ink, "2 1.5", rx=2))
        for s in (1, appetite, limit, TOP):
            parts.append(_t(_RX + (s - 0.5) * _RC, top_ + 30, str(s), 8, 500, ink3, "middle"))
        y = top_ + 46
    tallies = {}
    for when, cols in (("before", ("likelihood", "impact")), ("after", ("likelihood_after", "impact_after"))):
        found_ = _call(lambda cols=cols: [fn(int(v), APPETITE, LIMIT) for v in scores(REGISTER, *cols)])
        found_ = found_ if type(found_) is list else []
        tallies[when] = {r: sum(1 for x in found_ if x == r) for r in RESPONSES}
        text_ = f"{w[when]}: " + ", ".join(f"{tallies[when][r]} {r}" for r in reversed(RESPONSES))
        parts.append(_t(8, y, text_, 9, 700, ink2))
        y += 15
    parts.insert(0, _t(322, 12, words_["yours"]["respond"], 10.5, 700, loss if off else _PRED_TEXT, "end"))
    if off:
        def strict(score, appetite, limit):
            return "stop" if score > limit else "treat" if score > appetite else "accept"

        if all(got[r] == [strict(s, *r) for s in range(1, TOP + 1)] for r in _ROWS):
            note = _note(w["boundary"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, respond, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["respond"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])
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

class Table:
    """A register of the lesson's, written in the check's messages by its name, such as C.REGISTER; the learner's
    function gets its own copy."""

    def __init__(self, df: pd.DataFrame, name: str):
        self.df, self.name = df, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.df.copy()


_REGISTER = Table(REGISTER, "C.REGISTER")
_SHOP = Table(SHOP, "C.SHOP")
_FIRST = Table(REGISTER.head(4), "C.REGISTER.head(4)")


# exercise 1: scores, likelihood times impact for each row, for the two columns given
def _sc(fill: str) -> str:
    return f"def scores(register, likelihood, impact):\n    return {fill}\n"


_SC_START = _sc("...")
_SC = _sc("register[likelihood] * register[impact]")
_SC_RETURN = "    return register[likelihood] * register[impact]\n"
_SC_FIXED = _sc('register["likelihood"] * register["impact"]')
_SC_PLUS = _sc("register[likelihood] + register[impact]")
_SC_COLUMNS = _sc("register[[likelihood, impact]]")
_SC_NAMES = _sc("likelihood * impact")
_SC_INSIDE = _sc("register[likelihood * impact]")


# exercise 2: above, the risks whose score after the measures is above the appetite
def _ab(fill: str) -> str:
    return f"def above(register, appetite):\n    return {fill}\n"


_AB_START = _ab("...")
_AB = _ab('register[register["likelihood_after"] * register["impact_after"] > appetite]["risk"]')
_AB_RETURN = '    return register[register["likelihood_after"] * register["impact_after"] > appetite]["risk"]\n'
_AB_FIXED = _ab('register[register["likelihood_after"] * register["impact_after"] > 6]["risk"]')
_AB_AT = _ab('register[register["likelihood_after"] * register["impact_after"] >= appetite]["risk"]')
_AB_BEFORE = _ab('register[register["likelihood"] * register["impact"] > appetite]["risk"]')
_AB_BELOW = _ab('register[register["likelihood_after"] * register["impact_after"] <= appetite]["risk"]')
_AB_ROWS = _ab('register[register["likelihood_after"] * register["impact_after"] > appetite]')
_AB_MASK = _ab('register["likelihood_after"] * register["impact_after"] > appetite')
_AB_QUOTED = _ab('register[register["likelihood_after"] * register["impact_after"] > "appetite"]["risk"]')


# exercise 3: respond, what to do with a risk of a given score
def _rs(fill: str) -> str:
    return (f"def respond(score, appetite, limit):\n    if {fill}:\n        return \"stop\"\n"
            f"    if score > appetite:\n        return \"treat\"\n    return \"accept\"\n")


_RS_START = _rs("...")
_RS = _rs("score >= limit")
_RS_IF = "    if score >= limit:\n"
_RS_STRICT = _rs("score > limit")
_RS_FIXED = _rs("score >= 15")
_RS_APPETITE = _rs("score > appetite")
_RS_INVERTED = _rs("score <= limit")
_RS_QUOTED = _rs('score >= "limit"')

# The visible case of scores asks for the scores before the measures, so that the fixed columns "likelihood" and
# "impact" give the same; the hidden cases ask for the scores after them, and for C.SHOP. The visible cases of above
# use an appetite of 6, so that a fixed 6 gives the same; the hidden cases use 4, 8, 9 and 3. The visible cases of
# respond use a limit of 15 and scores far from it, so that `score > limit` and a fixed 15 give the same; the hidden
# cases have a score of exactly 15, and other limits.


def _texts_times(e: BaseException) -> bool:
    """A TypeError from multiplying two pieces of text, such as the names of the columns themselves."""
    return isinstance(e, TypeError) and "can't multiply sequence" in str(e)


def _missing_column(e: BaseException) -> bool:
    return isinstance(e, KeyError)


def _text_compare(e: BaseException) -> bool:
    """A TypeError from comparing numbers with a piece of text, such as "appetite" or "limit" in quotes."""
    return isinstance(e, TypeError) and ("not supported between" in str(e) or "Invalid comparison" in str(e))


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

_KEY = Mistake("key", error=_missing_column,
               en="With `{call}`, your function stops with a `KeyError`: that column is not in the table. The columns "
                  "are `\"risk\"`, `\"likelihood\"`, `\"impact\"`, `\"likelihood_after\"` and `\"impact_after\"`. "
                  "Which one do you need?",
               nl="Met `{call}` stopt je functie met een `KeyError`: deze kolom staat niet in de tabel. De kolommen zijn "
                  "`\"risk\"`, `\"likelihood\"`, `\"impact\"`, `\"likelihood_after\"` en `\"impact_after\"`. Welke "
                  "kolom heb je nodig?")


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "scores": FunctionBox(
        name="scores",
        function="scores",
        start=_SC_START,
        solution=_SC,
        visible=[(_REGISTER, "likelihood", "impact")],
        hidden=[(_REGISTER, "likelihood_after", "impact_after"), (_SHOP, "likelihood", "impact"),
                (_SHOP, "likelihood_after", "impact_after"), (_FIRST, "likelihood", "impact_after")],
        compare=check.same_value,
        show=_shown,
        first=[_DOTS],
        picture=scores_picture,
        mistakes=[
            Mistake("texts", error=_texts_times,
                    en="With `{call}`, your function stops with a `TypeError`: it multiplies the names of the "
                       "columns, two pieces of text, and Python cannot do that. How do you first take the two columns "
                       "out of `register`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: je functie vermenigvuldigt de namen van de "
                       "kolommen, twee stukken tekst, en zoiets kan Python niet. Hoe haal je eerst de twee kolommen "
                       "uit `register`?"),
            _KEY,
            Mistake("plus", wrong=_SC_PLUS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds the likelihood and "
                       "the impact. A risk combines the two by multiplying: what do 4 and 5 give then?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de kans en de impact op. "
                       "Een risico combineert de twee door te vermenigvuldigen: wat geven 4 en 5 dan?"),
            Mistake("columns", wrong=_SC_COLUMNS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the two columns as a "
                       "table, and the check asks for one number per row. What do you do with the two columns?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de twee kolommen als een "
                       "tabel, en de check vraagt om één getal per rij. Wat doe je met de twee kolommen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the column of `register` named in `likelihood`, times the column "
                            "named in `impact`.",
                      "nl": "Vervang de `...` door de kolom van `register` met de naam in `likelihood`, maal de kolom "
                            "met de naam in `impact`."},
            "arguments": _args_text("register, likelihood, impact", {"en": "a table and the names of two columns",
                                                                     "nl": "een tabel en de namen van twee kolommen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function take the columns "
                            "named in `likelihood` and `impact` from `register`, and multiply them?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Haalt je functie de kolommen met de "
                            "namen in `likelihood` en `impact` uit `register`, en vermenigvuldigt je functie deze twee "
                            "kolommen?"},
            "almost": {"en": "Right for the case the check shows first, the scores before the measures. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. Does your function use the names in "
                             "`likelihood` and `impact`, and not fixed columns?",
                       "nl": "Goed voor het geval dat de check als eerste laat zien, de scores voor de maatregelen. "
                             "Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gebruikt je functie de namen in "
                             "`likelihood` en `impact`, en geen vaste kolommen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which risks stay above the appetite after the "
                              "measures?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke risico's blijven na de maatregelen "
                              "boven de risicobereidheid?"},
        },
    ),
    "above": FunctionBox(
        name="above",
        function="above",
        start=_AB_START,
        solution=_AB,
        visible=[(_REGISTER, 6), (_SHOP, 6)],
        hidden=[(_REGISTER, 4), (_REGISTER, 8), (_REGISTER, 9), (_SHOP, 3)],
        compare=_same_names,
        show=_shown,
        first=[_DOTS],
        picture=above_picture,
        mistakes=[
            Mistake("quoted", error=_text_compare,
                    en="With `{call}`, your function stops with a `TypeError`: with quotes, `\"appetite\"` is a piece "
                       "of text, and Python cannot compare scores with text. How do you use the number in "
                       "`appetite`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: met aanhalingstekens is `\"appetite\"` een "
                       "stuk tekst, en Python kan scores niet met tekst vergelijken. Hoe gebruik je het getal in "
                       "`appetite`?"),
            _KEY,
            Mistake("at", wrong=_AB_AT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function also gives the risks with a "
                       "score equal to the appetite. A score of exactly the appetite is within it: which comparison "
                       "leaves those out?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft ook de risico's met een "
                       "score gelijk aan de risicobereidheid. Een score van precies de risicobereidheid valt erbinnen: "
                       "welke vergelijking laat deze risico's weg?"),
            Mistake("before", wrong=_AB_BEFORE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function uses the scores before the "
                       "measures. Which columns hold the likelihood and the impact after them?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie gebruikt de scores voor de "
                       "maatregelen. In welke kolommen staan de kans en de impact na de maatregelen?"),
            Mistake("below", wrong=_AB_BELOW,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the risks within the "
                       "appetite, and the check asks for the ones above it. Which way does your comparison point?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de risico's binnen de "
                       "risicobereidheid, en de check vraagt om de risico's erboven. Welke kant wijst je vergelijking "
                       "op?"),
            Mistake("rows", wrong=_AB_ROWS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the whole rows, and "
                       "the check asks for the names of the risks. Which column holds them?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de hele rijen, en de check "
                       "vraagt om de namen van de risico's. In welke kolom staan de namen?"),
            Mistake("mask", wrong=_AB_MASK,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `True` or `False` for "
                       "each row, the mask itself. How do you use a mask to keep the rows of `register`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft `True` of `False` per rij, "
                       "het masker zelf. Hoe gebruik je een masker om rijen van `register` over te houden?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the column `\"risk\"` of the rows of `register` whose score after "
                            "the measures is above `appetite`.",
                      "nl": "Vervang de `...` door de kolom `\"risk\"` van de rijen van `register` met een score boven "
                            "`appetite` na de maatregelen."},
            "arguments": _args_text("register, appetite", {"en": "a table and a number",
                                                          "nl": "een tabel en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function multiply "
                            "`\"likelihood_after\"` by `\"impact_after\"`, keep the rows above `appetite`, and give "
                            "their `\"risk\"`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vermenigvuldigt je functie "
                            "`\"likelihood_after\"` met `\"impact_after\"`, houdt je functie de rijen boven "
                            "`appetite` over, en geeft je functie de `\"risk\"` van deze rijen?"},
            "almost": {"en": "Right for the cases the check shows first, with an appetite of 6. But `{call}` gives "
                             "`{got}`, and it should give `{want}`. Does your function use `appetite`, and not a fixed "
                             "number?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met een risicobereidheid van 6. "
                             "Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gebruikt je functie `appetite`, "
                             "en geen vast getal?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which cells do the two risks above the "
                              "appetite sit?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welke vakken zitten de twee risico's "
                              "boven de risicobereidheid?"},
        },
    ),
    "respond": FunctionBox(
        name="respond",
        function="respond",
        start=_RS_START,
        solution=_RS,
        visible=[(20, 6, 15), (9, 6, 15)],
        hidden=[(15, 6, 15), (6, 6, 15), (3, 6, 15), (16, 4, 16), (12, 12, 20), (19, 10, 20), (25, 6, 25)],
        show=_shown,
        first=[_DOTS],
        picture=respond_picture,
        mistakes=[
            Mistake("quoted", error=_text_compare,
                    en="With `{call}`, your function stops with a `TypeError`: with quotes, `\"limit\"` is a piece of "
                       "text, and Python cannot compare a score with text. How do you use the number in `limit`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: met aanhalingstekens is `\"limit\"` een "
                       "stuk tekst, en Python kan een score niet met tekst vergelijken. Hoe gebruik je het getal in "
                       "`limit`?"),
            Mistake("appetite", wrong=_RS_APPETITE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function stops every risk above the "
                       "appetite. Above the appetite, a risk gets treated; which number decides the stop?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stopt elk risico boven de "
                       "risicobereidheid. Boven de risicobereidheid wordt een risico behandeld; welk getal beslist "
                       "over de stop?"),
            Mistake("inverted", wrong=_RS_INVERTED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function stops the scores up to the "
                       "limit, and goes on with the ones above it. Which way should the comparison point?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stopt de scores tot de grens, en "
                       "gaat door met de scores erboven. Welke kant moet de vergelijking op wijzen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `score` is at `limit` or above "
                            "it.",
                      "nl": "Vervang de `...` door een voorwaarde met de uitkomst `True` als `score` op `limit` ligt "
                            "of erboven."},
            "arguments": _args_text("score, appetite, limit", {"en": "three numbers", "nl": "drie getallen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function say `\"stop\"` "
                            "when `score` is at `limit` or above it?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Zegt je functie `\"stop\"` als "
                            "`score` op `limit` ligt of erboven?"},
            "almost": {"en": "Right for the cases the check shows first, with scores far from the limit. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. Does your function stop at `limit` itself, "
                             "and use `limit`, not a fixed number?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met scores ver van de grens. "
                             "Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Stopt je functie al bij `limit` "
                             "zelf, en gebruikt je functie `limit`, geen vast getal?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many risks of PickCV call for a stop "
                              "before the measures, and how many after them?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel risico's van PickCV vragen om een "
                              "stop voor de maatregelen, en hoeveel erna?"},
        },
    ),
}

REQUIRED = ["scores", "above", "respond", "function"]

CASES = [
    ("scores", _SC_START, "empty", None),
    ("scores", "", "empty", None),
    ("scores", _SC, "correct", None),
    ("scores", _sc("register[impact] * register[likelihood]"), "correct", None),
    ("scores", _sc("register[likelihood].mul(register[impact])"), "correct", None),
    ("scores", _sc("list(register[likelihood] * register[impact])"), "correct", None),
    ("scores", _SC_FIXED, "almost", None),
    ("scores", _sc("register.likelihood * register.impact"), "almost", None),
    ("scores", _SC_PLUS, "wrong", "plus"),
    ("scores", _SC_COLUMNS, "wrong", "columns"),
    ("scores", _sc("register[likelihood]"), "wrong", None),
    ("scores", _SC_NAMES, "error", "texts"),
    ("scores", _SC_INSIDE, "error", "texts"),
    ("scores", _sc('register["chance"] * register[impact]'), "error", "key"),
    ("scores", _sc("register[likelihood] * register[impact"), "error", None),
    ("scores", _SC.replace("def scores(register, likelihood, impact):", "def scores(register):"), "error",
     "arguments"),
    ("scores", _SC.replace(_SC_RETURN, "    if len(register) == -1:\n    " + _SC_RETURN), "wrong", "unreached"),
    ("scores", _SC.replace("return ", "answer = "), "wrong", "no-return"),
    ("scores", _SC.replace(_SC_RETURN, "    print(register[likelihood] * register[impact])\n"), "wrong", "prints"),
    ("scores", _SC + "    more = ...\n", "wrong", "dots-left"),
    ("scores", "x = 1\n", "wrong", "no-function"),
    ("above", _AB_START, "empty", None),
    ("above", "", "empty", None),
    ("above", _AB, "correct", None),
    ("above", _ab('list(register[register["likelihood_after"] * register["impact_after"] > appetite]["risk"])'),
     "correct", None),
    ("above", _ab('register["risk"][register["likelihood_after"] * register["impact_after"] > appetite]'),
     "correct", None),
    ("above", _ab('sorted(register[register["impact_after"] * register["likelihood_after"] > appetite]["risk"])'),
     "correct", None),
    ("above", _AB_FIXED, "almost", None),
    ("above", _AB_AT, "wrong", "at"),
    ("above", _AB_BEFORE, "wrong", "before"),
    ("above", _AB_BELOW, "wrong", "below"),
    ("above", _AB_ROWS, "wrong", "rows"),
    ("above", _AB_MASK, "wrong", "mask"),
    ("above", _ab('register[register["likelihood_after"] > appetite]["risk"]'), "wrong", None),
    ("above", _AB_QUOTED, "error", "quoted"),
    ("above", _ab('register[register["likelihood_after"] * register["impact_after"] > appetite]["risks"]'),
     "error", "key"),
    ("above", _ab('register[register["likelihood_after"] * register["impact_after"] > appetite]["risk"'),
     "error", None),
    ("above", _AB.replace("def above(register, appetite):", "def above(register):"), "error", "arguments"),
    ("above", _AB.replace(_AB_RETURN, "    if len(register) == -1:\n    " + _AB_RETURN), "wrong", "unreached"),
    ("above", _AB.replace("return ", "answer = "), "wrong", "no-return"),
    ("above", _AB.replace(_AB_RETURN, '    print(register[register["likelihood_after"] * register["impact_after"] > '
                                      'appetite]["risk"])\n'), "wrong", "prints"),
    ("above", _AB + "    more = ...\n", "wrong", "dots-left"),
    ("above", "x = 1\n", "wrong", "no-function"),
    ("respond", _RS_START, "empty", None),
    ("respond", "", "empty", None),
    ("respond", _RS, "correct", None),
    ("respond", _rs("limit <= score"), "correct", None),
    ("respond", _rs("not score < limit"), "correct", None),
    ("respond", _RS_STRICT, "almost", None),
    ("respond", _RS_FIXED, "almost", None),
    ("respond", _RS_APPETITE, "wrong", "appetite"),
    ("respond", _RS_INVERTED, "wrong", "inverted"),
    ("respond", _rs("score == limit"), "wrong", None),
    ("respond", _RS_QUOTED, "error", "quoted"),
    ("respond", _rs("score >= limit +"), "error", None),
    ("respond", _RS.replace("def respond(score, appetite, limit):", "def respond(score, limit):"), "error",
     "arguments"),
    ("respond", _RS.replace('    return "accept"\n', '    answer = "accept"\n'), "wrong", "unreached"),
    ("respond", _RS.replace("return ", "answer = "), "wrong", "no-return"),
    ("respond", _RS.replace('return "stop"', 'print("stop")').replace('return "treat"', 'print("treat")').replace(
        'return "accept"', 'print("accept")'), "wrong", "prints"),
    ("respond", _RS + "    more = ...\n", "wrong", "dots-left"),
    ("respond", "x = 1\n", "wrong", "no-function"),
]
