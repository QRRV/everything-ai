"""Checks of the lesson law-voice-and-likeness: rule gives the rule that covers one thing that a clone uses in one place,
cover gives the rule for each thing that a clone uses, and gaps gives the clones that use something no rule covers, as the
course simplifies copyright and personality rights in the Netherlands, New York and Tennessee.

Sources, read on 2 December 2026. This lesson is not legal advice: the law can change, two of the rules below are bills,
and the case of Lovo has no final judgment.
- Midler v. Ford Motor Co., 849 F.2d 460, US Court of Appeals for the Ninth Circuit, decided 22 June 1988 (Judge
  Noonan), as published on law.resource.org: "A voice is not copyrightable." and "A voice is as distinctive and personal
  as a face." In 1985, the agency Young & Rubicam made nineteen commercials for Lincoln Mercury, a part of Ford; Ford had
  a license for the song "Do You Want To Dance", and when the singer Bette Midler declined, the agency hired a former
  backup singer of Midler's, Ula Hedwig, to sound as much as possible like the Bette Midler record. The court held "that
  when a distinctive voice of a professional singer is widely known and is deliberately imitated in order to sell a
  product, the sellers have appropriated what is not theirs and have committed a tort in California", reversed the
  summary judgment and sent the case back for trial.
- Lehrman v. Lovo, Inc., US District Court for the Southern District of New York, No. 1:24-cv-03770-JPO, opinion and
  order of 10 July 2025 (Judge J. Paul Oetken), on nysd.uscourts.gov: the voice actors Paul Lehrman and Linnea Sage
  claimed that Lovo sold clones of their voices in its text-to-speech service. The court dismissed the federal trademark
  and copyright claims for the most part, and held that "claims for misappropriation of a voice, like the ones here, may
  be properly asserted under Sections 50 and 51" of the New York Civil Rights Law, which protects the name, portrait,
  picture and voice of a living person against use for advertising or trade without written consent. Skadden, 17 July
  2025: the claims under New York's consumer protection law (General Business Law sections 349 and 350) and for breach
  of contract go on as well.
- ELVIS Act, Tennessee: the Ensuring Likeness Voice and Image Security Act, signed on 21 March 2024 (Office of the
  Governor of Tennessee), in force since 1 July 2024 (Holland & Knight, 1 April 2024). It adds the voice, actual or
  simulated, to the Personal Rights Protection Act of 1984, which covered name, photograph and likeness, and makes liable
  whoever makes available a tool "the primary purpose or function of which is to produce a particular, identifiable
  individual's photograph, voice or likeness", knowing that the use is not authorized.
- NO FAKES Act of 2026 (Nurture Originals, Foster Art, and Keep Entertainment Safe Act), S. 4591: Holland & Knight, 22
  June 2026, says the Senate Judiciary Committee advanced it unanimously by voice vote on 18 June 2026 and that it moves
  to the full Senate; Byte Back, 20 August 2026, gives 22 June and says that it has not passed. It would create a
  federal right in a digital replica of a person's voice and visual likeness, with a notice-and-takedown procedure.
- Denmark: bill L 49, tabled in the Folketing on 8 October 2026 by the culture minister Zenia Stampe (PPC Land, 9
  October 2026; Afterglow, 13 October 2026, updated 22 October 2026; Bech Bruun, undated), after a political agreement of
  26 June 2025; an earlier version lapsed at the general election (PPC Land). A new section 73a of the copyright act
  would forbid making realistic, digitally generated imitations of a natural person's appearance, voice or movements
  available to the public without consent, with exceptions for caricature, satire, parody, criticism of power and social
  criticism, but not for misinformation that can cause serious danger; whoever makes the imitation available has to
  prove consent. Performing artists get a right of their own, section 65a. Planned in force on 1 January 2027, if the
  Folketing passes it. Verfassungsblog (Alma Eggers, 26 March 2026): the right is "modelled as a neighbouring right to
  copyright law", a departure from personality rights that cannot be transferred.
- The Netherlands: internetconsultatie.nl, Zeggenschap over deepfakes, memorie van toelichting (document 14831): a bill
  of the member of parliament Dral (VVD) for a neighboring right against deepfakes of persons, in the Wet op de naburige
  rechten (a new article 7c), for the face and the voice of a natural person, for 70 years after death; the portrait right
  of articles 19 to 21 of the Auteurswet covers a portrait, and "Het portretrecht beschermt bovendien niet tegen voice
  clones." The consultation ran from 30 October 2025 to 31 December 2025. Aanhangsel Handelingen II 2025-2026, nr. 1351
  (2026D12013), answers of minister Van Weel and state secretary Aerdts, received on 17 March 2026: the bill "is (nog)
  niet ingediend bij de Tweede Kamer", and whether it goes on is up to the successor of the former member Dral. NOS, 15
  July 2025: GL-PvdA, VVD, NSC and D66 want such a right. Erasmus School of Law, 21 August 2025: for a deepfake of a face,
  a reasonable interest under the portrait right is easy to assume.
- Article 50(4) of the AI Act, as the lesson law-ai-act-transparency read it: whoever deploys an AI system that makes a
  deepfake discloses that the content was generated or manipulated; Article 50 applies from 2 August 2026.
The six clones are made up by the course; the app is modeled on Lehrman v. Lovo. The places, the works and what personality
rights protect are simplified, and a style is in the cases as a thing that none of the three rules covers. The pictures
show the learner's text with html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-voice-and-likeness"
LANGS = ("en", "nl")

# the kinds of works that copyright protects in the course: things that someone made
WORKS = ["recording", "photo", "film"]
# what personality rights protect in three places, as the course simplifies them on 2 December 2026
PERSONAL = {
    "NL": ["face"],            # the Dutch portrait right, articles 19 to 21 of the Auteurswet
    "NY": ["face", "voice"],   # sections 50 and 51 of the New York Civil Rights Law
    "TN": ["face", "voice"],   # Tennessee, with the ELVIS Act of 2024
}
# six clones made up by the course: a name, the place where the clone is published, and what it uses
CLONES = [
    {"name": "app", "place": "NY", "uses": ["voice"]},                     # an app that sells a cloned voice
    {"name": "song", "place": "TN", "uses": ["voice"]},                    # a new song with a cloned voice
    {"name": "poster", "place": "NL", "uses": ["face"]},                   # an ad with a generated face
    {"name": "podcast", "place": "NL", "uses": ["voice"]},                 # a podcast with a cloned voice
    {"name": "clip", "place": "NL", "uses": ["film", "face", "voice"]},    # a deepfake made from a TV film
    {"name": "audiobook", "place": "NY", "uses": ["recording", "voice"]},  # a voice made from recordings of a book
]
THINGS = ["recording", "photo", "film", "face", "voice", "style"]   # every thing in the cases, a style included


def rule(place, thing):
    if thing in WORKS:
        return "copyright"
    if thing in PERSONAL[place]:
        return "personality"
    return "none"


def cover(clone):
    found = []
    for thing in clone["uses"]:
        found.append(rule(clone["place"], thing))
    return found


def gaps(clones):
    return [clone["name"] for clone in clones if "none" in cover(clone)]


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "rules": {place: [rule(place, thing) for thing in THINGS] for place in PERSONAL},
        "cover": {clone["name"]: cover(clone) for clone in CLONES},
        "gaps": gaps(CLONES),
        "covered": [clone["name"] for clone in CLONES if "none" not in cover(clone)],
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
        "title": "What protects a person against a clone",
        "caption": "Three kinds of rules and a label, as of 2 December 2026",
        "bands": [("Copyright: the work", [
                      "a recording, a photo or a film that a clone copies",
                      "belongs to its maker, often not the person in it",
                      "a voice is not a work (Midler v. Ford, 1988)"]),
                  ("Personality rights: the person", [
                      "NL: the portrait right covers a face, not a voice",
                      "New York: name, picture and voice (Lovo, 2025)",
                      "Tennessee: the ELVIS Act adds the voice (2024)"]),
                  ("New rules for clones", [
                      "Denmark: bill L 49, planned from 1 January 2027",
                      "Netherlands: a draft bill, not in parliament yet",
                      "US: the NO FAKES Act passed a Senate committee"]),
                  ("AI Act, Article 50", [
                      "a deepfake has to say that it is generated",
                      "applies from 2 August 2026",
                      "a label tells people; it is not consent"])],
        "alt": "What protects a person against a clone: three kinds of rules and a label, as of 2 December 2026. "
               "Copyright, the work: a recording, a photo or a film that a clone copies; it belongs to its maker, often "
               "not the person in it; a voice is not a work, Midler v. Ford, 1988. Personality rights, the person: in "
               "the Netherlands, the portrait right covers a face, not a voice; New York protects name, picture and "
               "voice, Lovo, 2025; in Tennessee, the ELVIS Act adds the voice, 2024. New rules for clones: Denmark, "
               "bill L 49, planned from 1 January 2027; the Netherlands, a draft bill, not in parliament yet; the US, "
               "the NO FAKES Act passed a Senate committee. AI Act, Article 50: a deepfake has to say that it is "
               "generated; it applies from 2 August 2026; a label tells people, and it is not consent.",
    },
    "nl": {
        "title": "Wat iemand beschermt tegen een kloon",
        "caption": "Drie soorten regels en een label, stand op 2 december 2026",
        "bands": [("Auteursrecht: het werk", [
                      "een opname, foto of film die een kloon kopieert",
                      "van de maker, vaak niet van wie erin te zien is",
                      "een stem is geen werk (Midler tegen Ford, 1988)"]),
                  ("Persoonlijkheidsrechten: de persoon", [
                      "NL: het portretrecht dekt een gezicht, geen stem",
                      "New York: naam, beeld en stem (Lovo, 2025)",
                      "Tennessee: de ELVIS Act voegt de stem toe (2024)"]),
                  ("Nieuwe regels voor klonen", [
                      "Denemarken: wetsvoorstel L 49, vanaf 1 januari 2027",
                      "Nederland: een concept, nog niet bij de Kamer",
                      "VS: de NO FAKES Act door een commissie van de Senaat"]),
                  ("AI-verordening, artikel 50", [
                      "een deepfake moet zeggen dat de inhoud gemaakt is",
                      "geldt vanaf 2 augustus 2026",
                      "een label informeert, maar is geen toestemming"])],
        "alt": "Wat iemand beschermt tegen een kloon: drie soorten regels en een label, stand op 2 december 2026. "
               "Auteursrecht, het werk: een opname, foto of film die een kloon kopieert; het recht is van de maker, "
               "vaak niet van wie erin te zien is; een stem is geen werk, Midler tegen Ford, 1988. "
               "Persoonlijkheidsrechten, de persoon: in Nederland dekt het portretrecht een gezicht, geen stem; New "
               "York beschermt naam, beeld en stem, Lovo, 2025; in Tennessee voegt de ELVIS Act de stem toe, 2024. "
               "Nieuwe regels voor klonen: Denemarken, wetsvoorstel L 49, gepland vanaf 1 januari 2027; Nederland, een "
               "conceptwetsvoorstel, nog niet bij de Tweede Kamer ingediend; de VS, de NO FAKES Act kwam door een "
               "commissie van de Senaat. AI-verordening, artikel 50: een deepfake moet zeggen dat de inhoud gemaakt "
               "is; geldt vanaf 2 augustus 2026; een label informeert, maar is geen toestemming.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """Copyright for the work, personality rights for the person, new rules for clones, and the label of the AI Act.
    Ink only."""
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


# ======== the pictures of the learner's own functions ====================================================================

YOURS_TEXT = {
    "en": {
        "rule": {
            "title": "Your rule in three places",
            "intro": "For each thing, the rule that your `rule` gives in NL, NY and TN. A rule with a wash is "
                     "`\"copyright\"` or `\"personality\"`; a plain one is `\"none\"`.",
            "none": "Here come your rules, once `rule(place, thing)` gives back a text.",
            "right": "Right: a recording, a photo and a film get copyright in every place, a face gets personality "
                     "rights in every place, and a voice only in NY and TN. A style gets no rule anywhere.",
            "off": "The rules with a dashed line differ from what the course gives: is the thing a work, and if not, "
                   "is it in the list of the place?",
            "everything": "Your function gives personality rights to everything that is not a work, a voice in NL "
                          "and a style included. Does it look in the list of the place?",
            "never": "Your function gives no personality rights at all. Does it look up the list of the place with "
                     "`PERSONAL[place]`?",
            "opposite": "Your function gives personality rights where the place does not protect the thing, and the "
                        "other way around. Is there a `not` too many?",
            "dutch": "Your function uses the Dutch list in every place, so a voice in NY or TN gets no rule. Does it "
                     "use `place`?",
            "elsewhere": "Right for these places and things, but not for the other cases of the check. Does your "
                         "function use `place` and `thing`, and nothing fixed?",
        },
        "cover": {
            "title": "Your cover on the six clones",
            "intro": "For each clone, the place and what it uses, with the rule that your `cover` gives for each "
                     "thing. A rule with a wash is `\"copyright\"` or `\"personality\"`.",
            "none": "Here come your rules, once `cover(clone)` gives back a list of texts.",
            "right": "Right: the app, the song, the poster and the audiobook get a rule for everything they use. The "
                     "voice of the podcast and the voice of the clip, both in NL, get none.",
            "off": "The rules with a dashed line differ from what the course gives: does your function ask `rule` "
                   "about each thing, in the place of the clone?",
            "dutch": "Your function uses NL as the place of every clone, so the voices in NY and TN get no rule. "
                     "Where is the place of the clone?",
            "first": "Your function gives the rule of the first thing for every thing of the clone. Does it use the "
                     "`thing` of the loop?",
            "uses": "Your function gives `\"none\"` for every thing. Does it pass one `thing` to `rule`, and not the "
                    "whole list?",
            "things": "Your list holds the things themselves, not their rules. What does `rule` give for each thing?",
            "elsewhere": "Right for these clones, but not for the other cases of the check. Does your function use "
                         "`clone`, and nothing fixed?",
        },
        "gaps": {
            "title": "Your gaps on the six clones",
            "intro": "Each clone, with its place and what it uses. A name with a wash is in the list that your "
                     "`gaps` gives: a clone that uses something that no rule covers.",
            "none": "Here come the gaps, once `gaps(clones)` gives back a list of names.",
            "right": "Right: the podcast and the clip fall between the rules, since a voice in NL is not a work and "
                     "the portrait right does not cover it. The other four clones have a rule for everything they "
                     "use.",
            "off": "The names with a dashed line differ from what the course gives: does `cover` give `\"none\"` "
                   "for at least one thing of the clone?",
            "opposite": "Your function gives the clones without a gap, the opposite of the gaps. Where does the `not` "
                        "go?",
            "all": "Your function only gives a clone when nothing it uses is covered, so the clip, with its film and "
                   "its face, drops out. Is one `\"none\"` enough?",
            "voice": "Your function gives every clone with a voice, while NY and TN protect a voice. Can it ask "
                     "`cover` instead?",
            "twice": "A name comes into your list more than once, as the ×2 shows. Does each clone come once?",
            "order": "Your list holds the right names, in another order. Does your function keep the order of "
                     "`clones`?",
            "elsewhere": "Right for these clones, but not for the other cases of the check. Does your function ask "
                         "`cover` about each clone of `clones`, and nothing fixed?",
        },
        "yours": {"rule": "yours: rule(place, thing)",
                  "cover": "yours: cover(clone)",
                  "gaps": "yours: gaps(C.CLONES)"},
        "count": "{n} gaps",
        "alt": {"rule": "Your rule in three places: {rows}.",
                "cover": "Your cover on the six clones: {rows}.",
                "gaps": "Your gaps on the six clones: {rows}."},
    },
    "nl": {
        "rule": {
            "title": "Je rule in drie plaatsen",
            "intro": "Voor elk ding de regel die je `rule` geeft in NL, NY en TN. Een gekleurde regel is "
                     "`\"copyright\"` of `\"personality\"`; een regel zonder kleur is `\"none\"`.",
            "none": "Hier komen je regels, zodra `rule(place, thing)` een tekst teruggeeft.",
            "right": "Goed: een opname, een foto en een film krijgen overal auteursrecht, een gezicht krijgt overal "
                     "persoonlijkheidsrechten, en een stem alleen in NY en TN. Een stijl krijgt nergens een regel.",
            "off": "De regels met een stippellijn wijken af van wat de course geeft: is het ding een werk, en zo "
                   "niet, staat het in de lijst van de plaats?",
            "everything": "Je functie geeft persoonlijkheidsrechten aan alles wat geen werk is, ook aan een stem in "
                          "NL en aan een stijl. Kijkt je functie in de lijst van de plaats?",
            "never": "Je functie geeft nergens persoonlijkheidsrechten. Zoekt je functie de lijst van de plaats op "
                     "met `PERSONAL[place]`?",
            "opposite": "Je functie geeft persoonlijkheidsrechten waar de plaats het ding niet beschermt, en "
                        "omgekeerd. Staat er een `not` te veel?",
            "dutch": "Je functie gebruikt in elke plaats de Nederlandse lijst, waardoor een stem in NY of TN geen "
                     "regel krijgt. Gebruikt je functie `place`?",
            "elsewhere": "Goed voor deze plaatsen en dingen, maar niet voor de andere gevallen van de check. "
                         "Gebruikt je functie `place` en `thing`, en niets vasts?",
        },
        "cover": {
            "title": "Je cover op de zes klonen",
            "intro": "Voor elke kloon de plaats en wat de kloon gebruikt, met de regel die je `cover` voor elk ding "
                     "geeft. Een gekleurde regel is `\"copyright\"` of `\"personality\"`.",
            "none": "Hier komen je regels, zodra `cover(clone)` een lijst met teksten teruggeeft.",
            "right": "Goed: de app, het lied, de poster en het luisterboek krijgen elk een regel voor alles wat de "
                     "kloon gebruikt. De stem van de podcast en de stem van de clip, allebei in NL, krijgen geen regel.",
            "off": "De regels met een stippellijn wijken af van wat de course geeft: vraagt je functie `rule` naar "
                   "elk ding, in de plaats van de kloon?",
            "dutch": "Je functie neemt NL als plaats van elke kloon, waardoor de stemmen in NY en TN geen regel "
                     "krijgen. Waar staat de plaats van de kloon?",
            "first": "Je functie geeft voor elk ding van de kloon de regel van het eerste ding. Gebruikt je functie "
                     "het `thing` van de `for`?",
            "uses": "Je functie geeft `\"none\"` voor elk ding. Geeft je functie één `thing` aan `rule`, en niet de "
                    "hele lijst?",
            "things": "Je lijst bevat de dingen zelf, niet de regels van de dingen. Wat geeft `rule` voor elk ding?",
            "elsewhere": "Goed voor deze klonen, maar niet voor de andere gevallen van de check. Gebruikt je functie "
                         "`clone`, en niets vasts?",
        },
        "gaps": {
            "title": "Je gaps op de zes klonen",
            "intro": "Elke kloon, met de plaats en wat de kloon gebruikt. Een gekleurde naam staat in de lijst die je "
                     "`gaps` geeft: een kloon die iets gebruikt wat geen enkele regel dekt.",
            "none": "Hier komen de gaten, zodra `gaps(clones)` een lijst met namen teruggeeft.",
            "right": "Goed: de podcast en de clip vallen tussen de regels, want een stem in NL is geen werk en valt "
                     "niet onder het portretrecht. De andere vier klonen hebben een regel voor alles wat de "
                     "kloon gebruikt.",
            "off": "De namen met een stippellijn wijken af van wat de course geeft: geeft `cover` voor minstens één "
                   "ding van de kloon `\"none\"`?",
            "opposite": "Je functie geeft de klonen zonder gat, het omgekeerde van de gaten. Waar hoort de `not`?",
            "all": "Je functie geeft een kloon alleen als niets wat de kloon gebruikt gedekt is, waardoor de clip, "
                   "met een film en een gezicht, wegvalt. Is één `\"none\"` genoeg?",
            "voice": "Je functie geeft elke kloon met een stem, terwijl NY en TN een stem beschermen. Kan je functie "
                     "`cover` gebruiken?",
            "twice": "Een naam komt meer dan één keer in je lijst, zoals ×2 laat zien. Komt elke kloon één keer?",
            "order": "Je lijst heeft de goede namen, in een andere volgorde. Houdt je functie de volgorde van "
                     "`clones` aan?",
            "elsewhere": "Goed voor deze klonen, maar niet voor de andere gevallen van de check. Vraagt je functie "
                         "`cover` naar elke kloon van `clones`, en niets vasts?",
        },
        "yours": {"rule": "jouw antwoord: rule(place, thing)",
                  "cover": "jouw antwoord: cover(clone)",
                  "gaps": "jouw antwoord: gaps(C.CLONES)"},
        "count": "{n} gaten",
        "alt": {"rule": "Je rule in drie plaatsen: {rows}.",
                "cover": "Je cover op de zes klonen: {rows}.",
                "gaps": "Je gaps op de zes klonen: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_CW8 = 4.8   # the width of one character of the code font at 8 px
_COL = 88.0  # where the first column of chips starts
_CHIP = 74.0  # the width of a chip of a rule


def _texts(v) -> bool:
    return isinstance(v, list) and all(isinstance(x, str) for x in v)


def _elsewhere(seen, fn, course, compare) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(compare(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _short(text_: str, n: int = 14) -> str:
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


def _chip(x: float, y: float, w: float, text_: str, mine: bool, right_: bool) -> list:
    """A chip of a rule or a name: plain when neither the learner's answer nor the course's has it, in the color of the
    learner's answer when the answer is right, in the color of a mistake with a dashed box around it when it is not."""
    pred, loss, ink, ink2, ink3 = _COLORS
    if right_ and not mine:
        return [_rect(x, y, w, 14, "none", ink3, rx=2), _t(x + w / 2, y + 10, text_, 8, 500, ink2, "middle", _MONO)]
    out = [_rect(x, y, w, 14, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)", pred if right_ else loss,
                 rx=2)]
    if not right_:
        out.append(_rect(x - 2, y - 2, w + 4, 18, "none", ink, "2 1.5", rx=3))
    out.append(_t(x + w / 2, y + 10, text_, 8, 700, pred if right_ else loss, "middle", _MONO))
    return out


def _grid(fn) -> list:
    """For each thing, the rule in each place."""
    return [[fn(place, thing) for place in PERSONAL] for thing in THINGS]


def rule_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["rule"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        rows = _call(lambda: _grid(lambda p, t: fn(p, t)))
        got = rows if type(rows) is list and all(_texts(r) for r in rows) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _grid(rule)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["rule"], 10.5, 700, loss if off else pred, "end")]
    for j, place in enumerate(PERSONAL):
        parts.append(_t(_COL + j * (_CHIP + 4) + _CHIP / 2, 34, place, 9, 700, ink, "middle", _MONO))
    y = 42.0
    alt_rows = []
    for thing, mine, should in zip(THINGS, got, want):
        parts.append(_t(10, y + 10, thing, 8.5, 600, ink2, "start", _MONO))
        for j, (value, right_value) in enumerate(zip(mine, should)):
            parts += _chip(_COL + j * (_CHIP + 4), y, _CHIP, _short(value), value != "none", value == right_value)
        alt_rows.append(f"{thing}: " + ", ".join(f"{p} {v}" for p, v in zip(PERSONAL, mine)))
        y += 20
    if off:
        if got == _grid(lambda p, t: "copyright" if t in WORKS else "personality"):
            note = _note(w["everything"], _LOSS_UI)
        elif got == _grid(lambda p, t: "copyright" if t in WORKS else "none"):
            note = _note(w["never"], _LOSS_UI)
        elif got == _grid(lambda p, t: "copyright" if t in WORKS else ("none" if t in PERSONAL[p] else "personality")):
            note = _note(w["opposite"], _LOSS_UI)
        elif got == _grid(lambda p, t: rule("NL", t)):
            note = _note(w["dutch"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, rule, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["rule"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


def cover_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["cover"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        lists = _call(lambda: [fn(copy.deepcopy(clone)) for clone in CLONES])
        got = lists if type(lists) is list and all(_texts(v) for v in lists) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [cover(clone) for clone in CLONES]
    off = got != want
    parts = [_t(322, 11, words_["yours"]["cover"], 10.5, 700, loss if off else pred, "end")]
    y = 22.0
    alt_rows = []
    for clone, mine, should in zip(CLONES, got, want):
        parts += [_t(10, y + 10, clone["name"], 9, 700, ink if mine == should else loss, "start", _MONO),
                  _t(10, y + 23, clone["place"], 8.5, 500, ink2, "start", _MONO)]
        for j in range(min(3, max(len(mine), len(should)))):
            x = _COL + j * (_CHIP + 4)
            thing = clone["uses"][j] if j < len(clone["uses"]) else "?"
            parts.append(_t(x + _CHIP / 2, y + 8, thing, 8, 500, ink2, "middle", _MONO))
            if j < len(mine):
                value = mine[j]
                parts += _chip(x, y + 12, _CHIP, _short(value), value != "none",
                               j < len(should) and value == should[j])
        alt_rows.append(f'{clone["name"]} in {clone["place"]}: ' + check._as_value(mine))
        y += 34
    steps_ = [copy.deepcopy(clone) for clone in CLONES]
    if off:
        if got == [[rule("NL", t) for t in c["uses"]] for c in steps_]:
            note = _note(w["dutch"], _LOSS_UI)
        elif got == [[rule(c["place"], c["uses"][0]) for _ in c["uses"]] for c in steps_]:
            note = _note(w["first"], _LOSS_UI)
        elif got == [["none" for _ in c["uses"]] for c in steps_]:
            note = _note(w["uses"], _LOSS_UI)
        elif got == [list(c["uses"]) for c in steps_]:
            note = _note(w["things"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, cover, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["cover"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


def gaps_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["gaps"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: fn(copy.deepcopy(CLONES)))
        got = found_ if _texts(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = gaps(CLONES)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["gaps"], 10.5, 700, loss if off else pred, "end"),
             _t(10, 11, words_["count"].format(n=len(got)), 9, 700, loss if off else pred)]
    y = 22.0
    for clone in CLONES:
        k = got.count(clone["name"])
        label = clone["name"] if k <= 1 else f'{clone["name"]} ×{k}'
        cw = max(len(label) * _CW8 + 8, 60.0)
        parts += _chip(14, y, cw, label, k > 0, k == (1 if clone["name"] in want else 0))
        parts.append(_t(_COL + 2, y + 10, f'{clone["place"]}: ' + ", ".join(clone["uses"]), 8.5, 500, ink2, "start",
                        _MONO))
        y += 20
    if off:
        if got == [c["name"] for c in CLONES if "none" not in cover(c)]:
            note = _note(w["opposite"], _LOSS_UI)
        elif got == [c["name"] for c in CLONES if set(cover(c)) == {"none"}]:
            note = _note(w["all"], _LOSS_UI)
        elif got == [c["name"] for c in CLONES if "voice" in c["uses"]]:
            note = _note(w["voice"], _LOSS_UI)
        elif [x for i, x in enumerate(got) if x not in got[:i]] == want:
            note = _note(w["twice"], _LOSS_UI)
        elif sorted(got) == sorted(want):
            note = _note(w["order"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, gaps, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["gaps"].format(rows=check._as_value(got))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])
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
    """A value of the lesson's, written in the check's messages by its name, such as C.CLONES[4]; the learner's function
    gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_CLONE = [Named(clone, f"C.CLONES[{i}]") for i, clone in enumerate(CLONES)]
_CLONES = Named(CLONES, "C.CLONES")
_FIRST3 = Named(CLONES[:3], "C.CLONES[:3]")
_REVERSED = Named(CLONES[::-1], "C.CLONES[::-1]")
_SONG_NL = {"name": "song", "place": "NL", "uses": ["voice"]}                    # the song, published in NL
_CLIP_TN = {"name": "clip", "place": "TN", "uses": ["film", "face", "voice"]}    # the clip, published in TN
_STYLE_AD = {"name": "ad", "place": "TN", "uses": ["style"]}                      # an ad that copies only a style
_NOTHING = {"name": "test", "place": "NY", "uses": []}                             # a clone that uses nothing


# exercise 1: rule, the rule that covers one thing in one place
def _ru(fill: str) -> str:
    return (f'def rule(place, thing):\n    if thing in WORKS:\n        return "copyright"\n    if {fill}:\n'
            '        return "personality"\n    return "none"\n')


_RU_START = _ru("...")
_RU = _ru("thing in PERSONAL[place]")
_RU_IF = "    if thing in PERSONAL[place]:\n"
_RU_NL = _ru('thing in PERSONAL["NL"]')
_RU_ALL = _ru("place in PERSONAL")
_RU_KEYS = _ru("thing in PERSONAL")
_RU_NOT = _ru("thing not in PERSONAL[place]")


# exercise 2: cover, the rule for each thing that a clone uses
def _co(fill: str) -> str:
    return f'def cover(clone):\n    found = []\n    for thing in clone["uses"]:\n        found.append({fill})\n    return found\n'


_CO_START = _co("...")
_CO = _co('rule(clone["place"], thing)')
_CO_APPEND = '        found.append(rule(clone["place"], thing))\n'
_CO_NL = _co('rule("NL", thing)')
_CO_USES = _co('rule(clone["place"], clone["uses"])')
_CO_THINGS = _co("thing")
_CO_FIRST = _co('rule(clone["place"], clone["uses"][0])')


# exercise 3: gaps, the clones that use something that no rule covers
def _ga(fill: str) -> str:
    return f"def gaps(clones):\n    return {fill}\n"


_GA_START = _ga("...")
_GA = _ga('[clone["name"] for clone in clones if "none" in cover(clone)]')
_GA_RETURN = '    return [clone["name"] for clone in clones if "none" in cover(clone)]\n'
_GA_NL = _ga('[clone["name"] for clone in clones if clone["place"] == "NL" and "voice" in clone["uses"]]')
_GA_NOT = _ga('[clone["name"] for clone in clones if "none" not in cover(clone)]')
_GA_ALL = _ga('[clone["name"] for clone in clones if cover(clone) == ["none"]]')
_GA_VOICE = _ga('[clone["name"] for clone in clones if "voice" in clone["uses"]]')

# In the visible cases of rule and of cover, every place is NL, so that using the Dutch list everywhere gives the same; the
# hidden cases have NY and TN. In the visible cases of gaps, every gap is a voice in NL, so that a list of the clones in
# NL with a voice gives the same; a hidden case has an ad in TN that copies only a style.


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "rule": FunctionBox(
        name="rule",
        function="rule",
        start=_RU_START,
        solution=_RU,
        visible=[("NL", "film"), ("NL", "face"), ("NL", "voice")],
        hidden=[("TN", "voice"), ("NY", "face"), ("NY", "recording"), ("TN", "photo"), ("NY", "voice"),
                ("TN", "style"), ("NL", "style"), ("NL", "photo")],
        names={"WORKS": WORKS, "PERSONAL": PERSONAL},
        first=[_DOTS],
        picture=rule_picture,
        mistakes=[
            Mistake("everything", wrong=_RU_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives personality rights to "
                       "everything that is not a work. Does it ask whether the place protects this thing?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft persoonlijkheidsrechten aan "
                       "alles wat geen werk is. Vraagt je functie of de plaats dit ding beschermt?"),
            Mistake("never", wrong=_RU_KEYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function never gives personality "
                       "rights. `PERSONAL` is a dictionary, and `in` looks at its keys, the places. How do you look up "
                       "the list of `place`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft nooit "
                       "persoonlijkheidsrechten. `PERSONAL` is een dictionary, en `in` kijkt naar de keys, de plaatsen. "
                       "Hoe zoek je de lijst van `place` op?"),
            Mistake("opposite", wrong=_RU_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives personality rights "
                       "where the place does not protect the thing, and the other way around. Is there a `not` too "
                       "many?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft persoonlijkheidsrechten "
                       "waar de plaats het ding niet beschermt, en omgekeerd. Staat er een `not` te veel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the personality rights of `place` "
                            "protect `thing`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als de persoonlijkheidsrechten van "
                            "`place` het ding `thing` beschermen."},
            "arguments": _args_text("place, thing", {"en": "a place and a thing", "nl": "een plaats en een ding"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function look up what the "
                            "place protects, and ask whether the thing is in it?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Zoekt je functie op wat de plaats "
                            "beschermt, en vraagt je functie of het ding daarin staat?"},
            "almost": {"en": "Right for the cases the check shows first, which are all in NL. But `{call}` gives "
                             "`{got}`, and it should give `{want}`. Does your function look up the list of `place`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, allemaal in NL. Maar `{call}` "
                             "geeft `{got}`, en het moet `{want}` zijn. Zoekt je functie de lijst van `place` op?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which thing gets a rule in TN, but not in NL?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk ding krijgt een regel in TN, maar niet "
                              "in NL?"},
        },
    ),
    "cover": FunctionBox(
        name="cover",
        function="cover",
        start=_CO_START,
        solution=_CO,
        visible=[(_CLONE[4],), (_CLONE[2],)],
        hidden=[(_CLONE[0],), (_CLONE[1],), (_CLONE[3],), (_CLONE[5],), (_SONG_NL,), (_CLIP_TN,), (_NOTHING,)],
        names={"rule": rule},
        first=[_DOTS],
        picture=cover_picture,
        mistakes=[
            Mistake("uses", wrong=_CO_USES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function passes the whole list "
                       "`clone[\"uses\"]` to `rule`, which finds it in no list. Which one thing does the loop give "
                       "you each time?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de hele lijst "
                       "`clone[\"uses\"]` aan `rule`, en `rule` vindt de hele lijst nergens. Welk ene ding geeft de `for` "
                       "je elke keer?"),
            Mistake("things", wrong=_CO_THINGS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your list holds the things themselves, "
                       "not their rules. What does `rule` give for a thing?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijst bevat de dingen zelf, niet de "
                       "regels van de dingen. Wat geeft `rule` voor een ding?"),
            Mistake("first", wrong=_CO_FIRST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the rule of the first "
                       "thing for every thing of the clone. Does it use the `thing` of the loop?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft voor elk ding van de kloon "
                       "de regel van het eerste ding. Gebruikt je functie het `thing` van de `for`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the rule for `thing` in the place of `clone`, from `rule`.",
                      "nl": "Vervang de `...` door de regel voor `thing` in de plaats van `clone`, met `rule`."},
            "arguments": _args_text("clone", {"en": "one clone", "nl": "één kloon"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function add, for each "
                            "thing, what `rule` gives in the place of the clone?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Voegt je functie voor elk ding toe "
                            "wat `rule` geeft in de plaats van de kloon?"},
            "almost": {"en": "Right for the cases the check shows first, two clones in NL. But `{call}` gives `{got}`, "
                             "and it should give `{want}`. Does your function use the place of the clone?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, twee klonen in NL. Maar `{call}` "
                             "geeft `{got}`, en het moet `{want}` zijn. Gebruikt je functie de plaats van de kloon?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which two clones get `\"none\"` for a voice?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke twee klonen krijgen `\"none\"` voor "
                              "een stem?"},
        },
    ),
    "gaps": FunctionBox(
        name="gaps",
        function="gaps",
        start=_GA_START,
        solution=_GA,
        visible=[(_CLONES,), (_FIRST3,)],
        hidden=[([_SONG_NL],), ([_STYLE_AD],), ([],), (_REVERSED,), ([_CLIP_TN, _CLONE[3]],),
                ([_CLONE[5], _NOTHING],)],
        names={"rule": rule, "cover": cover},
        first=[_DOTS],
        picture=gaps_picture,
        mistakes=[
            Mistake("opposite", wrong=_GA_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the clones without a "
                       "gap, the opposite of the gaps. Where does the `not` go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de klonen zonder gat, het "
                       "omgekeerde van de gaten. Waar hoort de `not`?"),
            Mistake("all", wrong=_GA_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function only gives a clone when "
                       "nothing it uses is covered. Is one `\"none\"` in `cover(clone)` enough for a gap?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een kloon alleen als niets "
                       "wat de kloon gebruikt gedekt is. Is één `\"none\"` in `cover(clone)` genoeg voor een gat?"),
            Mistake("voice", wrong=_GA_VOICE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives every clone with a "
                       "voice, while NY and TN protect a voice. Can it ask `cover` instead?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft elke kloon met een stem, "
                       "terwijl NY en TN een stem beschermen. Kan je functie `cover` gebruiken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a list of the names of the clones of `clones` that have a gap.",
                      "nl": "Vervang de `...` door een lijst met de namen van de klonen van `clones` met een gat."},
            "arguments": _args_text("clones", {"en": "one list of clones", "nl": "één lijst met klonen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep the name of "
                            "each clone for which `cover` gives `\"none\"` at least once?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie de naam over van elke "
                            "kloon waarvoor `cover` minstens één keer `\"none\"` geeft?"},
            "almost": {"en": "Right for the cases the check shows first, where every gap is a voice in NL. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Does your function ask `cover` "
                             "about each clone?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elk gat een stem in NL "
                             "is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je functie `cover` "
                             "naar elke kloon?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which thing do both gaps use?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk ding gebruiken beide gaten?"},
        },
    ),
}

REQUIRED = ["rule", "cover", "gaps", "basis"]

CASES = [
    ("rule", _RU_START, "empty", None),
    ("rule", "", "empty", None),
    ("rule", _RU, "correct", None),
    ("rule", _ru("place in PERSONAL and thing in PERSONAL[place]"), "correct", None),
    ("rule", _ru("PERSONAL[place].count(thing) > 0"), "correct", None),
    ("rule", 'def rule(place, thing):\n    if thing in WORKS:\n        return "copyright"\n'
             '    for kept in PERSONAL[place]:\n        if kept == thing:\n            return "personality"\n'
             '    return "none"\n', "correct", None),
    ("rule", _RU_NL, "almost", None),
    ("rule", _ru('thing == "face"'), "almost", None),
    ("rule", _RU_ALL, "wrong", "everything"),
    ("rule", _ru("True"), "wrong", "everything"),
    ("rule", _RU_KEYS, "wrong", "never"),
    ("rule", _ru("thing in WORKS"), "wrong", "never"),
    ("rule", _RU_NOT, "wrong", "opposite"),
    ("rule", _ru('thing == "voice"'), "wrong", None),
    ("rule", _ru("thing in PERSONAL[Place]"), "error", None),
    ("rule", _ru("PERSONAL[thing]"), "error", None),
    ("rule", _ru("thing in PERSONAL[place"), "error", None),
    ("rule", _RU.replace("def rule(place, thing):", "def rule(place):"), "error", "arguments"),
    ("rule", 'def rule(place, thing):\n    if place == -1:\n        return "none"\n', "wrong", "unreached"),
    ("rule", _RU.replace("return ", "answer = "), "wrong", "no-return"),
    ("rule", 'def rule(place, thing):\n    if thing in WORKS:\n        print("copyright")\n'
             '    elif thing in PERSONAL[place]:\n        print("personality")\n    else:\n        print("none")\n',
     "wrong", "prints"),
    ("rule", _RU + "    more = ...\n", "wrong", "dots-left"),
    ("rule", "x = 1\n", "wrong", "no-function"),
    ("cover", _CO_START, "empty", None),
    ("cover", "", "empty", None),
    ("cover", _CO, "correct", None),
    ("cover", 'def cover(clone):\n    return [rule(clone["place"], thing) for thing in clone["uses"]]\n', "correct",
     None),
    ("cover", _CO.replace(_CO_APPEND, '        place = clone["place"]\n        found.append(rule(place, thing))\n'),
     "correct", None),
    ("cover", _CO_NL, "almost", None),
    ("cover", _CO_USES, "wrong", "uses"),
    ("cover", _CO_THINGS, "wrong", "things"),
    ("cover", _CO_FIRST, "wrong", "first"),
    ("cover", _co('rule("TN", thing)'), "wrong", None),
    ("cover", _co('rule(thing, clone["place"])'), "error", None),
    ("cover", _co('rule(clone["place"], thing'), "error", None),
    ("cover", _co('rule(clone["places"], thing)'), "error", None),
    ("cover", _CO.replace("def cover(clone):", "def cover(clone, place):"), "error", "arguments"),
    ("cover", _CO.replace("    return found\n", "    if clone == -1:\n        return found\n"), "wrong", "unreached"),
    ("cover", _CO.replace("    return found\n", "    answer = found\n"), "wrong", "no-return"),
    ("cover", _CO.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("cover", _CO + "    more = ...\n", "wrong", "dots-left"),
    ("cover", "x = 1\n", "wrong", "no-function"),
    ("gaps", _GA_START, "empty", None),
    ("gaps", "", "empty", None),
    ("gaps", _GA, "correct", None),
    ("gaps", _ga('[clone["name"] for clone in clones if cover(clone).count("none") > 0]'), "correct", None),
    ("gaps", _GA.replace(_GA_RETURN, '    found = []\n    for clone in clones:\n        if "none" in cover(clone):\n'
                                     '            found.append(clone["name"])\n    return found\n'), "correct", None),
    ("gaps", _GA_NL, "almost", None),
    ("gaps", _GA_NOT, "wrong", "opposite"),
    ("gaps", _GA_ALL, "wrong", "all"),
    ("gaps", _GA_VOICE, "wrong", "voice"),
    ("gaps", _ga('[clone for clone in clones if "none" in cover(clone)]'), "wrong", None),
    ("gaps", _ga('[clone["name"] for clone in clones if "none" in cover(clones)]'), "error", None),
    ("gaps", _ga('[clone["name"] for clone in clones if "none" in cover(clone)'), "error", None),
    ("gaps", _GA.replace("def gaps(clones):", "def gaps(clones, place):"), "error", "arguments"),
    ("gaps", _GA.replace(_GA_RETURN, "    if clones == -1:\n    " + _GA_RETURN), "wrong", "unreached"),
    ("gaps", _GA.replace("return [", "answer = ["), "wrong", "no-return"),
    ("gaps", _GA.replace(_GA_RETURN, '    print([clone["name"] for clone in clones if "none" in cover(clone)])\n'),
     "wrong", "prints"),
    ("gaps", _GA + "    more = ...\n", "wrong", "dots-left"),
    ("gaps", "x = 1\n", "wrong", "no-function"),
]
