"""Checks of the lesson law-ai-act-biometrics: emotion_ban says whether Article 5(1)(f) of the AI Act forbids an emotion
recognition use; police_ban says whether Article 5(1)(h) forbids a use of remote biometric identification by the police;
verdict says whether a biometric use is forbidden, high-risk or allowed with fewer rules.

Sources, read on 2 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, after the changes of the Digital Omnibus on AI (Regulation (EU) 2026/1744).
- Regulation (EU) 2024/1689, Article 5, read at the AI Act Service Desk of the European Commission (consolidated "as at
  27 July 2026", with new points (ba) and (bb) marked) and in the consolidated text on EUR-Lex (CELEX
  02024R1689-20260727, which marks no change in paragraphs 2 to 5). Paragraph 1 forbids placing on the market, putting
  into service for this purpose, or using: (e) AI systems that "create or expand facial recognition databases through
  the untargeted scraping of facial images" from the internet or CCTV footage; (f) AI systems "to infer emotions of a
  natural person in the areas of workplace and education institutions", except where the system is intended for
  medical or safety reasons; (g) "biometric categorisation systems that categorise individually natural persons based
  on their biometric data" to deduce or infer their race, political opinions, trade union membership, religious or
  philosophical beliefs, sex life or sexual orientation, not counting the labelling or filtering of lawfully acquired
  biometric datasets, or categorising biometric data in law enforcement; (h) the use of "'real-time' remote biometric
  identification systems in publicly accessible spaces for the purposes of law enforcement", unless strictly necessary
  for one of three objectives: (i) the targeted search for specific victims of abduction, trafficking in human beings
  or sexual exploitation, and the search for missing persons; (ii) the prevention of a specific, substantial and
  imminent threat to life or physical safety, or of a genuine and present or foreseeable terrorist attack; (iii) the
  localisation or identification of a person suspected of a criminal offence of Annex II punishable by "a custodial
  sentence or a detention order for a maximum period of at least four years". The new points (ba) and (bb) forbid
  systems that make realistic intimate or sexually explicit images of an identifiable person "without that person's
  freely-given, specific, informed, unambiguous and explicit consent", and child sexual abuse material.
- Article 5(2): the use under (h) is "only to confirm the identity of the specifically targeted individual", weighing
  the harm if the system is not used against the consequences for the rights of everyone concerned; it "shall be
  authorised only if the law enforcement authority has completed a fundamental rights impact assessment" (Article 27)
  and "has registered the system in the EU database according to Article 49". Article 5(3): each use "shall be subject
  to a prior authorisation granted by a judicial authority" or an independent administrative authority whose decision
  is binding; in a duly justified urgency the use may start, provided "such authorisation is requested without undue
  delay, at the latest within 24 hours"; when it is rejected, "the use shall be stopped with immediate effect" and its
  data and results are deleted; "No decision that produces an adverse legal effect on a person may be taken based
  solely on the output" of the system. Article 5(5): "A Member State may decide to provide for the possibility to fully
  or partially authorise the use", and "Member States may introduce, in accordance with Union law, more restrictive
  laws".
- Article 113, same consolidation: "Chapters I and II shall apply from 2 February 2025", except the new points (ba)
  and (bb) and "Article 5(1a) and (1b) which shall apply from 2 December 2026;"; the rules for high-risk systems of
  Annex III apply from 2 December 2027.
- Annex III, point 1, as read for the lesson law-ai-act-high-risk on 2 December 2026: "Biometrics, in so far as their
  use is permitted under relevant Union or national law": (a) remote biometric identification systems, not biometric
  verification that only confirms that a person is who that person claims to be; (b) biometric categorisation
  according to sensitive or protected attributes; (c) emotion recognition.
- Article 50(3), as read for the lesson law-ai-act-transparency: the deployer of an emotion recognition or biometric
  categorisation system informs the people exposed to it.
The fifteen uses are made up by the course, and so are their keys, the course's simplification of the Act: "kind" is
"identify" for remote biometric identification, "verify" for verification, "categorize" for biometric categorisation,
"emotion" for emotion recognition and "scrape" for building a face database by untargeted scraping; "who" says who
uses the system, where "employer" and "school" stand for the workplace and education institutions; "realtime" is True
for live identification, False for identification afterward on recordings; "public" is True in a publicly accessible
space; "goal" is one of the three objectives of point (h), "victim", "threat" or "suspect", or "" for none; "sensitive"
is True when a categorisation infers one of the traits of point (g); "medical" is True for a medical or safety reason.
In the course, a categorisation that infers no trait of point (g) sorts people by a protected attribute such as age or
sex, which Annex III makes high-risk. The course leaves out the exceptions of point (g) and the other bans of Article 5.
Everything that comes from the learner's code and goes into a picture is shown as fixed labels, or passed through
html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-ai-act-biometrics"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def emotion_ban(use):
    areas = ["employer", "school"]
    if use["kind"] != "emotion":
        return False
    return use["who"] in areas and not use["medical"]


def police_ban(use):
    goals = ["victim", "threat", "suspect"]
    if use["kind"] != "identify" or use["who"] != "police":
        return False
    return use["realtime"] and use["public"] and use["goal"] not in goals


def verdict(use):
    annex_iii = ["identify", "categorize", "emotion"]
    if use["kind"] == "scrape" or emotion_ban(use) or police_ban(use):
        return "forbidden"
    if use["kind"] == "categorize" and use["sensitive"]:
        return "forbidden"
    if use["kind"] in annex_iii:
        return "high"
    return "allowed"


# The kinds of biometric use in the course: remote biometric identification, verification, biometric categorization,
# emotion recognition, and building a face database by untargeted scraping.
KINDS_OF_USE = ["identify", "verify", "categorize", "emotion", "scrape"]

# The three objectives of Article 5(1)(h): victims and missing persons, an imminent threat, a suspect of a serious crime.
GOALS = ["victim", "threat", "suspect"]

# The three layers: forbidden by Article 5, high-risk by point 1 of Annex III, and allowed with fewer rules.
VERDICTS = ["forbidden", "high", "allowed"]


def _use(name, kind, who, realtime=False, public=False, goal="", sensitive=False, medical=False):
    return {"name": name, "kind": kind, "who": who, "realtime": realtime, "public": public, "goal": goal,
            "sensitive": sensitive, "medical": medical}


# Every emotion recognition use at work, at school or in a shop, with a medical or safety reason or not: six kinds.
EMOTION_KINDS = [_use(f"emotion, {who}" + (", medical" if medical else ""), "emotion", who, True, medical=medical)
                 for who in ("employer", "school", "shop") for medical in (False, True)]

# Every use of remote biometric identification by the police, live or afterward, in a public space or not, with each
# goal: sixteen kinds.
POLICE_KINDS = [_use(f"police, {'live' if realtime else 'afterward'}, {'public' if public else 'not public'}, "
                     f"{goal or 'no goal'}", "identify", "police", realtime, public, goal)
                for goal in [""] + GOALS for realtime in (True, False) for public in (True, False)]


# Fifteen biometric uses, made up by the course.
USES = [
    _use("phone unlock", "verify", "phone", True),                         # checks the owner's face to unlock a phone
    _use("station camera", "identify", "police", True, True),              # scans every face in a station, live
    _use("missing child search", "identify", "police", True, True, "victim"),
    _use("attack alert", "identify", "police", True, True, "threat"),      # a warning of an attack on a stadium
    _use("suspect search", "identify", "police", True, True, "suspect"),   # a suspect of a murder, live in a square
    _use("video replay", "identify", "police", False, True),               # faces in recordings of a riot, afterward
    _use("shop camera", "identify", "shop", True, True),                   # spots known shoplifters at the door
    _use("face scraper", "scrape", "app", False, False),                   # collects faces from the internet
    _use("belief sorter", "categorize", "app", True, False, sensitive=True),   # guesses religion from a face
    _use("age estimator", "categorize", "shop", True, True),               # guesses the age of buyers of alcohol
    _use("call center mood", "emotion", "employer", True),                 # rates the mood of the call center staff
    _use("exam mood camera", "emotion", "school", True),                   # watches the faces of students in an exam
    _use("pilot stress alarm", "emotion", "employer", True, medical=True),  # warns when a pilot is too stressed to fly
    _use("ad screen mood", "emotion", "shop", True, True),                 # changes an ad by the mood of passers-by
    _use("office door", "verify", "employer", True),                       # opens for the face of an employee
]


def numbers() -> dict:
    """The numbers the lesson's text names."""
    verdicts = [verdict(u) for u in USES]
    return {
        "uses": len(USES),
        "verdicts": verdicts,
        "per_verdict": {v: verdicts.count(v) for v in VERDICTS},
        "forbidden": [u["name"] for u, v in zip(USES, verdicts) if v == "forbidden"],
        "allowed": [u["name"] for u, v in zip(USES, verdicts) if v == "allowed"],
        "emotion_kinds": len(EMOTION_KINDS),
        "emotion_bans": sum(emotion_ban(k) for k in EMOTION_KINDS),
        "police_kinds": len(POLICE_KINDS),
        "police_bans": sum(police_ban(k) for k in POLICE_KINDS),
        "emotion_banned": [u["name"] for u in USES if emotion_ban(u)],
        "police_banned": [u["name"] for u in USES if police_ban(u)],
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
        "title": "Faces and bodies in the AI Act",
        "caption": "three layers for uses of biometrics, from strict to light",
        "bands": [("Forbidden · Article 5", ["(e) a face database by untargeted scraping",
                                              "(f) reading emotions at work or at school,",
                                              "except for medical or safety reasons",
                                              "(g) sorting by race, beliefs, sex life or orientation",
                                              "(h) live identification in public by the police,",
                                              "except for victims, threats or suspects"]),
                  ("High-risk · Annex III, point 1", ["remote identification, live or afterward",
                                                       "sorting by protected traits, such as age or sex",
                                                       "emotion recognition anywhere else"]),
                  ("Fewer rules", ["verification: confirming that a person is the",
                                   "person claimed, such as unlocking a phone"])],
        "alt": "Three layers, from strict to light. Forbidden by Article 5: (e) building a face database by untargeted "
               "scraping; (f) reading emotions at work or at school, except for medical or safety reasons; (g) sorting "
               "people by race, beliefs, sex life or orientation; (h) live identification in public by the police, "
               "except for victims, threats or suspects. High-risk by point 1 of Annex III: remote identification, "
               "live or afterward; sorting by protected traits such as age or sex; emotion recognition anywhere else. "
               "Fewer rules: verification, which confirms that a person is the person claimed, such as unlocking a "
               "phone.",
    },
    "nl": {
        "title": "Gezichten en lichamen in de AI Act",
        "caption": "drie risiconiveaus voor biometrie, van streng naar licht",
        "bands": [("Verboden · artikel 5", ["(e) een gezichtendatabase door ongericht scrapen",
                                             "(f) emoties lezen op het werk of op school,",
                                             "behalve om medische of veiligheidsredenen",
                                             "(g) sorteren op ras, geloof, seksleven of geaardheid",
                                             "(h) live identificatie in het openbaar door de politie,",
                                             "behalve voor slachtoffers, dreiging of verdachten"]),
                  ("Hoog risico · bijlage III, punt 1", ["identificatie op afstand, live of achteraf",
                                                          "sorteren op beschermde eigenschappen, zoals leeftijd",
                                                          "emotieherkenning op elke andere plek"]),
                  ("Minder regels", ["verificatie: bevestigen dat iemand is wie",
                                     "diegene zegt te zijn, zoals bij een telefoon"])],
        "alt": "Drie risiconiveaus, van streng naar licht. Verboden door artikel 5: (e) een gezichtendatabase bouwen door "
               "ongericht scrapen; (f) emoties lezen op het werk of op school, behalve om medische of "
               "veiligheidsredenen; (g) mensen sorteren op ras, geloof, seksleven of geaardheid; (h) live "
               "identificatie in het openbaar door de politie, behalve voor slachtoffers, dreiging of verdachten. Hoog "
               "risico volgens punt 1 van bijlage III: identificatie op afstand, live of achteraf; sorteren op "
               "beschermde eigenschappen, zoals leeftijd of geslacht; emotieherkenning op elke andere plek. Minder "
               "regels: verificatie, zoals een telefoon ontgrendelen met een gezicht.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first layer, and the gap between layers


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """The three layers of the AI Act for biometrics, from forbidden to fewer rules. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top = _BTOP
    for k, (head, lines) in enumerate(w["bands"]):
        h = _band_height(lines)
        parts += [_rect(8, top, 314, h, "var(--ea-inset)" if k == 0 else "var(--ea-page)", ink if k == 0 else ink3,
                        rx=4),
                  _t(16, top + 15, head, 10, 700, ink)]
        for j, line in enumerate(lines):
            indent = 14 if k == 0 and not line.startswith("(") else 0
            parts.append(_t(16 + indent, top + 28 + 11 * j, line, 9, 500, ink2))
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
        "emotion_ban": {
            "title": "Your emotion_ban() on six kinds of use",
            "intro": "For emotion recognition at work, at school or in a shop, with or without a medical or safety "
                     "reason: whether your `emotion_ban` forbids it, and how many uses of `C.USES` are of each kind.",
            "none": "Your `emotion_ban` does not give `True` or `False` for each kind of use yet, so there is nothing "
                    "to draw.",
            "right": "Right: two of the six kinds are banned, emotion recognition at work and at school without a "
                     "medical or safety reason, such as the call center mood and the exam mood camera. The pilot "
                     "stress alarm has a safety reason, and the ad screen is in a shop. Is the ad screen free of rules?",
            "area_only": "Your `emotion_ban` forbids every use at work or at school, even one for a medical or safety "
                         "reason, such as the pilot stress alarm. What does Article 5(1)(f) leave out?",
            "medical_only": "Your `emotion_ban` forbids every use without a medical or safety reason, even one in a "
                            "shop, such as the ad screen mood. Which two areas does Article 5(1)(f) name?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. Which two things must both hold?",
            "elsewhere": "Right for the six kinds, but not on the other cases of the check. What does the check say?",
        },
        "police_ban": {
            "title": "Your police_ban() on sixteen kinds of use",
            "intro": "For identification by the police, live or afterward, in a public space or not, for each goal: "
                     "whether your `police_ban` forbids it.",
            "none": "Your `police_ban` does not give `True` or `False` for each kind of use yet, so there is nothing "
                    "to draw.",
            "right": "Right: one of the sixteen kinds is banned, live identification in a public space for none of "
                     "the three goals, such as the station camera. The other fifteen are high-risk, and the three "
                     "goals also need the yes of a judge or an authority. Who gives that yes in an emergency?",
            "no_public": "Your `police_ban` also forbids live identification in a place that is not public, such as "
                         "a room at the police station. Which spaces does Article 5(1)(h) name?",
            "no_realtime": "Your `police_ban` also forbids identification afterward, on recordings, such as the video "
                           "replay. What does Article 5(1)(h) say about the time?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. Which three things must all hold?",
            "elsewhere": "Right for the sixteen kinds, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "verdict": {
            "title": "Your verdict() on fifteen uses",
            "intro": "For each use of `C.USES`, what it is, and the layer your `verdict` puts it in.",
            "none": "Your `verdict` does not give a layer for each use yet, so there is nothing to draw.",
            "right": "Right: five uses are forbidden, eight are high-risk and two are allowed with fewer rules. The "
                     "missing child search is high-risk, not forbidden: one of the three goals. Which of the five "
                     "forbidden uses would a shop be most tempted to use?",
            "no_emotion": "Your `verdict` lets the call center mood and the exam mood camera through as high-risk. "
                          "Which ban of Article 5 is about emotions?",
            "no_scrape": "Your `verdict` lets the face scraper through as allowed. Which ban of Article 5 is about "
                         "face databases?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. Which three bans go in the first condition?",
            "elsewhere": "Right for the fifteen uses, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"emotion_ban": "your emotion_ban()", "police_ban": "your police_ban()", "verdict": "your verdict()"},
        "areas": {"employer": "at work", "school": "at school", "shop": "in a shop"},
        "no_medical": "no medical reason",
        "medical_col": "medical or safety",
        "heads": [("no medical or", "safety reason"), ("a medical or", "safety reason")],
        "ban": "ban",
        "no": "no",
        "count_use": "{n} uses",
        "count_one": "1 use",
        "count_emotion": "{n} of 6 kinds banned",
        "goal_rows": {"": "none of the three", "victim": "a victim", "threat": "a threat", "suspect": "a suspect"},
        "live": "live",
        "later": "afterward",
        "public": "public",
        "private": "private",
        "count_police": "{n} of 16 kinds banned",
        "kinds": {"identify": "identification", "verify": "verification", "categorize": "sorting",
                  "emotion": "emotion recognition", "scrape": "scraping"},
        "whos": {"police": "police", "shop": "shop", "employer": "employer", "school": "school", "app": "app",
                 "phone": "phone"},
        "goals": {"victim": "victim", "threat": "threat", "suspect": "suspect"},
        "sensitive": "race, beliefs",
        "protected": "age",
        "medical": "safety reason",
        "verdicts": {"forbidden": "forbidden", "high": "high-risk", "allowed": "allowed"},
        "count_verdicts": "{a} forbidden, {b} high-risk, {c} allowed",
        "alt_emotion_ban": "your emotion_ban gives: {rows}",
        "alt_police_ban": "your police_ban gives: {rows}",
        "alt_verdict": "your verdict gives: {rows}",
    },
    "nl": {
        "emotion_ban": {
            "title": "Je emotion_ban() op zes soorten toepassingen",
            "intro": "Voor emotieherkenning op het werk, op school of in een winkel, met of zonder medische of "
                     "veiligheidsreden: of je `emotion_ban` het verbiedt, en hoeveel toepassingen van `C.USES` bij elke "
                     "soort horen.",
            "none": "Je `emotion_ban` geeft nog niet voor elke soort toepassing `True` of `False`, dus er is niets te "
                    "tekenen.",
            "right": "Goed: twee van de zes soorten zijn verboden, emotieherkenning op het werk en op school zonder "
                     "medische of veiligheidsreden, zoals de stemmingsmeter van het callcenter en de examencamera. "
                     "Het stressalarm voor piloten heeft een veiligheidsreden, en het reclamescherm staat in een "
                     "winkel. Is het reclamescherm vrij van regels?",
            "area_only": "Je `emotion_ban` verbiedt elke toepassing op het werk of op school, ook een toepassing om "
                         "medische of veiligheidsredenen, zoals het stressalarm voor piloten. Wat laat artikel 5, lid "
                         "1, punt f, buiten?",
            "medical_only": "Je `emotion_ban` verbiedt elke toepassing zonder medische of veiligheidsreden, ook een "
                            "toepassing in een winkel, zoals het reclamescherm. Welke twee plekken noemt artikel 5, "
                            "lid 1, punt f?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Welke twee dingen moeten allebei kloppen?",
            "elsewhere": "Goed voor de zes soorten, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "police_ban": {
            "title": "Je police_ban() op zestien soorten toepassingen",
            "intro": "Voor identificatie door de politie, live of achteraf, in een openbare ruimte of niet, voor elk "
                     "doel: of je `police_ban` het verbiedt.",
            "none": "Je `police_ban` geeft nog niet voor elke soort toepassing `True` of `False`, dus er is niets te "
                    "tekenen.",
            "right": "Goed: een van de zestien soorten is verboden, live identificatie in een openbare ruimte voor "
                     "geen van de drie doelen, zoals de stationscamera. De andere vijftien hebben een hoog risico, en "
                     "voor de drie doelen is ook het ja van een rechter of een autoriteit nodig. Wie geeft dat ja bij "
                     "spoed?",
            "no_public": "Je `police_ban` verbiedt ook live identificatie op een plek die niet openbaar is, zoals "
                         "een kamer op het politiebureau. Over welke ruimtes gaat artikel 5, lid 1, punt h?",
            "no_realtime": "Je `police_ban` verbiedt ook identificatie achteraf, op opnamen, zoals het terugkijken "
                           "van video. Wat zegt artikel 5, lid 1, punt h, over het moment?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Welke drie dingen moeten allemaal kloppen?",
            "elsewhere": "Goed voor de zestien soorten, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "verdict": {
            "title": "Je verdict() op vijftien toepassingen",
            "intro": "Voor elke toepassing van `C.USES` wat de toepassing is, en in welk risiconiveau je `verdict` "
                     "de toepassing zet.",
            "none": "Je `verdict` geeft nog niet voor elke toepassing een risiconiveau, dus er is niets te "
                    "tekenen.",
            "right": "Goed: vijf toepassingen zijn verboden, acht hebben een hoog risico en twee mogen met minder "
                     "regels. Het zoeken naar een vermist kind heeft een hoog risico, en is niet verboden: een van de "
                     "drie doelen. Welke van de vijf verboden toepassingen zou een winkel het liefst gebruiken?",
            "no_emotion": "Je `verdict` laat de stemmingsmeter van het callcenter en de examencamera door met een "
                          "hoog risico. Welk verbod uit artikel 5 gaat over emoties?",
            "no_scrape": "Je `verdict` laat de gezichtenscraper door als toegestaan. Welk verbod uit artikel 5 gaat "
                         "over databases met gezichten?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Welke drie verboden horen in de eerste voorwaarde?",
            "elsewhere": "Goed voor de vijftien toepassingen, maar niet bij de andere gevallen van de check. Wat zegt "
                         "de check?",
        },
        "yours": {"emotion_ban": "je emotion_ban()", "police_ban": "je police_ban()", "verdict": "je verdict()"},
        "areas": {"employer": "op het werk", "school": "op school", "shop": "in een winkel"},
        "no_medical": "geen medische reden",
        "medical_col": "medisch of veiligheid",
        "heads": [("geen medische of", "veiligheidsreden"), ("een medische of", "veiligheidsreden")],
        "ban": "verbod",
        "no": "nee",
        "count_use": "{n} toepassingen",
        "count_one": "1 toepassing",
        "count_emotion": "{n} van de 6 soorten verboden",
        "goal_rows": {"": "geen van de drie", "victim": "een slachtoffer", "threat": "een dreiging",
                      "suspect": "een verdachte"},
        "live": "live",
        "later": "achteraf",
        "public": "openbaar",
        "private": "besloten",
        "count_police": "{n} van de 16 soorten verboden",
        "kinds": {"identify": "identificatie", "verify": "verificatie", "categorize": "sorteren",
                  "emotion": "emotieherkenning", "scrape": "scrapen"},
        "whos": {"police": "politie", "shop": "winkel", "employer": "werkgever", "school": "school", "app": "app",
                 "phone": "telefoon"},
        "goals": {"victim": "slachtoffer", "threat": "dreiging", "suspect": "verdachte"},
        "sensitive": "ras, geloof",
        "protected": "leeftijd",
        "medical": "veiligheidsreden",
        "verdicts": {"forbidden": "verboden", "high": "hoog risico", "allowed": "toegestaan"},
        "count_verdicts": "{a} verboden, {b} hoog risico, {c} toegestaan",
        "alt_emotion_ban": "je emotion_ban geeft: {rows}",
        "alt_police_ban": "je police_ban geeft: {rows}",
        "alt_verdict": "je verdict geeft: {rows}",
    },
}

# the names of the uses in the pictures, in each language
USE_NAMES = {
    "en": {u["name"]: u["name"] for u in USES},
    "nl": dict(zip([u["name"] for u in USES],
                   ["telefoonslot", "stationscamera", "zoeken naar een vermist kind", "alarm voor een aanslag",
                    "zoeken naar een verdachte", "video terugkijken", "winkelcamera", "gezichtenscraper",
                    "geloofsorteerder", "leeftijdschatter", "stemmingsmeter callcenter", "examencamera",
                    "stressalarm voor piloten", "reclamescherm", "kantoordeur"])),
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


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


_EY0, _EROW, _EC, _EW = 50.0, 40.0, (186.0, 276.0), 72.0   # emotion_ban(): first row, row height, columns, chip


def emotion_ban_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["emotion_ban"]
    fn = _fn(seen)
    args = [(copy.deepcopy(k),) for k in EMOTION_KINDS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(type(g) is bool for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [emotion_ban(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["emotion_ban"], 10.5, 700, loss if off else pred, "end"),
             *[_t(_EC[c], 26 + 11 * j, line, 9, 600, ink2, "middle") for c in range(2)
               for j, line in enumerate(words_["heads"][c])]]
    for r, who in enumerate(("employer", "school", "shop")):
        y = _EY0 + _EROW * r
        parts += [_t(8, y + 11, words_["areas"][who], 10, 600, ink),
                  _t(8, y + 23, f'"who": "{who}"', 9, 500, ink2, font=_MONO)]
        for c, medical in enumerate((False, True)):
            k = 2 * r + c
            n = sum(u["kind"] == "emotion" and u["who"] == who and u["medical"] == medical for u in USES)
            parts += _row_mark(_EC[c] - _EW / 2, y + 1, _EW, 15, got[k] == want[k],
                               words_["ban"] if got[k] else words_["no"], 9.5)
            parts.append(_t(_EC[c], y + 29, words_["count_one"] if n == 1 else words_["count_use"].format(n=n), 9,
                            500, ink2, "middle"))
    y = _EY0 + _EROW * 3 + 6
    parts.append(_t(320, y, words_["count_emotion"].format(n=sum(got)), 10, 700, loss if off else pred, "end"))

    def area_only(use):
        return use["kind"] == "emotion" and use["who"] in ["employer", "school"]

    def medical_only(use):
        return use["kind"] == "emotion" and not use["medical"]

    note = (_note(w["area_only"], _LOSS_UI) if off and _like(got, args, area_only) else
            _note(w["medical_only"], _LOSS_UI) if off and _like(got, args, medical_only) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, emotion_ban) else _note(w["right"]))
    alt = words_["alt_emotion_ban"].format(rows=", ".join(
        f"{words_['areas'][k['who']]}, {words_['medical_col'] if k['medical'] else words_['no_medical']}: "
        f"{words_['ban'] if g else words_['no']}" for k, g in zip(EMOTION_KINDS, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_PY0, _PROW, _PC, _PW = 48.0, 32.0, (136.0, 182.0, 230.0, 276.0), 42.0   # police_ban(): rows, four columns, chip


def police_ban_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["police_ban"]
    fn = _fn(seen)
    args = [(copy.deepcopy(k),) for k in POLICE_KINDS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(type(g) is bool for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [police_ban(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["police_ban"], 10.5, 700, loss if off else pred, "end")]
    for g, head in enumerate((words_["live"], words_["later"])):
        middle = (_PC[2 * g] + _PC[2 * g + 1]) / 2
        parts += [_t(middle, 25, head, 9.5, 700, ink2, "middle"),
                  _line(_PC[2 * g] - _PW / 2, 29, _PC[2 * g + 1] + _PW / 2, 29, ink3)]
    for c, public in enumerate((True, False, True, False)):
        parts.append(_t(_PC[c], 40, words_["public"] if public else words_["private"], 9, 500, ink2, "middle"))
    for r, goal in enumerate([""] + GOALS):
        y = _PY0 + _PROW * r
        parts += [_t(8, y + 11, words_["goal_rows"][goal], 10, 600, ink),
                  _t(8, y + 23, f'"goal": "{goal}"', 9, 500, ink2, font=_MONO)]
        for c in range(4):
            k = 4 * r + c
            parts += _row_mark(_PC[c] - _PW / 2, y + 4, _PW, 15, got[k] == want[k],
                               words_["ban"] if got[k] else words_["no"], 9)
    y = _PY0 + _PROW * 4 + 8
    parts.append(_t(320, y, words_["count_police"].format(n=sum(got)), 10, 700, loss if off else pred, "end"))

    def no_public(use):
        return use["kind"] == "identify" and use["who"] == "police" and use["realtime"] and use["goal"] not in GOALS

    def no_realtime(use):
        return use["kind"] == "identify" and use["who"] == "police" and use["public"] and use["goal"] not in GOALS

    note = (_note(w["no_public"], _LOSS_UI) if off and _like(got, args, no_public) else
            _note(w["no_realtime"], _LOSS_UI) if off and _like(got, args, no_realtime) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, police_ban) else _note(w["right"]))
    alt = words_["alt_police_ban"].format(rows=", ".join(
        f"{words_['goal_rows'][k['goal']]}, {words_['live'] if k['realtime'] else words_['later']}, "
        f"{words_['public'] if k['public'] else words_['private']}: {words_['ban'] if g else words_['no']}"
        for k, g in zip(POLICE_KINDS, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


def _what(use, words_: dict) -> str:
    """The second line of a use in the picture of verdict: what it is, and who uses it."""
    parts = [words_["kinds"][use["kind"]], words_["whos"][use["who"]]]
    if use["kind"] == "identify":
        parts.append(words_["live"] if use["realtime"] else words_["later"])
        if use["goal"]:
            parts.append(words_["goals"][use["goal"]])
    if use["kind"] == "categorize":
        parts.append(words_["sensitive"] if use["sensitive"] else words_["protected"])
    if use["kind"] == "emotion" and use["medical"]:
        parts.append(words_["medical"])
    return " · ".join(parts)


def _shown_verdict(value, words_: dict) -> str:
    """The learner's answer as a short word: the word of the lesson's language, or the start of what Python writes."""
    if isinstance(value, str) and value in words_["verdicts"]:
        return words_["verdicts"][value]
    return repr(value)[:12]


_VY0, _VROW, _VX, _VW = 24.0, 26.0, 236.0, 86.0   # verdict(): first row, row height, chip left and width


def verdict_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["verdict"]
    fn = _fn(seen)
    args = [(copy.deepcopy(u),) for u in USES]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(isinstance(g, str) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [verdict(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["verdict"], 10.5, 700, loss if off else pred, "end")]
    for i, use in enumerate(USES):
        y = _VY0 + _VROW * i
        parts += [_t(8, y + 10, USE_NAMES[lang][use["name"]], 10, 600, ink), _t(8, y + 21, _what(use, words_), 9, 500, ink2)]
        parts += _row_mark(_VX, y + 5, _VW, 14, got[i] == want[i], _shown_verdict(got[i], words_), 9)
    y = _VY0 + _VROW * len(USES) + 10
    parts.append(_t(320, y, words_["count_verdicts"].format(a=got.count("forbidden"), b=got.count("high"),
                                                            c=got.count("allowed")), 10, 700, loss if off else pred,
                    "end"))

    def no_emotion(use):
        return "high" if emotion_ban(use) else verdict(use)

    def no_scrape(use):
        return "allowed" if use["kind"] == "scrape" else verdict(use)

    note = (_note(w["no_emotion"], _LOSS_UI) if off and _like(got, args, no_emotion) else
            _note(w["no_scrape"], _LOSS_UI) if off and _like(got, args, no_scrape) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, verdict) else _note(w["right"]))
    alt = words_["alt_verdict"].format(rows=", ".join(
        f"{USE_NAMES[lang][u['name']]}: {_shown_verdict(g, words_)}" for u, g in zip(USES, got)))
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
    """A dictionary of the lesson's, written in the check's messages by its name, such as C.USES[0]."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


def _shown(i: int) -> Shown:
    return Shown(USES[i], f"C.USES[{i}]")


def _emotion_kind(i: int) -> Shown:
    return Shown(EMOTION_KINDS[i], f"C.EMOTION_KINDS[{i}]")


def _police_kind(i: int) -> Shown:
    return Shown(POLICE_KINDS[i], f"C.POLICE_KINDS[{i}]")


# exercise 1: emotion_ban, whether Article 5(1)(f) forbids an emotion recognition use
def _eb(fill: str) -> str:
    return ('def emotion_ban(use):\n    areas = ["employer", "school"]\n    if use["kind"] != "emotion":\n'
            f'        return False\n    return {fill}\n')


_EB_START = _eb("...")
_EB = _eb('use["who"] in areas and not use["medical"]')
_EB_AREA = _eb('use["who"] in areas')
_EB_MEDICAL = _eb('not use["medical"]')
_EB_OR = _eb('use["who"] in areas or not use["medical"]')
_EB_NO_NOT = _eb('use["who"] in areas and use["medical"]')
_EB_FLIPPED = _eb('use["who"] not in areas and not use["medical"]')
_EB_BARE = _eb('use[who] in areas and not use["medical"]')
_EB_KEY = _eb('use["area"] in areas and not use["medical"]')


# exercise 2: police_ban, whether Article 5(1)(h) forbids a use of remote biometric identification by the police
def _pb(fill: str) -> str:
    return ('def police_ban(use):\n    goals = ["victim", "threat", "suspect"]\n'
            '    if use["kind"] != "identify" or use["who"] != "police":\n'
            f'        return False\n    return {fill}\n')


_PB_START = _pb("...")
_PB = _pb('use["realtime"] and use["public"] and use["goal"] not in goals')
_PB_NO_PUBLIC = _pb('use["realtime"] and use["goal"] not in goals')
_PB_NO_REALTIME = _pb('use["public"] and use["goal"] not in goals')
_PB_NO_GOAL = _pb('use["realtime"] and use["public"]')
_PB_IN_GOALS = _pb('use["realtime"] and use["public"] and use["goal"] in goals')
_PB_OR = _pb('use["realtime"] or use["public"] or use["goal"] not in goals')
_PB_BARE = _pb('use[realtime] and use["public"] and use["goal"] not in goals')
_PB_KEY = _pb('use["live"] and use["public"] and use["goal"] not in goals')


# exercise 3: verdict, the layer of the AI Act a biometric use is in
def _vd(fill: str) -> str:
    return ('def verdict(use):\n    annex_iii = ["identify", "categorize", "emotion"]\n'
            f'    if {fill}:\n        return "forbidden"\n'
            '    if use["kind"] == "categorize" and use["sensitive"]:\n        return "forbidden"\n'
            '    if use["kind"] in annex_iii:\n        return "high"\n    return "allowed"\n')


_VD_START = _vd("...")
_VD = _vd('use["kind"] == "scrape" or emotion_ban(use) or police_ban(use)')
_VD_NO_EMOTION = _vd('use["kind"] == "scrape" or police_ban(use)')
_VD_NO_SCRAPE = _vd('emotion_ban(use) or police_ban(use)')
_VD_NO_POLICE = _vd('use["kind"] == "scrape" or emotion_ban(use)')
_VD_AND = _vd('use["kind"] == "scrape" and emotion_ban(use) and police_ban(use)')
_VD_NO_CALL = _vd('use["kind"] == "scrape" or emotion_ban or police_ban')
_VD_C = _vd('use["kind"] == "scrape" or C.emotion_ban(use) or C.police_ban(use)')
_VD_BARE = _vd('use[kind] == "scrape" or emotion_ban(use) or police_ban(use)')
_VD_KEY = _vd('use["type"] == "scrape" or emotion_ban(use) or police_ban(use)')

# In the visible cases of emotion_ban, no use has a medical or safety reason, so that a function that leaves out
# "medical" gives the same; the hidden cases have the pilot stress alarm. In the visible cases of police_ban, every use
# is live and in a public space, so that leaving out "realtime" or "public" gives the same; the hidden cases have the
# video replay and every kind of C.POLICE_KINDS. In the visible cases of verdict, no use is scraping or emotion
# recognition, so that leaving out either of those bans gives the same; the hidden cases have the face scraper, the call
# center mood and the exam mood camera.

_KEYS = ["name", "kind", "who", "realtime", "public", "goal", "sensitive", "medical"]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _bare_key(e: BaseException) -> bool:
    """A NameError from a key without quotes: `use[who]`, `use[kind]`."""
    return isinstance(e, NameError) and any(f"'{k}'" in str(e) for k in _KEYS)


def _missing_key(e: BaseException) -> bool:
    return isinstance(e, KeyError)


def _c_prefix(e: BaseException) -> bool:
    return isinstance(e, NameError) and "'C'" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}
_QUOTES = Mistake("quotes", error=_bare_key,
                  en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads a key as a "
                     "name, and that name does not exist. How do you write a key as a piece of text?",
                  nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python een key "
                     "als een naam, en deze naam bestaat niet. Hoe schrijf je een key als een stuk tekst?")
_USE_KEYS = {"en": "The keys of a use are `\"name\"`, `\"kind\"`, `\"who\"`, `\"realtime\"`, `\"public\"`, `\"goal\"`, "
                   "`\"sensitive\"` and `\"medical\"`.",
             "nl": "De keys van een toepassing zijn `\"name\"`, `\"kind\"`, `\"who\"`, `\"realtime\"`, `\"public\"`, "
                   "`\"goal\"`, `\"sensitive\"` en `\"medical\"`."}


def _key(en: str, nl: str) -> Mistake:
    return Mistake("key", error=_missing_key,
                   en="With `{call}`, your function stops with a `KeyError`: that key is not in the dictionary. "
                      + _USE_KEYS["en"] + " " + en,
                   nl="Met `{call}` stopt je functie met een `KeyError`: deze key staat niet in de dictionary. "
                      + _USE_KEYS["nl"] + " " + nl)


EXERCISES = {
    "emotion_ban": FunctionBox(
        name="emotion_ban",
        function="emotion_ban",
        start=_EB_START,
        solution=_EB,
        visible=[(_shown(10),), (_shown(13),), (_shown(11),)],
        hidden=[(_shown(i),) for i in range(len(USES))] + [(_emotion_kind(i),) for i in range(len(EMOTION_KINDS))],
        first=[_DOTS],
        picture=emotion_ban_picture,
        mistakes=[
            _QUOTES,
            _key("Which two do you need?", "Welke twee heb je nodig?"),
            Mistake("medical-only", wrong=_EB_MEDICAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function forbids emotion "
                       "recognition everywhere, even in a shop. Which two areas does Article 5(1)(f) name?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie verbiedt emotieherkenning "
                       "overal, ook in een winkel. Welke twee plekken noemt artikel 5, lid 1, punt f?"),
            Mistake("or", wrong=_EB_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, one of the two parts is enough "
                       "for your function. Which two things must both hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` is een van de twee delen genoeg "
                       "voor je functie. Welke twee dingen moeten allebei kloppen?"),
            Mistake("no-not", wrong=_EB_NO_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function only forbids a use with a "
                       "medical or safety reason, and Article 5(1)(f) leaves exactly those out. Which word turns "
                       "`True` into `False`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie verbiedt alleen een toepassing "
                       "met een medische of veiligheidsreden, en artikel 5, lid 1, punt f, laat juist zulke "
                       "toepassingen buiten. Welk woord maakt van `True` een `False`?"),
            Mistake("flipped", wrong=_EB_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function forbids it outside work and "
                       "school, and allows it at work and at school. What does `in` ask, and what does `not in` ask?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie verbiedt het buiten werk en "
                       "school, en staat het op het werk en op school toe. Wat vraagt `in`, en wat vraagt `not in`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition of Article 5(1)(f): the use is at work or at school, "
                            "and it has no medical or safety reason.",
                      "nl": "Vervang de `...` door de voorwaarde van artikel 5, lid 1, punt f: de toepassing is op het "
                            "werk of op school, en de toepassing heeft geen medische of veiligheidsreden."},
            "arguments": _args_text("use", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function ask both things: "
                            "is `use[\"who\"]` in `areas`, and is there no medical or safety reason?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je functie beide dingen: staat "
                            "`use[\"who\"]` in `areas`, en is er geen medische of veiligheidsreden?"},
            "almost": {"en": "Right for the cases the check shows first, in which no use has a medical or safety "
                             "reason. But `{call}` gives `{got}`, and it should give `{want}`. What does Article "
                             "5(1)(f) leave out?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen toepassing een "
                             "medische of veiligheidsreden heeft. Maar `{call}` geeft `{got}`, en het moet `{want}` "
                             "zijn. Wat laat artikel 5, lid 1, punt f, buiten?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which kinds of emotion recognition are banned?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke soorten emotieherkenning zijn "
                              "verboden?"},
        },
    ),
    "police_ban": FunctionBox(
        name="police_ban",
        function="police_ban",
        start=_PB_START,
        solution=_PB,
        visible=[(_shown(1),), (_shown(2),), (_shown(6),)],
        hidden=[(_shown(i),) for i in range(len(USES))] + [(_police_kind(i),) for i in range(len(POLICE_KINDS))],
        first=[_DOTS],
        picture=police_ban_picture,
        mistakes=[
            _QUOTES,
            _key("Which three do you need?", "Welke drie heb je nodig?"),
            Mistake("no-goal", wrong=_PB_NO_GOAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function also forbids the search for "
                       "a victim, a threat or a suspect. Which three goals does Article 5(1)(h) allow?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie verbiedt ook het zoeken naar een "
                       "slachtoffer, een dreiging of een verdachte. Welke drie doelen staat artikel 5, lid 1, punt h, "
                       "toe?"),
            Mistake("in-goals", wrong=_PB_IN_GOALS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function forbids exactly the three "
                       "goals that Article 5(1)(h) allows. What does `in` ask, and what does `not in` ask?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie verbiedt juist de drie doelen "
                       "die artikel 5, lid 1, punt h, toestaat. Wat vraagt `in`, en wat vraagt `not in`?"),
            Mistake("or", wrong=_PB_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, one of the three parts is "
                       "enough for your function. Which three things must all hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` is een van de drie delen genoeg "
                       "voor je functie. Welke drie dingen moeten allemaal kloppen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition of Article 5(1)(h): the use is live, in a public "
                            "space, and for none of the three goals.",
                      "nl": "Vervang de `...` door de voorwaarde van artikel 5, lid 1, punt h: de toepassing is live, "
                            "in een openbare ruimte, en voor geen van de drie doelen."},
            "arguments": _args_text("use", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function ask all three "
                            "things: is it live, is it in a public space, and is `use[\"goal\"]` not in `goals`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je functie alle drie de dingen: "
                            "is het live, is het in een openbare ruimte, en staat `use[\"goal\"]` niet in `goals`?"},
            "almost": {"en": "Right for the cases the check shows first, in which every use is live and in a public "
                             "space. But `{call}` gives `{got}`, and it should give `{want}`. What does Article "
                             "5(1)(h) say about the time and the place?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke toepassing live en "
                             "in een openbare ruimte is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat "
                             "zegt artikel 5, lid 1, punt h, over het moment en de plek?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the sixteen kinds are banned?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de zestien soorten zijn "
                              "verboden?"},
        },
    ),
    "verdict": FunctionBox(
        name="verdict",
        function="verdict",
        start=_VD_START,
        solution=_VD,
        names={"emotion_ban": emotion_ban, "police_ban": police_ban},
        visible=[(_shown(1),), (_shown(2),), (_shown(0),)],
        hidden=[(_shown(i),) for i in range(len(USES))] + [(_emotion_kind(i),) for i in range(len(EMOTION_KINDS))]
        + [(_police_kind(i),) for i in range(len(POLICE_KINDS))]
        + [(_use("face database of the police", "scrape", "police"),),
           (_use("gender sorter", "categorize", "shop", True, True, sensitive=True),)],
        first=[_DOTS],
        picture=verdict_picture,
        mistakes=[
            Mistake("c-prefix", error=_c_prefix,
                    en="In the box, the course's functions are called just `emotion_ban` and `police_ban`, without "
                       "`C.` in front of them. Which part of your code can go?",
                    nl="In het vak heten de functies van de course gewoon `emotion_ban` en `police_ban`, zonder `C.` "
                       "vooraan. Welk deel van je code kan weg?"),
            _QUOTES,
            _key("Which one says what a use does?", "Welke zegt wat een toepassing doet?"),
            Mistake("no-call", wrong=_VD_NO_CALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: without `(use)`, `emotion_ban` is the "
                       "function itself, and Python counts a function as `True`. How do you call a function on "
                       "`use`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zonder `(use)` is `emotion_ban` de functie "
                       "zelf, en Python telt een functie als `True`. Hoe roep je een functie aan op `use`?"),
            Mistake("no-police", wrong=_VD_NO_POLICE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lets live identification by "
                       "the police in a public space through as high-risk. Which function says when that is banned?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat live identificatie door de "
                       "politie in een openbare ruimte door met een hoog risico. Welke functie zegt wanneer dat "
                       "verboden is?"),
            Mistake("and", wrong=_VD_AND,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `and`, a use is only forbidden when "
                       "all three bans hold at once, and that never happens. How many of the three bans are enough?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `and` is een toepassing pas verboden "
                       "als alle drie de verboden tegelijk gelden, en dat gebeurt nooit. Hoeveel van de drie verboden "
                       "zijn genoeg?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the three bans of the first condition: scraping faces, the ban of "
                            "`emotion_ban`, and the ban of `police_ban`.",
                      "nl": "Vervang de `...` door de drie verboden van de eerste voorwaarde: gezichten scrapen, het "
                            "verbod van `emotion_ban` en het verbod van `police_ban`."},
            "arguments": _args_text("use", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is one of the three bans enough for "
                            "your condition: scraping, `emotion_ban(use)` or `police_ban(use)`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is een van de drie verboden genoeg "
                            "voor je voorwaarde: scrapen, `emotion_ban(use)` of `police_ban(use)`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no use scrapes faces or recognizes "
                             "emotions. But `{call}` gives `{got}`, and it should give `{want}`. Which three bans of "
                             "Article 5 go in the first condition?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen toepassing gezichten "
                             "scrapet of emoties herkent. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Welke "
                             "drie verboden uit artikel 5 horen in de eerste voorwaarde?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which of the high-risk uses would you call "
                              "forbidden, and why does the law not?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke toepassing met een hoog risico zou "
                              "jij verboden noemen, en waarom doet de wet dat niet?"},
        },
    ),
}

# The lesson is done when these are correct. "basis" is the choice question at the end.
REQUIRED = ["emotion_ban", "police_ban", "verdict", "basis"]

_VD_RETURN = '    return "allowed"\n'

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("emotion_ban", _EB_START, "empty", None),
    ("emotion_ban", "", "empty", None),
    ("emotion_ban", _EB, "correct", None),
    ("emotion_ban", _eb('not use["medical"] and use["who"] in areas'), "correct", None),
    ("emotion_ban", _eb('use["who"] in ["employer", "school"] and use["medical"] == False'), "correct", None),
    ("emotion_ban", _eb('(use["who"] == "employer" or use["who"] == "school") and not use["medical"]'), "correct",
     None),
    ("emotion_ban", _EB_AREA, "almost", None),
    ("emotion_ban", _EB_MEDICAL, "wrong", "medical-only"),
    ("emotion_ban", _EB_OR, "wrong", "or"),
    ("emotion_ban", _EB_NO_NOT, "wrong", "no-not"),
    ("emotion_ban", _EB_FLIPPED, "wrong", "flipped"),
    ("emotion_ban", _eb('use["medical"]'), "wrong", None),
    ("emotion_ban", _EB_BARE, "error", "quotes"),
    ("emotion_ban", _eb('use["who"] in areas and not use[medical]'), "error", "quotes"),
    ("emotion_ban", _EB_KEY, "error", "key"),
    ("emotion_ban", _eb('use["who"] in areas and'), "error", None),
    ("emotion_ban", _EB.replace("def emotion_ban(use):", "def emotion_ban():"), "error", "arguments"),
    ("emotion_ban", _EB.replace('    return use["who"]', '    if use == -1:\n        return use["who"]'), "wrong",
     "unreached"),
    ("emotion_ban", _EB.replace("return ", "answer = "), "wrong", "no-return"),
    ("emotion_ban", _EB.replace('    return use["who"]', '    print(use["who"]').replace('"medical"]\n', '"medical"])\n'),
     "wrong", "prints"),
    ("emotion_ban", _EB + "    more = ...\n", "wrong", "dots-left"),
    ("emotion_ban", "x = 1\n", "wrong", "no-function"),
    ("police_ban", _PB_START, "empty", None),
    ("police_ban", "", "empty", None),
    ("police_ban", _PB, "correct", None),
    ("police_ban", _pb('use["goal"] not in goals and use["public"] and use["realtime"]'), "correct", None),
    ("police_ban", _pb('use["realtime"] and use["public"] and use["goal"] == ""'), "correct", None),
    ("police_ban", _pb('use["realtime"] == True and use["public"] == True and not use["goal"] in goals'), "correct",
     None),
    ("police_ban", _PB_NO_PUBLIC, "almost", None),
    ("police_ban", _PB_NO_REALTIME, "almost", None),
    ("police_ban", _PB_NO_GOAL, "wrong", "no-goal"),
    ("police_ban", _PB_IN_GOALS, "wrong", "in-goals"),
    ("police_ban", _PB_OR, "wrong", "or"),
    ("police_ban", _pb('use["goal"] in goals'), "wrong", None),
    ("police_ban", _PB_BARE, "error", "quotes"),
    ("police_ban", _pb('use["realtime"] and use[public] and use["goal"] not in goals'), "error", "quotes"),
    ("police_ban", _PB_KEY, "error", "key"),
    ("police_ban", _pb('use["realtime"] and'), "error", None),
    ("police_ban", _PB.replace("def police_ban(use):", "def police_ban():"), "error", "arguments"),
    ("police_ban", _PB.replace('    return use["realtime"]', '    if use == -1:\n        return use["realtime"]'),
     "wrong", "unreached"),
    ("police_ban", _PB.replace("return ", "answer = "), "wrong", "no-return"),
    ("police_ban", _PB.replace('    return use["realtime"]', '    print(use["realtime"]').replace(
        "not in goals\n", "not in goals)\n"), "wrong", "prints"),
    ("police_ban", _PB + "    more = ...\n", "wrong", "dots-left"),
    ("police_ban", "x = 1\n", "wrong", "no-function"),
    ("verdict", _VD_START, "empty", None),
    ("verdict", "", "empty", None),
    ("verdict", _VD, "correct", None),
    ("verdict", _vd('police_ban(use) or emotion_ban(use) or use["kind"] == "scrape"'), "correct", None),
    ("verdict", _vd('use["kind"] == "scrape" or emotion_ban(use) == True or police_ban(use) == True'), "correct",
     None),
    ("verdict", _vd('use["kind"] in ["scrape"] or emotion_ban(use) or police_ban(use)'), "correct", None),
    ("verdict", _VD_NO_EMOTION, "almost", None),
    ("verdict", _VD_NO_SCRAPE, "almost", None),
    ("verdict", _VD_NO_CALL, "wrong", "no-call"),
    ("verdict", _VD_NO_POLICE, "wrong", "no-police"),
    ("verdict", _VD_AND, "wrong", "and"),
    ("verdict", _vd('use["who"] == "police"'), "wrong", None),
    ("verdict", _VD_C, "error", "c-prefix"),
    ("verdict", _VD_BARE, "error", "quotes"),
    ("verdict", _VD_KEY, "error", "key"),
    ("verdict", _vd('use["kind"] == "scrape" or'), "error", None),
    ("verdict", _VD.replace("def verdict(use):", "def verdict():"), "error", "arguments"),
    ("verdict", _VD.replace(_VD_RETURN, '    if use == -1:\n        return "allowed"\n'), "wrong", "unreached"),
    ("verdict", _VD.replace("return ", "answer = "), "wrong", "no-return"),
    ("verdict", _VD.replace(_VD_RETURN, '    print("allowed")\n'), "wrong", "prints"),
    ("verdict", _VD.replace(_VD_RETURN, "    more = ...\n" + _VD_RETURN), "wrong", "dots-left"),
    ("verdict", "x = 1\n", "wrong", "no-function"),
]
