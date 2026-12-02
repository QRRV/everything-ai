"""Checks of the lesson law-regulation-theory: respond gives the step of an enforcement pyramid at which a regulator
stands in each month, escalate gives the step at which a firm that weighs only money gives in, and choose gives the
rule that a regulator picks when a euro for the firms counts weight times.

Sources, read on 2 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, after the changes of the Digital Omnibus on AI (Regulation (EU) 2026/1744 of 8 July
2026).
- Ian Ayres and John Braithwaite, Responsive Regulation: Transcending the Deregulation Debate, Oxford University
  Press, 1992. The book itself was not read; its example pyramid is known from the sources below.
- John Braithwaite, "Responsive Regulation and Developing Economies", World Development 34(5) (2006): 884-898, read
  from johnbraithwaite.com/wp-content/uploads/2016/03/Responsive_Regulation_2006.pdf. Page 886: "The most distinctive
  part of responsive regulation is the regulatory pyramid. It is an attempt to solve the puzzle of when to punish and
  when to persuade." and "The idea of the pyramid is that our presumption should always be to start at the base of the
  pyramid first. Then escalate to somewhat punitive approaches only reluctantly and only when dialogue fails. Then
  escalate to even more punitive approaches only when the more modest forms of punishment fail." Page 887: "At that
  point responsive regulation means that we put escalation up the pyramid into reverse and de-escalate down the
  pyramid. The pyramid is firm yet forgiving in its demands for compliance." and "The pyramidal presumption of
  persuasion gives the cheaper and more respectful option a chance to work first." Page 888: "Moreover the display of
  the pyramid itself channels the rational actor down to the base of the pyramid."
- Robert Baldwin and Julia Black, "Really Responsive Regulation", Modern Law Review 71(1) (2008): 59-94, author's
  manuscript page 5, citing page 35 of the book: an enforcement pyramid "extending from persuasion, at its base,
  through warning and civil penalties up to criminal penalties," then suspending and revoking a license. John
  Braithwaite, "Convergence in Models of Regulatory Strategy", Current Issues in Criminal Justice (1990), page 62,
  names the same steps: persuasion, a warning letter, civil penalties, criminal prosecution, suspending a license to
  operate, and revoking the license; read from a scanned copy at austlii.edu.au, so the lesson does not quote it.
- Colin Scott, "The regulatory state and beyond", in Peter Drahos (ed.), Regulatory Theory, ANU Press, 2017, page 272:
  "a regulator with the capacity to escalate to more stringent sanctions will be better able to 'speak softly'".
  Page 271: high sanctions "might go as far as removing regulatees from the market" by taking their license away,
  "where they lacked either the will or the capacity to comply."
- Dorothy Thornton, Neil A. Gunningham and Robert A. Kagan, "General Deterrence and Corporate Environmental Behavior",
  Law and Policy 27(2) (2005), page 262: officials "deal with most detected violations at the bottom of the "pyramid of
  sanctions"".
- George J. Stigler, "The Theory of Economic Regulation", The Bell Journal of Economics and Management Science 2(1)
  (1971): 3-21, page 3: "A central thesis of this paper is that, as a rule, regulation is acquired by the industry and
  is designed and operated primarily for its benefit." Christopher Carrigan and Cary Coglianese, page 287: Stigler
  "never used the phrase "regulatory capture"" in that article.
- Ian Ayres and John Braithwaite, "Tripartism: Regulatory Capture and Empowerment", Law and Social Inquiry 16(3)
  (1991): 435-496, read at ianayres.yale.edu. Page 435: "The features of regulatory encounters that foster the
  evolution of cooperation often also encourage the evolution of capture and corruption." Page 449: "In a sense
  capture is achieved as the lobbying causes the regulators to care about different things."
- Oversight of A.I.: Rules for Artificial Intelligence, hearing of the Subcommittee on Privacy, Technology, and the Law
  of the Committee on the Judiciary, United States Senate, 16 May 2023, S. Hrg. 118-037, read at govinfo.gov. Sam
  Altman: "I would form a new agency that licenses any effort above a certain scale of capabilities and can take that
  license away and ensure compliance with safety standards." Gary Marcus: "The other obvious peril is regulatory
  capture."
- Gillian K. Hadfield and Jack Clark, "Regulatory Markets: The Future of AI Governance", Jurimetrics 65 (Winter 2026):
  195-240, read as arXiv 2304.04914 version 5 of 3 February 2026; first a preprint in December 2019 (arXiv
  2001.00078). Page 195: "We propose a solution: regulatory markets, in which governments require the targets of
  regulation to purchase regulatory services from a government-licensed private regulator." Page 197: "Governments
  license and audit private regulators, evaluating their regulatory services against the required outcomes". Page
  226: "Targets must choose a regulator, but they have the capacity to choose, and switch, regulators." Page 227:
  "Regulators that fail to pass the tests set by governments would risk having their licenses suspended, conditioned,
  or revoked." Page 237: "This creates a risk that private regulators, which are trying to sell their services to AI
  companies, will collaborate with those companies to cheat on government goals."
- Garante per la protezione dei dati personali, press releases in English at garanteprivacy.it: 31 March 2023 (doc
  9870847): "The Italian SA imposed an immediate temporary limitation on the processing of Italian users' data by
  OpenAI", with "a fine of up to EUR 20 million or 4% of the total worldwide annual turnover" possible; 12 April 2023
  (doc 9874751): "30 April set as deadline for compliance", after which "ChatGPT will be available once again from
  Italy"; 28 April 2023 (doc 9881490): "OpenAI reinstated access to ChatGPT for Italian users."; 20 December 2024 (doc
  10085432): "The Data Protection Authority imposed a fine of EUR 15 million on OpenAI, which was also calculated
  taking into account the company's cooperative attitude." The same page notes that judgment No. 4153/2026 of the
  Court of Rome, "published on 18 March 2026, upheld the appeal lodged against the Authority's decision".
The regulator, the firms, the months, the costs of the steps, the gains, the rules and what they are worth are made up
by the course. Everything that comes from the learner's code and goes into a picture is shown as fixed labels, numbers
the course formats, or passed through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-regulation-theory"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def respond(responses, top):
    level = 0
    levels = []
    for response in responses:
        levels.append(level)
        if response == "refuse" and level < top:
            level = level + 1
        elif response == "cooperate" and level > 0:
            level = level - 1
    return levels


def escalate(gain, sanctions):
    level = 0
    while level < len(sanctions) and sanctions[level] < gain:
        level = level + 1
    if level == len(sanctions):
        return None
    return level


def choose(firms, public, weight):
    best = None
    best_score = -1
    for name in firms:
        score = weight * firms[name] + public[name]
        if score > best_score:
            best = name
            best_score = score
    return best


# The example pyramid of Ayres and Braithwaite, from the base up, and a made-up regulator that climbs it.
LEVELS = ["persuasion", "warning letter", "civil penalty", "criminal penalty", "license suspension",
          "license revocation"]
TOP = 5   # the highest step: len(LEVELS) - 1
# What a made-up firm X does in ten months when the regulator asks it to repair a broken rule, and a made-up firm Y
# that refuses every month.
RESPONSES = ["refuse", "refuse", "cooperate", "refuse", "refuse", "refuse", "cooperate", "cooperate", "cooperate",
             "cooperate"]
ALWAYS = ["refuse"] * 8
# What each step costs a firm each year, and what breaking the rule is worth each year to five made-up firms, in
# thousands of euros.
SANCTIONS = [0, 5, 50, 500, 2000, 10000]
GAINS = {"A": 0, "B": 5, "C": 30, "D": 800, "E": 20000}
# Four made-up rules a regulator can pick, and what each one is worth each year to the firms and to the public, in
# millions of euros.
FIRMS = {"strict": 1, "audits": 4, "light": 7, "none": 10}
PUBLIC = {"strict": 10, "audits": 9, "light": 5, "none": 0}
WEIGHTS = [0.25 * k for k in range(13)]   # the weights of the picture of choose, from 0 to 3
CAPTURED = 2   # a regulator for whom a euro for the firms counts twice


def switches() -> list:
    """The weights in WEIGHTS at which the choice of the regulator changes, with the rule it picks from there on."""
    out, before = [], None
    for w in WEIGHTS:
        now = choose(FIRMS, PUBLIC, w)
        if now != before:
            out.append((w, now))
            before = now
    return out


def numbers() -> dict:
    """The numbers the lesson's text names."""
    return {
        "levels": respond(RESPONSES, TOP),
        "always": respond(ALWAYS, TOP),
        "gives_in": {firm: escalate(gain, SANCTIONS) for firm, gain in GAINS.items()},
        "neutral": choose(FIRMS, PUBLIC, 1),
        "captured": choose(FIRMS, PUBLIC, CAPTURED),
        "scores": {name: FIRMS[name] + PUBLIC[name] for name in FIRMS},
        "switches": switches(),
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
        "title": "A pyramid of sanctions",
        "caption": "the example pyramid of Ayres and Braithwaite, from the base up",
        "levels": ["persuasion", "warning letter", "civil penalty", "criminal penalty", "license suspension",
                   "license revocation"],
        "up": ("the firm refuses:", "one step up"),
        "down": ("the firm cooperates:", "one step down"),
        "base": "wider steps are used more often: most cases stay at the base",
        "alt": "A pyramid of six steps, wide at the base and narrow at the top: persuasion, a warning letter, a civil "
               "penalty, a criminal penalty, license suspension and, at the top, license revocation. Beside it, an "
               "arrow up for a firm that refuses, one step up, and an arrow down for a firm that cooperates, one step "
               "down. Wider steps are used more often: most cases stay at the base.",
    },
    "nl": {
        "title": "Een piramide van sancties",
        "caption": "de voorbeeldpiramide van Ayres en Braithwaite, van onder naar boven",
        "levels": ["overtuigen", "waarschuwingsbrief", "bestuurlijke boete", "strafrechtelijke sanctie",
                   "schorsing vergunning", "intrekking vergunning"],
        "up": ("het bedrijf weigert:", "één trede omhoog"),
        "down": ("het bedrijf werkt mee:", "één trede omlaag"),
        "base": "bredere treden worden vaker gebruikt: de meeste zaken blijven onderaan",
        "alt": "Een piramide van zes treden, breed onderaan en smal bovenaan: overtuigen, een waarschuwingsbrief, een "
               "bestuurlijke boete, een strafrechtelijke sanctie, schorsing van de vergunning en, bovenaan, intrekking "
               "van de vergunning. Ernaast een pijl omhoog voor een bedrijf dat weigert, één trede omhoog, en een pijl "
               "omlaag voor een bedrijf dat meewerkt, één trede omlaag. Bredere treden worden vaker gebruikt: de "
               "meeste zaken blijven onderaan.",
    },
}

_PX, _PBASE, _PSTEP, _PH, _PY = 113.0, 210.0, 24.0, 17.0, 134.0   # center, base width, shrink per step, step height, bottom


def _step_box(i: int) -> tuple:
    """x, y, width and height of step i of the pyramid of the idea, 0 at the base."""
    w = _PBASE - _PSTEP * i
    return _PX - w / 2, _PY - _PH * (i + 1), w, _PH


def _arrow(x: float, y1: float, y2: float, color: str) -> list:
    """A line from y1 to y2 with a head at y2."""
    d = 4.0 if y2 > y1 else -4.0
    head = f"{x - 3:.1f},{y2 - d:.1f} {x + 3:.1f},{y2 - d:.1f} {x:.1f},{y2:.1f}"
    return [_line(x, y1, x, y2 - d, color, 1.1), f'<polygon points="{head}" style="fill:{color}"/>']


def idea_picture(lang: str) -> str:
    """The enforcement pyramid with an arrow up for refusing and an arrow down for cooperating: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2)]
    for i, label in enumerate(w["levels"]):
        x, y, width, height = _step_box(i)
        parts += [_rect(x, y, width, height, "var(--ea-page)", ink2, rx=1.5),
                  _t(_PX, y + 11, label, 5.8, 600 if i == 0 else 500, ink, "middle")]
    top = _PY - _PH * len(w["levels"])
    parts += _arrow(236, _PY - 4, top + 4, ink2) + _arrow(248, top + 4, _PY - 4, ink2)
    parts += [_t(256, top + 10, w["up"][0], 5.6, 700, ink), _t(256, top + 19, w["up"][1], 5.6, 500, ink2),
              _t(256, _PY - 13, w["down"][0], 5.6, 700, ink), _t(256, _PY - 4, w["down"][1], 5.6, 500, ink2)]
    parts.append(_t(8, _PY + 13, w["base"], 5.8, 500, ink3))
    return _svg(_PY + 20, w["alt"], parts)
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
        "respond": {
            "title": "Your respond() for two firms",
            "intro": "The step at which the regulator stands in each month, by your `respond`, for the made-up firm X "
                     "in ten months and the made-up firm Y, which refuses every month. Under each month is what the "
                     "firm does: R for refuses, C for cooperates.",
            "none": "Your `respond` does not give a list of steps for each firm yet, so there is nothing to draw.",
            "right": "Right: firm X refuses five times in six months and takes the regulator up to the license "
                     "suspension; then each month of cooperation brings it one step down, to the warning letter in "
                     "month 10. Firm Y refuses every month, reaches the top, license revocation, and stays there. What "
                     "would a regulator that never steps down teach a firm?",
            "no_top": "Your firm Y takes the regulator past the top, to steps that do not exist: your `respond` goes "
                      "up whenever the firm refuses. Where should the regulator stop?",
            "off": "Some of your dots differ from the course's, drawn in the color of a mistake beside a dashed line "
                   "where the course puts them. Does your `respond` go one step up only when the firm refuses and the "
                   "regulator is below the top?",
            "elsewhere": "Right for firms X and Y, but not on the other cases of the check. What does the check say?",
        },
        "escalate": {
            "title": "Your escalate() for five firms",
            "intro": "What each step of the pyramid costs a firm, in thousands of euros a year, and what breaking the "
                     "rule gains each of five made-up firms. The framed box is the step at which the firm gives in by "
                     "your `escalate`, and the shaded boxes are the steps it passes first; the last box, with a "
                     "dash, stands for no step at all.",
            "none": "Your `escalate` does not give a step or `None` for each firm yet, so there is nothing to draw.",
            "right": "Right: firm A gives in at persuasion, and firm B at the warning letter, which costs it exactly "
                     "what breaking the rule gains. Firm C gives in at the civil penalty and firm D at the license "
                     "suspension. Firm E gains more than any step costs it, so no threat works: only the top step, "
                     "which takes its license away, stops it. What would a pyramid without that top step do?",
            "tie": "Your `escalate` goes one step further when a step costs a firm exactly what it gains: firm A ends "
                   "at the warning letter and firm B at the civil penalty. Does a firm break a rule that gains it "
                   "nothing?",
            "off": "Some of your steps differ from the course's, drawn in the color of a mistake, with a dashed box "
                   "where the course puts them. Does your `escalate` stop at the first step that costs the firm at "
                   "least what it gains?",
            "elsewhere": "Right for the five firms, but not on the other cases of the check. What does the check say?",
        },
        "choose": {
            "title": "Your choose() at thirteen weights",
            "intro": "The rule that the regulator picks by your `choose`, as a dot, at weights from 0 to 3: how much "
                     "a euro for the firms counts against a euro for the public. Beside each rule is what it is worth "
                     "to the firms and to the public, in millions of euros a year.",
            "none": "Your `choose` does not give one of the four rules at each weight yet, so there is nothing to "
                    "draw.",
            "right": "Right: a regulator that weighs the firms and the public the same picks `audits`, worth 4 to "
                     "the firms and 9 to the public. From a weight of 1.5, it picks `light`, and from 1.75, `none`, no "
                     "rule at all, worth nothing to the public. Nobody had to pay a bribe: the firms only had to count "
                     "a little more. Who could notice such a shift?",
            "ignores": "Your `choose` picks the same rule at every weight: it does not use `weight`. What changes when "
                       "the firms count twice?",
            "off": "Some of your dots differ from the course's, drawn in the color of a mistake, with a dashed ring "
                   "where the course puts them. Does your `choose` score a rule as the weight times its worth to the "
                   "firms, plus its worth to the public?",
            "elsewhere": "Right for the four rules, but not on the other cases of the check. What does the check say?",
        },
        "yours": {"respond": "your respond()", "escalate": "your escalate()", "choose": "your choose()"},
        "firms": {"X": "firm X", "Y": "firm Y, which refuses every month"},
        "letters": {"refuse": "R", "cooperate": "C"},
        "past": "past the top",
        "heads": ("firm", "gain", "what each step costs the firm", "gives in at"),
        "never": "no step",
        "gives": "your escalate() gives {rows}",
        "rule": "firms {f} · public {p}",
        "weight": "weight: what a euro for the firms counts",
        "neutral": "firms and public count the same",
        "at": "at weight {w}: {r}",
        "alt_respond": "your respond gives, for firm X: {x}; for firm Y: {y}",
        "alt_escalate": "your escalate gives, for firms A to E: {rows}",
        "alt_choose": "your choose gives, at weights from 0 to 3: {rows}",
    },
    "nl": {
        "respond": {
            "title": "Je respond() voor twee bedrijven",
            "intro": "De trede waarop de toezichthouder elke maand staat, volgens je `respond`, voor het verzonnen "
                     "bedrijf X in tien maanden en het verzonnen bedrijf Y, dat elke maand weigert. Onder elke maand "
                     "staat wat het bedrijf doet: W voor weigert, M voor werkt mee.",
            "none": "Je `respond` geeft nog geen lijst met treden voor elk bedrijf, dus er is niets te tekenen.",
            "right": "Goed: bedrijf X weigert vijf keer in zes maanden en brengt de toezichthouder tot de schorsing "
                     "van de vergunning; daarna brengt elke maand van meewerken de toezichthouder één trede omlaag, "
                     "tot de waarschuwingsbrief in maand 10. Bedrijf Y weigert elke maand, bereikt de top, intrekking "
                     "van de vergunning, en blijft daar. Wat leert een toezichthouder die nooit omlaag gaat een "
                     "bedrijf?",
            "no_top": "Je bedrijf Y brengt de toezichthouder voorbij de top, naar treden die niet bestaan: je "
                      "`respond` gaat omhoog zodra het bedrijf weigert. Waar moet de toezichthouder stoppen?",
            "off": "Sommige stippen wijken af van de course: getekend in de kleur van een fout, naast een gestreepte "
                   "lijn waar de course de stippen zet. Gaat je `respond` alleen een trede omhoog als het bedrijf "
                   "weigert en de toezichthouder onder de top staat?",
            "elsewhere": "Goed voor bedrijf X en Y, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "escalate": {
            "title": "Je escalate() voor vijf bedrijven",
            "intro": "Wat elke trede van de piramide een bedrijf kost, in duizenden euro per jaar, en wat het "
                     "overtreden van de regel elk van vijf verzonnen bedrijven oplevert. Het omlijnde vak is de trede "
                     "waarop het bedrijf toegeeft volgens je `escalate`, en de grijze vakken zijn de treden die het "
                     "bedrijf eerst passeert; het laatste vak, met een streepje, staat voor geen enkele trede.",
            "none": "Je `escalate` geeft nog geen trede of `None` voor elk bedrijf, dus er is niets te tekenen.",
            "right": "Goed: bedrijf A geeft toe bij overtuigen, en bedrijf B bij de waarschuwingsbrief: deze brief "
                     "kost precies evenveel als het overtreden van de regel oplevert. Bedrijf C geeft toe bij de "
                     "bestuurlijke boete en bedrijf D bij de schorsing van de vergunning. Bedrijf E wint meer dan elke "
                     "trede kost, dus geen dreiging werkt: alleen de bovenste trede houdt bedrijf E tegen, door de "
                     "vergunning af te pakken. Wat doet een piramide zonder deze bovenste trede?",
            "tie": "Je `escalate` gaat een trede verder als een trede een bedrijf precies kost wat het overtreden "
                   "oplevert: bedrijf A eindigt bij de waarschuwingsbrief en bedrijf B bij de bestuurlijke boete. "
                   "Overtreedt een bedrijf een regel als het niets oplevert?",
            "off": "Sommige treden wijken af van de course: getekend in de kleur van een fout, met een gestreept vak "
                   "waar de course de trede zet. Stopt je `escalate` bij de eerste trede die het bedrijf minstens "
                   "kost wat het overtreden oplevert?",
            "elsewhere": "Goed voor de vijf bedrijven, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "choose": {
            "title": "Je choose() bij dertien waarden van weight",
            "intro": "De regel die de toezichthouder kiest volgens je `choose`, als een stip, bij een `weight` van 0 "
                     "tot 3: hoeveel een euro voor de bedrijven telt tegenover een euro voor het publiek. Naast elke "
                     "regel staat wat de regel waard is voor de bedrijven en voor het publiek, in miljoenen euro per "
                     "jaar.",
            "none": "Je `choose` geeft nog niet bij elke `weight` een van de vier regels, dus er is niets te "
                    "tekenen.",
            "right": "Goed: laat een toezichthouder de bedrijven en het publiek even zwaar tellen, dan kiest de "
                     "toezichthouder `audits`, 4 waard voor de bedrijven en 9 voor het publiek. Vanaf een `weight` van "
                     "1,5 kiest de toezichthouder `light`, en vanaf 1,75 `none`, helemaal geen regel, niets waard voor "
                     "het publiek. Niemand hoefde steekpenningen te betalen: de bedrijven hoefden slechts iets zwaarder "
                     "te tellen. Wie kan zo'n verschuiving opmerken?",
            "ignores": "Je `choose` kiest bij elke `weight` dezelfde regel: je functie gebruikt `weight` niet. Wat "
                       "verandert er als de bedrijven twee keer zo zwaar tellen?",
            "off": "Sommige stippen wijken af van de course: getekend in de kleur van een fout, met een gestreepte "
                   "ring waar de course de stip zet. Geeft je `choose` een regel als score de `weight` maal de waarde "
                   "voor de bedrijven, plus de waarde voor het publiek?",
            "elsewhere": "Goed voor de vier regels, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "yours": {"respond": "je respond()", "escalate": "je escalate()", "choose": "je choose()"},
        "firms": {"X": "bedrijf X", "Y": "bedrijf Y, dat elke maand weigert"},
        "letters": {"refuse": "W", "cooperate": "M"},
        "past": "voorbij de top",
        "heads": ("bedrijf", "winst", "wat elke trede het bedrijf kost", "geeft toe bij"),
        "never": "geen trede",
        "gives": "je escalate() geeft {rows}",
        "rule": "bedrijven {f} · publiek {p}",
        "weight": "weight: wat een euro voor de bedrijven telt",
        "neutral": "bedrijven en publiek even zwaar",
        "at": "bij weight {w}: {r}",
        "alt_respond": "je respond geeft, voor bedrijf X: {x}; voor bedrijf Y: {y}",
        "alt_escalate": "je escalate geeft, voor bedrijf A tot E: {rows}",
        "alt_choose": "je choose geeft, bij een weight van 0 tot 3: {rows}",
    },
}


_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _num(x: float, lang: str, digits: int = 2) -> str:
    """x with at most `digits` decimals, without trailing zeros, in the language's notation."""
    out = f"{x:.{digits}f}".rstrip("0").rstrip(".") if digits else f"{x:.0f}"
    return out.replace(".", ",") if lang == "nl" else out


def _is_number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _is_step(v) -> bool:
    """True for a whole number, the kind of value respond and escalate give for a step."""
    return isinstance(v, int) and not isinstance(v, bool)


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _like(got, args: list, make) -> bool:
    """True when got is what make gives on each of args."""
    return check.same_value(got, [make(*copy.deepcopy(a)) for a in args])


def _shown_value(v, lang: str) -> str:
    """A value the learner's function gave, as the alt text and the pictures write it."""
    if v is None:
        return "None"
    if _is_number(v):
        return _num(v, lang)
    return html.escape(repr(v))


_RX0, _RSTEP, _RROW = 100.0, 22.0, 8.0   # where the months of respond() start, the space per month and per step


def _respond_panel(y0: float, label: str, responses: list, got: list, want: list, words_: dict, levels: list) -> list:
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    rows = TOP + 1   # the steps of the pyramid, and one row above them for a step that does not exist
    parts = [_t(8, y0 + 8, label, 6.0, 700, ink)]

    def y(level):
        return y0 + 16 + _RROW * (rows - min(max(level, 0), rows))

    for r in range(TOP + 1):
        parts += [_line(_RX0 - 6, y(r), 322, y(r), "var(--ea-line)", 0.5),
                  _t(_RX0 - 10, y(r) + 2, levels[r], 5.0, 500, ink2, "end")]
    if any(v > TOP for v in got):
        parts.append(_t(_RX0 - 10, y(rows) + 2, words_["past"], 5.0, 600, loss, "end"))
    xs = [_RX0 + _RSTEP * m for m in range(len(responses))]
    if off:
        points = " ".join(f"{x:.1f},{y(v):.1f}" for x, v in zip(xs, want))
        parts.append(f'<polyline points="{points}" style="fill:none;stroke:{ink};stroke-width:1;'
                     f'stroke-dasharray:2 1.5"/>')
    points = " ".join(f"{x:.1f},{y(v):.1f}" for x, v in zip(xs, got))
    parts.append(f'<polyline points="{points}" style="fill:none;stroke:{loss if off else pred};stroke-width:1.2"/>')
    for x, v, w in zip(xs, got, want):
        parts.append(f'<circle cx="{x:.1f}" cy="{y(v):.1f}" r="2.2" style="fill:{pred if v == w else loss}"/>')
    for x, response in zip(xs, responses):
        parts.append(_t(x, y(0) + 10, words_["letters"][response], 5.4, 600, ink2, "middle", _MONO))
    return parts


def respond_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["respond"]
    fn = _fn(seen)
    args = [(list(RESPONSES), TOP), (list(ALWAYS), TOP)]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if (type(got) is not list or len(got) != len(args)
            or not all(isinstance(g, list) and len(g) == len(a[0]) and all(_is_step(v) for v in g)
                       for g, a in zip(got, args))):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [respond(*a) for a in args]
    off = got != want
    levels = IDEA_TEXT[lang]["levels"]
    parts = [_t(322, 10, words_["yours"]["respond"], 6.3, 700, _COLORS[1] if off else _COLORS[0], "end")]
    panel = 16 + _RROW * (TOP + 1) + 16
    parts += _respond_panel(14, words_["firms"]["X"], RESPONSES, got[0], want[0], words_, levels)
    parts += _respond_panel(14 + panel, words_["firms"]["Y"], ALWAYS, got[1], want[1], words_, levels)

    def no_top(responses, top):
        return respond(responses, 10 ** 6)

    note = (_note(w["no_top"], _LOSS_UI) if off and _like(got, args, no_top) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, respond) else _note(w["right"]))
    alt = words_["alt_respond"].format(x=", ".join(str(v) for v in got[0]), y=", ".join(str(v) for v in got[1]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(14 + 2 * panel, alt, parts) + note, alt=w["title"])


_EX0, _EW, _EH = 64.0, 26.0, 14.0   # where the boxes of escalate() start, the space per box and its height


def escalate_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["escalate"]
    fn = _fn(seen)
    args = [(gain, list(SANCTIONS)) for gain in GAINS.values()]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not all(g is None or _is_step(g) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [escalate(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    levels = IDEA_TEXT[lang]["levels"]
    heads = words_["heads"]
    parts = [_t(322, 10, words_["yours"]["escalate"], 6.3, 700, loss if off else pred, "end"),
             _t(8, 26, heads[0], 5.4, 600, ink2), _t(56, 26, heads[1], 5.4, 600, ink2, "end"),
             _t(_EX0, 26, heads[2], 5.4, 600, ink2), _t(250, 26, heads[3], 5.4, 600, ink2)]
    top, row = 30.0, 20.0
    for i, (firm, gain) in enumerate(GAINS.items()):
        y = top + row * i
        mine, right_ = got[i], want[i]
        same = mine == right_
        parts += [_t(8, y + 10, firm, 6.4, 700, ink), _t(56, y + 10, str(gain), 5.6, 500, ink2, "end", _MONO)]
        # a box for each step, and a last one for no step at all, where escalate gives None
        mine_box = len(SANCTIONS) if mine is None else mine
        right_box = len(SANCTIONS) if right_ is None else right_
        for j, cost in enumerate(SANCTIONS + [None]):
            x = _EX0 + _EW * j
            if mine_box == j:
                parts.append(_rect(x, y, _EW - 3, _EH, "var(--ea-pred-wash)" if same else "var(--ea-loss-wash)",
                                   pred if same else loss, rx=2))
            else:
                parts.append(_rect(x, y, _EW - 3, _EH, "var(--ea-line)" if j < mine_box else "var(--ea-page)",
                                   "var(--ea-line)", rx=2))
            if not same and right_box == j:
                parts.append(_rect(x - 1.5, y - 1.5, _EW, _EH + 3, "none", ink, "2 1.5", rx=2.5))
            parts.append(_t(x + (_EW - 3) / 2, y + 9.5, "–" if cost is None else str(cost), 5.0, 500,
                            ink if j <= mine_box else ink2, "middle", _MONO))
        if mine is not None and 0 <= mine < len(levels):
            label = levels[mine]
        elif mine is None:
            label = words_["never"]
        else:
            label = str(mine)
        parts.append(_t(250, y + 10, label, 5.6, 700, pred if same else loss))
    y = top + row * len(GAINS) + 6
    parts.append(_t(8, y, words_["gives"].format(rows=", ".join(_shown_value(g, lang) for g in got)), 6.0, 700,
                    loss if off else pred))

    def tie(gain, sanctions):
        level = 0
        while level < len(sanctions) and sanctions[level] <= gain:
            level = level + 1
        return None if level == len(sanctions) else level

    note = (_note(w["tie"], _LOSS_UI) if off and _like(got, args, tie) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, escalate) else _note(w["right"]))
    alt = words_["alt_escalate"].format(rows=", ".join(_shown_value(g, lang) for g in got))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_WX0, _WX1 = 104.0, 314.0   # where the weights 0 and 3 of choose() sit


def _wx(weight: float) -> float:
    return _WX0 + (_WX1 - _WX0) * weight / 3


def choose_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["choose"]
    fn = _fn(seen)
    args = [(dict(FIRMS), dict(PUBLIC), weight) for weight in WEIGHTS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not all(isinstance(g, str) and g in FIRMS for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [choose(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    names = list(FIRMS)
    parts = [_t(322, 10, words_["yours"]["choose"], 6.3, 700, loss if off else pred, "end")]
    top, row = 26.0, 20.0

    def y(name):
        return top + row * names.index(name) + 8

    neutral = _wx(1)
    parts += [_line(neutral, top - 2, neutral, top + row * len(names), ink3, 0.6),
              _t(neutral + 3, top + 2, words_["neutral"], 5.2, 500, ink2)]
    for name in names:
        parts += [_line(_WX0 - 4, y(name), _WX1 + 4, y(name), "var(--ea-line)", 0.5),
                  _t(8, y(name) - 1, name, 6.0, 700, ink, font=_MONO),
                  _t(8, y(name) + 7, words_["rule"].format(f=FIRMS[name], p=PUBLIC[name]), 5.0, 500, ink2)]
    for weight, mine, right_ in zip(WEIGHTS, got, want):
        x = _wx(weight)
        if mine != right_:
            parts.append(f'<circle cx="{x:.1f}" cy="{y(right_):.1f}" r="3.4" style="fill:none;stroke:{ink};'
                         f'stroke-width:0.9;stroke-dasharray:2 1.5"/>')
        parts.append(f'<circle cx="{x:.1f}" cy="{y(mine):.1f}" r="2.4" '
                     f'style="fill:{pred if mine == right_ else loss}"/>')
    base = top + row * len(names) + 4
    for weight in (0, 1, 2, 3):
        parts.append(_t(_wx(weight), base + 6, str(weight), 5.2, 500, ink2, "middle"))
    parts.append(_t(_WX1, base + 15, words_["weight"], 5.2, 500, ink2, "end"))
    y_at = base + 28
    at_one, at_two = got[WEIGHTS.index(1)], got[WEIGHTS.index(CAPTURED)]
    parts += [_t(8, y_at, words_["at"].format(w="1", r=at_one), 6.2, 700,
                 pred if at_one == want[WEIGHTS.index(1)] else loss),
              _t(170, y_at, words_["at"].format(w="2", r=at_two), 6.2, 700,
                 pred if at_two == want[WEIGHTS.index(CAPTURED)] else loss)]

    def ignores(firms, public, weight):
        return choose(firms, public, 1)

    note = (_note(w["ignores"], _LOSS_UI) if off and _like(got, args, ignores) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, choose) else _note(w["right"]))
    alt = words_["alt_choose"].format(rows=", ".join(got))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y_at + 8, alt, parts) + note, alt=w["title"])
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

# exercise 1: respond, the step at which the regulator stands in each month
def _re(fill: str) -> str:
    return ("def respond(responses, top):\n    level = 0\n    levels = []\n    for response in responses:\n"
            f"        levels.append(level)\n        if {fill}:\n            level = level + 1\n"
            '        elif response == "cooperate" and level > 0:\n            level = level - 1\n    return levels\n')


_RE_START = _re("...")
_RE = _re('response == "refuse" and level < top')
_RE_NO_TOP = _re('response == "refuse"')
_RE_FLIPPED = _re('response == "cooperate" and level < top')
_RE_OR = _re('response == "refuse" or level < top')
_RE_QUOTES = _re("response == refuse and level < top")


# exercise 2: escalate, the step at which a firm that weighs only money gives in
_ES_TAIL = "    if level == len(sanctions):\n        return None\n    return level\n"


def _es(fill: str) -> str:
    return f"def escalate(gain, sanctions):\n    level = 0\n    while {fill}:\n        level = level + 1\n" + _ES_TAIL


_ES_START = _es("...")
_ES = _es("level < len(sanctions) and sanctions[level] < gain")
_ES_TIE = _es("level < len(sanctions) and sanctions[level] <= gain")
_ES_FLIPPED = _es("level < len(sanctions) and sanctions[level] > gain")
_ES_LAST = _es("level < len(sanctions) - 1 and sanctions[level] < gain")
_ES_PAST = _es("sanctions[level] < gain")


# exercise 3: choose, the rule a regulator picks when a euro for the firms counts weight times
def _ch(fill: str) -> str:
    return ("def choose(firms, public, weight):\n    best = None\n    best_score = -1\n    for name in firms:\n"
            f"        score = {fill}\n        if score > best_score:\n            best = name\n"
            "            best_score = score\n    return best\n")


_CH_START = _ch("...")
_CH = _ch("weight * firms[name] + public[name]")
_CH_IGNORES = _ch("firms[name] + public[name]")
_CH_FIRMS = _ch("weight * firms[name]")
_CH_PUBLIC = _ch("public[name]")
_CH_MINUS = _ch("weight * firms[name] - public[name]")
_CH_DICT = _ch("weight * firms + public[name]")

# In the visible cases of respond, no firm reaches the top, so that a function that goes up at every refusal gives the
# same; the hidden cases have firm Y, which refuses every month, and low tops.
# In the visible cases of escalate, no step costs exactly what the firm gains, so that a function that goes on when a
# step costs exactly the gain gives the same; the hidden cases have firms A and B, for which a step costs exactly that.
# In the visible cases of choose, the weight is 1, so that a function that leaves out the weight gives the same; the
# hidden cases have the four rules of the course at the weights 0, 1.5 and 2.


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _unquoted(e: BaseException) -> bool:
    """A NameError from a word without quotes: `response == refuse`."""
    return isinstance(e, NameError) and ("'refuse'" in str(e) or "'cooperate'" in str(e))


def _past_top(e: BaseException) -> bool:
    """An IndexError from looking up a step past the top: `sanctions[level]` with no `level < len(sanctions)` first."""
    return isinstance(e, IndexError)


def _dict_times(e: BaseException) -> bool:
    """A TypeError from multiplying a whole dictionary: `weight * firms`."""
    return isinstance(e, TypeError) and "'dict'" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "respond": FunctionBox(
        name="respond",
        function="respond",
        start=_RE_START,
        solution=_RE,
        visible=[(["refuse", "refuse", "cooperate"], 5), (["cooperate", "refuse"], 5),
                 (["refuse", "cooperate", "cooperate"], 5)],
        hidden=[(list(RESPONSES), TOP), (list(ALWAYS), TOP), (["refuse"] * 4, 2), ([], 5), (["cooperate"] * 3, 5),
                (["refuse"] * 3, 1)],
        first=[_DOTS],
        picture=respond_picture,
        mistakes=[
            Mistake("flipped", wrong=_RE_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your regulator goes up when the firm "
                       "cooperates. Which response should bring a heavier step?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je toezichthouder gaat omhoog als het "
                       "bedrijf meewerkt. Bij welke reactie hoort een zwaardere trede?"),
            Mistake("or", wrong=_RE_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, your regulator goes up every "
                       "month while it is below the top, even when the firm cooperates. Which two things must both "
                       "hold before the regulator goes up?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` gaat je toezichthouder elke maand "
                       "omhoog zolang de toezichthouder onder de top staat, ook als het bedrijf meewerkt. Welke twee "
                       "dingen moeten allebei gelden voordat de toezichthouder omhoog gaat?"),
            Mistake("quotes", error=_unquoted,
                    en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads a word "
                       "like `refuse` as a name, and your function has no such name. How do you write a piece of text "
                       "in Python?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python een "
                       "woord als `refuse` als een naam, en zo'n naam bestaat niet in je functie. Hoe schrijf je een "
                       "stuk tekst in Python?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for one step up: the firm refuses, and the "
                            "regulator is below the top.",
                      "nl": "Vervang de `...` door de voorwaarde voor één trede omhoog: het bedrijf weigert, en de "
                            "toezichthouder staat onder de top."},
            "arguments": _args_text("responses, top", {"en": "a list of responses and a number",
                                                       "nl": "een lijst met reacties en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your regulator go one step up "
                            "only when `response` is `\"refuse\"` and `level` is below `top`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Gaat je toezichthouder alleen een "
                            "trede omhoog als `response` gelijk is aan `\"refuse\"` en `level` onder `top` ligt?"},
            "almost": {"en": "Right for the cases the check shows first, in which no firm reaches the top. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. What should the regulator do at the "
                             "top when the firm refuses again?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen bedrijf de top "
                             "bereikt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat moet de "
                             "toezichthouder op de top doen als het bedrijf opnieuw weigert?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how high does firm X take the regulator, and "
                              "where does firm Y end up?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe hoog brengt bedrijf X de "
                              "toezichthouder, en waar komt bedrijf Y uit?"},
        },
    ),
    "escalate": FunctionBox(
        name="escalate",
        function="escalate",
        start=_ES_START,
        solution=_ES,
        visible=[(5, [0, 2, 10]), (1, [0, 2, 10]), (50, [0, 10, 20])],
        hidden=[(gain, list(SANCTIONS)) for gain in GAINS.values()] + [(10, [0, 10, 100]), (3, [5]), (7, [])],
        first=[_DOTS],
        picture=escalate_picture,
        mistakes=[
            Mistake("flipped", wrong=_ES_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your regulator goes up only while a step "
                       "costs the firm more than it gains, so it stops at the first step that is too light to work. "
                       "When should the regulator go one step higher?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je toezichthouder gaat alleen omhoog "
                       "zolang een trede het bedrijf meer kost dan het overtreden oplevert, en stopt zo bij de eerste "
                       "trede die te licht is om te werken. Wanneer moet de toezichthouder een trede hoger gaan?"),
            Mistake("last", wrong=_ES_LAST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your loop stops at the top step without "
                       "looking at what it costs, so it gives the top step where no step makes the firm give in. "
                       "Up to which value of `level` should the loop look at `sanctions[level]`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je loop stopt bij de bovenste trede zonder "
                       "te kijken wat deze trede kost, en geeft zo de bovenste trede, ook als geen trede het bedrijf "
                       "laat toegeven. Tot welke waarde van `level` moet de loop naar `sanctions[level]` kijken?"),
            Mistake("past", error=_past_top,
                    en="With `{call}`, your function stops with an `IndexError`: it looks up `sanctions[level]` when "
                       "`level` is already past the top. Python reads `and` from left to right and stops at the first "
                       "part that is `False`; which part must come first?",
                    nl="Met `{call}` stopt je functie met een `IndexError`: je functie zoekt `sanctions[level]` op "
                       "terwijl `level` al voorbij de top is. Python leest `and` van links naar rechts en stopt bij "
                       "het eerste deel dat `False` is; welk deel moet vooraan staan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition to go one step up: there is a step left, and it "
                            "costs the firm less than it gains.",
                      "nl": "Vervang de `...` door de voorwaarde om één trede omhoog te gaan: er is nog een trede "
                            "over, en deze trede kost het bedrijf minder dan het overtreden oplevert."},
            "arguments": _args_text("gain, sanctions", {"en": "a number and a list of numbers",
                                                        "nl": "een getal en een lijst met getallen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your loop go on only while "
                            "`level` is below `len(sanctions)` and `sanctions[level]` is less than `gain`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Gaat je loop alleen door zolang "
                            "`level` onder `len(sanctions)` ligt en `sanctions[level]` kleiner is dan `gain`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no step costs exactly what the firm "
                             "gains. But `{call}` gives `{got}`, and it should give `{want}`. Does a firm go on "
                             "breaking a rule when a step costs it exactly what it gains?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen trede precies kost "
                             "wat het overtreden oplevert. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. "
                             "Blijft een bedrijf een regel overtreden als een trede precies kost wat het overtreden "
                             "oplevert?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: at which step does each firm give in, and "
                              "which firm gives in at no step?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke trede geeft elk bedrijf toe, en "
                              "welk bedrijf bij geen enkele trede?"},
        },
    ),
    "choose": FunctionBox(
        name="choose",
        function="choose",
        start=_CH_START,
        solution=_CH,
        visible=[({"strict": 1, "light": 5}, {"strict": 8, "light": 2}, 1),
                 ({"strict": 2, "audits": 3, "none": 9}, {"strict": 4, "audits": 6, "none": 1}, 1),
                 ({"audits": 5}, {"audits": 5}, 1)],
        hidden=[(dict(FIRMS), dict(PUBLIC), w) for w in (0, 1, 1.5, CAPTURED)] + [
            ({"strict": 1, "light": 4}, {"strict": 6, "light": 2}, 2), ({"a": 3, "b": 1}, {"a": 0, "b": 5}, 0.5)],
        first=[_DOTS],
        picture=choose_picture,
        mistakes=[
            Mistake("firms", wrong=_CH_FIRMS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your regulator counts only what a rule "
                       "is worth to the firms, as if the public did not count. What else belongs in the score?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je toezichthouder telt alleen wat een regel "
                       "waard is voor de bedrijven, alsof het publiek niet meetelt. Wat hoort er nog meer in de "
                       "score?"),
            Mistake("public", wrong=_CH_PUBLIC,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your regulator counts only what a rule "
                       "is worth to the public, so the firms and `weight` play no part. What does a regulator weigh "
                       "against the worth for the public?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je toezichthouder telt alleen wat een regel "
                       "waard is voor het publiek, zodat de bedrijven en `weight` geen rol spelen. Wat weegt een "
                       "toezichthouder af tegen de waarde voor het publiek?"),
            Mistake("minus", wrong=_CH_MINUS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your regulator subtracts what a rule is "
                       "worth to the public, as if a gain for the public were a loss. Should the worth for the public "
                       "raise the score or lower it?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je toezichthouder trekt de waarde voor het "
                       "publiek af, alsof winst voor het publiek een strop is. Moet de waarde voor het publiek de "
                       "score hoger of lager maken?"),
            Mistake("dict", error=_dict_times,
                    en="With `{call}`, your function stops with a `TypeError`: `firms` is the whole dictionary, and a "
                       "dictionary cannot be multiplied by a number. How do you get what one rule is worth to the "
                       "firms?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `firms` is de hele dictionary, en een "
                       "dictionary kun je niet met een getal vermenigvuldigen. Hoe krijg je wat één regel waard is "
                       "voor de bedrijven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the score of the rule: the weight times what it is worth to the "
                            "firms, plus what it is worth to the public.",
                      "nl": "Vervang de `...` door de score van de regel: de `weight` maal de waarde voor de "
                            "bedrijven, plus de waarde voor het publiek."},
            "arguments": _args_text("firms, public, weight", {"en": "two dictionaries and a number",
                                                              "nl": "twee dictionaries en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is `score` in your function "
                            "`weight` times `firms[name]`, plus `public[name]`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is `score` in je functie `weight` "
                            "maal `firms[name]`, plus `public[name]`?"},
            "almost": {"en": "Right for the cases the check shows first, in which the weight is 1. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. Where does `weight` come into your score?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin `weight` gelijk is aan "
                             "1. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Waar komt `weight` in je "
                             "score?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which rule does a regulator pick at a weight "
                              "of 1, and from which weight on does it pick no rule at all?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke regel kiest een toezichthouder bij "
                              "een `weight` van 1, en vanaf welke `weight` kiest de toezichthouder helemaal geen "
                              "regel?"},
        },
    ),
}

# The lesson is done when these are correct. "markets" is the choice question at the end.
REQUIRED = ["respond", "escalate", "choose", "markets"]

_RE_RETURN = "    return levels"
_CH_RETURN = "    return best"

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("respond", _RE_START, "empty", None),
    ("respond", "", "empty", None),
    ("respond", _RE, "correct", None),
    ("respond", _re('level < top and response == "refuse"'), "correct", None),
    ("respond", _re('response != "cooperate" and level < top'), "correct", None),
    ("respond", _RE_NO_TOP, "almost", None),
    ("respond", _re('response == "refuse" and level <= top'), "almost", None),
    ("respond", _RE_FLIPPED, "wrong", "flipped"),
    ("respond", _RE_OR, "wrong", "or"),
    ("respond", _RE_QUOTES, "error", "quotes"),
    ("respond", _re('responses == "refuse"'), "wrong", None),
    ("respond", _re('response == "refuse" and'), "error", None),
    ("respond", _RE.replace("def respond(responses, top):", "def respond(responses):"), "error", "arguments"),
    ("respond", _RE.replace(_RE_RETURN, "    if level == -1:\n        return levels"), "wrong", "unreached"),
    ("respond", _RE.replace(_RE_RETURN, "    result = levels"), "wrong", "no-return"),
    ("respond", _RE.replace(_RE_RETURN, "    print(levels)"), "wrong", "prints"),
    ("respond", _RE.replace(_RE_RETURN, "    more = ...\n" + _RE_RETURN), "wrong", "dots-left"),
    ("respond", "x = 1\n", "wrong", "no-function"),
    ("escalate", _ES_START, "empty", None),
    ("escalate", "", "empty", None),
    ("escalate", _ES, "correct", None),
    ("escalate", _es("level < len(sanctions) and gain > sanctions[level]"), "correct", None),
    ("escalate", _es("level <= len(sanctions) - 1 and sanctions[level] < gain"), "correct", None),
    ("escalate", _ES_TIE, "almost", None),
    ("escalate", _es("level < len(sanctions) and gain >= sanctions[level]"), "almost", None),
    ("escalate", _ES_FLIPPED, "wrong", "flipped"),
    ("escalate", _ES_LAST, "wrong", "last"),
    ("escalate", _ES_PAST, "error", "past"),
    ("escalate", _es("sanctions[level] < gain and level < len(sanctions)"), "error", "past"),
    ("escalate", _es("level < len(sanctions) or sanctions[level] < gain"), "error", "past"),
    ("escalate", _es("level < 2"), "wrong", None),
    ("escalate", _es("level < len(sanctions) and"), "error", None),
    ("escalate", _ES.replace("def escalate(gain, sanctions):", "def escalate(gain):"), "error", "arguments"),
    ("escalate", _ES.replace(_ES_TAIL, "    if level == -1:\n        return level\n"), "wrong", "unreached"),
    ("escalate", _ES.replace(_ES_TAIL, "    found = level\n"), "wrong", "no-return"),
    ("escalate", _ES.replace(_ES_TAIL, "    print(level)\n"), "wrong", "prints"),
    ("escalate", _ES.replace(_ES_TAIL, "    more = ...\n" + _ES_TAIL), "wrong", "dots-left"),
    ("escalate", "x = 1\n", "wrong", "no-function"),
    ("choose", _CH_START, "empty", None),
    ("choose", "", "empty", None),
    ("choose", _CH, "correct", None),
    ("choose", _ch("public[name] + firms[name] * weight"), "correct", None),
    ("choose", _ch("firms[name] * weight + public[name] * 1"), "correct", None),
    ("choose", _CH_IGNORES, "almost", None),
    ("choose", _ch("firms[name] + weight * public[name]"), "almost", None),
    ("choose", _CH_FIRMS, "wrong", "firms"),
    ("choose", _CH_PUBLIC, "wrong", "public"),
    ("choose", _CH_MINUS, "wrong", "minus"),
    ("choose", _CH_DICT, "error", "dict"),
    ("choose", _ch("0"), "wrong", None),
    ("choose", _ch("weight *"), "error", None),
    ("choose", _CH.replace("def choose(firms, public, weight):", "def choose(firms, public):"), "error", "arguments"),
    ("choose", _CH.replace(_CH_RETURN, "    if best == -1:\n        return best"), "wrong", "unreached"),
    ("choose", _CH.replace(_CH_RETURN, "    result = best"), "wrong", "no-return"),
    ("choose", _CH.replace(_CH_RETURN, "    print(best)"), "wrong", "prints"),
    ("choose", _CH.replace(_CH_RETURN, "    more = ...\n" + _CH_RETURN), "wrong", "dots-left"),
    ("choose", "x = 1\n", "wrong", "no-function"),
]
