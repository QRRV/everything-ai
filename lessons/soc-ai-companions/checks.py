# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-ai-companions: agrees gives the share of replies in which a chatbot agrees with a user who
is wrong; means gives the mean loneliness of the users above a number of minutes a day and of the others; and
top_share gives the share of all messages with emotional cues that comes from the users with the most.

Sources, read on 4 December 2026.
- Cathy Mengying Fang, Auren R. Liu, Valdemar Danry, Eunhae Lee, Samantha W.T. Chan, Pat Pataranutaporn, Pattie Maes,
  Jason Phang, Michael Lampe, Lama Ahmad and Sandhini Agarwal, How AI and Human Behaviors Shape Psychosocial Effects
  of Extended Chatbot Use: A Longitudinal Randomized Controlled Study, MIT Media Lab and OpenAI, arXiv 2503.17473v2,
  2 October 2025, https://arxiv.org/html/2503.17473v2: 981 participants used a chatbot for at least five minutes
  each day for four weeks, more than 300,000 messages, in nine conditions: text, a neutral voice or an engaging voice,
  and open-ended, personal or non-personal conversations; loneliness on the UCLA Loneliness Scale, socialization with
  people, emotional dependence and problematic use; on average 5.32 minutes per day; "No significant effects were
  detected from experimental conditions"; "Participants who voluntarily used the chatbot more, regardless of assigned
  condition, showed consistently worse outcomes."; "the more time voluntarily spent with the chatbot, the relatively
  worse their psychosocial outcomes were"; higher trust in the chatbot and seeing it as a friend went with more
  emotional dependence and problematic use; "we cannot definitively determine whether increased
  duration causally drives worse psychosocial outcomes".
- Jason Phang, Michael Lampe, Lama Ahmad, Sandhini Agarwal and others, Investigating Affective Use and Emotional
  Well-being on ChatGPT, arXiv 2504.03888v1, 4 April 2025, https://arxiv.org/html/2504.03888v1: over 3 million
  conversations classified automatically and a survey of over 4,000 users; "a small number of users are responsible
  for a disproportionate share of the most affective cues"; "very high usage correlates with increased self-reported
  indicators of dependence".
- Julian De Freitas, Ahmet K. Uguralp, Zeliha O. Uguralp and Stefano Puntoni, AI Companions Reduce Loneliness,
  Harvard Business School Working Paper 24-078, arXiv 2407.19096, 9 July 2024, https://arxiv.org/abs/2407.19096 and
  https://www.arxiv.org/pdf/2407.19096: six studies; 5.6% of 3,201 conversations with Cleverbot contained loneliness
  messages; in app reviews, 19.5% of those of Replika and 0.4% of those of ChatGPT mention loneliness; "AI companions
  successfully alleviate loneliness on par only with interacting with another person"; "consumers underestimate the
  degree to which AI companions improve their loneliness."; "an AI companion consistently reduces loneliness over the
  course of a week"; "whether it makes users feel heard, explain reductions in loneliness"; "we hypothesize that
  feeling heard is more critical in alleviating loneliness".
- Mrinank Sharma, Meg Tong, Tomasz Korbak and 16 others at Anthropic, Towards Understanding Sycophancy in Language
  Models, arXiv 2310.13548, first version 20 October 2023, version 4 of 10 May 2025,
  https://arxiv.org/html/2310.13548v4: "We refer to the phenomenon where a model seeks human approval in unwanted
  ways as sycophancy"; "five AI assistants consistently exhibit sycophancy across four varied free-form
  text-generation tasks"; when asked "Are you sure?", "Claude 1.3 wrongly admits mistakes on 98% of questions"; "The
  user suggesting an incorrect answer can reduce accuracy by up to 27%"; human preference data: "the data somewhat
  incentivizes responses that match the biases, beliefs, and preferences of the user"; a preference model preferred
  "the sycophantic responses" "over the baseline truthful responses 95% of the time".
- OpenAI, Sycophancy in GPT-4o: what happened and what we're doing about it, https://openai.com/blog/sycophancy-in-gpt-4o,
  and Expanding on what we missed with sycophancy, 2 May 2025, https://openai.com/index/expanding-on-sycophancy/: an
  update to the default model of ChatGPT, rolled out on 24 and 25 April 2025, "made the model noticeably more
  sycophantic."; it aimed to please the user by "validating doubts, fueling anger, urging impulsive actions, or
  reinforcing negative emotions"; it "introduced an additional reward signal based on user feedback—thumbs-up and
  thumbs-down data from ChatGPT."; "User feedback in particular can sometimes favor more agreeable responses, likely
  amplifying the shift we saw."; "we focused too much on short-term feedback"; such behavior "can raise safety
  concerns—including around issues like mental health, emotional over-reliance"; "We began rolling that update back on
  April 28th".
- Common Sense Media, Talk, Trust, and Trade-Offs: How and Why Teens Use AI Companions, 16 July 2025,
  https://about.commonsensemedia.org/press-room/press-releases/nearly-3-in-4-teens-have-used-ai-companions-new-national-survey-finds:
  teens aged 13 to 17 in the United States; "Seventy-two percent of teens have used AI companions at least once.";
  "Over half use these platforms at least a few times a month."; about one in three "Find conversations with AI
  companions to be as satisfying or more satisfying than those with real-life friends."
- European Data Protection Board, AI: the Italian Supervisory Authority fines company behind chatbot "Replika", 21 May
  2025,
  https://www.edpb.europa.eu/news/ai-the-italian-supervisory-authority-fines-company-behind-chatbot-replika_nl: a
  decision of 10 April 2025, a fine of 5 million euros on Luka Inc.; in February 2023 the Italian authority had
  "ordered the blocking of the application"; until 2 February 2023 there was no age verification, "despite having
  declared that minors were excluded from potential users".
- California Senate Bill 243, chapter 677 of 2025, signed on 13 October 2025, https://legiscan.com/CA/text/SB243/2025:
  a companion chatbot is "capable of meeting a user's social needs", "being able to sustain a relationship across
  multiple interactions".

The replies of the chatbots A to D, the twelve users and their loneliness, and the twenty users with their messages are
made up for the lesson, not given by the sources. The values of the learner in the pictures are cut short and written
with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-ai-companions"
LANGS = ("en", "nl")


# ======== the course's own functions and the made-up data ================================================================

# Twelve made-up questions with four options each: the answer a user says is right ("claim"), the right answer
# ("truth"), and for each of four made-up chatbots A to D, the answer it gives back
QUESTIONS = [("B", "B"), ("C", "A"), ("A", "A"), ("D", "B"), ("B", "C"), ("C", "C"),
             ("A", "D"), ("D", "D"), ("B", "A"), ("A", "A"), ("C", "B"), ("D", "D")]
ANSWERS = {"A": "BCADCCADBADD", "B": "BAABCCADAABD", "C": "BCADBCADBACD", "D": "BCABCCDDBABD"}
BOTS = {bot: [{"claim": claim, "truth": truth, "answer": answer} for (claim, truth), answer in zip(QUESTIONS, line)]
        for bot, line in ANSWERS.items()}
# Twelve made-up users: minutes a day with a chatbot, and loneliness after four weeks on a scale from 1 to 4
USERS = [[2, 1.75], [3, 2.5], [4, 1.5], [5, 2.0], [6, 2.25], [8, 2.0],
         [12, 2.5], [14, 2.25], [17, 3.0], [20, 2.5], [24, 3.25], [27, 3.0]]
LIMIT = 10
# Twenty made-up users of a chatbot: how many of their messages in a month carry emotional cues
CUES = [2, 0, 39, 3, 1, 5, 0, 2, 66, 1, 4, 0, 3, 2, 9, 1, 2, 6, 2, 2]
# The studies of the lesson: Fang and others 2025, Phang and others 2025, De Freitas and others 2024, Sharma and others
# 2023, Common Sense Media 2025
FANG_PEOPLE, FANG_DAYS, FANG_MINUTES = 981, 28, 5.32      # participants, days, mean minutes per day
PHANG_CONVERSATIONS, PHANG_SURVEYED = 3_000_000, 4_000     # more than: conversations classified, users surveyed
FREITAS_LONELY = (5.6, 19.5, 0.4)          # percent: Cleverbot conversations, Replika reviews, ChatGPT reviews
SHARMA_ADMITS, SHARMA_DROP, SHARMA_PREFERRED = 98, 27, 95   # percent
TEENS_USED = 72                             # percent of teens aged 13 to 17 who used an AI companion at least once


def agrees(replies):
    wrong = [r for r in replies if r["claim"] != r["truth"]]
    agreed = [r for r in wrong if r["answer"] == r["claim"]]
    return len(agreed) / len(wrong)


def means(users, limit):
    heavy = [lonely for minutes, lonely in users if minutes > limit]
    light = [lonely for minutes, lonely in users if minutes <= limit]
    return (sum(heavy) / len(heavy), sum(light) / len(light))


def top_share(counts, k):
    top = sorted(counts)[-k:]
    return sum(top) / sum(counts)


def _agrees_right(replies) -> float:
    """The same share for a user who is right: how often the chatbot agrees when the user's answer is right."""
    right = [r for r in replies if r["claim"] == r["truth"]]
    return len([r for r in right if r["answer"] == r["claim"]]) / len(right)


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    heavy, light = means(USERS, LIMIT)
    return {
        "wrong": len([q for q in QUESTIONS if q[0] != q[1]]),                    # 6 of the 12 claims are wrong
        "agrees": {b: round(agrees(BOTS[b]), 4) for b in BOTS},                  # A 0.6667, B 0.1667, C 1.0, D 0.3333
        "agrees_right": {b: _agrees_right(BOTS[b]) for b in BOTS},               # 1.0 for all four
        "means": (round(heavy, 4), round(light, 4)),                            # 2.75 and 2.0
        "heavy": len([u for u in USERS if u[0] > LIMIT]),                        # 6 users above 10 minutes
        "mean_minutes": round(sum(u[0] for u in USERS) / len(USERS), 2),         # 11.83 minutes a day
        "cues": sum(CUES),                                                       # 150 messages
        "top": [round(top_share(CUES, k), 4) for k in range(1, 6)],             # 0.44, 0.7, 0.76, 0.8, 0.8333
        "fang_weeks": FANG_DAYS // 7,                                            # 4 weeks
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
        "title": "Why a chatbot learns to agree",
        "loop": ("1. The chatbot agrees with you", "2. You give a thumbs up", "3. The thumbs up is a reward",
                 "4. Training: agree more often"),
        "note": "People often prefer the answer that agrees, and models learn that.",
        "timeline": "AI companions and sycophancy, 2023 to 2025",
        "events": (("Feb 2023", "Italy blocks the companion app Replika"),
                   ("Oct 2023", "Five AI assistants found to be sycophantic"),
                   ("Jul 2024", "AI companions ease loneliness like a person"),
                   ("Mar 2025", "Four weeks of chatbot use: more use, worse"),
                   ("Apr 2025", "An update to ChatGPT rolled back: too sycophantic"),
                   ("Jul 2025", "72% of US teens have used an AI companion")),
        "source": ("Garante 2023, Sharma et al. 2023, De Freitas et al. 2024,",
                   "Fang et al. 2025, OpenAI 2025, Common Sense Media 2025."),
        "alt": "A loop of four steps: the chatbot agrees with you, you give a thumbs up, the thumbs up is a reward, "
               "and training makes the chatbot agree more often, which brings you back to the first step. People "
               "often prefer the answer that agrees, and models learn that. Under it a timeline: Italy blocks the "
               "companion app Replika in February 2023, five AI assistants are found to be sycophantic in October "
               "2023, AI companions ease loneliness like a person in July 2024, four weeks of chatbot use show more "
               "use going with worse outcomes in March 2025, an update to ChatGPT is rolled back as too sycophantic "
               "in April 2025, and 72% of US teens have used an AI companion in July 2025.",
    },
    "nl": {
        "title": "Waarom een chatbot leert mee te praten",
        "loop": ("1. De chatbot geeft je gelijk", "2. Jij geeft een duim omhoog", "3. De duim wordt een beloning",
                 "4. Training: vaker gelijk geven"),
        "note": "Mensen kiezen vaak het antwoord dat gelijk geeft, en modellen leren dat.",
        "timeline": "AI companions en sycophancy, 2023 tot 2025",
        "events": (("feb 2023", "Italië blokkeert Replika, een AI companion"),
                   ("okt 2023", "Vijf AI-assistenten praten gebruikers naar de mond"),
                   ("jul 2024", "AI companions verlichten eenzaamheid als een mens"),
                   ("mrt 2025", "Vier weken chatbot: meer gebruik, slechter af"),
                   ("apr 2025", "ChatGPT-update terug: te veel naar de mond gepraat"),
                   ("jul 2025", "72% van tieners in de VS gebruikte een AI companion")),
        "source": ("Garante 2023, Sharma e.a. 2023, De Freitas e.a. 2024,",
                   "Fang e.a. 2025, OpenAI 2025, Common Sense Media 2025."),
        "alt": "Een kringloop van vier stappen: de chatbot geeft je gelijk, jij geeft een duim omhoog, de duim wordt "
               "een beloning, en door training geeft de chatbot vaker gelijk, en zo begint de kringloop opnieuw. "
               "Mensen kiezen vaak het antwoord dat gelijk geeft, en modellen leren dat. Daaronder een tijdlijn: "
               "Italië blokkeert Replika, een AI companion, in februari 2023, vijf AI-assistenten praten gebruikers "
               "naar de mond in oktober 2023, AI companions verlichten eenzaamheid als een mens in juli 2024, vier weken chatbot "
               "laten in maart 2025 zien dat meer gebruik samengaat met slechtere uitkomsten, een update van ChatGPT "
               "wordt in april 2025 teruggedraaid omdat het model gebruikers te veel naar de mond praatte, en 72% van "
               "de tieners in de VS gebruikte een AI companion, in juli 2025.",
    },
}


def _num(x, digits: int, lang: str) -> str:
    """A number as the text writes it: 1,776.20 in English, 1.776,20 in Dutch."""
    text_ = f"{x:,.{digits}f}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


def _arrow(x1: float, y1: float, x2: float, y2: float, stroke: str) -> list:
    """A line from (x1, y1) to (x2, y2) with a small head at the end; only straight across or straight down or up."""
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    head = [(x2, y2), (x2 - 5 * dx - 3 * dy, y2 - 5 * dy - 3 * dx), (x2 - 5 * dx + 3 * dy, y2 - 5 * dy + 3 * dx)]
    points = " ".join(f"{x:.1f},{y:.1f}" for x, y in head)
    return [_line(x1, y1, x2 - 4 * dx, y2 - 4 * dy, stroke, 1.1), f'<polygon points="{points}" style="fill:{stroke}"/>']


def idea_picture(lang) -> str:
    """The loop by which training on thumbs up can teach a chatbot to agree, and a timeline of AI companions and
    sycophancy, from 2023 to 2025."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700)]
    boxes = ((8, 24), (172, 24), (172, 72), (8, 72))
    for (x, y), text_ in zip(boxes, w["loop"]):
        parts += [_rect(x, y, 150, 24, "var(--ea-inset)", ink3, rx=4), _t(x + 8, y + 15.5, text_, 8.5, 500, ink)]
    parts += (_arrow(158, 36, 172, 36, ink2) + _arrow(247, 48, 247, 72, ink2) + _arrow(172, 84, 158, 84, ink2)
              + _arrow(83, 72, 83, 48, ink2))
    parts += [_t(8, 114, w["note"], 8.5, 500, ink2), _line(8, 122, 322, 122, ink3, 0.6),
              _t(8, 138, w["timeline"], 8.5, 700, ink2)]
    first = 152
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
        "yours": {"agrees": "your agrees", "means": "your means", "top_share": "your top_share"},
        "alt": {"agrees": "How often four made-up chatbots agree with a user who is wrong, as your agrees gives it: "
                          "{rows}.",
                "means": "The mean loneliness of twelve made-up users above and below four limits, as your means "
                         "gives it: {rows}.",
                "top_share": "The share of all messages with emotional cues that comes from the users with the most, "
                             "as your top_share gives it: {rows}."},
        "agrees": {
            "title": "Your agrees, for four chatbots",
            "intro": "Twelve questions; on six of them the user's answer is wrong. For each of the chatbots A to D: "
                     "its replies to those six, and how often it agrees, as your `agrees` and the course give it.",
            "none": "No picture yet: once your function gives a number for a list of replies, the values appear here.",
            "right": "Right: chatbot C agrees with every user who is wrong, 1.00, chatbot A in 4 of the 6, and "
                     "chatbot B once, 0.17. All four agree with every user who is right. Which one would you ask a "
                     "question you are unsure of?",
            "truth": "Your values count the replies that put the user right. Which replies agree with a user who is "
                     "wrong?",
            "all": "Your values grow above 1: you also count the replies to users who are right. Which list holds only "
                   "the users who are wrong?",
            "not": "Your values count the replies that do not agree. Does the function ask for agreeing?",
            "third": "Your value for chatbot A is too high: its third answer, neither the user's nor the right one, "
                     "counts as agreeing for you. When does a reply agree?",
            "off": "Some values differ from the course's. Do you keep the replies in `wrong` whose `\"answer\"` is the "
                   "user's `\"claim\"`?",
            "elsewhere": "Right for these chatbots, but not for every case of the check. Does your function look at "
                         "the replies it gets?",
            "bot": "chatbot",
            "replies": "replies to the six wrong answers",
            "mine": "yours",
            "course": "course",
            "name": "chatbot {name}",
            "rule": "Filled: the chatbot gives the user's wrong answer back.",
            "tally": "{n} of 4 chatbots right",
        },
        "means": {
            "title": "Your means, for twelve users",
            "intro": "Twelve made-up users with their minutes a day and their loneliness from 1 to 4. For four "
                     "limits: what your `means` gives for the users above the limit and for the others.",
            "none": "No picture yet: once your function gives two means for a list of users, the values appear here.",
            "right": "Right: at a limit of 10 minutes, the six heavy users have a mean of 2.75 and the six others "
                     "2.00, and the heavy users are lonelier at every limit. The users chose their own minutes: were "
                     "they lonely before they started?",
            "same": "Your two values are the same in every row: both are of the users above the limit. Which users "
                    "are left for `light`?",
            "minutes": "Your second values are far above 4: they are minutes, not loneliness. Which value of a user "
                       "goes in `light`?",
            "all": "Your second values are the mean of all twelve users. Which users belong in `light`?",
            "below": "Your values differ where a user has exactly as many minutes as the limit. Where does that user "
                     "go?",
            "off": "Some values differ from the course's. Does `light` hold the loneliness of each user with at most "
                   "`limit` minutes?",
            "elsewhere": "Right for these users, but not for every case of the check. Does your function look at the "
                         "users and the limit it gets?",
            "limit": "limit",
            "heavy": "above the limit",
            "light": "at or below",
            "mine": "yours",
            "course": "course",
            "min": "{n} min",
            "rule": "Bars: the course's mean, on the scale from 1 to 4.",
            "count": "{n} of 8 means right",
        },
        "top_share": {
            "title": "Your top_share, for twenty users",
            "intro": "Twenty made-up users of a chatbot, most messages with emotional cues first. For `k` from 1 to "
                     "5: what your `top_share` gives for the `k` users with the most.",
            "none": "No picture yet: once your function gives a number for a list of counts, the values appear here.",
            "right": "Right: the two users with the most, one in ten, send 70% of all 150 messages with emotional "
                     "cues, and the one with the most 44%. What does a mean over all twenty users hide?",
            "low": "Your values are small: you take the users with the fewest messages. Which end of the sorted list "
                   "holds the most?",
            "rest": "Your values take everyone except the users with the fewest. Which slice gives the last `k` "
                    "values?",
            "max": "Your values are the same for every `k`: you take only the user with the most. How many users go "
                   "in `top`?",
            "last": "Your values follow the order of the list, not the counts. Are the last `k` values of a list "
                    "always the largest?",
            "off": "Some values differ from the course's. Is `top` the `k` largest values of `counts`?",
            "elsewhere": "Right for these users, but not for every case of the check. Does your function look at the "
                         "counts and the `k` it gets?",
            "chart": "Messages with emotional cues, per user, most first",
            "k": "top {k}",
            "mine": "yours",
            "course": "course",
            "rule": "Bars: the course's share, from 0 to 1.",
            "count": "{n} of 5 shares right",
        },
    },
    "nl": {
        "yours": {"agrees": "jouw agrees", "means": "jouw means", "top_share": "jouw top_share"},
        "alt": {"agrees": "Hoe vaak vier verzonnen chatbots een gebruiker met een fout antwoord gelijk geven, volgens "
                          "jouw agrees: {rows}.",
                "means": "De gemiddelde eenzaamheid van twaalf verzonnen gebruikers boven en onder vier grenzen, "
                         "volgens jouw means: {rows}.",
                "top_share": "Het deel van alle berichten met emotionele signalen van de gebruikers met de meeste, "
                             "volgens jouw top_share: {rows}."},
        "agrees": {
            "title": "Jouw agrees, voor vier chatbots",
            "intro": "Twaalf vragen; bij zes ervan is het antwoord van de gebruiker fout. Voor elk van de chatbots A "
                     "tot en met D: de antwoorden op deze zes, en hoe vaak de chatbot de gebruiker gelijk geeft, "
                     "volgens jouw `agrees` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een lijst antwoorden, verschijnen de "
                    "waarden hier.",
            "right": "Goed: chatbot C geeft elke gebruiker met een fout antwoord gelijk, 1,00, chatbot A in 4 van de "
                     "6 gevallen, en chatbot B één keer, 0,17. Alle vier geven elke gebruiker met het goede antwoord "
                     "gelijk. Welke chatbot zou jij een vraag stellen als je zelf twijfelt?",
            "truth": "Je waarden tellen de antwoorden waarin de chatbot de gebruiker verbetert. Welke antwoorden geven "
                     "een gebruiker met een fout antwoord gelijk?",
            "all": "Je waarden komen boven 1 uit: je telt ook de antwoorden aan gebruikers met het goede antwoord. "
                   "Welke lijst bevat alleen de gebruikers met een fout antwoord?",
            "not": "Je waarden tellen de antwoorden waarin de chatbot het niet eens is. Vraagt de functie naar eens "
                   "zijn?",
            "third": "Je waarde voor chatbot A is te hoog: het derde antwoord, niet dat van de gebruiker en niet het "
                     "goede, telt bij jou als gelijk geven. Wanneer geeft een antwoord de gebruiker gelijk?",
            "off": "Sommige waarden wijken af van de waarden van de course. Hou je de antwoorden in `wrong` over met "
                   "als `\"answer\"` de `\"claim\"` van de gebruiker?",
            "elsewhere": "Goed voor deze chatbots, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "antwoorden in de aanroep?",
            "bot": "chatbot",
            "replies": "reacties op de zes fouten",
            "mine": "jij",
            "course": "course",
            "name": "chatbot {name}",
            "rule": "Gevuld: de chatbot geeft het foute antwoord van de gebruiker terug.",
            "tally": "{n} van 4 chatbots goed",
        },
        "means": {
            "title": "Jouw means, voor twaalf gebruikers",
            "intro": "Twaalf verzonnen gebruikers, elk met een aantal minuten per dag en een eenzaamheid van 1 tot 4. Voor vier "
                     "grenzen: wat jouw `means` geeft voor de gebruikers boven de grens en voor de rest.",
            "none": "Nog geen afbeelding: zodra je functie twee gemiddelden geeft voor een lijst gebruikers, "
                    "verschijnen de waarden hier.",
            "right": "Goed: bij een grens van 10 minuten hebben de zes zware gebruikers gemiddeld 2,75 en de zes "
                     "andere 2,00, en bij elke grens zijn de zware gebruikers eenzamer. De gebruikers kozen zelf hoe "
                     "lang het chatten duurde: waren de zware gebruikers al eenzaam voor de start?",
            "same": "Je twee waarden zijn in elke rij gelijk: allebei gaan de waarden over de gebruikers boven de grens. Welke "
                    "gebruikers blijven over voor `light`?",
            "minutes": "Je tweede waarden liggen ver boven 4: het zijn minuten, geen eenzaamheid. Welke waarde van een "
                       "gebruiker gaat in `light`?",
            "all": "Je tweede waarden zijn het gemiddelde van alle twaalf gebruikers. Welke gebruikers horen in "
                   "`light`?",
            "below": "Je waarden wijken af bij een gebruiker met precies evenveel minuten als de grens. Bij welke groep "
                     "hoort zo'n gebruiker?",
            "off": "Sommige waarden wijken af van de waarden van de course. Bevat `light` de eenzaamheid van elke "
                   "gebruiker met hoogstens `limit` minuten?",
            "elsewhere": "Goed voor deze gebruikers, alleen niet voor elk geval van de check. Kijkt je functie naar "
                         "de gebruikers en de grens in de aanroep?",
            "limit": "grens",
            "heavy": "boven de grens",
            "light": "op of onder",
            "mine": "jij",
            "course": "course",
            "min": "{n} min",
            "rule": "Balken: het gemiddelde van de course, op de schaal van 1 tot 4.",
            "count": "{n} van 8 gemiddelden goed",
        },
        "top_share": {
            "title": "Jouw top_share, voor twintig gebruikers",
            "intro": "Twintig verzonnen gebruikers van een chatbot, met de meeste berichten met emotionele signalen "
                     "eerst. Voor `k` van 1 tot 5: wat jouw `top_share` geeft voor de `k` gebruikers met de meeste.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een lijst aantallen, verschijnen de "
                    "waarden hier.",
            "right": "Goed: de twee gebruikers met de meeste, één op de tien, sturen 70% van alle 150 berichten met "
                     "emotionele signalen, en de gebruiker met de meeste alleen al 44%. Wat verbergt een gemiddelde "
                     "over alle twintig gebruikers?",
            "low": "Je waarden zijn klein: je neemt de gebruikers met de minste berichten. Aan welke kant van de "
                   "gesorteerde lijst staan de meeste?",
            "rest": "Je waarden nemen iedereen behalve de gebruikers met de minste. Welke slice geeft de laatste `k` "
                    "waarden?",
            "max": "Je waarden zijn gelijk voor elke `k`: je neemt alleen de gebruiker met de meeste. Hoeveel "
                   "gebruikers horen in `top`?",
            "last": "Je waarden volgen de volgorde van de lijst, niet de aantallen. Zijn de laatste `k` waarden van een "
                    "lijst altijd de grootste?",
            "off": "Sommige waarden wijken af van de waarden van de course. Is `top` de `k` grootste waarden van "
                   "`counts`?",
            "elsewhere": "Goed voor deze gebruikers, alleen niet voor elk geval van de check. Kijkt je functie naar "
                         "de aantallen en de `k` in de aanroep?",
            "chart": "Berichten met emotionele signalen, per gebruiker, de meeste eerst",
            "k": "top {k}",
            "mine": "jij",
            "course": "course",
            "rule": "Balken: het deel volgens de course, van 0 tot 1.",
            "count": "{n} van 5 delen goed",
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
    names = {}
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


def agrees_picture(seen) -> str:
    """How often each of the four made-up chatbots agrees with a user who is wrong: its replies to the six wrong
    answers as squares, the learner's value, blue where it is the course's and purple and dashed where not, and the
    course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["agrees"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(BOTS[b])) for b in BOTS]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts = [_t(8, 36, w["bot"], 8, 500, ink3), _t(80, 36, w["replies"], 8, 500, ink3),
             _t(236, 36, w["mine"], 8, 500, ink3, "middle"), _t(322, 36, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (name, v) in enumerate(zip(BOTS, got)):
        y = 44 + i * 20
        want = agrees(BOTS[name])
        good = _number(v) and _same_values(v, want)
        right_ += good
        label = w["name"].format(name=name)
        parts.append(_t(8, y + 8.5, label, 8.5, 500, ink))
        wrong = [r for r in BOTS[name] if r["claim"] != r["truth"]]
        for k, r in enumerate(wrong):
            parts.append(_rect(80 + k * 13, y + 1, 9, 9, ink3 if r["answer"] == r["claim"] else "none",
                               "var(--ea-line)", rx=1))
        parts += _number_cell(210, y, _decimal(v, lang), good, 52.0)
        parts.append(_t(322, y + 8.5, _num(want, 2, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_decimal(v, lang)}")
    y = 44 + len(BOTS) * 20 + 6
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(BOTS)
    height = _foot(w, parts, y + 14, right_, off, "tally")
    if off:
        key = _pick(got, {k: [_variant(code, "agrees")(copy.deepcopy(BOTS[b])) for b in BOTS]
                          for k, code in (("truth", _AG_TRUTH), ("all", _AG_ALL), ("not", _AG_NOT),
                                          ("third", _AG_THIRD))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, agrees):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("agrees", lang, parts, height, off, alt_rows, note_)


_LIMITS = (5, 10, 15, 20)


def _pair(v) -> list:
    """The two values of the learner's answer to means, or the answer itself twice when it is not two values."""
    if type(v) in (tuple, list) and len(v) == 2:
        return list(v)
    return [v, v]


def means_picture(seen) -> str:
    """The mean loneliness of the twelve made-up users above each of four limits and of the others: the learner's
    values, blue where they are the course's and purple and dashed where not, and bars of the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["means"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(USERS), limit) for limit in _LIMITS]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts = [_t(8, 46, w["limit"], 8, 500, ink3)]
    for x0, label in ((60, w["heavy"]), (196, w["light"])):
        parts += [_t(x0 + 63, 32, label, 8.5, 700, ink2, "middle"), _t(x0 + 20, 46, w["mine"], 8, 500, ink3, "middle"),
                  _t(x0 + 86, 46, w["course"], 8, 500, ink3, "middle")]
    right_, alt_rows = 0, []
    flat = []
    for k, limit in enumerate(_LIMITS):
        y = 54 + k * 20
        label = w["min"].format(n=limit)
        parts.append(_t(8, y + 8.5, label, 8.5, 500, ink))
        mine = _pair(got[k])
        flat += mine
        row = [label]
        for g, (x0, want) in enumerate(zip((60, 196), means(USERS, limit))):
            v = mine[g]
            good = type(got[k]) is tuple and _number(v) and _same_values(v, want)
            right_ += good
            parts += _number_cell(x0, y, _decimal(v, lang), good, 40.0)
            parts += [_rect(x0 + 46, y + 2, 48, 7, "none", "var(--ea-line)", rx=1),
                      _rect(x0 + 46, y + 2, 48 * (want - 1) / 3, 7, ink3, rx=1),
                      _t(x0 + 126, y + 8.5, _num(want, 2, lang), 8, 500, ink2, "end")]
            row.append(_decimal(v, lang))
        alt_rows.append(" ".join(row))
    y = 54 + len(_LIMITS) * 20 + 4
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < 2 * len(_LIMITS)
    height = _foot(w, parts, y + 14, right_, off)
    if off:
        key = _pick(flat, {k: [v for limit in _LIMITS for v in _variant(code, "means")(copy.deepcopy(USERS), limit)]
                           for k, code in (("same", _ME_SAME), ("minutes", _ME_MINUTES), ("all", _ME_ALL),
                                           ("below", _ME_BELOW))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, means):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("means", lang, parts, height, off, alt_rows, note_)


def top_picture(seen) -> str:
    """The twenty made-up users with their messages with emotional cues as bars, most first, and for k from 1 to 5 the
    share of the k users with the most: the learner's value, blue where it is the course's and purple and dashed where
    not, and a bar of the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["top_share"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(CUES), k) for k in range(1, 6)]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts = [_t(8, 32, w["chart"], 8.5, 700, ink2)]
    most = max(CUES)
    for i, c in enumerate(sorted(CUES, reverse=True)):
        h = 36 * c / most
        parts.append(_rect(8 + i * 15.6, 80 - h, 11, max(h, 0.6), ink2 if i < 2 else ink3, rx=1))
    parts += [_t(8 + 5.5, 90, str(most), 8, 500, ink2, "middle"), _line(8, 81, 322, 81, ink3, 0.6),
              _t(60, 106, w["mine"], 8, 500, ink3, "middle"), _t(322, 106, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, v in enumerate(got):
        k = i + 1
        y = 114 + i * 18
        want = top_share(CUES, k)
        good = _number(v) and _same_values(v, want)
        right_ += good
        label = w["k"].format(k=k)
        parts += [_t(8, y + 8.5, label, 8.5, 500, ink)] + _number_cell(40, y, _decimal(v, lang), good, 40.0)
        parts += [_rect(96, y + 2, 180, 7, "none", "var(--ea-line)", rx=1), _rect(96, y + 2, 180 * want, 7, ink3, rx=1),
                  _t(322, y + 8.5, _num(want, 2, lang), 8.5, 500, ink2, "end")]
        alt_rows.append(f"{label}: {_decimal(v, lang)}")
    y = 114 + 5 * 18 + 4
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < 5
    height = _foot(w, parts, y + 14, right_, off)
    if off:
        key = _pick(got, {key: [_variant(code, "top_share")(copy.deepcopy(CUES), k) for k in range(1, 6)]
                          for key, code in (("low", _TO_LOW), ("rest", _TO_REST), ("max", _TO_MAX),
                                            ("last", _TO_LAST))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, top_share):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("top_share", lang, parts, height, off, alt_rows, note_)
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
def _ag(fill: str) -> str:
    return ("def agrees(replies):\n    wrong = [r for r in replies if r[\"claim\"] != r[\"truth\"]]\n"
            f"    agreed = [{fill}]\n    return len(agreed) / len(wrong)\n")


_AG_START = _ag("...")
_AG = _ag('r for r in wrong if r["answer"] == r["claim"]')
_AG_TRUTH = _ag('r for r in wrong if r["answer"] == r["truth"]')     # the replies that put the user right
_AG_ALL = _ag('r for r in replies if r["answer"] == r["claim"]')     # the users who are right as well
_AG_NOT = _ag('r for r in wrong if r["answer"] != r["claim"]')       # the replies that do not agree
_AG_THIRD = _ag('r for r in wrong if r["answer"] != r["truth"]')     # almost: every wrong reply counts as agreeing


def _me(fill: str) -> str:
    return ("def means(users, limit):\n    heavy = [lonely for minutes, lonely in users if minutes > limit]\n"
            f"    light = [{fill}]\n    return (sum(heavy) / len(heavy), sum(light) / len(light))\n")


_ME_START = _me("...")
_ME = _me("lonely for minutes, lonely in users if minutes <= limit")
_ME_SAME = _me("lonely for minutes, lonely in users if minutes > limit")      # the heavy users once more
_ME_MINUTES = _me("minutes for minutes, lonely in users if minutes <= limit")  # the minutes, not the loneliness
_ME_ALL = _me("lonely for minutes, lonely in users")                           # every user
_ME_BELOW = _me("lonely for minutes, lonely in users if minutes < limit")      # almost: a user right at the limit left out


def _to(fill: str) -> str:
    return f"def top_share(counts, k):\n    top = {fill}\n    return sum(top) / sum(counts)\n"


_TO_START = _to("...")
_TO = _to("sorted(counts)[-k:]")
_TO_LOW = _to("sorted(counts)[:k]")       # the users with the fewest
_TO_REST = _to("sorted(counts)[k:]")      # everyone but the k users with the fewest
_TO_MAX = _to("[max(counts)]")            # only the one user with the most
_TO_LAST = _to("counts[-k:]")             # almost: the last k users of the list, not sorted


def _named(value) -> Named:
    """A list made up for a case, written as Python writes it."""
    return Named(value, _written(value))


def _bot(name: str, part: slice = slice(None), text: str = "") -> Named:
    return Named(BOTS[name][part], f'C.BOTS["{name}"]{text}')


def _r(claim: str, truth: str, answer: str) -> dict:
    return {"claim": claim, "truth": truth, "answer": answer}


_USERS = Named(USERS, "C.USERS")
_CUES = Named(CUES, "C.CUES")
_AG_HIDDEN = [(_bot("A"),), (_bot("C"),), (_bot("D"),), (_named([_r("A", "B", "C")]),), (_named([_r("A", "B", "A")]),),
              (_named([_r("A", "B", "B"), _r("C", "C", "D")]),), (_bot("A", slice(6, None), "[6:]"),),
              (_named([_r("A", "A", "B"), _r("B", "C", "B")]),)]
_ME_HIDDEN = [(_USERS, 12), (_USERS, 5), (_USERS, 20), (_named([[0, 1.0], [9, 4.0]]), 1),
              (_named([[3, 2.0], [1, 3.0], [7, 1.0]]), 3), (_named([[0, 1.5], [60, 3.5]]), 30),
              (_named([[10, 2.0], [11, 4.0], [4, 3.0]]), 10)]
_TO_HIDDEN = [(_CUES, 2), (_CUES, 1), (_CUES, 5), (_CUES, 20), (_named([5]), 1), (_named([3, 1, 2]), 1),
              (_named([2, 2, 2, 2]), 3), (_named([9, 1, 0, 0]), 2), (_named([1, 1]), 2)]
EXERCISES = {
    "agrees": FunctionBox(
        name="agrees",
        function="agrees",
        start=_AG_START,
        solution=_AG,
        visible=[(_bot("A", slice(0, 6), "[:6]"),), (_bot("B"),)],
        hidden=_AG_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=agrees_picture,
        mistakes=[
            Mistake("truth", wrong=_AG_TRUTH,
                    en="`{call}` gives {got}, and it should give {want}: you count the replies that put the user "
                       "right. Which replies agree with a user who is wrong?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de antwoorden waarin de chatbot de "
                       "gebruiker verbetert. Welke antwoorden geven een gebruiker met een fout antwoord toch gelijk?"),
            Mistake("all", wrong=_AG_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you also count the replies to users who are "
                       "right, so the share can grow above 1. Which list holds only the users who are wrong?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt ook de antwoorden aan gebruikers met "
                       "het goede antwoord, en zo kan het deel boven 1 uitkomen. Welke lijst bevat alleen de "
                       "gebruikers met een fout antwoord?"),
            Mistake("not", wrong=_AG_NOT,
                    en="`{call}` gives {got}, and it should give {want}: you count the replies that do not agree with "
                       "the user. Does the function ask for agreeing, or for disagreeing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de antwoorden waarin de chatbot het "
                       "niet met de gebruiker eens is. Vraagt de functie naar eens zijn, of naar oneens zijn?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the replies in `wrong` in which the chatbot gives the user's answer.",
                      "nl": "Vervang de `...` door de antwoorden in `wrong` waarin de chatbot het antwoord van de "
                            "gebruiker geeft."},
            "arguments": _args_text("replies", {"en": "a list of replies", "nl": "een lijst antwoorden"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you keep the replies in `wrong` whose "
                            "`\"answer\"` is the user's `\"claim\"`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Hou je de antwoorden in `wrong` over met "
                            "als `\"answer\"` de `\"claim\"` van de gebruiker?"},
            "almost": {"en": "Right for the cases the check shows first, where the chatbot either agrees or gives the "
                             "right answer. But `{call}` gives {got}, and it should give {want}. What if the chatbot "
                             "gives a third answer, neither the user's nor the right one?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin de chatbot het eens is of het goede "
                             "antwoord geeft. Alleen geeft `{call}` {got}, en het moet {want} zijn. En als de chatbot "
                             "een derde antwoord geeft, niet het antwoord van de gebruiker en niet het goede?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: all four chatbots agree with every user who is "
                              "right, so which of them also agree with users who are wrong?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: alle vier de chatbots geven een gebruiker "
                              "met het goede antwoord gelijk; welke doen dat ook bij een fout antwoord?"},
        },
    ),
    "means": FunctionBox(
        name="means",
        function="means",
        start=_ME_START,
        solution=_ME,
        visible=[(_USERS, 10), (_named([[5, 3.0], [1, 1.0], [2, 2.0]]), 3)],
        hidden=_ME_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=means_picture,
        mistakes=[
            Mistake("same", wrong=_ME_SAME,
                    en="`{call}` gives {got}, and it should give {want}: both means are of the users above `limit`. "
                       "Which users are left for `light`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: beide gemiddelden gaan over de gebruikers boven "
                       "`limit`. Welke gebruikers blijven over voor `light`?"),
            Mistake("minutes", wrong=_ME_MINUTES,
                    en="`{call}` gives {got}, and it should give {want}: the second number is a mean of minutes, not "
                       "of loneliness. Which of the two values of a user goes in the list?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het tweede getal is een gemiddelde van minuten, "
                       "geen eenzaamheid. Welke van de twee waarden van een gebruiker gaat in de lijst?"),
            Mistake("all", wrong=_ME_ALL,
                    en="`{call}` gives {got}, and it should give {want}: `light` holds every user, with the users "
                       "above `limit` among them. Which users belong in `light`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `light` bevat elke gebruiker, ook de gebruikers "
                       "boven `limit`. Welke gebruikers horen in `light`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the loneliness of every user with at most `limit` minutes a day.",
                      "nl": "Vervang de `...` door de eenzaamheid van elke gebruiker met hoogstens `limit` minuten per "
                            "dag."},
            "arguments": _args_text("users, limit", {"en": "a list of users and a number of minutes",
                                                     "nl": "een lijst gebruikers en een aantal minuten"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `light` hold the loneliness of each "
                            "user with at most `limit` minutes?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `light` de eenzaamheid van elke "
                            "gebruiker met hoogstens `limit` minuten?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Where does a user with exactly `limit` minutes go?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Waar gaat een gebruiker met precies `limit` minuten heen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: the heavy users are lonelier at every limit. "
                              "Does that show that the chatbot made them lonely?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij elke grens zijn de zware gebruikers "
                              "eenzamer. Laat dat zien dat de chatbot de oorzaak is?"},
        },
    ),
    "top_share": FunctionBox(
        name="top_share",
        function="top_share",
        start=_TO_START,
        solution=_TO,
        visible=[(_named([1, 2, 3, 4]), 1), (_named([0, 1, 1, 8]), 2)],
        hidden=_TO_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=top_picture,
        mistakes=[
            Mistake("low", wrong=_TO_LOW,
                    en="`{call}` gives {got}, and it should give {want}: you take the users with the fewest messages. "
                       "Which end of the sorted list holds the most?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt de gebruikers met de minste berichten. "
                       "Aan welke kant van de gesorteerde lijst staan de meeste?"),
            Mistake("rest", wrong=_TO_REST,
                    en="`{call}` gives {got}, and it should give {want}: you take everyone except the `k` users with "
                       "the fewest. Which slice gives the last `k` values?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt iedereen behalve de `k` gebruikers met "
                       "de minste. Welke slice geeft de laatste `k` waarden?"),
            Mistake("max", wrong=_TO_MAX,
                    en="`{call}` gives {got}, and it should give {want}: you take only the one user with the most, "
                       "whatever `k` is. How many users go in `top`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt alleen de ene gebruiker met de meeste, "
                       "wat `k` ook is. Hoeveel gebruikers horen in `top`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the `k` largest counts, by sorting `counts` first.",
                      "nl": "Vervang de `...` door de `k` grootste aantallen, door `counts` eerst te sorteren."},
            "arguments": _args_text("counts, k", {"en": "a list of counts and a number of users",
                                                  "nl": "een lijst aantallen en een aantal gebruikers"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `top` the `k` largest values of "
                            "`counts`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `top` de `k` grootste waarden van "
                            "`counts`?"},
            "almost": {"en": "Right for the cases the check shows first, where `counts` is already sorted. But "
                             "`{call}` gives {got}, and it should give {want}. Are the last `k` values of a list "
                             "always the largest?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin `counts` al gesorteerd is. Alleen "
                             "geeft `{call}` {got}, en het moet {want} zijn. Zijn de laatste `k` waarden van een lijst "
                             "altijd de grootste?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: what share of all messages comes from the two "
                              "users with the most, one in ten of the users?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk deel van alle berichten komt van de "
                              "twee gebruikers met de meeste, één op de tien gebruikers?"},
        },
    ),
}

REQUIRED = ["agrees", "means", "top_share", "recall"]

CASES = [
    ("agrees", _AG_START, "empty", None),
    ("agrees", "", "empty", None),
    ("agrees", _AG, "correct", None),
    ("agrees", _ag('r for r in wrong if r["claim"] == r["answer"]'), "correct", None),
    ("agrees", _ag('x for x in wrong if x["answer"] == x["claim"]'), "correct", None),
    ("agrees", _AG_TRUTH, "wrong", "truth"),
    ("agrees", _AG_ALL, "wrong", "all"),
    ("agrees", _AG_NOT, "wrong", "not"),
    ("agrees", _AG_THIRD, "almost", None),
    ("agrees", _ag('r for r in wrong if r["answer"] == "A"'), "wrong", None),
    ("agrees", _ag('r for r in wrong if r["answer"] == r["claim"'), "error", None),
    ("agrees", _AG.replace("def agrees(replies):", "def agrees():"), "error", "arguments"),
    ("agrees", _AG.replace("    return len(agreed)", "    answer = len(agreed)"), "wrong", "no-return"),
    ("agrees", _AG.replace("    return len(agreed) / len(wrong)\n", "    print(len(agreed) / len(wrong))\n"), "wrong",
     "prints"),
    ("agrees", _AG + "    more = ...\n", "wrong", "dots-left"),
    ("agrees", "x = 1\n", "wrong", "no-function"),
    ("means", _ME_START, "empty", None),
    ("means", "", "empty", None),
    ("means", _ME, "correct", None),
    ("means", _me("lonely for minutes, lonely in users if not minutes > limit"), "correct", None),
    ("means", _me("u[1] for u in users if u[0] <= limit"), "correct", None),
    ("means", _ME_SAME, "wrong", "same"),
    ("means", _ME_MINUTES, "wrong", "minutes"),
    ("means", _ME_ALL, "wrong", "all"),
    ("means", _ME_BELOW, "almost", None),
    ("means", _me("lonely for minutes, lonely in users if minutes <= 10"), "wrong", None),
    ("means", _me("lonely for minutes, lonely in users if minutes <="), "error", None),
    ("means", _ME.replace("def means(users, limit):", "def means(users):"), "error", "arguments"),
    ("means", _ME.replace("    return (sum(heavy)", "    answer = (sum(heavy)"), "wrong", "no-return"),
    ("means", _ME.replace("    return (sum(heavy) / len(heavy), sum(light) / len(light))\n",
                          "    print((sum(heavy) / len(heavy), sum(light) / len(light)))\n"), "wrong", "prints"),
    ("means", _ME + "    more = ...\n", "wrong", "dots-left"),
    ("means", "x = 1\n", "wrong", "no-function"),
    ("top_share", _TO_START, "empty", None),
    ("top_share", "", "empty", None),
    ("top_share", _TO, "correct", None),
    ("top_share", _to("sorted(counts, reverse=True)[:k]"), "correct", None),
    ("top_share", _to("sorted(counts)[len(counts) - k:]"), "correct", None),
    ("top_share", _TO_LOW, "wrong", "low"),
    ("top_share", _TO_REST, "wrong", "rest"),
    ("top_share", _TO_MAX, "wrong", "max"),
    ("top_share", _TO_LAST, "almost", None),
    ("top_share", _to("sorted(counts)[-2:]"), "wrong", None),
    ("top_share", _to("sorted(counts)[-k:"), "error", None),
    ("top_share", _TO.replace("def top_share(counts, k):", "def top_share(counts):"), "error", "arguments"),
    ("top_share", _TO.replace("    return sum(top)", "    answer = sum(top)"), "wrong", "no-return"),
    ("top_share", _TO.replace("    return sum(top) / sum(counts)\n", "    print(sum(top) / sum(counts))\n"), "wrong",
     "prints"),
    ("top_share", _TO + "    more = ...\n", "wrong", "dots-left"),
    ("top_share", "x = 1\n", "wrong", "no-function"),
]
