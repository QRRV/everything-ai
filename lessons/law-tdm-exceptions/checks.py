"""Checks of the lesson law-tdm-exceptions: allowed reads a robots.txt with urllib.robotparser and says whether a
crawler may fetch a page; blocked gives the crawlers of a list that may not fetch a page; may_mine says whether the
EU's exceptions for text and data mining allow mining, from who mines, lawful access and an opt-out.

Sources, read on 2 December 2026. This lesson is not legal advice: the law can change, the opinion of an Advocate
General does not bind the Court of Justice, and the rulings below come from lower courts.
- Directive (EU) 2019/790 on copyright in the Digital Single Market, articles 3 and 4, as put into Dutch law: the Act of
  16 December 2020 (Staatsblad 2020, 558, published 29 December 2020; Kamerstuk 35454), which put article 15n and
  article 15o into the Auteurswet. Article 15n: reproductions by "onderzoeksorganisaties en cultureel
  erfgoedinstellingen" for text and data mining "met het oog op wetenschappelijk onderzoek" of works "waartoe zij
  rechtmatige toegang hebben"; no contract can set this aside. Article 15o: text and data mining by anyone, "mits
  degene die de tekst- en datamining verricht rechtmatig toegang heeft tot het werk", unless the right is "uitdrukkelijk
  op passende wijze is voorbehouden, zoals door middel van machinaal leesbare middelen bij een online ter beschikking
  gesteld werk."; the copy "mag worden bewaard zolang dit nodig is voor tekst- en datamining." The Staatsblad leaves
  the date of entry into force to a royal decree; the KVAN says the exceptions came in 2021.
- KVAN, Kennisdocument Tekst- en Datamining in de Auteurswet (April 2026): robots.txt for coarse control at the level
  of a site, TDMRep for fine control at the level of an object; a sentence in a disclaimer or footer is not advised;
  "een opt-out voor ChatGPT, is geen opt-out voor Anthropic"; the rulings so far come from lower courts, without broad
  consensus. The course could not read the TDMRep report itself, so the lesson only names the protocol.
- Kneschke v. LAION, Higher Regional Court of Hamburg, 10 December 2025, case 5 U 104/24, as summarized by Bird & Bird
  (read for the lesson law-copyright-lawsuits): the research exception applied, and the exception for text and data
  mining too, since "a reservation of rights expressed in natural language was insufficient to meet the standard of
  machine-readability" for that download.
- Like Company v. Google, case C-250/25, a reference from a Hungarian court about Gemini, as reported by Hannes
  Snellman (19 November 2026) and the Kluwer Copyright Blog (3 November 2026): in the opinion of 3 November 2026,
  Advocate General Szpunar took the view that reproductions to train a language model are, as a rule, covered by the
  exception of article 4 when its conditions are met, and that answers built by retrieval (RAG) are not. Neither
  source reports a judgment of the Court of Justice.
- Regulation (EU) 2024/1689, the AI Act, article 53(1)(c) and (d), as published on artificialintelligenceact.eu (a
  site of the Future of Life Institute, not of the EU): providers of general-purpose AI models must "put in place a
  policy to comply with Union law on copyright and related rights", "identify and comply with, including through
  state-of-the-art technologies, a reservation of rights" under article 4(3) of the directive, and "draw up and make
  publicly available a sufficiently detailed summary about the content used for training" by a template of the AI
  Office. The exception for open-source models in article 53(2) covers points (a) and (b), not (c) and (d). The
  European Commission: the obligations "enter into application on 2 August 2025"; enforcement by the AI Office from 2
  August 2026; models placed on the market before 2 August 2025 must publish the summary by 2 August 2027; for data
  scraped from the web, the summary names the crawlers, the period of collection and "the top 10% of all domains".
- The General-Purpose AI Code of Practice, copyright chapter, final version of 10 July 2025: signatories commit "to
  employ web-crawlers that read and follow instructions expressed in accordance with the Robot Exclusion Protocol
  (robots.txt)" as in RFC 9309, to follow other appropriate machine-readable protocols, not to get around paywalls, and
  to leave out websites that courts or authorities in the EU or EEA found to infringe copyright persistently. The
  Commission's consultation on protocols for reserving rights ran from 1 December 2025 to 23 January 2026; it will
  publish a list of generally agreed machine-readable opt-out solutions.
- RFC 9309, Robots Exclusion Protocol (September 2022, M. Koster, G. Illyes, H. Zeller, L. Sassman): crawlers match
  the product token case-insensitively; the "*" group counts only when no other group matches; "The most specific
  match found MUST be used."; and "These rules are not a form of access authorization." Python 3.13's
  urllib.robotparser follows it; the course's data gives the same answers with older versions too, since its rules use
  plain paths, the more specific rule comes first, and no crawler name holds another.
- The crawlers, from the pages of their companies: GPTBot, the crawler that OpenAI uses for training; CCBot, the crawler
  of Common Crawl; ClaudeBot, the crawler that Anthropic uses for training; Google-Extended, "a standalone product
  token" without "a separate HTTP request user agent string", with which a site says whether content crawled by Google
  may train Gemini, and which does not affect Google Search; Googlebot, the crawler of Google Search.
- Kadrey v. Meta, 25 June 2025, Judge Vince Chhabria, as summarized by White & Case (read for the lesson law-fair-use),
  for the quick check: the judge wrote that Judge Alsup was "blowing off the most important factor in the fair use
  analysis", the effect on the market for the books.
- S. Longpre et al., Consent in Crisis: The Rapid Decline of the AI Data Commons (2024, arXiv 2407.14933): an audit of
  14,000 web domains; "in a single year (2023-2024)", restrictions made "~5%+ of all tokens in C4, or 28%+ of the most
  actively maintained, critical sources in C4" fully restricted; through terms of service, 45% of C4.

ROBOTS is the robots.txt of a news site made up by the course; the crawler names are real. The pictures show the
learner's text with html.escape.
"""
import ast
import copy
import html
import urllib.robotparser

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-tdm-exceptions"
LANGS = ("en", "nl")

# the robots.txt of a news site made up by the course; the crawler names are real
ROBOTS = """# robots.txt of a news site made up by the course
User-agent: GPTBot
User-agent: CCBot
Disallow: /

User-agent: Google-Extended
Allow: /news/free/
Disallow: /news/

User-agent: *
Disallow: /account/
"""

AGENTS = ["GPTBot", "CCBot", "Google-Extended", "ClaudeBot", "Googlebot"]   # five crawler names, real ones
PAGES = ["/", "/news/today", "/news/free/recipe", "/account/login"]         # four pages of the site


def allowed(robots, agent, page):
    parser = urllib.robotparser.RobotFileParser()
    parser.parse(robots.splitlines())
    return parser.can_fetch(agent, page)


def blocked(robots, agents, page):
    return [agent for agent in agents if not allowed(robots, agent, page)]


def may_mine(who, lawful, opted_out):
    return lawful and (who == "research" or not opted_out)


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "lines": len(ROBOTS.splitlines()),
        "grid": {a: [allowed(ROBOTS, a, p) for p in PAGES] for a in AGENTS},
        "blocked": {p: blocked(ROBOTS, AGENTS, p) for p in PAGES},
        "mine": {(w, lw, o): may_mine(w, lw, o) for w in ("research", "company") for lw in (True, False)
                 for o in (False, True)},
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
        "title": "Text and data mining in the EU",
        "caption": "Directive (EU) 2019/790 and the AI Act, as of 2 December 2026",
        "bands": [("Article 3: research", [
                      "research organizations and heritage institutions",
                      "for scientific research, with lawful access",
                      "an opt-out cannot stop it"]),
                  ("Article 4: everyone else", [
                      "anyone with lawful access",
                      "unless the rightholder opted out",
                      "online: in a machine-readable way"]),
                  ("Ways to opt out", [
                      "robots.txt: rules for each crawler (RFC 9309)",
                      "TDMRep: a reservation for each file",
                      "a sentence in the terms: courts disagree"]),
                  ("AI Act, article 53 (from 2 August 2025)", [
                      "a copyright policy that respects opt-outs",
                      "a public summary of the training content"])],
        "alt": "Text and data mining in the EU, Directive (EU) 2019/790 and the AI Act, as of 2 December 2026. Article "
               "3, research: research organizations and heritage institutions; for scientific research, with lawful "
               "access; an opt-out cannot stop it. Article 4, everyone else: anyone with lawful access; unless the "
               "rightholder opted out; online, in a machine-readable way. Ways to opt out: robots.txt, rules for each "
               "crawler, RFC 9309; TDMRep, a reservation for each file; a sentence in the terms, courts disagree. AI "
               "Act, article 53, from 2 August 2025: a copyright policy that respects opt-outs; a public summary of "
               "the training content.",
    },
    "nl": {
        "title": "Tekst- en datamining in de EU",
        "caption": "Richtlijn (EU) 2019/790 en de AI Act, stand op 2 december 2026",
        "bands": [("Artikel 3: onderzoek", [
                      "onderzoeksorganisaties en erfgoedinstellingen",
                      "voor wetenschappelijk onderzoek, met rechtmatige toegang",
                      "een opt-out houdt het niet tegen"]),
                  ("Artikel 4: alle anderen", [
                      "iedereen met rechtmatige toegang",
                      "tenzij de rechthebbende een opt-out gaf",
                      "online: op een machineleesbare manier"]),
                  ("Manieren van opt-out", [
                      "robots.txt: regels per crawler (RFC 9309)",
                      "TDMRep: een voorbehoud per bestand",
                      "een zin in de voorwaarden: rechters zijn het oneens"]),
                  ("AI Act, artikel 53 (vanaf 2 augustus 2025)", [
                      "een auteursrechtbeleid dat opt-outs respecteert",
                      "een openbare samenvatting van de trainingscontent"])],
        "alt": "Tekst- en datamining in de EU, Richtlijn (EU) 2019/790 en de AI Act, stand op 2 december 2026. Artikel "
               "3, onderzoek: onderzoeksorganisaties en erfgoedinstellingen; voor wetenschappelijk onderzoek, met "
               "rechtmatige toegang; een opt-out houdt het niet tegen. Artikel 4, alle anderen: iedereen met "
               "rechtmatige toegang; tenzij de rechthebbende een opt-out gaf; online, op een machineleesbare manier. "
               "Manieren van opt-out: robots.txt, regels per crawler, RFC 9309; TDMRep, een voorbehoud per bestand; "
               "een zin in de voorwaarden, rechters zijn het oneens. AI Act, artikel 53, vanaf 2 augustus 2025: een "
               "auteursrechtbeleid dat opt-outs respecteert; een openbare samenvatting van de trainingscontent.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """The two exceptions for text and data mining, the ways to opt out, and what the AI Act asks. Ink only."""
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
        "allowed": {
            "title": "Your allowed on the news site",
            "intro": "The robots.txt of `C.ROBOTS`, and under it your `allowed` for each crawler of `C.AGENTS` and "
                     "each page of `C.PAGES`: yes when the crawler may fetch the page.",
            "none": "Here come your answers, once `allowed(robots, agent, page)` gives back `True` or `False`.",
            "right": "Right: GPTBot and CCBot may fetch no page at all. Google-Extended stays out of /news/, except "
                     "/news/free/, and may fetch /account/login, since only its own group counts. ClaudeBot and "
                     "Googlebot fall under the * group, and only /account/ is closed to them.",
            "off": "The cells with a dashed line differ from what the course gives: which group counts for that "
                   "crawler, and which rule of that group fits the page?",
            "home": "Your answers are the same on every page of a crawler: does your function pass `page` on, and not "
                    "the home page?",
            "star": "Every crawler gets the answers of the * group: does your function pass `agent` on?",
            "reversed": "Each of your answers is the opposite of the course's: is there a `not` too many?",
            "elsewhere": "Right for this robots.txt, but not for the other cases of the check. Does your function use "
                         "`robots`, `agent` and `page`, and nothing fixed?",
        },
        "blocked": {
            "title": "Your blocked on the news site",
            "intro": "For each page of `C.PAGES`, the five crawlers of `C.AGENTS`. A crawler with a wash is in the "
                     "list that your `blocked` gives for that page.",
            "none": "Here come the blocked crawlers, once `blocked(robots, agents, page)` gives back a list of names.",
            "right": "Right: on /news/today, three of the five crawlers have to stay out. On /account/login, four, "
                     "since ClaudeBot and Googlebot fall under the * group there.",
            "off": "The crawlers with a dashed line differ from what the course gives: a crawler belongs in the list "
                   "when `allowed` says that it may not fetch the page.",
            "opposite": "Your function gives the crawlers that may fetch the page, the opposite of the blocked ones. "
                        "Where does the `not` go?",
            "first": "Your function gives only the first blocked crawler of each page: does it go through the whole "
                     "list before it gives its answer?",
            "elsewhere": "Right for these pages, but not for the other cases of the check. Does your function use "
                         "`robots`, `agents` and `page`, and nothing fixed?",
        },
        "may_mine": {
            "title": "Your may_mine on every case",
            "intro": "Your `may_mine` for `who` set to `\"research\"` and to `\"company\"`, with and without lawful "
                     "access, and with and without an opt-out: yes when the exceptions allow the mining.",
            "none": "Here come your answers, once `may_mine(who, lawful, opted_out)` gives back `True` or `False`.",
            "right": "Right: with lawful access, research may mine whatever the opt-out says, by article 3, and a "
                     "company only without an opt-out, by article 4. Without lawful access, neither may.",
            "off": "The cells with a dashed line differ from what the course gives: is there lawful access, and then, "
                   "is it research, or is there no opt-out?",
            "no_research": "Research gets the same answers as a company, while an opt-out does not count for "
                           "research. Does your function look at `who`?",
            "no_lawful": "Your function lets research mine without lawful access, while both articles ask for it. "
                         "Where does `lawful` go?",
        },
        "yours": {"allowed": "yours: allowed(C.ROBOTS, agent, page)",
                  "blocked": "yours: blocked(C.ROBOTS, C.AGENTS, page)",
                  "may_mine": "yours: may_mine(who, lawful, opted_out)"},
        "yes": "yes",
        "no": "no",
        "count": "{n} blocked",
        "lawful": "lawful access",
        "unlawful": "no lawful access",
        "free": "no opt-out",
        "out": "opt-out",
        "alt": {"allowed": "Your allowed on the news site, for each crawler and page: {rows}.",
                "blocked": "Your blocked on the news site, for each page: {rows}.",
                "may_mine": "Your may_mine on every case: {rows}."},
    },
    "nl": {
        "allowed": {
            "title": "Je allowed op de nieuwssite",
            "intro": "De robots.txt van `C.ROBOTS`, en daaronder je `allowed` voor elke crawler van `C.AGENTS` en "
                     "elke pagina van `C.PAGES`: ja als de crawler de pagina mag ophalen.",
            "none": "Hier komen je antwoorden, zodra `allowed(robots, agent, page)` `True` of `False` teruggeeft.",
            "right": "Goed: GPTBot en CCBot mogen geen enkele pagina ophalen. Google-Extended blijft weg uit /news/, "
                     "behalve /news/free/, en mag /account/login ophalen, want alleen de eigen groep telt. ClaudeBot "
                     "en Googlebot vallen onder de groep *, en alleen /account/ is voor deze crawlers dicht.",
            "off": "De vakjes met een stippellijn wijken af van wat de course geeft: welke groep telt voor deze "
                   "crawler, en welke regel van deze groep past bij de pagina?",
            "home": "Je antwoorden zijn op elke pagina van een crawler hetzelfde: geeft je functie `page` door, en "
                    "niet de homepage?",
            "star": "Elke crawler krijgt de antwoorden van de groep *: geeft je functie `agent` door?",
            "reversed": "Elk antwoord van je functie is het omgekeerde van het antwoord van de course: staat er een "
                        "`not` te veel?",
            "elsewhere": "Goed voor deze robots.txt, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `robots`, `agent` en `page`, en niets vasts?",
        },
        "blocked": {
            "title": "Je blocked op de nieuwssite",
            "intro": "Voor elke pagina van `C.PAGES` de vijf crawlers van `C.AGENTS`. Een gekleurde crawler staat in "
                     "de lijst uit je `blocked` voor deze pagina.",
            "none": "Hier komen de geblokkeerde crawlers, zodra `blocked(robots, agents, page)` een lijst met namen "
                    "teruggeeft.",
            "right": "Goed: op /news/today moeten drie van de vijf crawlers wegblijven. Op /account/login vier, want "
                     "ClaudeBot en Googlebot vallen daar onder de groep *.",
            "off": "De crawlers met een stippellijn wijken af van wat de course geeft: een crawler hoort in de lijst "
                   "als `allowed` zegt dat de crawler de pagina niet mag ophalen.",
            "opposite": "Je functie geeft de crawlers met toestemming voor de pagina, het omgekeerde van de "
                        "geblokkeerde crawlers. Waar hoort de `not`?",
            "first": "Je functie geeft per pagina alleen de eerste geblokkeerde crawler: loopt je functie de hele "
                     "lijst door voordat er een antwoord komt?",
            "elsewhere": "Goed voor deze pagina's, maar niet voor de andere gevallen van de check. Gebruikt je functie "
                         "`robots`, `agents` en `page`, en niets vasts?",
        },
        "may_mine": {
            "title": "Je may_mine in elk geval",
            "intro": "Je `may_mine` voor `who` gelijk aan `\"research\"` en aan `\"company\"`, met en zonder "
                     "rechtmatige toegang, en met en zonder opt-out: ja als de uitzonderingen het minen toestaan.",
            "none": "Hier komen je antwoorden, zodra `may_mine(who, lawful, opted_out)` `True` of `False` teruggeeft.",
            "right": "Goed: met rechtmatige toegang mag onderzoek minen, wat de opt-out ook zegt, volgens artikel 3, "
                     "en een bedrijf alleen zonder opt-out, volgens artikel 4. Zonder rechtmatige toegang mag geen "
                     "van beide.",
            "off": "De vakjes met een stippellijn wijken af van wat de course geeft: is er rechtmatige toegang, en zo "
                   "ja, gaat het om onderzoek, of is er geen opt-out?",
            "no_research": "Onderzoek krijgt dezelfde antwoorden als een bedrijf, terwijl een opt-out niet telt "
                           "voor onderzoek. Kijkt je functie naar `who`?",
            "no_lawful": "Je functie laat onderzoek minen zonder rechtmatige toegang, terwijl beide artikelen om "
                         "rechtmatige toegang vragen. Waar hoort `lawful`?",
        },
        "yours": {"allowed": "jouw antwoord: allowed(C.ROBOTS, agent, page)",
                  "blocked": "jouw antwoord: blocked(C.ROBOTS, C.AGENTS, page)",
                  "may_mine": "jouw antwoord: may_mine(who, lawful, opted_out)"},
        "yes": "ja",
        "no": "nee",
        "count": "{n} geblokkeerd",
        "lawful": "rechtmatige toegang",
        "unlawful": "geen rechtmatige toegang",
        "free": "geen opt-out",
        "out": "opt-out",
        "alt": {"allowed": "Je allowed op de nieuwssite, per crawler en pagina: {rows}.",
                "blocked": "Je blocked op de nieuwssite, per pagina: {rows}.",
                "may_mine": "Je may_mine in elk geval: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_CW8 = 4.8   # the width of one character of the code font at 8 px


def _bools(v) -> bool:
    return isinstance(v, list) and all(isinstance(x, bool) for x in v)


def _names(v) -> bool:
    return isinstance(v, list) and all(isinstance(x, str) for x in v)


def _elsewhere(seen, fn, course, compare) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(compare(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _cell(x: float, y: float, w: float, h: float, right_: bool, text_: str) -> list:
    """An answer of the learner's in a cell: in the color of the learner's answer when it is the course's, in the color
    of a mistake with a dashed box around it when it is not."""
    pred, loss, ink = _COLORS[:3]
    out = [_rect(x, y, w, h, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)", pred if right_ else loss,
                 rx=2)]
    if not right_:
        out.append(_rect(x - 2, y - 2, w + 4, h + 4, "none", ink, "2 1.5", rx=3))
    out.append(_t(x + w / 2, y + h / 2 + 3.2, text_, 9, 700, pred if right_ else loss, "middle"))
    return out


_GX, _GW = 102.0, 54.0   # the grid of allowed: the left side of its first column, and the width of a column


def allowed_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["allowed"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        rows = _call(lambda: [[fn(ROBOTS, a, p) for p in PAGES] for a in AGENTS])
        got = rows if type(rows) is list and all(_bools(r) for r in rows) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [[allowed(ROBOTS, a, p) for p in PAGES] for a in AGENTS]
    off = got != want
    lines = ROBOTS.splitlines()
    parts = [_rect(8, 20, 314, 12 + 10.5 * len(lines), "var(--ea-page)", ink3, rx=3)]
    for j, line in enumerate(lines):
        parts.append(_t(14, 33 + 10.5 * j, line, 8, 500, ink2 if line.startswith("#") else ink, "start", _MONO))
    y = 32 + 10.5 * len(lines) + 14
    for c, page in enumerate(PAGES):   # every other label one line lower, so that long paths do not touch
        parts.append(_t(_GX + _GW * c + _GW / 2, y + 11 * (c % 2), page, 8, 600, ink2, "middle", _MONO))
    y += 22
    alt_rows = []
    for a, (agent, mine) in enumerate(zip(AGENTS, got)):
        parts.append(_t(10, y + 10.5, agent, 8, 700, ink, "start", _MONO))
        for c, v in enumerate(mine):
            parts += _cell(_GX + _GW * c + 4, y, _GW - 8, 14, v == want[a][c], words_["yes" if v else "no"])
        alt_rows.append(f"{agent}: " + ", ".join(words_["yes" if v else "no"] for v in mine))
        y += 20
    parts.insert(0, _t(322, 11, words_["yours"]["allowed"], 10.5, 700, loss if off else pred, "end"))
    if off:
        home = [[r[0]] * len(PAGES) for r in want]
        star = [[allowed(ROBOTS, "*", p) for p in PAGES] for _ in AGENTS]
        if got == home:
            note = _note(w["home"], _LOSS_UI)
        elif got == star:
            note = _note(w["star"], _LOSS_UI)
        elif got == [[not v for v in r] for r in want]:
            note = _note(w["reversed"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, allowed, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["allowed"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


def _chips(agents: list, x0: float, gap: float = 4.0, pad: float = 4.0) -> list:
    """(x, width) of a chip for each crawler name, set in the code font at 8 px."""
    out, x = [], x0
    for agent in agents:
        w = len(agent) * _CW8 + 2 * pad
        out.append((x, w))
        x += w + gap
    return out


def blocked_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["blocked"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        lists = _call(lambda: [fn(ROBOTS, list(AGENTS), p) for p in PAGES])
        got = lists if type(lists) is list and all(_names(v) for v in lists) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [blocked(ROBOTS, AGENTS, p) for p in PAGES]
    off = got != want
    chips = _chips(AGENTS, 14.0)
    parts, alt_rows = [], []
    y = 22.0
    for k, (page, mine) in enumerate(zip(PAGES, got)):
        right_row = mine == want[k]
        parts += [_t(10, y + 9, page, 8.5, 700, ink, "start", _MONO),
                  _t(322, y + 9, words_["count"].format(n=len(mine)), 9, 700, pred if right_row else loss, "end")]
        for agent, (x, cw) in zip(AGENTS, chips):
            inside, should = agent in mine, agent in want[k]
            if inside == should and not inside:
                parts += [_rect(x, y + 14, cw, 14, "none", ink3, rx=2),
                          _t(x + cw / 2, y + 24, agent, 8, 500, ink2, "middle", _MONO)]
                continue
            right_ = inside == should
            parts.append(_rect(x, y + 14, cw, 14, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                               pred if right_ else loss, rx=2))
            if inside != should:
                parts.append(_rect(x - 2, y + 12, cw + 4, 18, "none", ink, "2 1.5", rx=3))
            parts.append(_t(x + cw / 2, y + 24, agent, 8, 700, pred if right_ else loss, "middle", _MONO))
        alt_rows.append(f"{page}: " + (", ".join(mine) or "[]"))
        y += 38
    parts.insert(0, _t(322, 11, words_["yours"]["blocked"], 10.5, 700, loss if off else pred, "end"))
    if off:
        if got == [[a for a in AGENTS if a not in v] for v in want]:
            note = _note(w["opposite"], _LOSS_UI)
        elif got == [v[:1] for v in want]:
            note = _note(w["first"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, blocked, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["blocked"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


def _wrap(text_: str, size: int) -> list:
    """The words of text_ over lines of at most size characters, a word longer than that on a line of its own."""
    lines = []
    for word in text_.split(" "):
        if lines and len(lines[-1]) + 1 + len(word) <= size:
            lines[-1] += " " + word
        else:
            lines.append(word)
    return lines


_WHO = ("research", "company")   # the two values of who in the picture of may_mine


def may_mine_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["may_mine"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: [[[fn(who, lw, o) for o in (False, True)] for lw in (True, False)] for who in _WHO])
        got = found_ if type(found_) is list and all(_bools(r) for b in found_ for r in b) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [[[may_mine(who, lw, o) for o in (False, True)] for lw in (True, False)] for who in _WHO]
    off = got != want
    parts, alt_rows = [], []
    for b, who in enumerate(_WHO):
        y = 22.0
        x0 = 10 + 162 * b
        parts += [_rect(x0 - 2, y, 152, 104, "none", ink3, rx=4),
                  _t(x0 + 74, y + 14, f'who = "{who}"', 9, 700, ink, "middle", _MONO)]
        for c, key in enumerate(("free", "out")):
            parts.append(_t(x0 + 83 + 42 * c, y + 30, words_[key], 8, 600, ink2, "middle"))
        for r, key in enumerate(("lawful", "unlawful")):
            ry = y + 38 + 32 * r
            for j, part in enumerate(_wrap(words_[key], 12)):
                parts.append(_t(x0 + 2, ry + 6 + 10 * j, part, 8, 600, ink2))
            for c in range(2):
                v = got[b][r][c]
                parts += _cell(x0 + 64 + 42 * c, ry + 2, 38, 16, v == want[b][r][c], words_["yes" if v else "no"])
                alt_rows.append(f'"{who}", {words_[key]}, {words_[("free", "out")[c]]}: '
                                f'{words_["yes" if v else "no"]}')
    y = 136.0
    parts.insert(0, _t(322, 11, words_["yours"]["may_mine"], 10.5, 700, loss if off else pred, "end"))
    if off:
        if got[0] == got[1] == want[1]:
            note = _note(w["no_research"], _LOSS_UI)
        elif got[1] == want[1] and got[0][0] == want[0][0] and got[0][1] != want[0][1]:
            note = _note(w["no_lawful"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["may_mine"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])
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
    """A value of the lesson's, written in the check's messages by its name, such as C.ROBOTS; the learner's function
    gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_ROB = Named(ROBOTS, "C.ROBOTS")
_AG = Named(AGENTS, "C.AGENTS")
_OPEN = "User-agent: *\nDisallow:\n"   # a robots.txt that allows every crawler everything
_ONLY = "User-agent: ClaudeBot\nDisallow: /\n"   # a robots.txt with one group, for ClaudeBot, and no * group


# exercise 1: allowed, whether a crawler may fetch a page by a robots.txt
def _al(fill: str) -> str:
    return ("import urllib.robotparser\n\ndef allowed(robots, agent, page):\n"
            "    parser = urllib.robotparser.RobotFileParser()\n    parser.parse(robots.splitlines())\n"
            f"    return {fill}\n")


_AL_START = _al("...")
_AL = _al("parser.can_fetch(agent, page)")
_AL_RETURN = "    return parser.can_fetch(agent, page)\n"
_AL_HOME = _al('parser.can_fetch(agent, "/")')
_AL_NOT = _al("not parser.can_fetch(agent, page)")
_AL_STAR = _al('parser.can_fetch("*", page)')
_AL_TRUE = _al("True")


# exercise 2: blocked, the crawlers of a list that may not fetch a page
def _bl(fill: str) -> str:
    return f"def blocked(robots, agents, page):\n    return {fill}\n"


_BL_START = _bl("...")
_BL = _bl("[agent for agent in agents if not allowed(robots, agent, page)]")
_BL_RETURN = "    return [agent for agent in agents if not allowed(robots, agent, page)]\n"
_BL_FIRST = ("def blocked(robots, agents, page):\n    for agent in agents:\n"
             "        if not allowed(robots, agent, page):\n            return [agent]\n    return []\n")
_BL_ALLOWED = _bl("[agent for agent in agents if allowed(robots, agent, page)]")
_BL_COUNT = _bl("len([agent for agent in agents if not allowed(robots, agent, page)])")
_BL_BOOLS = _bl("[not allowed(robots, agent, page) for agent in agents]")
_BL_ALL = _bl("agents")


# exercise 3: may_mine, whether the exceptions for text and data mining allow the mining
def _mm(fill: str) -> str:
    return f"def may_mine(who, lawful, opted_out):\n    return {fill}\n"


_MM_START = _mm("...")
_MM = _mm('lawful and (who == "research" or not opted_out)')
_MM_RETURN = '    return lawful and (who == "research" or not opted_out)\n'
_MM_FREE = _mm('who == "research" or (lawful and not opted_out)')
_MM_NO_RESEARCH = _mm("lawful and not opted_out")
_MM_NO_LAWFUL = _mm('who == "research" or not opted_out')

# In the visible cases of allowed, the crawler is GPTBot, which may fetch no page, or Googlebot on a page that the * group
# leaves open, so that asking about the home page gives the same; the hidden cases have /account/login, closed to the *
# group. In the visible cases of blocked, one crawler of each list is blocked, so that giving only the first blocked
# crawler gives the same; the hidden cases have lists with three and four blocked crawlers. In the visible cases of
# may_mine, a company with lawful access mines, so that letting research mine without lawful access gives the same; the
# hidden cases have research without lawful access.


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "allowed": FunctionBox(
        name="allowed",
        function="allowed",
        start=_AL_START,
        solution=_AL,
        visible=[(_ROB, "GPTBot", "/news/today"), (_ROB, "Googlebot", "/news/today")],
        hidden=[(_ROB, "ClaudeBot", "/account/login"), (_ROB, "Google-Extended", "/news/today"),
                (_ROB, "Google-Extended", "/news/free/recipe"), (_ROB, "Google-Extended", "/account/login"),
                (_ROB, "CCBot", "/"), (_OPEN, "GPTBot", "/news/today"), ("", "ClaudeBot", "/account/login"),
                (_ONLY, "GPTBot", "/news/today")],
        first=[_DOTS],
        picture=allowed_picture,
        mistakes=[
            Mistake("not", wrong=_AL_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: each answer of your function is the "
                       "opposite of the parser's. Is there a `not` too many?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elk antwoord van je functie is het "
                       "omgekeerde van het antwoord van de parser. Staat er een `not` te veel?"),
            Mistake("star", wrong=_AL_STAR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function asks about the * group, "
                       "whatever the crawler. Which crawler does the check give in `agent`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt naar de groep *, welke "
                       "crawler het ook is. Welke crawler geeft de check mee in `agent`?"),
            Mistake("always", wrong=_AL_TRUE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `True` in every "
                       "case. Does it ask `parser` about `agent` and `page`, in that order?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft in elk geval `True`. "
                       "Vraagt je functie `parser` naar `agent` en `page`, in deze volgorde?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what `parser` says about whether the crawler `agent` may fetch the "
                            "page `page`.",
                      "nl": "Vervang de `...` door wat `parser` zegt over de vraag of de crawler `agent` de pagina "
                            "`page` mag ophalen."},
            "arguments": _args_text("robots, agent, page", {"en": "a robots.txt, a crawler and a page",
                                                            "nl": "een robots.txt, een crawler en een pagina"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function ask `parser` "
                            "whether `agent` may fetch `page`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je functie aan `parser` of "
                            "`agent` de pagina `page` mag ophalen?"},
            "almost": {"en": "Right for the cases the check shows first, with GPTBot and Googlebot on /news/today. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Does your function pass `page` on?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met GPTBot en Googlebot op "
                             "/news/today. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie "
                             "`page` door?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which crawlers may fetch /account/login, and "
                              "why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke crawlers mogen /account/login "
                              "ophalen, en waarom?"},
        },
    ),
    "blocked": FunctionBox(
        name="blocked",
        function="blocked",
        start=_BL_START,
        solution=_BL,
        visible=[(_ROB, ["GPTBot", "Googlebot"], "/news/today"), (_ROB, ["Googlebot", "Google-Extended"], "/news/today")],
        hidden=[(_ROB, _AG, "/news/today"), (_ROB, _AG, "/account/login"), (_ROB, _AG, "/news/free/recipe"),
                (_ROB, _AG, "/"), (_OPEN, _AG, "/news/today"), (_ROB, [], "/")],
        names={"allowed": allowed},
        first=[_DOTS],
        picture=blocked_picture,
        mistakes=[
            Mistake("opposite", wrong=_BL_ALLOWED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the crawlers that "
                       "may fetch the page, the opposite of the blocked ones. What goes in front of `allowed`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de crawlers met "
                       "toestemming voor de pagina, het omgekeerde van de geblokkeerde crawlers. Wat hoort er voor "
                       "`allowed`?"),
            Mistake("count", wrong=_BL_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the blocked "
                       "crawlers, and the check asks for their names. Can you give the list itself?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de geblokkeerde crawlers, "
                       "en de check vraagt om de namen. Kun je de lijst zelf teruggeven?"),
            Mistake("bools", wrong=_BL_BOOLS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `True` or `False` "
                       "for each crawler, and the check asks for the names of the blocked ones. What does the first "
                       "part of your comprehension keep?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft `True` of `False` per "
                       "crawler, en de check vraagt om de namen van de geblokkeerde crawlers. Wat houdt het eerste "
                       "deel van je comprehension over?"),
            Mistake("all", wrong=_BL_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives every crawler of "
                       "the list. How do you keep only the crawlers that may not fetch the page?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft elke crawler van de lijst. "
                       "Hoe houd je alleen de crawlers zonder toestemming voor de pagina over?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a list of the crawlers of `agents` that may not fetch `page`.",
                      "nl": "Vervang de `...` door een lijst met de crawlers van `agents` zonder toestemming "
                            "voor `page`."},
            "arguments": _args_text("robots, agents, page", {"en": "a robots.txt, a list of crawlers and a page",
                                                             "nl": "een robots.txt, een lijst crawlers en een "
                                                                   "pagina"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep each "
                            "crawler of `agents` that `allowed` says no to?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie elke crawler van "
                            "`agents` over waarvoor `allowed` nee zegt?"},
            "almost": {"en": "Right for the cases the check shows first, with one blocked crawler each. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. Does your function go through the whole "
                             "list before it gives its answer?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met telkens één geblokkeerde "
                             "crawler. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Loopt je functie de "
                             "hele lijst door voordat er een antwoord komt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: on which page are the most crawlers blocked?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op welke pagina zijn de meeste crawlers "
                              "geblokkeerd?"},
        },
    ),
    "may_mine": FunctionBox(
        name="may_mine",
        function="may_mine",
        start=_MM_START,
        solution=_MM,
        visible=[("company", True, False), ("company", True, True)],
        hidden=[("research", True, True), ("research", False, False), ("company", False, False),
                ("research", True, False), ("company", False, True), ("research", False, True)],
        first=[_DOTS],
        picture=may_mine_picture,
        mistakes=[
            Mistake("no-research", wrong=_MM_NO_RESEARCH,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function treats research like a "
                       "company, and under article 3, an opt-out does not count for research. Where does `who` go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie behandelt onderzoek als een "
                       "bedrijf, en volgens artikel 3 telt een opt-out niet voor onderzoek. Waar hoort `who`?"),
            Mistake("no-lawful", wrong=_MM_NO_LAWFUL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lets mining go on without "
                       "lawful access, and both articles ask for it. Where does `lawful` go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat minen toe zonder "
                       "rechtmatige toegang, en beide artikelen vragen om rechtmatige toegang. Waar hoort `lawful`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` with lawful access, and then for "
                            "research, or without an opt-out.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is met rechtmatige toegang, en dan bij "
                            "onderzoek, of als er geen opt-out is."},
            "arguments": _args_text("who, lawful, opted_out", {"en": "a text and two times `True` or `False`",
                                                               "nl": "een tekst en twee keer `True` of `False`"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function ask for lawful "
                            "access, and then for research or no opt-out?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je functie om rechtmatige "
                            "toegang, en dan om onderzoek of geen opt-out?"},
            "almost": {"en": "Right for the cases the check shows first, with a company that has lawful access. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Does research need lawful access "
                             "too?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met een bedrijf met "
                             "rechtmatige toegang. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Heeft "
                             "onderzoek ook rechtmatige toegang nodig?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which cases does the opt-out change the "
                              "answer?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welke gevallen verandert de opt-out "
                              "het antwoord?"},
        },
    ),
}

REQUIRED = ["allowed", "blocked", "may_mine", "basis"]

CASES = [
    ("allowed", _AL_START, "empty", None),
    ("allowed", "", "empty", None),
    ("allowed", _AL, "correct", None),
    ("allowed", _al("parser.can_fetch(agent, page) == True"), "correct", None),
    ("allowed", _al("parser.can_fetch(useragent=agent, url=page)"), "correct", None),
    ("allowed", "import urllib.robotparser\n\ndef allowed(robots, agent, page):\n"
                "    parser = urllib.robotparser.RobotFileParser()\n    parser.parse(robots.splitlines())\n"
                "    if parser.can_fetch(agent, page):\n        return True\n    return False\n", "correct", None),
    ("allowed", _AL_HOME, "almost", None),
    ("allowed", _AL_NOT, "wrong", "not"),
    ("allowed", _AL_STAR, "wrong", "star"),
    ("allowed", _AL_TRUE, "wrong", "always"),
    ("allowed", _al("parser.can_fetch(page, agent)"), "wrong", "always"),
    ("allowed", _al("False"), "wrong", None),
    ("allowed", _al("can_fetch(agent, page)"), "error", None),
    ("allowed", _al("parser.can_fetch(agent, page"), "error", None),
    ("allowed", _AL.replace("def allowed(robots, agent, page):", "def allowed(robots, agent):"), "error",
     "arguments"),
    ("allowed", _AL.replace(_AL_RETURN, "    if page == -1:\n    " + _AL_RETURN), "wrong", "unreached"),
    ("allowed", _AL.replace("return ", "answer = "), "wrong", "no-return"),
    ("allowed", _AL.replace(_AL_RETURN, "    print(parser.can_fetch(agent, page))\n"), "wrong", "prints"),
    ("allowed", _AL + "    more = ...\n", "wrong", "dots-left"),
    ("allowed", "x = 1\n", "wrong", "no-function"),
    ("blocked", _BL_START, "empty", None),
    ("blocked", "", "empty", None),
    ("blocked", _BL, "correct", None),
    ("blocked", _bl("[agent for agent in agents if allowed(robots, agent, page) == False]"), "correct", None),
    ("blocked", "def blocked(robots, agents, page):\n    out = []\n    for agent in agents:\n"
                "        if not allowed(robots, agent, page):\n            out.append(agent)\n    return out\n",
     "correct", None),
    ("blocked", _BL_FIRST, "almost", None),
    ("blocked", _BL_ALLOWED, "wrong", "opposite"),
    ("blocked", _BL_COUNT, "wrong", "count"),
    ("blocked", _BL_BOOLS, "wrong", "bools"),
    ("blocked", _BL_ALL, "wrong", "all"),
    ("blocked", _bl('[agent for agent in agents if not allowed(robots, agent, "/")]'), "wrong", None),
    ("blocked", _bl("[agent for agent in agents if not allowed(robots, agent, page)"), "error", None),
    ("blocked", _BL.replace("def blocked(robots, agents, page):", "def blocked(robots, agents):"), "error",
     "arguments"),
    ("blocked", _BL.replace(_BL_RETURN, "    if page == -1:\n    " + _BL_RETURN), "wrong", "unreached"),
    ("blocked", _BL.replace("return ", "answer = "), "wrong", "no-return"),
    ("blocked", _BL.replace(_BL_RETURN, "    print([agent for agent in agents if not allowed(robots, agent, page)])\n"),
     "wrong", "prints"),
    ("blocked", _BL + "    more = ...\n", "wrong", "dots-left"),
    ("blocked", "x = 1\n", "wrong", "no-function"),
    ("may_mine", _MM_START, "empty", None),
    ("may_mine", "", "empty", None),
    ("may_mine", _MM, "correct", None),
    ("may_mine", _mm('lawful and (who == "research" or opted_out == False)'), "correct", None),
    ("may_mine", _mm('(who == "research" and lawful) or (lawful and not opted_out)'), "correct", None),
    ("may_mine", "def may_mine(who, lawful, opted_out):\n    if not lawful:\n        return False\n"
                 '    return who == "research" or not opted_out\n', "correct", None),
    ("may_mine", _MM_FREE, "almost", None),
    ("may_mine", _mm('lawful and who == "research" or not opted_out'), "almost", None),
    ("may_mine", _MM_NO_RESEARCH, "wrong", "no-research"),
    ("may_mine", _MM_NO_LAWFUL, "wrong", "no-lawful"),
    ("may_mine", _mm('lawful or (who == "research" and not opted_out)'), "wrong", None),
    ("may_mine", _mm("True"), "wrong", None),
    ("may_mine", _mm('lawful and (who == research or not opted_out)'), "error", None),
    ("may_mine", _mm('lawful and (who == "research" or not opted_out'), "error", None),
    ("may_mine", _MM.replace("def may_mine(who, lawful, opted_out):", "def may_mine(who, lawful):"), "error",
     "arguments"),
    ("may_mine", _MM.replace(_MM_RETURN, "    if who == -1:\n    " + _MM_RETURN), "wrong", "unreached"),
    ("may_mine", _MM.replace("return ", "answer = "), "wrong", "no-return"),
    ("may_mine", _MM.replace(_MM_RETURN, '    print(lawful and (who == "research" or not opted_out))\n'), "wrong",
     "prints"),
    ("may_mine", _MM + "    more = ...\n", "wrong", "dots-left"),
    ("may_mine", "x = 1\n", "wrong", "no-function"),
]
