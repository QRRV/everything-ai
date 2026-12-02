"""Checks of the lesson law-algorithm-register: share gives per group the share of the descriptions in the Dutch
Algorithm Register in percent; top gives the organizations of one kind with the most descriptions; missing gives per
group the share of the descriptions in percent in which a field is empty.

Sources, read on 2 December 2026. This lesson is not legal advice. The sources are in Dutch; the course paraphrases
them in English.
- Ministerie van Binnenlandse Zaken en Koninkrijksrelaties (BZK), Handreiking Algoritmeregister (May 2025), from
  https://algoritmes.overheid.nl/api/media/uploads/BZK-Handreiking-Algoritmeregister-Mei25.pdf. Section 1: in
  December 2022, State Secretary Van Huffelen launched the first version of the register; since then every government
  organization can publish algorithms in it, as a means to be transparent about the algorithms it uses. Section 3.2:
  the guide uses two terms, a high-risk AI system as the AI Act defines it, and impactful algorithms, the minimum scope
  of the register, which holds the high-risk AI systems and the other algorithms it counts as impactful; high-risk AI
  systems must be placed in the register in any case. Section 3.3: the AI Act entered into force on 1 August 2024.
  Section 3.4: its tool sorts algorithms into categories A to D, A and B being the most important, and starts from
  "publish, unless", in line with "open, unless" of the open data policy. Section 3.5.1: category A, high-risk under
  the AI Act; the motion of Dekker-Abdulaziz, adopted on 13 June 2023, is about the central government, and one main
  point is that all new high-risk AI systems must be placed in the register. Section 3.5.2: category B, impact on the
  people concerned, when (1) a process has direct consequences for people or organizations, (2) one or more algorithms
  are used, and (3) they have a significant effect on the outcome, such as risk scans and fraud signals; selection for
  an inspection or a check counts as a consequence. Section 3.5.3: category C, other reasons to publish, such as
  algorithms that are complex, that are in the public debate, or about which citizens or the media often ask. Section
  3.5.4: category D, grounds for an exception, such as investigation, enforcement, defense or intelligence, which can
  mean that an algorithm is published partly or not at all. Section 4.1: at the moment, no fields are mandatory, since
  there is no legal obligation (yet); in general the register does not show empty fields on its website, except a few
  fields with a higher priority. Section 6.3: new descriptions and changes are checked by hand. Section 6.5: the data
  that organizations submit is made available under CC0. Section 6.6: BZK and ICTU never change a description without
  explicit permission; the organization stays responsible for it. Section 7.4: the aim is that all government
  organizations publish their impactful algorithms in the register, and in the end registering becomes mandatory by
  law.
- BZK, Handleiding Publicatiestandaard, version 1.0 (June 2024), from
  https://algoritmes.overheid.nl/api/media/uploads/24006-BZK-Handleiding-Publicatiestandaard-T.pdf. Section 1.1: no
  field is truly mandatory yet; empty fields are not shown on the website, except fields of a higher urgency, for which
  the website shows that the organization did not fill them in. Section 2: a field marked as mandatory, such as the
  name, the organization, the status and the publication category, must be filled before a description is published;
  a field shown always says "Veld niet ingevuld" when it is empty. The legal basis (Wettelijke basis) is not shown when
  it is empty; impact assessments (Impacttoetsen), human intervention (Menselijke tussenkomst), risk management
  (Risicobeheer), data (Gegevens) and provider (Leverancier) are shown always. Impact assessments names the assessments
  used, such as a DPIA or an IAMA, and a separate field can explain why an assessment was not done, since one may not
  have been needed. Provider: the external provider, or "Intern ontwikkeld" when it was developed in house.
- The register's own download of all current descriptions, as CSV, saved on 2 December 2026 from
  https://algoritmes.overheid.nl/api/downloads/NLD?filetype=csv: 1,683 descriptions of 359 organizations. The course's
  extract is data/algorithm-register-2026-12-02.csv, made with data/tools/make_algorithm_register.py; data/README.md
  says where it comes from. In it, the organizations filed 45 descriptions as high-risk AI systems, 733 as impactful
  and 905 as other; 1,528 are in use, 84 in development and 71 out of use.

REGISTER is that extract: one row per description, with its id, name and organization as the register gives them,
the course's kind of organization, its publication category and status in the course's words, the day its current
version was published, and for six fields 1 when the organization wrote anything in it and 0 when it is empty:
lawful_basis, impact_assessment, risks, human_oversight, data_sources and provider. A filled field can still say
little. The kind is the course's reading of the register's org_id: gm a municipality, pv a province, ws a water board,
so a joint body of other governments, mnre a ministry, zb an independent administrative body, and every other id
other. The pictures show the learner's text with html.escape.
"""
import ast
import copy
import csv
import html
import math

import pandas as pd

from everything_ai import check, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-algorithm-register"
LANGS = ("en", "nl")

# the descriptions of the Dutch Algorithm Register on 2 December 2026: data/README.md says where they come from
DATA_FILE = paths.ROOT / "data" / "algorithm-register-2026-12-02.csv"
COLUMNS = ["id", "name", "organization", "org_id", "kind", "category", "status", "published", "lawful_basis",
           "impact_assessment", "risks", "human_oversight", "data_sources", "provider"]
FIELDS = ["lawful_basis", "impact_assessment", "risks", "human_oversight", "data_sources", "provider"]
CATEGORIES = ["high-risk AI", "impactful", "other"]
STATUSES = ["in development", "in use", "out of use"]
KINDS = ["independent body", "joint body", "ministry", "municipality", "other", "province", "water board"]


def _read_register() -> pd.DataFrame:
    with open(DATA_FILE, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    df = pd.DataFrame(rows, columns=COLUMNS)
    for column in ["id"] + FIELDS:
        df[column] = df[column].astype(int)
    return df


REGISTER = _read_register()

# the groupings that the pictures of share and missing show, in this order, and the cases of top that its picture
# shows
BYS = ["category", "status", "kind"]
TOPS = [("municipality", 5), ("province", 3)]


def share(register, by):
    return 100 * register.groupby(by).size() / len(register)


def top(register, kind, n):
    return register[register["kind"] == kind]["organization"].value_counts().head(n)


def missing(register, by, field):
    return 100 * (1 - register.groupby(by)[field].mean())


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    r = REGISTER
    return {
        "descriptions": len(r),
        "organizations": r["organization"].nunique(),
        "categories": r["category"].value_counts().to_dict(),
        "statuses": r["status"].value_counts().to_dict(),
        "kinds": r["kind"].value_counts().to_dict(),
        "kind_organizations": r.groupby("kind")["organization"].nunique().to_dict(),
        "risks_mean": float(r["risks"].mean()),
        "share_category": {k: round(v, 2) for k, v in share(r, "category").items()},
        "share_status": {k: round(v, 2) for k, v in share(r, "status").items()},
        "top_municipality": top(r, "municipality", 5).to_dict(),
        "top_province": top(r, "province", 3).to_dict(),
        "missing": {f: {k: round(v, 2) for k, v in missing(r, "category", f).items()} for f in FIELDS},
        "missing_high_risk": {f: int((r[r["category"] == "high-risk AI"][f] == 0).sum()) for f in FIELDS},
        "high_risk_top": r[r["category"] == "high-risk AI"]["organization"].value_counts().head(2).to_dict(),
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
        "title": "What goes in the register?",
        "caption": "the guide's four categories, counted on 2 December 2026",
        "bands": [("A. High-risk AI system, as the AI Act defines it", [
                      "placed in the register in any case",
                      "45 descriptions"]),
                  ("B. Impactful algorithm", [
                      "direct consequences, a significant effect on the outcome",
                      "733 descriptions"]),
                  ("C. Other reasons to publish", [
                      "such as public debate, or questions that come often",
                      "905 descriptions"]),
                  ("D. Exception", [
                      "investigation, enforcement, defense, intelligence",
                      "published partly, or not at all"])],
        "alt": "What goes in the register? The four categories of the guide, and the register on 2 December 2026. "
               "A, high-risk AI system, as the AI Act defines it: placed in the register in any case, 45 "
               "descriptions. B, impactful algorithm: direct consequences, a significant effect on the outcome, 733 "
               "descriptions. C, other reasons to publish: such as public debate, or questions that come often, 905 "
               "descriptions. D, exception: investigation, enforcement, defense, intelligence, published partly, or "
               "not at all.",
    },
    "nl": {
        "title": "Wat komt er in het register?",
        "caption": "de categorieën van de handreiking, geteld op 2 december 2026",
        "bands": [("A. Hoog-risico AI-systeem volgens de AI Act", [
                      "hoe dan ook in het register",
                      "45 beschrijvingen"]),
                  ("B. Impactvol algoritme", [
                      "directe gevolgen, een significant effect op de uitkomst",
                      "733 beschrijvingen"]),
                  ("C. Andere redenen om te publiceren", [
                      "zoals het publieke debat, of vragen die vaak komen",
                      "905 beschrijvingen"]),
                  ("D. Uitzondering", [
                      "opsporing, handhaving, defensie, inlichtingen",
                      "gedeeltelijk gepubliceerd, of helemaal niet"])],
        "alt": "Wat komt er in het register? De vier categorieën van de handreiking, en het register op 2 december "
               "2026. A, hoog-risico AI-systeem volgens de AI Act: hoe dan ook in het register, 45 beschrijvingen. "
               "B, impactvol algoritme: directe gevolgen, een significant effect op de uitkomst, 733 beschrijvingen. "
               "C, andere redenen om te publiceren: zoals het publieke debat, of vragen die vaak komen, 905 "
               "beschrijvingen. D, uitzondering: opsporing, handhaving, defensie, inlichtingen, gedeeltelijk "
               "gepubliceerd, of helemaal niet.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """The four categories of the guide, A to D, with what each holds and how many descriptions it had. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top_ = _BTOP
    for head, lines in w["bands"]:
        h = _band_height(lines)
        parts += [_rect(8, top_, 314, h, "var(--ea-page)", ink3, rx=4), _t(16, top_ + 15, head, 10, 700, ink)]
        for j, line in enumerate(lines):
            parts.append(_t(16, top_ + 28 + 11 * j, line, 9, 500, ink2))
        top_ += h + _BGAP
    return _svg(top_, w["alt"], parts)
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
        "share": {
            "title": "Your share on the register",
            "intro": "A row for each group of `C.REGISTER`: per publication category, per status and per kind of "
                     "organization. The track is 100%, the bar the share of the descriptions by your `share`.",
            "none": "Here comes a row for each group, once `share(register, by)` gives back a Series with a number "
                    "for each group.",
            "right": "Right: 2.7% of the descriptions are high-risk AI systems, 43.6% impactful and 53.8% other. Nine "
                     "in ten are in use, and almost two in three come from municipalities.",
            "off": "The bars with a dashed line differ from what the course gives: per group, the number of "
                   "descriptions as a percentage of all of them.",
            "elsewhere": "Right for the whole register, but not for the other tables of the check. Does your function "
                         "divide by the number of rows of `register`, and not by a fixed number?",
            "fraction": "Your bars are almost empty: your shares run from 0 to 1. What do you multiply them by to get "
                        "a percentage?",
            "counts": "Your bars are full or far too long: your function gives the number of descriptions per group. "
                      "What do you divide it by?",
        },
        "top": {
            "title": "Your top on the register",
            "intro": "The organizations that your `top` gives for the municipalities, top 5, and for the provinces, "
                     "top 3, with their number of descriptions.",
            "none": "Here comes a row for each organization, once `top(register, kind, n)` gives back a Series with a "
                    "number for each organization.",
            "right": "Right: Amsterdam has 72 descriptions, Den Haag 55 and Utrecht 45. Among the provinces, "
                     "Groningen leads with 15. A long list says how much an organization published, not how much it "
                     "uses.",
            "off": "The rows with a dashed line differ from what the course gives: the organizations of one kind with "
                   "the most descriptions, and their counts.",
            "elsewhere": "Right for these two cases, but not for the other cases of the check. Does your function use "
                         "`kind` and `n`, and not fixed values?",
            "all_kinds": "Your rows hold organizations of every kind, such as the tax office. Which rows do you keep "
                         "first?",
            "long": "Your function gives every organization of the kind, not only the first `n`. Which method keeps "
                    "the first rows?",
            "empty": "Your function gives no organization at all. Does it compare the column `\"kind\"` with the value "
                     "in `kind`, and not with the text \"kind\"?",
        },
        "missing": {
            "title": "Your missing on the register",
            "intro": "A row for each field, a column for each publication category: by your `missing`, the "
                     "share of the descriptions in which the field is empty. The track is 100%.",
            "none": "Here comes a row for each field, once `missing(register, by, field)` gives back a Series with a "
                    "number for each group.",
            "right": "Right: an impact assessment is missing from 53.3% of the high-risk AI systems, a lawful basis "
                     "from 26.7% and the risks from 15.6%. Human oversight is almost always filled in.",
            "off": "The cells with a dashed line differ from what the course gives: per group, the share of the "
                   "descriptions with a 0 in the field, in percent.",
            "elsewhere": "Right for the publication categories, but not for the other groupings of the check. Does "
                         "your function group by `by`, and not by a fixed column?",
            "filled": "Your bars show the opposite: the share in which the field is filled. What do you take away "
                      "from 1 to get the empty share?",
            "fraction": "Your bars are almost empty: your shares run from 0 to 1. What do you multiply them by to get "
                        "a percentage?",
        },
        "yours": {"share": "yours: share", "top": "yours: top", "missing": "yours: empty"},
        "bys": {"category": "per publication category", "status": "per status", "kind": "per kind of organization"},
        "groups": {"high-risk AI": "high-risk AI", "impactful": "impactful", "other": "other",
                   "in development": "in development", "in use": "in use", "out of use": "out of use",
                   "independent body": "independent body", "joint body": "joint body", "ministry": "ministry",
                   "municipality": "municipality", "province": "province", "water board": "water board"},
        "kind_other": "other kind",
        "fields": {"lawful_basis": "lawful basis", "impact_assessment": "impact assessment", "risks": "risks",
                   "human_oversight": "human oversight", "data_sources": "data sources", "provider": "provider"},
        "tops": {"municipality": "municipalities, top {n}", "province": "provinces, top {n}"},
        "nothing": "no organization",
        "more": "and {n} more",
        "missing_value": "missing",
        "alt": {"share": "Your share on the register: {rows}.",
                "top": "Your top on the register: {rows}.",
                "missing": "Your missing on the register: {rows}."},
    },
    "nl": {
        "share": {
            "title": "Je share op het register",
            "intro": "Een rij voor elke groep van `C.REGISTER`: per publicatiecategorie, per status en per soort "
                     "organisatie. De baan is 100%, de balk het deel van de beschrijvingen volgens je `share`.",
            "none": "Hier komt een rij voor elke groep, zodra `share(register, by)` een Series teruggeeft met een "
                    "getal voor elke groep.",
            "right": "Goed: 2,7% van de beschrijvingen zijn hoog-risico AI-systemen, 43,6% impactvol en 53,8% overig. "
                     "Negen op de tien zijn in gebruik, en bijna twee op de drie komen van gemeenten.",
            "off": "De balken met een stippellijn verschillen van wat de course geeft: per groep het aantal "
                   "beschrijvingen als percentage van alle beschrijvingen.",
            "elsewhere": "Goed voor het hele register, maar niet voor de andere tabellen van de check. Deelt je "
                         "functie door het aantal rijen van `register`, en niet door een vast getal?",
            "fraction": "Je balken zijn bijna leeg: je delen lopen van 0 tot 1. Waarmee vermenigvuldig je de delen om een "
                        "percentage te krijgen?",
            "counts": "Je balken zijn vol of veel te lang: je functie geeft het aantal beschrijvingen per groep. "
                      "Waardoor deel je dat aantal?",
        },
        "top": {
            "title": "Je top op het register",
            "intro": "De organisaties die je `top` geeft voor de gemeenten, top 5, en voor de provincies, top 3, met "
                     "het aantal beschrijvingen van elke organisatie.",
            "none": "Hier komt een rij voor elke organisatie, zodra `top(register, kind, n)` een Series teruggeeft met "
                    "een getal voor elke organisatie.",
            "right": "Goed: Amsterdam heeft 72 beschrijvingen, Den Haag 55 en Utrecht 45. Bij de provincies staat "
                     "Groningen bovenaan met 15. Een lange lijst zegt hoeveel een organisatie publiceerde, niet "
                     "hoeveel algoritmes de organisatie gebruikt.",
            "off": "De rijen met een stippellijn verschillen van wat de course geeft: de organisaties van één soort "
                   "met de meeste beschrijvingen, en de aantallen.",
            "elsewhere": "Goed voor deze twee gevallen, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `kind` en `n`, en geen vaste waarden?",
            "all_kinds": "Je rijen bevatten organisaties van elke soort, zoals de Belastingdienst. Welke rijen houd je "
                         "eerst over?",
            "long": "Je functie geeft elke organisatie van de soort, niet alleen de eerste `n`. Welke methode houdt "
                    "de eerste rijen over?",
            "empty": "Je functie geeft helemaal geen organisatie. Vergelijkt je functie de kolom `\"kind\"` met de "
                     "waarde in `kind`, en niet met de tekst \"kind\"?",
        },
        "missing": {
            "title": "Je missing op het register",
            "intro": "Een rij voor elk veld, een kolom voor elke publicatiecategorie: volgens je `missing` het deel "
                     "van de beschrijvingen waarin het veld leeg is. De baan is 100%.",
            "none": "Hier komt een rij voor elk veld, zodra `missing(register, by, field)` een Series teruggeeft met "
                    "een getal voor elke groep.",
            "right": "Goed: bij 53,3% van de hoog-risico AI-systemen ontbreekt een impacttoets, bij 26,7% een "
                     "wettelijke basis en bij 15,6% de risico's. Menselijke tussenkomst is bijna altijd ingevuld.",
            "off": "De vakjes met een stippellijn verschillen van wat de course geeft: per groep het deel van de "
                   "beschrijvingen met een 0 in het veld, in procenten.",
            "elsewhere": "Goed voor de publicatiecategorieën, maar niet voor de andere groeperingen van de check. "
                         "Groepeert je functie op `by`, en niet op een vaste kolom?",
            "filled": "Je balken laten het omgekeerde zien: het deel waarin het veld ingevuld is. Wat haal je van 1 af "
                      "om het lege deel te krijgen?",
            "fraction": "Je balken zijn bijna leeg: je delen lopen van 0 tot 1. Waarmee vermenigvuldig je de delen om een "
                        "percentage te krijgen?",
        },
        "yours": {"share": "jouw antwoord: deel", "top": "jouw antwoord: top", "missing": "jouw antwoord: leeg"},
        "bys": {"category": "per publicatiecategorie", "status": "per status", "kind": "per soort organisatie"},
        "groups": {"high-risk AI": "hoog-risico AI", "impactful": "impactvol", "other": "overig",
                   "in development": "in ontwikkeling", "in use": "in gebruik", "out of use": "buiten gebruik",
                   "independent body": "zbo", "joint body": "samenwerkingsverband", "ministry": "ministerie",
                   "municipality": "gemeente", "province": "provincie", "water board": "waterschap"},
        "kind_other": "andere soort",
        "fields": {"lawful_basis": "wettelijke basis", "impact_assessment": "impacttoetsen", "risks": "risicobeheer",
                   "human_oversight": "menselijke tussenkomst", "data_sources": "gegevens",
                   "provider": "leverancier"},
        "tops": {"municipality": "gemeenten, top {n}", "province": "provincies, top {n}"},
        "nothing": "geen organisatie",
        "more": "en nog {n}",
        "missing_value": "ontbreekt",
        "alt": {"share": "Je share op het register: {rows}.",
                "top": "Je top op het register: {rows}.",
                "missing": "Je missing op het register: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _same_groups(a, b) -> bool:
    """The same groups with the same numbers, in any order: two Series with the same labels, and under each label
    the same value. A Series is never the same as anything else; two values that are not Series, such as two numbers,
    compare as values."""
    if not isinstance(a, pd.Series) and not isinstance(b, pd.Series):
        return check.same_value(a, b)
    if not (isinstance(a, pd.Series) and isinstance(b, pd.Series)):
        return False
    da, db = {str(k): v for k, v in a.items()}, {str(k): v for k, v in b.items()}
    if len(da) != len(a) or len(db) != len(b) or da.keys() != db.keys():
        return False
    return all(check.same_value(da[k].item() if hasattr(da[k], "item") else da[k],
                                db[k].item() if hasattr(db[k], "item") else db[k]) for k in da)


def _number_text(v) -> str:
    """A number as a message shows it: a count as 72, a share rounded to two decimals, a missing value as nan."""
    if isinstance(v, float) and math.isnan(v):
        return "nan"
    if isinstance(v, float):
        return f"{v:.1f}" if v.is_integer() else f"{round(v, 2):g}"
    return str(v)


_SHOWN = 8   # the most groups a message writes out


def _shown(v):
    """{got} and {want} in a message: a Series as its groups and numbers, a table by its number of rows."""
    if isinstance(v, pd.DataFrame):
        return {"en": f"a table of {len(v)} rows", "nl": f"een tabel van {len(v)} rijen"}
    if isinstance(v, pd.Series):
        items = list(v.items())
        if not pd.api.types.is_numeric_dtype(v) or pd.api.types.is_bool_dtype(v):
            return {"en": f"a Series of {len(v)} values that are not numbers",
                    "nl": f"een Series van {len(v)} waarden die geen getallen zijn"}
        text_ = ", ".join(f'"{k}": {_number_text(x.item() if hasattr(x, "item") else x)}' for k, x in items[:_SHOWN])
        if len(items) <= _SHOWN:
            return "{" + text_ + "}"
        return {"en": "{" + text_ + f", …}} ({len(items)} values in all)",
                "nl": "{" + text_ + f", …}} ({len(items)} waarden in totaal)"}
    return check._as_value(v)


def _elsewhere(seen, fn, course, compare) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(compare(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _group_values(got) -> dict | None:
    """The learner's Series as {group: number}, or None when it is not a Series of numbers."""
    if not isinstance(got, pd.Series):
        return None
    out = {}
    for k, v in got.items():
        v = v.item() if hasattr(v, "item") else v
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return None
        out[str(k)] = float(v)
    return out


def _same_number(a, b) -> bool:
    if a is None or b is None:
        return False
    if math.isnan(a) or math.isnan(b):
        return math.isnan(a) and math.isnan(b)
    return abs(a - b) <= 1e-6 * max(1.0, abs(b))


def _percent(v, lang: str) -> str:
    text_ = f"{v:.1f}%"
    return text_.replace(".", ",") if lang == "nl" else text_


def _bar(x: float, y: float, track: float, part: float, right_: bool, h: float = 10.0, pad: float = 2.5) -> list:
    """A track of width `track` and, in it, the learner's bar of `part` (0 to 1): blue when it is right, in the
    color of a mistake with a dashed frame when it is not."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = [_rect(x, y, track, h, "none", ink3, rx=2),
           _rect(x, y, track * max(0.0, min(part, 1.0)), h, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                 pred if right_ else loss, rx=2)]
    if not right_:
        out.append(_rect(x - pad, y - pad, track + 2 * pad, h + 2 * pad, "none", ink, "2 1.5", rx=3))
    return out


def _note_for(w, notes: list, got_all: dict, cases: list) -> str | None:
    """The note of the first known mistake whose numbers the learner's are, on every case of the picture."""
    for key, make in notes:
        if all(got_all.get(c) is not None and (want := _group_values(make(REGISTER, *c))) is not None
               and set(got_all[c]) == set(want) and all(_same_number(got_all[c][k], v) for k, v in want.items())
               for c in cases):
            return _note(w[key], _LOSS_UI)
    return None


_GY0, _GROW, _GHEAD = 22.0, 17.0, 16.0   # the picture of share: first row, row height, room for a heading
_GX, _GW = 130.0, 140.0                  # the track of each bar: its left side and its width


def share_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["share"]
    fn = _fn(seen)
    got = {}
    for by in BYS:
        values = None if fn is None else _group_values(_call(lambda by=by: fn(REGISTER.copy(), by)))
        if values is None:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[(by,)] = values
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    y = _GY0
    for by in BYS:
        want = share(REGISTER, by)
        parts.append(_t(8, y + 9, words_["bys"][by], 9.5, 700, ink))
        y += _GHEAD
        for group, w_ in want.items():
            mine = got[(by,)].get(str(group))
            right_ = _same_number(mine, float(w_))
            off = off or not right_
            label = words_["groups"][str(group)] if not (by == "kind" and group == "other") else words_["kind_other"]
            shown = words_["missing_value"] if mine is None else _percent(mine, lang)
            parts.append(_t(16, y + 9, label, 9, 500, ink2))
            parts += _bar(_GX, y + 1, _GW, 0.0 if mine is None or math.isnan(mine) else mine / 100, right_)
            parts.append(_t(322, y + 9.5, shown, 9, 700, pred if right_ else loss, "end"))
            alt_rows.append(f"{label}: {shown}")
            y += _GROW
        off = off or set(got[(by,)]) != {str(g) for g in want.index}
        y += 4
    parts.insert(0, _t(322, 11, words_["yours"]["share"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def fraction(register, by):
            return register.groupby(by).size() / len(register)

        def counts(register, by):
            return register.groupby(by).size()

        note = _note_for(w, [("fraction", fraction), ("counts", counts)], got, [(by,) for by in BYS]) or \
            _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, share, _same_groups):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["share"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 4, alt, parts) + note, alt=w["title"])


_TROW, _TMAX_ROWS = 26.0, 8   # the picture of top: the height of a row, and the most rows it draws per case


def _short(name: str, most: int = 44) -> str:
    return name if len(name) <= most else name[:most - 1] + "…"


def top_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["top"]
    fn = _fn(seen)
    got = {}
    for kind, n in TOPS:
        values = None if fn is None else _group_values(_call(lambda kind=kind, n=n: fn(REGISTER.copy(), kind, n)))
        if values is None:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[(kind, n)] = values
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    y = 22.0
    for kind, n in TOPS:
        want = {str(k): float(v) for k, v in top(REGISTER, kind, n).items()}
        mine = got[(kind, n)]
        off = off or set(mine) != set(want)
        scale = max(list(want.values()) + list(mine.values()) + [1.0])
        parts.append(_t(8, y + 9, words_["tops"][kind].format(n=n), 9.5, 700, ink))
        y += _GHEAD
        if not mine:
            parts.append(_t(16, y + 9, words_["nothing"], 9, 700, loss))
            alt_rows.append(words_["nothing"])
            y += _GROW
        for k, (name, v) in enumerate(mine.items()):
            if k == _TMAX_ROWS:
                parts.append(_t(16, y + 9, words_["more"].format(n=len(mine) - _TMAX_ROWS), 9, 700, loss))
                y += _GROW
                break
            right_ = name in want and _same_number(v, want[name])
            off = off or not right_
            parts.append(_t(16, y + 8, _short(name), 9, 500, ink2))
            # the frame of a wrong bar stays clear of the name above it
            parts += _bar(16, y + 13, 250, v / scale if v > 0 else 0.0, right_, 8, 1.5)
            parts.append(_t(322, y + 20, f"{v:g}", 9, 700, pred if right_ else loss, "end"))
            alt_rows.append(f"{name}: {v:g}")
            y += _TROW
        y += 4
    parts.insert(0, _t(322, 11, words_["yours"]["top"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def all_kinds(register, kind, n):
            return register["organization"].value_counts().head(n)

        def long(register, kind, n):
            return register[register["kind"] == kind]["organization"].value_counts()

        if all(not got[c] for c in got):
            note = _note(w["empty"], _LOSS_UI)
        else:
            note = _note_for(w, [("all_kinds", all_kinds), ("long", long)], got, TOPS) or _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, top, _same_groups):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["top"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 4, alt, parts) + note, alt=w["title"])


_MY0, _MROW, _MX, _MCOL, _MTRACK = 34.0, 27.0, 124.0, 68.0, 58.0   # the grid of missing


def missing_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["missing"]
    fn = _fn(seen)
    got = {}
    for field in FIELDS:
        values = None if fn is None else _group_values(
            _call(lambda field=field: fn(REGISTER.copy(), "category", field)))
        if values is None:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[("category", field)] = values
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    for j, category in enumerate(CATEGORIES):
        parts.append(_t(_MX + _MCOL * j + _MTRACK / 2, 30, words_["groups"][category], 9, 700, ink, "middle"))
    y = _MY0
    for field in FIELDS:
        want = missing(REGISTER, "category", field)
        mine_all = got[("category", field)]
        off = off or set(mine_all) != set(CATEGORIES)
        parts.append(_t(8, y + 9, words_["fields"][field], 9, 500, ink2))
        cells = []
        for j, category in enumerate(CATEGORIES):
            mine = mine_all.get(category)
            right_ = _same_number(mine, float(want[category]))
            off = off or not right_
            x = _MX + _MCOL * j
            parts += _bar(x, y + 2, _MTRACK, 0.0 if mine is None or math.isnan(mine) else mine / 100, right_, 8)
            shown = words_["missing_value"] if mine is None else _percent(mine, lang)
            parts.append(_t(x + _MTRACK / 2, y + 21, shown, 8.5, 700, pred if right_ else loss, "middle"))
            cells.append(f"{words_['groups'][category]} {shown}")
        alt_rows.append(f"{words_['fields'][field]}: " + ", ".join(cells))
        y += _MROW
    parts.insert(0, _t(322, 11, words_["yours"]["missing"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def filled(register, by, field):
            return 100 * register.groupby(by)[field].mean()

        def fraction(register, by, field):
            return 1 - register.groupby(by)[field].mean()

        note = _note_for(w, [("filled", filled), ("fraction", fraction)], got, list(got)) or _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, missing, _same_groups):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["missing"].format(rows="; ".join(alt_rows))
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

class Table:
    """A table of the lesson's, written in the check's messages by its name, such as C.REGISTER; the learner's
    function gets its own copy."""

    def __init__(self, df: pd.DataFrame, name: str):
        self.df, self.name = df, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.df.copy()


_REGISTER = Table(REGISTER, "C.REGISTER")
_FIRST = Table(REGISTER.head(300), "C.REGISTER.head(300)")
_LAST = Table(REGISTER.tail(200), "C.REGISTER.tail(200)")


# exercise 1: share, the share of the descriptions per group, in percent
def _sh(fill: str) -> str:
    return f"def share(register, by):\n    return {fill}\n"


_SH_START = _sh("...")
_SH = _sh("100 * register.groupby(by).size() / len(register)")
_SH_RETURN = "    return 100 * register.groupby(by).size() / len(register)\n"
_SH_FIXED = _sh("100 * register.groupby(by).size() / 1683")
_SH_FRACTION = _sh("register.groupby(by).size() / len(register)")
_SH_COUNTS = _sh("register.groupby(by).size()")
_SH_TABLE = _sh("100 * register.groupby(by).count() / len(register)")
_SH_QUOTED = _sh('100 * register.groupby("by").size() / len(register)')
_SH_BARE = _sh("100 * register.groupby(category).size() / len(register)")


# exercise 2: top, the organizations of one kind with the most descriptions
def _tp(fill: str) -> str:
    return f"def top(register, kind, n):\n    return {fill}\n"


_TP_START = _tp("...")
_TP = _tp('register[register["kind"] == kind]["organization"].value_counts().head(n)')
_TP_RETURN = '    return register[register["kind"] == kind]["organization"].value_counts().head(n)\n'
_TP_FIVE = _tp('register[register["kind"] == kind]["organization"].value_counts().head(5)')
_TP_ALL = _tp('register["organization"].value_counts().head(n)')
_TP_LONG = _tp('register[register["kind"] == kind]["organization"].value_counts()')
_TP_ROWS = _tp('register[register["kind"] == kind].head(n)')
_TP_QUOTED = _tp('register[register["kind"] == "kind"]["organization"].value_counts().head(n)')
_TP_KINDS = _tp('register["kind"].value_counts().head(n)')
_TP_FEWEST = _tp('register[register["kind"] == kind]["organization"].value_counts().tail(n)')
_TP_COLUMN = _tp('register[register[kind] == kind]["organization"].value_counts().head(n)')
_TP_KEY = _tp('register[register["kind"] == kind]["org"].value_counts().head(n)')


# exercise 3: missing, the share of the descriptions per group in which a field is empty, in percent
def _ms(fill: str) -> str:
    return f"def missing(register, by, field):\n    return {fill}\n"


_MS_START = _ms("...")
_MS = _ms("100 * (1 - register.groupby(by)[field].mean())")
_MS_RETURN = "    return 100 * (1 - register.groupby(by)[field].mean())\n"
_MS_FIXED = _ms('100 * (1 - register.groupby("category")[field].mean())')
_MS_FILLED = _ms("100 * register.groupby(by)[field].mean()")
_MS_FRACTION = _ms("1 - register.groupby(by)[field].mean()")
_MS_HUNDRED = _ms("100 - register.groupby(by)[field].mean()")
_MS_SUM = _ms("register.groupby(by)[field].sum()")
_MS_OF_ALL = _ms("100 * (register.groupby(by).size() - register.groupby(by)[field].sum()) / len(register)")
_MS_TEXT_MEAN = _ms("100 * (1 - register.groupby(by).mean()[field])")
_MS_QUOTED_FIELD = _ms('100 * (1 - register.groupby(by)["field"].mean())')
_MS_QUOTED = _ms('100 * (1 - register.groupby("by")[field].mean())')

# In the visible cases of share, the table is the whole register, of 1,683 rows, so that dividing by 1683 gives the
# same; the hidden cases have the first 300 and the last 200 rows. The visible case of top asks for five
# municipalities, so that a fixed head(5) gives the same; the hidden cases ask for three provinces, two ministries,
# one independent body, and three municipalities among the first 300 rows. The visible cases of missing group by the
# publication category, so that a fixed "category" gives the same; the hidden cases group by kind and by status too.


def _quoted_by(e: BaseException) -> bool:
    """A KeyError from grouping by the text "by" instead of the name by."""
    return isinstance(e, KeyError) and str(e) == "'by'"


def _bare(e: BaseException) -> bool:
    """A NameError from a column name without quotes, such as `category`."""
    return isinstance(e, NameError) and any(f"'{c}'" in str(e) for c in COLUMNS)


def _kind_column(e: BaseException) -> bool:
    """A KeyError from using the value of kind as a column name, as in `register[kind]`."""
    return isinstance(e, KeyError) and str(e).strip("'\"") in KINDS


def _quoted_field(e: BaseException) -> bool:
    """A KeyError from picking the column "field" instead of the column whose name is in field."""
    return isinstance(e, KeyError) and "field" in str(e)


def _missing_column(e: BaseException) -> bool:
    return isinstance(e, KeyError)


def _text_mean(e: BaseException) -> bool:
    return isinstance(e, TypeError) and "does not support operation 'mean'" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

_COLUMN_LIST = ("`\"id\"`, `\"name\"`, `\"organization\"`, `\"org_id\"`, `\"kind\"`, `\"category\"`, `\"status\"`, "
                "`\"published\"` and the six fields")
_COLUMN_LIST_NL = ("`\"id\"`, `\"name\"`, `\"organization\"`, `\"org_id\"`, `\"kind\"`, `\"category\"`, `\"status\"`, "
                   "`\"published\"` en de zes velden")

_QUOTED = Mistake("quoted", error=_quoted_by,
                  en="With `{call}`, your function stops with a `KeyError` for `'by'`: with quotes, `\"by\"` is the "
                     "piece of text by, and the table has no column of that name. How do you use the name `by` that "
                     "the check gives?",
                  nl="Met `{call}` stopt je functie met een `KeyError` voor `'by'`: met aanhalingstekens is `\"by\"` het "
                     "stuk tekst by, en de tabel heeft geen kolom met deze naam. Hoe gebruik je de naam `by` die de "
                     "check meegeeft?")
_BARE = Mistake("bare", error=_bare,
                en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads a column name "
                   "as a name of its own, and that name does not exist. The check gives the column in `by`: how do "
                   "you use it?",
                nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python een "
                   "kolomnaam als een eigen naam, en zo'n naam bestaat niet in je functie. De check geeft de kolom "
                   "mee in `by`: hoe gebruik je deze kolom?")
_KEY = Mistake("key", error=_missing_column,
               en="With `{call}`, your function stops with a `KeyError`: that column is not in the table. The columns "
                  "are " + _COLUMN_LIST + ". Which one do you need?",
               nl="Met `{call}` stopt je functie met een `KeyError`: deze kolom staat niet in de tabel. De kolommen zijn "
                  + _COLUMN_LIST_NL + ". Welke kolom heb je nodig?")


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "share": FunctionBox(
        name="share",
        function="share",
        start=_SH_START,
        solution=_SH,
        visible=[(_REGISTER, "category"), (_REGISTER, "status")],
        hidden=[(_REGISTER, "kind"), (_FIRST, "category"), (_LAST, "status")],
        compare=_same_groups,
        show=_shown,
        first=[_DOTS],
        picture=share_picture,
        mistakes=[
            _QUOTED,
            _BARE,
            _KEY,
            Mistake("fraction", wrong=_SH_FRACTION,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your shares run from 0 to 1, and the "
                       "check asks for percentages, from 0 to 100. What do you multiply a share by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je delen lopen van 0 tot 1, en de check "
                       "vraagt om percentages, van 0 tot 100. Waarmee vermenigvuldig je een deel?"),
            Mistake("counts", wrong=_SH_COUNTS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the descriptions per "
                       "group, and the check asks for their share of all descriptions. What do you divide by, and "
                       "multiply by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de beschrijvingen per groep, "
                       "en de check vraagt om het deel van alle beschrijvingen. Waardoor deel je, en waarmee "
                       "vermenigvuldig je?"),
            Mistake("table", wrong=_SH_TABLE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `.count()` on the groups counts every "
                       "column apart, and gives a table. Which method gives one number per group, the number of rows?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `.count()` op de groepen telt elke kolom "
                       "apart, en geeft een tabel. Welke methode geeft één getal per groep, het aantal rijen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with, per group of `by`, the number of rows of `register` as a "
                            "percentage of all its rows.",
                      "nl": "Vervang de `...` door, per groep van `by`, het aantal rijen van `register` als "
                            "percentage van alle rijen."},
            "arguments": _args_text("register, by", {"en": "a table and the name of a column",
                                                     "nl": "een tabel en de naam van een kolom"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function count the rows "
                            "per group of `by`, divide by the number of rows of `register`, and multiply by 100?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je functie de rijen per groep van "
                            "`by`, deelt je functie door het aantal rijen van `register`, en vermenigvuldigt je "
                            "functie met 100?"},
            "almost": {"en": "Right for `C.REGISTER`, which has 1,683 rows. But `{call}` gives `{got}`, and it should "
                             "give `{want}`. Does your function divide by the number of rows of the table it gets?",
                       "nl": "Goed voor `C.REGISTER`, met 1.683 rijen. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Deelt je functie door het aantal rijen van de tabel in `register`, en "
                             "niet door een vast getal?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which kind of organization wrote most of the "
                              "register?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke soort organisatie schreef het "
                              "grootste deel van het register?"},
        },
    ),
    "top": FunctionBox(
        name="top",
        function="top",
        start=_TP_START,
        solution=_TP,
        visible=[(_REGISTER, "municipality", 5)],
        hidden=[(_REGISTER, "province", 3), (_REGISTER, "ministry", 2), (_REGISTER, "independent body", 1),
                (_FIRST, "municipality", 3)],
        compare=_same_groups,
        show=_shown,
        first=[_DOTS],
        picture=top_picture,
        mistakes=[
            Mistake("kind-column", error=_kind_column,
                    en="With `{call}`, your function stops with a `KeyError`: it uses the value of `kind`, such as "
                       "`\"municipality\"`, as the name of a column. The kind of each row is in the column "
                       "`\"kind\"`: how do you compare that column with `kind`?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: je functie gebruikt de waarde van `kind`, "
                       "zoals `\"municipality\"`, als naam van een kolom. De soort van elke rij staat in de kolom "
                       "`\"kind\"`: hoe vergelijk je deze kolom met `kind`?"),
            _KEY,
            Mistake("all-kinds", wrong=_TP_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the organizations "
                       "of every kind, so the tax office or Amsterdam can show up anywhere. How do you first keep the "
                       "rows of the kind in `kind`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de organisaties van elke "
                       "soort, en dan kan de Belastingdienst of Amsterdam overal opduiken. Hoe houd je eerst de rijen "
                       "van de soort in `kind` over?"),
            Mistake("long", wrong=_TP_LONG,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives every organization "
                       "of the kind, and the check asks for the first `n`. Which method keeps the first values of a "
                       "Series?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft elke organisatie van de "
                       "soort, en de check vraagt om de eerste `n`. Welke methode houdt de eerste waarden van een "
                       "Series over?"),
            Mistake("rows", wrong=_TP_ROWS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the first rows of "
                       "the kind, and not a count per organization. Which method counts how often each organization "
                       "appears?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de eerste rijen van de "
                       "soort, en geen telling per organisatie. Welke methode telt hoe vaak elke organisatie "
                       "voorkomt?"),
            Mistake("quoted-kind", wrong=_TP_QUOTED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares the column with "
                       "the piece of text `\"kind\"`, and no row has that kind. How do you use the name `kind` that "
                       "the check gives?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt de kolom met het stuk "
                       "tekst `\"kind\"`, en geen enkele rij heeft deze soort. Hoe gebruik je de naam `kind` die de "
                       "check meegeeft?"),
            Mistake("kinds", wrong=_TP_KINDS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the kinds, and not "
                       "the organizations within one kind. Which column holds the organizations?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de soorten, en niet de "
                       "organisaties binnen één soort. Welke kolom bevat de organisaties?"),
            Mistake("fewest", wrong=_TP_FEWEST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the last values, the "
                       "organizations with the fewest descriptions. `value_counts` puts the most frequent first: "
                       "which end do you keep?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt de laatste waarden over, "
                       "de organisaties met de minste beschrijvingen. `value_counts` zet de vaakste eerst: welk eind "
                       "houd je over?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the first `n` counts of `\"organization\"`, among the rows of "
                            "`register` whose `\"kind\"` is `kind`.",
                      "nl": "Vervang de `...` door de eerste `n` tellingen van `\"organization\"`, in de rijen van "
                            "`register` met `kind` als `\"kind\"`."},
            "arguments": _args_text("register, kind, n", {"en": "a table, a kind and a number",
                                                          "nl": "een tabel, een soort en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep the rows of "
                            "the kind `kind`, count how often each organization appears, and keep the first `n`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie de rijen van de soort "
                            "`kind` over, telt je functie hoe vaak elke organisatie voorkomt, en houdt je functie de "
                            "eerste `n` over?"},
            "almost": {"en": "Right for the case the check shows first, five municipalities. But `{call}` gives "
                             "`{got}`, and it should give `{want}`. Does your function use `kind` and `n`, and not "
                             "fixed values?",
                       "nl": "Goed voor het geval dat de check als eerste laat zien, vijf gemeenten. Maar `{call}` geeft "
                             "`{got}`, en het moet `{want}` zijn. Gebruikt je functie `kind` en `n`, en geen vaste "
                             "waarden?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which province has the most descriptions?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke provincie heeft de meeste "
                              "beschrijvingen?"},
        },
    ),
    "missing": FunctionBox(
        name="missing",
        function="missing",
        start=_MS_START,
        solution=_MS,
        visible=[(_REGISTER, "category", "risks"), (_REGISTER, "category", "impact_assessment")],
        hidden=[(_REGISTER, "kind", "lawful_basis"), (_REGISTER, "status", "provider"),
                (_REGISTER, "category", "human_oversight"), (_FIRST, "category", "data_sources")],
        compare=_same_groups,
        show=_shown,
        first=[_DOTS],
        picture=missing_picture,
        mistakes=[
            _QUOTED,
            Mistake("quoted-field", error=_quoted_field,
                    en="With `{call}`, your function stops with a `KeyError`: with quotes, `\"field\"` is the piece of "
                       "text field, and the table has no column of that name. How do you use the name `field` that the "
                       "check gives?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: met aanhalingstekens is `\"field\"` het stuk "
                       "tekst field, en de tabel heeft geen kolom met deze naam. Hoe gebruik je de naam `field` die de "
                       "check meegeeft?"),
            _BARE,
            _KEY,
            Mistake("text-mean", error=_text_mean,
                    en="With `{call}`, your function stops with a `TypeError`: it takes the mean of every column, and "
                       "a column of text such as `\"name\"` has no mean. How do you pick the one column `field` first?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: je functie neemt het gemiddelde van elke "
                       "kolom, en een kolom met tekst zoals `\"name\"` heeft geen gemiddelde. Hoe kies je eerst de "
                       "ene kolom `field`?"),
            Mistake("filled", wrong=_MS_FILLED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the share in which "
                       "the field is filled, the opposite of what the check asks. A filled field holds 1: what do you "
                       "take the mean away from?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het deel waarin het veld "
                       "ingevuld is, het omgekeerde van wat de check vraagt. Een ingevuld veld bevat 1: waarvan haal "
                       "je het gemiddelde af?"),
            Mistake("fraction", wrong=_MS_FRACTION,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your shares run from 0 to 1, and the "
                       "check asks for percentages, from 0 to 100. What do you multiply a share by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je delen lopen van 0 tot 1, en de check "
                       "vraagt om percentages, van 0 tot 100. Waarmee vermenigvuldig je een deel?"),
            Mistake("hundred", wrong=_MS_HUNDRED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function takes a share from 0 to 1 "
                       "away from 100, which mixes a share and a percentage. What do you take the mean away from "
                       "first, before you multiply by 100?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie haalt een deel van 0 tot 1 van "
                       "100 af, en dat mengt een deel en een percentage. Waarvan haal je het gemiddelde eerst af, "
                       "voordat je met 100 vermenigvuldigt?"),
            Mistake("sum", wrong=_MS_SUM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the filled fields "
                       "per group, and the check asks for the share of empty ones. Which method gives the share of "
                       "the 1s?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de ingevulde velden per "
                       "groep, en de check vraagt om het deel lege velden. Welke methode geeft het deel van de enen?"),
            Mistake("of-all", wrong=_MS_OF_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the empty fields of "
                       "a group by all rows of the register, so a small group, such as the high-risk AI systems, "
                       "always looks almost complete. What should you divide by instead?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt de lege velden van een "
                       "groep door alle rijen van het register, en dan lijkt een kleine groep, zoals de hoog-risico "
                       "AI-systemen, altijd bijna volledig. Waardoor moet je in plaats daarvan delen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with, per group of `by`, the share of the rows of `register` with a 0 "
                            "in the column `field`, in percent.",
                      "nl": "Vervang de `...` door, per groep van `by`, het deel van de rijen van `register` met een 0 "
                            "in de kolom `field`, in procenten."},
            "arguments": _args_text("register, by, field", {"en": "a table and the names of two columns",
                                                            "nl": "een tabel en de namen van twee kolommen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function take per group "
                            "of `by` the mean of `field`, take it away from 1, and multiply by 100?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neemt je functie per groep van `by` het "
                            "gemiddelde van `field`, haalt je functie het gemiddelde van 1 af, en vermenigvuldigt je "
                            "functie met 100?"},
            "almost": {"en": "Right for the cases the check shows first, which group by the publication category. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Does your function group by `by`, "
                             "and not by a fixed column?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar groepeert de check op de "
                             "publicatiecategorie. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Groepeert je functie "
                             "op `by`, en niet op een vaste kolom?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which field is most often empty for the "
                              "high-risk AI systems?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk veld is het vaakst leeg bij de "
                              "hoog-risico AI-systemen?"},
        },
    ),
}

REQUIRED = ["share", "top", "missing", "basis"]

CASES = [
    ("share", _SH_START, "empty", None),
    ("share", "", "empty", None),
    ("share", _SH, "correct", None),
    ("share", _sh("100 * register[by].value_counts() / len(register)"), "correct", None),
    ("share", _sh("register[by].value_counts(normalize=True) * 100"), "correct", None),
    ("share", _sh('100 * register.groupby(by)["id"].count() / len(register)'), "correct", None),
    ("share", _SH_FIXED, "almost", None),
    ("share", _SH_FRACTION, "wrong", "fraction"),
    ("share", _SH_COUNTS, "wrong", "counts"),
    ("share", _sh("register[by].value_counts()"), "wrong", "counts"),
    ("share", _SH_TABLE, "wrong", "table"),
    ("share", _sh("100 * register.groupby(by).size()"), "wrong", None),
    ("share", _SH_QUOTED, "error", "quoted"),
    ("share", _SH_BARE, "error", "bare"),
    ("share", _sh('100 * register.groupby(by)["ids"].count() / len(register)'), "error", "key"),
    ("share", _sh("100 * register.groupby(by).size( / len(register)"), "error", None),
    ("share", _SH.replace("def share(register, by):", "def share(register):"), "error", "arguments"),
    ("share", _SH.replace(_SH_RETURN, "    if len(register) == -1:\n    " + _SH_RETURN), "wrong", "unreached"),
    ("share", _SH.replace("return ", "answer = "), "wrong", "no-return"),
    ("share", _SH.replace(_SH_RETURN, "    print(100 * register.groupby(by).size() / len(register))\n"), "wrong",
     "prints"),
    ("share", _SH + "    more = ...\n", "wrong", "dots-left"),
    ("share", "x = 1\n", "wrong", "no-function"),
    ("top", _TP_START, "empty", None),
    ("top", "", "empty", None),
    ("top", _TP, "correct", None),
    ("top", _tp('register[register["kind"] == kind].groupby("organization").size()'
                '.sort_values(ascending=False).head(n)'), "correct", None),
    ("top", _tp('register[register.kind == kind].organization.value_counts()[:n]'), "correct", None),
    ("top", _TP_FIVE, "almost", None),
    ("top", _tp('register[register["kind"] == "municipality"]["organization"].value_counts().head(n)'), "almost",
     None),
    ("top", _TP_ALL, "wrong", "all-kinds"),
    ("top", _TP_LONG, "wrong", "long"),
    ("top", _TP_ROWS, "wrong", "rows"),
    ("top", _TP_QUOTED, "wrong", "quoted-kind"),
    ("top", _TP_KINDS, "wrong", "kinds"),
    ("top", _TP_FEWEST, "wrong", "fewest"),
    ("top", _tp('register[register["kind"] == kind]["name"].value_counts().head(n)'), "wrong", None),
    ("top", _TP_COLUMN, "error", "kind-column"),
    ("top", _TP_KEY, "error", "key"),
    ("top", _tp('register[register["kind"] == kind]["organization"].value_counts().head(n'), "error", None),
    ("top", _TP.replace("def top(register, kind, n):", "def top(register, kind):"), "error", "arguments"),
    ("top", _TP.replace(_TP_RETURN, "    if len(register) == -1:\n    " + _TP_RETURN), "wrong", "unreached"),
    ("top", _TP.replace("return ", "answer = "), "wrong", "no-return"),
    ("top", _TP.replace(_TP_RETURN, '    print(register[register["kind"] == kind]["organization"].value_counts()'
                                    '.head(n))\n'), "wrong", "prints"),
    ("top", _TP + "    more = ...\n", "wrong", "dots-left"),
    ("top", "x = 1\n", "wrong", "no-function"),
    ("missing", _MS_START, "empty", None),
    ("missing", "", "empty", None),
    ("missing", _MS, "correct", None),
    ("missing", _ms("100 - 100 * register.groupby(by)[field].mean()"), "correct", None),
    ("missing", _ms("100 * (register[field] == 0).groupby(register[by]).mean()"), "correct", None),
    ("missing", _ms("100 * (1 - register.groupby(by).mean(numeric_only=True)[field])"), "correct", None),
    ("missing", _MS_FIXED, "almost", None),
    ("missing", _MS_FILLED, "wrong", "filled"),
    ("missing", _MS_FRACTION, "wrong", "fraction"),
    ("missing", _MS_HUNDRED, "wrong", "hundred"),
    ("missing", _MS_SUM, "wrong", "sum"),
    ("missing", _MS_OF_ALL, "wrong", "of-all"),
    ("missing", _ms("register.groupby(by)[field].mean()"), "wrong", None),
    ("missing", _MS_TEXT_MEAN, "error", "text-mean"),
    ("missing", _MS_QUOTED_FIELD, "error", "quoted-field"),
    ("missing", _MS_QUOTED, "error", "quoted"),
    ("missing", _ms("100 * (1 - register.groupby(category)[field].mean())"), "error", "bare"),
    ("missing", _ms('100 * (1 - register.groupby(by)[field].mean()["x"])'), "error", "key"),
    ("missing", _ms("100 * (1 - register.groupby(by)[field].mean()"), "error", None),
    ("missing", _MS.replace("def missing(register, by, field):", "def missing(register, field):"), "error",
     "arguments"),
    ("missing", _MS.replace(_MS_RETURN, "    if len(register) == -1:\n    " + _MS_RETURN), "wrong", "unreached"),
    ("missing", _MS.replace("return ", "answer = "), "wrong", "no-return"),
    ("missing", _MS.replace(_MS_RETURN, "    print(100 * (1 - register.groupby(by)[field].mean()))\n"), "wrong",
     "prints"),
    ("missing", _MS + "    more = ...\n", "wrong", "dots-left"),
    ("missing", "x = 1\n", "wrong", "no-function"),
]
