# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-deepfakes: trust gives, by Bayes' rule, the probability that a recording that sounds
real is real; with_labels does the same when a share of the fakes carries the label of Article 50(4) of the AI Act;
tipping gives the first share of fakes from which the doubt about a real recording reaches a level.

Sources, read on 4 December 2026.
- Lluis de Nadal and Peter Jančárik, Beyond the deepfake hype: AI, democracy, and "the Slovak case", Harvard Kennedy
  School Misinformation Review, 22 August 2024,
  https://misinforeview.hks.harvard.edu/article/beyond-the-deepfake-hype-ai-democracy-and-the-slovak-case/: "Two
  days before the election"; "Fico's main rival, pro-European candidate Michal Šimečka"; "discussing electoral fraud
  with a prominent journalist"; "circulated widely on pro-Fico Telegram channels ahead of the election"; the silence
  period, "a remnant from the era of legacy media, which prohibits media discussion of election-related
  developments"; "attributing Fico's victory to a deepfake downplays critical factors in Slovakia".
- International Press Institute, Slovakia: Deepfake audio of Denník N journalist offers worrying example of AI abuse,
  https://ipi.media/slovakia-deepfake-audio-of-dennik-n-journalist-offers-worrying-example-of-ai-abuse/: the clip
  imitated Michal Šimečka, chairman of Progressive Slovakia, and the journalist Monika Tódová, spread from Telegram
  to Facebook; "The fake conversation never happened, but the video reached thousands of social network users
  anyway."
- Federal Communications Commission, news release on the Notice of Apparent Liability adopted 23 May 2024,
  https://docs.fcc.gov/public/attachments/DOC-402762A1.pdf: robocalls on 21 January 2024, two days before the
  presidential primary of New Hampshire, that "carried a deepfake audio recording of President Biden's cloned
  voice" and told voters to "save your vote for the November election."; a proposed fine of 6 million dollars for
  the political consultant Steve Kramer, for apparent spoofing violations.
- Al Jazeera, Romania's top court annuls results of presidential election's first round, 6 December 2024,
  https://www.aljazeera.com/news/2024/12/6/romanias-top-court-annuls-results-of-presidential-elections-first-round:
  "has annulled the results of the first round of the presidential election"; "emerged as the frontrunner in the
  first-round vote on November 24"; and PBS NewsHour (AP), 6 December 2024,
  https://www.pbs.org/newshour/world/top-court-annuls-romanias-first-round-of-presidential-voting: declassified
  intelligence alleged a campaign of thousands of social media accounts "to promote Calin Georgescu across platforms
  like TikTok and Telegram". Neither report names a deepfake.
- Nick Clegg, Meta, What We Saw on Our Platforms During 2024's Global Elections, 3 December 2024,
  https://about.fb.com/news/2024/12/2024-global-elections-meta/: "ratings on AI content related to elections,
  politics and social topics represented less than 1%" of all fact-checked misinformation; "these risks did not
  materialize in a significant way".
- Bobby Chesney and Danielle Citron, Deep Fakes: A Looming Challenge for Privacy, Democracy, and National Security,
  California Law Review 107 (2019), 1753, https://www.californialawreview.org/print/deep-fakes-a-looming-challenge-for-privacy-democracy-and-national-security:
  "Imagine a deep fake video, released the day before an election" (page 1757); "And, in what we call the "liar's
  dividend," deep fakes make it easier for liars to avoid accountability for things that are in fact true." (page
  1758).
- Kaylyn Jackson Schiff, Daniel S. Schiff and Natália S. Bueno, The Liar's Dividend: Can Politicians Claim
  Misinformation to Evade Accountability?, American Political Science Review 119(1), 2025, 71-90,
  https://doi.org/10.1017/S0003055423001454: "misinformation about misinformation"; "We administer five survey
  experiments to over 15,000 American adults"; "These strategies are effective against text-based reports of
  scandals, but are largely ineffective against video evidence"; the claims "do not reduce general trust in media".
- Kimberly T. Mai, Sergi Bray, Toby Davies and Lewis D. Griffin, Warning: Humans cannot reliably detect speech
  deepfakes, PLOS ONE 18(8), e0285333, 2 August 2023, https://doi.org/10.1371/journal.pone.0285333: 529 listeners,
  English and Mandarin; "Listeners only correctly spotted the deepfakes 73% of the time"; "participants correctly
  identified bona fide examples 67.78% of the time."; examples of deepfakes beforehand "only improves results
  slightly".
- AI Act, Article 50(4), as in the lesson law-ai-act-transparency: the deployer of a deepfake "shall disclose that
  the content has been artificially generated or manipulated"; Article 50 applies from 2 August 2026.

REAL_PASS and FAKE_PASS are the rates of Mai and others, rounded: 67.78 percent of the real clips were judged real,
and 73 percent of the fakes were spotted, so 27 percent passed as real. The shares of fakes in SHARES and the shares
of labeled fakes in LABELED are made up by the course. The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-deepfakes"
LANGS = ("en", "nl")

# made-up shares of fakes among the recordings of a candidate that go around before an election
SHARES = [0.01, 0.1, 0.3, 0.5, 0.7, 0.9]
# how often a real recording sounds real to listeners, and how often a fake does, in the listening test of Mai and
# others (2023): real numbers, rounded
REAL_PASS = 0.68
FAKE_PASS = 0.27
# made-up shares of the fakes that carry the label of Article 50(4) of the AI Act
LABELED = [0.0, 0.5, 0.9]


def trust(fake_share, real_pass, fake_pass):
    """By Bayes' rule, the probability that a recording that sounds real is real: the way a real recording sounds
    real, divided by both ways a recording can sound real."""
    real = (1 - fake_share) * real_pass
    fake = fake_share * fake_pass
    return real / (real + fake)


def with_labels(fake_share, labeled, real_pass, fake_pass):
    """As trust, when the share labeled of the fakes carries a label: a fake with a label no longer passes as real."""
    real = (1 - fake_share) * real_pass
    fake = fake_share * (1 - labeled) * fake_pass
    return real / (real + fake)


# for each share of fakes, the trust in a recording that sounds real, with the rates of Mai and others
TRUSTS = {share: round(trust(share, REAL_PASS, FAKE_PASS), 3) for share in SHARES}


def tipping(trusts, level):
    """The first share of fakes at which the doubt about a recording that sounds real, 1 - trust, is at least level;
    None when there is none."""
    for share, t in trusts.items():
        if 1 - t >= level:
            return share
    return None


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "trusts": TRUSTS,
        "doubts": {share: round(1 - t, 3) for share, t in TRUSTS.items()},
        "half": round(trust(0.5, REAL_PASS, FAKE_PASS), 4),
        "labels": {(share, labeled): round(with_labels(share, labeled, REAL_PASS, FAKE_PASS), 3)
                   for share in (0.5, 0.9) for labeled in LABELED},
        "tipping": {level: tipping(TRUSTS, level) for level in (0.1, 0.25, 0.5, 0.9)},
        "frequencies": (round(1000 * 0.5 * REAL_PASS), round(1000 * 0.5 * FAKE_PASS)),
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
        "title": "A real recording proves less as fakes spread",
        "axis_y": "P(real | sounds real)",
        "axis_x": "share of fakes among the recordings",
        "legend": ("no labels", "9 in 10 fakes labeled"),
        "gap": ("doubt at 5 in 10 fake: {d}", "room for the liar's dividend"),
        "source": "Pass rates after Mai and others (2023): real 0.68, fake 0.27.",
        "alt": "A line chart. Across, the share of fakes among the recordings, from 0 to 1; up, the probability that "
               "a recording that sounds real is real, by Bayes' rule with the pass rates of Mai and others (2023). "
               "Without labels, the line falls from 1 to 0, slowly at first: {half} when half the recordings are "
               "fake, and {late} when 9 in 10 are. A purple bar marks the doubt of {d} at half fake, the room for "
               "the liar's dividend. A dashed line shows labels on 9 in 10 fakes: it stays high much longer.",
    },
    "nl": {
        "title": "Een echte opname bewijst minder als nep zich verspreidt",
        "axis_y": "P(echt | klinkt echt)",
        "axis_x": "aandeel nep onder de opnamen",
        "legend": ("geen labels", "label op 9 van de 10 nepopnamen"),
        "gap": ("twijfel bij 5 van de 10 nep: {d}", "ruimte voor het liar's dividend"),
        "source": "Slaagkansen naar Mai en anderen (2023): echt 0,68, nep 0,27.",
        "alt": "Een lijngrafiek. Horizontaal het aandeel nep onder de opnamen, van 0 tot 1; verticaal de kans dat een "
               "echt klinkende opname echt is, met de regel van Bayes en de slaagkansen van Mai en anderen "
               "(2023). Zonder labels daalt de lijn van 1 naar 0, eerst langzaam: {half} als de helft van de opnamen "
               "nep is, en {late} bij 9 van de 10. Een paarse balk toont de twijfel van {d} bij de helft nep, de "
               "ruimte voor het liar's dividend. Een gestippelde lijn toont labels op 9 van de 10 nepopnamen en "
               "blijft veel langer hoog.",
    },
}

_IX0, _IX1, _ITOP, _IBOT = 40.0, 310.0, 42.0, 182.0   # the idea picture: the plot's left, right, top and bottom


def _decimal(v: float, lang: str) -> str:
    """A number as text, with a decimal comma in Dutch."""
    text_ = f"{v:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _ix(share: float) -> float:
    return _IX0 + share * (_IX1 - _IX0)


def _iy(p: float) -> float:
    return _IBOT - p * (_IBOT - _ITOP)


def idea_picture(lang: str) -> str:
    """Ink, with purple for the doubt: by Bayes' rule, the probability that a recording that sounds real is real, as
    the share of fakes grows, without labels and with labels on 9 in 10 fakes."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3, loss = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-loss)"
    half = round(trust(0.5, REAL_PASS, FAKE_PASS), 3)
    late = round(trust(0.9, REAL_PASS, FAKE_PASS), 3)
    doubt = round(1 - half, 3)
    parts = [_t(8, 14, w["title"], 11, 700, ink), _t(8, 32, w["axis_y"], 8.5, 600, ink2)]
    for p in (0, 0.5, 1):
        parts += [_t(_IX0 - 5, _iy(p) + 3, _decimal(p, lang), 8, 500, ink3, "end"),
                  _line(_IX0, _iy(p), _IX1, _iy(p), ink3, 0.8 if p == 0 else 0.5, "" if p == 0 else "2 2")]
    for s in (0, 0.25, 0.5, 0.75, 1):
        parts += [_t(_ix(s), _IBOT + 12, _decimal(s, lang), 8, 500, ink3, "middle"),
                  _line(_ix(s), _IBOT, _ix(s), _IBOT + 3, ink3, 0.8)]
    parts.append(_t((_IX0 + _IX1) / 2, _IBOT + 24, w["axis_x"], 8.5, 500, ink2, "middle"))
    steps = [k / 50 for k in range(51)]
    plain = " ".join(f"{_ix(s):.1f},{_iy(trust(s, REAL_PASS, FAKE_PASS)):.1f}" for s in steps[:-1])
    plain += f" {_ix(1):.1f},{_iy(0):.1f}"
    labeled = " ".join(f"{_ix(s):.1f},{_iy(with_labels(s, 0.9, REAL_PASS, FAKE_PASS)):.1f}" for s in steps[:-1])
    labeled += f" {_ix(1):.1f},{_iy(0):.1f}"
    parts += [f'<polyline points="{labeled}" style="fill:none;stroke:{ink3};stroke-width:1.4;stroke-dasharray:4 3">'
              '</polyline>',
              f'<polyline points="{plain}" style="fill:none;stroke:{ink};stroke-width:1.8"></polyline>',
              _line(_ix(0.5), _iy(1), _ix(0.5), _iy(half), loss, 2.4),
              f'<circle cx="{_ix(0.5):.1f}" cy="{_iy(half):.1f}" r="2.6" style="fill:{ink}"></circle>']
    parts += [_line(48, 150, 48, 160, loss, 2.4),
              _t(54, 155, w["gap"][0].format(d=_decimal(doubt, lang)), 8.5, 700, "var(--ea-loss-text)"),
              _t(54, 166, w["gap"][1], 8, 500, ink2)]
    legend_y = _IBOT + 40
    parts += [_line(8, legend_y - 3, 26, legend_y - 3, ink, 1.8), _t(30, legend_y, w["legend"][0], 8, 500, ink2),
              _line(120, legend_y - 3, 138, legend_y - 3, ink3, 1.4, "4 3"),
              _t(142, legend_y, w["legend"][1], 8, 500, ink2),
              _line(8, legend_y + 9, 322, legend_y + 9, ink3, 0.8),
              _t(8, legend_y + 21, w["source"], 8, 500, ink3)]
    alt = w["alt"].format(half=_decimal(half, lang), late=_decimal(late, lang), d=_decimal(doubt, lang))
    return _svg(legend_y + 29, alt, parts)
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
        "yours": {"trust": "your trust", "labels": "your with_labels", "tipping": "your tipping"},
        "alt": {"trust": "For each made-up share of fakes, the probability that a recording that sounds real is real, "
                         "as your trust gives it with the pass rates of Mai and others: {rows}.",
                "labels": "For half and for 9 in 10 of the recordings fake, and for no, half and 9 in 10 of the "
                          "fakes labeled, the probability that a recording that sounds real and has no label is "
                          "real, as your with_labels gives it: {rows}.",
                "tipping": "For each level of doubt, the share of fakes your tipping gives, and the doubt at each "
                           "share: {rows}."},
        "trust": {
            "title": "Your trust, share by share",
            "intro": "For each share of fakes in `C.SHARES`, a bar as long as the trust your `trust` gives, with "
                     "`C.REAL_PASS` and `C.FAKE_PASS`. The gray line is the course's trust.",
            "none": "No picture yet: once your function gives a number for each share, it appears here.",
            "right": "Right: with 1 fake in 100, a recording that sounds real is real with probability 0.996; with 9 "
                     "in 10, only 0.219. The more fakes go around, the less a real recording proves.",
            "prior": "Your bars are all the same: your answer leaves out how common fakes are. Where does "
                     "`fake_share` come in?",
            "flip": "Your bars grow as fakes become more common: you give the probability that the recording is "
                    "fake. Which way goes on top?",
            "sum": "Your bars give how often a recording sounds real at all. Which part of it comes from real "
                   "recordings?",
            "odds": "Your bars run off the scale: you divide by the fake way only. What do you divide `real` by?",
            "real": "Your bars are too short: `real` alone is not yet given that the recording sounds real. What do "
                    "you divide it by?",
            "off": "Some bars differ from the course's trust. Do you divide `real` by the sum of `real` and `fake`?",
            "elsewhere": "Right for these shares, but not for every case of the check. Do you divide `real` by the "
                         "sum of `real` and `fake`?",
            "head": "probability that a recording that sounds real is real",
            "row": "{p}% fake",
            "count": "right for {n} of 6 bars",
        },
        "labels": {
            "title": "Your with_labels, label by label",
            "intro": "For half and for 9 in 10 of the recordings fake, a bar as long as the trust your "
                     "`with_labels` gives, for each share of labeled fakes in `C.LABELED`. The gray line is the "
                     "course's trust.",
            "none": "No picture yet: once your function gives a number for each share, it appears here.",
            "right": "Right: when half the recordings are fake, labels on 9 in 10 fakes raise the trust from 0.716 "
                     "to 0.962. But only honest makers label their fakes.",
            "flip": "Your bars fall as more fakes carry a label: in your line, the labeled fakes stay hidden. Which "
                    "fakes still fool listeners?",
            "ignore": "Your bars stay the same for every share of labels: your line leaves the labels out. Which "
                      "fakes stay hidden?",
            "minus": "Your bars run past 1: you take `labeled` off the share of all recordings. Which part of the "
                     "fakes carries no label?",
            "pass": "Your bars are too short: a fake without a label still has to sound real. Which rate is "
                    "missing?",
            "off": "Some bars differ from the course's trust. Does your line multiply `fake_share` by the part "
                   "without a label, and by `fake_pass`?",
            "elsewhere": "Right for these shares, but not for every case of the check. Does your line use the "
                         "`fake_pass` of each call?",
            "head": "trust in a recording that sounds real and has no label",
            "groups": {0.5: "half fake", 0.9: "9 in 10 fake"},
            "rows": {0.0: "no fakes labeled", 0.5: "half labeled", 0.9: "9 in 10 labeled"},
            "count": "right for {n} of 6 bars",
        },
        "tipping": {
            "title": "Your tipping, level by level",
            "intro": "The doubt for each share of fakes in `C.TRUSTS`, and, for each level, the share your "
                     "`tipping` gives, in blue. A gray frame marks the share the course gives.",
            "none": "No picture yet: once your function gives a share or `None` for each level, it appears here.",
            "right": "Right: a doubt of 0.1 comes at 3 fakes in 10, and a doubt of one half only at 9 in 10. A doubt "
                     "of 0.9 never comes, so `tipping` gives `None`.",
            "trust": "You give the first share for every level: your condition already holds at the start. What is "
                     "the doubt, and when is it at least the level?",
            "share": "You compare the share of fakes with the level. Where is the doubt in your condition?",
            "off": "Some levels differ from the course's. Does your condition hold when the doubt, one minus `t`, "
                   "is at least `level`?",
            "elsewhere": "Right for these levels, but not for every case of the check: in one, a doubt is exactly at "
                         "the level. Does it count?",
            "doubt": "doubt",
            "level": "at least {v}",
            "nothing": "None",
            "extra": "Your function also gives: {names}",
            "count": "right for {n} of 4 levels",
        },
    },
    "nl": {
        "yours": {"trust": "jouw trust", "labels": "jouw with_labels", "tipping": "jouw tipping"},
        "alt": {"trust": "Voor elk verzonnen aandeel nep de kans dat een echt klinkende opname echt is, zoals "
                         "jouw trust het geeft met de slaagkansen van Mai en anderen: {rows}.",
                "labels": "Voor de helft en voor 9 van de 10 opnamen nep, en voor geen, de helft en 9 van de 10 "
                          "nepopnamen met een label, de kans dat een echt klinkende opname zonder label echt "
                          "is, zoals jouw with_labels het geeft: {rows}.",
                "tipping": "Voor elk niveau van twijfel het aandeel nep volgens jouw tipping, en de twijfel bij elk "
                           "aandeel: {rows}."},
        "trust": {
            "title": "Jouw trust, aandeel voor aandeel",
            "intro": "Voor elk aandeel nep in `C.SHARES` een balk zo lang als het vertrouwen volgens jouw `trust`, "
                     "met `C.REAL_PASS` en `C.FAKE_PASS`. De grijze lijn is het vertrouwen van de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elk aandeel een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: bij 1 nepopname op de 100 is een echt klinkende opname echt met kans 0,996; bij 9 "
                     "van de 10 nog maar 0,219. Hoe meer nep er rondgaat, hoe minder een echte opname bewijst.",
            "prior": "Je balken zijn allemaal gelijk: je antwoord laat weg hoe vaak nep voorkomt. Waar komt "
                     "`fake_share` in je antwoord?",
            "flip": "Je balken groeien naarmate nep vaker voorkomt: je geeft de kans dat de opname nep is. Welke "
                    "manier komt boven de deelstreep?",
            "sum": "Je balken geven hoe vaak een opname überhaupt echt klinkt. Welk deel daarvan komt van echte "
                   "opnamen?",
            "odds": "Je balken lopen van de schaal: je deelt alleen door de nepmanier. Waardoor deel je `real`?",
            "real": "Je balken zijn te kort: `real` alleen is nog niet gegeven dat de opname echt klinkt. Waardoor "
                    "deel je `real`?",
            "off": "Sommige balken wijken af van het vertrouwen van de course. Deel je `real` door de som van `real` "
                   "en `fake`?",
            "elsewhere": "Goed voor deze aandelen, maar niet voor elk geval van de check. Deel je `real` door de som "
                         "van `real` en `fake`?",
            "head": "kans dat een echt klinkende opname echt is",
            "row": "{p}% nep",
            "count": "goed voor {n} van de 6 balken",
        },
        "labels": {
            "title": "Jouw with_labels, label voor label",
            "intro": "Voor de helft en voor 9 van de 10 opnamen nep een balk zo lang als het vertrouwen volgens jouw "
                     "`with_labels`, voor elk aandeel nepopnamen met een label in `C.LABELED`. De grijze lijn is het "
                     "vertrouwen van de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elk aandeel een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: als de helft van de opnamen nep is, brengen labels op 9 van de 10 nepopnamen het "
                     "vertrouwen van 0,716 naar 0,962. Alleen oprechte makers zetten een label op een nepopname.",
            "flip": "Je balken dalen naarmate meer nepopnamen een label hebben: in je regel blijven juist de "
                    "nepopnamen met een label verborgen. Welke nepopnamen misleiden luisteraars nog?",
            "ignore": "Je balken blijven gelijk bij elk aandeel labels: je regel laat de labels weg. Welke "
                      "nepopnamen blijven verborgen?",
            "minus": "Je balken lopen voorbij 1: je haalt `labeled` van het aandeel van alle opnamen af. Welk deel van "
                     "de nepopnamen heeft geen label?",
            "pass": "Je balken zijn te kort: een nepopname zonder label moet nog steeds echt klinken. Welke kans "
                    "ontbreekt?",
            "off": "Sommige balken wijken af van het vertrouwen van de course. Vermenigvuldigt je regel `fake_share` "
                   "met het deel zonder label, en met `fake_pass`?",
            "elsewhere": "Goed voor deze aandelen, maar niet voor elk geval van de check. Gebruikt je regel de "
                         "`fake_pass` van elke aanroep?",
            "head": "vertrouwen in een echt klinkende opname zonder label",
            "groups": {0.5: "de helft nep", 0.9: "9 van de 10 nep"},
            "rows": {0.0: "geen nep met label", 0.5: "de helft met label", 0.9: "9 van de 10 met label"},
            "count": "goed voor {n} van de 6 balken",
        },
        "tipping": {
            "title": "Jouw tipping, niveau voor niveau",
            "intro": "De twijfel bij elk aandeel nep in `C.TRUSTS`, en per niveau het aandeel volgens jouw "
                     "`tipping`, in het blauw. Een grijs kader toont het aandeel volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elk niveau een aandeel of `None` geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: een twijfel van 0,1 komt bij 3 van de 10 nep, en een twijfel van de helft pas bij 9 van "
                     "de 10. Een twijfel van 0,9 komt nooit, en dan geeft `tipping` de waarde `None`.",
            "trust": "Je geeft het eerste aandeel bij elk niveau: je voorwaarde klopt al bij het begin. Wat is de "
                     "twijfel, en wanneer is de twijfel minstens het niveau?",
            "share": "Je vergelijkt het aandeel nep met het niveau. Waar staat de twijfel in je voorwaarde?",
            "off": "Sommige niveaus wijken af van de course. Klopt je voorwaarde als de twijfel, één min `t`, "
                   "minstens `level` is?",
            "elsewhere": "Goed voor deze niveaus, maar niet voor elk geval van de check: in één geval ligt een "
                         "twijfel precies op het niveau. Telt de twijfel dan mee?",
            "doubt": "twijfel",
            "level": "minstens {v}",
            "nothing": "None",
            "extra": "Je functie geeft ook: {names}",
            "count": "goed voor {n} van de 4 niveaus",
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


def _bar(x0: float, px: float, value, want, y: float, good: bool, top: float) -> list:
    """The learner's factor as a bar from x0, blue when right and purple when it differs from the course, with the
    course's factor as a gray line; a bar past the scale stops at its end."""
    pred, loss, ink, ink2, ink3 = _COLORS
    end = x0 + min(max(value, 0), top) * px
    return [_rect(x0, y - 4.5, max(end - x0, 0.8), 9, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                  pred if good else loss, rx=1),
            _line(x0 + want * px, y - 7, x0 + want * px, y + 7, ink3, 1.6)]



def _ticks(parts: list, x0: float, px: float, top: float, bottom: float, lang: str) -> None:
    """The ticks 0, 0.5 and 1 with their grid lines, from top to bottom, with a decimal comma in Dutch."""
    ink3 = _COLORS[4]
    for v in (0, 0.5, 1):
        parts += [_t(x0 + v * px, top - 4, _decimal(v, lang), 8, 500, ink3, "middle"),
                  _line(x0 + v * px, top, x0 + v * px, bottom, ink3, 0.8 if v == 0 else 0.5, "" if v == 0 else "2 2")]


def _value_cell(v) -> str:
    """The learner's number in a cell, rounded to three decimals, as Python writes it."""
    v = _py(v)
    return _learner(round(v, 3) if isinstance(v, float) else v)


_BX, _BPX = 92.0, 170.0   # the bars: where the scale starts, and the pixels for a probability of 1


def _trust_variant(make) -> list:
    """For each share of fakes, make(real, fake) in the place of the course's trust."""
    out = []
    for share in SHARES:
        real, fake = (1 - share) * REAL_PASS, share * FAKE_PASS
        out.append(make(real, fake))
    return out


def trust_picture(seen) -> str:
    """For each made-up share of fakes, a bar as long as the trust the learner's function gives with the pass rates
    of Mai and others, with a cell with it and the course's trust as a gray line."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["trust"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(lambda: [fn(share, REAL_PASS, FAKE_PASS) for share in SHARES])
    if type(got) is not list or not all(_number(g) for g in got):
        return _none(w)
    values = [_py(g) for g in got]
    want = [trust(share, REAL_PASS, FAKE_PASS) for share in SHARES]
    good = [check.same_value(g, v) for g, v in zip(values, want)]
    off = not all(good)
    parts = [_t(8, 30, w["head"], 8, 600, _COLORS[3])]
    bottom = 46 + 15 * len(SHARES) + 8
    _ticks(parts, _BX, _BPX, 46, bottom, lang)
    alt_rows = []
    for k, share in enumerate(SHARES):
        y = 46 + 15 * (k + 1)
        row = w["row"].format(p=round(share * 100))
        parts.append(_t(16, y + 3, row, 8, 500, _COLORS[3]))
        parts += _bar(_BX, _BPX, values[k], want[k], y, good[k], 1.0)
        parts += _number_cell(286, y - 5.5, _value_cell(values[k]), good[k], 36)
        alt_rows.append(f"{row} {_value_cell(values[k])}")
    height = _foot(w, parts, bottom + 6, sum(good), off, [])
    if off:
        key = _which(values, {"prior": [REAL_PASS / (REAL_PASS + FAKE_PASS)] * len(SHARES),
                              "flip": _trust_variant(lambda r, f: f / (r + f)),
                              "sum": _trust_variant(lambda r, f: r + f),
                              "odds": _trust_variant(lambda r, f: r / f),
                              "real": _trust_variant(lambda r, f: r)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, trust):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("trust", lang, parts, height, off, alt_rows, note)


_GROUPS = (0.5, 0.9)   # with_labels: the shares of fakes of the picture


def _labels_variant(make) -> list:
    """For each share of fakes and share of labels, make(share, labeled) as the fake way, in the place of the
    course's."""
    out = []
    for share in _GROUPS:
        for labeled in LABELED:
            real = (1 - share) * REAL_PASS
            out.append(real / (real + make(share, labeled)))
    return out


def labels_picture(seen) -> str:
    """For half and for 9 in 10 of the recordings fake, and each share of labeled fakes, a bar as long as the trust
    the learner's function gives, with a cell with it and the course's trust as a gray line."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["labels"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(lambda: [fn(share, labeled, REAL_PASS, FAKE_PASS) for share in _GROUPS for labeled in LABELED])
    if type(got) is not list or not all(_number(g) for g in got):
        return _none(w)
    values = [_py(g) for g in got]
    want = [with_labels(share, labeled, REAL_PASS, FAKE_PASS) for share in _GROUPS for labeled in LABELED]
    good = [check.same_value(g, v) for g, v in zip(values, want)]
    off = not all(good)
    parts = [_t(8, 30, w["head"], 8, 600, _COLORS[3])]
    bottom = 46 + 15 * (len(LABELED) + 1) * len(_GROUPS) + 4
    _ticks(parts, _BX, _BPX, 46, bottom, lang)
    alt_rows, y, k = [], 46, 0
    for share in _GROUPS:
        y += 15
        parts.append(_t(8, y + 3, w["groups"][share], 8.5, 700, _COLORS[2]))
        for labeled in LABELED:
            y += 15
            parts.append(_t(16, y + 3, w["rows"][labeled], 8, 500, _COLORS[3]))
            parts += _bar(_BX, _BPX, values[k], want[k], y, good[k], 1.0)
            parts += _number_cell(286, y - 5.5, _value_cell(values[k]), good[k], 36)
            alt_rows.append(f"{w['groups'][share]}, {w['rows'][labeled]}: {_value_cell(values[k])}")
            k += 1
    height = _foot(w, parts, bottom + 6, sum(good), off, [])
    if off:
        key = _which(values, {"flip": _labels_variant(lambda s, lab: s * lab * FAKE_PASS),
                              "ignore": _labels_variant(lambda s, lab: s * FAKE_PASS),
                              "minus": _labels_variant(lambda s, lab: (s - lab) * FAKE_PASS),
                              "pass": _labels_variant(lambda s, lab: s * (1 - lab))})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, with_labels):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("labels", lang, parts, height, off, alt_rows, note)


_LEVELS = (0.1, 0.25, 0.5, 0.9)   # tipping: the levels of the picture
_PX0, _PSTEP, _PW = 96.0, 32.0, 28.0   # tipping: where the columns start, their step and their width


def _tipping_variant(test) -> list:
    """tipping on C.TRUSTS for each level, with test(share, t, level) in the place of the course's condition."""
    out = []
    for level in _LEVELS:
        out.append(next((share for share, t in TRUSTS.items() if test(share, t, level)), None))
    return out


def tipping_picture(seen) -> str:
    """The doubt for each share of fakes, and for each level a row of cells, one per share and one for None: the
    learner's answer filled, the course's framed in gray."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["tipping"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(lambda: [fn(copy.deepcopy(TRUSTS), level) for level in _LEVELS])
    if type(got) is not list or not all(_py(g) is None or _number(g) for g in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    mine = [_py(g) for g in got]
    want = [tipping(TRUSTS, level) for level in _LEVELS]
    good = [(a is None and b is None) or (a is not None and b is not None and check.same_value(a, b))
            for a, b in zip(mine, want)]
    columns = list(SHARES) + [None]
    extra = sorted({_written(v) for v in mine if v is not None and not any(
        s is not None and check.same_value(v, s) for s in SHARES)})
    off = not all(good) or bool(extra)
    parts = []
    for j, share in enumerate(columns):
        x = _PX0 + _PSTEP * j + _PW / 2
        head = w["nothing"] if share is None else f"{round(share * 100)}%"
        parts.append(_t(x, 32, head, 8, 600, ink2, "middle", font=_MONO if share is None else ""))
    parts.append(_t(8, 48, w["doubt"], 8.5, 700, ink))
    for j, share in enumerate(SHARES):
        parts.append(_t(_PX0 + _PSTEP * j + _PW / 2, 48, _decimal(round(1 - TRUSTS[share], 3), lang), 8, 500, ink2,
                        "middle"))
    alt_rows = []
    for i, level in enumerate(_LEVELS):
        y = 58 + 18 * i
        label_ = w["level"].format(v=_decimal(level, lang))
        parts.append(_t(8, y + 9, label_, 8.5, 500, ink))
        for j, share in enumerate(columns):
            x = _PX0 + _PSTEP * j
            if share is None:
                hit = mine[i] is None
                course = want[i] is None
            else:
                hit = mine[i] is not None and check.same_value(mine[i], share)
                course = want[i] is not None and check.same_value(want[i], share)
            if hit:
                parts.append(_rect(x, y, _PW, 12, "var(--ea-pred-wash)" if good[i] else "var(--ea-loss-wash)",
                                   pred if good[i] else loss, rx=2))
            else:
                parts.append(_rect(x, y, _PW, 12, "none", ink3, "1 2", rx=2))
            if course:
                parts.append(_rect(x - 2.5, y - 2.5, _PW + 5, 17, "none", ink3, rx=3))
        alt_rows.append(f"{label_}: {_written(mine[i])}")
    height = _foot(w, parts, 58 + 18 * len(_LEVELS) + 2, sum(good), off, extra)
    if off:
        key = _which(mine, {"trust": _tipping_variant(lambda s, t, lv: t >= lv),
                            "share": _tipping_variant(lambda s, t, lv: s >= lv)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, tipping):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("tipping", lang, parts, height, off, alt_rows, note)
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




_TRUSTS = Named(TRUSTS, "C.TRUSTS")


def _tr(fill: str) -> str:
    return ("def trust(fake_share, real_pass, fake_pass):\n    real = (1 - fake_share) * real_pass\n"
            f"    fake = fake_share * fake_pass\n    return {fill}\n")


_TR_START = _tr("...")
_TR = _tr("real / (real + fake)")
_TR_FIXED = _tr("real_pass / (real_pass + fake_pass)")   # almost: right where half the recordings are fake
_TR_FLIP = _tr("fake / (real + fake)")
_TR_SUM = _tr("real + fake")
_TR_ODDS = _tr("real / fake")
_TR_REAL = _tr("real")
_TR_NAME = _tr("real / (real + fakes)")


def _wl(fill: str) -> str:
    return ("def with_labels(fake_share, labeled, real_pass, fake_pass):\n    real = (1 - fake_share) * real_pass\n"
            f"    fake = {fill}\n    return real / (real + fake)\n")


_WL_START = _wl("...")
_WL = _wl("fake_share * (1 - labeled) * fake_pass")
_WL_FIXED = _wl("fake_share * labeled * fake_pass")   # almost: right where half the fakes carry a label
_WL_IGNORE = _wl("fake_share * fake_pass")
_WL_MINUS = _wl("(fake_share - labeled) * fake_pass")
_WL_PASS = _wl("fake_share * (1 - labeled)")
_WL_NAME = _wl("fake_share * (1 - label) * fake_pass")


def _tp(fill: str) -> str:
    return ("def tipping(trusts, level):\n    for share, t in trusts.items():\n"
            f"        if {fill}:\n            return share\n    return None\n")


_TP_START = _tp("...")
_TP = _tp("1 - t >= level")
_TP_FIXED = _tp("1 - t > level")   # almost: right unless the doubt is exactly at the level
_TP_TRUST = _tp("t >= level")
_TP_BELOW = _tp("1 - t <= level")
_TP_SHARE = _tp("share >= level")
_TP_NAME = _tp("doubt >= level")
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
    "trust": FunctionBox(
        name="trust",
        function="trust",
        start=_TR_START,
        solution=_TR,
        visible=[(0.5, 0.68, 0.27), (0.5, 0.9, 0.1)],
        hidden=[(0.01, 0.68, 0.27), (0.9, 0.68, 0.27), (0.2, 1.0, 1.0), (0.0, 0.68, 0.27), (1.0, 0.68, 0.27)],
        show=_shown,
        first=[_DOTS],
        picture=trust_picture,
        mistakes=[
            Mistake("flip", wrong=_TR_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: you divide the fake way by both ways, and "
                       "that is the probability that the recording is fake. Which way do you ask about?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt de nepmanier door beide manieren, en "
                       "dat is de kans dat de opname nep is. Naar welke manier vraag je?"),
            Mistake("sum", wrong=_TR_SUM,
                    en="`{call}` gives {got}, and it should give {want}: `real + fake` is how often a recording "
                       "sounds real at all. Which part of it comes from real recordings?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `real + fake` is hoe vaak een opname "
                       "überhaupt echt klinkt. Welk deel daarvan komt van echte opnamen?"),
            Mistake("odds", wrong=_TR_ODDS,
                    en="`{call}` gives {got}, and it should give {want}: you divide the real way by the fake way "
                       "only, and that gives how many times as likely real is, not a probability. What do you "
                       "divide `real` by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt de echte manier alleen door de "
                       "nepmanier; zo krijg je hoeveel keer zo waarschijnlijk echt is, geen kans. Waardoor deel je "
                       "`real`?"),
            Mistake("real", wrong=_TR_REAL,
                    en="`{call}` gives {got}, and it should give {want}: `real` alone is the probability that a "
                       "recording is real and sounds real, not yet given that it sounds real. What do you divide "
                       "it by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `real` alleen is de kans dat een opname echt "
                       "is en echt klinkt, nog niet gegeven dat de opname echt klinkt. Waardoor deel je `real`?"),
            Mistake("name", error=_name_error(("fakes",)),
                    en="With `{call}`, your function stops with a `NameError`: your function has no name `fakes`. "
                       "What does the line above `return` call the fake way?",
                    nl="Met `{call}` stopt je functie met een `NameError`: je functie kent geen naam `fakes`. Hoe "
                       "heet de nepmanier in de regel boven `return`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with Bayes' rule: `real`, divided by `real` and `fake` together.",
                      "nl": "Vervang de `...` door de regel van Bayes: `real`, gedeeld door `real` en `fake` samen."},
            "arguments": _args_text("fake_share, real_pass, fake_pass", {"en": "three probabilities",
                                                                        "nl": "drie kansen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you divide `real` by the sum of both "
                            "ways?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deel je `real` door de som van beide "
                            "manieren?"},
            "almost": {"en": "Right for the cases the check shows first, where half the recordings are fake. But "
                             "`{call}` gives {got}, and it should give {want}. Does your answer use how common fakes "
                             "are?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar is de helft van de "
                             "opnamen nep. Alleen geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je "
                             "antwoord hoe vaak nep voorkomt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: at which share of fakes does the trust first "
                              "fall below 0.75?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welk aandeel nep zakt het vertrouwen "
                              "voor het eerst onder 0,75?"},
        },
    ),
    "labels": FunctionBox(
        name="labels",
        function="with_labels",
        start=_WL_START,
        solution=_WL,
        visible=[(0.5, 0.5, 0.68, 0.27), (0.9, 0.5, 0.68, 0.27)],
        hidden=[(0.5, 0.9, 0.68, 0.27), (0.9, 0.0, 0.68, 0.27), (0.3, 1.0, 0.68, 0.27), (0.5, 0.2, 1.0, 1.0)],
        show=_shown,
        first=[_DOTS],
        picture=labels_picture,
        mistakes=[
            Mistake("ignore", wrong=_WL_IGNORE,
                    en="`{call}` gives {got}, and it should give {want}: your line leaves the labels out, so every "
                       "fake can still pass as real. Which fakes stay hidden?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je regel laat de labels weg, en zo kan elke "
                       "nepopname nog echt klinken. Welke nepopnamen blijven verborgen?"),
            Mistake("minus", wrong=_WL_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: you take `labeled` off the share of fakes, "
                       "but `labeled` is a share of the fakes, not of all recordings. Which part of the fakes "
                       "carries no label?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je haalt `labeled` van het aandeel nep af, en "
                       "`labeled` is een deel van de nepopnamen, niet van alle opnamen. Welk deel van de "
                       "nepopnamen heeft geen label?"),
            Mistake("pass", wrong=_WL_PASS,
                    en="`{call}` gives {got}, and it should give {want}: a fake without a label still has to sound "
                       "real before it fools anyone. Which rate is missing from your line?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een nepopname zonder label moet nog steeds "
                       "echt klinken om iemand te misleiden. Welke kans ontbreekt in je regel?"),
            Mistake("name", error=_name_error(("label",)),
                    en="With `{call}`, your function stops with a `NameError`: your function has no name `label`. "
                       "What does the `def` line call the share of labeled fakes?",
                    nl="Met `{call}` stopt je functie met een `NameError`: je functie kent geen naam `label`. Hoe "
                       "heet het aandeel nepopnamen met een label in de `def`-regel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the probability that a recording is fake, carries no label and "
                            "still sounds real.",
                      "nl": "Vervang de `...` door de kans dat een opname nep is, geen label heeft en toch echt "
                            "klinkt."},
            "arguments": _args_text("fake_share, labeled, real_pass, fake_pass", {"en": "four probabilities",
                                                                                 "nl": "vier kansen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your line multiply the share of "
                            "fakes by the part without a label, and by `fake_pass`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldigt je regel het aandeel nep "
                            "met het deel zonder label, en met `fake_pass`?"},
            "almost": {"en": "Right for the cases the check shows first, where half the fakes carry a label. But "
                             "`{call}` gives {got}, and it should give {want}. Which fakes stay hidden: those with a "
                             "label, or those without?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar heeft de helft van de "
                             "nepopnamen een label. Alleen geeft `{call}` {got}, en het moet {want} zijn. Welke "
                             "nepopnamen blijven verborgen: met een label, of zonder?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how much do labels on 9 in 10 fakes add to "
                              "the trust when half the recordings are fake?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel voegen labels op 9 van de 10 "
                              "nepopnamen toe aan het vertrouwen, als de helft van de opnamen nep is?"},
        },
    ),
    "tipping": FunctionBox(
        name="tipping",
        function="tipping",
        start=_TP_START,
        solution=_TP,
        visible=[(_TRUSTS, 0.25), (_TRUSTS, 0.1)],
        hidden=[(_TRUSTS, 0.5), (_TRUSTS, 0.9), (_named({0.1: 0.9, 0.5: 0.5, 0.9: 0.1}), 0.5),
                (_named({0.2: 0.6}), 0.4), (_named({0.3: 0.5}), 0.2), (_named({}), 0.2)],
        show=_shown,
        first=[_DOTS],
        picture=tipping_picture,
        mistakes=[
            Mistake("trust", wrong=_TP_TRUST,
                    en="`{call}` gives {got}, and it should give {want}: you compare the trust `t` itself with the "
                       "level, so the first share already counts. What is the doubt about a recording that sounds "
                       "real?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt het vertrouwen `t` zelf met het "
                       "niveau, en zo telt het eerste aandeel al. Wat is de twijfel over een opname met een echte "
                       "klank?"),
            Mistake("below", wrong=_TP_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: you give back the first share where the "
                       "doubt is still at most the level. From which share is the doubt at least the level?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft het eerste aandeel terug met een "
                       "twijfel van hoogstens het niveau. Vanaf welk aandeel is de twijfel minstens het niveau?"),
            Mistake("share", wrong=_TP_SHARE,
                    en="`{call}` gives {got}, and it should give {want}: you compare the share of fakes with the "
                       "level, not the doubt. Where is the trust of each share in your loop?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt het aandeel nep met het niveau, "
                       "niet de twijfel. Waar staat het vertrouwen bij elk aandeel in je loop?"),
            Mistake("name", error=_name_error(("doubt",)),
                    en="With `{call}`, your function stops with a `NameError`: your function has no name `doubt`. "
                       "How do you write the doubt with `t`?",
                    nl="Met `{call}` stopt je functie met een `NameError`: je functie kent geen naam `doubt`. Hoe "
                       "schrijf je de twijfel met `t`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition: the doubt about a recording that sounds real is "
                            "at least `level`.",
                      "nl": "Vervang de `...` door de voorwaarde: de twijfel over een echt klinkende opname is "
                            "minstens `level`."},
            "arguments": _args_text("trusts, level", {"en": "a dict of trusts and a level",
                                                     "nl": "een dict met vertrouwen en een niveau"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold when the doubt, "
                            "one minus `t`, is at least `level`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde als de twijfel, één "
                            "min `t`, minstens `level` is?"},
            "almost": {"en": "Right for the cases the check shows first, where no doubt is exactly at the level. But "
                             "`{call}` gives {got}, and it should give {want}. Does a doubt exactly at the level "
                             "count?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar ligt geen twijfel precies "
                             "op het niveau. Alleen geeft `{call}` {got}, en het moet {want} zijn. Telt een twijfel "
                             "precies op het niveau mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: at which share of fakes does the doubt first "
                              "reach one half?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welk aandeel nep bereikt de twijfel "
                              "voor het eerst de helft?"},
        },
    ),
}

REQUIRED = ["trust", "labels", "tipping", "recall"]

CASES = [
    ("trust", _TR_START, "empty", None),
    ("trust", "", "empty", None),
    ("trust", _TR, "correct", None),
    ("trust", _tr("real / (fake + real)"), "correct", None),
    ("trust", _tr("real * 1 / (real + fake)"), "correct", None),
    ("trust", _TR_FIXED, "almost", None),
    ("trust", _TR_FLIP, "wrong", "flip"),
    ("trust", _TR_SUM, "wrong", "sum"),
    ("trust", _TR_ODDS, "wrong", "odds"),
    ("trust", _TR_REAL, "wrong", "real"),
    ("trust", _tr("real / (real - fake)"), "wrong", None),
    ("trust", _TR_NAME, "error", "name"),
    ("trust", _tr("real / (real + fake"), "error", None),
    ("trust", _TR.replace("def trust(fake_share, real_pass, fake_pass):", "def trust(fake_share):"), "error",
     "arguments"),
    ("trust", _TR.replace("    return real / (real + fake)\n", "    answer = real / (real + fake)\n"), "wrong",
     "no-return"),
    ("trust", _TR.replace("    return real / (real + fake)\n", "    print(real / (real + fake))\n"), "wrong",
     "prints"),
    ("trust", _TR + "    more = ...\n", "wrong", "dots-left"),
    ("trust", "x = 1\n", "wrong", "no-function"),
    ("labels", _WL_START, "empty", None),
    ("labels", "", "empty", None),
    ("labels", _WL, "correct", None),
    ("labels", _wl("fake_share * fake_pass * (1 - labeled)"), "correct", None),
    ("labels", _wl("(fake_share - fake_share * labeled) * fake_pass"), "correct", None),
    ("labels", _WL_FIXED, "almost", None),
    ("labels", _WL_IGNORE, "wrong", "ignore"),
    ("labels", _WL_MINUS, "wrong", "minus"),
    ("labels", _WL_PASS, "wrong", "pass"),
    ("labels", _wl("fake_share * (1 + labeled) * fake_pass"), "wrong", None),
    ("labels", _WL_NAME, "error", "name"),
    ("labels", _wl("fake_share * (1 - labeled * fake_pass"), "error", None),
    ("labels", _WL.replace("def with_labels(fake_share, labeled, real_pass, fake_pass):",
                           "def with_labels(fake_share, labeled):"), "error", "arguments"),
    ("labels", _WL.replace("    return real / (real + fake)\n", "    answer = real / (real + fake)\n"), "wrong",
     "no-return"),
    ("labels", _WL.replace("    return real / (real + fake)\n", "    print(real / (real + fake))\n"), "wrong",
     "prints"),
    ("labels", _WL + "    more = ...\n", "wrong", "dots-left"),
    ("labels", "x = 1\n", "wrong", "no-function"),
    ("tipping", _TP_START, "empty", None),
    ("tipping", "", "empty", None),
    ("tipping", _TP, "correct", None),
    ("tipping", _tp("t <= 1 - level"), "correct", None),
    ("tipping", _tp("level <= 1 - t"), "correct", None),
    ("tipping", _TP_FIXED, "almost", None),
    ("tipping", _TP_TRUST, "wrong", "trust"),
    ("tipping", _TP_BELOW, "wrong", "below"),
    ("tipping", _TP_SHARE, "wrong", "share"),
    ("tipping", _tp("t <= level"), "wrong", None),
    ("tipping", _TP_NAME, "error", "name"),
    ("tipping", _tp("1 - t >= level)"), "error", None),
    ("tipping", _TP.replace("def tipping(trusts, level):", "def tipping(trusts):"), "error", "arguments"),
    ("tipping", _TP.replace("            return share\n", "            answer = share\n"), "wrong", "unreached"),
    ("tipping", _TP.replace("            return share\n", "            print(share)\n"), "wrong", "prints"),
    ("tipping", _TP + "    more = ...\n", "wrong", "dots-left"),
    ("tipping", "x = 1\n", "wrong", "no-function"),
]
