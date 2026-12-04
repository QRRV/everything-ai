# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-surveillance: failings gives what the Court of Appeal found lacking in the use of live
face recognition by South Wales Police, false_matches gives how many false matches a camera gives among the faces of
people who are not on a watchlist, and creep gives the share of the uses of a system that are not its purpose.

Sources, read on 4 December 2026. The deployments, events, rates and the camera system of the exercises are made up;
the numbers of the court case, of Cardiff 2017, of TraceTogether and of the Wikipedia study are from the sources.
- Court of Appeal, R (Bridges) v Chief Constable of South Wales Police [2020] EWCA Civ 1058, judgment of 11 August
  2020, Sir Terence Etherton MR, Dame Victoria Sharp PQBD and Lord Justice Singh,
  https://www.judiciary.uk/wp-content/uploads/2020/08/R-Bridges-v-CC-South-Wales-ors-Judgment-1.pdf : para 11, AFR
  Locate was deployed "on about 50 occasions between May 2017 and April 2019 at a variety of large public events.";
  para 13, the watchlists included persons wanted on warrants, suspects and "persons simply of possible interest to
  SWP for intelligence purposes"; "the watchlists used by SWP have comprised between 400-800 people."; para 15, an
  operator who is a police officer reviews each possible match; para 16, "around 500,000 faces may have been scanned"
  in 2017 and 2018, and the "overwhelming majority" of the people were not suspected of any wrongdoing; para 91, the
  "who question" and the "where question": "too much discretion is currently left to individual police officers";
  para 93, the data of anyone with no match "is automatically deleted without any human observation at all"; paras
  152-154, the data protection impact assessment was deficient, as it proceeded on the basis that Article 8 was not
  infringed; para 199, SWP never checked that the software "does not have an unacceptable bias on grounds of race or
  sex", and the manufacturer would not divulge the details; that "does not enable a public authority to discharge its
  own, non-delegable, duty" under section 149 of the Equality Act 2010; para 209, the appeal is allowed on Grounds 1,
  3 and 5, and Grounds 2 (proportionality) and 4 are rejected; Edward Bridges was near the cameras on 21 December 2017
  and 27 March 2018 (paras 25-30).
- Court of Appeal, Press summary of the same judgment, 11 August 2020,
  https://www.judiciary.uk/wp-content/uploads/2022/07/R-Bridges-v-CC-South-Wales-ors-Press-Summary-1.pdf : on
  proportionality, "The benefits were potentially great, and the impact on Mr Bridges was minor"; the decision was
  unanimous.
- Statewatch, UK: 92% false positive rate for police facial recognition system, 7 May 2018,
  https://statewatch.org/news/2018/may/uk-92-false-positive-rate-for-police-facial-recognition-system : at the UEFA
  Champions League final in Cardiff in June 2017, with about 170,000 people in the city, the system gave 2,470
  potential matches, and "92% (2,297) of those were found to be "false positives""; the police: "no individual has been
  arrested where a false positive alert has led to an intervention". 2,470 minus 2,297 leaves 173 right alerts, and
  2,297 / 173 is about 13 (the course's arithmetic).
- HuffPost UK (PA), South Wales Police defend facial recognition software amid criticism over inaccurate matches, May
  2018, https://huffingtonpost.co.uk/entry/south-wales-police-defend_uk_5aed6d33e4b0c4f19322d1ff : the police blamed
  images of poor quality from agencies such as UEFA and Interpol, and said that "Technical issues are common to all
  face recognition systems".
- Ministry of Home Affairs of Singapore, Written reply to a parliamentary question on the use of TraceTogether data
  for criminal investigations, 4 April 2022,
  https://www.mha.gov.sg/media-room/newsroom/written-reply-to-pq-on-use-of-tracetogether-data-for-criminal-investigations/
  : "The Police have only requested for TraceTogether data once, for a murder that occurred in May 2020."
- MIT Technology Review, Singapore's contact tracing data can be accessed by police, 11 January 2021,
  https://www.technologyreview.com/2021/01/11/1016004/singapore-tracetogether-contact-tracing-police/amp/ :
  TraceTogether started in March 2020; "The Ministry of Home Affairs confirmed that data could actually be accessed by
  the police for criminal investigations"; the proposed limits named terrorism, murder, kidnapping and the most
  serious drug trafficking.
- Al Jazeera, COVID app triggers overdue debate on privacy in Singapore, 10 February 2021,
  https://www.aljazeera.com/news/2021/2/10/covid-app-triggers-overdue-debate-on-privacy-in-singapore : on 8 June
  2020, the minister Vivian Balakrishnan said that the app and its data "is purely for contact-tracing. Period,"; the
  law passed in February 2021 limits police access to seven classes of serious offenses; "More than 80 percent of the
  city-state's 5.7 million residents" adopted the app or the token.
- J. W. Penney, Chilling Effects: Online Surveillance and Wikipedia Use, Berkeley Technology Law Journal 31(1), 117,
  2016, https://www.btlj.org/data/articles2016/vol31/31_1/0117_0182_Penney_ChillingEffects_WEB.pdf : p. 117, "a
  statistically significant immediate decline in traffic for these Wikipedia articles after June 2013"; p. 126, the
  theory "that certain state acts may chill or deter people from exercising their freedoms or engaging in legal
  activities"; p. 129, the stories of 6 June 2013 on surveillance by the NSA; p. 139, "this keyword list is
  non-random"; p. 140, 48 articles from the terrorism keywords of a list of the US Department of Homeland Security,
  from January 2012 to August 2014; p. 146, average monthly views of 2,775,709 before June 2013 and 2,249,095 after,
  "approximately a 19.5% drop" (526,614 / 2,775,709 is 0.19, about a fifth, which the lesson says); p. 157, the
  comparison group of 25 domestic security articles shows "little impact, or evidence of chill".
- AI Act Service Desk of the European Commission, Recital 32 of Regulation (EU) 2024/1689,
  https://ai-act-service-desk.ec.europa.eu/en/ai-act/recital-32 : live remote biometric identification for law
  enforcement "is particularly intrusive to the rights and freedoms of the concerned persons"; "it may affect the
  private life of a large part of the population, evoke a feeling of constant surveillance" and "indirectly dissuade
  the exercise of the freedom of assembly and other fundamental rights."; "Technical inaccuracies of AI systems
  intended for the remote biometric identification of natural persons" "can lead to biased results and entail
  discriminatory effects."
- The course's own term list (function creep, chilling effect), the lesson law-ai-act-biometrics (Article 5(1)(h) and
  Annex III) and the lesson rai-gdpr (purpose limitation, Article 5(1)(b) of the GDPR).

The quick checks lean on the lessons soc-targeting-and-law (checked: a team checks no more marks than its time allows)
and law-ai-act-biometrics (verdict: identification afterward by the police is high-risk, not forbidden). In failings,
"Article 8" stands for Ground 1 (the "who" and "where" questions), "DPIA" for Ground 3 and "equality duty" for Ground
5; the lesson leaves out Ground 4 and the details of each ground. The values of the learner in the pictures are cut
short and written with html.escape. Not legal advice: the rules and the case as they read on 4 December 2026.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-surveillance"
LANGS = ("en", "nl")
# ======== the course's own functions and the lesson's data ===============================================================

# Six made-up deployments for the picture of failings: clear rules on who can be put on the watchlist, clear rules on
# where the cameras may be used, an impact assessment that dealt with the risks to rights, and a test for bias; the
# first is what the Court of Appeal found for South Wales Police
DEPLOYMENTS = [[False, False, False, False], [True, True, True, True], [True, False, True, True],
               [False, True, True, False], [True, True, False, True], [True, True, True, False]]
# Five made-up events for the picture of false_matches: the faces a camera scans, how many of them belong to people on
# the watchlist, and the false match rate
CROWDS = [[100000, 0, 0.001], [500000, 400, 0.0001], [170000, 20, 0.001], [500000, 400, 0.001],
          [2000000, 800, 0.00001]]
# A made-up camera system at a station, set up to count crowds, and what it was used for in four years
PURPOSE = "crowds"
YEARS = [[2021, ["crowds", "crowds", "crowds", "crowds"]], [2022, ["crowds", "crowds", "crowds", "theft"]],
         [2023, ["crowds", "crowds", "theft", "fines"]], [2024, ["crowds", "theft", "fines", "protest"]]]
DEPLOYED = 50            # South Wales Police used live face recognition on about 50 occasions, May 2017 to April 2019
SCANNED = 500000         # around 500,000 faces may have been scanned in 2017 and 2018
WATCHLIST = (400, 800)   # the watchlists held between 400 and 800 people
CARDIFF = (170000, 2470, 2297)   # people in Cardiff for the final of June 2017, alerts, and false alerts
TRACE = (5.7, 80)        # Singapore: 5.7 million residents, more than 80 percent took part in TraceTogether
VIEWS = (2775709, 2249095)   # average monthly views of the 48 Wikipedia articles before and after June 2013
ARTICLES = (48, 25)      # the articles of the study, and of the comparison group on domestic security


def failings(who, where, assessed, tested):
    found = []
    if not (who and where):
        found.append("Article 8")
    if not assessed:
        found.append("DPIA")
    if not tested:
        found.append("equality duty")
    return found


def false_matches(faces, listed, rate):
    others = faces - listed
    return others * rate


def creep(purpose, uses):
    other = [use for use in uses if use != purpose]
    return len(other) / len(uses)


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    people, alerts, wrong = CARDIFF
    return {
        "failings": [len(failings(*d)) for d in DEPLOYMENTS],                 # 3, 0, 1, 2, 1, 1
        "matches": [round(false_matches(*c), 4) for c in CROWDS],             # 100.0, 49.96, 169.98, 499.6, 19.992
        "creep": [creep(PURPOSE, uses) for year, uses in YEARS],              # 0.0, 0.25, 0.5, 0.75
        "right": alerts - wrong,                                              # 173
        "per_right": round(wrong / (alerts - wrong), 1),                      # 13.3
        "drop": round((VIEWS[0] - VIEWS[1]) / VIEWS[0], 2),                   # 0.19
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
        "title": "Watched in public spaces",
        "court": "Court of Appeal, 11 August 2020: three failings",
        "rows": (("Article 8", "no clear rules on the watchlist or the places"),
                 ("DPIA", "the assessment missed the risks to rights"),
                 ("equality duty", "nobody tested the software for bias")),
        "scale": "About 50 events, about 500,000 faces, lists of 400 to 800",
        "cardiff": "Cardiff, June 2017: 2,470 alerts",
        "right": "173 right",
        "wrong": "2,297 false",
        "each": "about 13 false alerts for each right one",
        "views": "Views a month of 48 Wikipedia articles (Penney, 2016)",
        "before": "until June 2013: 2,775,709",
        "after": "after June 2013: 2,249,095, about a fifth fewer",
        "other": "25 articles on domestic security: little impact",
        "alt": "Watched in public spaces. At the top, the three failings the Court of Appeal found on 11 August 2020 in "
               "the use of live face recognition by South Wales Police: Article 8, no clear rules on the watchlist or "
               "the places; DPIA, the impact assessment missed the risks to rights; equality duty, nobody tested the "
               "software for bias; at about 50 events, about 500,000 faces were scanned, with lists of 400 to 800 "
               "people. In the middle, Cardiff in June 2017: of 2,470 alerts, 173 were right and 2,297 false, about "
               "13 false alerts for each right one. At the bottom, the average views a month of 48 Wikipedia "
               "articles in the study of Penney: 2,775,709 until June 2013, and 2,249,095 after, about a fifth "
               "fewer, while 25 articles on domestic security showed little impact.",
    },
    "nl": {
        "title": "Bekeken in openbare ruimten",
        "court": "Hof van beroep, 11 augustus 2020: drie gebreken",
        "rows": (("artikel 8", "geen duidelijke regels over zoeklijst of plekken"),
                 ("DPIA", "de beoordeling miste de risico's voor rechten"),
                 ("gelijkheidsplicht", "niemand testte de software op vooroordelen")),
        "scale": "Zo'n 50 evenementen, zo'n 500.000 gezichten, lijsten van 400 tot 800",
        "cardiff": "Cardiff, juni 2017: 2470 meldingen",
        "right": "173 goed",
        "wrong": "2297 fout",
        "each": "ongeveer 13 foute meldingen per goede melding",
        "views": "Weergaven per maand van 48 Wikipedia-artikelen (Penney, 2016)",
        "before": "tot juni 2013: 2.775.709",
        "after": "na juni 2013: 2.249.095, ongeveer een vijfde minder",
        "other": "25 artikelen over binnenlandse veiligheid: weinig effect",
        "alt": "Bekeken in openbare ruimten. Bovenaan de drie gebreken die het hof van beroep op 11 augustus 2020 vond "
               "in het gebruik van live gezichtsherkenning door de politie van Zuid-Wales: artikel 8, geen duidelijke "
               "regels over de zoeklijst of de plekken; DPIA, de effectbeoordeling miste de risico's voor rechten; "
               "gelijkheidsplicht, niemand testte de software op vooroordelen; bij zo'n 50 evenementen werden zo'n "
               "500.000 gezichten gescand, met lijsten van 400 tot 800 mensen. In het midden Cardiff in juni 2017: "
               "van 2470 meldingen waren er 173 goed en 2297 fout, ongeveer 13 foute meldingen per goede melding. "
               "Onderaan de gemiddelde weergaven per maand van 48 Wikipedia-artikelen in het onderzoek van Penney: "
               "2.775.709 tot juni 2013, en 2.249.095 daarna, ongeveer een vijfde minder, terwijl 25 artikelen over "
               "binnenlandse veiligheid weinig effect lieten zien.",
    },
}


def idea_picture(lang) -> str:
    """The three failings the Court of Appeal found, the alerts of Cardiff 2017 as a bar, and the views of the
    Wikipedia articles of Penney's study before and after June 2013 as two bars."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    loss, loss_wash = "var(--ea-loss-text)", "var(--ea-loss-wash)"
    parts = [_t(8, 14, w["title"], 10.5, 700), _t(8, 32, w["court"], 8.5, 700, ink2)]
    for i, (label, what) in enumerate(w["rows"]):
        y = 48 + i * 16
        parts += [_rect(8, y - 9, 86, 12, "var(--ea-inset)", ink3, rx=2), _t(51, y, label, 8.5, 700, ink, "middle"),
                  _t(102, y, what, 8, 500, ink)]
    parts += [_t(8, 106, w["scale"], 8, 500, ink3), _line(8, 116, 322, 116, ink3, 0.6),
              _t(8, 132, w["cardiff"], 8.5, 700, ink2)]
    alerts, wrong_ = CARDIFF[1], CARDIFF[2]
    scale = 308 / alerts
    right_w = round((alerts - wrong_) * scale, 1)
    parts += [_rect(8, 140, right_w, 10, ink2, rx=1),
              _rect(8 + right_w, 140, round(wrong_ * scale, 1), 10, loss_wash, loss, rx=1),
              _t(8, 162, w["right"], 8, 700, ink2), _t(322, 162, w["wrong"], 8, 700, loss, "end"),
              _t(8, 175, w["each"], 8, 500, ink), _line(8, 184, 322, 184, ink3, 0.6),
              _t(8, 200, w["views"], 8.5, 700, ink2)]
    most = VIEWS[0]
    for i, (key, views) in enumerate((("before", VIEWS[0]), ("after", VIEWS[1]))):
        y = 214 + i * 26
        parts += [_t(8, y, w[key], 8, 500, ink), _rect(8, y + 4, round(300 * views / most, 1), 9, ink2, rx=1)]
    parts.append(_t(8, 278, w["other"], 8, 500, ink3))
    return _svg(288, w["alt"], parts)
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
        "yours": {"failings": "your failings", "false_matches": "your false_matches", "creep": "your creep"},
        "alt": {"failings": "Six made-up deployments, with clear rules on who and on where or not, an impact assessment "
                            "or not, and a test for bias or not, and the list your failings gives for each: {rows}.",
                "false_matches": "Five made-up events with the faces a camera scans, the faces of people on the "
                                 "watchlist and the false match rate, and the number of false matches your "
                                 "false_matches gives for each: {rows}.",
                "creep": "A made-up camera system set up to count crowds, with its uses in four years, and the share "
                         "of the other uses your creep gives for each year: {rows}."},
        "failings": {
            "title": "Your failings, for six deployments",
            "intro": "Each row is a made-up deployment: clear rules on who can be put on the watchlist or not, clear "
                     "rules on where the cameras may be used or not, an impact assessment of the risks to rights or "
                     "not, and a test for bias or not. Beside it: which of the three failings your `failings` puts "
                     "in its list.",
            "none": "No picture yet: once your function gives a list for a deployment, the lists appear here.",
            "right": "Right: the first row is what the court found for South Wales Police, and it lacks all three. "
                     "One clear rule is not enough: the third and fourth rows still give \"Article 8\". Who should "
                     "write such rules: the police, or a parliament?",
            "or": "Your lists leave out \"Article 8\" when one of the two rules is clear, as in the third and "
                  "fourth rows. Did the court ask about the watchlist, the places, or both?",
            "who": "Your lists leave out \"Article 8\" in the third row, where the rule on the watchlist is clear and "
                   "the rule on the places is not. Does a clear watchlist say where the cameras may stand?",
            "where": "Your lists leave out \"Article 8\" in the fourth row, where the rule on the places is clear and "
                     "the rule on the watchlist is not. Does a clear place say who can be put on the list?",
            "assessed": "Your lists put \"Article 8\" in the fifth row too, where only the impact assessment is "
                        "missing. Does the test inside `not (...)` look at `assessed`?",
            "off": "Some lists differ from the course's. Does the test inside `not (...)` hold only when `who` holds "
                   "and `where` holds too?",
            "elsewhere": "Right for these deployments, but not for every case of the check. Does your function look "
                         "at the values it gets?",
            "heads": ("who", "where", "assessed", "tested"),
            "failings": ("Article 8", "DPIA", "equality duty"),
            "yes": "yes",
            "no": "no",
            "rule": "A row: one deployment; yes in a failing: your list holds it.",
            "count": "{n} of 6 deployments right",
        },
        "false_matches": {
            "title": "Your false_matches, for five events",
            "intro": "Five made-up events: the faces a camera scans, how many of them belong to people on the "
                     "watchlist, and the false match rate. The bar shows how many false matches the camera gives; "
                     "beside it, what your `false_matches` gives.",
            "none": "No picture yet: once your function gives a number for an event, the numbers appear here.",
            "right": "Right: 500,000 faces give about 50 false matches at a rate of 1 in 10,000, and about 500 at 1 "
                     "in 1,000, while the watchlist held only 400 of them. Who looks at each alert before the "
                     "police stop someone?",
            "all": "Your numbers are a little too high: you count the faces of the people on the watchlist as "
                   "possible false matches too. Which faces can give a false match?",
            "share": "Your numbers are the false match rate itself, a share. How many faces does that share stand "
                     "for?",
            "divided": "Your numbers are far too high: you divide by the rate. How do you take a share of a number?",
            "round": "Right for most events, but your numbers are rounded to two decimals: for the last event you "
                     "give 19.99 and not 19.992. Do you give the number as it is?",
            "off": "Some numbers differ from the course's. Do you take the share `rate` of the `others`?",
            "elsewhere": "Right for these events, but not for every case of the check. Does your function look at the "
                         "values it gets?",
            "heads": ("faces", "listed", "rate"),
            "bar": "false matches",
            "mine": "yours",
            "course": "course",
            "rule": "Rate 1/1000: one in 1,000 other faces; bar: up to the largest.",
            "count": "{n} of 5 events right",
        },
        "creep": {
            "title": "Your creep, for four years",
            "intro": "A made-up camera system at a station, set up to count crowds. Each square is one time it was "
                     "used: filled for counting crowds, open for any other use. Beside it: the share your `creep` "
                     "gives.",
            "none": "No picture yet: once your function gives a share for a year, the shares appear here.",
            "right": "Right: in 2021, the system only counted crowds; in 2024, three of its four uses were theft, "
                     "fines and a protest. Which of those uses could keep people away from a protest?",
            "same": "Your shares are those of the uses that count crowds, as the system was set up for. Which uses "
                    "show the drift?",
            "all": "Your shares are 1 in every year, as if no use were counting crowds. With what do you compare "
                   "each `use`?",
            "off": "Some shares differ from the course's. Does the test after `if` keep each `use` that differs from "
                   "the `purpose`?",
            "elsewhere": "Right for these years, but not for every case of the check. Do you compare each use with "
                         "the `purpose` the function gets?",
            "heads": ("year", "uses"),
            "words": {"crowds": "counting crowds", "theft": "theft", "fines": "fines", "protest": "protest"},
            "letters": {"crowds": "C", "theft": "T", "fines": "F", "protest": "P"},
            "legend": "C: counting crowds, T: theft, F: fines, P: protest",
            "mine": "yours",
            "course": "course",
            "rule": "Filled: the purpose; open and dashed: another use.",
            "count": "{n} of 4 years right",
        },
    },
    "nl": {
        "yours": {"failings": "jouw failings", "false_matches": "jouw false_matches", "creep": "jouw creep"},
        "alt": {"failings": "Zes verzonnen inzetten, met of zonder duidelijke regels over wie en over waar, met of zonder "
                            "effectbeoordeling, en met of zonder test op vooroordelen, en de lijst van jouw failings "
                            "voor elke inzet: {rows}.",
                "false_matches": "Vijf verzonnen evenementen met de gezichten die een camera scant, de gezichten van "
                                 "mensen op de zoeklijst en de kans op een valse match, en het aantal valse matches "
                                 "volgens jouw false_matches: {rows}.",
                "creep": "Een verzonnen camerasysteem om mensenmassa's te tellen, met het gebruik in vier jaar, en "
                         "het aandeel ander gebruik volgens jouw creep voor elk jaar: {rows}."},
        "failings": {
            "title": "Jouw failings, voor zes inzetten",
            "intro": "Elke rij is een verzonnen inzet: wel of geen duidelijke regels over wie er op de zoeklijst mag, "
                     "wel of geen duidelijke regels over de plekken van de camera's, wel of geen effectbeoordeling van "
                     "de risico's voor rechten, en wel of geen test op vooroordelen. Ernaast: welke van de drie "
                     "gebreken jouw `failings` in de lijst zet.",
            "none": "Nog geen afbeelding: zodra je functie een lijst geeft voor een inzet, verschijnen de lijsten hier.",
            "right": "Goed: de eerste rij is wat het hof vond bij de politie van Zuid-Wales, en mist alle "
                     "drie. Eén duidelijke regel is niet genoeg: de derde en de vierde rij geven nog steeds "
                     "\"Article 8\". Wie moet zulke regels opstellen: de politie, of een parlement?",
            "or": "Jouw lijsten laten \"Article 8\" weg bij één duidelijke regel, zoals in de derde en de vierde rij. "
                  "Vroeg het hof naar de zoeklijst, naar de plekken, of naar allebei?",
            "who": "Jouw lijsten laten \"Article 8\" weg in de derde rij, met een duidelijke regel over de zoeklijst "
                   "en zonder regel over de plekken. Zegt een duidelijke zoeklijst waar de camera's mogen staan?",
            "where": "Jouw lijsten laten \"Article 8\" weg in de vierde rij, met een duidelijke regel over de plekken "
                     "en zonder regel over de zoeklijst. Zegt een duidelijke plek wie er op de lijst mag?",
            "assessed": "Jouw lijsten zetten \"Article 8\" ook in de vijfde rij, waar alleen de effectbeoordeling "
                        "ontbreekt. Kijkt de test binnen `not (...)` naar `assessed`?",
            "off": "Sommige lijsten wijken af van de lijsten van de course. Klopt de test binnen `not (...)` alleen als "
                   "`who` klopt en `where` ook?",
            "elsewhere": "Goed voor deze inzetten, maar niet voor elk geval van de check. Kijkt je functie naar de "
                         "waarden die de functie krijgt?",
            "heads": ("wie", "waar", "beoordeeld", "getest"),
            "failings": ("artikel 8", "DPIA", "gelijkheidsplicht"),
            "yes": "ja",
            "no": "nee",
            "rule": "Een rij: één inzet; ja bij een gebrek: jouw lijst bevat het gebrek.",
            "count": "{n} van de 6 inzetten goed",
        },
        "false_matches": {
            "title": "Jouw false_matches, voor vijf evenementen",
            "intro": "Vijf verzonnen evenementen: de gezichten die een camera scant, hoeveel daarvan bij mensen op de "
                     "zoeklijst horen, en de kans op een valse match. De balk laat zien hoeveel valse matches de "
                     "camera geeft; ernaast wat jouw `false_matches` geeft.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een evenement, verschijnen de getallen "
                    "hier.",
            "right": "Goed: 500.000 gezichten geven ongeveer 50 valse matches bij een kans van 1 op 10.000, en "
                     "ongeveer 500 bij 1 op 1000, terwijl de zoeklijst alleen 400 van deze gezichten bevatte. Wie "
                     "bekijkt elke melding voordat de politie iemand aanhoudt?",
            "all": "Jouw getallen zijn iets te hoog: je telt de gezichten van de mensen op de zoeklijst mee als "
                   "mogelijke valse matches. Welke gezichten kunnen een valse match geven?",
            "share": "Jouw getallen zijn de kans op een valse match zelf, een aandeel. Voor hoeveel gezichten staat dat "
                     "aandeel?",
            "divided": "Jouw getallen zijn veel te hoog: je deelt door de kans. Hoe neem je een deel van een getal?",
            "round": "Goed voor de meeste evenementen, maar jouw getallen zijn afgerond op twee decimalen: voor het "
                     "laatste evenement geef je 19,99, en het getal van de course heeft nog een derde decimaal, een 2. Geef je "
                     "het getal zoals het is?",
            "off": "Sommige getallen wijken af van de getallen van de course. Neem je het deel `rate` van `others`?",
            "elsewhere": "Goed voor deze evenementen, maar niet voor elk geval van de check. Kijkt je functie naar de "
                         "waarden die de functie krijgt?",
            "heads": ("gezichten", "op lijst", "kans"),
            "bar": "valse matches",
            "mine": "jouw",
            "course": "course",
            "rule": "Kans 1/1000: één op 1000 andere gezichten; balk: tot de grootste.",
            "count": "{n} van de 5 evenementen goed",
        },
        "creep": {
            "title": "Jouw creep, voor vier jaar",
            "intro": "Een verzonnen camerasysteem op een station, om mensenmassa's te tellen. Elk vakje is één keer "
                     "gebruik: gevuld voor het tellen van mensenmassa's, open voor elk ander gebruik. Ernaast het "
                     "aandeel volgens jouw `creep`.",
            "none": "Nog geen afbeelding: zodra je functie een aandeel geeft voor een jaar, verschijnen de aandelen "
                    "hier.",
            "right": "Goed: in 2021 telde het systeem alleen mensenmassa's; in 2024 ging drie van de vier keer gebruik "
                     "over diefstal, boetes en een protest. Welk gebruik kan mensen weghouden bij een protest?",
            "same": "Jouw aandelen tellen het gebruik voor mensenmassa's, het doel van het systeem. Welk gebruik "
                    "laat zien dat het systeem afdreef?",
            "all": "Jouw aandelen zijn elk jaar 1, alsof geen enkel gebruik mensenmassa's telde. Waarmee vergelijk je "
                   "elke `use`?",
            "off": "Sommige aandelen wijken af van de aandelen van de course. Houdt de test na `if` elke `use` die "
                   "afwijkt van `purpose`?",
            "elsewhere": "Goed voor deze jaren, maar niet voor elk geval van de check. Vergelijk je elk gebruik met de "
                         "`purpose` van de functie?",
            "heads": ("jaar", "gebruik"),
            "words": {"crowds": "mensenmassa's tellen", "theft": "diefstal", "fines": "boetes", "protest": "protest"},
            "letters": {"crowds": "M", "theft": "D", "fines": "B", "protest": "P"},
            "legend": "M: mensenmassa's tellen, D: diefstal, B: boetes, P: protest",
            "mine": "jouw",
            "course": "course",
            "rule": "Gevuld: het doel; open en gestreept: ander gebruik.",
            "count": "{n} van de 4 jaar goed",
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
    names = {"failings": failings, "false_matches": false_matches, "creep": creep}
    exec(code, names)   # noqa: S102   the course's own code text
    return names[name]


def _rows(fn, cases: list):
    """fn on each case within one time limit: None for a case where fn stops with an error, _STOPPED when fn runs out
    of time."""
    def make_():
        out = []
        for case in cases:
            try:
                out.append(fn(*copy.deepcopy(case)))
            except check.Timeout:
                raise
            except Exception:   # noqa: BLE001   the check says what went wrong
                out.append(None)
        return out
    return _call(make_)


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if type(rows) is list and len(rows) == len(mine) and all(
                b is not None and _same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _cell_text(v, n: int = 8) -> str:
    """A value of the learner's in a small cell: a word as it is, a number rounded to four decimals, a dash where the
    function stopped, anything else as Python writes it, cut short."""
    if v is None:
        return "–"
    if isinstance(v, str):
        return _cut(v, n + 2)
    return _cut(_written(_plain_value(v)), n)


def _note_of(seen, w, got, off: bool, fn, course, variants: dict) -> str:
    """The note under a picture: the known mistake that gives the learner's values, right, or right here only."""
    if off:
        return _note(w[_pick(got, variants)], _LOSS_UI)
    if _elsewhere(seen, fn, course):
        return _note(w["elsewhere"], _LOSS_UI)
    return _note(w["right"])


def _good(v, want) -> bool:
    """The learner's value is the course's: a list with the same list, a number with the same number."""
    if v is None or isinstance(v, bool) or type(v) is not type(want) and not (
            isinstance(v, (int, float)) and isinstance(want, (int, float))):
        return False
    return _same_values(v, want)


def _num(v: float) -> str:
    """A number of the lesson's as Python writes it, with a whole float as a whole number."""
    return _written(_plain_value(v))


def _grouped(v: float) -> str:
    """A whole number of the lesson's with a thin space between groups of three digits, the same in both languages."""
    return f"{v:,}".replace(",", " ")


FAILINGS = ("Article 8", "DPIA", "equality duty")


def failings_picture(seen) -> str:
    """Six made-up deployments as rows, with their four values, and for each of the three failings whether the
    learner's list holds it, blue where the row is the course's and purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["failings"]
    fn = _fn(seen)
    cases = [tuple(d) for d in DEPLOYMENTS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    columns = (22, 58, 96, 134)
    cells = (164, 216, 268)
    parts = [_t(x, 28, label, 8, 500, ink3, "middle") for x, label in zip(columns, w["heads"])]
    parts += [_t(x + 23, 28, label, 8, 500, ink3, "middle") for x, label in zip(cells, w["failings"])]
    right_, alt_rows = 0, []
    for i, (case, v) in enumerate(zip(cases, got)):
        y = 36 + i * 17
        want = failings(*case)
        good = _good(v, want)
        right_ += good
        for x, flag in zip(columns, case):
            parts.append(_t(x, y + 8.5, w["yes"] if flag else w["no"], 8.5, 500 if flag else 400,
                            ink if flag else ink3, "middle"))
        if isinstance(v, list):
            marks = [w["yes"] if f in v else "–" for f in FAILINGS]
        else:
            marks = [_cell_text(v, 6), "", ""]
        for x, mark in zip(cells, marks):
            parts += _number_cell(x, y, mark, good, 46.0)
        alt_rows.append(f"{', '.join(w['yes'] if f else w['no'] for f in case)}: {_cell_text(v, 40)}")
    y = 36 + len(cases) * 17 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "failings"), cases)
                for key, code in (("or", _FA_OR), ("who", _FA_WHO), ("where", _FA_WHERE), ("assessed", _FA_ALL))}
    note_ = _note_of(seen, w, got, off, fn, failings, variants)
    return _figure("failings", lang, parts, height, off, alt_rows, note_)


def false_matches_picture(seen) -> str:
    """Five made-up events with the faces a camera scans, the faces on the watchlist and the false match rate, a gray
    bar for the course's number of false matches, and the learner's number, blue where it is the course's and purple
    and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["false_matches"]
    fn = _fn(seen)
    cases = [tuple(c) for c in CROWDS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    columns = (34, 82, 122)
    parts = [_t(x, 28, label, 8, 500, ink3, "middle") for x, label in zip(columns, w["heads"])]
    parts += [_t(183, 28, w["bar"], 8, 500, ink3, "middle"), _t(256, 28, w["mine"], 8, 500, ink3, "middle"),
              _t(322, 28, w["course"], 8, 500, ink3, "end")]
    most = max(false_matches(*c) for c in cases)
    right_, alt_rows = 0, []
    for i, (case, v) in enumerate(zip(cases, got)):
        y = 36 + i * 18
        want = false_matches(*case)
        good = _good(v, want)
        right_ += good
        faces, listed, rate = case
        for x, text_ in zip(columns, (_grouped(faces), _grouped(listed), f"1/{_grouped(round(1 / rate))}")):
            parts.append(_t(x, y + 8.5, text_, 8.5, 500, ink, "middle"))
        parts.append(_rect(146, y + 1, 74, 9, "none", ink3, rx=1))
        parts.append(_rect(146, y + 1, round(74 * want / most, 1), 9, ink2, "none", rx=1))
        parts += _number_cell(232, y, _cell_text(v), good, 48.0)
        parts.append(_t(322, y + 8.5, _num(want), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{faces}, {listed}, 1/{round(1 / rate)}: {_cell_text(v)}")
    y = 36 + len(cases) * 18 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "false_matches"), cases)
                for key, code in (("all", _FM_ALL), ("share", _FM_SHARE), ("divided", _FM_DIVIDED),
                                  ("round", _FM_ROUND))}
    note_ = _note_of(seen, w, got, off, fn, false_matches, variants)
    return _figure("false_matches", lang, parts, height, off, alt_rows, note_)


def creep_picture(seen) -> str:
    """The made-up camera system in four years: a square for each use, filled for the purpose and open for any other,
    and the learner's share of the other uses, blue where it is the course's and purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["creep"]
    fn = _fn(seen)
    cases = [(PURPOSE, uses) for year, uses in YEARS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(24, 28, w["heads"][0], 8, 500, ink3, "middle"), _t(104, 28, w["heads"][1], 8, 500, ink3, "middle"),
             _t(206, 28, w["mine"], 8, 500, ink3, "middle"), _t(322, 28, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, ((year, uses), case, v) in enumerate(zip(YEARS, cases, got)):
        y = 36 + i * 22
        want = creep(*case)
        good = _good(v, want)
        right_ += good
        parts.append(_t(24, y + 10, str(year), 8.5, 700, ink, "middle"))
        for k, use in enumerate(uses):
            x = 52 + k * 27
            same = use == PURPOSE
            parts.append(_rect(x, y, 24, 14, ink2 if same else "none", ink2, "" if same else "2 1.5", rx=2))
            parts.append(_t(x + 12, y + 10, w["letters"][use], 8.5, 700, "var(--ea-page)" if same else ink2,
                            "middle"))
        parts += _number_cell(180, y + 1.5, _cell_text(v), good, 52.0)
        parts.append(_t(322, y + 10, _num(want), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{year}, {', '.join(w['words'][u] for u in uses)}: {_cell_text(v)}")
    y = 36 + len(cases) * 22
    parts.append(_t(8, y + 6, w["legend"], 8.5, 500, ink2))
    y += 12
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "creep"), cases)
                for key, code in (("same", _CR_SAME), ("all", _CR_ALL))}
    note_ = _note_of(seen, w, got, off, fn, creep, variants)
    return _figure("creep", lang, parts, height, off, alt_rows, note_)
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
def _fa(fill: str) -> str:
    return (f"def failings(who, where, assessed, tested):\n    found = []\n    if not ({fill}):\n"
            "        found.append(\"Article 8\")\n    if not assessed:\n        found.append(\"DPIA\")\n"
            "    if not tested:\n        found.append(\"equality duty\")\n    return found\n")


_FA_START = _fa("...")
_FA = _fa("who and where")
_FA_OR = _fa("who or where")        # one clear rule taken as enough
_FA_WHO = _fa("who")                # the rule on where the cameras may be used left out
_FA_WHERE = _fa("where")            # the rule on who can be put on the watchlist left out
_FA_ALL = _fa("who and where and assessed")   # almost: the impact assessment taken as part of Article 8


def _fm(fill: str) -> str:
    return f"def false_matches(faces, listed, rate):\n    others = faces - listed\n    return {fill}\n"


_FM_START = _fm("...")
_FM = _fm("others * rate")
_FM_ALL = _fm("faces * rate")        # the faces of the people on the watchlist counted as possible false matches
_FM_SHARE = _fm("rate")              # the share, and not the number
_FM_DIVIDED = _fm("others / rate")   # divided by the share in place of a share of the faces
_FM_ROUND = _fm("round(others * rate, 2)")   # almost: rounded to two decimals


def _cr(fill: str) -> str:
    return f"def creep(purpose, uses):\n    other = [use for use in uses if {fill}]\n    return len(other) / len(uses)\n"


_CR_START = _cr("...")
_CR = _cr("use != purpose")
_CR_SAME = _cr("use == purpose")     # the uses that are the purpose
_CR_ALL = _cr("use")                 # every use, as each word holds
_CR_FIRST = _cr("use != uses[0]")    # almost: the first use taken as the purpose
_CR_CROWDS = _cr("use != \"crowds\"")   # almost: the purpose of the first system written in

_FA_HIDDEN = [(True, False, True, True), (False, True, True, True), (True, True, False, True), (True, True, True, False),
              (True, False, False, True), (False, False, True, True), (True, True, False, False),
              (False, True, False, False)]
_FM_HIDDEN = [(1000, 1, 0.0005), (170000, 20, 0.001), (500000, 400, 0.001), (2000000, 800, 0.00001), (10, 10, 0.1),
              (50, 0, 0.5)]
_CR_HIDDEN = [("crowds", ["theft", "crowds", "crowds"]), ("crowds", ["crowds", "crowds", "crowds", "crowds"]),
              ("crowds", ["theft", "fines"]), ("tracing", ["tracing", "tracing", "murder"]), ("tracing", ["tracing"]),
              ("crowds", ["crowds", "theft", "fines", "protest"]), ("fines", ["crowds", "fines", "fines", "fines"])]
EXERCISES = {
    "failings": FunctionBox(
        name="failings",
        function="failings",
        start=_FA_START,
        solution=_FA,
        visible=[(False, False, False, False), (True, True, True, True)],
        hidden=_FA_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=failings_picture,
        mistakes=[
            Mistake("or", wrong=_FA_OR,
                    en="`{call}` gives {got}, and it should give {want}: for you, one clear rule is enough. The court "
                       "asked who can be put on the watchlist, and where the cameras may be used. Is a clear answer to "
                       "one of the two questions enough?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: voor jou is één duidelijke regel genoeg. Het hof "
                       "vroeg wie er op de zoeklijst mag, en waar de camera's mogen staan. Is een duidelijk antwoord op "
                       "één van de twee vragen genoeg?"),
            Mistake("who", wrong=_FA_WHO,
                    en="`{call}` gives {got}, and it should give {want}: you only look at the rule on who can be put on "
                       "the watchlist. What about the rule on where the cameras may be used?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kijkt alleen naar de regel over wie er op de "
                       "zoeklijst mag. En de regel over de plekken van de camera's?"),
            Mistake("where", wrong=_FA_WHERE,
                    en="`{call}` gives {got}, and it should give {want}: you only look at the rule on where the cameras "
                       "may be used. What about the rule on who can be put on the watchlist?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kijkt alleen naar de regel over de plekken van "
                       "de camera's. En de regel over wie er op de zoeklijst mag?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that holds when the rules on `who` and on `where` are "
                            "both clear.",
                      "nl": "Vervang de `...` door de test voor duidelijke regels over `who` en ook over `where`."},
            "arguments": _args_text("who, where, assessed, tested", {"en": "four values that are True or False",
                                                                     "nl": "vier waarden die True of False zijn"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the test inside `not (...)` hold "
                            "only when `who` holds and `where` holds too?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt de test binnen `not (...)` alleen als "
                            "`who` klopt en `where` ook?"},
            "almost": {"en": "Right for the cases the check shows first, with nothing clear and with everything "
                             "clear. But `{call}` gives {got}, and it should give {want}. Which failing belongs to "
                             "which value?",
                       "nl": "Goed voor de eerste gevallen van de check, met niets duidelijk en met alles duidelijk. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Welk gebrek hoort bij welke "
                             "waarde?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: the deployment the court judged lacks all "
                              "three, and only one of the six deployments lacks none. Who should write the rules on "
                              "the watchlist and the places?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding mist de inzet uit de rechtszaak alle drie, "
                              "en mist één van de zes inzetten niets. Wie moet de regels over de zoeklijst en de "
                              "plekken opstellen?"},
        },
    ),
    "false_matches": FunctionBox(
        name="false_matches",
        function="false_matches",
        start=_FM_START,
        solution=_FM,
        visible=[(100000, 0, 0.001), (500000, 400, 0.0001)],
        hidden=_FM_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=false_matches_picture,
        mistakes=[
            Mistake("all", wrong=_FM_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you count the faces of the people on the "
                       "watchlist as possible false matches too. Can the face of a person on the list give a false "
                       "match?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de gezichten van de mensen op de "
                       "zoeklijst mee als mogelijke valse matches. Kan het gezicht van iemand op de lijst een valse "
                       "match geven?"),
            Mistake("share", wrong=_FM_SHARE,
                    en="`{call}` gives {got}, and it should give {want}: that is the false match rate itself, a share. "
                       "How many faces does that share stand for?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de kans op een valse match zelf, een "
                       "aandeel. Voor hoeveel gezichten staat dat aandeel?"),
            Mistake("divided", wrong=_FM_DIVIDED,
                    en="`{call}` gives {got}, and it should give {want}: you divide by the rate. How do you take a "
                       "share of a number?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt door de kans. Hoe neem je een deel van "
                       "een getal?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the number of false matches: the share `rate` of the `others`.",
                      "nl": "Vervang de `...` door het aantal valse matches: het deel `rate` van `others`."},
            "arguments": _args_text("faces, listed, rate", {"en": "three numbers", "nl": "drie getallen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you take the share `rate` of the "
                            "faces of people who are not on the watchlist?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neem je het deel `rate` van de gezichten "
                            "van mensen buiten de zoeklijst?"},
            "almost": {"en": "Right for the cases the check shows first, with whole numbers of false matches. But "
                             "`{call}` gives {got}, and it should give {want}. Do you give the number as it is?",
                       "nl": "Goed voor de eerste gevallen van de check, met hele aantallen valse matches. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Geef je het getal zoals het is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: 500,000 faces give about 50 false matches at "
                              "a rate of 1 in 10,000, and about 500 at 1 in 1,000. Who checks each alert before the "
                              "police act?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: 500.000 gezichten geven ongeveer 50 valse "
                              "matches bij een kans van 1 op 10.000, en ongeveer 500 bij 1 op 1000. Wie controleert "
                              "elke melding voordat de politie iets doet?"},
        },
    ),
    "creep": FunctionBox(
        name="creep",
        function="creep",
        start=_CR_START,
        solution=_CR,
        visible=[("crowds", ["crowds", "theft"]), ("crowds", ["crowds", "crowds", "crowds", "fines"])],
        hidden=_CR_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=creep_picture,
        mistakes=[
            Mistake("same", wrong=_CR_SAME,
                    en="`{call}` gives {got}, and it should give {want}: you keep the uses that are the purpose. "
                       "Which uses show that the system drifted?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt het gebruik voor het doel. Welk "
                       "gebruik laat zien dat het systeem afdreef?"),
            Mistake("all", wrong=_CR_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your test holds for every use, as a word that "
                       "is not empty counts as true. With what do you compare each `use`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test klopt voor elk gebruik, want een woord "
                       "dat niet leeg is, telt als waar. Waarmee vergelijk je elke `use`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that keeps each `use` that differs from the `purpose`.",
                      "nl": "Vervang de `...` door de test die alleen het gebruik houdt dat afwijkt van `purpose`."},
            "arguments": _args_text("purpose, uses", {"en": "a word and a list of words",
                                                      "nl": "een woord en een lijst met woorden"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the test after `if` hold for "
                            "each `use` that differs from the `purpose`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt de test na `if` voor elke `use` "
                            "die afwijkt van `purpose`?"},
            "almost": {"en": "Right for the cases the check shows first, which start with the purpose and count "
                             "crowds. But `{call}` gives {got}, and it should give {want}. Do you compare each use "
                             "with the `purpose` the function gets?",
                       "nl": "Goed voor de eerste gevallen van de check: in deze gevallen komt het doel eerst en telt het "
                             "doel mensenmassa's. Alleen geeft `{call}` {got}, en het moet {want} zijn. Vergelijk je elk gebruik "
                             "met de `purpose` van de functie?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: the camera system counted only crowds in 2021, "
                              "and in 2024 three of its four uses were something it was not set up for. What rule "
                              "could have stopped that?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: het camerasysteem telde in 2021 alleen "
                              "mensenmassa's, en in 2024 waren drie van de vier keer gebruik voor iets buiten het "
                              "doel. Welke regel had dat kunnen tegenhouden?"},
        },
    ),
}

REQUIRED = ["failings", "false_matches", "creep", "verify"]

CASES = [
    ("failings", _FA_START, "empty", None),
    ("failings", "", "empty", None),
    ("failings", _FA, "correct", None),
    ("failings", _fa("where and who"), "correct", None),
    ("failings", _fa("who == True and where == True"), "correct", None),
    ("failings", _fa("not (not who or not where)"), "correct", None),
    ("failings", _FA_OR, "wrong", "or"),
    ("failings", _FA_WHO, "wrong", "who"),
    ("failings", _FA_WHERE, "wrong", "where"),
    ("failings", _FA_ALL, "almost", None),
    ("failings", _fa("who and where and tested"), "almost", None),
    ("failings", _fa("not who"), "wrong", None),
    ("failings", _fa("who and"), "error", None),
    ("failings", _FA.replace("def failings(who, where, assessed, tested):", "def failings(who, where, assessed):"),
     "error", "arguments"),
    ("failings", _FA.replace("    return found\n", "    answer = found\n"), "wrong", "no-return"),
    ("failings", _FA.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("failings", _FA + "    more = ...\n", "wrong", "dots-left"),
    ("failings", "x = 1\n", "wrong", "no-function"),
    ("false_matches", _FM_START, "empty", None),
    ("false_matches", "", "empty", None),
    ("false_matches", _FM, "correct", None),
    ("false_matches", _fm("rate * others"), "correct", None),
    ("false_matches", _fm("(faces - listed) * rate"), "correct", None),
    ("false_matches", _fm("others * rate + 0"), "correct", None),
    ("false_matches", _FM_ALL, "wrong", "all"),
    ("false_matches", _FM_SHARE, "wrong", "share"),
    ("false_matches", _FM_DIVIDED, "wrong", "divided"),
    ("false_matches", _FM_ROUND, "almost", None),
    ("false_matches", _fm("round(others * rate, 3)"), "almost", None),
    ("false_matches", _fm("listed * rate"), "wrong", None),
    ("false_matches", _fm("others * (rate"), "error", None),
    ("false_matches", _FM.replace("def false_matches(faces, listed, rate):", "def false_matches(faces, rate):"),
     "error", "arguments"),
    ("false_matches", _FM.replace("    return others * rate\n", "    answer = others * rate\n"), "wrong", "no-return"),
    ("false_matches", _FM.replace("    return others * rate\n", "    print(others * rate)\n"), "wrong", "prints"),
    ("false_matches", _FM + "    more = ...\n", "wrong", "dots-left"),
    ("false_matches", "x = 1\n", "wrong", "no-function"),
    ("creep", _CR_START, "empty", None),
    ("creep", "", "empty", None),
    ("creep", _CR, "correct", None),
    ("creep", _cr("purpose != use"), "correct", None),
    ("creep", _cr("not use == purpose"), "correct", None),
    ("creep", _cr("use not in [purpose]"), "correct", None),
    ("creep", _CR_SAME, "wrong", "same"),
    ("creep", _CR_ALL, "wrong", "all"),
    ("creep", _CR_FIRST, "almost", None),
    ("creep", _CR_CROWDS, "almost", None),
    ("creep", _cr("use == \"theft\""), "wrong", None),
    ("creep", _cr("use !="), "error", None),
    ("creep", _CR.replace("def creep(purpose, uses):", "def creep(uses):"), "error", "arguments"),
    ("creep", _CR.replace("    return len(other) / len(uses)\n", "    answer = len(other) / len(uses)\n"), "wrong",
     "no-return"),
    ("creep", _CR.replace("    return len(other) / len(uses)\n", "    print(len(other) / len(uses))\n"), "wrong",
     "prints"),
    ("creep", _CR + "    more = ...\n", "wrong", "dots-left"),
    ("creep", "x = 1\n", "wrong", "no-function"),
]
