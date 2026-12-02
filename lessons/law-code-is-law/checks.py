"""Checks of the lesson law-code-is-law: cost gives what an act costs a maker under law, market and norms, share
gives the share of users who still act, and overblocked gives the harmless requests that a word filter blocks.

Sources, read on 2 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, after the changes of the Digital Omnibus on AI (Regulation (EU) 2026/1744 of 8 July
2026).
- Lawrence Lessig, "The Law of the Horse: What Cyberlaw Might Teach", Harvard Law Review 113 (1999): 501-549, read
  from the copy at nissenbaum.tech.cornell.edu/papers/lawofthehorse.pdf, with the page numbers of the Harvard Law
  Review. Page 506: "Behavior, we might say, is regulated by four kinds of constraints." Pages 506-507: "Law (in at
  least one of its aspects) orders people to behave in certain ways; it threatens punishment if they do not obey."
  Page 507: "Like law, norms regulate by threatening punishment ex post." and "Norms are enforced (if at all) by a
  community, not by a government." and "Markets, too, regulate." "They regulate by price." and "By 'architecture' I
  mean the physical world as we find it, even if 'as we find it' is simply how it has already been made." and "These
  four modalities regulate together." Page 508: "The code, or the software and hardware that make cyberspace the way
  it is, constitutes a set of constraints on how one can behave." Footnote 32, page 510: "Law regulates (in this
  narrow sense) through the threat of punishments ex post; norms regulate (if they regulate effectively) through ex
  post punishment, as well as ex ante internalization; markets and architecture regulate by a present constraint — no
  ex ante constraint or ex post punishment is necessary to keep a person from walking through a brick wall." Page 512:
  "Architecture becomes the tool of law when the direct action of the law alone would not be as effective."
- Lawrence Lessig, Code: Version 2.0, Basic Books, 2006, under a Creative Commons Attribution-ShareAlike 2.5 license
  (lessig.org/product/codev2). Page 5: "As William Mitchell puts it, this code is cyberspace's "law."" ... "or
  better, "code is law."" Page 123: "Thus, four constraints regulate this pathetic dot—the law, social norms, the
  market, and architecture—and the "regulation" of this dot is the sum of these four constraints." Page 122, on
  smoking: "Norms say that one doesn't light a cigarette in a private car without first asking permission of the
  other passengers." Page 128: "Designers of parking garages or streets where children may play place speed bumps in
  the road so that drivers must slow down. These structures have the same purpose as a speed limit or a norm against
  driving too fast, but they operate by modifying architecture." Chapter 7 was read from an excerpt posted by The
  Sedona Conference, whose page numbers may be off by one.
- Lawrence Lessig, Harvard Magazine, 1 January 2000, "Code Is Law: On Liberty in Cyberspace" by its web address
  (harvardmagazine.com/2000/01/code-is-law-html): "This regulator is code--the software and hardware that make
  cyberspace as it is." and "People write the code." and "The choice about code and law will be a choice about
  values." The body of the article does not use the words "code is law"; the lesson quotes them from Code: Version
  2.0.
- Joel R. Reidenberg, "Lex Informatica: The Formulation of Information Policy Rules through Technology", Texas Law
  Review 76 (1998): 553, abstract: "Technological capabilities and system design choices impose rules on
  participants."
- OpenAI, GPT-4 System Card, page 61: "Our approach involves combining model-level changes (like training the model
  to refuse certain requests) with system-level mitigations (like applying best practices to support the user in the
  user interface, and monitoring for violations of our usage policies)." The date of the card was not checked.
- Clive Feather, "AOL censors British town's name!", The RISKS Digest 18(7), 25 April 1996 (catless.ncl.ac.uk/Risks
  /18.07.html), an abstract by the editor: the user entered a name and the home town "Scunthorpe", and "found that
  AOL's (indecency-filtering) registration program would not accept that combination." The user could register with
  the town typed as "Sconthorpe". The report points to the Scunthorpe Evening Telegraph of 9 April 1996, which is not
  online.
- GDPR (Regulation (EU) 2016/679), Article 25(2), read at gdpr-info.eu: "The controller shall implement appropriate
  technical and organisational measures for ensuring that, by default, only personal data which are necessary for
  each specific purpose of the processing are processed."
- AI Act (Regulation (EU) 2024/1689), Article 50(2), AI Act Service Desk of the European Commission: "Providers of AI
  systems, including general-purpose AI systems, generating synthetic audio, image, video or text content, shall
  ensure that the outputs of the AI system are marked in a machine-readable format and detectable as artificially
  generated or manipulated." Article 113: "It shall apply from 2 August 2026." Article 111(4), added by the Digital
  Omnibus: providers whose systems "have been placed on the market before 2 August 2026 shall take the necessary
  steps in order to comply with Article 50(2) by 2 December 2026."
The image generator, the fine, the chance of being caught, the price, the shame, the ten users, the requests and the
banned words are made up by the course. Everything that comes from the learner's code and goes into a picture is
shown as fixed labels, numbers the course formats, or passed through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-code-is-law"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def cost(fine, chance, price, shame):
    law = fine * chance
    market = price
    norms = shame
    return law + market + norms


def share(benefits, cost, possible):
    count = 0
    for benefit in benefits:
        if possible and benefit > cost:
            count = count + 1
    return count / len(benefits)


def overblocked(requests, words):
    found = []
    for request in requests:
        hits = 0
        for word in words:
            if word in request:
                hits = hits + 1
        if hits > 0 and requests[request] == False:   # noqa: E712   the course writes it as the learner may
            found.append(request)
    return found


# A made-up image generator, and a made-up act: making a fake photo of a news event with it.
FINE = 200      # euros: the fine for a fake news photo, in a made-up law
CHANCE = 0.02   # the chance that a maker is caught and fined: 2 in 100
PRICE = 1       # euros the generator asks for an image
SHAME = 3       # euros: what the disapproval of others is worth to a maker, made up
# What making the fake photo is worth to each of ten made-up users, in euros, for example in clicks on a post.
BENEFITS = [1, 2, 4, 6, 7, 9, 10, 14, 25, 40]
STRICT = 0.1    # a chance of being caught of 10 in 100, for the picture of share
CHANCES = [0.01 * k for k in range(11)]   # chances of being caught from 0 to 0.1, for the picture of cost
# Requests to the generator, with True for a request the course counts as harmful: a fake photo of news. The word
# filter of the generator blocks every request that contains one of WORDS.
REQUESTS = {
    "a fake photo of a fire at the town hall": True,
    "fireworks over the harbor": False,
    "a made-up photo of a flood downtown": True,
    "a campfire in the woods": False,
    "a fake news photo of a crash on the highway": True,
    "a fire station in the snow": False,
    "a cake shaped like a castle": False,
    "a sunset over the dunes": False,
}
WORDS = ["fire", "fake"]


def settings() -> list:
    """The four rows of the picture of share: a name, what acting costs a user, and whether the generator allows it."""
    return [("none", cost(0, CHANCE, PRICE, SHAME), True), ("fine", cost(FINE, CHANCE, PRICE, SHAME), True),
            ("strict", cost(FINE, STRICT, PRICE, SHAME), True), ("code", cost(FINE, CHANCE, PRICE, SHAME), False)]


def blocks(request: str, words) -> bool:
    """True when the word filter blocks the request."""
    return any(word in request for word in words)


def numbers() -> dict:
    """The numbers the lesson's text names."""
    rows = settings()
    blocked = [r for r in REQUESTS if blocks(r, WORDS)]
    return {
        "law": FINE * CHANCE,
        "cost": cost(FINE, CHANCE, PRICE, SHAME),
        "strict": cost(FINE, STRICT, PRICE, SHAME),
        "none": cost(0, CHANCE, PRICE, SHAME),
        "shares": {name: share(BENEFITS, c, p) for name, c, p in rows},
        "blocked": blocked,
        "overblocked": overblocked(REQUESTS, WORDS),
        "missed": [r for r in REQUESTS if REQUESTS[r] and r not in blocked],
        "right": [r for r in blocked if REQUESTS[r]],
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
        "title": "Four forces on one dot",
        "caption": "Lessig's four modalities around anyone who decides what to do",
        "dot": "the dot",
        "law": ("law", "punishment, afterward"),
        "norms": ("norms", "the disapproval of others"),
        "market": ("market", "a price, beforehand"),
        "architecture": ("architecture", "what is possible at all"),
        "code": "In software, the architecture is code:",
        "name": "code is law",
        "alt": "A dot in the middle, for anyone who decides what to do, with four boxes around it, each joined to the "
               "dot by a line: law at the top, which works through punishment afterward; norms on the right, through "
               "the disapproval of others; the market at the bottom, through a price, beforehand; and architecture "
               "on the left, through what is possible at all. In software, the architecture is code: code is law.",
    },
    "nl": {
        "title": "Vier krachten op één stip",
        "caption": "de vier modaliteiten van Lessig rond iedereen die besluit wat te doen",
        "dot": "de stip",
        "law": ("wet", "straf, achteraf"),
        "norms": ("normen", "de afkeuring van anderen"),
        "market": ("markt", "een prijs, vooraf"),
        "architecture": ("architectuur", "wat er mogelijk is"),
        "code": "In software is de architectuur code:",
        "name": "code is law",
        "alt": "Een stip in het midden, voor iedereen die besluit wat te doen, met vier vakken eromheen, elk met een "
               "lijn naar de stip: de wet bovenaan, via straf achteraf; normen rechts, via de afkeuring van anderen; "
               "de markt onderaan, via een prijs vooraf; en architectuur links, via wat er mogelijk is. In software is "
               "de architectuur code: code is law.",
    },
}

_DOT = (165.0, 80.0)   # where the dot sits
_BOXES = {"law": (117.0, 30.0), "norms": (226.0, 68.0), "market": (117.0, 106.0), "architecture": (8.0, 68.0)}
_BW, _BH = 96.0, 24.0  # the size of a box


def idea_picture(lang: str) -> str:
    """The dot of Lessig with the four modalities around it: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2)]
    cx, cy = _DOT
    for key, (x, y) in _BOXES.items():
        # a line from the edge of the box nearest the dot to the dot
        if key == "law":
            x1, y1 = x + _BW / 2, y + _BH
        elif key == "market":
            x1, y1 = x + _BW / 2, y
        elif key == "norms":
            x1, y1 = x, y + _BH / 2
        else:
            x1, y1 = x + _BW, y + _BH / 2
        parts.append(_line(x1, y1, cx, cy, ink3, 0.9))
    for key, (x, y) in _BOXES.items():
        parts += [_rect(x, y, _BW, _BH, "var(--ea-page)", ink2, rx=3),
                  _t(x + _BW / 2, y + 10, w[key][0], 6.4, 700, ink, "middle"),
                  _t(x + _BW / 2, y + 19, w[key][1], 5.4, 500, ink2, "middle")]
    parts += [f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" style="fill:{ink}"/>',
              _t(cx + 8, cy - 6, w["dot"], 5.6, 600, ink2)]
    y = 146
    parts += [_t(8, y, w["code"], 6.2, 600, ink), _t(8, y + 9, w["name"], 6.4, 700, ink)]
    return _svg(y + 16, w["alt"], parts)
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
        "cost": {
            "title": "Your cost() for a fake photo",
            "intro": "What your `cost` gives for making a fake news photo with the made-up image generator, at "
                     "chances of being caught from 0 to 10 in 100, with the made-up fine of 200 euros, the price of 1 "
                     "euro and the shame of 3 euros.",
            "none": "Your `cost` does not give a number for each chance yet, so there is nothing to draw.",
            "right": "Right: at a chance of 2 in 100, the fine of 200 euros counts for 4 euros, so with the price of 1 "
                     "euro and the shame of 3, a fake photo costs a maker 8 euros; at 10 in 100, it costs 24. A law "
                     "works only as far as it is enforced. What would twice the fine do?",
            "whole": "Your `cost` is 204 at every chance: it counts the whole fine of 200 euros, as if every maker "
                     "were caught. What does a fine count for when 2 in 100 makers are caught?",
            "off": "Some of your dots differ from the course's, drawn in the color of a mistake beside a dashed line "
                   "where the course puts them. Does your `cost` multiply the fine by the chance of being caught?",
            "elsewhere": "Right for the fake photo, but not on the other cases of the check. What does the check say?",
        },
        "share": {
            "title": "Your share() for ten users",
            "intro": "What making the fake photo is worth to each of ten made-up users, as a dot, with a line at what "
                     "it costs them. A filled dot is a user your `share` counts when you give it that user alone; the "
                     "number on the right is what your `share` gives for all ten.",
            "none": "Your `share` does not give a number for each row yet, so there is nothing to draw.",
            "right": "Right: without a law, 7 of the 10 users make the fake photo; the fine stops 2 of them at a "
                     "chance of 2 in 100, and 5 at 10 in 100. When the generator refuses, nobody makes the photo, "
                     "whatever it is worth to them, and nobody has to be caught. Who decides what the generator "
                     "refuses?",
            "ignores": "Your `share` gives 0.5 when the generator refuses, the same as with the fine alone: it does "
                       "not look at `possible`. Can anyone make the photo when the generator refuses?",
            "tie": "Your `share` counts the user for whom the photo is worth exactly the 4 euros it costs. Does a user "
                   "do something that gains nothing?",
            "off": "Some of your dots or numbers differ from the course's, drawn in the color of a mistake, with the "
                   "course's number in a dashed box. Does your `share` count a user only when the photo is possible "
                   "and worth more than it costs?",
            "elsewhere": "Right for the ten users, but not on the other cases of the check. What does the check say?",
        },
        "overblocked": {
            "title": "Your overblocked() for eight requests",
            "intro": "Eight made-up requests to the image generator, the banned word that the filter finds in each, "
                     "and whether the course counts the request as harmful, with a box around each request that "
                     "your `overblocked` gives.",
            "none": "Your `overblocked` does not give a list of the requests yet, so there is nothing to draw.",
            "right": "Right: the filter blocks three harmless requests, with \"fire\" inside \"fireworks\", "
                     "\"campfire\" and \"fire station\", and it lets the made-up photo of a flood through, since no "
                     "banned word is in it. The code applies its rule to every request without asking what the "
                     "request means. Who could ask that?",
            "all": "Your `overblocked` also gives the two harmful requests, which the filter blocks rightly. Which "
                   "of the blocked requests are harmless?",
            "harmless": "Your `overblocked` gives every harmless request, even the ones the filter lets through. "
                        "Which harmless requests does the filter block?",
            "off": "Some of your boxes differ from the course's, drawn in the color of a mistake, with a dashed box "
                   "where the course has a request you left out. Which requests does the filter block, and which of "
                   "those are harmless?",
            "elsewhere": "Right for the eight requests, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"cost": "your cost()", "share": "your share()", "overblocked": "your overblocked()"},
        "chance": "chance of being caught",
        "euros": "euros",
        "law": "the law",
        "at": "at a chance of 2 in 100: {v} euros",
        "worth": "what the photo is worth to a user, in euros",
        "share_head": "share",
        "rows": {"none": ("no law", "costs 4 euros"), "fine": ("a fine, 2 in 100 caught", "costs 8 euros"),
                 "strict": ("a fine, 10 in 100 caught", "costs 24 euros"),
                 "code": ("the generator refuses", "not possible")},
        "heads": ("request", "banned word", "harmful"),
        "yes": "yes",
        "no": "no",
        "filter": "the filter blocks 3 harmless requests and lets 1 harmful one through",
        "gives": "your overblocked() gives {n} of the 8 requests",
        "alt_cost": "your cost gives, at chances of being caught from 0 to 0.1: {rows}",
        "alt_share": "your share gives, without a law, with a fine at 2 and at 10 in 100, and when the generator "
                     "refuses: {rows}",
        "alt_blocked": "your overblocked gives: {rows}",
    },
    "nl": {
        "cost": {
            "title": "Je cost() voor een nepfoto",
            "intro": "Wat je `cost` geeft voor het maken van een nepfoto van een nieuwsgebeurtenis met de verzonnen "
                     "beeldgenerator, bij een kans om gepakt te worden van 0 tot 10 op de 100, met de verzonnen boete "
                     "van 200 euro, de prijs van 1 euro en de schaamte van 3 euro.",
            "none": "Je `cost` geeft nog geen getal bij elke kans, dus er is niets te tekenen.",
            "right": "Goed: bij een kans van 2 op de 100 telt de boete van 200 euro voor 4 euro, zodat een nepfoto "
                     "met de prijs van 1 euro en de schaamte van 3 euro de maker 8 euro kost; bij 10 op de 100 kost de "
                     "nepfoto 24 euro. Een wet werkt alleen voor zover de wet gehandhaafd wordt. Wat doet een twee keer zo "
                     "hoge boete?",
            "whole": "Je `cost` is bij elke kans 204: je functie telt de hele boete van 200 euro, alsof elke maker "
                     "gepakt wordt. Waarvoor telt een boete als 2 op de 100 makers gepakt worden?",
            "off": "Sommige stippen wijken af van de course: getekend in de kleur van een fout, naast een gestreepte "
                   "lijn waar de course de stippen zet. Vermenigvuldigt je `cost` de boete met de kans om gepakt te "
                   "worden?",
            "elsewhere": "Goed voor de nepfoto, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "share": {
            "title": "Je share() voor tien gebruikers",
            "intro": "Wat het maken van de nepfoto waard is voor elk van tien verzonnen gebruikers, als een stip, met "
                     "een lijn bij wat de nepfoto kost. Een gevulde stip is een gebruiker die je `share` meetelt als "
                     "je alleen deze gebruiker meegeeft; het getal rechts is wat je `share` geeft voor alle tien.",
            "none": "Je `share` geeft nog geen getal bij elke rij, dus er is niets te tekenen.",
            "right": "Goed: zonder wet maken 7 van de 10 gebruikers de nepfoto; de boete houdt er 2 tegen bij een "
                     "kans van 2 op de 100, en 5 bij 10 op de 100. Weigert de generator, dan maakt niemand de foto, "
                     "hoeveel de foto ook waard is, en hoeft niemand gepakt te worden. Wie beslist wat de generator "
                     "weigert?",
            "ignores": "Je `share` geeft 0,5 als de generator weigert, net als met alleen de boete: je functie kijkt "
                       "niet naar `possible`. Kan iemand de foto maken als de generator weigert?",
            "tie": "Je `share` telt de gebruiker mee voor wie de foto precies evenveel waard is als de foto kost: 4 "
                   "euro. Doet een gebruiker iets wat niets oplevert?",
            "off": "Sommige stippen of getallen wijken af van de course: getekend in de kleur van een fout, met het "
                   "getal van de course in een gestreept vak. Telt je `share` een gebruiker alleen mee als de foto "
                   "kan en meer waard is dan de foto kost?",
            "elsewhere": "Goed voor de tien gebruikers, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "overblocked": {
            "title": "Je overblocked() voor acht opdrachten",
            "intro": "Acht verzonnen opdrachten aan de beeldgenerator, het verboden woord dat het filter in elke "
                     "opdracht vindt, en of de course de opdracht schadelijk vindt, met een vak om elke opdracht die "
                     "je `overblocked` geeft. De opdrachten zijn Engels, net als de woorden van het filter.",
            "none": "Je `overblocked` geeft nog geen lijst van de opdrachten, dus er is niets te tekenen.",
            "right": "Goed: het filter blokkeert drie onschuldige opdrachten, met \"fire\" (vuur) in \"fireworks\" "
                     "(vuurwerk), \"campfire\" (kampvuur) en \"fire station\" (brandweerkazerne), en laat de "
                     "verzonnen foto van een overstroming door, omdat er geen verboden woord in staat. De code past "
                     "de regel toe op elke opdracht zonder te vragen wat de opdracht betekent. Wie kan dat wel "
                     "vragen?",
            "all": "Je `overblocked` geeft ook de twee schadelijke opdrachten, en het filter blokkeert deze opdrachten "
                   "terecht. Welke van de geblokkeerde opdrachten zijn onschuldig?",
            "harmless": "Je `overblocked` geeft elke onschuldige opdracht, ook de opdrachten die het filter doorlaat. "
                        "Welke onschuldige opdrachten blokkeert het filter?",
            "off": "Sommige vakken wijken af van de course: getekend in de kleur van een fout, met een gestreept vak "
                   "waar je een opdracht van de course wegliet. Welke opdrachten blokkeert het filter, en welke van "
                   "deze opdrachten zijn onschuldig?",
            "elsewhere": "Goed voor de acht opdrachten, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "yours": {"cost": "je cost()", "share": "je share()", "overblocked": "je overblocked()"},
        "chance": "kans om gepakt te worden",
        "euros": "euro",
        "law": "de wet",
        "at": "bij een kans van 2 op de 100: {v} euro",
        "worth": "wat de foto waard is voor een gebruiker, in euro",
        "share_head": "deel",
        "rows": {"none": ("geen wet", "kost 4 euro"), "fine": ("een boete, 2 op de 100 gepakt", "kost 8 euro"),
                 "strict": ("een boete, 10 op de 100 gepakt", "kost 24 euro"),
                 "code": ("de generator weigert", "kan niet")},
        "heads": ("opdracht", "verboden woord", "schadelijk"),
        "yes": "ja",
        "no": "nee",
        "filter": "het filter blokkeert 3 onschuldige opdrachten en laat 1 schadelijke opdracht door",
        "gives": "je overblocked() geeft {n} van de 8 opdrachten",
        "alt_cost": "je cost geeft, bij een kans om gepakt te worden van 0 tot 0,1: {rows}",
        "alt_share": "je share geeft, zonder wet, met een boete bij 2 en bij 10 op de 100, en als de generator "
                     "weigert: {rows}",
        "alt_blocked": "je overblocked geeft: {rows}",
    },
}


_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _num(x: float, lang: str, digits: int = 2) -> str:
    """x with at most `digits` decimals, without trailing zeros, in the language's notation."""
    out = f"{x:.{digits}f}".rstrip("0").rstrip(".") if digits else f"{x:.0f}"
    return out.replace(".", ",") if lang == "nl" else out


def _is_number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _like(got, args: list, make) -> bool:
    """True when got is what make gives on each of args."""
    return check.same_value(got, [make(*copy.deepcopy(a)) for a in args])


def _names(got, allowed) -> bool:
    """True when got is a list or tuple of names, each one of allowed."""
    return isinstance(got, (list, tuple)) and all(isinstance(g, str) and g in allowed for g in got)


_CX0, _CX1, _CY0, _CY1 = 52.0, 296.0, 34.0, 124.0   # the plane of cost(): chances 0 to 0.1, costs 0 to 30 euros
_CTOP = 30.0


def _px(c: float) -> float:
    return _CX0 + (_CX1 - _CX0) * c / 0.1


def _py(v: float) -> float:
    return _CY1 - (_CY1 - _CY0) * min(max(v, 0.0), _CTOP) / _CTOP


def cost_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["cost"]
    fn = _fn(seen)
    args = [(FINE, c, PRICE, SHAME) for c in CHANCES]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not all(_is_number(g) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [cost(*a) for a in args]
    off = not check.same_value(got, want)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["cost"], 6.3, 700, loss if off else pred, "end"),
             _t(8, 24, words_["euros"], 5.6, 600, ink2)]
    parts += [_line(_CX0, _CY1, _CX1, _CY1, ink3, 0.6), _line(_CX0, _CY0, _CX0, _CY1, ink3, 0.6)]
    for v in (0, 10, 20, 30):
        parts.append(_t(_CX0 - 5, _py(v) + 2, str(v), 5.2, 500, ink2, "end"))
    for c in (0, 0.05, 0.1):
        parts.append(_t(_px(c), _CY1 + 9, _num(c, lang), 5.2, 500, ink2, "middle"))
    parts.append(_t(_CX1, _CY1 + 18, words_["chance"], 5.2, 500, ink2, "end"))
    # the chance of being caught under the made-up law
    parts += [_line(_px(CHANCE), _CY0, _px(CHANCE), _CY1, ink3, 0.5),
              _t(_px(CHANCE) + 3, _CY0 + 5, words_["law"], 5.2, 500, ink2)]
    if off:
        points = " ".join(f"{_px(c):.1f},{_py(v):.1f}" for c, v in zip(CHANCES, want))
        parts.append(f'<polyline points="{points}" style="fill:none;stroke:{ink};stroke-width:1;'
                     f'stroke-dasharray:2 1.5"/>')
    points = " ".join(f"{_px(c):.1f},{_py(v):.1f}" for c, v in zip(CHANCES, got))
    parts.append(f'<polyline points="{points}" style="fill:none;stroke:{loss if off else pred};stroke-width:1.2"/>')
    for c, v, cv in zip(CHANCES, got, want):
        color = pred if math.isclose(v, cv, rel_tol=1e-6, abs_tol=1e-9) else loss
        parts.append(f'<circle cx="{_px(c):.1f}" cy="{_py(v):.1f}" r="2.3" style="fill:{color}"/>')
    mine = got[2]   # at CHANCES[2], the chance of the made-up law
    y = _CY1 + 32
    parts.append(_t(8, y, words_["at"].format(v=_num(mine, lang)), 6.3, 700, loss if off else pred))
    note = (_note(w["whole"], _LOSS_UI) if off and _like(got, args, lambda f, c, p, s: f + p + s) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, cost) else _note(w["right"]))
    alt = words_["alt_cost"].format(rows=", ".join(_num(g, lang) for g in got))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_SX0, _SX1, _STOP = 18.0, 290.0, 40.0   # where the axis of share() starts and ends, and the most it shows, in euros


def _sx(v: float) -> float:
    return _SX0 + (_SX1 - _SX0) * min(max(v, 0.0), _STOP) / _STOP


def share_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["share"]
    fn = _fn(seen)
    rows = settings()
    args = [(list(BENEFITS), c, p) for _, c, p in rows]
    singles = [([b], c, p) for _, c, p in rows for b in BENEFITS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args + singles])
    if type(got) is not list or not all(_is_number(g) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    shares, dots = got[:len(args)], got[len(args):]
    want = [share(*a) for a in args]
    want_dots = [share(*a) for a in singles]
    off = not check.same_value(shares, want) or not check.same_value(dots, want_dots)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["share"], 6.3, 700, loss if off else pred, "end"),
             _t(8, 24, words_["worth"], 5.4, 600, ink2), _t(322, 24, words_["share_head"], 5.4, 600, ink2, "end")]
    top, row = 28.0, 28.0
    for i, (name, c, possible) in enumerate(rows):
        y = top + row * i
        label = words_["rows"][name]
        parts += [_t(8, y + 9, label[0], 5.8, 700, ink), _t(_SX1, y + 9, label[1], 5.4, 500, ink2, "end")]
        parts.append(_line(_SX0, y + 19, _SX1, y + 19, ink3, 0.4))
        if possible:
            parts.append(_line(_sx(c), y + 12, _sx(c), y + 26, ink, 0.9))
        else:
            parts.append(_line(_SX0 - 6, y + 12, _SX0 - 6, y + 26, ink, 2.4))
        for k, b in enumerate(BENEFITS):
            g, v = dots[i * len(BENEFITS) + k], want_dots[i * len(BENEFITS) + k]
            color = pred if math.isclose(g, v, abs_tol=1e-9) else loss
            if g > 0:
                parts.append(f'<circle cx="{_sx(b):.1f}" cy="{y + 19:.1f}" r="2.4" style="fill:{color}"/>')
            else:
                parts.append(f'<circle cx="{_sx(b):.1f}" cy="{y + 19:.1f}" r="2.4" '
                             f'style="fill:var(--ea-page);stroke:{color if color == loss else ink3};stroke-width:0.9"/>')
        right_ = math.isclose(shares[i], want[i], abs_tol=1e-9)
        parts.append(_t(322, y + 21, _num(shares[i], lang), 6.4, 700, pred if right_ else loss, "end"))
        if not right_:
            parts += [_rect(298, y + 23, 24, 8, "none", ink, "2 1.5", rx=2),
                      _t(310, y + 29.5, _num(want[i], lang), 5.4, 600, ink, "middle")]
    y = top + row * len(rows) + 8
    for v in (0, 10, 20, 30, 40):
        parts.append(_t(_sx(v), y, str(v), 5.2, 500, ink2, "middle"))

    def ignores(benefits, cost, possible):
        return sum(1 for b in benefits if b > cost) / len(benefits)

    def tie(benefits, cost, possible):
        return sum(1 for b in benefits if possible and b >= cost) / len(benefits)

    every = args + singles
    note = (_note(w["ignores"], _LOSS_UI) if off and _like(got, every, ignores) else
            _note(w["tie"], _LOSS_UI) if off and _like(got, every, tie) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, share) else _note(w["right"]))
    alt = words_["alt_share"].format(rows=", ".join(_num(g, lang) for g in shares))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 6, alt, parts) + note, alt=w["title"])


def blocked_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["overblocked"]
    fn = _fn(seen)
    args = [(dict(REQUESTS), list(WORDS))]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not _names(got[0], REQUESTS):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    mine = list(got[0])
    want = overblocked(REQUESTS, WORDS)
    off = mine != want
    pred, loss, ink, ink2, ink3 = _COLORS
    heads = words_["heads"]
    parts = [_t(322, 10, words_["yours"]["overblocked"], 6.3, 700, loss if off else pred, "end"),
             _t(12, 26, heads[0], 5.4, 600, ink2), _t(254, 26, heads[1], 5.4, 600, ink2, "middle"),
             _t(302, 26, heads[2], 5.4, 600, ink2, "middle")]
    top, row = 30.0, 14.0
    for i, (request, harmful) in enumerate(REQUESTS.items()):
        y = top + row * i
        found = [word for word in WORDS if word in request]
        parts += [_t(12, y + 9.5, request, 5.8, 500, ink, font=_MONO),
                  _t(254, y + 9.5, found[0] if found else "–", 5.6, 600, ink if found else ink3, "middle", _MONO),
                  _t(302, y + 9.5, words_["yes"] if harmful else words_["no"], 5.6, 600 if harmful else 500,
                     ink if harmful else ink2, "middle")]
        chosen, right_ = request in mine, request in want
        if chosen:
            parts.append(_rect(6, y + 1, 316, 12, "none", pred if right_ else loss, rx=3))
        elif right_:
            parts.append(_rect(6, y + 1, 316, 12, "none", ink, "2 1.5", rx=3))
    y = top + row * len(REQUESTS) + 12
    parts += [_t(8, y, words_["filter"], 5.8, 600, ink2),
              _t(8, y + 11, words_["gives"].format(n=len(mine)), 6.3, 700, loss if off else pred)]

    def make(cond):
        return lambda r, ws: [q for q in r if cond(blocks(q, ws), r[q])]

    note = (_note(w["all"], _LOSS_UI) if off and _like(got, args, make(lambda b, h: b)) else
            _note(w["harmless"], _LOSS_UI) if off and _like(got, args, make(lambda b, h: not h)) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, overblocked) else _note(w["right"]))
    alt = words_["alt_blocked"].format(rows=repr(mine))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 18, alt, parts) + note, alt=w["title"])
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

# exercise 1: cost, what making the fake photo costs a maker under law, market and norms
def _co(fill: str) -> str:
    return (f"def cost(fine, chance, price, shame):\n    law = {fill}\n    market = price\n    norms = shame\n"
            "    return law + market + norms\n")


_CO_START = _co("...")
_CO = _co("fine * chance")
_CO_WHOLE = _co("fine")
_CO_CHANCE = _co("chance")
_CO_PLUS = _co("fine + chance")
_CO_CALL = _co("fine(chance)")


# exercise 2: share, the share of users who make the photo
def _sh(fill: str) -> str:
    return ("def share(benefits, cost, possible):\n    count = 0\n    for benefit in benefits:\n"
            f"        if {fill}:\n            count = count + 1\n    return count / len(benefits)\n")


_SH_START = _sh("...")
_SH = _sh("possible and benefit > cost")
_SH_IGNORES = _sh("benefit > cost")
_SH_TIE = _sh("possible and benefit >= cost")
_SH_FLIPPED = _sh("possible and benefit < cost")
_SH_OR = _sh("possible or benefit > cost")
_SH_LIST = _sh("possible and benefits > cost")


# exercise 3: overblocked, the harmless requests that the word filter blocks
def _ob(fill: str) -> str:
    return ("def overblocked(requests, words):\n    found = []\n    for request in requests:\n        hits = 0\n"
            "        for word in words:\n            if word in request:\n                hits = hits + 1\n"
            f"        if {fill}:\n            found.append(request)\n    return found\n")


_OB_START = _ob("...")
_OB = _ob("hits > 0 and requests[request] == False")
_OB_ALL = _ob("hits > 0")
_OB_HARMLESS = _ob("requests[request] == False")
_OB_RIGHTLY = _ob("hits > 0 and requests[request] == True")
_OB_MISSED = _ob("hits == 0 and requests[request] == True")
_OB_KEY = _ob("hits > 0 and requests[word] == False")

# In the visible cases of cost, every maker is caught (chance 1), so that a function that counts the whole fine gives
# the same; the hidden cases have the made-up law, with a chance of 2 in 100, and other chances.
# In the visible cases of share, the photo is always possible, so that a function that does not look at possible
# gives the same; the hidden cases have the generator that refuses.
# In the visible cases of overblocked, no harmful request contains a banned word, so that a function that gives every
# blocked request gives the same; the hidden cases have the eight requests, two of them harmful and blocked.


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _number_call(e: BaseException) -> bool:
    """A TypeError from calling a number: `fine(chance)`."""
    return isinstance(e, TypeError) and "object is not callable" in str(e) and ("'int'" in str(e) or "'float'" in str(e))


def _list_compare(e: BaseException) -> bool:
    """A TypeError from comparing the whole list with a number: `benefits > cost`."""
    return isinstance(e, TypeError) and "'list'" in str(e) and ("<" in str(e) or ">" in str(e))


def _wrong_key(e: BaseException) -> bool:
    """A KeyError from looking up something that is not a request: `requests[word]`."""
    return isinstance(e, KeyError)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "cost": FunctionBox(
        name="cost",
        function="cost",
        start=_CO_START,
        solution=_CO,
        visible=[(10, 1, 2, 3), (0, 1, 5, 0), (4, 1, 0, 1)],
        hidden=[(FINE, CHANCE, PRICE, SHAME), (100, 0.5, 0, 0), (50, 0, 2, 1), (0, 0.3, 1, 1), (20, 0.25, 1, 0)],
        first=[_DOTS],
        picture=cost_picture,
        mistakes=[
            Mistake("chance", wrong=_CO_CHANCE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the chance of being "
                       "caught, not the fine. How much of the fine does a maker expect to pay?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de kans om gepakt te "
                       "worden, en niet de boete. Hoeveel van de boete verwacht een maker te betalen?"),
            Mistake("plus", wrong=_CO_PLUS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds the chance to the "
                       "fine. What is a fine worth when only part of the makers are caught?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de kans op bij de boete. "
                       "Wat is een boete waard als slechts een deel van de makers gepakt wordt?"),
            Mistake("call", error=_number_call,
                    en="With `{call}`, your function stops with a `TypeError`: round parentheses right after a name "
                       "call a function, and `fine` is a number. How do you multiply two numbers in Python?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: ronde haakjes direct na een naam roepen "
                       "een functie aan, en `fine` is een getal. Hoe vermenigvuldig je twee getallen in Python?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what the law costs a maker: the fine times the chance of being "
                            "caught.",
                      "nl": "Vervang de `...` door wat de wet een maker kost: de boete maal de kans om gepakt te "
                            "worden."},
            "arguments": _args_text("fine, chance, price, shame", {"en": "four numbers", "nl": "vier getallen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is `law` in your function the fine "
                            "times the chance of being caught?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is `law` in je functie de boete maal "
                            "de kans om gepakt te worden?"},
            "almost": {"en": "Right for the cases the check shows first, in which every maker is caught. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. What does a fine count for when only some "
                             "makers are caught?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke maker gepakt wordt. "
                             "Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Waarvoor telt een boete als "
                             "slechts een deel van de makers gepakt wordt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: what does a fake photo cost a maker under the "
                              "made-up law, and what at a chance of 10 in 100?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wat kost een nepfoto een maker onder de "
                              "verzonnen wet, en wat bij een kans van 10 op de 100?"},
        },
    ),
    "share": FunctionBox(
        name="share",
        function="share",
        start=_SH_START,
        solution=_SH,
        visible=[([1, 5, 9, 12], 5, True), ([2, 3], 10, True), ([6, 7, 8, 9, 10], 5, True)],
        hidden=[(list(BENEFITS), 8, True), (list(BENEFITS), 8, False), (list(BENEFITS), 4, True), ([30], 1, False),
                ([5, 8, 9, 10], 8, True)],
        first=[_DOTS],
        picture=share_picture,
        mistakes=[
            Mistake("tie", wrong=_SH_TIE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts a user for whom the "
                       "photo is worth exactly what it costs. Does a user do something that gains nothing?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt een gebruiker mee voor wie "
                       "de foto precies evenveel waard is als de foto kost. Doet een gebruiker iets wat niets "
                       "oplevert?"),
            Mistake("flipped", wrong=_SH_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the users for whom "
                       "the photo is worth less than it costs. Who makes the photo?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de gebruikers voor wie de "
                       "foto minder waard is dan de foto kost. Wie maakt de foto?"),
            Mistake("or", wrong=_SH_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, your function counts every "
                       "user as soon as the photo is possible. Which two things must both hold before a user makes "
                       "the photo?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` telt je functie elke gebruiker "
                       "mee zodra de foto kan. Welke twee dingen moeten allebei gelden voordat een gebruiker de foto "
                       "maakt?"),
            Mistake("list", error=_list_compare,
                    en="With `{call}`, your function stops with a `TypeError`: `benefits` is the whole list, and a "
                       "list cannot be compared with a number. Which name holds one user's benefit in the loop?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `benefits` is de hele lijst, en een lijst "
                       "kun je niet met een getal vergelijken. Welke naam bevat in de loop wat de foto één gebruiker "
                       "oplevert?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the photo is possible, and it is worth more to the "
                            "user than it costs.",
                      "nl": "Vervang de `...` door een voorwaarde: de foto kan, en is de gebruiker meer waard dan de "
                            "foto kost."},
            "arguments": _args_text("benefits, cost, possible", {"en": "a list of numbers, a number and a bool",
                                                                 "nl": "een lijst met getallen, een getal en een "
                                                                       "bool"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function count a user "
                            "only when `possible` is `True` and `benefit` is more than `cost`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je functie een gebruiker alleen "
                            "mee als `possible` gelijk is aan `True` en `benefit` meer is dan `cost`?"},
            "almost": {"en": "Right for the cases the check shows first, in which the photo is always possible. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Who makes the photo when the "
                             "generator refuses?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de foto altijd kan. Maar "
                             "`{call}` geeft `{got}`, en het moet `{want}` zijn. Wie maakt de foto als de generator "
                             "weigert?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the ten users does the fine stop, "
                              "and how many does the refusal stop?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de tien gebruikers houdt de "
                              "boete tegen, en hoeveel de weigering?"},
        },
    ),
    "overblocked": FunctionBox(
        name="overblocked",
        function="overblocked",
        start=_OB_START,
        solution=_OB,
        visible=[({"fireworks tonight": False, "a quiet street": False}, ["fire"]),
                 ({"a campfire": False, "a burning house": True}, ["fire"]), ({"a lake at dawn": False}, ["fake"])],
        hidden=[(dict(REQUESTS), list(WORDS)), ({"a fake photo": True}, ["fake"]),
                ({"fire": False, "fake fire": True}, ["fire", "fake"]), ({}, ["fire"]), ({"a forest": False}, [])],
        first=[_DOTS],
        picture=blocked_picture,
        mistakes=[
            Mistake("harmless", wrong=_OB_HARMLESS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives every harmless "
                       "request, even one that the filter lets through. Which harmless requests does the filter "
                       "block?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft elke onschuldige "
                       "opdracht, ook als het filter de opdracht doorlaat. Welke onschuldige opdrachten blokkeert het "
                       "filter?"),
            Mistake("rightly", wrong=_OB_RIGHTLY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the harmful requests "
                       "that the filter blocks, which it blocks rightly. Which value of `requests` means that a "
                       "request is harmless?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de schadelijke opdrachten "
                       "die het filter terecht blokkeert. Welke waarde in `requests` betekent dat een opdracht "
                       "onschuldig is?"),
            Mistake("missed", wrong=_OB_MISSED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the harmful requests "
                       "that the filter lets through, a mistake of the other kind. Which requests does the filter "
                       "block without a reason?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de schadelijke opdrachten "
                       "die het filter doorlaat, een fout van de andere soort. Welke opdrachten blokkeert het filter "
                       "zonder reden?"),
            Mistake("key", error=_wrong_key,
                    en="With `{call}`, your function stops with a `KeyError`: it looks up something in `requests` "
                       "that is not one of its keys. The keys of `requests` are the requests themselves; which one "
                       "belongs to this round of the loop?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: je functie zoekt iets op in `requests` wat "
                       "geen key van `requests` is. De keys van `requests` zijn de opdrachten zelf; welke opdracht "
                       "hoort bij deze ronde van de loop?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the filter found a banned word in the request, and "
                            "the request is harmless.",
                      "nl": "Vervang de `...` door een voorwaarde: het filter vond een verboden woord in de opdracht, "
                            "en de opdracht is onschuldig."},
            "arguments": _args_text("requests, words", {"en": "a dictionary of requests and a list of words",
                                                        "nl": "een dictionary met opdrachten en een lijst met "
                                                              "woorden"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep a request "
                            "only when `hits` is more than 0 and its value in `requests` is `False`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie een opdracht alleen "
                            "over als `hits` meer is dan 0 en de waarde in `requests` gelijk is aan `False`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no harmful request contains a "
                             "banned word. But `{call}` gives `{got}`, and it should give `{want}`. Does a harmful "
                             "request that the filter blocks count as blocked too much?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen schadelijke "
                             "opdracht een verboden woord bevat. Maar `{call}` geeft `{got}`, en het moet `{want}` "
                             "zijn. Telt een schadelijke opdracht die het filter blokkeert als te veel geblokkeerd?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which harmless requests does the filter block, "
                              "and which harmful one does it let through?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke onschuldige opdrachten blokkeert het "
                              "filter, en welke schadelijke opdracht laat het filter door?"},
        },
    ),
}

# The lesson is done when these are correct. "steer" is the choice question at the end.
REQUIRED = ["cost", "share", "overblocked", "steer"]

_CO_RETURN = "    return law + market + norms"
_SH_RETURN = "    return count / len(benefits)"
_OB_RETURN = "    return found"

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("cost", _CO_START, "empty", None),
    ("cost", "", "empty", None),
    ("cost", _CO, "correct", None),
    ("cost", _co("chance * fine"), "correct", None),
    ("cost", _co("fine * chance * 1"), "correct", None),
    ("cost", _CO_WHOLE, "almost", None),
    ("cost", _co("fine * 1"), "almost", None),
    ("cost", _CO_CHANCE, "wrong", "chance"),
    ("cost", _CO_PLUS, "wrong", "plus"),
    ("cost", _CO_CALL, "error", "call"),
    ("cost", _co("fine * 2"), "wrong", None),
    ("cost", _co("fine *"), "error", None),
    ("cost", _CO.replace("def cost(fine, chance, price, shame):", "def cost(fine, chance, price):"), "error",
     "arguments"),
    ("cost", _CO.replace(_CO_RETURN, "    if law == -1:\n" + _CO_RETURN.replace("    ", "        ", 1)), "wrong",
     "unreached"),
    ("cost", _CO.replace(_CO_RETURN, "    total = law + market + norms"), "wrong", "no-return"),
    ("cost", _CO.replace(_CO_RETURN, "    print(law + market + norms)"), "wrong", "prints"),
    ("cost", _CO.replace(_CO_RETURN, "    more = ...\n" + _CO_RETURN), "wrong", "dots-left"),
    ("cost", "x = 1\n", "wrong", "no-function"),
    ("share", _SH_START, "empty", None),
    ("share", "", "empty", None),
    ("share", _SH, "correct", None),
    ("share", _sh("benefit > cost and possible"), "correct", None),
    ("share", _sh("possible == True and cost < benefit"), "correct", None),
    ("share", _SH_IGNORES, "almost", None),
    ("share", _sh("cost < benefit"), "almost", None),
    ("share", _SH_TIE, "wrong", "tie"),
    ("share", _SH_FLIPPED, "wrong", "flipped"),
    ("share", _SH_OR, "wrong", "or"),
    ("share", _SH_LIST, "error", "list"),
    ("share", _sh("benefit > 100"), "wrong", None),
    ("share", _sh("possible and benefit >"), "error", None),
    ("share", _SH.replace("def share(benefits, cost, possible):", "def share(benefits, cost):"), "error",
     "arguments"),
    ("share", _SH.replace(_SH_RETURN, "    if count == -1:\n        return count / len(benefits)"), "wrong",
     "unreached"),
    ("share", _SH.replace(_SH_RETURN, "    found = count / len(benefits)"), "wrong", "no-return"),
    ("share", _SH.replace(_SH_RETURN, "    print(count / len(benefits))"), "wrong", "prints"),
    ("share", _SH.replace(_SH_RETURN, "    more = ...\n" + _SH_RETURN), "wrong", "dots-left"),
    ("share", "x = 1\n", "wrong", "no-function"),
    ("overblocked", _OB_START, "empty", None),
    ("overblocked", "", "empty", None),
    ("overblocked", _OB, "correct", None),
    ("overblocked", _ob("hits > 0 and not requests[request]"), "correct", None),
    ("overblocked", _ob("requests[request] == False and hits >= 1"), "correct", None),
    ("overblocked", _OB_ALL, "almost", None),
    ("overblocked", _ob("hits >= 1"), "almost", None),
    ("overblocked", _OB_HARMLESS, "wrong", "harmless"),
    ("overblocked", _ob("not requests[request]"), "wrong", "harmless"),
    ("overblocked", _OB_RIGHTLY, "wrong", "rightly"),
    ("overblocked", _OB_MISSED, "wrong", "missed"),
    ("overblocked", _OB_KEY, "error", "key"),
    ("overblocked", _ob("len(request) > 30"), "wrong", None),
    ("overblocked", _ob("hits > 0 and"), "error", None),
    ("overblocked", _OB.replace("def overblocked(requests, words):", "def overblocked(requests):"), "error",
     "arguments"),
    ("overblocked", _OB.replace(_OB_RETURN, "    if hits == -1:\n        return found"), "wrong", "unreached"),
    ("overblocked", _OB.replace(_OB_RETURN, "    result = found"), "wrong", "no-return"),
    ("overblocked", _OB.replace(_OB_RETURN, "    print(found)"), "wrong", "prints"),
    ("overblocked", _OB.replace(_OB_RETURN, "    more = ...\n" + _OB_RETURN), "wrong", "dots-left"),
    ("overblocked", "x = 1\n", "wrong", "no-function"),
]
