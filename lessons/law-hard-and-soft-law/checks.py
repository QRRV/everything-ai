"""Checks of the lesson law-hard-and-soft-law: who_writes tells from the writers of a rule whether the state wrote it
alone, together with the sector (co-regulation) or the sector alone (self-regulation); applies says whether a rule
holds in a sector, for all sectors at once (horizontal) or for its own (sectoral); and techniques_named finds which
techniques a legal text names, the opposite of a text that is neutral about the technology.

Sources, read on 1 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, with the changes of the Digital Omnibus on AI.
- Kenneth W. Abbott and Duncan Snidal, "Hard and Soft Law in International Governance", International Organization
  54(3) (2000) 421-456, doi:10.1162/002081800551280, the abstract: "hard" legalization "(that is, precise, legally
  binding obligations with appropriate third-party delegation)", and softer forms "(that is, various combinations of
  reduced precision, less stringent obligation, and weaker delegation)". "Soft legalization has a number of
  significant advantages, including that it is easier to achieve," "provides strategies for dealing with
  uncertainty, infringes less on sovereignty," "and facilitates compromise among differentiated actors."
- Cary Coglianese and Evan Mendelson, "Meta-Regulation and Self-Regulation", in The Oxford Handbook of Regulation
  (2010), doi:10.1093/oxfordhb/9780199560219.003.0008, the abstract: "two alternatives to traditional, so-called
  command-and-control regulation:" "namely, meta-regulation and self-regulation." The one-line description of
  meta-regulation in the lesson is the course's.
- The Interinstitutional Agreement on better law-making of the European Parliament, the Council and the Commission
  (2003), point 4, read in the summary of the Legislative Observatory, procedure 2003/2131(ACI): "Co-regulation
  means the mechanism whereby a Community legislative act entrusts the attainment of the objectives defined by the
  legislative authority" to parties in the field, such as economic operators, the social partners, non-governmental
  organizations or associations; "Self-regulation is defined as the
  possibility for economic operators, the social partners" (...) "to adopt amongst themselves and for themselves
  common guidelines at European level" "(particularly codes of practice or sectoral agreements)"; "These mechanisms
  will not be applicable where fundamental rights or important political options are at stake".
- OECD, legal instruments: "Decisions are adopted by Council and are legally binding on all Members except those
  which abstain at the time of adoption." "Recommendations are adopted by Council and are not legally binding. They
  represent a political commitment to the principles they contain and entail an expectation that Adherents will do
  their best to implement them." The OECD AI Principles are such a Recommendation (2019, updated in 2024).
- Regulation (EU) No 1025/2012 on European standardisation, Article 2(1), as published on legislation.gov.uk: a
  standard is a technical specification of a standards body "with which compliance is not compulsory". The
  European Commission, "Understanding standardisation of the AI Act" (updated 10 March 2026): the standards are developed by CEN, CENELEC and ETSI "following a request
  by the European Commission"; "In June 2021, CEN and CENELEC established a joint technical committee called JTC 21,
  dedicated to drafting AI standards". AI Act, Article 40(1): systems in conformity with such standards, published
  in the Official Journal, "shall be presumed to be in conformity with the requirements set out in Section 2 of this
  Chapter".
- AI Act, Article 56 (1), (3) and (6): the AI Office "shall encourage and facilitate the drawing up of codes of
  practice at Union level"; the Commission "may, by way of an implementing act, approve a code of practice" "and give
  it a general validity within the Union." The European Commission, "General-Purpose AI Code of Practice now
  available" (10 July 2025): "a voluntary tool developed by 13 independent experts, with input from over 1,000
  stakeholders"; signatories "will be able to demonstrate compliance" "with the relevant AI Act obligations by
  adhering to the Code." The Commission's page on the code (updated 25 November 2026): "The Commission and the AI
  Board have confirmed that the code is an adequate voluntary tool for providers of GPAI models to demonstrate
  compliance with the AI Act."
- AI Act, Article 9(1): "A risk management system shall be established, implemented, documented and maintained in
  relation to high-risk AI systems." Article 9(2): "a continuous iterative process planned and run throughout the
  entire lifecycle of a high-risk AI system," "requiring regular systematic review and updating."
- AI Act, Annex I, "List of Union harmonisation legislation", among them Directive 2009/48/EC on the safety of toys,
  Regulation (EU) 2023/1230 on machinery and Regulation (EU) 2017/745 on medical devices.
- The Commission's proposal for the AI Act, COM(2021) 206 final, Annex I, "Artificial intelligence techniques and
  approaches referred to in Article 3, point 1", points (a), (b) and (c), quoted in TEXTS below. The AI Act,
  Article 3(1), as quoted in phil-defining-ai-systems and in TEXTS below, names no technique: a "machine-based
  system", "designed to operate with varying levels of autonomy", that "infers, from the input it receives, how to
  generate outputs"; its recital 12 names machine learning
  approaches and logic- and knowledge-based approaches as examples.
- GDPR, recital 15, first sentence, as in TEXTS below: "In order to prevent creating a serious risk of
  circumvention, the protection of natural persons should be technologically neutral and should not depend on the
  techniques used."

The two codes of a sector, the list of techniques, the sectors and the worked example are made up by the course;
which writers and sectors the course gives each real rule is its own short reading. Everything that comes from the
learner's code and goes into a picture is shown as fixed labels or numbers, or passed through html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-hard-and-soft-law"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def who_writes(writers):
    public = "state" in writers
    private = "sector" in writers
    if public and private:
        return "co-regulation"
    if private:
        return "self-regulation"
    return "state"


def applies(rule, sector):
    if rule["sectors"] == "all":
        return True
    return sector in rule["sectors"]


def techniques_named(text, techniques):
    found = []
    for technique in techniques:
        if technique in text.lower():
            found.append(technique)
    return found


# Eight rules for AI. "binding" says whether a court can enforce the rule, "writers" has one entry for each party that
# writes it, the state or the sector, and "sectors" is "all" for a rule that holds everywhere, or a list of sectors.
# The two codes at the end are made up by the course.
RULES = [
    {"name": "AI Act", "binding": True, "writers": ["state"], "sectors": "all"},
    {"name": "GDPR", "binding": True, "writers": ["state"], "sectors": "all"},
    {"name": "Medical Device Regulation", "binding": True, "writers": ["state"], "sectors": ["health"]},
    {"name": "OECD AI Principles", "binding": False, "writers": ["state"], "sectors": "all"},
    {"name": "standards for the AI Act", "binding": False, "writers": ["state", "sector"], "sectors": "all"},
    {"name": "GPAI Code of Practice", "binding": False, "writers": ["state", "sector"], "sectors": "all"},
    {"name": "code of a bank association", "binding": False, "writers": ["sector"], "sectors": ["finance"]},
    {"name": "code of two hospital groups", "binding": False, "writers": ["sector", "sector"], "sectors": ["health"]},
]
SECTORS = ["health", "finance", "hiring", "education", "transport"]

# Five legal texts: three points of the list of techniques in the proposal of 2021, the definition of the final AI
# Act, and the first sentence of recital 15 of the GDPR. The list of techniques is the course's.
TEXTS = {
    "2021-a": "Machine learning approaches, including supervised, unsupervised and reinforcement learning, using a "
              "wide variety of methods including deep learning;",
    "2021-b": "Logic- and knowledge-based approaches, including knowledge representation, inductive (logic) "
              "programming, knowledge bases, inference and deductive engines, (symbolic) reasoning and expert "
              "systems;",
    "2021-c": "Statistical approaches, Bayesian estimation, search and optimization methods.",
    "2024": "‘AI system’ means a machine-based system that is designed to operate with varying levels of "
            "autonomy and that may exhibit adaptiveness after deployment, and that, for explicit or implicit "
            "objectives, infers, from the input it receives, how to generate outputs such as predictions, content, "
            "recommendations, or decisions that can influence physical or virtual environments;",
    "gdpr": "In order to prevent creating a serious risk of circumvention, the protection of natural persons should "
            "be technologically neutral and should not depend on the techniques used.",
}
TECHNIQUES = ["machine learning", "deep learning", "reinforcement learning", "expert systems", "bayesian estimation",
              "neural network"]


def numbers() -> dict:
    """The numbers the lesson's text names."""
    kinds = [who_writes(r["writers"]) for r in RULES]
    found = {k: techniques_named(t, TECHNIQUES) for k, t in TEXTS.items()}
    return {
        "kinds": {k: kinds.count(k) for k in ("state", "co-regulation", "self-regulation")},
        "binding": sum(r["binding"] for r in RULES),
        "binding_by_state": sum(r["binding"] for r, k in zip(RULES, kinds) if k == "state"),
        "horizontal": sum(r["sectors"] == "all" for r in RULES),
        "per_sector": {s: sum(applies(r, s) for r in RULES) for s in SECTORS},
        "binding_per_sector": {s: sum(applies(r, s) and r["binding"] for r in RULES) for s in SECTORS},
        "found": found,
        "named_2021": sum(len(found[k]) for k in ("2021-a", "2021-b", "2021-c")),
        "named_2021_without_lower": sum(t in TEXTS[k] for k in ("2021-a", "2021-b", "2021-c") for t in TECHNIQUES),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:600px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "title": "Five questions to ask about a rule for AI",
        "caption": "each question has a scale of its own",
        "legend": ("the AI Act", "the OECD AI Principles"),
        "rows": [("Does it bind?", ("hard law", "soft law")),
                 ("How precise is it?", ("detailed rules", "broad principles")),
                 ("Who writes it?", ("the state", "co-regulation", "self-regulation")),
                 ("For which sectors?", ("all: horizontal", "one: sectoral")),
                 ("Does it name techniques?", ("no: neutral", "yes: a list"))],
        "alt": "Five scales, one for each question about a rule for AI. Does it bind: from hard law to soft law; the "
               "AI Act sits at hard law, the OECD AI Principles at soft law. How precise is it: from detailed rules "
               "to broad principles; the AI Act sits toward detailed rules, the principles at broad principles. Who "
               "writes it: the state, co-regulation or self-regulation; both sit at the state. For which sectors: "
               "from all, horizontal, to one, sectoral; both sit at all. Does it name techniques: from no, neutral, "
               "to yes, a list; both sit near neutral.",
    },
    "nl": {
        "title": "Vijf vragen over een regel voor AI",
        "caption": "elke vraag heeft een eigen schaal",
        "legend": ("de AI Act", "de OESO-principes voor AI"),
        "rows": [("Bindt de regel?", ("hard law", "soft law")),
                 ("Hoe precies is de regel?", ("gedetailleerde regels", "brede principes")),
                 ("Wie schrijft de regel?", ("de staat", "coregulering", "zelfregulering")),
                 ("Voor welke sectoren?", ("alle: horizontaal", "één: sectoraal")),
                 ("Noemt de regel technieken?", ("nee: neutraal", "ja: een lijst"))],
        "alt": "Vijf schalen, één voor elke vraag over een regel voor AI. Bindt de regel: van hard law naar soft law; "
               "de AI Act staat bij hard law, de OESO-principes voor AI bij soft law. Hoe precies: van gedetailleerde "
               "regels naar brede principes; de AI Act staat aan de kant van de gedetailleerde regels, de principes "
               "bij brede principes. Wie schrijft de regel: de staat, coregulering of zelfregulering; beide staan bij "
               "de staat. Voor welke sectoren: van alle, horizontaal, naar één, sectoraal; beide staan bij alle. "
               "Noemt de regel technieken: van nee, neutraal, naar ja, een lijst; beide staan dicht bij neutraal.",
    },
}

# Where the course puts the AI Act and the OECD AI Principles on each scale, from 0 (left) to 1 (right).
_PLACES = [(0.0, 1.0), (0.3, 1.0), (0.0, 0.0), (0.0, 0.0), (0.12, 0.0)]


def idea_picture(lang: str) -> str:
    """Five questions about a rule, each a scale with its ends named, and where the AI Act and the OECD AI
    Principles sit on it: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3, page = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-page)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2)]
    parts += [f'<circle cx="12" cy="31" r="3.2" style="fill:{ink};stroke:{ink};stroke-width:1"/>',
              _t(19, 33, w["legend"][0], 6.0, 600, ink),
              f'<circle cx="82" cy="31" r="3.2" style="fill:{page};stroke:{ink};stroke-width:1.2"/>',
              _t(89, 33, w["legend"][1], 6.0, 600, ink)]
    x0, x1, top = 128.0, 316.0, 52.0
    for i, ((question, ends), (act, oecd)) in enumerate(zip(w["rows"], _PLACES)):
        y = top + 30 * i
        parts += [_t(8, y + 2.2, question, 6.6, 700, ink), _line(x0, y, x1, y, ink3, 1.0)]
        stops = [x0 + (x1 - x0) * k / (len(ends) - 1) for k in range(len(ends))]
        for k, (x, label) in enumerate(zip(stops, ends)):
            anchor = "start" if k == 0 else "end" if k == len(ends) - 1 else "middle"
            parts += [_line(x, y - 3, x, y + 3, ink2, 1.0), _t(x, y + 11, label, 6.0, 500, ink2, anchor)]
        xa, xo = x0 + (x1 - x0) * act, x0 + (x1 - x0) * oecd
        if abs(xa - xo) < 8:
            xa, xo = xa + 4, xa + 13
        parts += [f'<circle cx="{xa:.1f}" cy="{y:.1f}" r="3.6" style="fill:{ink};stroke:{ink};stroke-width:1"/>',
                  f'<circle cx="{xo:.1f}" cy="{y:.1f}" r="3.6" style="fill:{page};stroke:{ink};stroke-width:1.2"/>']
    return _svg(top + 30 * 4 + 22, w["alt"], parts)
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

RULE_NAMES = {
    "en": {r["name"]: r["name"] for r in RULES},
    "nl": {"AI Act": "AI Act", "GDPR": "AVG", "Medical Device Regulation": "Verordening medische hulpmiddelen",
           "OECD AI Principles": "OESO-principes voor AI", "standards for the AI Act": "normen voor de AI Act",
           "GPAI Code of Practice": "GPAI-praktijkcode", "code of a bank association": "code van een bankenvereniging",
           "code of two hospital groups": "code van twee ziekenhuisgroepen"},
}
SECTOR_NAMES = {"en": {s: s for s in SECTORS},
                "nl": {"health": "zorg", "finance": "financiën", "hiring": "werving", "education": "onderwijs",
                       "transport": "vervoer"}}
TEXT_NAMES = {
    "en": {"2021-a": "proposal 2021, Annex I (a)", "2021-b": "proposal 2021, Annex I (b)",
           "2021-c": "proposal 2021, Annex I (c)", "2024": "AI Act 2024, Article 3(1)", "gdpr": "GDPR, recital 15"},
    "nl": {"2021-a": "voorstel 2021, bijlage I (a)", "2021-b": "voorstel 2021, bijlage I (b)",
           "2021-c": "voorstel 2021, bijlage I (c)", "2024": "AI Act 2024, artikel 3, lid 1",
           "gdpr": "AVG, overweging 15"},
}

YOURS_TEXT = {
    "en": {
        "who_writes": {
            "title": "Your who_writes() on eight rules for AI",
            "intro": "Eight rules for AI, each in the column that your `who_writes` gives it. A filled card binds by "
                     "law: hard law. An open card binds no one by law: soft law. The two codes at the bottom are made "
                     "up by the course.",
            "none": "Your `who_writes` does not give \"state\", \"co-regulation\" or \"self-regulation\" for each rule "
                    "yet, so there is nothing to draw.",
            "right": "Right: all 3 binding rules come from the state alone, yet the state writes soft law too, such "
                     "as the OECD AI Principles. Is who writes a rule the same question as whether it binds?",
            "either": "Your `who_writes` calls every rule co-regulation, even a rule that the state writes alone. "
                      "Who writes a rule in co-regulation?",
            "sector": "Your `who_writes` calls a code that the sector writes alone co-regulation. Where does the "
                      "state come in?",
            "state": "Your `who_writes` calls a rule that the state writes alone co-regulation. Where does the sector "
                     "come in?",
            "count": "Your `who_writes` calls the code of two hospital groups co-regulation: two writers, both from "
                     "the sector. Does co-regulation need two writers, or the state and the sector?",
            "off": "Some of your cards sit in a different column from the course's, drawn with a dashed outline. Who "
                   "writes each rule?",
            "elsewhere": "Right for the eight rules, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "applies": {
            "title": "Your applies() on eight rules and five sectors",
            "intro": "A dot where your `applies` says that a rule holds in a sector. A rule for all sectors is "
                     "horizontal, a rule for its own sector sectoral. The names in bold bind by law.",
            "none": "Your `applies` does not give `True` or `False` for each rule and sector yet, so there is nothing "
                    "to draw.",
            "right": "Right: in health, 7 of the 8 rules hold, 3 of them binding, since the horizontal rules come on "
                     "top of the sector's own. Which rules would a hospital that buys an AI system have to check?",
            "binding": "Your `applies` lets every binding rule hold in every sector, the Medical Device Regulation "
                       "too. Whether a rule binds and where it holds are separate questions: which value says that a "
                       "rule holds everywhere?",
            "writers": "Your `applies` lets every rule from the state hold in every sector, the Medical Device "
                       "Regulation too. Which value says that a rule holds everywhere?",
            "sector": "Your `applies` compares the sector with \"all\", so a horizontal rule holds nowhere. Which of "
                      "the two holds \"all\"?",
            "soft": "Your `applies` lets soft law, such as the OECD AI Principles, hold in no sector. Does a rule "
                    "that binds no one hold in fewer sectors?",
            "off": "Some of your dots differ from the course's: a dot in the color of a mistake where a rule does "
                   "not hold, and a dashed ring where it does. Which rules hold everywhere?",
            "elsewhere": "Right for the eight rules, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "techniques": {
            "title": "Your techniques_named() on five legal texts",
            "intro": "Five texts and the techniques that your `techniques_named` finds in them, from the course's "
                     "list of six. The first three are points of the list of techniques in the proposal for the AI "
                     "Act of 2021.",
            "none": "Your `techniques_named` does not give a list of techniques from the course's list for each text "
                    "yet, so there is nothing to draw.",
            "right": "Right: the list of 2021 names 5 of the 6 techniques, the final definition of 2024 and the GDPR "
                     "none. When a new kind of technique comes along, which of these texts would need a change?",
            "case": "Your `techniques_named` misses machine learning and bayesian estimation: in the texts they "
                    "start with a capital, \"Machine\" and \"Bayesian\". How do you compare without capitals?",
            "flipped": "Your `techniques_named` finds nothing: it looks for the whole text inside the name of a "
                       "technique. Which of the two should be inside the other?",
            "off": "Some of your techniques differ from the course's: a dashed chip that your function misses, and a "
                   "chip in the color of a mistake that the text does not name. Which techniques does each text "
                   "name?",
            "elsewhere": "Right for the five texts, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"who_writes": "your who_writes()", "applies": "your applies()", "techniques": "your techniques_named()"},
        "columns": ("the state alone", "co-regulation", "self-regulation"),
        "binds": "filled: binds by law",
        "holds": "rules that hold",
        "named": "{n} named",
        "summary": "named: {a} of 6 in the list of 2021, {b} in the AI Act of 2024, {c} in the GDPR",
        "alt_who": "your who_writes puts: {rows}",
        "alt_applies": "your applies gives: {rows}",
        "alt_techniques": "your techniques_named finds: {rows}",
        "nothing": "nothing",
    },
    "nl": {
        "who_writes": {
            "title": "Je who_writes() op acht regels voor AI",
            "intro": "Acht regels voor AI, elk in de kolom die je `who_writes` geeft. Een gevulde kaart bindt "
                     "wettelijk: hard law. Een open kaart bindt niemand wettelijk: soft law. De twee codes onderaan "
                     "zijn verzonnen door de course.",
            "none": "Je `who_writes` geeft nog niet bij elke regel \"state\", \"co-regulation\" of \"self-regulation\", "
                    "dus er is niets te tekenen.",
            "right": "Goed: alle 3 bindende regels komen van de staat alleen, en toch schrijft de staat ook soft law, "
                     "zoals de OESO-principes voor AI. Is wie een regel schrijft dezelfde vraag als of de regel "
                     "bindt?",
            "either": "Je `who_writes` noemt elke regel coregulering, ook een regel van de staat alleen. Wie schrijft "
                      "een regel bij coregulering?",
            "sector": "Je `who_writes` noemt een code van de sector alleen coregulering. Welke rol heeft de staat bij "
                      "coregulering?",
            "state": "Je `who_writes` noemt een regel van de staat alleen coregulering. Welke rol heeft de sector bij "
                     "coregulering?",
            "count": "Je `who_writes` noemt de code van twee ziekenhuisgroepen coregulering: twee schrijvers, allebei "
                     "uit de sector. Vraagt coregulering om twee schrijvers, of om de staat en de sector?",
            "off": "Sommige kaarten staan in een andere kolom dan bij de course, getekend met een gestreepte rand. "
                   "Wie schrijft elke regel?",
            "elsewhere": "Goed voor de acht regels, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "applies": {
            "title": "Je applies() op acht regels en vijf sectoren",
            "intro": "Een stip waar je `applies` zegt dat een regel geldt in een sector. Een regel voor alle sectoren "
                     "is horizontaal, een regel voor de eigen sector sectoraal. De vetgedrukte namen binden "
                     "wettelijk.",
            "none": "Je `applies` geeft nog niet `True` of `False` bij elke regel en sector, dus er is niets te "
                    "tekenen.",
            "right": "Goed: in de zorg gelden 7 van de 8 regels, waarvan 3 bindend, want de horizontale regels komen "
                     "bovenop de regels van de sector zelf. Welke regels moet een ziekenhuis nagaan als het een "
                     "AI-systeem koopt?",
            "binding": "Je `applies` laat elke bindende regel gelden in elke sector, ook de Verordening medische "
                       "hulpmiddelen. Het zijn twee aparte vragen: of een regel bindt, en waar de regel geldt. Welke "
                       "waarde zegt dat een regel overal geldt?",
            "writers": "Je `applies` laat elke regel van de staat gelden in elke sector, ook de Verordening medische "
                       "hulpmiddelen. Welke waarde zegt dat een regel overal geldt?",
            "sector": "Je `applies` vergelijkt de sector met \"all\", en zo geldt een horizontale regel nergens. "
                      "Welke van de twee bevat \"all\"?",
            "soft": "Je `applies` laat soft law, zoals de OESO-principes voor AI, in geen enkele sector gelden. "
                    "Geldt een regel die niemand bindt in minder sectoren?",
            "off": "Sommige stippen wijken af van de course: een stip in de kleur van een fout waar een regel niet "
                   "geldt, en een gestreepte ring waar een regel wel geldt. Welke regels gelden overal?",
            "elsewhere": "Goed voor de acht regels, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "techniques": {
            "title": "Je techniques_named() op vijf wetteksten",
            "intro": "Vijf teksten en de technieken die je `techniques_named` erin vindt, uit de lijst van zes van de "
                     "course. De eerste drie zijn punten uit de lijst van technieken in het voorstel voor de AI Act "
                     "uit 2021.",
            "none": "Je `techniques_named` geeft nog niet bij elke tekst een lijst van technieken uit de lijst van de "
                    "course, dus er is niets te tekenen.",
            "right": "Goed: de lijst uit 2021 noemt 5 van de 6 technieken, de definitieve definitie uit 2024 en de "
                     "AVG geen enkele. Als er een nieuw soort techniek komt, welke van deze teksten moet dan "
                     "veranderen?",
            "case": "Je `techniques_named` mist machine learning en bayesian estimation: in de teksten beginnen "
                    "beide met een hoofdletter, \"Machine\" en \"Bayesian\". Hoe vergelijk je zonder hoofdletters?",
            "flipped": "Je `techniques_named` vindt niets: je functie zoekt de hele tekst in de naam van een "
                       "techniek. Welke van de twee hoort in de andere te staan?",
            "off": "Sommige technieken wijken af van de course: een gestreept label dat je functie mist, en een label "
                   "in de kleur van een fout dat de tekst niet noemt. Welke technieken noemt elke tekst?",
            "elsewhere": "Goed voor de vijf teksten, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "yours": {"who_writes": "je who_writes()", "applies": "je applies()", "techniques": "je techniques_named()"},
        "columns": ("de staat alleen", "coregulering", "zelfregulering"),
        "binds": "gevuld: bindt wettelijk",
        "holds": "regels die gelden",
        "named": "{n} genoemd",
        "summary": "genoemd: {a} van de 6 in de lijst uit 2021, {b} in de AI Act uit 2024, {c} in de AVG",
        "alt_who": "je who_writes plaatst: {rows}",
        "alt_applies": "je applies geeft: {rows}",
        "alt_techniques": "je techniques_named vindt: {rows}",
        "nothing": "niets",
    },
}


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


_KINDS = ("state", "co-regulation", "self-regulation")
_COL_X, _COL_W = (8.0, 115.0, 222.0), 100.0


def who_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["who_writes"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(list(r["writers"])) for r in RULES])
    if type(got) is not list or not all(type(g) is str and g in _KINDS for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [who_writes(r["writers"]) for r in RULES]
    off = got != want
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["who_writes"], 6.3, 700, loss if off else pred, "end")]
    for k, head in enumerate(words_["columns"]):
        parts += [_t(_COL_X[k], 26, head, 6.4, 700, ink), _line(_COL_X[k], 29, _COL_X[k] + _COL_W, 29, ink3, 0.6)]
    filled = {k: 0 for k in range(3)}
    rows, bottom = [], 40.0
    for rule, g, c in zip(RULES, got, want):
        name = RULE_NAMES[lang][rule["name"]]
        k = _KINDS.index(g)
        y = 34 + 16 * filled[k]
        filled[k] += 1
        color = pred if g == c else loss
        fill = "var(--ea-pred-wash)" if rule["binding"] and g == c else "var(--ea-loss-wash)" if rule["binding"] \
            else "none"
        size = 5.6 if len(name) <= 30 else 5.1
        parts += [_rect(_COL_X[k], y, _COL_W, 12, fill, color, rx=3), _t(_COL_X[k] + 4, y + 8.3, name, size, 600,
                                                                         color)]
        if g != c:
            j = _KINDS.index(c)
            yj = 34 + 16 * filled[j]
            filled[j] += 1
            parts += [_rect(_COL_X[j], yj, _COL_W, 12, "none", ink, "2 1.5", rx=3),
                      _t(_COL_X[j] + 4, yj + 8.3, name, size, 500, ink2)]
        rows.append(f"{name}: {words_['columns'][k]}")
    bottom = 34 + 16 * max(filled.values()) + 4
    parts += [_rect(8, bottom + 2, 14, 8, "var(--ea-pred-wash)", pred, rx=2),
              _t(26, bottom + 8.5, words_["binds"], 5.9, 600, ink2)]

    def like(make):
        return off and got == [make(list(r["writers"])) for r in RULES]

    note = (_note(w["either"], _LOSS_UI) if like(lambda ws: "co-regulation" if ws else "state") else
            _note(w["sector"], _LOSS_UI) if like(lambda ws: "co-regulation" if "sector" in ws else "state") else
            _note(w["state"], _LOSS_UI) if like(lambda ws: "co-regulation" if "state" in ws else "self-regulation")
            else _note(w["count"], _LOSS_UI) if like(lambda ws: "co-regulation" if len(ws) > 1 else
                                                     "self-regulation" if "sector" in ws else "state") else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, who_writes) else _note(w["right"]))
    alt = words_["alt_who"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(bottom + 16, alt, parts) + note, alt=w["title"])


_G0, _GW = 148.0, 36.0   # where the column of the first sector is drawn, and how far apart the columns are


def applies_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["applies"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [[fn(copy.deepcopy(r), s) for s in SECTORS] for r in RULES])
    if type(got) is not list or not all(type(v) is bool for row in got for v in row):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [[applies(r, s) for s in SECTORS] for r in RULES]
    off = got != want
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["applies"], 6.3, 700, loss if off else pred, "end")]
    for j, s in enumerate(SECTORS):
        parts.append(_t(_G0 + _GW * j, 26, SECTOR_NAMES[lang][s], 5.9, 600, ink2, "middle"))
    rows, y = [], 30.0
    for i, rule in enumerate(RULES):
        y += 15
        name = RULE_NAMES[lang][rule["name"]]
        parts += [_t(8, y + 2, name, 5.8, 700 if rule["binding"] else 500, ink),
                  _line(8, y + 7.5, 322, y + 7.5, ink3, 0.4)]
        for j, (g, c) in enumerate(zip(got[i], want[i])):
            x = _G0 + _GW * j
            if g:
                parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" style="fill:{pred if c else loss}"/>')
            if c and not g:
                parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" style="fill:none;stroke:{ink};'
                             f'stroke-width:1;stroke-dasharray:2 1.5"/>')
        rows.append(f"{name}: " + ", ".join(SECTOR_NAMES[lang][s] for s, g in zip(SECTORS, got[i]) if g))
    y += 18
    parts.append(_t(8, y, words_["holds"], 5.9, 600, ink2))
    for j in range(len(SECTORS)):
        n = sum(row[j] for row in got)
        bad = any(got[i][j] != want[i][j] for i in range(len(RULES)))
        parts.append(_t(_G0 + _GW * j, y, str(n), 6.4, 700, loss if bad else pred, "middle"))

    def like(make):
        return off and got == [[make(r, s) for s in SECTORS] for r in RULES]

    def plain(first):
        return lambda r, s: first(r, s) or s in r["sectors"]

    note = (_note(w["binding"], _LOSS_UI) if like(plain(lambda r, s: r["binding"])) else
            _note(w["writers"], _LOSS_UI) if like(plain(lambda r, s: "state" in r["writers"])) else
            _note(w["sector"], _LOSS_UI) if like(plain(lambda r, s: s == "all")) else
            _note(w["soft"], _LOSS_UI) if like(plain(lambda r, s: r["sectors"] == "all" and r["binding"])) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, applies) else _note(w["right"]))
    alt = words_["alt_applies"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


def _chips(x: float, y: float, names: list, color: str, dash: str = "") -> tuple:
    """Techniques as small rounded boxes from x on; the parts, and where the next one starts."""
    parts = []
    for name in names:
        width = 3.0 * len(name) + 8
        parts += [_rect(x, y - 7, width, 10, "none", color, dash, rx=3), _t(x + 4, y + 0.3, name, 5.5, 600, color)]
        x += width + 4
    return parts, x


def techniques_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["techniques"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(t, list(TECHNIQUES)) for t in TEXTS.values()])
    if type(got) is not list or not all(type(g) is list and all(type(t) is str and t in TECHNIQUES for t in g)
                                        for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [techniques_named(t, TECHNIQUES) for t in TEXTS.values()]
    off = got != want
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["techniques"], 6.3, 700, loss if off else pred, "end")]
    rows, y = [], 16.0
    for (key, text_), g, c in zip(TEXTS.items(), got, want):
        y += 16
        label = TEXT_NAMES[lang][key]
        bad = g != c
        parts += [_t(8, y, label, 6.4, 700, ink),
                  _t(322, y, words_["named"].format(n=len(g)), 6.0, 700, loss if bad else pred, "end"),
                  _t(8, y + 9, text_[:96] + ("…" if len(text_) > 96 else ""), 5.4, 400, ink2)]
        y += 20
        right_, x = _chips(8, y, [t for t in g if t in c], pred)
        extra, x = _chips(x, y, [t for t in g if t not in c], loss)
        missed, x = _chips(x, y, [t for t in c if t not in g], ink, "2 1.5")
        parts += right_ + extra + missed
        if not g and not c:
            parts.append(_t(8, y, "—", 6.0, 600, pred))
        parts.append(_line(8, y + 6, 322, y + 6, ink3, 0.4))
        rows.append(f"{label}: " + (", ".join(g) or words_["nothing"]))
    named = [len(g) for g in got]
    y += 18
    parts.append(_t(8, y, words_["summary"].format(a=sum(named[:3]), b=named[3], c=named[4]), 6.3, 700,
                    loss if off else pred))

    def like(make):
        return off and got == [[t for t in TECHNIQUES if make(t, x)] for x in TEXTS.values()]

    note = (_note(w["case"], _LOSS_UI) if like(lambda t, x: t in x) else
            _note(w["flipped"], _LOSS_UI) if like(lambda t, x: x in t) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, techniques_named) else _note(w["right"]))
    alt = words_["alt_techniques"].format(rows="; ".join(rows))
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

# exercise 1: who_writes, the state alone, co-regulation or self-regulation
def _ww(fill: str) -> str:
    return ("def who_writes(writers):\n    public = \"state\" in writers\n    private = \"sector\" in writers\n"
            f"    if {fill}:\n        return \"co-regulation\"\n    if private:\n        return \"self-regulation\"\n"
            "    return \"state\"\n")


_WW_START = _ww("...")
_WW = _ww("public and private")
_WW_EITHER = _ww("public or private")
_WW_SECTOR = _ww("private")
_WW_STATE = _ww("public")
_WW_COUNT = _ww("len(writers) > 1")


# exercise 2: applies, whether a rule holds in a sector
def _ap(fill: str) -> str:
    return f"def applies(rule, sector):\n    if {fill}:\n        return True\n    return sector in rule[\"sectors\"]\n"


_AP_START = _ap("...")
_AP = _ap('rule["sectors"] == "all"')
_AP_BINDING = _ap('rule["binding"]')
_AP_WRITERS = _ap('"state" in rule["writers"]')
_AP_SECTOR = _ap('sector == "all"')
_AP_SOFT = _ap('rule["sectors"] == "all" and rule["binding"]')


# exercise 3: techniques_named, the techniques from a list that a text names
def _tn(fill: str) -> str:
    return ("def techniques_named(text, techniques):\n    found = []\n    for technique in techniques:\n"
            f"        if {fill}:\n            found.append(technique)\n    return found\n")


_TN_START = _tn("...")
_TN = _tn("technique in text.lower()")
_TN_CASE = _tn("technique in text")
_TN_FLIPPED = _tn("text in technique")

# In the visible cases of who_writes, every rule with two writers has the state and the sector, so that counting the
# writers gives the same; the hidden cases have two writers from the sector, and the other order.
# In the visible cases of applies, every rule for all sectors binds, so that asking whether a rule binds as well gives
# the same; the hidden cases have the OECD AI Principles, soft law for all sectors.
# In the visible cases of techniques_named, every text is in lowercase letters; the hidden cases have the five legal
# texts of the picture, which start their sentences with a capital.
_TWO = ["deep learning", "expert systems"]
_AP_VISIBLE = [(dict(RULES[0]), "health"), (dict(RULES[2]), "finance"), (dict(RULES[6]), "finance")]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _name_error(name: str):
    def matches(e: BaseException) -> bool:
        return isinstance(e, NameError) and f"'{name}'" in str(e)
    return matches


def _method(e: BaseException) -> bool:
    """A TypeError from `in text.lower`: the method itself, not what it gives."""
    return isinstance(e, TypeError) and "builtin_function_or_method" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "who_writes": FunctionBox(
        name="who_writes",
        function="who_writes",
        start=_WW_START,
        solution=_WW,
        visible=[(["state"],), (["sector"],), (["state", "sector"],)],
        hidden=[(list(r["writers"]),) for r in RULES] + [
            (["sector", "state"],), (["sector", "sector"],), (["state", "state"],), (["sector", "state", "sector"],),
            (["sector", "sector", "sector"],)],
        first=[_DOTS],
        picture=who_picture,
        mistakes=[
            Mistake("either", wrong=_WW_EITHER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function calls a rule co-regulation "
                       "as soon as the state or the sector writes it. Who writes a rule in co-regulation?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie noemt een regel coregulering "
                       "zodra de staat of de sector de regel schrijft. Wie schrijft een regel bij coregulering?"),
            Mistake("sector", wrong=_WW_SECTOR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function calls a rule co-regulation "
                       "whenever the sector writes it, also without the state. Where does the state come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie noemt een regel coregulering "
                       "zodra de sector meeschrijft, ook zonder de staat. Welke rol heeft de staat bij coregulering?"),
            Mistake("state", wrong=_WW_STATE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function calls a rule co-regulation "
                       "whenever the state writes it, also without the sector. Where does the sector come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie noemt een regel coregulering "
                       "zodra de staat meeschrijft, ook zonder de sector. Welke rol heeft de sector bij "
                       "coregulering?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: both the state and the sector write the rule.",
                      "nl": "Vervang de `...` door een voorwaarde: de staat en de sector schrijven de regel allebei."},
            "arguments": _args_text("writers", {"en": "one list of writers", "nl": "één lijst van schrijvers"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give "
                            "`\"co-regulation\"` only when the state and the sector both write the rule?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie alleen "
                            "`\"co-regulation\"` als de staat en de sector de regel allebei schrijven?"},
            "almost": {"en": "Right for the cases the check shows first, in which every rule with two writers has "
                             "the state and the sector. But `{call}` gives `{got}`, and it should give `{want}`. "
                             "Does co-regulation need two writers, or the state and the sector?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke regel met twee "
                             "schrijvers de staat en de sector heeft. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Vraagt coregulering om twee schrijvers, of om de staat en de sector?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which column are the binding rules, and "
                              "does the state write only hard law?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welke kolom staan de bindende regels, "
                              "en schrijft de staat alleen hard law?"},
        },
    ),
    "applies": FunctionBox(
        name="applies",
        function="applies",
        start=_AP_START,
        solution=_AP,
        visible=_AP_VISIBLE,
        hidden=[(dict(r), s) for r in RULES for s in SECTORS] + [
            ({"name": "code of two insurers", "binding": False, "writers": ["sector", "sector"],
              "sectors": ["health", "insurance"]}, "insurance"),
            ({"name": "code of two insurers", "binding": False, "writers": ["sector", "sector"],
              "sectors": ["health", "insurance"]}, "finance"),
            (dict(RULES[1]), "space")],
        first=[_DOTS],
        picture=applies_picture,
        mistakes=[
            Mistake("binding", wrong=_AP_BINDING,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lets every binding rule "
                       "hold in every sector. Whether a rule binds and where it holds are separate questions: which "
                       "value of the dict says that a rule holds everywhere?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat elke bindende regel gelden "
                       "in elke sector. Het zijn twee aparte vragen: of een regel bindt, en waar de regel geldt. Welke "
                       "waarde in de dict zegt dat een regel overal geldt?"),
            Mistake("writers", wrong=_AP_WRITERS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lets every rule from the "
                       "state hold in every sector. Who writes a rule says nothing about where it holds: which value "
                       "of the dict does?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat elke regel van de staat "
                       "gelden in elke sector. De schrijver van een regel zegt niets over waar de regel geldt: welke "
                       "waarde in de dict zegt dat wel?"),
            Mistake("sector", wrong=_AP_SECTOR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares `sector` with "
                       "`\"all\"`, and a sector is never called \"all\". Which of the two holds `\"all\"` for a "
                       "rule that holds everywhere?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt `sector` met "
                       "`\"all\"`, en een sector heet nooit \"all\". Welke van de twee bevat `\"all\"` bij een regel "
                       "die overal geldt?"),
            Mistake("quotes", error=_name_error("sectors"),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `sectors` is a name, "
                       "and the key in the dict is the string `\"sectors\"`. Where do the quotes go?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `sectors` een "
                       "naam, en de key in de dict is de string `\"sectors\"`. Waar horen de aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the rule holds in all sectors.",
                      "nl": "Vervang de `...` door een voorwaarde: de regel geldt in alle sectoren."},
            "arguments": _args_text("rule, sector", {"en": "a rule and a sector", "nl": "een regel en een sector"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give `True` "
                            "straight away only when `rule[\"sectors\"]` is `\"all\"`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie alleen meteen `True` "
                            "als `rule[\"sectors\"]` gelijk is aan `\"all\"`?"},
            "almost": {"en": "Right for the cases the check shows first, in which every rule for all sectors binds. "
                             "But `{call}` gives `{got}`, and it should give `{want}`. Does a rule that binds no one "
                             "hold in fewer sectors?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke regel voor alle "
                             "sectoren bindt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Geldt een regel "
                             "die niemand bindt in minder sectoren?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which sector do the most rules hold, and "
                              "why there?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welke sector gelden de meeste regels, "
                              "en waarom juist daar?"},
        },
    ),
    "techniques": FunctionBox(
        name="techniques",
        function="techniques_named",
        start=_TN_START,
        solution=_TN,
        visible=[("a system based on deep learning", list(_TWO)), ("rules written by experts, with no learning",
                                                                     list(_TWO)),
                 ("expert systems and deep learning together", list(_TWO))],
        hidden=[(t, list(TECHNIQUES)) for t in TEXTS.values()] + [
            ("Deep learning for images", ["deep learning"]), ("", ["machine learning"]), ("machine learning", []),
            ("A NEURAL NETWORK", ["neural network", "deep learning"])],
        first=[_DOTS],
        picture=techniques_picture,
        mistakes=[
            Mistake("flipped", wrong=_TN_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function looks for the whole text "
                       "inside the name of a technique. Which of the two should occur in the other?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zoekt de hele tekst in de naam "
                       "van een techniek. Welke van de twee hoort in de andere te staan?"),
            Mistake("method", error=_method,
                    en="With `{call}`, your function stops with a `TypeError`: `text.lower` without parentheses is "
                       "the method itself, not the text in lowercase letters. What do the parentheses add?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `text.lower` zonder haakjes is de methode "
                       "zelf, en niet de tekst in kleine letters. Wat doen de haakjes erbij?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the technique occurs in the text, whatever its "
                            "capitals.",
                      "nl": "Vervang de `...` door een voorwaarde: de techniek staat in de tekst, met of zonder "
                            "hoofdletters."},
            "arguments": _args_text("text, techniques", {"en": "a text and a list of techniques",
                                                         "nl": "een tekst en een lijst van technieken"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep each "
                            "technique that occurs in the text?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie elke techniek die in "
                            "de tekst staat?"},
            "almost": {"en": "Right for the cases the check shows first, in which every text is in lowercase "
                             "letters. But `{call}` gives `{got}`, and it should give `{want}`. What does a capital "
                             "at the start of a sentence do to your comparison?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke tekst in kleine "
                             "letters staat. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat doet een "
                             "hoofdletter aan het begin van een zin met je vergelijking?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which texts name techniques, and which name "
                              "none?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke teksten noemen technieken, en welke "
                              "geen enkele?"},
        },
    ),
}

# The lesson is done when these are correct. "form" is the choice question at the end.
REQUIRED = ["who_writes", "applies", "techniques", "form"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("who_writes", _WW_START, "empty", None),
    ("who_writes", "", "empty", None),
    ("who_writes", _WW, "correct", None),
    ("who_writes", _ww("private and public"), "correct", None),
    ("who_writes", _ww("\"state\" in writers and \"sector\" in writers"), "correct", None),
    ("who_writes", _WW_EITHER, "wrong", "either"),
    ("who_writes", _ww("private or public"), "wrong", "either"),
    ("who_writes", _WW_SECTOR, "wrong", "sector"),
    ("who_writes", _ww("\"sector\" in writers"), "wrong", "sector"),
    ("who_writes", _WW_STATE, "wrong", "state"),
    ("who_writes", _ww("\"state\" in writers"), "wrong", "state"),
    ("who_writes", _WW_COUNT, "almost", None),
    ("who_writes", _ww("writers == [\"state\", \"sector\"]"), "almost", None),
    ("who_writes", _ww("not public"), "wrong", None),
    ("who_writes", _ww("public and"), "error", None),
    ("who_writes", _WW.replace("def who_writes(writers):", "def who_writes(writers, sector):"), "error", "arguments"),
    ("who_writes", _WW.replace("    return \"state\"", "    if public == -1:\n        return \"state\""), "wrong",
     "unreached"),
    ("who_writes", _WW.replace("return ", "found = "), "wrong", "no-return"),
    ("who_writes", _WW.replace("    return \"state\"", "    print(\"state\")"), "wrong", "prints"),
    ("who_writes", _WW.replace("    return \"state\"", "    more = ...\n    return \"state\""), "wrong", "dots-left"),
    ("who_writes", "x = 1\n", "wrong", "no-function"),
    ("applies", _AP_START, "empty", None),
    ("applies", "", "empty", None),
    ("applies", _AP, "correct", None),
    ("applies", _ap('"all" == rule["sectors"]'), "correct", None),
    ("applies", _ap('rule["sectors"] in ("all",)'), "correct", None),
    ("applies", _AP_BINDING, "wrong", "binding"),
    ("applies", _ap('rule["binding"] == True'), "wrong", "binding"),
    ("applies", _AP_WRITERS, "wrong", "writers"),
    ("applies", _AP_SECTOR, "wrong", "sector"),
    ("applies", _ap('"all" == sector'), "wrong", "sector"),
    ("applies", _ap("rule[sectors] == \"all\""), "error", "quotes"),
    ("applies", _AP_SOFT, "almost", None),
    ("applies", _ap('rule["name"] == "AI Act"'), "almost", None),
    ("applies", _ap("True"), "wrong", None),
    ("applies", _ap('rule["sectors"] == "all'), "error", None),
    ("applies", _AP.replace("def applies(rule, sector):", "def applies(rule):"), "error", "arguments"),
    ("applies", _AP.replace("    return sector in rule[\"sectors\"]",
                            "    if sector == -1:\n        return sector in rule[\"sectors\"]"), "wrong", "unreached"),
    ("applies", _AP.replace("return ", "found = "), "wrong", "no-return"),
    ("applies", _AP.replace("    return sector in rule[\"sectors\"]", "    print(sector in rule[\"sectors\"])"),
     "wrong", "prints"),
    ("applies", _AP.replace("    return sector in rule[\"sectors\"]",
                            "    more = ...\n    return sector in rule[\"sectors\"]"), "wrong", "dots-left"),
    ("applies", "x = 1\n", "wrong", "no-function"),
    ("techniques", _TN_START, "empty", None),
    ("techniques", "", "empty", None),
    ("techniques", _TN, "correct", None),
    ("techniques", _tn("technique.lower() in text.lower()"), "correct", None),
    ("techniques", _tn("text.lower().count(technique) > 0"), "correct", None),
    ("techniques", _TN_FLIPPED, "wrong", "flipped"),
    ("techniques", _tn("text.lower() in technique"), "wrong", "flipped"),
    ("techniques", _tn("technique in text.lower"), "error", "method"),
    ("techniques", _TN_CASE, "almost", None),
    ("techniques", _tn("technique.lower() in text"), "almost", None),
    ("techniques", _tn("technique == text"), "wrong", None),
    ("techniques", _tn("technique in text.lower("), "error", None),
    ("techniques", _TN.replace("def techniques_named(text, techniques):", "def techniques_named(text):"), "error",
     "arguments"),
    ("techniques", _TN.replace("    return found", "    if found == -1:\n        return found"), "wrong",
     "unreached"),
    ("techniques", _TN.replace("    return found", "    more = found"), "wrong", "no-return"),
    ("techniques", _TN.replace("    return found", "    print(found)"), "wrong", "prints"),
    ("techniques", _TN.replace("    return found", "    more = ...\n    return found"), "wrong", "dots-left"),
    ("techniques", "x = 1\n", "wrong", "no-function"),
]
