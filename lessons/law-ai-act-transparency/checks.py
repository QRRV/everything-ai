"""Checks of the lesson law-ai-act-transparency: must_tell says whether Article 50(1) asks that people learn they are
dealing with an AI system; notices gives the duties of Article 50(1) to (3) that hold for a system; label says how a
deployer discloses a piece of content under Article 50(4).

Sources, read on 2 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, after the changes of the Digital Omnibus on AI (Regulation (EU) 2026/1744).
- Regulation (EU) 2024/1689, Article 50, read at the AI Act Service Desk of the European Commission, consolidated "as at
  27 July 2026"; the page marks paragraph 7 as amended by the Digital Omnibus, and no other paragraph. Paragraph 1:
  "Providers shall ensure that AI systems intended to interact directly with natural persons" are designed and
  developed so that those people are informed that they are interacting with an AI system, unless this is "obvious
  from the point of view of a natural person who is reasonably well-informed, observant and circumspect", taking into
  account the circumstances and the context of use; and not for systems authorised by law to detect, prevent,
  investigate or prosecute criminal offences, "unless those systems are available for the public to report a criminal
  offence". Paragraph 2: providers of AI systems, including general-purpose AI systems, that generate synthetic audio,
  image, video or text content ensure that "the outputs of the AI system are marked in a machine-readable format and
  detectable as artificially generated or manipulated", with technical solutions that are effective, interoperable,
  robust and reliable as far as technically feasible; this does not apply where the systems "perform an assistive
  function for standard editing" or "do not substantially alter the input data provided by the deployer or the
  semantics thereof", nor where the use is authorised by law for criminal offences. Paragraph 3: deployers of an
  emotion recognition system or a biometric categorisation system "shall inform the natural persons exposed thereto of
  the operation of the system", and process personal data under the data protection rules of the Union; not for such
  systems "permitted by law to detect, prevent or investigate criminal offences". Paragraph 4: deployers of an AI system
  that generates or manipulates image, audio or video content constituting a deep fake "shall disclose that the content
  has been artificially generated or manipulated"; where the content forms part of an "evidently artistic, creative,
  satirical, fictional or analogous work or programme", the duty is limited to disclosure of the existence of such
  content "in an appropriate manner that does not hamper the display or enjoyment of the work"; deployers of an AI
  system that generates or manipulates text "published with the purpose of informing the public on matters of public
  interest" disclose that the text was artificially generated or manipulated, unless the use is authorised by law for
  criminal offences, or the content "has undergone a process of human review or editorial control" and "a natural or
  legal person holds editorial responsibility for the publication of the content". Paragraph 5: the information is
  given "in a clear and distinguishable manner", "at the latest at the time of the first interaction or exposure", and
  conforms "to the applicable accessibility requirements". Paragraph 6: paragraphs 1 to 4 do not affect the
  requirements of Chapter III and other transparency duties in Union or national law. Paragraph 7 (amended): the
  Commission encourages and facilitates codes of practice on the detection, marking and labelling of artificially
  generated or manipulated content.
- Recital 134, same consolidation: content that resembles existing persons, objects, places, entities or events and
  would falsely appear to a person to be authentic; deployers "should also clearly and distinguishably disclose that
  the content has been artificially created or manipulated", and for an evidently creative, satirical, artistic or
  fictional work only disclose that such content exists, in a way that does not hamper the display or enjoyment of the
  work.
- Article 3, point (4), as read for the lesson law-ai-act-roles on 2 December 2026: a deployer is a person or body using
  an AI system under its authority, except where it is used in the course of a personal non-professional activity.
- The timeline of the AI Act Service Desk, read on 2 December 2026: "Transparency rules (Article 50) start to apply." on
  2 August 2026; on 2 December 2026, after the Digital Omnibus, the "Transitional deadline for certain providers of AI
  systems, including GPAI systems, generating synthetic content" that were already on the market before 2 August 2026,
  to comply with Article 50(2).
- The page of the AI Act Service Desk on the Commission's guidelines on Article 50, read on 2 December 2026: the
  Commission "has published the guidelines on AI transparency"; the document is dated 20 July 2026, C(2026) 5054.
The ten systems and the eleven pieces of content are made up by the course, and so are their keys, the course's
simplification of Article 50: "talks" is True for a system meant to interact directly with people, and "obvious" when
it is obvious to such a person that it is an AI system; "makes" is the kind of synthetic content the system makes, "text",
"image", "audio" or "video", and "" for none; "edits" is True for a system that only assists with standard editing or
does not substantially change its input; "senses" is True for an emotion recognition or biometric categorisation
system. For a piece of content: "kind" is "text", "image", "audio" or "video"; "real" is True when it resembles real
people, objects, places or events and would falsely appear authentic; "art" when it is part of an evidently artistic,
creative, satirical or fictional work; "public" for a text published to inform the public on matters of public interest;
"reviewed" for a text that a person reviewed, with someone holding editorial responsibility. The course leaves out the
exceptions for systems that the law allows against crime.
Everything that comes from the learner's code and goes into a picture is shown as fixed labels, or passed through
html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-ai-act-transparency"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def must_tell(system):
    return system["talks"] and not system["obvious"]


def notices(system):
    found = []
    if must_tell(system):
        found.append("tell")
    if system["makes"] != "" and not system["edits"]:
        found.append("mark")
    if system["senses"]:
        found.append("inform")
    return found


def label(item):
    media = ["image", "audio", "video"]
    if item["kind"] in media and item["real"]:
        if item["art"]:
            return "light"
        return "label"
    if item["kind"] == "text" and item["public"] and not item["reviewed"]:
        return "label"
    return "none"


# The duties of Article 50(1) to (3), in the order of the article: tell people they deal with AI (1), mark the output
# in a machine-readable way (2), inform people of an emotion recognition or biometric categorization system (3).
DUTIES = ["tell", "mark", "inform"]

# What a deployer does with a piece of content under Article 50(4): disclose it, disclose it in a light way that does
# not hamper an artistic work, or nothing.
LABELS = ["label", "light", "none"]

# The four kinds of content of Article 50(2), and the three of the first part of Article 50(4).
KINDS_OF_CONTENT = ["text", "image", "audio", "video"]

# Every system that talks or not, obviously AI or not: four kinds of system, for the picture of must_tell.
KINDS = [{"talks": talks, "obvious": obvious} for talks in (True, False) for obvious in (False, True)]


def _system(name, talks, obvious, makes, edits, senses):
    return {"name": name, "talks": talks, "obvious": obvious, "makes": makes, "edits": edits, "senses": senses}


# Ten systems, made up by the course.
SYSTEMS = [
    _system("help desk bot", True, False, "text", False, False),     # answers a shop's customers in a chat window
    _system("phone assistant", True, False, "audio", False, False),  # answers calls with a voice that sounds human
    _system("image generator", True, True, "image", False, False),   # makes pictures from a prompt, in an app for that
    _system("grammar checker", False, False, "text", True, False),   # suggests small fixes in a letter
    _system("photo sharpener", False, False, "image", True, False),  # sharpens photos without changing what they show
    _system("mood camera", False, False, "", False, True),           # guesses the mood of customers in a shop
    _system("game character", True, True, "text", False, False),     # a talking dragon in a fantasy game
    _system("route planner", False, False, "", False, False),        # plans the routes of delivery vans
    _system("video dubber", False, False, "video", False, False),    # dubs videos into other languages
    _system("voice mood meter", False, False, "", False, True),      # guesses the mood of callers from their voice
]


def _item(name, kind, real, art, public, reviewed):
    return {"name": name, "kind": kind, "real": real, "art": art, "public": public, "reviewed": reviewed}


# Eleven pieces of content that a firm or a public body publishes, made up by the course.
ITEMS = [
    _item("mayor video", "video", True, False, False, False),       # a real mayor says words never said
    _item("dragon poster", "image", False, False, False, False),    # a dragon over a castle, for a game
    _item("satire clip", "video", True, True, False, False),        # a minister in a satire show on TV
    _item("news summary", "text", False, False, True, False),       # council news, published without a check
    _item("checked article", "text", False, False, True, True),     # an editor checked it and answers for it
    _item("shop slogan", "text", False, False, False, False),       # a slogan on a shop's poster
    _item("voice ad", "audio", True, False, False, False),          # an ad in the cloned voice of a real singer
    _item("film scene", "video", True, True, False, False),         # a real city under water, in a disaster film
    _item("novel chapter", "text", True, False, False, False),      # a story set in a real town, in a novel
    _item("street photo", "image", True, False, False, False),      # a real street after a storm that never came
    _item("election guide", "text", False, False, True, False),     # how voting works, published without a check
]


def numbers() -> dict:
    """The numbers the lesson's text names."""
    found = [notices(s) for s in SYSTEMS]
    labels = [label(i) for i in ITEMS]
    return {
        "systems": len(SYSTEMS),
        "items": len(ITEMS),
        "kinds": len(KINDS),
        "tell": [s["name"] for s in SYSTEMS if must_tell(s)],
        "tells": sum(must_tell(k) for k in KINDS),
        "found": found,
        "per_duty": {d: sum(d in f for f in found) for d in DUTIES},
        "nothing": [s["name"] for s, f in zip(SYSTEMS, found) if not f],
        "labels": labels,
        "per_label": {x: labels.count(x) for x in LABELS},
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
        "title": "Who tells whom: Article 50",
        "caption": "four duties of the AI Act, for systems with and without a high risk",
        "columns": [("Provider", "builds it into the system"), ("Deployer", "tells the people around it")],
        "boxes": [("Talks with people", ["people learn that it is AI,", "unless that is obvious", "Article 50(1)"]),
                  ("Makes content", ["a mark that machines can read,", "not for small edits", "Article 50(2)"]),
                  ("Emotions or bodies", ["inform the people it reads", "Article 50(3)"]),
                  ("Publishes content", ["deepfake: disclose it", "art or satire: in a light way",
                                         "news text: unless checked", "Article 50(4)"])],
        "end": "At the latest at the first contact",
        "end_note": "clear, distinguishable and accessible · Article 50(5)",
        "alt": "Two columns. On the left, the provider, who builds the duties into the system: 1, a system that talks "
               "with people lets them learn that it is AI, unless that is obvious, by Article 50(1); 2, a system that "
               "makes content gives it a mark that machines can read, except for small edits, by Article 50(2). On "
               "the right, the deployer, who tells the people around it: 3, a system that reads emotions or bodies: "
               "inform the people it reads, by Article 50(3); 4, published content: disclose a deepfake, in a light "
               "way for art or satire, and a news text unless a person checked it, by Article 50(4). Both columns "
               "lead to one box: at the latest at the first contact, clear, distinguishable and accessible, by "
               "Article 50(5).",
    },
    "nl": {
        "title": "Wie meldt wat: artikel 50",
        "caption": "vier plichten uit de AI Act, voor systemen met en zonder hoog risico",
        "columns": [("Aanbieder", "bouwt het in het systeem"), ("Gebruiksverantwoordelijke", "meldt het aan de mensen")],
        "boxes": [("Praat met mensen", ["mensen horen dat het AI is,", "tenzij dat duidelijk is", "artikel 50, lid 1"]),
                  ("Maakt content", ["markering voor machines,", "niet bij kleine correcties", "artikel 50, lid 2"]),
                  ("Emotie of biometrie", ["informeer de bekeken mensen", "artikel 50, lid 3"]),
                  ("Publiceert content", ["deepfake: bekendmaken", "kunst, satire: licht melden",
                                          "nieuwstekst: tenzij nagekeken", "artikel 50, lid 4"])],
        "end": "Uiterlijk bij het eerste contact",
        "end_note": "duidelijk, herkenbaar en toegankelijk · artikel 50, lid 5",
        "alt": "Twee kolommen. Links de aanbieder, met de plichten in het systeem: 1, een systeem dat met mensen "
               "praat, laat mensen horen dat het AI is, tenzij dat duidelijk is, volgens artikel 50, lid 1; 2, een "
               "systeem dat content maakt, geeft de content een markering voor machines, behalve bij kleine "
               "correcties, volgens artikel 50, lid 2. Rechts de gebruiksverantwoordelijke, met de meldingen aan "
               "de mensen: 3, bij een systeem voor emoties of biometrie: informeer de bekeken mensen, volgens artikel 50, "
               "lid 3; 4, bij gepubliceerde content: maak een deepfake bekend, licht bij kunst of satire, en een "
               "nieuwstekst tenzij een mens de tekst nakeek, volgens artikel 50, lid 4. Beide kolommen leiden naar één "
               "vak: uiterlijk bij het eerste contact, duidelijk, herkenbaar en toegankelijk, volgens artikel 50, "
               "lid 5.",
    },
}

_CX, _CW, _CTOP, _CH, _CGAP = (8.0, 170.0), 152.0, 72.0, 68.0, 8.0   # the columns: lefts, width, first top, height, gap
_FTOP = _CTOP + 2 * _CH + _CGAP + 16                                 # the box at the foot


def _down(x: float, y1: float, y2: float, color: str) -> list:
    """An arrow from (x, y1) down to (x, y2)."""
    head = f"{x - 3:.1f},{y2 - 4.5:.1f} {x + 3:.1f},{y2 - 4.5:.1f} {x:.1f},{y2:.1f}"
    return [_line(x, y1, x, y2 - 4.5, color, 1.1), f'<polygon points="{head}" style="fill:{color}"/>']


def idea_picture(lang: str) -> str:
    """The four duties of Article 50 in two columns, provider and deployer, over the box of paragraph 5. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    for c, (head, sub) in enumerate(w["columns"]):
        x = _CX[c]
        parts += [_t(x, 50, head, 10, 700, ink), _t(x, 62, sub, 9, 500, ink2)]
        for r in range(2):
            k = 2 * c + r
            title, lines = w["boxes"][k]
            top = _CTOP + r * (_CH + _CGAP)
            parts += [_rect(x, top, _CW, _CH, "var(--ea-page)", ink3, rx=4),
                      _t(x + 8, top + 15, f"{k + 1}  {title}", 10, 700, ink)]
            parts += [_t(x + 8, top + 28 + 11 * j, line, 9, 500, ink2) for j, line in enumerate(lines)]
        parts += _down(x + _CW / 2, _CTOP + 2 * _CH + _CGAP, _FTOP, ink2)
    parts += [_rect(_CX[0], _FTOP, _CX[1] + _CW - _CX[0], 40, "var(--ea-inset)", ink, rx=4),
              _t(_CX[0] + 8, _FTOP + 16, w["end"], 10.5, 700, ink),
              _t(_CX[0] + 8, _FTOP + 31, w["end_note"], 9, 500, ink2)]
    return _svg(_FTOP + 48, w["alt"], parts)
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
        "must_tell": {
            "title": "Your must_tell() on four kinds of system",
            "intro": "For a system that talks with people or not, obviously AI or not, whether your `must_tell` asks "
                     "that people learn they deal with AI, and how many systems of `C.SYSTEMS` are of each kind.",
            "none": "Your `must_tell` does not give `True` or `False` for each kind of system yet, so there is "
                    "nothing to draw.",
            "right": "Right: one of the four kinds has to tell people, a system that talks with them and is not "
                     "obviously AI, such as the help desk bot and the phone assistant. What would make it obvious that "
                     "a voice on the phone is AI?",
            "talks_only": "Your `must_tell` asks it of every system that talks with people, even one that is obviously "
                          "AI, such as the talking dragon of the game character. What does Article 50(1) leave out?",
            "obvious_only": "Your `must_tell` asks it of every system that is not obviously AI, even one that talks "
                            "with nobody, such as the route planner. To which systems does Article 50(1) speak?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. Which two things must both hold?",
            "elsewhere": "Right for the four kinds, but not on the other cases of the check. What does the check say?",
        },
        "notices": {
            "title": "Your notices() on ten systems",
            "intro": "For each system of `C.SYSTEMS`, what it does, and which duties of Article 50(1) to (3) your "
                     "`notices` puts on its list.",
            "none": "Your `notices` does not give a list of duties for each system yet, so there is nothing to draw.",
            "right": "Right: nine duties for ten systems. Five systems make content and need a mark, two have to tell "
                     "people, two read moods, and three have no duty under Article 50. Which of the ten would a "
                     "visitor of a shop notice first?",
            "no_edits": "Your `notices` also asks a mark of the grammar checker and the photo sharpener, which only "
                        "help with small edits. What does Article 50(2) leave out?",
            "no_text": "Your `notices` asks no mark for text, such as the replies of the help desk bot. Which four kinds "
                       "of content does Article 50(2) name?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. When does a system need a mark?",
            "elsewhere": "Right for the ten systems, but not on the other cases of the check. What does the check say?",
        },
        "label": {
            "title": "Your label() on eleven pieces of content",
            "intro": "For each piece of content of `C.ITEMS`, what it is, and what your `label` says its deployer "
                     "does with it.",
            "none": "Your `label` does not give a label for each piece of content yet, so there is nothing to draw.",
            "right": "Right: five pieces get a label, the satire clip and the film scene a light one, and four none. "
                     "The dragon poster looks like nothing real, and the novel is text that does not inform the public. "
                     "Would the dragon poster still carry the provider's mark for machines?",
            "no_real": "Your `label` gives a label to every picture, sound and video, even one that looks like nothing "
                       "real, such as the dragon poster. Which pictures, sounds and videos are deepfakes?",
            "no_kind": "Your `label` treats text that looks real as a deepfake, such as the novel chapter. Which kinds "
                       "of content does the first part of Article 50(4) name?",
            "art_none": "Your `label` gives nothing to the satire clip and the film scene. Does Article 50(4) let an "
                        "artistic work skip the disclosure altogether?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. When is a picture, sound or video a deepfake?",
            "elsewhere": "Right for the eleven pieces, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"must_tell": "your must_tell()", "notices": "your notices()", "label": "your label()"},
        "talks": "talks with people",
        "silent": "talks with nobody",
        "not_obvious": "not obviously AI",
        "obvious": "obviously AI",
        "tell": "tell",
        "no": "no",
        "yes": "yes",
        "count_kind": "{n} systems",
        "count_one": "1 system",
        "count_tell": "{n} of 4 kinds tell people",
        "duties": {"tell": "tell", "mark": "mark", "inform": "inform"},
        "paragraphs": {"tell": "50(1)", "mark": "50(2)", "inform": "50(3)"},
        "makes": {"text": "makes text", "image": "makes images", "audio": "makes speech", "video": "makes video"},
        "talking": "talks",
        "obviously": "talks, obviously AI",
        "edits": "small edits",
        "senses": "reads moods",
        "plain": "neither talks nor makes content",
        "count_duties": "{n} duties for 10 systems",
        "kinds": {"text": "text", "image": "image", "audio": "sound", "video": "video"},
        "real": "looks real",
        "art": "art or satire",
        "public": "for the public",
        "reviewed": "checked",
        "labels": {"label": "label", "light": "light label", "none": "none"},
        "count_labels": "{a} label, {b} light, {c} none",
        "alt_must_tell": "your must_tell gives: {rows}",
        "alt_notices": "your notices gives: {rows}",
        "alt_label": "your label gives: {rows}",
    },
    "nl": {
        "must_tell": {
            "title": "Je must_tell() op vier soorten systemen",
            "intro": "Voor een systeem dat wel of niet met mensen praat, en wel of niet duidelijk AI is: of je "
                     "`must_tell` vraagt dat mensen horen dat het AI is, en hoeveel systemen van `C.SYSTEMS` bij elke "
                     "soort horen.",
            "none": "Je `must_tell` geeft nog niet voor elke soort systeem `True` of `False`, dus er is niets te "
                    "tekenen.",
            "right": "Goed: een van de vier soorten moet het melden, een systeem dat met mensen praat en niet "
                     "duidelijk AI is, zoals de helpdeskbot en de telefoonassistent. Wanneer is het duidelijk dat een "
                     "stem aan de telefoon AI is?",
            "talks_only": "Je `must_tell` vraagt het van elk systeem dat met mensen praat, ook als het systeem "
                          "duidelijk AI is, zoals de pratende draak van het spelpersonage. Wat laat artikel 50, lid "
                          "1, buiten?",
            "obvious_only": "Je `must_tell` vraagt het van elk systeem dat niet duidelijk AI is, ook als het systeem "
                            "met niemand praat, zoals de routeplanner. Over welke systemen gaat artikel 50, lid 1?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Welke twee dingen moeten allebei kloppen?",
            "elsewhere": "Goed voor de vier soorten, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "notices": {
            "title": "Je notices() op tien systemen",
            "intro": "Voor elk systeem van `C.SYSTEMS` wat het doet, en welke plichten uit artikel 50, lid 1 tot en "
                     "met 3, je `notices` op de lijst zet.",
            "none": "Je `notices` geeft nog niet voor elk systeem een lijst met plichten, dus er is niets te tekenen.",
            "right": "Goed: negen plichten voor tien systemen. Vijf systemen maken content en hebben een markering "
                     "nodig, twee moeten het mensen melden, twee lezen emoties, en drie hebben geen plicht uit "
                     "artikel 50. Welke van de tien merkt een bezoeker van een winkel het eerst?",
            "no_edits": "Je `notices` vraagt ook een markering van de spellingcontrole en de fotoverscherper, en "
                        "deze systemen helpen alleen bij kleine correcties. Wat laat artikel 50, lid 2, buiten?",
            "no_text": "Je `notices` vraagt geen markering voor tekst, zoals de antwoorden van de helpdeskbot. Welke "
                       "vier soorten content noemt artikel 50, lid 2?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Wanneer heeft een systeem een markering nodig?",
            "elsewhere": "Goed voor de tien systemen, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "label": {
            "title": "Je label() op elf stukken content",
            "intro": "Voor elk stuk content van `C.ITEMS` wat het is, en wat de gebruiksverantwoordelijke er volgens "
                     "je `label` mee doet.",
            "none": "Je `label` geeft nog niet voor elk stuk content een label, dus er is niets te tekenen.",
            "right": "Goed: vijf stukken krijgen een label, de satireclip en de filmscène een licht label, en vier "
                     "geen label. De drakenposter lijkt op niets echts, en de roman is tekst zonder het doel het "
                     "publiek te informeren. Draagt de drakenposter wel de markering voor machines van de aanbieder?",
            "no_real": "Je `label` geeft elk beeld, geluid en elke video een label, ook als het op niets echts lijkt, "
                       "zoals de drakenposter. Welke beelden, geluiden en video's zijn deepfakes?",
            "no_kind": "Je `label` behandelt tekst die echt lijkt als een deepfake, zoals het hoofdstuk uit de roman. "
                       "Welke soorten content noemt het eerste deel van artikel 50, lid 4?",
            "art_none": "Je `label` geeft de satireclip en de filmscène niets. Mag een kunstwerk volgens artikel 50, "
                        "lid 4, de melding helemaal overslaan?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Wanneer is een beeld, geluid of video een deepfake?",
            "elsewhere": "Goed voor de elf stukken, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "yours": {"must_tell": "je must_tell()", "notices": "je notices()", "label": "je label()"},
        "talks": "praat met mensen",
        "silent": "praat met niemand",
        "not_obvious": "niet duidelijk AI",
        "obvious": "duidelijk AI",
        "tell": "melden",
        "no": "nee",
        "yes": "ja",
        "count_kind": "{n} systemen",
        "count_one": "1 systeem",
        "count_tell": "{n} van de 4 soorten melden het",
        "duties": {"tell": "melden", "mark": "markeren", "inform": "informeren"},
        "paragraphs": {"tell": "lid 1", "mark": "lid 2", "inform": "lid 3"},
        "makes": {"text": "maakt tekst", "image": "maakt beelden", "audio": "maakt spraak", "video": "maakt video"},
        "talking": "praat",
        "obviously": "praat, duidelijk AI",
        "edits": "kleine correcties",
        "senses": "leest emoties",
        "plain": "praat niet en maakt geen content",
        "count_duties": "{n} plichten voor 10 systemen",
        "kinds": {"text": "tekst", "image": "beeld", "audio": "geluid", "video": "video"},
        "real": "lijkt echt",
        "art": "kunst of satire",
        "public": "voor het publiek",
        "reviewed": "nagekeken",
        "labels": {"label": "label", "light": "licht label", "none": "geen"},
        "count_labels": "{a} label, {b} licht, {c} geen",
        "alt_must_tell": "je must_tell geeft: {rows}",
        "alt_notices": "je notices geeft: {rows}",
        "alt_label": "je label geeft: {rows}",
    },
}

# the names of the systems and the pieces of content in the pictures, in each language
SYSTEM_NAMES = {
    "en": {s["name"]: s["name"] for s in SYSTEMS},
    "nl": dict(zip([s["name"] for s in SYSTEMS],
                   ["helpdeskbot", "telefoonassistent", "beeldgenerator", "spellingcontrole", "fotoverscherper",
                    "emotiecamera", "spelpersonage", "routeplanner", "videonasynchronisatie", "stemmingsmeter"])),
}
ITEM_NAMES = {
    "en": {i["name"]: i["name"] for i in ITEMS},
    "nl": dict(zip([i["name"] for i in ITEMS],
                   ["video van de burgemeester", "drakenposter", "satireclip", "nieuwssamenvatting",
                    "nagekeken artikel", "winkelslogan", "reclame met stem", "filmscène", "hoofdstuk uit een roman",
                    "straatfoto", "stemwijzer"])),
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


_MY0, _MROW, _MC, _MW = 50.0, 46.0, (196.0, 278.0), 70.0   # must_tell(): first row, row height, column centers, chip


def must_tell_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["must_tell"]
    fn = _fn(seen)
    args = [(copy.deepcopy(k),) for k in KINDS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(type(g) is bool for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [must_tell(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["must_tell"], 10.5, 700, loss if off else pred, "end"),
             _t(_MC[0], 36, words_["not_obvious"], 9, 600, ink2, "middle"),
             _t(_MC[1], 36, words_["obvious"], 9, 600, ink2, "middle")]
    for r, talks in enumerate((True, False)):
        y = _MY0 + _MROW * r
        parts += [_t(8, y + 13, words_["talks"] if talks else words_["silent"], 10, 600, ink),
                  _t(8, y + 25, f'"talks": {talks}', 9, 500, ink2, font=_MONO)]
        for c, obvious in enumerate((False, True)):
            k = 2 * r + c
            n = sum(s["talks"] == talks and s["obvious"] == obvious for s in SYSTEMS)
            parts += _row_mark(_MC[c] - _MW / 2, y + 2, _MW, 15, got[k] == want[k],
                               words_["tell"] if got[k] else words_["no"], 9.5)
            parts.append(_t(_MC[c], y + 32, words_["count_one"] if n == 1 else words_["count_kind"].format(n=n), 9,
                            500, ink2, "middle"))
    y = _MY0 + _MROW * 2 + 6
    parts.append(_t(320, y, words_["count_tell"].format(n=sum(got)), 10, 700, loss if off else pred, "end"))

    def talks_only(system):
        return system["talks"]

    def obvious_only(system):
        return not system["obvious"]

    note = (_note(w["talks_only"], _LOSS_UI) if off and _like(got, args, talks_only) else
            _note(w["obvious_only"], _LOSS_UI) if off and _like(got, args, obvious_only) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, must_tell) else _note(w["right"]))
    alt = words_["alt_must_tell"].format(rows=", ".join(
        f"{words_['talks'] if k['talks'] else words_['silent']}, "
        f"{words_['obvious'] if k['obvious'] else words_['not_obvious']}: {words_['tell'] if g else words_['no']}"
        for k, g in zip(KINDS, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


def _does(system, words_: dict) -> str:
    """The second line of a system in the picture of notices: what it does."""
    parts = []
    if system["talks"]:
        parts.append(words_["obviously"] if system["obvious"] else words_["talking"])
    if system["makes"]:
        parts.append(words_["makes"][system["makes"]] + (f", {words_['edits']}" if system["edits"] else ""))
    if system["senses"]:
        parts.append(words_["senses"])
    return " · ".join(parts) or words_["plain"]


_NY0, _NROW, _NC, _NW = 46.0, 26.0, (196.0, 250.0, 304.0), 46.0   # notices(): rows, the three column centers, chip


def notices_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["notices"]
    fn = _fn(seen)
    args = [(copy.deepcopy(s),) for s in SYSTEMS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(type(g) is list for g in got) \
            or any(len(g) > 3 * len(DUTIES) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [notices(*a) for a in args]
    off = not check.same_value(got, want)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["notices"], 10.5, 700, loss if off else pred, "end")]
    for d, cx in zip(DUTIES, _NC):
        parts += [_t(cx, 28, words_["duties"][d], 9.5, 700, ink2, "middle"),
                  _t(cx, 39, words_["paragraphs"][d], 9, 500, ink2, "middle")]
    for i, s in enumerate(SYSTEMS):
        y = _NY0 + _NROW * i
        parts += [_t(8, y + 10, SYSTEM_NAMES[lang][s["name"]], 10, 600, ink), _t(8, y + 21, _does(s, words_), 9, 500, ink2)]
        for d, cx in zip(DUTIES, _NC):
            mine, course = d in got[i], d in want[i]
            if mine or course:
                parts += _row_mark(cx - _NW / 2, y + 5, _NW, 14, mine == course,
                                   words_["yes"] if mine else words_["no"], 9)
            else:
                parts.append(_rect(cx - _NW / 2, y + 5, _NW, 14, "var(--ea-page)", ink3, rx=2))
    y = _NY0 + _NROW * len(SYSTEMS) + 10
    count = sum(sum(d in g for d in DUTIES) for g in got)
    parts.append(_t(320, y, words_["count_duties"].format(n=count), 10, 700, loss if off else pred, "end"))

    def no_edits(system):
        return [d for d, on in (("tell", must_tell(system)), ("mark", system["makes"] != ""),
                                ("inform", system["senses"])) if on]

    def no_text(system):
        return [d for d, on in (("tell", must_tell(system)),
                                ("mark", system["makes"] in ["image", "audio", "video"] and not system["edits"]),
                                ("inform", system["senses"])) if on]

    note = (_note(w["no_edits"], _LOSS_UI) if off and _like(got, args, no_edits) else
            _note(w["no_text"], _LOSS_UI) if off and _like(got, args, no_text) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, notices) else _note(w["right"]))
    alt = words_["alt_notices"].format(rows="; ".join(
        f"{SYSTEM_NAMES[lang][s['name']]}: " + (", ".join(words_["duties"][d] for d in DUTIES if d in g) or "-")
        for s, g in zip(SYSTEMS, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


def _what(item, words_: dict) -> str:
    """The second line of a piece of content in the picture of label: what it is."""
    parts = [words_["kinds"][item["kind"]]]
    parts += [words_[k] for k in ("real", "art", "public", "reviewed") if item[k]]
    return " · ".join(parts)


def _shown_label(value, words_: dict) -> str:
    """The learner's answer as a short label: the word of the lesson's language, or the start of what Python writes."""
    if isinstance(value, str) and value in words_["labels"]:
        return words_["labels"][value]
    return repr(value)[:12]


_LY0, _LROW, _LX, _LW = 24.0, 26.0, 236.0, 86.0   # label(): first row, row height, chip left and width


def label_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["label"]
    fn = _fn(seen)
    args = [(copy.deepcopy(i),) for i in ITEMS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(isinstance(g, str) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [label(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["label"], 10.5, 700, loss if off else pred, "end")]
    for i, item in enumerate(ITEMS):
        y = _LY0 + _LROW * i
        parts += [_t(8, y + 10, ITEM_NAMES[lang][item["name"]], 10, 600, ink), _t(8, y + 21, _what(item, words_), 9, 500, ink2)]
        parts += _row_mark(_LX, y + 5, _LW, 14, got[i] == want[i], _shown_label(got[i], words_), 9)
    y = _LY0 + _LROW * len(ITEMS) + 10
    parts.append(_t(320, y, words_["count_labels"].format(a=got.count("label"), b=got.count("light"),
                                                          c=got.count("none")), 10, 700, loss if off else pred, "end"))

    def no_real(item):
        if item["kind"] in ["image", "audio", "video"]:
            return "light" if item["art"] else "label"
        return label(item)

    def no_kind(item):
        if item["real"]:
            return "light" if item["art"] else "label"
        return label(item)

    def art_none(item):
        return "none" if item["art"] else label(item)

    note = (_note(w["no_real"], _LOSS_UI) if off and _like(got, args, no_real) else
            _note(w["no_kind"], _LOSS_UI) if off and _like(got, args, no_kind) else
            _note(w["art_none"], _LOSS_UI) if off and _like(got, args, art_none) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, label) else _note(w["right"]))
    alt = words_["alt_label"].format(rows=", ".join(
        f"{ITEM_NAMES[lang][i['name']]}: {_shown_label(g, words_)}" for i, g in zip(ITEMS, got)))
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
    """A dictionary of the lesson's, written in the check's messages by its name, such as C.SYSTEMS[0]."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


def _shown(i: int) -> Shown:
    return Shown(SYSTEMS[i], f"C.SYSTEMS[{i}]")


def _piece(i: int) -> Shown:
    return Shown(ITEMS[i], f"C.ITEMS[{i}]")


# exercise 1: must_tell, whether Article 50(1) asks that people learn they deal with an AI system
def _mt(fill: str) -> str:
    return f"def must_tell(system):\n    return {fill}\n"


_MT_START = _mt("...")
_MT = _mt('system["talks"] and not system["obvious"]')
_MT_TALKS = _mt('system["talks"]')
_MT_OBVIOUS = _mt('not system["obvious"]')
_MT_OR = _mt('system["talks"] or not system["obvious"]')
_MT_NO_NOT = _mt('system["talks"] and system["obvious"]')
_MT_BARE = _mt('system[talks] and not system["obvious"]')
_MT_KEY = _mt('system["talk"] and not system["obvious"]')


# exercise 2: notices, the duties of Article 50(1) to (3) for a system
def _nt(fill: str) -> str:
    return ('def notices(system):\n    found = []\n    if must_tell(system):\n        found.append("tell")\n'
            f'    if {fill}:\n        found.append("mark")\n    if system["senses"]:\n'
            '        found.append("inform")\n    return found\n')


_NT_START = _nt("...")
_NT = _nt('system["makes"] != "" and not system["edits"]')
_NT_EDITS = _nt('system["makes"] != ""')
_NT_MEDIA = _nt('system["makes"] in ["image", "audio", "video"] and not system["edits"]')
_NT_FLIPPED = _nt('system["makes"] == "" and not system["edits"]')
_NT_OR = _nt('system["makes"] != "" or not system["edits"]')
_NT_NO_NOT = _nt('system["makes"] != "" and system["edits"]')
_NT_BARE = _nt('system[makes] != "" and not system["edits"]')
_NT_KEY = _nt('system["make"] != "" and not system["edits"]')
_NT_C = _nt('C.must_tell(system) and system["makes"] != "" and not system["edits"]')


# exercise 3: label, how a deployer discloses a piece of content under Article 50(4)
def _lb(fill: str) -> str:
    return ('def label(item):\n    media = ["image", "audio", "video"]\n'
            f'    if {fill}:\n        if item["art"]:\n            return "light"\n        return "label"\n'
            '    if item["kind"] == "text" and item["public"] and not item["reviewed"]:\n        return "label"\n'
            '    return "none"\n')


_LB_START = _lb("...")
_LB = _lb('item["kind"] in media and item["real"]')
_LB_MEDIA = _lb('item["kind"] in media')
_LB_REAL = _lb('item["real"]')
_LB_ART = _lb('item["kind"] in media and item["real"] and not item["art"]')
_LB_FLIPPED = _lb('item["kind"] in media and not item["real"]')
_LB_BARE = _lb('item[kind] in media and item["real"]')
_LB_KEY = _lb('item["type"] in media and item["real"]')

# In the visible cases of must_tell, no system talks while it is obviously AI, so that a function that leaves out
# "obvious" gives the same; the hidden cases have the image generator and the game character. In the visible cases of
# notices, no system only edits, so that leaving out "edits" gives the same; the hidden cases have the grammar checker
# and the photo sharpener. In the visible cases of label, every picture, sound and video looks real and no text does,
# so that leaving out either half of the condition gives the same; the hidden cases have the dragon poster and the
# novel chapter.

_KEYS = ["name", "talks", "obvious", "makes", "edits", "senses", "kind", "real", "art", "public", "reviewed"]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _bare_key(e: BaseException) -> bool:
    """A NameError from a key without quotes: `system[talks]`, `item[kind]`."""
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
_SYSTEM_KEYS = {"en": "The keys of a system are `\"name\"`, `\"talks\"`, `\"obvious\"`, `\"makes\"`, `\"edits\"` and "
                      "`\"senses\"`.",
                "nl": "De keys van een systeem zijn `\"name\"`, `\"talks\"`, `\"obvious\"`, `\"makes\"`, `\"edits\"` "
                      "en `\"senses\"`."}

EXERCISES = {
    "must_tell": FunctionBox(
        name="must_tell",
        function="must_tell",
        start=_MT_START,
        solution=_MT,
        visible=[(_shown(1),), (_shown(7),), (_shown(0),)],
        hidden=[(_shown(i),) for i in range(len(SYSTEMS))] + [(dict(k),) for k in KINDS],
        first=[_DOTS],
        picture=must_tell_picture,
        mistakes=[
            _QUOTES,
            Mistake("key", error=_missing_key,
                    en="With `{call}`, your function stops with a `KeyError`: that key is not in the dictionary. "
                       + _SYSTEM_KEYS["en"] + " Which two do you need?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: deze key staat niet in de dictionary. "
                       + _SYSTEM_KEYS["nl"] + " Welke twee heb je nodig?"),
            Mistake("obvious-only", wrong=_MT_OBVIOUS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function asks it of every system "
                       "that is not obviously AI, even one that talks with nobody. To which systems does Article 50(1) "
                       "speak?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt het van elk systeem dat "
                       "niet duidelijk AI is, ook als het systeem met niemand praat. Over welke systemen gaat artikel "
                       "50, lid 1?"),
            Mistake("or", wrong=_MT_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, one of the two parts is enough "
                       "for your function. Which two things must both hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` is een van de twee delen genoeg "
                       "voor je functie. Welke twee dingen moeten allebei kloppen?"),
            Mistake("no-not", wrong=_MT_NO_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function only asks it of a system "
                       "that is obviously AI, and Article 50(1) leaves exactly those out. Which word turns `True` into "
                       "`False`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt het alleen van een "
                       "systeem dat duidelijk AI is, en artikel 50, lid 1, laat juist zulke systemen buiten. Welk woord "
                       "maakt van `True` een `False`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition of Article 50(1): the system talks with people, and "
                            "it is not obviously AI.",
                      "nl": "Vervang de `...` door de voorwaarde van artikel 50, lid 1: het systeem praat met mensen, "
                            "en het systeem is niet duidelijk AI."},
            "arguments": _args_text("system", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function ask both things: "
                            "does the system talk with people, and is it not obviously AI?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je functie beide dingen: praat "
                            "het systeem met mensen, en is het systeem niet duidelijk AI?"},
            "almost": {"en": "Right for the cases the check shows first, in which no system talks while it is obviously "
                             "AI. But `{call}` gives `{got}`, and it should give `{want}`. What does Article 50(1) say "
                             "about a system that is obviously AI?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen systeem praat terwijl "
                             "het duidelijk AI is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat zegt "
                             "artikel 50, lid 1, over een systeem dat duidelijk AI is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the ten systems have to tell "
                              "people?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de tien systemen moeten het "
                              "mensen melden?"},
        },
    ),
    "notices": FunctionBox(
        name="notices",
        function="notices",
        start=_NT_START,
        solution=_NT,
        names={"must_tell": must_tell},
        visible=[(_shown(0),), (_shown(5),), (_shown(2),)],
        hidden=[(_shown(i),) for i in range(len(SYSTEMS))]
        + [({"name": "kiosk robot", "talks": True, "obvious": False, "makes": "audio", "edits": False,
             "senses": True},),
           ({"name": "subtitle tool", "talks": False, "obvious": False, "makes": "text", "edits": True,
             "senses": False},),
           ({"name": "photo restorer", "talks": False, "obvious": False, "makes": "image", "edits": False,
             "senses": False},)],
        first=[_DOTS],
        picture=notices_picture,
        mistakes=[
            Mistake("c-prefix", error=_c_prefix,
                    en="In the box, the course's function is called just `must_tell`, without `C.` in front of it. "
                       "Which part of your code can go?",
                    nl="In het vak heet de functie van de course gewoon `must_tell`, zonder `C.` vooraan. Welk deel "
                       "van je code kan weg?"),
            _QUOTES,
            Mistake("key", error=_missing_key,
                    en="With `{call}`, your function stops with a `KeyError`: that key is not in the dictionary. "
                       + _SYSTEM_KEYS["en"] + " Which two say what the system makes?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: deze key staat niet in de dictionary. "
                       + _SYSTEM_KEYS["nl"] + " Welke twee zeggen wat het systeem maakt?"),
            Mistake("no-text", wrong=_NT_MEDIA,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function asks no mark for text. "
                       "Which four kinds of content does Article 50(2) name?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt geen markering voor "
                       "tekst. Welke vier soorten content noemt artikel 50, lid 2?"),
            Mistake("flipped", wrong=_NT_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function asks a mark of the systems "
                       "that make nothing. What does `==` ask, and what does `!=` ask?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt een markering van de "
                       "systemen die niets maken. Wat vraagt `==`, en wat vraagt `!=`?"),
            Mistake("or", wrong=_NT_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, your function asks a mark when "
                       "only one of the two parts holds, even of a system that makes nothing. Which two things must "
                       "both hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` vraagt je functie een markering "
                       "als een van de twee delen klopt, ook van een systeem dat niets maakt. Welke twee dingen moeten "
                       "allebei kloppen?"),
            Mistake("no-not", wrong=_NT_NO_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function only asks a mark of the "
                       "systems for small edits, and Article 50(2) leaves exactly those out. Which word turns `True` "
                       "into `False`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt alleen een markering van "
                       "de systemen voor kleine correcties, en artikel 50, lid 2, laat juist zulke systemen buiten. Welk "
                       "woord maakt van `True` een `False`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition of Article 50(2): the system makes content, and it "
                            "does more than small edits.",
                      "nl": "Vervang de `...` door de voorwaarde van artikel 50, lid 2: het systeem maakt content, en "
                            "het systeem doet meer dan kleine correcties."},
            "arguments": _args_text("system", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your condition ask both things: "
                            "is `system[\"makes\"]` not empty, and does the system do more than small edits?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je voorwaarde beide dingen: is "
                            "`system[\"makes\"]` niet leeg, en doet het systeem meer dan kleine correcties?"},
            "almost": {"en": "Right for the cases the check shows first, in which no system only helps with small "
                             "edits. But `{call}` gives `{got}`, and it should give `{want}`. What does Article 50(2) "
                             "leave out?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen systeem alleen helpt "
                             "bij kleine correcties. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat laat "
                             "artikel 50, lid 2, buiten?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which duty do most systems have?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke plicht hebben de meeste systemen?"},
        },
    ),
    "label": FunctionBox(
        name="label",
        function="label",
        start=_LB_START,
        solution=_LB,
        visible=[(_piece(0),), (_piece(2),), (_piece(3),)],
        hidden=[(_piece(i),) for i in range(len(ITEMS))]
        + [({"name": "cartoon", "kind": "image", "real": False, "art": True, "public": False, "reviewed": False},),
           ({"name": "fake interview", "kind": "audio", "real": True, "art": False, "public": True,
             "reviewed": True},),
           ({"name": "weather report", "kind": "text", "real": True, "art": False, "public": True,
             "reviewed": False},)],
        first=[_DOTS],
        picture=label_picture,
        mistakes=[
            _QUOTES,
            Mistake("key", error=_missing_key,
                    en="With `{call}`, your function stops with a `KeyError`: that key is not in the dictionary. The "
                       "keys of a piece of content are `\"name\"`, `\"kind\"`, `\"real\"`, `\"art\"`, `\"public\"` and "
                       "`\"reviewed\"`. Which two do you need?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: deze key staat niet in de dictionary. De "
                       "keys van een stuk content zijn `\"name\"`, `\"kind\"`, `\"real\"`, `\"art\"`, `\"public\"` en "
                       "`\"reviewed\"`. Welke twee heb je nodig?"),
            Mistake("art-none", wrong=_LB_ART,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives nothing to an "
                       "artistic or satirical work that looks real. Does Article 50(4) let such a work skip the "
                       "disclosure altogether?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft niets aan een kunstwerk of "
                       "satire die echt lijkt. Mag zo'n werk volgens artikel 50, lid 4, de melding helemaal "
                       "overslaan?"),
            Mistake("flipped", wrong=_LB_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives a label to the "
                       "pictures, sounds and videos that look like nothing real. Which of them are deepfakes?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een label aan de beelden, "
                       "geluiden en video's als deze op niets echts lijken. Welke daarvan zijn deepfakes?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a deepfake: the piece is a picture, sound or "
                            "video, and it looks real.",
                      "nl": "Vervang de `...` door de voorwaarde voor een deepfake: het stuk is een beeld, geluid of "
                            "video, en het stuk lijkt echt."},
            "arguments": _args_text("item", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your condition ask both things: "
                            "is the kind of the piece in `media`, and does it look real?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je voorwaarde beide dingen: "
                            "staat de soort van het stuk in `media`, en lijkt het stuk echt?"},
            "almost": {"en": "Right for the cases the check shows first, in which every picture, sound and video looks "
                             "real and no text does. But `{call}` gives `{got}`, and it should give `{want}`. Which "
                             "two things make a deepfake?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elk beeld, geluid en elke "
                             "video echt lijkt en geen tekst. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. "
                             "Welke twee dingen maken een deepfake?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which pieces get a light label, and why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke stukken krijgen een licht label, en "
                              "waarom?"},
        },
    ),
}

# The lesson is done when these are correct. "basis" is the choice question at the end.
REQUIRED = ["must_tell", "notices", "label", "basis"]

_NT_RETURN = "    return found\n"
_LB_RETURN = '    return "none"\n'

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("must_tell", _MT_START, "empty", None),
    ("must_tell", "", "empty", None),
    ("must_tell", _MT, "correct", None),
    ("must_tell", _mt('not system["obvious"] and system["talks"]'), "correct", None),
    ("must_tell", _mt('system["talks"] and system["obvious"] == False'), "correct", None),
    ("must_tell", "def must_tell(system):\n    if system[\"talks\"] and not system[\"obvious\"]:\n        return True\n"
                  "    return False\n", "correct", None),
    ("must_tell", _MT_TALKS, "almost", None),
    ("must_tell", _MT_OBVIOUS, "wrong", "obvious-only"),
    ("must_tell", _MT_OR, "wrong", "or"),
    ("must_tell", _MT_NO_NOT, "wrong", "no-not"),
    ("must_tell", _mt('system["obvious"]'), "wrong", None),
    ("must_tell", _MT_BARE, "error", "quotes"),
    ("must_tell", _mt('system["talks"] and not system[obvious]'), "error", "quotes"),
    ("must_tell", _MT_KEY, "error", "key"),
    ("must_tell", _mt('system["talks"] and'), "error", None),
    ("must_tell", _MT.replace("def must_tell(system):", "def must_tell():"), "error", "arguments"),
    ("must_tell", "def must_tell(system):\n    if system[\"talks\"] and not system[\"obvious\"]:\n        return True\n",
     "wrong", "unreached"),
    ("must_tell", _MT.replace("    return ", "    answer = "), "wrong", "no-return"),
    ("must_tell", 'def must_tell(system):\n    print(system["talks"] and not system["obvious"])\n', "wrong", "prints"),
    ("must_tell", _MT + "    more = ...\n", "wrong", "dots-left"),
    ("must_tell", "x = 1\n", "wrong", "no-function"),
    ("notices", _NT_START, "empty", None),
    ("notices", "", "empty", None),
    ("notices", _NT, "correct", None),
    ("notices", _nt('system["makes"] and not system["edits"]'), "correct", None),
    ("notices", _nt('system["makes"] in ["text", "image", "audio", "video"] and not system["edits"]'), "correct", None),
    ("notices", _nt('not system["edits"] and system["makes"] != ""'), "correct", None),
    ("notices", _NT_EDITS, "almost", None),
    ("notices", _NT_MEDIA, "wrong", "no-text"),
    ("notices", _NT_FLIPPED, "wrong", "flipped"),
    ("notices", _NT_OR, "wrong", "or"),
    ("notices", _NT_NO_NOT, "wrong", "no-not"),
    ("notices", _nt('system["makes"] == "text"'), "wrong", None),
    ("notices", _NT_C, "error", "c-prefix"),
    ("notices", _NT_BARE, "error", "quotes"),
    ("notices", _NT_KEY, "error", "key"),
    ("notices", _nt('system["makes"] != "" and'), "error", None),
    ("notices", _NT.replace("def notices(system):", "def notices():"), "error", "arguments"),
    ("notices", _NT.replace(_NT_RETURN, "    if system == -1:\n        return found\n"), "wrong", "unreached"),
    ("notices", _NT.replace(_NT_RETURN, ""), "wrong", "no-return"),
    ("notices", _NT.replace(_NT_RETURN, "    print(found)\n"), "wrong", "prints"),
    ("notices", _NT.replace(_NT_RETURN, "    more = ...\n" + _NT_RETURN), "wrong", "dots-left"),
    ("notices", "x = 1\n", "wrong", "no-function"),
    ("label", _LB_START, "empty", None),
    ("label", "", "empty", None),
    ("label", _LB, "correct", None),
    ("label", _lb('item["real"] and item["kind"] in media'), "correct", None),
    ("label", _lb('item["kind"] != "text" and item["real"]'), "correct", None),
    ("label", _LB_MEDIA, "almost", None),
    ("label", _LB_REAL, "almost", None),
    ("label", _lb('item["kind"] in media or item["real"]'), "almost", None),
    ("label", _LB_ART, "wrong", "art-none"),
    ("label", _LB_FLIPPED, "wrong", "flipped"),
    ("label", _lb('item["kind"] not in media and item["real"]'), "wrong", None),
    ("label", _LB_BARE, "error", "quotes"),
    ("label", _lb('item["kind"] in media and item[real]'), "error", "quotes"),
    ("label", _LB_KEY, "error", "key"),
    ("label", _lb('item["kind"] in media and'), "error", None),
    ("label", _LB.replace("def label(item):", "def label():"), "error", "arguments"),
    ("label", _LB.replace(_LB_RETURN, "    if item == -1:\n        return \"none\"\n"), "wrong", "unreached"),
    ("label", _LB.replace("return ", "answer = "), "wrong", "no-return"),
    ("label", _LB.replace(_LB_RETURN, "    print(\"none\")\n"), "wrong", "prints"),
    ("label", _LB.replace(_LB_RETURN, "    more = ...\n" + _LB_RETURN), "wrong", "dots-left"),
    ("label", "x = 1\n", "wrong", "no-function"),
]
