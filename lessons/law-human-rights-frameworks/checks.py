"""Checks of the lesson law-human-rights-frameworks: justified says whether a measure of a state meets the conditions of
Article 8(2) of the European Convention on Human Rights, covered says whether the principles and obligations of the
Council of Europe's Framework Convention on Artificial Intelligence apply to an activity, and trigger gives the party
whose ratification brings that treaty into force, as the course simplifies the rights and the treaty.

Sources, read on 2 December 2026. This lesson is not legal advice: the treaties have more conditions and exceptions than
the course keeps, and courts weigh each case.
- European Convention on Human Rights (ECHR), the text of the European Court of Human Rights (echr.coe.int): "Done at
  Rome this 4th day of November 1950". Article 1: "The High Contracting Parties shall secure to everyone within their
  jurisdiction" "the rights and freedoms defined in Section I of this Convention." Article 8(1) gives everyone the right
  to respect for private and family life, home and correspondence (the course says it in its own words, since the text
  uses a pronoun). Article 8(2): "There shall be no interference by a public authority with the exercise of this right"
  "except such as is in accordance with the law and is necessary in a democratic society" "in the interests of national
  security, public safety or the economic well-being of the country," "for the prevention of disorder or crime, for the
  protection of health or morals," "or for the protection of the rights and freedoms of others." Article 34: the Court
  may receive applications from any person "claiming to be the victim of a violation" of the rights. The Dutch text on
  the same site is a translation, and "Deze vertaling is geen officiële versie van het Verdrag."
- Glukhin v. Russia (the Court's press release of 4 July 2023, echr.coe.int; Article 19 on the judgment): a solo
  demonstration in the Moscow underground with a life-size cardboard figure of a protester; the police found photos and
  a video of it online, used facial recognition on them and on the cameras of the underground, and arrested the
  applicant on a train; a fine of 20,000 roubles, about 283 euros, upheld by the Moscow City Court in October 2019. The
  Court found a violation of Article 8 and of Article 10: the processing of the applicant's personal data in the
  context of a peaceful demonstration, "which had not caused any danger to public order or safety, had been
  particularly intrusive." Russia ceased to be a party to the convention on 16 September 2022; the facts came before.
- SyRI: on 5 February 2020, the court in The Hague ruled that the law behind SyRI breached Article 8 of the ECHR, as
  the course's lesson rai-case-toeslagen-syri sets out from its own sources.
- Convention 108: the Council of Europe Convention of 28 January 1981 for the Protection of Individuals with regard to
  Automatic Processing of Personal Data (named so on the FRA page on Article 8 of the Charter). EPIC, 15 September 2020:
  "Updated in 2018, the Modernized Convention includes new provisions on biometric data, algorithmic transparency,
  enhanced oversight." "Non-members of the Council of Europe are able to sign the Convention." The Treaty Office of the
  Council of Europe, May 2026: on 15 May 2026, the Republic of Moldova ratified CETS 223, the protocol that amends
  Convention 108 into Convention 108+.
- Charter of Fundamental Rights of the European Union (the FRA's pages on Articles 8, 51 and 52, and on the Charter):
  Article 7, "Respect for private and family life". Article 8(1) gives everyone the right to the protection of personal
  data about them (in the course's own words, since the text uses pronouns). Article 8(2): "Such data must be processed
  fairly for specified purposes" "on the basis of the consent of the person concerned or some other legitimate basis
  laid down by law."; everyone may get access to the data, and has "the right to have it rectified." Article 8(3):
  "Compliance with these rules shall be subject to control by an independent authority." Article 51(1): "The
  provisions of this Charter are addressed to the institutions, bodies, offices and agencies of the Union" "and to the
  Member States only when they are implementing Union law." Article 52(1): a limitation of a right "must be provided
  for by law" and "Subject to the principle of proportionality, limitations may be made only if they are necessary".
  The FRA: "It became legally binding with the coming into force of the Treaty of Lisbon on 1 December 2009." The
  European Parliament, 1 December 2019: "The charter contains 54 articles". The European Commission, 5 December 2025:
  "On 7 December 2025, we celebrate 25 years of the Charter", and "its rights are legally binding for EU institutions
  and EU countries when they implement EU law." The Commission on the Charter and the ECHR: "When the Charter contains
  rights that stem from this convention, their meaning and scope are the same".
- Framework Convention on Artificial Intelligence (CETS 225). The Council of Europe, Strasbourg, 5 September 2024: the
  Committee of Ministers adopted it on 17 May 2024; the 46 member states, the European Union and 11 non-member states
  negotiated it; it "was opened for signature during a conference of Council of Europe Ministers of Justice in
  Vilnius", and the signatories that day were Andorra, Georgia, Iceland, Norway, the Republic of Moldova, San Marino,
  the United Kingdom, Israel, the United States of America and the European Union. "The treaty will enter into force
  on the first day of the month following the expiration of a period of three months after the date on which five
  signatories, including at least three Council of Europe member states, have ratified it." The Council of Europe on
  the vote of the European Parliament of 11 March 2026: "the first international legally binding treaty addressing
  artificial intelligence in the context of human rights, democracy and the rule of law." The Council of Europe: "On
  15 May 2026, on the occasion of the 135th Session of the Committee of Ministers held in Chișinău, Republic of
  Moldova," the European Union ratified it. The Treaty Office, May 2026: North Macedonia signed it on 8 May 2026; its
  page for November 2026 lists no news of the treaty, and no source the course read reports its entry into force.
  Babická and Giacomin of the International Commission of Jurists, Opinio Juris, 5 November 2024: Article 3(1)(a)
  covers activities within the lifecycle of AI systems "undertaken by public authorities, or private actors acting on
  their behalf"; by Article 3(1)(b), each party addresses the risks of private actors and says in a declaration how,
  "either by applying the principles and obligations set forth in Chapters II to VI of this Convention" "to activities
  of private actors or by taking other appropriate measures"; so the treaty "does not cover the activities of private
  actors by default", and of the first ten signatories only Norway had declared that it applies those chapters to
  private actors. A party need not apply the treaty to activities that protect its national security interests
  (Article 3(2)), to "research and development activities related to artificial intelligence that are not yet
  available for use" (Article 3(3)), and to matters of national defense (Article 3(4), in the course's own words, since
  the text uses the spelling of the Council of Europe).
The measures, activities, parties and orders of ratification are made up by the course. The pictures show the
learner's text with html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-human-rights-frameworks"
LANGS = ("en", "nl")

# ECHR, Article 8(2): the aims for which a state may interfere with private life, shortened by the course
AIMS = ["national security", "public safety", "economic well-being", "prevention of crime", "health or morals",
        "rights of others"]
# six measures of a state made up by the course: whether a law provides for it, its aim, and whether it is necessary in
# a democratic society
MEASURES = [
    {"name": "camera", "law": True, "aim": "public safety", "necessary": True},
    {"name": "scan", "law": False, "aim": "prevention of crime", "necessary": True},
    {"name": "profile", "law": True, "aim": "advertising", "necessary": True},
    {"name": "score", "law": True, "aim": "economic well-being", "necessary": False},
    {"name": "tracker", "law": True, "aim": "national security", "necessary": True},
    {"name": "faces", "law": True, "aim": "prevention of crime", "necessary": False},
]
# Framework Convention on AI, Article 3(2) to 3(4): the fields a state need not apply the treaty to
EXCLUDED = ["national security", "national defense", "research"]
# seven activities with AI made up by the course: who acts, and in which field; a contractor is a private actor acting
# on behalf of a public authority
ACTIVITIES = [
    {"name": "benefits", "actor": "public authority", "field": "welfare"},
    {"name": "hiring", "actor": "private", "field": "jobs"},
    {"name": "triage", "actor": "contractor", "field": "health"},
    {"name": "border", "actor": "public authority", "field": "national security"},
    {"name": "drone", "actor": "contractor", "field": "national defense"},
    {"name": "lab", "actor": "private", "field": "research"},
    {"name": "loans", "actor": "private", "field": "credit"},
]
# ten parties made up by the course, and whether each is a member state of the Council of Europe; the union is not one,
# like the EU
MEMBER = {"alba": True, "brio": True, "cora": True, "dune": True, "elm": True, "fjord": True, "gale": True,
          "union": False, "isle": False, "far": False}
# six orders of ratifications made up by the course
RUNS = [
    ["union", "alba", "isle", "brio", "cora", "dune"],
    ["union", "alba", "brio"],
    ["alba", "brio", "cora", "dune", "elm"],
    ["union", "isle", "far", "dune", "elm", "fjord"],
    ["alba", "union", "isle", "far", "brio", "gale"],
    ["alba", "brio", "cora", "union"],
]


def justified(measure):
    legitimate = measure["aim"] in AIMS
    return measure["law"] and legitimate and measure["necessary"]


def covered(activity, declared):
    if activity["field"] in EXCLUDED:
        return False
    return activity["actor"] != "private" or declared


def trigger(ratifications):
    total = 0
    members = 0
    for party in ratifications:
        total = total + 1
        if MEMBER[party]:
            members = members + 1
        if total >= 5 and members >= 3:
            return party
    return None


def _counts(run) -> list:
    """The ratifications so far and the member states among them, after each party of the run."""
    out, total, members = [], 0, 0
    for party in run:
        total, members = total + 1, members + MEMBER[party]
        out.append((total, members))
    return out


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "justified": [m["name"] for m in MEASURES if justified(m)],
        "covered": {a["name"]: [covered(a, False), covered(a, True)] for a in ACTIVITIES},
        "trigger": [trigger(r) for r in RUNS],
        "counts": [_counts(r) for r in RUNS],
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
        "title": "Four sources of rights for AI in Europe",
        "caption": "What each one protects, as of 2 December 2026",
        "bands": [("European Convention on Human Rights (ECHR), 1950", [
                      "a treaty of the Council of Europe, binding its states",
                      "Article 8: respect for private and family life",
                      "an interference needs a law, a listed aim and necessity"]),
                  ("Convention 108 (1981) and 108+ (2018)", [
                      "the Council of Europe's treaty on personal data",
                      "108+ adds biometric data and algorithmic transparency",
                      "states outside the Council of Europe can join"]),
                  ("Charter of Fundamental Rights of the EU", [
                      "binding since 1 December 2009, with 54 articles",
                      "Article 7: private life; Article 8: personal data",
                      "binds the EU, and its states when they apply EU law"]),
                  ("Framework Convention on AI, 2024", [
                      "AI of public authorities and those acting for them",
                      "private companies in full only if a state declares it",
                      "in force after 5 ratifications, 3 by member states"])],
        "alt": "Four sources of rights for AI in Europe, and what each one protects, as of 2 December 2026. The "
               "European Convention on Human Rights, ECHR, of 1950: a treaty of the Council of Europe that binds its "
               "states; Article 8 protects private and family life; an interference needs a law, a listed aim and "
               "necessity. Convention 108 of 1981 and Convention 108+ of 2018, on personal data: the Council of "
               "Europe's treaty on personal data; 108+ adds biometric data and algorithmic transparency; states "
               "outside the Council of Europe can join. The Charter of Fundamental Rights of the EU: binding since 1 "
               "December 2009, with 54 articles; Article 7 protects private life and Article 8 personal data; it binds "
               "the EU, and its states when they apply EU law. The Framework Convention on AI of the Council of "
               "Europe, of 2024: for AI of public authorities and those acting for them; for private companies in "
               "full only if a state declares it; in force after 5 ratifications, 3 of them by member states.",
    },
    "nl": {
        "title": "Vier bronnen van rechten voor AI in Europa",
        "caption": "Wat elke bron beschermt, stand op 2 december 2026",
        "bands": [("EVRM, het mensenrechtenverdrag van 1950", [
                      "een verdrag van de Raad van Europa, bindend voor de staten",
                      "artikel 8: respect voor privéleven en familieleven",
                      "een inmenging vraagt een wet, een genoemd doel en noodzaak"]),
                  ("Verdrag 108 (1981) en 108+ (2018)", [
                      "het verdrag over persoonsgegevens van de Raad van Europa",
                      "108+ voegt biometrische gegevens en algoritmische",
                      "transparantie toe; ook staten buiten de Raad doen mee"]),
                  ("Handvest van de grondrechten van de EU", [
                      "bindend sinds 1 december 2009, met 54 artikelen",
                      "artikel 7: privéleven; artikel 8: persoonsgegevens",
                      "bindt de EU, en de lidstaten bij het toepassen van EU-recht"]),
                  ("AI-verdrag van de Raad van Europa, 2024", [
                      "AI van overheden en van wie namens een overheid handelt",
                      "bedrijven alleen volledig als een staat dat verklaart",
                      "in werking na 5 ratificaties, 3 door lidstaten"])],
        "alt": "Vier bronnen van rechten voor AI in Europa, en wat elke bron beschermt, stand op 2 december 2026. Het "
               "Europees Verdrag voor de Rechten van de Mens, EVRM, van 1950: een verdrag van de Raad van Europa, "
               "bindend voor de staten; artikel 8 beschermt het privéleven en het familieleven; een inmenging vraagt "
               "een wet, een genoemd doel en noodzaak. Verdrag 108 van 1981 en Verdrag 108+ van 2018, over "
               "persoonsgegevens: het verdrag over persoonsgegevens van de Raad van Europa; 108+ voegt biometrische "
               "gegevens en algoritmische transparantie toe; ook staten buiten de Raad van Europa doen mee. Het "
               "Handvest van de grondrechten van de EU: bindend sinds 1 december 2009, met 54 artikelen; artikel 7 "
               "beschermt het privéleven en artikel 8 de persoonsgegevens; het Handvest bindt de EU, en de lidstaten "
               "bij het toepassen van EU-recht. Het AI-verdrag van de Raad van Europa, van 2024: voor AI van "
               "overheden en van wie namens een overheid handelt; voor bedrijven alleen volledig als een staat dat "
               "verklaart; in werking na 5 ratificaties, waarvan 3 door lidstaten.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """The ECHR, Convention 108 and 108+, the Charter and the Framework Convention on AI, one band each. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top = _BTOP
    for head, lines in w["bands"]:
        h = _band_height(lines)
        parts += [_rect(8, top, 314, h, "var(--ea-page)", ink3, rx=4), _t(16, top + 15, head, 10, 700, ink)]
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


# ======== the pictures of the learner's own functions =================================================================

YOURS_TEXT = {
    "en": {
        "justified": {
            "title": "Your justified on six measures",
            "intro": "For each measure of `C.MEASURES`, its aim and the three conditions of Article 8(2): a filled "
                     "box holds, a plain box does not. The chip is what your `justified` gives: a wash means `True`, "
                     "justified; a plain chip means `False`.",
            "none": "Here come your answers, once `justified(measure)` gives back `True` or `False`.",
            "right": "Right: camera and tracker meet all three conditions. Scan lacks a law, profile a legitimate aim, "
                     "and score and faces the necessity.",
            "off": "The chips with a dashed line differ from what the course gives: does the measure have a law, a "
                   "legitimate aim and necessity, all three?",
            "necessary": "Your function lets score and faces through, with a law and an aim from the list, though "
                         "they are not necessary. Does it ask for the necessity as well?",
            "any": "Your function lets a measure through as soon as one condition holds, scan and profile too. Must "
                   "all three hold?",
            "law": "Your function lets scan through, which has no law. Does it ask whether a law provides for the "
                   "measure?",
            "aim": "Your function lets profile through, whose aim, advertising, is not in `AIMS`. Does it use "
                   "`legitimate`?",
            "elsewhere": "Right for these measures, but not for the other cases of the check. Does your function use "
                         "`measure` and `legitimate`, and nothing fixed?",
        },
        "covered": {
            "title": "Your covered on seven activities",
            "intro": "For each activity of `C.ACTIVITIES`, who acts and in which field, with what your `covered` "
                     "gives in a state without a declaration and in a state with one. A wash means `True`, covered; "
                     "a plain chip means `False`.",
            "none": "Here come your answers, once `covered(activity, declared)` gives back `True` or `False`.",
            "right": "Right: benefits and triage are covered in every state, hiring and loans only with a "
                     "declaration, and border, drone and lab never.",
            "off": "The chips with a dashed line differ from what the course gives: is the field outside "
                   "`EXCLUDED`, and is the actor not private, or did the state declare it?",
            "public": "Your function leaves out triage without a declaration, though a contractor acts on behalf of "
                      "a public authority. Does it treat every actor that is not private the same?",
            "and": "Your function asks for a declaration even for a public authority, such as benefits. Is one of "
                   "the two enough?",
            "ignores": "Your function gives the same with a declaration as without one, so hiring and loans stay "
                       "out. Does it use `declared`?",
            "declared": "Your function looks at the declaration only, so benefits and triage drop out without one. "
                        "Does it ask who acts?",
            "elsewhere": "Right for these activities, but not for the other cases of the check. Does your function "
                         "use `activity` and `declared`, and nothing fixed?",
        },
        "trigger": {
            "title": "Your trigger on six orders",
            "intro": "For each order of `C.RUNS`, the parties in the order in which they ratify. Under each chip: the "
                     "ratifications so far, and how many of them come from member states. A wash marks the party "
                     "that your `trigger` gives; `None` means the treaty never enters into force.",
            "none": "Here come your answers, once `trigger(ratifications)` gives back a party or `None`.",
            "right": "Right: cora, elm, fjord and gale bring the treaty into force, each at 5 ratifications or more "
                     "with 3 member states. The second and the last order never get there.",
            "off": "The chips with a dashed line differ from what the course gives: is it the first party with at "
                   "least 5 ratifications and at least 3 member states?",
            "total": "Your function stops at the fifth ratification, such as elm in the fourth order, with only 2 "
                     "member states. Does it count the member states as well?",
            "members": "Your function waits for 5 member states, so in the first order, cora is not enough. Are 3 "
                       "member states enough?",
            "or": "Your function stops as soon as one of the two counts is high enough, such as at cora in the third "
                  "order. Must both be high enough?",
            "above": "Your function waits for more than 5 ratifications, so in the first order it gives dune, after "
                     "cora. Are 5 enough?",
            "elsewhere": "Right for these orders, but not for the other cases of the check. Does your function use "
                         "`ratifications` and `MEMBER`, and nothing fixed?",
        },
        "yours": {"justified": "yours: justified(measure)",
                  "covered": "yours: covered(activity, declared)",
                  "trigger": "yours: trigger(ratifications)"},
        "yes": "yes",
        "no": "no",
        "conditions": ("law", "aim", "necessary"),
        "aim": "aim: {a}",
        "aims": {},
        "actors": {},
        "fields": {},
        "declaration": "declaration by the state",
        "without": "without",
        "with": "with",
        "alt": {"justified": "Your justified on six measures: {rows}.",
                "covered": "Your covered on seven activities: {rows}.",
                "trigger": "Your trigger on six orders: {rows}."},
    },
    "nl": {
        "justified": {
            "title": "Je justified op zes maatregelen",
            "intro": "Voor elke maatregel van `C.MEASURES` het doel en de drie voorwaarden van artikel 8, lid 2: een "
                     "gevuld vakje klopt, een leeg vakje niet. Het label is wat je `justified` geeft: gekleurd "
                     "betekent `True`, gerechtvaardigd; zonder kleur betekent `False`.",
            "none": "Hier komen je antwoorden, zodra `justified(measure)` `True` of `False` teruggeeft.",
            "right": "Goed: camera en tracker voldoen aan alle drie de voorwaarden. Scan mist een wet, profile een "
                     "legitiem doel, en score en faces de noodzaak.",
            "off": "De vakjes met een stippellijn wijken af van wat de course geeft: heeft de maatregel een wet, een "
                   "legitiem doel en noodzaak, alle drie?",
            "necessary": "Je functie laat score en faces door, met een wet en een doel uit de lijst, terwijl de "
                         "maatregelen niet nodig zijn. Vraagt je functie ook naar de noodzaak?",
            "any": "Je functie laat een maatregel door zodra één voorwaarde klopt, ook scan en profile. Moeten alle "
                   "drie kloppen?",
            "law": "Je functie laat scan door, zonder wet. Vraagt je functie of een wet in de maatregel voorziet?",
            "aim": "Je functie laat profile door, met reclame als doel, en reclame staat niet in `AIMS`. Gebruikt je "
                   "functie `legitimate`?",
            "elsewhere": "Goed voor deze maatregelen, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `measure` en `legitimate`, en niets vasts?",
        },
        "covered": {
            "title": "Je covered op zeven activiteiten",
            "intro": "Voor elke activiteit van `C.ACTIVITIES` wie handelt en op welk terrein, met wat je `covered` "
                     "geeft in een staat zonder verklaring en in een staat met een verklaring. Gekleurd betekent "
                     "`True`, het verdrag geldt; zonder kleur betekent `False`.",
            "none": "Hier komen je antwoorden, zodra `covered(activity, declared)` `True` of `False` teruggeeft.",
            "right": "Goed: het verdrag geldt voor benefits en triage in elke staat, voor hiring en loans alleen met "
                     "een verklaring, en voor border, drone en lab nooit.",
            "off": "De vakjes met een stippellijn wijken af van wat de course geeft: ligt het terrein buiten "
                   "`EXCLUDED`, en is de handelende partij geen privépartij, of heeft de staat het verklaard?",
            "public": "Je functie laat triage zonder verklaring weg, terwijl een opdrachtnemer namens een overheid "
                      "handelt. Behandelt je functie elke partij behalve een privépartij hetzelfde?",
            "and": "Je functie vraagt zelfs bij een overheid om een verklaring, zoals bij benefits. Is één van de "
                   "twee genoeg?",
            "ignores": "Je functie geeft met een verklaring hetzelfde als zonder, dus hiring en loans blijven "
                       "buiten. Gebruikt je functie `declared`?",
            "declared": "Je functie kijkt alleen naar de verklaring, dus benefits en triage vallen zonder verklaring "
                        "weg. Vraagt je functie wie handelt?",
            "elsewhere": "Goed voor deze activiteiten, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `activity` en `declared`, en niets vasts?",
        },
        "trigger": {
            "title": "Je trigger op zes volgordes",
            "intro": "Voor elke volgorde van `C.RUNS` de partijen in de volgorde van de ratificaties. Onder elk "
                     "label: het aantal ratificaties tot dan toe, en hoeveel daarvan van lidstaten komen. Gekleurd is "
                     "de partij die je `trigger` geeft; `None` betekent dat het verdrag nooit in werking treedt.",
            "none": "Hier komen je antwoorden, zodra `trigger(ratifications)` een partij of `None` teruggeeft.",
            "right": "Goed: cora, elm, fjord en gale brengen het verdrag in werking, elk bij 5 ratificaties of meer "
                     "met 3 lidstaten. De tweede en de laatste volgorde komen er nooit.",
            "off": "De vakjes met een stippellijn wijken af van wat de course geeft: is het de eerste partij met "
                   "minstens 5 ratificaties en minstens 3 lidstaten?",
            "total": "Je functie stopt bij de vijfde ratificatie, zoals elm in de vierde volgorde, met slechts 2 "
                     "lidstaten. Telt je functie ook de lidstaten?",
            "members": "Je functie wacht op 5 lidstaten, dus is cora in de eerste volgorde niet genoeg. Zijn 3 "
                       "lidstaten genoeg?",
            "or": "Je functie stopt zodra één van de twee aantallen hoog genoeg is, zoals bij cora in de derde "
                  "volgorde. Moeten beide hoog genoeg zijn?",
            "above": "Je functie wacht op meer dan 5 ratificaties, dus geeft je functie in de eerste volgorde dune, "
                     "na cora. Zijn 5 genoeg?",
            "elsewhere": "Goed voor deze volgordes, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `ratifications` en `MEMBER`, en niets vasts?",
        },
        "yours": {"justified": "jouw antwoord: justified(measure)",
                  "covered": "jouw antwoord: covered(activity, declared)",
                  "trigger": "jouw antwoord: trigger(ratifications)"},
        "yes": "ja",
        "no": "nee",
        "conditions": ("wet", "doel", "nodig"),
        "aim": "doel: {a}",
        "aims": {"national security": "nationale veiligheid", "public safety": "openbare veiligheid",
                 "economic well-being": "economisch welzijn", "prevention of crime": "voorkomen van misdaad",
                 "health or morals": "gezondheid of goede zeden", "rights of others": "rechten van anderen",
                 "advertising": "reclame"},
        "actors": {"public authority": "overheid", "contractor": "opdrachtnemer", "private": "privépartij"},
        "fields": {"welfare": "uitkeringen", "jobs": "werk", "health": "zorg", "national security":
                   "nationale veiligheid", "national defense": "defensie", "research": "onderzoek",
                   "credit": "krediet"},
        "declaration": "verklaring van de staat",
        "without": "zonder",
        "with": "met",
        "alt": {"justified": "Je justified op zes maatregelen: {rows}.",
                "covered": "Je covered op zeven activiteiten: {rows}.",
                "trigger": "Je trigger op zes volgordes: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_BOXES = ((108.0, 44.0), (156.0, 44.0), (204.0, 52.0))   # where the three boxes of justified start, and how wide


def _bools(v) -> bool:
    return type(v) is list and all(type(x) is bool for x in v)


def _parties(v) -> bool:
    """A list of parties or None, with at least one party: a function that gives None for every order gives nothing."""
    return (type(v) is list and all(x is None or isinstance(x, str) for x in v)
            and any(isinstance(x, str) for x in v))


def _elsewhere(seen, fn, course, compare) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(compare(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _chip(x: float, y: float, w: float, text_: str, mine: bool, right_: bool) -> list:
    """A chip of an answer or a party: plain when neither the learner's answer nor the course's has it, in the color
    of the learner's answer when the answer is right, in the color of a mistake with a dashed box around it when it is
    not."""
    pred, loss, ink, ink2, ink3 = _COLORS
    if right_ and not mine:
        return [_rect(x, y, w, 14, "none", ink3, rx=2), _t(x + w / 2, y + 10, text_, 8, 500, ink2, "middle", _MONO)]
    out = [_rect(x, y, w, 14, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)", pred if right_ else loss,
                 rx=2)]
    if not right_:
        out.append(_rect(x - 2, y - 2, w + 4, 18, "none", ink, "2 1.5", rx=3))
    out.append(_t(x + w / 2, y + 10, text_, 8, 700, pred if right_ else loss, "middle", _MONO))
    return out


def _answers(fn, items) -> list:
    return [fn(copy.deepcopy(item)) for item in items]


def _justified_is(test):
    """justified with the course's first line, and `test(measure, legitimate)` as its answer."""
    def fn(measure):
        legitimate = measure["aim"] in AIMS
        return test(measure, legitimate)
    return fn


def justified_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["justified"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: _answers(fn, MEASURES))
        got = found_ if _bools(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _answers(justified, MEASURES)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["justified"], 10.5, 700, loss if off else pred, "end")]
    y = 20.0
    alt_rows = []
    for measure, mine, should in zip(MEASURES, got, want):
        aim = words_["aims"].get(measure["aim"], measure["aim"])
        holds = (measure["law"], measure["aim"] in AIMS, measure["necessary"])
        parts += [_t(10, y + 12, measure["name"], 9, 700, ink if mine == should else loss, "start", _MONO),
                  _t(10, y + 25, words_["aim"].format(a=aim), 8, 500, ink3)]
        for (x, width), label, ok in zip(_BOXES, words_["conditions"], holds):
            if ok:
                parts += [_rect(x, y + 3, width, 14, "var(--ea-inset)", ink2, rx=2),
                          _t(x + width / 2, y + 13, label, 8, 700, ink, "middle")]
            else:
                parts += [_rect(x, y + 3, width, 14, "none", ink3, rx=2),
                          _t(x + width / 2, y + 13, label, 8, 400, ink3, "middle")]
        parts += _chip(262, y + 3, 56, words_["yes"] if mine else words_["no"], mine, mine == should)
        held = ", ".join(f"{label}: {words_['yes'] if ok else words_['no']}"
                         for label, ok in zip(words_["conditions"], holds))
        alt_rows.append(f'{measure["name"]}, {words_["aim"].format(a=aim)}, {held}: '
                        + (words_["yes"] if mine else words_["no"]))
        y += 32
    if off:
        if got == _answers(_justified_is(lambda m, legit: m["law"] and legit), MEASURES):
            note = _note(w["necessary"], _LOSS_UI)
        elif got == _answers(_justified_is(lambda m, legit: m["law"] or legit or m["necessary"]), MEASURES):
            note = _note(w["any"], _LOSS_UI)
        elif got == _answers(_justified_is(lambda m, legit: legit and m["necessary"]), MEASURES):
            note = _note(w["law"], _LOSS_UI)
        elif got == _answers(_justified_is(lambda m, legit: m["law"] and m["necessary"]), MEASURES):
            note = _note(w["aim"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, justified, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["justified"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


def _covered_is(test):
    """covered with the course's first two lines, and `test(activity, declared)` as its answer."""
    def fn(activity, declared):
        if activity["field"] in EXCLUDED:
            return False
        return test(activity, declared)
    return fn


def _pairs(fn) -> list:
    """What fn gives for each activity, without and with a declaration, as one flat list."""
    return [fn(copy.deepcopy(a), declared) for a in ACTIVITIES for declared in (False, True)]


def covered_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["covered"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: _pairs(fn))
        got = found_ if _bools(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _pairs(covered)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["covered"], 10.5, 700, loss if off else pred, "end"),
             _t(258, 28, words_["declaration"], 8, 600, ink2, "middle"),
             _t(225, 39, words_["without"], 8, 500, ink3, "middle"),
             _t(291, 39, words_["with"], 8, 500, ink3, "middle")]
    y = 44.0
    alt_rows = []
    for k, activity in enumerate(ACTIVITIES):
        mine, should = got[2 * k:2 * k + 2], want[2 * k:2 * k + 2]
        who = (f'{words_["actors"].get(activity["actor"], activity["actor"])}, '
               f'{words_["fields"].get(activity["field"], activity["field"])}')
        parts += [_t(10, y + 11, activity["name"], 9, 700, ink if mine == should else loss, "start", _MONO),
                  _t(10, y + 22, who, 8, 500, ink3)]
        for j, x in enumerate((196.0, 262.0)):
            parts += _chip(x, y + 4, 58, words_["yes"] if mine[j] else words_["no"], mine[j], mine[j] == should[j])
        alt_rows.append(f'{activity["name"]}, {who}: {words_["without"]} '
                        f'{words_["yes"] if mine[0] else words_["no"]}, {words_["with"]} '
                        f'{words_["yes"] if mine[1] else words_["no"]}')
        y += 28
    if off:
        if got == _pairs(_covered_is(lambda a, d: a["actor"] == "public authority" or d)):
            note = _note(w["public"], _LOSS_UI)
        elif got == _pairs(_covered_is(lambda a, d: a["actor"] != "private" and d)):
            note = _note(w["and"], _LOSS_UI)
        elif got == _pairs(_covered_is(lambda a, d: a["actor"] != "private")):
            note = _note(w["ignores"], _LOSS_UI)
        elif got == _pairs(_covered_is(lambda a, d: d)):
            note = _note(w["declared"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, covered, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["covered"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


def _trigger_is(test):
    """trigger with the course's loop, and `test(total, members)` as its condition."""
    def fn(ratifications):
        total = 0
        members = 0
        for party in ratifications:
            total = total + 1
            if MEMBER[party]:
                members = members + 1
            if test(total, members):
                return party
        return None
    return fn


def trigger_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["trigger"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: _answers(fn, RUNS))
        got = found_ if _parties(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _answers(trigger, RUNS)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["trigger"], 10.5, 700, loss if off else pred, "end")]
    y = 22.0
    alt_rows = []
    for run, mine, should in zip(RUNS, got, want):
        for k, (party, (total, members)) in enumerate(zip(run, _counts(run))):
            x = 10 + 44 * k
            parts += _chip(x, y, 40, party, party == mine, (party == mine) == (party == should))
            parts.append(_t(x + 20, y + 25, f"{total}/{members}", 8, 500, ink3, "middle", _MONO))
        if mine is None or mine not in run:
            parts.append(_t(322, y + 10, check._as_value(mine), 8, 700, pred if mine == should else loss, "end",
                            _MONO))
        alt_rows.append(f'{", ".join(run)}: {check._as_value(mine)}')
        y += 34
    if off:
        if got == _answers(_trigger_is(lambda t, m: t >= 5), RUNS):
            note = _note(w["total"], _LOSS_UI)
        elif got == _answers(_trigger_is(lambda t, m: m >= 5), RUNS):
            note = _note(w["members"], _LOSS_UI)
        elif got == _answers(_trigger_is(lambda t, m: t >= 5 or m >= 3), RUNS):
            note = _note(w["or"], _LOSS_UI)
        elif got == _answers(_trigger_is(lambda t, m: t > 5 and m >= 3), RUNS):
            note = _note(w["above"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, trigger, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["trigger"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y - 4, alt, parts) + note, alt=w["title"])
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
    """A value of the lesson's, written in the check's messages by its name, such as C.MEASURES[1]; the learner's
    function gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_MEASURE = [Named(m, f"C.MEASURES[{i}]") for i, m in enumerate(MEASURES)]
_ACTIVITY = [Named(a, f"C.ACTIVITIES[{i}]") for i, a in enumerate(ACTIVITIES)]
_RUN = [Named(r, f"C.RUNS[{i}]") for i, r in enumerate(RUNS)]
_GAME = {"name": "game", "law": False, "aim": "fun", "necessary": False}                  # nothing holds
_CHECKUP = {"name": "checkup", "law": True, "aim": "health or morals", "necessary": True}
_CLINIC = {"name": "clinic", "law": False, "aim": "health or morals", "necessary": False}  # only the aim holds
_POLL = {"name": "poll", "actor": "contractor", "field": "research"}
_NONE = []
_LATE = ["union", "isle", "far", "alba", "brio"]          # five ratifications, two of them by member states
_ALL = ["alba", "brio", "cora", "dune", "elm", "fjord", "gale"]


# exercise 1: justified, whether a measure meets the conditions of Article 8(2)
def _js(fill: str) -> str:
    return f'def justified(measure):\n    legitimate = measure["aim"] in AIMS\n    return {fill}\n'


_JS_START = _js("...")
_JS = _js('measure["law"] and legitimate and measure["necessary"]')
_JS_RETURN = '    return measure["law"] and legitimate and measure["necessary"]\n'
_JS_NECESSARY = _js('measure["law"] and legitimate')
_JS_ANY = _js('measure["law"] or legitimate or measure["necessary"]')
_JS_LAW = _js('legitimate and measure["necessary"]')
_JS_AIM = _js('measure["law"] and measure["necessary"]')


# exercise 2: covered, whether the AI treaty covers an activity
def _cv(fill: str) -> str:
    return ('def covered(activity, declared):\n    if activity["field"] in EXCLUDED:\n        return False\n'
            f'    return {fill}\n')


_CV_START = _cv("...")
_CV = _cv('activity["actor"] != "private" or declared')
_CV_RETURN = '    return activity["actor"] != "private" or declared\n'
_CV_PUBLIC = _cv('activity["actor"] == "public authority" or declared')
_CV_AND = _cv('activity["actor"] != "private" and declared')
_CV_IGNORES = _cv('activity["actor"] != "private"')
_CV_DECLARED = _cv("declared")


# exercise 3: trigger, the party whose ratification brings the treaty into force
def _tr(fill: str) -> str:
    return ('def trigger(ratifications):\n    total = 0\n    members = 0\n    for party in ratifications:\n'
            '        total = total + 1\n        if MEMBER[party]:\n            members = members + 1\n'
            f'        if {fill}:\n            return party\n    return None\n')


_TR_START = _tr("...")
_TR = _tr("total >= 5 and members >= 3")
_TR_IF = "        if total >= 5 and members >= 3:\n"
_TR_TOTAL = _tr("total >= 5")
_TR_MEMBERS = _tr("members >= 5")
_TR_OR = _tr("total >= 5 or members >= 3")
_TR_ABOVE = _tr("total > 5 and members >= 3")

# The visible cases of justified are camera, scan and profile, where every measure with a law and a legitimate aim is
# necessary too, so that leaving out the necessity gives the same; the hidden cases have score and faces. The visible
# cases of covered have a public authority and a private firm, and no contractor, so that asking for a public authority
# only gives the same; the hidden cases have triage. In the visible cases of trigger, the fifth ratification comes with
# at least three member states or never comes, so that counting the ratifications only gives the same; the hidden cases
# have the fourth and the fifth order.


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "justified": FunctionBox(
        name="justified",
        function="justified",
        start=_JS_START,
        solution=_JS,
        visible=[(_MEASURE[0],), (_MEASURE[1],), (_MEASURE[2],)],
        hidden=[(_MEASURE[3],), (_MEASURE[4],), (_MEASURE[5],), (_GAME,), (_CHECKUP,), (_CLINIC,)],
        names={"AIMS": AIMS},
        first=[_DOTS],
        picture=justified_picture,
        mistakes=[
            Mistake("any", wrong=_JS_ANY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lets a measure through as "
                       "soon as one condition holds. Must all three hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat een maatregel door zodra "
                       "één voorwaarde klopt. Moeten alle drie kloppen?"),
            Mistake("law", wrong=_JS_LAW,
                    en="`{call}` gives `{got}`, and it should give `{want}`: no law provides for this measure, and "
                       "Article 8(2) asks for one first. Does your function look at `measure[\"law\"]`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: geen wet voorziet in deze maatregel, en "
                       "artikel 8, lid 2, vraagt eerst om een wet. Kijkt je functie naar `measure[\"law\"]`?"),
            Mistake("aim", wrong=_JS_AIM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the aim of this measure is not in "
                       "`AIMS`. Does your function use `legitimate`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: het doel van deze maatregel staat niet in "
                       "`AIMS`. Gebruikt je functie `legitimate`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `measure` has a law, `legitimate` "
                            "is `True`, and `measure` is necessary.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `measure` een wet heeft, "
                            "`legitimate` `True` is, en `measure` nodig is."},
            "arguments": _args_text("measure", {"en": "one measure", "nl": "één maatregel"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your answer `True` only when the "
                            "law, the aim and the necessity all hold?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je antwoord alleen `True` als de "
                            "wet, het doel en de noodzaak alle drie kloppen?"},
            "almost": {"en": "Right for the cases the check shows first, where every measure with a law and a "
                             "legitimate aim is necessary too. But `{call}` gives `{got}`, and it should give "
                             "`{want}`. Does your function ask for the necessity as well?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke maatregel met een "
                             "wet en een legitiem doel ook nodig is. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Vraagt je functie ook naar de noodzaak?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which two measures have a law and a legitimate "
                              "aim, and still fail?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke twee maatregelen hebben een wet en "
                              "een legitiem doel, en slagen toch niet?"},
        },
    ),
    "covered": FunctionBox(
        name="covered",
        function="covered",
        start=_CV_START,
        solution=_CV,
        visible=[(_ACTIVITY[0], False), (_ACTIVITY[1], False), (_ACTIVITY[1], True)],
        hidden=[(_ACTIVITY[2], False), (_ACTIVITY[3], True), (_ACTIVITY[4], False), (_ACTIVITY[5], True),
                (_ACTIVITY[6], True), (_ACTIVITY[6], False), (_ACTIVITY[0], True), (_POLL, True)],
        names={"EXCLUDED": EXCLUDED},
        first=[_DOTS],
        picture=covered_picture,
        mistakes=[
            Mistake("and", wrong=_CV_AND,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function asks for a declaration "
                       "even when a public authority acts. Is one of the two enough?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt om een verklaring, zelfs "
                       "als een overheid handelt. Is één van de twee genoeg?"),
            Mistake("ignores", wrong=_CV_IGNORES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the state declared that the treaty "
                       "applies to private actors. Does your function use `declared`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: de staat heeft verklaard dat het verdrag "
                       "voor privépartijen geldt. Gebruikt je functie `declared`?"),
            Mistake("declared", wrong=_CV_DECLARED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: a public authority falls under the "
                       "treaty without a declaration. Does your function ask who acts?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: een overheid valt ook zonder verklaring "
                       "onder het verdrag. Vraagt je functie wie handelt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the actor of `activity` is not "
                            "private, or when `declared` is `True`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als de handelende partij van "
                            "`activity` geen privépartij is, of als `declared` `True` is."},
            "arguments": _args_text("activity, declared", {"en": "an activity and a declaration",
                                                           "nl": "een activiteit en een verklaring"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does the treaty cover a public "
                            "authority and its contractors always, and private actors only with a declaration?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geldt het verdrag altijd voor een "
                            "overheid en de opdrachtnemers, en voor privépartijen alleen met een verklaring?"},
            "almost": {"en": "Right for the cases the check shows first, where no contractor comes up. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. Does your function treat a contractor like "
                             "a public authority?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen opdrachtnemer "
                             "voorkomt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Behandelt je functie "
                             "een opdrachtnemer net als een overheid?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which activities does a declaration change, "
                              "and which ones stay out in every state?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke activiteiten maakt een "
                              "verklaring verschil, en welke blijven in elke staat buiten het verdrag?"},
        },
    ),
    "trigger": FunctionBox(
        name="trigger",
        function="trigger",
        start=_TR_START,
        solution=_TR,
        visible=[(_RUN[0],), (_RUN[1],), (_RUN[2],)],
        hidden=[(_RUN[3],), (_RUN[4],), (_RUN[5],), (_NONE,), (_LATE,), (_ALL,)],
        names={"MEMBER": MEMBER},
        first=[_DOTS],
        picture=trigger_picture,
        mistakes=[
            Mistake("members", wrong=_TR_MEMBERS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function waits for 5 member states. "
                       "Are 3 of the 5 enough?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie wacht op 5 lidstaten. Zijn 3 "
                       "van de 5 genoeg?"),
            Mistake("or", wrong=_TR_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function stops as soon as one of the "
                       "two counts is high enough. Must both be high enough?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stopt zodra één van de twee "
                       "aantallen hoog genoeg is. Moeten beide hoog genoeg zijn?"),
            Mistake("above", wrong=_TR_ABOVE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the treaty asks for five ratifications, "
                       "and your function waits for a sixth. Which sign also lets 5 through?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: het verdrag vraagt om vijf ratificaties, "
                       "en je functie wacht op een zesde. Welk teken laat 5 ook door?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `total` is at least 5 and "
                            "`members` at least 3.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `total` minstens 5 is en "
                            "`members` minstens 3."},
            "arguments": _args_text("ratifications", {"en": "one list of parties", "nl": "één lijst met partijen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function stop at the "
                            "first party with at least 5 ratifications and at least 3 member states?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Stopt je functie bij de eerste partij "
                            "met minstens 5 ratificaties en minstens 3 lidstaten?"},
            "almost": {"en": "Right for the cases the check shows first, where the fifth ratification brings three "
                             "member states, or never comes. But `{call}` gives `{got}`, and it should give "
                             "`{want}`. Does your function count the member states as well?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de vijfde ratificatie "
                             "drie lidstaten meebrengt, of nooit komt. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Telt je functie ook de lidstaten?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which orders is the fifth ratification not "
                              "enough?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welke volgordes is de vijfde "
                              "ratificatie niet genoeg?"},
        },
    ),
}

REQUIRED = ["justified", "covered", "trigger", "basis"]

CASES = [
    ("justified", _JS_START, "empty", None),
    ("justified", "", "empty", None),
    ("justified", _JS, "correct", None),
    ("justified", _js('legitimate and measure["necessary"] and measure["law"]'), "correct", None),
    ("justified", _js('not (not measure["law"] or not legitimate or not measure["necessary"])'), "correct", None),
    ("justified", 'def justified(measure):\n    if not measure["law"]:\n        return False\n'
                  '    if measure["aim"] not in AIMS:\n        return False\n    return measure["necessary"]\n',
     "correct", None),
    ("justified", _JS_NECESSARY, "almost", None),
    ("justified", _js('measure["law"] and legitimate and measure["name"] != "score"'), "almost", None),
    ("justified", _JS_ANY, "wrong", "any"),
    ("justified", _JS_LAW, "wrong", "law"),
    ("justified", _JS_AIM, "wrong", "aim"),
    ("justified", _js("True"), "wrong", None),
    ("justified", _js('measure["law"] and not legitimate and measure["necessary"]'), "wrong", None),
    ("justified", _js('measure["Law"] and legitimate and measure["necessary"]'), "error", None),
    ("justified", _js('measure[law] and legitimate and measure["necessary"]'), "error", None),
    ("justified", _js('measure["law"] and legitimate and measure["necessary"'), "error", None),
    ("justified", _JS.replace("def justified(measure):", "def justified(measure, aims):"), "error", "arguments"),
    ("justified", 'def justified(measure):\n    if measure == -1:\n        return False\n', "wrong", "unreached"),
    ("justified", _JS.replace("return ", "answer = "), "wrong", "no-return"),
    ("justified", _JS.replace(_JS_RETURN, '    print(measure["law"] and legitimate and measure["necessary"])\n'),
     "wrong", "prints"),
    ("justified", _JS + "    more = ...\n", "wrong", "dots-left"),
    ("justified", "x = 1\n", "wrong", "no-function"),
    ("covered", _CV_START, "empty", None),
    ("covered", "", "empty", None),
    ("covered", _CV, "correct", None),
    ("covered", _cv('declared or activity["actor"] != "private"'), "correct", None),
    ("covered", _cv('not (activity["actor"] == "private" and not declared)'), "correct", None),
    ("covered", _cv('activity["actor"] in ["public authority", "contractor"] or declared'), "correct", None),
    ("covered", _CV_PUBLIC, "almost", None),
    ("covered", _cv('activity["actor"] == "public authority" or declared == True'), "almost", None),
    ("covered", _CV_AND, "wrong", "and"),
    ("covered", _CV_IGNORES, "wrong", "ignores"),
    ("covered", _CV_DECLARED, "wrong", "declared"),
    ("covered", _cv('activity["actor"] == "private" or declared'), "wrong", None),
    ("covered", _cv("True"), "wrong", None),
    ("covered", _cv('activity["Actor"] != "private" or declared'), "error", None),
    ("covered", _cv('activity[actor] != "private" or declared'), "error", None),
    ("covered", _cv('activity["actor"] != "private" or declared)'), "error", None),
    ("covered", _CV.replace("def covered(activity, declared):", "def covered(activity):"), "error", "arguments"),
    ("covered", 'def covered(activity, declared):\n    if activity == -1:\n        return False\n', "wrong",
     "unreached"),
    ("covered", _CV.replace("return ", "answer = "), "wrong", "no-return"),
    ("covered", _CV.replace(_CV_RETURN, '    print(activity["actor"] != "private" or declared)\n'), "wrong",
     "prints"),
    ("covered", _CV + "    more = ...\n", "wrong", "dots-left"),
    ("covered", "x = 1\n", "wrong", "no-function"),
    ("trigger", _TR_START, "empty", None),
    ("trigger", "", "empty", None),
    ("trigger", _TR, "correct", None),
    ("trigger", _tr("members >= 3 and total >= 5"), "correct", None),
    ("trigger", _tr("not (total < 5 or members < 3)"), "correct", None),
    ("trigger", 'def trigger(ratifications):\n    for k in range(len(ratifications)):\n'
                '        so_far = ratifications[:k + 1]\n'
                '        if len(so_far) >= 5 and sum(MEMBER[p] for p in so_far) >= 3:\n'
                '            return ratifications[k]\n    return None\n', "correct", None),
    ("trigger", _TR_TOTAL, "almost", None),
    ("trigger", _tr("total == 5"), "almost", None),
    ("trigger", _TR_MEMBERS, "wrong", "members"),
    ("trigger", _TR_OR, "wrong", "or"),
    ("trigger", _TR_ABOVE, "wrong", "above"),
    ("trigger", _tr("members >= 3"), "wrong", None),
    ("trigger", _tr("total >= 5 and members >= 3").replace("return party", "return total"), "wrong", None),
    ("trigger", _tr("total >= 5 and members >= 3").replace("MEMBER[party]", "Member[party]"), "error", None),
    ("trigger", _tr("total >= 5 and members >= 3").replace("MEMBER[party]", "MEMBER[ratifications]"), "error",
     None),
    ("trigger", _tr("total >= 5 and members >= 3:"), "error", None),
    ("trigger", _TR.replace("def trigger(ratifications):", "def trigger(ratifications, member):"), "error",
     "arguments"),
    ("trigger", 'def trigger(ratifications):\n    if ratifications == -1:\n        return None\n', "wrong",
     "unreached"),
    ("trigger", _TR.replace("            return party\n", "            answer = party\n")
                .replace("    return None\n", "    answer = None\n"), "wrong", "no-return"),
    ("trigger", _TR.replace("            return party\n", "            print(party)\n")
                .replace("    return None\n", "    print(None)\n"), "wrong", "prints"),
    ("trigger", _TR + "    more = ...\n", "wrong", "dots-left"),
    ("trigger", "x = 1\n", "wrong", "no-function"),
]
