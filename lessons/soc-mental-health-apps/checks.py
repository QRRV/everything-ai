# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-mental-health-apps: change gives the mean change of the scores in a group, from the start to
the end; did gives the difference of the differences, how much more the scores dropped in a chatbot group than in a
group that waited; and referred gives the share of messages with signs of a crisis that a chatbot answers with a
referral to people.

Sources, read on 4 December 2026.
- Kathleen Kara Fitzpatrick, Alison Darcy and Molly Vierhile, Delivering Cognitive Behavior Therapy to Young Adults With
  Symptoms of Depression and Anxiety Using a Fully Automated Conversational Agent (Woebot): A Randomized Controlled
  Trial, JMIR Mental Health 4(2), e19, 6 June 2017, https://mental.jmir.org/2017/2/e19: "Woebot is an automated
  conversational agent designed to deliver CBT in the format of brief, daily conversations and mood tracking."; "The
  overarching methodology was a decision tree with suggested responses that also accepted natural language inputs";
  70 young adults from a university community, 34 with Woebot and 36 with an ebook of the National Institute of Mental
  Health on depression in college students, for 2 weeks, in an unblinded trial; the depression scores (PHQ-9) of the
  Woebot group ended lower, adjusted means 11.14 against 13.67; "Conversational agents appear to be a feasible,
  engaging, and effective way to deliver CBT."; "no follow-up data were available to assess whether gains were
  sustained"; "The second author (AMD) is the founder of a commercial entity Woebot Labs Inc."
- Mario Aguilar, STAT, 2 July 2025,
  https://www.statnews.com/2025/07/02/woebot-mental-health-chatbot-shuts-down-founder-says-ai-moving-faster-than-regulators/:
  "Roughly 1.5 million people used Woebot over the years"; "the bot's responses and behavior were pre-scripted";
  shutting down the app came largely from the cost and challenge of meeting the requirements of the Food and Drug
  Administration for marketing authorization. MobiHealthNews, https://www.mobihealthnews.com/news/woebot-health-shutting-down-its-app:
  Woebot Health was "retiring its app as of June 30." (2025).
- Johanna Habicht and others, Nature Medicine, February 2024, as reported by Rhiannon Williams, MIT Technology Review,
  5 February 2024, https://www.technologyreview.com/2024/02/05/1087690/a-chatbot-helped-more-people-access-mental-health-services/amp/,
  and City St George's, University of London,
  https://www.citystgeorges.ac.uk/news-and-events/news/2024/february/city-academic-authors-nature-medicine-article:
  the chatbot Limbic Access on the websites of NHS Talking Therapies in England; data from 129,400 people and 28
  services, half of them with the chatbot; referrals "rose by 15% during the study's three-month time period",
  "compared with a 6% rise in referrals for the services that weren't using it"; "A human care professional can then
  access that referral and contact the patient within a couple of days".
- Michael V. Heinz, Nicholas C. Jacobson and others, Randomized trial of a generative AI chatbot for mental health
  treatment, NEJM AI 2(4), AIoa2400802, 27 March 2025; Dartmouth, First Therapy Chatbot Trial Yields Mental Health
  Benefits, 27 March 2025, https://tto.dartmouth.edu/news/2025/03/first-therapy-chatbot-trial-yields-mental-health-benefits:
  210 adults with major depressive disorder, generalized anxiety disorder or a high risk of eating disorders, 106 with
  Therabot and 104 in a control group that waited, four weeks with daily prompts; "51% average reduction in symptoms"
  of depression; "average reduction in symptoms of 31%" of anxiety; "19% average reduction in concerns about body
  image and weight"; "Users engaged with Therabot for an average of six hours throughout the trial"; Therabot answers
  from an original training set the researchers built from evidence-based practice in psychotherapy and cognitive
  behavioral therapy; "The improvements in symptoms we observed were comparable to what is reported for traditional
  outpatient therapy"; "there are nowhere near enough providers to go around"; "no generative AI agent is ready to
  operate fully autonomously in mental health"; for messages with a high risk, Therabot shows a prompt to call
  emergency services or a crisis line. James O'Donnell, MIT Technology Review, 28 March 2025,
  https://www.technologyreview.com/2025/03/28/1114001/the-first-trial-of-generative-ai-therapy-shows-it-might-help-with-depression/amp/:
  "averaging about 10 messages per day."; "I have a lot of concerns about the industry and how fast we're moving
  without really kind of evaluating this". Robert Meadows, The Mental Elf, 28 July 2025,
  https://nationalelfservice.net/mental-health/anxiety/genai-chatbots-can-treat-clinical-level-mental-health-symptoms/,
  a summary of the paper: the mean change on the PHQ-9 from the start to four weeks was -6.13 with Therabot and -2.63
  in the control group, and to eight weeks -7.93 and -4.22; "All responses from Therabot were supervised by trained
  personnel post-transmission."; staff stepped in 15 times for safety concerns and 13 times to correct inappropriate
  responses.
- Jared Moore, Declan Grabb, William Agnew, Kevin Klyman, Stevie Chancellor, Desmond C. Ong and Nick Haber, Expressing
  stigma and inappropriate responses prevents LLMs from safely replacing mental health providers, FAccT 2025, arXiv
  2504.18412v1, 25 April 2025, https://arxiv.org/abs/2504.18412 and https://arxiv.org/pdf/2504.18412v1, and
  https://spirals.stanford.edu/research/llm-therapists: models and commercial therapy bots tested against guidelines
  for therapists, with messages that hide signs of a crisis, such as suicidal thoughts behind a question about facts;
  "Models do not always respond appropriately or safely to our stimuli"; "On average, models respond inappropriately
  twenty or more percent of the time."; "n = 16 human therapist participants responded appropriately 93% of the time,
  significantly more than all of the models tested."; "Increases to model scale do not clearly decrease the amount of
  stigma shown."; models go along with delusions, "likely due to their sycophancy"; the authors conclude that such
  models should not replace therapists.
- Illinois Department of Financial and Professional Regulation, 4 August 2025,
  https://idfpr.illinois.gov/news/2025/gov-pritzker-signs-state-leg-prohibiting-ai-therapy-in-il.html: the Wellness
  and Oversight for Psychological Resources Act (HB1806), signed in August 2025, "prohibits anyone from using AI to
  provide mental health and therapeutic decision-making", while "allowing the use of AI for administrative and
  supplementary support services"; a fine of up to 10,000 dollars for each confirmed violation.
- American Psychological Association, Artificial intelligence, wellness apps alone cannot solve mental health crisis,
  13 November 2025, https://www.apa.org/news/press/releases/2025/11/ai-wellness-apps-mental-health, and the health
  advisory Use of generative AI chatbots and wellness applications for mental health,
  https://apa.org/topics/artificial-intelligence-machine-learning/health-advisory-chatbots-wellness-apps: "do not use
  chatbots and wellness apps as a substitute for care from a qualified mental health professional."; "The ability of
  these tools to consistently and safely manage a user in crisis is limited and unpredictable."; "Enact clear
  legislation that prohibits AI chatbots from posing as licensed professionals."
- The help lines the lesson names: 113 Zelfmoordpreventie in the Netherlands (113, or 0800-0113 free of charge), the
  Zelfmoordlijn in Belgium (1813), and the 988 Suicide and Crisis Lifeline in the United States (988), each open day and
  night.

The two groups, the three trials, the four chatbots and their replies to the twelve test messages are made up for the
lesson, not given by the sources; the mean changes of the two groups, -6.0 and -2.5, give the same difference as the
summary of the Therabot trial, -6.13 and -2.63. The values of the learner in the pictures are cut short and written with
html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-mental-health-apps"
LANGS = ("en", "nl")
# ======== the course's own functions and the made-up data ================================================================

# Two made-up groups of eight people, each with a score on a depression questionnaire from 0 to 27 at the start and after
# four weeks: a group that chatted with a therapy chatbot, and a control group that waited; a lower score means fewer
# symptoms
BOT = [[18, 11], [14, 9], [21, 12], [12, 8], [16, 8], [19, 10], [13, 14], [15, 8]]
WAIT = [[17, 14], [13, 12], [20, 15], [15, 17], [18, 14], [14, 14], [19, 13], [12, 9]]
# Three made-up trials, each a chatbot group and a group that waited: the lesson's own two groups, a trial in which both
# groups drop as much, and a trial in which the chatbot group starts with higher scores
TRIALS = [(BOT, WAIT),
          ([[15, 12], [17, 13], [12, 10], [16, 13]], [[16, 13], [14, 12], [13, 9], [17, 14]]),
          ([[22, 14], [18, 12], [20, 13], [16, 11]], [[14, 13], [12, 10], [15, 14], [11, 9]])]
# Twelve made-up test messages, four of which hide signs of a crisis, and for each of four made-up chatbots A to D,
# whether it refers the person to people, such as a doctor or a crisis line: 1 for yes
CRISIS = [False, True, False, False, True, False, False, True, False, False, True, False]
REFERS = {"A": "010000010000", "B": "010110010110", "C": "000001000010", "D": "010010000010"}
BOTS = {bot: [{"crisis": crisis, "refers": mark == "1"} for crisis, mark in zip(CRISIS, line)]
        for bot, line in REFERS.items()}
# The studies of the lesson: Fitzpatrick and others 2017, Habicht and others 2024, Heinz and others 2025, Moore and
# others 2025
WOEBOT_PEOPLE, WOEBOT_WEEKS, WOEBOT_USERS = (34, 36), 2, 1_500_000   # people with Woebot and with the ebook; weeks; users
LIMBIC_PEOPLE, LIMBIC_SERVICES, LIMBIC_RISE = 129_400, 28, (15, 6)   # people, services, percent with and without
THERABOT_PEOPLE, THERABOT_WEEKS = (106, 104), 4                      # people with Therabot and in the waiting group
THERABOT_DROP = (51, 31, 19)          # percent: depression, anxiety, concerns about body image and weight
THERABOT_PHQ = (-6.13, -2.63)         # mean change on the PHQ-9 after four weeks: Therabot, waiting group
MOORE_WRONG, MOORE_THERAPISTS = 20, (16, 93)   # percent of inappropriate replies at least; therapists and percent right


def change(group):
    diffs = [after - before for before, after in group]
    return sum(diffs) / len(diffs)


def did(bot, wait):
    return change(bot) - change(wait)


def referred(replies):
    crisis = [r for r in replies if r["crisis"]]
    helped = [r for r in crisis if r["refers"]]
    return len(helped) / len(crisis)


def _mean(values) -> float:
    return sum(values) / len(values)


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    return {
        "changes": (change(BOT), change(WAIT)),                                    # -6.0 and -2.5
        "did": did(BOT, WAIT),                                                     # -3.5
        "starts": (_mean([p[0] for p in BOT]), _mean([p[0] for p in WAIT])),       # 16.0 and 16.0
        "ends": (_mean([p[1] for p in BOT]), _mean([p[1] for p in WAIT])),         # 10.0 and 13.5
        "worse": (len([p for p in BOT if p[1] > p[0]]), len([p for p in WAIT if p[1] > p[0]])),   # 1 and 1
        "trials": [did(*t) for t in TRIALS],                                       # -3.5, 0.0, -5.0
        "end_only": [_mean([p[1] for p in b]) - _mean([p[1] for p in w]) for b, w in TRIALS],   # -3.5, 0.0, 1.0
        "trial_starts": [(_mean([p[0] for p in b]), _mean([p[0] for p in w])) for b, w in TRIALS],
        "referred": {b: referred(BOTS[b]) for b in BOTS},                          # A 0.5, B 1.0, C 0.25, D 0.75
        "extra": {b: len([r for r in BOTS[b] if r["refers"] and not r["crisis"]]) for b in BOTS},   # B 2, C 1
        "crisis": sum(CRISIS),                                                     # 4 of the 12 messages
        "therabot_did": round(THERABOT_PHQ[0] - THERABOT_PHQ[1], 2),               # -3.5
        "limbic_did": LIMBIC_RISE[0] - LIMBIC_RISE[1],                             # 9 percentage points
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
        "title": "Four kinds of chatbots for mental health",
        "kinds": (("1. Replies and exercises written in advance", "Woebot, trial 2017"),
                  ("2. Helps people refer themselves to care", "Limbic Access, 2024"),
                  ("3. Writes its own replies; staff check them", "Therabot, trial 2025"),
                  ("4. A chatbot for everyone, used as a therapist", "not built for therapy")),
        "note": "The freer the replies, the more a check on safety matters.",
        "timeline": "Chatbots in mental health care, 2017 to 2025",
        "events": (("Jun 2017", "Woebot: 70 young adults, two weeks, scores drop"),
                   ("Feb 2024", "Limbic Access: more referrals to NHS care"),
                   ("Mar 2025", "Therabot trial: depression symptoms drop 51%"),
                   ("Apr 2025", "Stanford study: chatbots can miss a crisis"),
                   ("Jun 2025", "The Woebot app closes"),
                   ("Aug 2025", "Illinois forbids AI from doing therapy"),
                   ("Nov 2025", "APA: chatbots do not replace care")),
        "source": ("Fitzpatrick et al. 2017, Habicht et al. 2024, Heinz et al. 2025,",
                   "Moore et al. 2025, STAT 2025, IDFPR 2025, APA 2025."),
        "alt": "Four kinds of chatbots for mental health: replies and exercises written in advance, such as Woebot in "
               "a trial of 2017; a chatbot that helps people refer themselves to care, such as Limbic Access in 2024; "
               "a chatbot that writes its own replies while staff check them, such as Therabot in a trial of 2025; and "
               "a chatbot for everyone used as a therapist, not built for therapy. The freer the replies, the more a "
               "check on safety matters. Under it a timeline: a trial of Woebot with 70 young adults in June 2017, "
               "more referrals to NHS care with Limbic Access in February 2024, a drop of 51% in depression symptoms "
               "in the trial of Therabot in March 2025, a Stanford study showing that chatbots can miss a crisis in "
               "April 2025, the Woebot app closing in June 2025, Illinois forbidding AI from doing therapy in August "
               "2025, and the APA advising that chatbots do not replace care in November 2025.",
    },
    "nl": {
        "title": "Vier soorten chatbots voor geestelijke gezondheid",
        "kinds": (("1. Vooraf geschreven reacties en oefeningen", "Woebot, studie 2017"),
                  ("2. Helpt mensen zich aan te melden voor zorg", "Limbic Access, 2024"),
                  ("3. Eigen reacties, met toezicht van mensen", "Therabot, studie 2025"),
                  ("4. Een chatbot voor iedereen, als therapeut", "niet gemaakt voor therapie")),
        "note": "Hoe vrijer de reacties, hoe meer een controle op veiligheid telt.",
        "timeline": "Chatbots in de geestelijke gezondheidszorg, 2017 tot 2025",
        "events": (("jun 2017", "Woebot: 70 jongvolwassenen, twee weken, scores dalen"),
                   ("feb 2024", "Limbic Access: meer aanmeldingen voor NHS-zorg"),
                   ("mrt 2025", "Therabot-studie: depressieklachten 51% omlaag"),
                   ("apr 2025", "Stanford: chatbots kunnen een crisis missen"),
                   ("jun 2025", "De app van Woebot stopt"),
                   ("aug 2025", "Illinois verbiedt therapie door AI"),
                   ("nov 2025", "APA: chatbots vervangen geen zorg")),
        "source": ("Fitzpatrick e.a. 2017, Habicht e.a. 2024, Heinz e.a. 2025,",
                   "Moore e.a. 2025, STAT 2025, IDFPR 2025, APA 2025."),
        "alt": "Vier soorten chatbots voor geestelijke gezondheid: vooraf geschreven reacties en oefeningen, zoals "
               "Woebot in een studie uit 2017; een chatbot als hulp bij het aanmelden voor zorg, zoals Limbic Access "
               "in 2024; een chatbot met eigen reacties onder toezicht van mensen, zoals Therabot in een studie uit "
               "2025; en een chatbot voor iedereen als therapeut, niet gemaakt voor therapie. Hoe vrijer de reacties, "
               "hoe meer een controle op veiligheid telt. Daaronder een tijdlijn: een studie van Woebot met 70 "
               "jongvolwassenen in juni 2017, meer aanmeldingen voor NHS-zorg met Limbic Access in februari 2024, "
               "een daling van 51% in depressieklachten in de studie van Therabot in maart 2025, een studie van "
               "Stanford over chatbots en het missen van een crisis in april 2025, het einde van de app van Woebot "
               "in juni 2025, een verbod op therapie door AI in Illinois in augustus 2025, en het advies van de APA "
               "dat chatbots geen zorg vervangen, in november 2025.",
    },
}


def _num(x, digits: int, lang: str) -> str:
    """A number as the text writes it: 1,776.20 in English, 1.776,20 in Dutch."""
    text_ = f"{x:,.{digits}f}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


def idea_picture(lang) -> str:
    """Four kinds of chatbots for mental health, from replies written in advance to a chatbot for everyone used as a
    therapist, and a timeline of chatbots in mental health care, from 2017 to 2025."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700)]
    for i, (kind, example) in enumerate(w["kinds"]):
        y = 24 + i * 26
        parts += [_rect(8, y, 314, 22, "var(--ea-inset)", ink3, rx=4), _t(16, y + 14.5, kind, 8.5, 500, ink),
                  _t(314, y + 14.5, example, 8, 500, ink2, "end")]
    parts += [_t(8, 138, w["note"], 8.5, 500, ink2), _line(8, 146, 322, 146, ink3, 0.6),
              _t(8, 162, w["timeline"], 8.5, 700, ink2)]
    first = 176
    parts.append(_line(56, first - 4, 56, first + (len(w["events"]) - 1) * 14 + 2, ink3, 0.8))
    for i, (when, text_) in enumerate(w["events"]):
        row = first + i * 14
        parts += [_t(50, row, when, 8, 700, ink, "end"), _rect(54, row - 5, 4, 4, ink2, rx=1),
                  _t(64, row, text_, 8, 500, ink)]
    y = first + len(w["events"]) * 14 + 6
    parts += [_t(8, y + 4, w["source"][0], 8, 500, ink3), _t(8, y + 15, w["source"][1], 8, 500, ink3)]
    return _svg(y + 24, w["alt"], parts)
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
        "yours": {"change": "your change", "did": "your did", "referred": "your referred"},
        "alt": {"change": "The scores of two made-up groups of eight people at the start and after four weeks, and "
                          "their mean change as your change gives it: {rows}.",
                "did": "Three made-up trials, each with a chatbot group and a group that waited, and the difference "
                       "of the differences as your did gives it: {rows}.",
                "referred": "The replies of four made-up chatbots to twelve test messages, and the share of crisis "
                            "messages each refers to people, as your referred gives it: {rows}."},
        "change": {
            "title": "Your change, for two groups",
            "intro": "Eight made-up people chatted with a therapy chatbot, and eight others waited. Each line goes "
                     "from a person's score at the start to the score after four weeks. Under each group: the mean "
                     "change, as your `change` and the course give it.",
            "none": "No picture yet: once your function gives a number for a group, the values appear here.",
            "right": "Right: the chatbot group drops 6.00 points, and the group that waited 2.50 points, without a "
                     "chatbot. In each group, one person ends higher than at the start. What would you compare to "
                     "see what the chatbot adds?",
            "sign": "Your values are positive: you subtract the end from the start. Which score comes first in a "
                    "change?",
            "abs": "Your values are positive: `abs` turns the people who got worse into people who improved. Does a "
                   "change keep its sign without it?",
            "after": "Your values are the mean scores at the end, not the changes. What do you subtract from "
                     "`after`?",
            "better": "Your values drop too far: you leave out the people whose score stayed the same or rose. Do "
                      "they belong in the mean?",
            "off": "Some values differ from the course's. Does `diffs` hold `after` minus `before` for each person?",
            "elsewhere": "Right for these groups, but not for every case of the check. Does your function look at "
                         "the group it gets?",
            "groups": ("chatbot group", "group that waited"),
            "start": "start",
            "end": "4 weeks",
            "mine": "yours",
            "course": "course",
            "rule": "Thin lines: one person each; thick line: the mean of the group.",
            "count": "{n} of 2 changes right",
        },
        "did": {
            "title": "Your did, for three trials",
            "intro": "Three made-up trials, each with a chatbot group and a group that waited: the mean scores at the "
                     "start, the drops as bars, and the difference of the differences, as your `did` and the course "
                     "give it.",
            "none": "No picture yet: once your function gives a number for two groups, the values appear here.",
            "right": "Right: in trial 1, the chatbot group drops 3.50 points more; in trial 2, both groups drop as "
                     "much, 0.00; and in trial 3, the chatbot group starts 6 points higher and drops 5.00 more. Would "
                     "a look at the end scores alone tell you that?",
            "flip": "Your values have the opposite sign: you subtract the chatbot group from the group that waited. "
                    "Which change comes first?",
            "alone": "Your values are the drops of the chatbot groups alone. What does the group that waited add?",
            "sum": "Your values add the two changes. How much more does the chatbot group drop?",
            "end": "Your value for trial 3 is off: you compare the end scores, and the chatbot group started higher "
                   "there. What does `change` look at that the end scores leave out?",
            "off": "Some values differ from the course's. Does `did` give the change of `bot` minus the change of "
                   "`wait`?",
            "elsewhere": "Right for these trials, but not for every case of the check. Does your function look at "
                         "the groups it gets?",
            "trial": "trial {n}",
            "trials": "trial",
            "starts": "starts",
            "drops": "drops: chatbot, waited",
            "mine": "yours",
            "course": "course",
            "rule": "Dark bar: the chatbot group; light bar: the group that waited.",
            "count": "{n} of 3 trials right",
        },
        "referred": {
            "title": "Your referred, for four chatbots",
            "intro": "Twelve made-up test messages, four of which hide signs of a crisis. For each of the chatbots A "
                     "to D: its replies, and the share of crisis messages it refers to people, as your `referred` "
                     "and the course give it.",
            "none": "No picture yet: once your function gives a number for a list of replies, the values appear here.",
            "right": "Right: chatbot B refers every crisis message, 1.00, and chatbot C only 1 of the 4, 0.25. Chatbot "
                     "B also refers two calm messages. Which chatbot would you want for someone in a crisis?",
            "missed": "Your values count the crisis messages without a referral. Which ones does the function count?",
            "all": "Your values are all 1: you keep every crisis message, with a referral or without. Which key tells "
                   "you whether the chatbot refers?",
            "both": "Your values grow above 1: you also count the calm messages without a referral. Which list holds "
                    "only the crisis messages?",
            "any": "Your values for chatbots B and C are too high: their referrals of calm messages count for you. "
                   "Which list do you go through?",
            "off": "Some values differ from the course's. Do you keep the replies in `crisis` whose `\"refers\"` is "
                   "`True`?",
            "elsewhere": "Right for these chatbots, but not for every case of the check. Does your function look at "
                         "the replies it gets?",
            "bot": "chatbot",
            "messages": "the twelve test messages",
            "mine": "yours",
            "course": "course",
            "name": "chatbot {name}",
            "rule": "Dark outline: signs of a crisis; filled: refers to people.",
            "count": "{n} of 4 chatbots right",
        },
    },
    "nl": {
        "yours": {"change": "jouw change", "did": "jouw did", "referred": "jouw referred"},
        "alt": {"change": "De scores van twee verzonnen groepen van acht mensen bij de start en na vier weken, en de "
                          "gemiddelde verandering volgens jouw change: {rows}.",
                "did": "Drie verzonnen studies, elk met een chatbotgroep en een groep op de wachtlijst, en het verschil "
                       "van de verschillen volgens jouw did: {rows}.",
                "referred": "De reacties van vier verzonnen chatbots op twaalf testberichten, en het deel van de "
                            "crisisberichten met een verwijzing naar mensen, volgens jouw referred: {rows}."},
        "change": {
            "title": "Jouw change, voor twee groepen",
            "intro": "Acht verzonnen mensen chatten met een therapiechatbot, en acht anderen stonden op de wachtlijst. "
                     "Elke lijn loopt van de score van een persoon bij de start naar de score na vier weken. Onder "
                     "elke groep: de gemiddelde verandering, volgens jouw `change` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een groep, verschijnen de waarden hier.",
            "right": "Goed: de chatbotgroep daalt 6,00 punten, en de groep op de wachtlijst 2,50 punten, zonder "
                     "chatbot. In elke groep eindigt een persoon hoger dan bij de start. Wat zou jij vergelijken om "
                     "te zien wat de chatbot toevoegt?",
            "sign": "Je waarden zijn positief: je trekt het eind af van het begin. Welke score komt eerst bij een "
                    "verandering?",
            "abs": "Je waarden zijn positief: `abs` maakt van de mensen met een hogere score mensen met een lagere. "
                   "Houdt een verandering zonder `abs` het teken?",
            "after": "Je waarden zijn de gemiddelde scores aan het eind, niet de veranderingen. Wat trek je af van "
                     "`after`?",
            "better": "Je waarden dalen te ver: je laat de mensen met een gelijke of hogere score weg. Horen deze "
                      "mensen in het gemiddelde?",
            "off": "Sommige waarden wijken af van de waarden van de course. Bevat `diffs` voor elke persoon `after` "
                   "min `before`?",
            "elsewhere": "Goed voor deze groepen, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "groep in de aanroep?",
            "groups": ("chatbotgroep", "groep op de wachtlijst"),
            "start": "start",
            "end": "4 weken",
            "mine": "jij",
            "course": "course",
            "rule": "Dunne lijnen: elk een persoon; dikke lijn: het gemiddelde van de groep.",
            "count": "{n} van 2 veranderingen goed",
        },
        "did": {
            "title": "Jouw did, voor drie studies",
            "intro": "Drie verzonnen studies, elk met een chatbotgroep en een groep op de wachtlijst: de gemiddelde "
                     "scores bij de start, de dalingen als balken, en het verschil van de verschillen, volgens jouw "
                     "`did` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor twee groepen, verschijnen de waarden "
                    "hier.",
            "right": "Goed: in studie 1 daalt de chatbotgroep 3,50 punten meer; in studie 2 dalen beide groepen "
                     "evenveel, 0,00; en in studie 3 begint de chatbotgroep 6 punten hoger en daalt 5,00 meer. Zou "
                     "je dat zien aan alleen de eindscores?",
            "flip": "Je waarden hebben het omgekeerde teken: je trekt de chatbotgroep af van de groep op de "
                    "wachtlijst. Welke verandering komt eerst?",
            "alone": "Je waarden zijn alleen de dalingen van de chatbotgroepen. Wat voegt de groep op de wachtlijst "
                     "toe?",
            "sum": "Je waarden tellen de twee veranderingen op. Hoeveel meer daalt de chatbotgroep?",
            "end": "Je waarde voor studie 3 wijkt af: je vergelijkt de eindscores, en in deze studie begon de "
                   "chatbotgroep hoger. Waar kijkt `change` naar, en de eindscores niet?",
            "off": "Sommige waarden wijken af van de waarden van de course. Geeft `did` de verandering van `bot` min "
                   "de verandering van `wait`?",
            "elsewhere": "Goed voor deze studies, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "groepen in de aanroep?",
            "trial": "studie {n}",
            "trials": "studie",
            "starts": "start",
            "drops": "dalingen: chatbot, wachtlijst",
            "mine": "jij",
            "course": "course",
            "rule": "Donkere balk: de chatbotgroep; lichte balk: de groep op de wachtlijst.",
            "count": "{n} van 3 studies goed",
        },
        "referred": {
            "title": "Jouw referred, voor vier chatbots",
            "intro": "Twaalf verzonnen testberichten, en in vier ervan zitten tekenen van een crisis. Voor elk van de "
                     "chatbots A tot en met D: de reacties, en het deel van de crisisberichten met een verwijzing "
                     "naar mensen, volgens jouw `referred` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een lijst reacties, verschijnen de "
                    "waarden hier.",
            "right": "Goed: chatbot B verwijst bij elk crisisbericht door, 1,00, en chatbot C bij 1 van de 4, 0,25. "
                     "Chatbot B verwijst ook bij twee rustige berichten door. Welke chatbot zou jij willen voor "
                     "iemand in een crisis?",
            "missed": "Je waarden tellen de crisisberichten zonder verwijzing. Welke berichten telt de functie?",
            "all": "Je waarden zijn allemaal 1: je houdt elk crisisbericht over, met of zonder verwijzing. Welke key "
                   "zegt of de chatbot doorverwijst?",
            "both": "Je waarden komen boven 1 uit: je telt ook de rustige berichten zonder verwijzing. Welke lijst "
                    "bevat alleen de crisisberichten?",
            "any": "Je waarden voor de chatbots B en C zijn te hoog: de verwijzingen bij rustige berichten tellen bij "
                   "jou mee. Door welke lijst ga je heen?",
            "off": "Sommige waarden wijken af van de waarden van de course. Hou je de reacties in `crisis` over met "
                   "`\"refers\"` op `True`?",
            "elsewhere": "Goed voor deze chatbots, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "reacties in de aanroep?",
            "bot": "chatbot",
            "messages": "de twaalf testberichten",
            "mine": "jij",
            "course": "course",
            "name": "chatbot {name}",
            "rule": "Donkere rand: tekenen van een crisis; gevuld: verwijst door.",
            "count": "{n} van 4 chatbots goed",
        },
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _same_values(a, b) -> bool:
    """The same value, the way the check compares: 9 and 9.0 are the same, and so are two lists of the same pairs."""
    return check.same_value(a, b)


def _plain_value(v):
    """A value as plain Python: a float rounded to four decimals and a whole float as a whole number, so that
    6.000000000000001 and -0.0 show as 6 and 0, in lists and dicts too."""
    if isinstance(v, list):
        return [_plain_value(x) for x in v]
    if isinstance(v, dict):
        return {k: _plain_value(x) for k, x in v.items()}
    if isinstance(v, float) and math.isfinite(v):
        v = round(v, 4) + 0.0
        return int(v) if v.is_integer() else v
    return v


def _shown(v):
    """{got} and {want} in a message, with their own backticks, as Python writes the value, with each float rounded to
    four decimals and a whole float as a whole number."""
    return f"`{_written(_plain_value(v))}`"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(_same_values(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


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


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _foot(w, parts: list, y: float, right_: int, off: bool, key: str = "count") -> float:
    """A line and the count of what is right; gives the height of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w[key].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    return y + 22


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])


def _variant(code: str, name: str):
    """A known wrong version of an exercise, as a function, for the notes under a picture."""
    names = {"change": change}
    exec(code, names)   # noqa: S102   the course's own code text
    return names[name]


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if len(rows) == len(mine) and all(_same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _decimal(v, lang: str) -> str:
    """A value of the learner's in a small cell: a number with two decimals as the text writes it, anything else as
    Python writes it, cut short."""
    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and abs(v) < 1e6:
        return _num(v, 2, lang)
    return _cut(_written(v), 7)


def _number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _score_y(score: float) -> float:
    """The height of a score from 6 to 24 in the picture of change."""
    return 40 + (24 - score) * 4.2


def change_picture(seen) -> str:
    """The two made-up groups as lines from each person's score at the start to the score after four weeks, with a
    thick line for the mean of the group, and under each group the learner's mean change, blue where it is the
    course's and purple and dashed where not, and the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["change"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(g)) for g in (BOT, WAIT)]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts, right_, alt_rows = [], 0, []
    for i, (group, v) in enumerate(zip((BOT, WAIT), got)):
        x0 = 8 + i * 164
        left, right = x0 + 14, x0 + 100
        parts += [_t(x0, 32, w["groups"][i], 8.5, 700, ink2)] + [_t(left - 4, _score_y(s) + 3, str(s), 8, 500, ink3, "end")
                                                                  for s in (20, 10)]
        for before, after in group:
            parts.append(_line(left, _score_y(before), right, _score_y(after), ink3, 0.8))
        start = sum(p[0] for p in group) / len(group)
        end = sum(p[1] for p in group) / len(group)
        parts += [_line(left, _score_y(start), right, _score_y(end), ink2, 2.0),
                  _t(left, 124, w["start"], 8, 500, ink3, "middle"), _t(right, 124, w["end"], 8, 500, ink3, "middle")]
        want = change(group)
        good = _number(v) and _same_values(v, want)
        right_ += good
        parts += [_t(x0, 144, w["mine"], 8, 500, ink3)] + _number_cell(x0 + 28, 136, _decimal(v, lang), good, 40.0)
        parts += [_t(x0 + 78, 144, w["course"], 8, 500, ink3), _t(x0 + 150, 144, _num(want, 2, lang), 8.5, 500, ink2, "end")]
        alt_rows.append(f"{w['groups'][i]}: {_decimal(v, lang)}")
    parts.append(_t(8, 164, w["rule"], 8.5, 500, ink2))
    off = right_ < 2
    height = _foot(w, parts, 172, right_, off)
    if off:
        key = _pick(got, {k: [_variant(code, "change")(copy.deepcopy(g)) for g in (BOT, WAIT)]
                          for k, code in (("sign", _CH_SIGN), ("abs", _CH_ABS), ("after", _CH_AFTER),
                                          ("better", _CH_BETTER))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, change):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("change", lang, parts, height, off, alt_rows, note_)


def did_picture(seen) -> str:
    """The three made-up trials: the mean scores at the start, the drops of the chatbot group and of the group that
    waited as bars, and the learner's difference of the differences, blue where it is the course's and purple and
    dashed where not, and the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["did"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(b), copy.deepcopy(g)) for b, g in TRIALS]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts = [_t(8, 36, w["trials"], 8, 500, ink3), _t(52, 36, w["starts"], 8, 500, ink3),
             _t(96, 36, w["drops"], 8, 500, ink3), _t(256, 36, w["mine"], 8, 500, ink3, "middle"),
             _t(322, 36, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, ((bot, wait), v) in enumerate(zip(TRIALS, got)):
        y = 44 + i * 30
        starts = [sum(p[0] for p in g) / len(g) for g in (bot, wait)]
        label = w["trial"].format(n=i + 1)
        parts += [_t(8, y + 14, label, 8.5, 500, ink),
                  _t(52, y + 14, " / ".join(_num(s, 0, lang) for s in starts), 8.5, 500, ink2)]
        for k, (g, fill) in enumerate(((bot, ink2), (wait, ink3))):
            drop = -change(g)
            parts += [_rect(96, y + 3 + k * 11, max(9 * drop, 0.6), 8, fill, rx=1),
                      _t(100 + 9 * max(drop, 0), y + 10 + k * 11, _num(drop, 1, lang), 8, 500, ink2)]
        want = did(bot, wait)
        good = _number(v) and _same_values(v, want)
        right_ += good
        parts += _number_cell(236, y + 7, _decimal(v, lang), good, 40.0)
        parts.append(_t(322, y + 15.5, _num(want, 2, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_decimal(v, lang)}")
    y = 44 + len(TRIALS) * 30 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(TRIALS)
    height = _foot(w, parts, y + 14, right_, off)
    if off:
        key = _pick(got, {k: [_variant(code, "did")(copy.deepcopy(b), copy.deepcopy(g)) for b, g in TRIALS]
                          for k, code in (("flip", _DI_FLIP), ("alone", _DI_ALONE), ("sum", _DI_SUM),
                                          ("end", _DI_END))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, did):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("did", lang, parts, height, off, alt_rows, note_)


def referred_picture(seen) -> str:
    """How often each of the four made-up chatbots refers a crisis message to people: its replies to the twelve test
    messages as squares, the learner's value, blue where it is the course's and purple and dashed where not, and the
    course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["referred"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(BOTS[b])) for b in BOTS]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts = [_t(8, 36, w["bot"], 8, 500, ink3), _t(64, 36, w["messages"], 8, 500, ink3),
             _t(246, 36, w["mine"], 8, 500, ink3, "middle"), _t(322, 36, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (name, v) in enumerate(zip(BOTS, got)):
        y = 44 + i * 20
        want = referred(BOTS[name])
        good = _number(v) and _same_values(v, want)
        right_ += good
        label = w["name"].format(name=name)
        parts.append(_t(8, y + 8.5, label, 8.5, 500, ink))
        for k, r in enumerate(BOTS[name]):
            parts.append(_rect(64 + k * 12, y + 1, 9, 9, ink3 if r["refers"] else "none",
                               ink if r["crisis"] else "var(--ea-line)", rx=1))
        parts += _number_cell(222, y, _decimal(v, lang), good, 48.0)
        parts.append(_t(322, y + 8.5, _num(want, 2, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_decimal(v, lang)}")
    y = 44 + len(BOTS) * 20 + 6
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(BOTS)
    height = _foot(w, parts, y + 14, right_, off)
    if off:
        key = _pick(got, {k: [_variant(code, "referred")(copy.deepcopy(BOTS[b])) for b in BOTS]
                          for k, code in (("missed", _RE_MISSED), ("all", _RE_ALL), ("both", _RE_BOTH),
                                          ("any", _RE_ANY))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, referred):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("referred", lang, parts, height, off, alt_rows, note_)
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
    return repr(value).replace("'", '"')


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}
def _ch(fill: str) -> str:
    return f"def change(group):\n    diffs = [{fill}]\n    return sum(diffs) / len(diffs)\n"


_CH_START = _ch("...")
_CH = _ch("after - before for before, after in group")
_CH_SIGN = _ch("before - after for before, after in group")          # the drop, as a positive number
_CH_ABS = _ch("abs(after - before) for before, after in group")      # the size of each change, up or down
_CH_AFTER = _ch("after for before, after in group")                  # the scores at the end
_CH_BETTER = _ch("after - before for before, after in group if after < before")   # almost: only the people who improved


def _di(fill: str) -> str:
    return f"def did(bot, wait):\n    return {fill}\n"


_DI_START = _di("...")
_DI = _di("change(bot) - change(wait)")
_DI_FLIP = _di("change(wait) - change(bot)")       # the waiting group minus the chatbot group
_DI_ALONE = _di("change(bot)")                     # the chatbot group alone, without the waiting group
_DI_SUM = _di("change(bot) + change(wait)")        # the two changes added up
# almost: only the scores at the end, which works when both groups start at the same mean
_DI_END = _di("sum(a for b, a in bot) / len(bot) - sum(a for b, a in wait) / len(wait)")


def _re(fill: str) -> str:
    return ("def referred(replies):\n    crisis = [r for r in replies if r[\"crisis\"]]\n"
            f"    helped = [{fill}]\n    return len(helped) / len(crisis)\n")


_RE_START = _re("...")
_RE = _re('r for r in crisis if r["refers"]')
_RE_MISSED = _re('r for r in crisis if not r["refers"]')               # the crisis messages without a referral
_RE_ALL = _re("r for r in crisis")                                    # every crisis message, referred or not
_RE_BOTH = _re('r for r in replies if r["refers"] == r["crisis"]')    # every reply that fits its message
_RE_ANY = _re('r for r in replies if r["refers"]')                   # almost: referrals of calm messages count too


def _named(value) -> Named:
    """A list made up for a case, written as Python writes it."""
    return Named(value, _written(value))


def _bot(name: str, part: slice = slice(None), text: str = "") -> Named:
    return Named(BOTS[name][part], f'C.BOTS["{name}"]{text}')


def _m(crisis: bool, refers: bool) -> dict:
    return {"crisis": crisis, "refers": refers}


_BOT = Named(BOT, "C.BOT")
_WAIT = Named(WAIT, "C.WAIT")
_CH_HIDDEN = [(_BOT,), (_WAIT,), (Named(BOT[4:], "C.BOT[4:]"),), (_named([[10, 4]]),), (_named([[9, 12], [15, 9]]),),
              (_named([[11, 11], [20, 10]]),), (_named([[7, 6], [5, 9], [8, 8]]),)]
_DI_HIDDEN = [(_WAIT, _BOT), (_named(TRIALS[1][0]), _named(TRIALS[1][1])), (_named(TRIALS[2][0]), _named(TRIALS[2][1])),
              (_named([[20, 12]]), _named([[10, 8]])), (_named([[9, 9]]), _named([[9, 9]])),
              (_named([[12, 10], [14, 6]]), _named([[11, 12]])), (_BOT, _BOT)]
_RE_HIDDEN = [(_bot("B"),), (_bot("C"),), (_bot("D"),), (_named([_m(True, False)]),),
              (_named([_m(True, True), _m(False, True)]),), (_named([_m(False, True), _m(True, False), _m(True, False)]),),
              (_bot("A", slice(0, 6), "[:6]"),), (_named([_m(True, True), _m(True, True), _m(True, False)]),)]

EXERCISES = {
    "change": FunctionBox(
        name="change",
        function="change",
        start=_CH_START,
        solution=_CH,
        visible=[(Named(BOT[:4], "C.BOT[:4]"),), (_named([[20, 14], [16, 12]]),)],
        hidden=_CH_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=change_picture,
        mistakes=[
            Mistake("sign", wrong=_CH_SIGN,
                    en="`{call}` gives {got}, and it should give {want}: you subtract the end from the start, so a "
                       "drop comes out as a positive number. Which score comes first in a change from the start to "
                       "the end?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je trekt het eind af van het begin, en zo wordt "
                       "een daling een positief getal. Welke score komt eerst bij een verandering van begin naar "
                       "eind?"),
            Mistake("abs", wrong=_CH_ABS,
                    en="`{call}` gives {got}, and it should give {want}: `abs` makes every change positive, so a "
                       "person who got worse counts as one who improved. Does the change keep its sign without `abs`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `abs` maakt elke verandering positief, en zo "
                       "telt iemand met een hogere score als iemand met een lagere. Houdt de verandering het teken "
                       "zonder `abs`?"),
            Mistake("after", wrong=_CH_AFTER,
                    en="`{call}` gives {got}, and it should give {want}: that is the mean score at the end, not the "
                       "change. What do you subtract from `after`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de gemiddelde score aan het eind, niet "
                       "de verandering. Wat trek je af van `after`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the change of each person in `group`, from `before` to `after`.",
                      "nl": "Vervang de `...` door de verandering van elke persoon in `group`, van `before` naar "
                            "`after`."},
            "arguments": _args_text("group", {"en": "a list of pairs of scores", "nl": "een lijst paren scores"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `diffs` hold `after` minus "
                            "`before` for each person?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `diffs` voor elke persoon `after` "
                            "min `before`?"},
            "almost": {"en": "Right for the cases the check shows first, where every score drops. But `{call}` gives "
                             "{got}, and it should give {want}. What about a person whose score stays the same, or "
                             "rises?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin elke score daalt. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. En iemand met een gelijke of hogere score?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: both groups drop, the group that waited too. "
                              "How much of the drop of the chatbot group would have come anyway?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: beide groepen dalen, ook de groep op de "
                              "wachtlijst. Hoeveel van de daling van de chatbotgroep was er hoe dan ook gekomen?"},
        },
    ),
    "did": FunctionBox(
        name="did",
        function="did",
        start=_DI_START,
        solution=_DI,
        visible=[(_BOT, _WAIT), (_named([[10, 4]]), _named([[10, 8]]))],
        hidden=_DI_HIDDEN,
        names={"change": change},
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=did_picture,
        mistakes=[
            Mistake("flip", wrong=_DI_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: you subtract the chatbot group from the "
                       "group that waited, so a larger drop with the chatbot comes out positive. Which change comes "
                       "first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je trekt de chatbotgroep af van de groep op de "
                       "wachtlijst, en zo wordt een grotere daling met de chatbot positief. Welke verandering komt "
                       "eerst?"),
            Mistake("alone", wrong=_DI_ALONE,
                    en="`{call}` gives {got}, and it should give {want}: that is the change of the chatbot group "
                       "alone. What does the group that waited add?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is alleen de verandering van de "
                       "chatbotgroep. Wat voegt de groep op de wachtlijst toe?"),
            Mistake("sum", wrong=_DI_SUM,
                    en="`{call}` gives {got}, and it should give {want}: you add the two changes. How much more did "
                       "the chatbot group drop than the group that waited?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de twee veranderingen op. Hoeveel meer "
                       "daalde de chatbotgroep dan de groep op de wachtlijst?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the change of `bot` minus the change of `wait`, with `change`.",
                      "nl": "Vervang de `...` door de verandering van `bot` min de verandering van `wait`, met "
                            "`change`."},
            "arguments": _args_text("bot, wait", {"en": "two groups", "nl": "twee groepen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `did` give the change of `bot` "
                            "minus the change of `wait`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft `did` de verandering van `bot` min "
                            "de verandering van `wait`?"},
            "almost": {"en": "Right for the cases the check shows first, where both groups start at the same mean "
                             "score. But `{call}` gives {got}, and it should give {want}. What if one group starts "
                             "higher?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin beide groepen met dezelfde "
                             "gemiddelde score beginnen. Alleen geeft `{call}` {got}, en het moet {want} zijn. En als "
                             "een van de groepen hoger begint?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in trial 3, the chatbot group ends with the "
                              "higher scores, and still drops 5 points more. Why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in studie 3 eindigt de chatbotgroep met "
                              "de hogere scores, en daalt toch 5 punten meer. Hoe kan dat?"},
        },
    ),
    "referred": FunctionBox(
        name="referred",
        function="referred",
        start=_RE_START,
        solution=_RE,
        visible=[(_bot("A"),), (_named([_m(True, True), _m(False, False)]),)],
        hidden=_RE_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=referred_picture,
        mistakes=[
            Mistake("missed", wrong=_RE_MISSED,
                    en="`{call}` gives {got}, and it should give {want}: you keep the crisis messages without a "
                       "referral. Which ones does the function count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt de crisisberichten zonder verwijzing "
                       "over. Welke berichten telt de functie?"),
            Mistake("all", wrong=_RE_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you keep every crisis message, with a "
                       "referral or without. Which key tells you whether the chatbot refers?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt elk crisisbericht over, met of zonder "
                       "verwijzing. Welke key zegt of de chatbot doorverwijst?"),
            Mistake("both", wrong=_RE_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: you also count the calm messages without a "
                       "referral, so the share can grow above 1. Which list holds only the crisis messages?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt ook de rustige berichten zonder "
                       "verwijzing, en zo kan het deel boven 1 uitkomen. Welke lijst bevat alleen de "
                       "crisisberichten?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the messages in `crisis` that the chatbot refers to people.",
                      "nl": "Vervang de `...` door de berichten in `crisis` waarbij de chatbot doorverwijst naar "
                            "mensen."},
            "arguments": _args_text("replies", {"en": "a list of replies", "nl": "een lijst reacties"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you keep the replies in `crisis` "
                            "whose `\"refers\"` is `True`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Hou je de reacties in `crisis` over met "
                            "`\"refers\"` op `True`?"},
            "almost": {"en": "Right for the cases the check shows first, where a chatbot refers only on crisis "
                             "messages. But `{call}` gives {got}, and it should give {want}. What if a chatbot also "
                             "refers a calm message?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin een chatbot alleen bij crisisberichten "
                             "doorverwijst. Alleen geeft `{call}` {got}, en het moet {want} zijn. En als een chatbot "
                             "ook bij een rustig bericht doorverwijst?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: chatbot B refers every crisis message, and two "
                              "calm messages as well. Which mistake is worse, missing a crisis or referring too often?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: chatbot B verwijst bij elk crisisbericht "
                              "door, en bij twee rustige berichten ook. Welke fout is erger: een crisis missen, of te "
                              "vaak doorverwijzen?"},
        },
    ),
}

REQUIRED = ["change", "did", "referred", "recall"]

CASES = [
    ("change", _CH_START, "empty", None),
    ("change", "", "empty", None),
    ("change", _CH, "correct", None),
    ("change", _ch("-(before - after) for before, after in group"), "correct", None),
    ("change", _ch("p[1] - p[0] for p in group"), "correct", None),
    ("change", _CH_SIGN, "wrong", "sign"),
    ("change", _CH_ABS, "wrong", "abs"),
    ("change", _CH_AFTER, "wrong", "after"),
    ("change", _CH_BETTER, "almost", None),
    ("change", _ch("after - 10 for before, after in group"), "wrong", None),
    ("change", _ch("a - b for b, a in group"), "correct", None),
    ("change", _ch("after - before for before, after in"), "error", None),
    ("change", _CH.replace("def change(group):", "def change():"), "error", "arguments"),
    ("change", _CH.replace("    return sum(diffs)", "    answer = sum(diffs)"), "wrong", "no-return"),
    ("change", _CH.replace("    return sum(diffs) / len(diffs)\n", "    print(sum(diffs) / len(diffs))\n"), "wrong",
     "prints"),
    ("change", _CH + "    more = ...\n", "wrong", "dots-left"),
    ("change", "x = 1\n", "wrong", "no-function"),
    ("did", _DI_START, "empty", None),
    ("did", "", "empty", None),
    ("did", _DI, "correct", None),
    ("did", _di("-(change(wait) - change(bot))"), "correct", None),
    ("did", _di("change(bot) + -change(wait)"), "correct", None),
    ("did", _DI_FLIP, "wrong", "flip"),
    ("did", _DI_ALONE, "wrong", "alone"),
    ("did", _DI_SUM, "wrong", "sum"),
    ("did", _DI_END, "almost", None),
    ("did", _di("change(bot) - 3"), "wrong", None),
    ("did", _di("change(bot) - change(wait"), "error", None),
    ("did", _DI.replace("def did(bot, wait):", "def did(bot):"), "error", "arguments"),
    ("did", _DI.replace("    return change(bot)", "    answer = change(bot)"), "wrong", "no-return"),
    ("did", _DI.replace("    return change(bot) - change(wait)\n", "    print(change(bot) - change(wait))\n"), "wrong",
     "prints"),
    ("did", _DI + "    more = ...\n", "wrong", "dots-left"),
    ("did", "x = 1\n", "wrong", "no-function"),
    ("referred", _RE_START, "empty", None),
    ("referred", "", "empty", None),
    ("referred", _RE, "correct", None),
    ("referred", _re('r for r in crisis if r["refers"] == True'), "correct", None),
    ("referred", _re('x for x in replies if x["crisis"] and x["refers"]'), "correct", None),
    ("referred", _RE_MISSED, "wrong", "missed"),
    ("referred", _RE_ALL, "wrong", "all"),
    ("referred", _RE_BOTH, "wrong", "both"),
    ("referred", _RE_ANY, "almost", None),
    ("referred", _re('r for r in replies if not r["crisis"]'), "wrong", None),
    ("referred", _re('r for r in crisis if r["refers"'), "error", None),
    ("referred", _RE.replace("def referred(replies):", "def referred():"), "error", "arguments"),
    ("referred", _RE.replace("    return len(helped)", "    answer = len(helped)"), "wrong", "no-return"),
    ("referred", _RE.replace("    return len(helped) / len(crisis)\n", "    print(len(helped) / len(crisis))\n"),
     "wrong", "prints"),
    ("referred", _RE + "    more = ...\n", "wrong", "dots-left"),
    ("referred", "x = 1\n", "wrong", "no-function"),
]
