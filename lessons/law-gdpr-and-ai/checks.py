"""Checks of the lesson law-gdpr-and-ai: anonymous says whether a language model counts as anonymous in the sense of
the EDPB's Opinion 28/2024; three_steps gives the step of the test for a legitimate interest at which a plan to
process personal data fails, or "passes"; standing adds up the GDPR fines of one company that no court has overturned
in the course's sources.

Sources, read on 2 December 2026. This lesson is not legal advice, and the views and decisions change.
- European Data Protection Board, Opinion 28/2024 on certain data protection aspects related to the processing of
  personal data in the context of AI models, "Adopted on 17 December 2024", asked for by the Irish supervisory
  authority under Article 64(2) GDPR; news item of 18 December 2024. Executive summary: "For an AI model to be
  considered anonymous, both (1) the likelihood of direct (including probabilistic) extraction of personal data" and
  "(2) the likelihood of obtaining, intentionally or not, such personal data from queries, should be insignificant",
  "taking into account 'all the means reasonably likely to be used' by the controller or another person"; "claims of
  an AI model's anonymity should be assessed by competent SAs on a case-by-case basis". The three steps of a
  legitimate interest: "(1) identifying the legitimate interest pursued by the controller or a third party", "(2)
  analysing the necessity of the processing for the purposes of the legitimate interest(s) pursued" and "(3)
  assessing that the legitimate interest(s) is (are) not overridden by the interests" or fundamental rights and
  freedoms of the data subjects. Examples: "developing the service of a conversational agent to assist users" and
  "improving threat detection in an information system". For the balance: the reasonable expectations of the data
  subjects, among them "whether or not the personal data was publicly available", and "the controller may consider
  introducing mitigating measures to limit the impact of the processing on these data subjects". Paragraph 15: "This
  Opinion does not aim to be exhaustive".
- The Hamburg Commissioner for Data Protection and Freedom of Information, "Discussion Paper: Large Language Models
  and Personal Data", file dated 15 July 2024 (240715): "The mere storage of an LLM does not constitute processing
  within the meaning of article 4 (2) GDPR." "This is because no personal data is stored in LLMs." "data subject
  rights as defined in the GDPR cannot relate to the model itself", but "claims for access, erasure or rectification
  can certainly relate to the input and output of an AI system". "The training of LLMs using personal data must
  comply with data protection regulations." "This paper aims to stimulate further debate."
- noyb, 29 April 2024: a complaint with the Austrian data protection authority (DSB) against OpenAI, over a wrong date
  of birth of a public figure; "ChatGPT repeatedly provided incorrect information instead of telling users that it
  doesn't have the necessary data." It invokes the accuracy principle of Article 5(1)(d), the right to rectification
  of Article 16 and the right of access of Article 15; OpenAI said that "factual accuracy in large language models
  remains an area of active research", and refused to correct the date, saying that this was not possible.
- Fines, from the national news of the EDPB: the Italian supervisory authority (Garante), Clearview AI, final decision
  of 10 February 2022, news of 10 March 2022: "The Italian SA imposed a fine amounting to EUR 20 million.", with a ban
  on scraping images of people in Italy and an order to erase the data, for processing without a legal basis. The Dutch
  supervisory authority (Autoriteit Persoonsgegevens), Clearview AI, final decision of 16 May 2024, news of
  3 September 2024: "a total amount of € 30 500 000.", with four orders subject to a penalty. The Garante, Luka Inc.,
  the company behind the chatbot Replika, final decision of 10 April 2025, news of 21 May 2025: "an administrative fine
  of 5 million € for infringing Articles 5.1 (a) and 6", among other things without a legal basis and without age
  verification, with a separate proceeding on "the legal bases for processing applicable throughout the entire
  lifecycle of the generative AI system".
- The Garante and OpenAI, as read for the lesson law-regulation-theory: a temporary limitation on 31 March 2023, with a
  possible fine "of up to EUR 20 million or 4% of the total worldwide annual turnover"; access reinstated on
  28 April 2023; a fine of EUR 15 million on 20 December 2024; judgment No. 4153/2026 of the Court of Rome, "published
  on 18 March 2026, upheld the appeal lodged against the Authority's decision".
The course read no court ruling on the other three fines, which does not mean that none exists. The language models
and the plans are made up by the course, and so are their keys, the course's simplification: a model has "personal"
(trained on personal data), "extractable" (personal data can be extracted from it with means reasonably likely to be
used) and "leaks" (its answers can give personal data); a plan has "interest", "necessary", "expected" (the people can
reasonably expect the use) and "measures" (the controller takes mitigating measures, such as an opt-out). The course
lets the balance fail only when the use is not expected and no measures are taken; the EDPB weighs more factors. A
fine has "authority", "company", "year", "amount" in millions of euros and "overturned".
Everything that comes from the learner's code and goes into a picture is shown as fixed labels or numbers, or passed
through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-gdpr-and-ai"
LANGS = ("en", "nl")


def _model(name: str, personal: bool, extractable: bool, leaks: bool) -> dict:
    return {"name": name, "personal": personal, "extractable": extractable, "leaks": leaks}


# eight language models, made up by the course
MODELS = [
    _model("weather report model", False, False, False),
    _model("forum chatbot", True, True, True),
    _model("filtered translator", True, False, False),
    _model("letter writer", True, True, False),
    _model("help desk bot", True, False, True),
    _model("code helper", True, False, False),
    _model("news summarizer", True, True, True),
    _model("recipe model", False, False, False),
]


def _plan(name: str, interest: bool, necessary: bool, expected: bool, measures: bool) -> dict:
    return {"name": name, "interest": interest, "necessary": necessary, "expected": expected, "measures": measures}


# eight plans to train or use an AI model on personal data with a legitimate interest, made up by the course
PLANS = [
    _plan("chat assistant for users", True, True, True, False),
    _plan("threat detection", True, True, True, True),
    _plan("ad profiles from scraped posts", True, False, False, False),
    _plan("model on leaked data", False, True, False, False),
    _plan("chatbot on public posts", True, True, False, True),
    _plan("chatbot on private messages", True, True, False, False),
    _plan("model on school essays", True, True, False, False),
    _plan("spam filter", True, True, True, False),
]
OUTCOMES = ["passes", "interest", "necessity", "balance"]


def _fine(authority: str, company: str, year: int, amount: float, overturned: bool) -> dict:
    return {"authority": authority, "company": company, "year": year, "amount": amount, "overturned": overturned}


# four GDPR fines of AI companies, as the EDPB and the Garante reported them; the amounts in millions of euros
FINES = [
    _fine("Garante", "Clearview AI", 2022, 20, False),
    _fine("AP", "Clearview AI", 2024, 30.5, False),
    _fine("Garante", "OpenAI", 2024, 15, True),
    _fine("Garante", "Luka", 2025, 5, False),
]
COMPANIES = ["Clearview AI", "OpenAI", "Luka"]

# three fines of two labs, made up by the course, for the check's other cases
MORE_FINES = [
    _fine("authority A", "Lab A", 2025, 2, False),
    _fine("authority B", "Lab A", 2026, 3, True),
    _fine("authority A", "Lab B", 2026, 1.5, False),
]


def anonymous(model):
    if not model["personal"]:
        return True
    return not model["extractable"] and not model["leaks"]


def three_steps(plan):
    if not plan["interest"]:
        return "interest"
    if not plan["necessary"]:
        return "necessity"
    if not plan["expected"] and not plan["measures"]:
        return "balance"
    return "passes"


def standing(fines, company):
    total = 0
    for fine in fines:
        if fine["company"] == company and not fine["overturned"]:
            total = total + fine["amount"]
    return total


def numbers() -> dict:
    """The numbers the lesson's text names, worked out from the data."""
    outcomes = [three_steps(p) for p in PLANS]
    return {
        "anonymous": sum(anonymous(m) for m in MODELS),
        "anonymous_names": [m["name"] for m in MODELS if anonymous(m)],
        "outcomes": {o: outcomes.count(o) for o in OUTCOMES},
        "standing": {c: standing(FINES, c) for c in COMPANIES},
        "all_standing": sum(standing(FINES, c) for c in COMPANIES),
        "all_fines": sum(f["amount"] for f in FINES),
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
        "title": "The GDPR and AI models",
        "caption": "two views, a test, and what regulators did",
        "bands": [("Hamburg regulator · July 2024", [
                      "storing a language model is not processing:",
                      "no personal data is stored in it",
                      "rights apply to its input and output"]),
                  ("EDPB · Opinion 28/2024", [
                      "anonymous only when personal data comes out",
                      "of the model and of its answers with an",
                      "insignificant likelihood; case by case"]),
                  ("Legitimate interest · three steps", [
                      "1 a legitimate interest",
                      "2 the processing is necessary for it",
                      "3 the rights of the people do not outweigh it"]),
                  ("Regulators acted", [
                      "Italy: ChatGPT stopped in 2023, fine overturned",
                      "Clearview AI: fined in Italy and the Netherlands",
                      "Replika: 5 million euros; a complaint by noyb"])],
        "alt": "The GDPR and AI models. The Hamburg regulator, July 2024: storing a language model is not processing, "
               "since no personal data is stored in it; rights apply to its input and output. The EDPB, Opinion "
               "28/2024: a model is anonymous only when personal data comes out of the model and of its answers with "
               "an insignificant likelihood, judged case by case. A legitimate interest takes three steps: a "
               "legitimate interest, processing that is necessary for it, and rights of the people that do not "
               "outweigh it. Regulators acted: Italy stopped ChatGPT in 2023, and its fine was overturned; Clearview "
               "AI was fined in Italy and the Netherlands; Replika got a fine of 5 million euros; noyb filed a "
               "complaint.",
    },
    "nl": {
        "title": "De AVG en AI-modellen",
        "caption": "twee standpunten, een toets, en wat toezichthouders deden",
        "bands": [("Toezichthouder Hamburg · juli 2024", [
                      "een language model opslaan is geen verwerking:",
                      "er staan geen persoonsgegevens in",
                      "rechten gelden voor de invoer en uitvoer"]),
                  ("EDPB · advies 28/2024", [
                      "alleen anoniem als persoonsgegevens met een",
                      "verwaarloosbare kans uit het model en uit de",
                      "antwoorden komen; per geval beoordeeld"]),
                  ("Gerechtvaardigd belang · drie stappen", [
                      "1 een gerechtvaardigd belang",
                      "2 de verwerking is nodig voor dat belang",
                      "3 de rechten van de mensen wegen niet zwaarder"]),
                  ("Toezichthouders traden op", [
                      "Italië: ChatGPT in 2023 stilgelegd, boete vernietigd",
                      "Clearview AI: boetes in Italië en Nederland",
                      "Replika: 5 miljoen euro; een klacht van noyb"])],
        "alt": "De AVG en AI-modellen. De toezichthouder van Hamburg, juli 2024: een language model opslaan is geen "
               "verwerking, want er staan geen persoonsgegevens in; rechten gelden voor de invoer en uitvoer. De EDPB, "
               "advies 28/2024: een model is alleen anoniem als persoonsgegevens met een verwaarloosbare kans uit het "
               "model en uit de antwoorden komen, per geval beoordeeld. Een gerechtvaardigd belang vraagt drie "
               "stappen: een gerechtvaardigd belang, een verwerking die nodig is voor dat belang, en rechten van de "
               "mensen die niet zwaarder wegen. Toezichthouders traden op: Italië legde ChatGPT in 2023 stil, en de "
               "boete werd vernietigd; Clearview AI kreeg boetes in Italië en Nederland; Replika kreeg een boete van "
               "5 miljoen euro; noyb diende een klacht in.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """The GDPR and AI models: Hamburg, the EDPB, the three steps, and what regulators did. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top = _BTOP
    for k, (head, lines) in enumerate(w["bands"]):
        h = _band_height(lines)
        parts += [_rect(8, top, 314, h, "var(--ea-inset)" if k == 3 else "var(--ea-page)", ink if k == 3 else ink3,
                        rx=4),
                  _t(16, top + 15, head, 10, 700, ink)]
        for j, line in enumerate(lines):
            parts.append(_t(16, top + 28 + 11 * j, line, 9, 500, ink2))
        top += h + _BGAP
    return _svg(top, w["alt"], parts)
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
        "anonymous": {
            "title": "Your anonymous() on eight language models",
            "intro": "For each model of `C.MODELS`: whether personal data was in its training, can be extracted from "
                     "it, or comes out in its answers, and whether it counts as anonymous by your `anonymous`, as the "
                     "EDPB reads the GDPR. The Hamburg regulator would call none of the eight a store of personal data.",
            "none": "Your `anonymous` does not give `True` or `False` for each model yet, so there is nothing to "
                    "draw.",
            "right": "Right: four of the eight count as anonymous, the two trained without personal data and the two "
                     "from which personal data comes neither out of the model nor out of its answers. Why does the "
                     "help desk bot, with nothing to extract, still not count as anonymous?",
            "extract_only": "Your `anonymous` looks only at extraction from the model, so the help desk bot, whose "
                            "answers give personal data, counts as anonymous. What does the second condition of the "
                            "EDPB ask?",
            "leaks_only": "Your `anonymous` looks only at the answers, so the letter writer, from which personal data "
                          "can be extracted, counts as anonymous. What does the first condition of the EDPB ask?",
            "either": "With `or`, one of the two conditions is enough for your `anonymous`. How many must hold for "
                      "the EDPB?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. Which two things must both be insignificant?",
            "elsewhere": "Right for the eight models, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "three_steps": {
            "title": "Your three_steps() on eight plans",
            "intro": "For each plan of `C.PLANS`, what is missing, and where the plan fails by your `three_steps`: "
                     "at step 1, the interest, step 2, the necessity, or step 3, the balance.",
            "none": "Your `three_steps` does not give a piece of text for each plan yet, so there is nothing to draw.",
            "right": "Right: four plans pass, one fails at the interest, one at the necessity, and two at the "
                     "balance. The chatbot on public posts passes because of its measures, such as an opt-out. Would "
                     "you expect your posts on a forum to train a chatbot?",
            "expected_only": "Your `three_steps` lets the balance fail whenever the use is not expected, so the "
                             "chatbot on public posts fails, even with its measures. What can measures change in the "
                             "balance?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. When does the course let the balance fail?",
            "elsewhere": "Right for the eight plans, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "standing": {
            "title": "Your standing() for three companies",
            "intro": "For each company of `C.FINES`: its fines, and the total of your `standing`, in millions of "
                     "euros.",
            "none": "Your `standing` does not give a number for each company yet, so there is nothing to draw.",
            "right": "Right: 50.5 million euros of Clearview AI's fines stand in the course's sources, nothing of "
                     "OpenAI's, since a court overturned its fine, and 5 million of Luka's. Does a high fine help "
                     "people when a company outside the EU does not pay it?",
            "no_overturned": "Your `standing` also counts the fine that a court overturned, so OpenAI gets 15 million "
                             "euros. Which key says whether a court overturned a fine?",
            "off": "Some of your totals differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. Which fines count, and what do you add?",
            "elsewhere": "Right for the three companies, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"anonymous": "your anonymous()", "three_steps": "your three_steps()", "standing": "your standing()"},
        "anon": {True: "anonymous", False: "not anonymous"},
        "no_personal": "trained without personal data",
        "flags_model": {"personal": "personal data in training", "extractable": "extractable",
                        "leaks": "in answers"},
        "count_anonymous": "{n} of 8 anonymous",
        "missing": {"interest": "no interest", "necessary": "not necessary", "expected": "not expected",
                    "measures": "no measures"},
        "all_there": "all four in place",
        "outcomes": {"passes": "passes", "interest": "1 interest", "necessity": "2 necessity", "balance": "3 balance"},
        "count_steps": "{p} pass · fail at step 1: {a}, 2: {b}, 3: {c}",
        "millions": "in millions of euros",
        "overturned": ", overturned",
        "count_standing": "not overturned, in all: {v} million euros",
        "alt_anonymous": "Whether each model is anonymous by your anonymous: {rows}.",
        "alt_three_steps": "Where each plan fails by your three_steps: {rows}.",
        "alt_standing": "The totals of your standing, in millions of euros: {rows}.",
    },
    "nl": {
        "anonymous": {
            "title": "Jouw anonymous() bij acht language models",
            "intro": "Voor elk model uit `C.MODELS`: of er persoonsgegevens in de training zaten, of er "
                     "persoonsgegevens uit te halen zijn of in de antwoorden staan, en of het model volgens je "
                     "`anonymous` anoniem is, zoals de EDPB de AVG leest. De toezichthouder van Hamburg zou geen van de "
                     "acht een opslag van persoonsgegevens noemen.",
            "none": "Je `anonymous` geeft nog niet bij elk model `True` of `False`, dus er is niets te tekenen.",
            "right": "Goed: vier van de acht zijn anoniem, de twee modellen die zonder persoonsgegevens getraind zijn en de "
                     "twee waaruit persoonsgegevens niet uit het model en niet uit de antwoorden komen. Waarom is de "
                     "helpdeskbot niet anoniem, terwijl er niets uit het model te halen valt?",
            "extract_only": "Je `anonymous` kijkt alleen naar wat uit het model te halen is: de helpdeskbot, met "
                            "antwoorden vol persoonsgegevens, telt dan als anoniem. Wat vraagt de tweede voorwaarde "
                            "van de EDPB?",
            "leaks_only": "Je `anonymous` kijkt alleen naar de antwoorden: de briefschrijver, waaruit persoonsgegevens "
                          "te halen zijn, telt dan als anoniem. Wat vraagt de eerste voorwaarde van de EDPB?",
            "either": "Met `or` is een van de twee voorwaarden genoeg voor je `anonymous`. Hoeveel moeten er "
                      "volgens de EDPB kloppen?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Welke twee kansen moeten allebei verwaarloosbaar zijn?",
            "elsewhere": "Goed voor de acht modellen, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "three_steps": {
            "title": "Jouw three_steps() bij acht plannen",
            "intro": "Voor elk plan uit `C.PLANS`: wat er ontbreekt, en waar het plan volgens je `three_steps` "
                     "strandt: bij stap 1, het belang, stap 2, de noodzaak, of stap 3, de afweging.",
            "none": "Je `three_steps` geeft nog niet bij elk plan een stuk tekst, dus er is niets te tekenen.",
            "right": "Goed: vier plannen slagen, één strandt bij het belang, één bij de noodzaak en twee bij de "
                     "afweging. De chatbot op openbare berichten slaagt dankzij de maatregelen, zoals een opt-out. "
                     "Verwacht jij dat je berichten op een forum een chatbot trainen?",
            "expected_only": "Je `three_steps` laat de afweging stranden zodra het gebruik niet te verwachten is: de "
                             "chatbot op openbare berichten strandt dan, ondanks de maatregelen. Wat kunnen "
                             "maatregelen aan de afweging veranderen?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Wanneer laat de course de afweging stranden?",
            "elsewhere": "Goed voor de acht plannen, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "standing": {
            "title": "Jouw standing() voor drie bedrijven",
            "intro": "Voor elk bedrijf uit `C.FINES`: de boetes, en het totaal van je `standing`, in miljoenen euro.",
            "none": "Je `standing` geeft nog niet bij elk bedrijf een getal, dus er is niets te tekenen.",
            "right": "Goed: van de boetes van Clearview AI staat volgens de bronnen van de course 50,5 miljoen euro "
                     "overeind, van OpenAI niets, omdat een rechter de boete vernietigde, en van Luka 5 miljoen. Helpt "
                     "een hoge boete mensen als een bedrijf buiten de EU de boete niet betaalt?",
            "no_overturned": "Je `standing` telt ook de vernietigde boete mee: OpenAI krijgt dan 15 miljoen euro. "
                             "Welke key zegt of een rechter een boete vernietigde?",
            "off": "Sommige totalen wijken af van de course: getekend in de kleur van een fout, met een gestreept vak "
                   "waar de course iets anders zegt. Welke boetes tellen mee, en wat tel je op?",
            "elsewhere": "Goed voor de drie bedrijven, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "yours": {"anonymous": "jouw anonymous()", "three_steps": "jouw three_steps()", "standing": "jouw standing()"},
        "anon": {True: "anoniem", False: "niet anoniem"},
        "no_personal": "getraind zonder persoonsgegevens",
        "flags_model": {"personal": "persoonsgegevens in de training", "extractable": "eruit te halen",
                        "leaks": "in antwoorden"},
        "count_anonymous": "{n} van de 8 anoniem",
        "missing": {"interest": "geen belang", "necessary": "niet nodig", "expected": "niet verwacht",
                    "measures": "geen maatregelen"},
        "all_there": "alle vier aanwezig",
        "outcomes": {"passes": "slaagt", "interest": "1 belang", "necessity": "2 noodzaak", "balance": "3 afweging"},
        "count_steps": "{p} slagen · stranden bij stap 1: {a}, 2: {b}, 3: {c}",
        "millions": "in miljoenen euro",
        "overturned": ", vernietigd",
        "count_standing": "niet vernietigd, samen: {v} miljoen euro",
        "alt_anonymous": "Of elk model anoniem is volgens je anonymous: {rows}.",
        "alt_three_steps": "Waar elk plan strandt volgens je three_steps: {rows}.",
        "alt_standing": "De totalen van je standing, in miljoenen euro: {rows}.",
    },
}

# the names of the models, the plans and the companies in the pictures, in each language
MODEL_NAMES = {
    "en": {m["name"]: m["name"] for m in MODELS},
    "nl": dict(zip([m["name"] for m in MODELS],
                   ["model voor weerberichten", "forumchatbot", "gefilterde vertaler", "briefschrijver",
                    "helpdeskbot", "codehulp", "nieuwssamenvatter", "receptenmodel"])),
}
PLAN_NAMES = {
    "en": {p["name"]: p["name"] for p in PLANS},
    "nl": dict(zip([p["name"] for p in PLANS],
                   ["chatassistent voor gebruikers", "dreigingsdetectie", "advertentieprofielen uit gescrapete posts",
                    "model op gelekte data", "chatbot op openbare berichten", "chatbot op privéberichten",
                    "model op schoolopstellen", "spamfilter"])),
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _number(v) -> bool:
    return type(v) in (int, float) and math.isfinite(v)


def _money(v, lang: str) -> str:
    """A number of millions as the lesson's language writes it: 30.5 in English, 30,5 in Dutch."""
    if not _number(v):
        return repr(v)[:8]
    text_ = f"{v:,.2f}".rstrip("0").rstrip(".") if abs(v) < 1e12 else f"{v:.1e}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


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


def _flags_model(model, words_: dict) -> str:
    """The second line of a model in the picture of anonymous: what is true of it."""
    if not model["personal"]:
        return words_["no_personal"]
    return " · ".join(words_["flags_model"][k] for k in ("personal", "extractable", "leaks") if model[k])


_RY0, _RROW, _RX, _RW = 24.0, 26.0, 244.0, 78.0   # the rows of anonymous and three_steps: first row, height, chip


def anonymous_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["anonymous"]
    fn = _fn(seen)
    args = [(copy.deepcopy(m),) for m in MODELS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(type(g) is bool for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [anonymous(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["anonymous"], 10.5, 700, loss if off else pred, "end")]
    for i, model in enumerate(MODELS):
        y = _RY0 + _RROW * i
        parts += [_t(8, y + 10, MODEL_NAMES[lang][model["name"]], 10, 600, ink),
                  _t(8, y + 21, _flags_model(model, words_), 9, 500, ink2)]
        parts += _row_mark(_RX, y + 1, _RW, 13, got[i] == want[i], words_["anon"][got[i]], 9)
    y = _RY0 + _RROW * len(MODELS) + 10
    parts.append(_t(320, y, words_["count_anonymous"].format(n=got.count(True)), 10, 700, loss if off else pred,
                    "end"))

    def extract_only(model):
        return not model["personal"] or not model["extractable"]

    def leaks_only(model):
        return not model["personal"] or not model["leaks"]

    def either(model):
        return not model["personal"] or not model["extractable"] or not model["leaks"]

    note = (_note(w["extract_only"], _LOSS_UI) if off and _like(got, args, extract_only) else
            _note(w["leaks_only"], _LOSS_UI) if off and _like(got, args, leaks_only) else
            _note(w["either"], _LOSS_UI) if off and _like(got, args, either) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, anonymous) else _note(w["right"]))
    alt = words_["alt_anonymous"].format(rows=", ".join(
        f"{MODEL_NAMES[lang][m['name']]}: {words_['anon'][g]}" for m, g in zip(MODELS, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


def _missing(plan, words_: dict) -> str:
    """The second line of a plan in the picture of three_steps: what it lacks."""
    gone = [words_["missing"][k] for k in ("interest", "necessary", "expected", "measures") if not plan[k]]
    return " · ".join(gone) if gone else words_["all_there"]


def _shown_outcome(value, words_: dict) -> str:
    """The learner's answer as a short word: the word of the lesson's language, or the start of what Python writes."""
    if isinstance(value, str) and value in words_["outcomes"]:
        return words_["outcomes"][value]
    return repr(value)[:12]


def three_steps_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["three_steps"]
    fn = _fn(seen)
    args = [(copy.deepcopy(p),) for p in PLANS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(isinstance(g, str) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [three_steps(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["three_steps"], 10.5, 700, loss if off else pred, "end")]
    for i, plan in enumerate(PLANS):
        y = _RY0 + _RROW * i
        parts += [_t(8, y + 10, PLAN_NAMES[lang][plan["name"]], 10, 600, ink),
                  _t(8, y + 21, _missing(plan, words_), 9, 500, ink2)]
        parts += _row_mark(_RX, y + 5, _RW, 14, got[i] == want[i], _shown_outcome(got[i], words_), 9)
    y = _RY0 + _RROW * len(PLANS) + 10
    parts.append(_t(320, y, words_["count_steps"].format(p=got.count("passes"), a=got.count("interest"),
                                                        b=got.count("necessity"), c=got.count("balance")),
                    10, 700, loss if off else pred, "end"))

    def expected_only(plan):
        if not plan["interest"]:
            return "interest"
        if not plan["necessary"]:
            return "necessity"
        return "balance" if not plan["expected"] else "passes"

    note = (_note(w["expected_only"], _LOSS_UI) if off and _like(got, args, expected_only) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, three_steps) else _note(w["right"]))
    alt = words_["alt_three_steps"].format(rows=", ".join(
        f"{PLAN_NAMES[lang][p['name']]}: {_shown_outcome(g, words_)}" for p, g in zip(PLANS, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_BX, _BMAX, _BTOP_Y = 170.0, 120.0, 40.0   # standing(): where the bars start, the longest bar, the first row
_BSCALE = _BMAX / 60.0   # 60 million euros is the longest bar


def _fine_line(fine, words_: dict, lang: str) -> str:
    return (f"{fine['authority']} {fine['year']}: {_money(fine['amount'], lang)}"
            + (words_["overturned"] if fine["overturned"] else ""))


def standing_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["standing"]
    fn = _fn(seen)
    args = [(copy.deepcopy(FINES), c) for c in COMPANIES]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(_number(g) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [standing(*a) for a in args]
    ok = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(ok)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["standing"], 10.5, 700, loss if off else pred, "end"),
             _t(8, 28, words_["millions"], 9, 500, ink2), _line(_BX, _BTOP_Y - 6, _BX, 0, ink3)]
    y = _BTOP_Y
    for company, g, right_ in zip(COMPANIES, got, ok):
        fines_ = [f for f in FINES if f["company"] == company]
        parts.append(_t(8, y + 10, company, 10, 600, ink))
        for j, fine in enumerate(fines_):
            parts.append(_t(8, y + 22 + 11 * j, _fine_line(fine, words_, lang), 9, 500, ink2))
        width = max(2.0, min(max(g, 0) * _BSCALE, _BMAX + 20))
        parts.append(_rect(_BX, y, width, 14, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                           pred if right_ else loss, rx=2))
        if not right_:
            parts.append(_rect(_BX - 2.5, y - 2.5, width + 5, 19, "none", ink, "2 1.5", rx=3))
        parts.append(_t(_BX + width + 6, y + 10.5, _money(g, lang), 9.5, 700, pred if right_ else loss))
        y += 22 + 11 * len(fines_) + 6
    parts[2] = _line(_BX, _BTOP_Y - 6, _BX, y - 6, ink3)
    y += 8
    parts.append(_t(320, y, words_["count_standing"].format(v=_money(sum(got), lang)), 10, 700,
                    loss if off else pred, "end"))

    def no_overturned(fines, company):
        return sum(f["amount"] for f in fines if f["company"] == company)

    note = (_note(w["no_overturned"], _LOSS_UI) if off and _like(got, args, no_overturned) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, standing) else _note(w["right"]))
    alt = words_["alt_standing"].format(rows=", ".join(f"{c}: {_money(g, lang)}" for c, g in zip(COMPANIES, got)))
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
    """A dictionary of the lesson's, written in the check's messages by its name, such as C.MODELS[1]."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


class Named(list):
    """A list of the lesson's, written in the check's messages by its name, such as C.FINES."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return [copy.deepcopy(x, memo) for x in self]


def _model_shown(i: int) -> Shown:
    return Shown(MODELS[i], f"C.MODELS[{i}]")


def _plan_shown(i: int) -> Shown:
    return Shown(PLANS[i], f"C.PLANS[{i}]")


_FINES = Named(FINES, "C.FINES")
_MORE_FINES = Named(MORE_FINES, "C.MORE_FINES")


# exercise 1: anonymous, the two conditions of the EDPB
def _an(fill: str) -> str:
    return f'def anonymous(model):\n    if not model["personal"]:\n        return True\n    return {fill}\n'


_AN_START = _an("...")
_AN = _an('not model["extractable"] and not model["leaks"]')
_AN_EXTRACT = _an('not model["extractable"]')
_AN_LEAKS = _an('not model["leaks"]')
_AN_EITHER = _an('not model["extractable"] or not model["leaks"]')
_AN_NO_NOT = _an('model["extractable"] and model["leaks"]')
_AN_FLIPPED = _an('model["extractable"] or model["leaks"]')
_AN_PERSONAL = _an('not model["personal"]')
_AN_BARE = _an('not model[extractable] and not model["leaks"]')
_AN_KEY = _an('not model["extract"] and not model["leaks"]')


# exercise 2: three_steps, the test of a legitimate interest
def _ts(fill: str) -> str:
    return ('def three_steps(plan):\n    if not plan["interest"]:\n        return "interest"\n'
            '    if not plan["necessary"]:\n        return "necessity"\n'
            f'    if {fill}:\n        return "balance"\n    return "passes"\n')


_TS_START = _ts("...")
_TS = _ts('not plan["expected"] and not plan["measures"]')
_TS_EXPECTED = _ts('not plan["expected"]')
_TS_OR = _ts('not plan["expected"] or not plan["measures"]')
_TS_NO_NOT = _ts('plan["expected"] and plan["measures"]')
_TS_MEASURES = _ts('not plan["measures"]')
_TS_BARE = _ts('not plan[expected] and not plan["measures"]')
_TS_KEY = _ts('not plan["expect"] and not plan["measures"]')


# exercise 3: standing, the fines of a company that still stand
def _st(fill: str, add: str = 'fine["amount"]') -> str:
    return ('def standing(fines, company):\n    total = 0\n    for fine in fines:\n'
            f'        if {fill}:\n            total = total + {add}\n    return total\n')


_ST_START = _st("...")
_ST = _st('fine["company"] == company and not fine["overturned"]')
_ST_COMPANY = _st('fine["company"] == company')
_ST_NO_COMPANY = _st('not fine["overturned"]')
_ST_FLIPPED = _st('fine["company"] == company and fine["overturned"]')
_ST_COUNT = _st('fine["company"] == company and not fine["overturned"]', "1")
_ST_TEXT = _st('fine["company"] == "company" and not fine["overturned"]')
_ST_BARE = _st('fine["company"] == company and not fine[overturned]')
_ST_KEY = _st('fine["name"] == company and not fine["overturned"]')

# In the visible cases of anonymous, personal data comes out of a model in both ways or in neither, so that a function
# that asks only one of the two conditions gives the same; the hidden cases have all eight models. In the visible cases
# of three_steps, no plan has measures without being expected, so that leaving out the measures gives the same; the
# hidden cases have all eight plans. In the visible cases of standing, no fine was overturned, so that leaving out
# `not fine["overturned"]` gives the same; the hidden cases have OpenAI and the fines of two labs.

_MODEL_KEYS = ["name", "personal", "extractable", "leaks"]
_PLAN_KEYS = ["name", "interest", "necessary", "expected", "measures"]
_FINE_KEYS = ["authority", "company", "year", "amount", "overturned"]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _bare(keys: list):
    """A NameError from a key without quotes, such as `model[leaks]`."""
    return lambda e: isinstance(e, NameError) and any(f"'{k}'" in str(e) for k in keys)


def _missing_key(e: BaseException) -> bool:
    return isinstance(e, KeyError)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _quotes(keys: list) -> Mistake:
    return Mistake("quotes", error=_bare(keys),
                   en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads a key as "
                      "a name, and that name does not exist. How do you write a key as a piece of text?",
                   nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python een key "
                      "als een naam, en deze naam bestaat niet. Hoe schrijf je een key als een stuk tekst?")


def _key(keys: dict, en: str, nl: str) -> Mistake:
    return Mistake("key", error=_missing_key,
                   en="With `{call}`, your function stops with a `KeyError`: that key is not in the dictionary. "
                      + keys["en"] + " " + en,
                   nl="Met `{call}` stopt je functie met een `KeyError`: deze key staat niet in de dictionary. "
                      + keys["nl"] + " " + nl)


_MODEL_KEYS_TEXT = {"en": "The keys of a model are `\"name\"`, `\"personal\"`, `\"extractable\"` and `\"leaks\"`.",
                    "nl": "De keys van een model zijn `\"name\"`, `\"personal\"`, `\"extractable\"` en `\"leaks\"`."}
_PLAN_KEYS_TEXT = {"en": "The keys of a plan are `\"name\"`, `\"interest\"`, `\"necessary\"`, `\"expected\"` and "
                         "`\"measures\"`.",
                   "nl": "De keys van een plan zijn `\"name\"`, `\"interest\"`, `\"necessary\"`, `\"expected\"` en "
                         "`\"measures\"`."}
_FINE_KEYS_TEXT = {"en": "The keys of a fine are `\"authority\"`, `\"company\"`, `\"year\"`, `\"amount\"` and "
                         "`\"overturned\"`.",
                   "nl": "De keys van een boete zijn `\"authority\"`, `\"company\"`, `\"year\"`, `\"amount\"` en "
                         "`\"overturned\"`."}

EXERCISES = {
    "anonymous": FunctionBox(
        name="anonymous",
        function="anonymous",
        start=_AN_START,
        solution=_AN,
        visible=[(_model_shown(1),), (_model_shown(2),), (_model_shown(0),)],
        hidden=[(_model_shown(i),) for i in range(len(MODELS))],
        first=[_DOTS],
        picture=anonymous_picture,
        mistakes=[
            _quotes(_MODEL_KEYS),
            _key(_MODEL_KEYS_TEXT, "Which two say whether personal data comes out?",
                 "Welke twee zeggen of er persoonsgegevens uitkomen?"),
            Mistake("no-not", wrong=_AN_NO_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `True` when personal "
                       "data can be extracted and the answers give it too, and then the model is surely not "
                       "anonymous. Which word turns `True` into `False`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft `True` als er "
                       "persoonsgegevens uit het model te halen zijn en de antwoorden persoonsgegevens geven, en dan "
                       "is het model zeker niet anoniem. Welk woord maakt van `True` een `False`?"),
            Mistake("flipped", wrong=_AN_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `True` as soon as "
                       "personal data comes out of the model or out of its answers, and that is exactly when it is "
                       "not anonymous. What should both conditions say for an anonymous model?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft `True` zodra er "
                       "persoonsgegevens uit het model of uit de antwoorden komen, en juist dan is het model niet "
                       "anoniem. Wat moeten beide voorwaarden bij een anoniem model zeggen?"),
            Mistake("personal", wrong=_AN_PERSONAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function looks at "
                       "`model[\"personal\"]` again, and the first `if` already gave `True` for a model without "
                       "personal data. Which two keys say whether personal data comes out?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie kijkt opnieuw naar "
                       "`model[\"personal\"]`, en de eerste `if` gaf al `True` bij een model zonder persoonsgegevens. "
                       "Welke twee keys zeggen of er persoonsgegevens uitkomen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the two conditions of the EDPB: personal data cannot be extracted "
                            "from the model, and its answers do not give personal data.",
                      "nl": "Vervang de `...` door de twee voorwaarden van de EDPB: er zijn geen persoonsgegevens uit "
                            "het model te halen, en de antwoorden geven geen persoonsgegevens."},
            "arguments": _args_text("model", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give `True` only "
                            "when `model[\"extractable\"]` and `model[\"leaks\"]` are both `False`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie alleen `True` als "
                            "`model[\"extractable\"]` en `model[\"leaks\"]` allebei `False` zijn?"},
            "almost": {"en": "Right for the cases the check shows first, in which personal data comes out of a model "
                             "in both ways or in neither. But `{call}` gives `{got}`, and it should give `{want}`. How "
                             "many of the two conditions must hold?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin persoonsgegevens op "
                             "beide manieren of op geen enkele manier uit een model komen. Maar `{call}` geeft "
                             "`{got}`, en het moet `{want}` zijn. Hoeveel van de twee voorwaarden moeten kloppen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the eight models count as "
                              "anonymous?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de acht modellen zijn "
                              "anoniem?"},
        },
    ),
    "three_steps": FunctionBox(
        name="three_steps",
        function="three_steps",
        start=_TS_START,
        solution=_TS,
        visible=[(_plan_shown(0),), (_plan_shown(5),), (_plan_shown(3),)],
        hidden=[(_plan_shown(i),) for i in range(len(PLANS))],
        first=[_DOTS],
        picture=three_steps_picture,
        mistakes=[
            _quotes(_PLAN_KEYS),
            _key(_PLAN_KEYS_TEXT, "Which two does the balance need?", "Welke twee heeft de afweging nodig?"),
            Mistake("or", wrong=_TS_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, one missing thing is enough "
                       "for your function to let the balance fail. When does the course let the balance fail: when "
                       "one of the two is missing, or both?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` laat je functie de afweging al "
                       "stranden als er één ding ontbreekt. Wanneer laat de course de afweging stranden: als een van "
                       "de twee ontbreekt, of allebei?"),
            Mistake("no-not", wrong=_TS_NO_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lets the balance fail when "
                       "people can expect the use and there are measures, and those plans pass. Which word turns "
                       "`True` into `False`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat de afweging stranden als "
                       "mensen het gebruik kunnen verwachten en er maatregelen zijn, en juist zulke plannen slagen. "
                       "Welk woord maakt van `True` een `False`?"),
            Mistake("measures-only", wrong=_TS_MEASURES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lets the balance fail "
                       "whenever no measures are taken, even when people can expect the use. What else can make the "
                       "balance pass?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat de afweging stranden zodra "
                       "er geen maatregelen zijn, ook als mensen het gebruik kunnen verwachten. Wat kan de afweging "
                       "nog meer laten slagen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a failed balance: people cannot expect the use, "
                            "and no measures are taken.",
                      "nl": "Vervang de `...` door de voorwaarde waaronder de afweging strandt: mensen kunnen het "
                            "gebruik niet verwachten, en er zijn geen maatregelen."},
            "arguments": _args_text("plan", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your condition ask both "
                            "things: is `plan[\"expected\"]` `False`, and is `plan[\"measures\"]` `False`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je voorwaarde beide dingen: is "
                            "`plan[\"expected\"]` `False`, en is `plan[\"measures\"]` `False`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no plan has measures without people "
                             "expecting the use. But `{call}` gives `{got}`, and it should give `{want}`. What can "
                             "measures change in the balance?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen plan maatregelen "
                             "heeft zonder dat mensen het gebruik verwachten. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Wat kunnen maatregelen aan de afweging veranderen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: at which step do the most plans fail?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke stap stranden de meeste "
                              "plannen?"},
        },
    ),
    "standing": FunctionBox(
        name="standing",
        function="standing",
        start=_ST_START,
        solution=_ST,
        visible=[(_FINES, "Clearview AI"), (_FINES, "Luka"), (_FINES, "Tiny Models")],
        hidden=[(_FINES, c) for c in COMPANIES + ["Tiny Models"]]
               + [(_MORE_FINES, c) for c in ["Lab A", "Lab B", "Clearview AI"]],
        first=[_DOTS],
        picture=standing_picture,
        mistakes=[
            _quotes(_FINE_KEYS),
            _key(_FINE_KEYS_TEXT, "Which two does your condition need?", "Welke twee heeft je voorwaarde nodig?"),
            Mistake("no-company", wrong=_ST_NO_COMPANY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds the fines of every "
                       "company. Which key holds the company, and with which name do you compare it?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de boetes van alle "
                       "bedrijven op. Welke key bevat het bedrijf, en met welke naam vergelijk je de waarde?"),
            Mistake("flipped", wrong=_ST_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds only the fines that a "
                       "court overturned. Which word turns `True` into `False`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt alleen de vernietigde "
                       "boetes op. Welk woord maakt van `True` een `False`?"),
            Mistake("count", wrong=_ST_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the fines, and the "
                       "check asks for their amounts. Which key holds the amount of a fine?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt het aantal boetes, en de "
                       "check vraagt om de bedragen. Welke key bevat het bedrag van een boete?"),
            Mistake("text", wrong=_ST_TEXT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares the company with "
                       "the piece of text `\"company\"`, and no company has that name. How do you compare with the "
                       "name that `company` holds?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt het bedrijf met het "
                       "stuk tekst `\"company\"`, en geen bedrijf heeft deze naam. Hoe vergelijk je met de naam in "
                       "`company`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a fine that counts: a fine of `company` that no "
                            "court overturned.",
                      "nl": "Vervang de `...` door de voorwaarde voor een boete die meetelt: de boete is van "
                            "`company`, en geen rechter vernietigde de boete."},
            "arguments": _args_text("fines, company", {"en": "a list and a name", "nl": "een lijst en een naam"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your condition ask both "
                            "things: is `fine[\"company\"]` equal to `company`, and is `fine[\"overturned\"]` "
                            "`False`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je voorwaarde beide dingen: is "
                            "`fine[\"company\"]` gelijk aan `company`, en is `fine[\"overturned\"]` `False`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no court overturned a fine. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Does a fine that a court overturned "
                             "still count?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen rechter een boete "
                             "vernietigde. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Telt een boete nog "
                             "mee als een rechter de boete vernietigde?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many millions of euros still stand for the "
                              "three companies together?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel miljoen euro staat er voor de drie "
                              "bedrijven samen nog overeind?"},
        },
    ),
}

# The lesson is done when these are correct. "basis" is the choice question at the end.
REQUIRED = ["anonymous", "three_steps", "standing", "basis"]

_AN_RETURN = '    return not model["extractable"] and not model["leaks"]\n'
_TS_RETURN = '    return "passes"\n'
_ST_RETURN = "    return total\n"

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("anonymous", _AN_START, "empty", None),
    ("anonymous", "", "empty", None),
    ("anonymous", _AN, "correct", None),
    ("anonymous", _an('not (model["extractable"] or model["leaks"])'), "correct", None),
    ("anonymous", _an('not model["leaks"] and not model["extractable"]'), "correct", None),
    ("anonymous", _an('model["extractable"] == False and model["leaks"] == False'), "correct", None),
    ("anonymous", _AN_EXTRACT, "almost", None),
    ("anonymous", _AN_LEAKS, "almost", None),
    ("anonymous", _AN_EITHER, "almost", None),
    ("anonymous", _AN_NO_NOT, "wrong", "no-not"),
    ("anonymous", _AN_FLIPPED, "wrong", "flipped"),
    ("anonymous", _AN_PERSONAL, "wrong", "personal"),
    ("anonymous", _an('model["leaks"]'), "wrong", None),
    ("anonymous", _AN_BARE, "error", "quotes"),
    ("anonymous", _an('not model["extractable"] and not model[leaks]'), "error", "quotes"),
    ("anonymous", _AN_KEY, "error", "key"),
    ("anonymous", _an('not model["extractable"] and'), "error", None),
    ("anonymous", _AN.replace("def anonymous(model):", "def anonymous():"), "error", "arguments"),
    ("anonymous", _AN.replace(_AN_RETURN, "    if model == -1:\n    " + _AN_RETURN), "wrong", "unreached"),
    ("anonymous", _AN.replace("return ", "answer = "), "wrong", "no-return"),
    ("anonymous", _AN.replace(_AN_RETURN, '    print(not model["extractable"] and not model["leaks"])\n'), "wrong",
     "prints"),
    ("anonymous", _AN + "    more = ...\n", "wrong", "dots-left"),
    ("anonymous", "x = 1\n", "wrong", "no-function"),
    ("three_steps", _TS_START, "empty", None),
    ("three_steps", "", "empty", None),
    ("three_steps", _TS, "correct", None),
    ("three_steps", _ts('not (plan["expected"] or plan["measures"])'), "correct", None),
    ("three_steps", _ts('not plan["measures"] and not plan["expected"]'), "correct", None),
    ("three_steps", _ts('plan["expected"] == False and plan["measures"] == False'), "correct", None),
    ("three_steps", _TS_EXPECTED, "almost", None),
    ("three_steps", _TS_OR, "wrong", "or"),
    ("three_steps", _TS_NO_NOT, "wrong", "no-not"),
    ("three_steps", _TS_MEASURES, "wrong", "measures-only"),
    ("three_steps", _ts("True"), "wrong", None),
    ("three_steps", _TS_BARE, "error", "quotes"),
    ("three_steps", _ts('not plan["expected"] and not plan[measures]'), "error", "quotes"),
    ("three_steps", _TS_KEY, "error", "key"),
    ("three_steps", _ts('not plan["expected"] and'), "error", None),
    ("three_steps", _TS.replace("def three_steps(plan):", "def three_steps():"), "error", "arguments"),
    ("three_steps", _TS.replace(_TS_RETURN, '    if plan == -1:\n        return "passes"\n'), "wrong", "unreached"),
    ("three_steps", _TS.replace("return ", "answer = "), "wrong", "no-return"),
    ("three_steps", _TS.replace(_TS_RETURN, '    print("passes")\n'), "wrong", "prints"),
    ("three_steps", _TS.replace(_TS_RETURN, "    more = ...\n" + _TS_RETURN), "wrong", "dots-left"),
    ("three_steps", "x = 1\n", "wrong", "no-function"),
    ("standing", _ST_START, "empty", None),
    ("standing", "", "empty", None),
    ("standing", _ST, "correct", None),
    ("standing", _st('company == fine["company"] and not fine["overturned"]'), "correct", None),
    ("standing", _st('not fine["overturned"] and fine["company"] == company'), "correct", None),
    ("standing", _st('fine["company"] == company and fine["overturned"] == False'), "correct", None),
    ("standing", _ST_COMPANY, "almost", None),
    ("standing", _ST_NO_COMPANY, "wrong", "no-company"),
    ("standing", _ST_FLIPPED, "wrong", "flipped"),
    ("standing", _ST_COUNT, "wrong", "count"),
    ("standing", _ST_TEXT, "wrong", "text"),
    ("standing", _st('fine["year"] > 2023'), "wrong", None),
    ("standing", _ST_BARE, "error", "quotes"),
    ("standing", _st('fine["company"] == company and not fine[amount]'), "error", "quotes"),
    ("standing", _ST_KEY, "error", "key"),
    ("standing", _st('fine["company"] == company and'), "error", None),
    ("standing", _ST.replace("def standing(fines, company):", "def standing(fines):"), "error", "arguments"),
    ("standing", _ST.replace(_ST_RETURN, "    if company == -1:\n        return total\n"), "wrong", "unreached"),
    ("standing", _ST.replace("return ", "answer = "), "wrong", "no-return"),
    ("standing", _ST.replace(_ST_RETURN, "    print(total)\n"), "wrong", "prints"),
    ("standing", _ST.replace(_ST_RETURN, "    more = ...\n" + _ST_RETURN), "wrong", "dots-left"),
    ("standing", "x = 1\n", "wrong", "no-function"),
]
