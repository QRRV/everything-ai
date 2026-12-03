# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-export-controls: tpp gives the total processing performance of a chip from its operations
per second at each bit length; under gives, for the chips below a line, how far below it they are; aggregate adds up
the total processing performance of a group of chips.

Sources, read on 3 December 2026.
- Bureau of Industry and Security (BIS), US Department of Commerce, press release of 7 October 2022, Commerce Implements
  New Export Controls on Advanced Computing and Semiconductor Manufacturing Items to the People's Republic of China
  (PRC), https://www.bis.gov/press-release/commerce-implements-new-export-controls-advanced-computing-semiconductor-manufacturing-items-peoples:
  the rule aims to "restrict the PRC's ability to obtain advanced computing chips"; it "imposes new controls on certain
  semiconductor manufacturing items"; it "Expands the scope of the Export Administration Regulations (EAR) over certain
  foreign-produced advanced computing items"; it applies "to twenty-eight existing entities on the Entity List that are
  located in the PRC"; the purpose: "advanced military systems including weapons of mass destruction". The chip
  controls took effect on 21 October 2022.
- BIS, press release of 17 October 2023, Commerce Strengthens Restrictions on Advanced Computing Semiconductors,
  Semiconductor Manufacturing Equipment, and Supercomputing Items to Countries of Concern,
  https://www.bis.gov/press-release/commerce-strengthens-restrictions-advanced-computing-semiconductors-semiconductor-manufacturing-equipment:
  the update "removes “interconnect bandwidth” as a parameter for identifying restricted chips"; a performance density
  threshold "is designed to preempt future workarounds"; it "Requires a notification for the export of certain
  additional chips with performance just below the restricted threshold." The rule, 88 FR 73458, was published on 25
  October 2023 and is in effect from 17 November 2023 (BIS, frequently asked questions of 29 December 2023, which also
  say: "‘Performance density’ is ‘TPP’ divided by ‘applicable die area’."). In that rule, BIS "replaces bits x TOPS with
  `Total processing performance' (`TPP') values" and names "the two new foreign direct product rules" of 2022.
- Hanna Dohmen and Jacob Feldgoise, A Bigger Yard, A Higher Fence: Understanding BIS's Expanded Controls on Advanced
  Computing Exports, CSET, 4 December 2023, https://cset.georgetown.edu/article/bis-2023-update-explainer/: "BIS
  removed the interconnect speed parameter (the rate at which chips talk to each other)"; "chip designers, including
  Nvidia, legally developed chips below the control thresholds"; "the original TPP threshold of 4,800"; TPP is computed
  "for all possible bit lengths, then choose the highest value", "(on dense matrices)"; 3A090.a: "a TPP of 4800 or
  more; or 2) a TPP 1600 or more and a PD of 5.92 or more"; notification for "a TPP between 2400 and 4800 and a PD
  between 1.6 and 5.92" or "a TPP of 1600 or more and a PD between 3.2 and 5.92".
- The technical note of ECCN 3A090, as quoted from the eCFR by GPUSmith, 28 October 2026,
  https://gpusmith.com/articles/en/eccn-3a090-4a090-tpp-performance-density-explained: "'Total processing performance'
  ('TPP') is 2 × 'MacTOPS' × 'bit length of the operation'", "aggregated over all processing units on the integrated
  circuit"; MacTOPS counts tera multiply-accumulate operations per second, and a data sheet counts a multiply-accumulate
  as two operations, so 2 × MacTOPS is the dense TOPS or TFLOPS of a data sheet.
- The chips, as the makers and others publish them; dense numbers, without sparsity:
  Nvidia H100 SXM, https://www.nvidia.com/en-us/data-center/h100/: FP8 3,958 and FP16 1,979 teraFLOPS "with sparsity",
  so 1979 and 989.5 dense; FP64 Tensor Core 67 teraFLOPS; NVLink 900 GB/s; memory bandwidth 3.35 TB/s.
  Nvidia H200 SXM, https://www.nvidia.com/en-us/data-center/h200/: FP8 3,958 and FP16 1,979 TFLOPS with sparsity;
  141 GB of HBM3e at 4.8 TB/s.
  Nvidia A800 80GB PCIe, Lenovo Press LP1813, https://lenovopress.lenovo.com/lp1813-thinksystem-nvidia-a800-80gb-pcie-gen4-gpu:
  FP16 312 TFLOPS (624 with sparsity), INT8 624 TOPS (1,248 with sparsity); "the NVLink on the A800 operates at 400
  GB/s".
  Nvidia H20, Matthew Connatser, Tom's Hardware, 1 February 2024: FP16 148 TFLOPS, FP8 296 TFLOPS, FP64 1 TFLOPS, 96 GB
  HBM3 at 4.0 TB/s.
  AMD Instinct MI325X, https://www.amd.com/en/products/accelerators/instinct/mi300/mi325x.html: FP16 1.3 PFLOPs (2.61
  with structured sparsity), FP8 2.61 PFLOPs, FP64 matrix 163.4 TFLOPs, 256 GB HBM3E at 6 TB/s.
  Nvidia H800, DatacenterDynamics, 2023: an H100 with its interconnect performance cut "by about half".
- BIS, press release of 13 May 2025, Department of Commerce Announces Rescission of Biden-Era Artificial Intelligence
  Diffusion Rule, Strengthens Chip-Related Export Controls: the AI Diffusion Rule of 15 January 2025, with tiers of
  countries, was to apply from 15 May 2025, and is not enforced.
- BIS, Revision to License Review Policy for Advanced Computing Commodities, 91 FR 1684, 15 January 2026, in effect the
  same day, https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm: for China and Macau, "changing it
  from a presumption of denial to a case-by-case review"; "The semiconductors covered by this rule are the Nvidia H200
  and its equivalents", "with a TPP less than 21,000, and a `total DRAM bandwidth' less than 6,500 GB/s"; shipments to
  China and Macau at most 50% of the total; a third-party test of each shipment; all other applications under a
  presumption of denial.
- BIS, Addressing Remote Access to Advanced Semiconductors, interim final rule, released 16 November 2026, in effect
  on publication on 19 November 2026 (Akin Gump, https://www.akingump.com/en/insights/alerts/bis-issues-interim-final-rule-restricting-remote-access-to-advanced-semiconductors-adding-five-countries-to-advanced-computing-license-requirements-and-formally-rescinding-ai-diffusion-rule;
  public inspection copy https://public-inspection.federalregister.gov/2026-23529.pdf): no advanced chips to a data
  center that gives companies headquartered in Country Group D:5 (which includes China) or Macau access to "more than
  12 million “aggregate TPP”"; "“Aggregate TPP” is the sum of the total processing performance of all integrated
  circuits within a group."; Indonesia, Malaysia, Singapore, Thailand and Brazil now need licenses too; it "formally
  rescinds the regulations implementing the Biden-era AI Diffusion Rule" and "revokes the tiers of countries created in
  the AI Diffusion Rule".
- The Netherlands: a national export control measure for advanced semiconductor manufacturing equipment, in force since
  1 September 2023; expanded from 7 September 2024 to more "deep ultraviolet lithography equipment"
  (https://www.government.nl/topics/international-peace-and-security/news/2024/09/06/the-netherlands-expands-export-control-measure-advanced-semiconductor-manufacturing-equipment:
  "The government will assess applications on a case-by-case basis, so this is not an export ban."; "The national
  measure applies to exports from the Netherlands to destinations outside the EU."); and from 1 April 2025 to specific
  measuring and inspection equipment, the second change of the measure
  (https://www.rijksoverheid.nl/actueel/nieuws/2025/01/15/klever-aanscherping-exportcontrole-op-geavanceerde-productieapparatuur-voor-halfgeleiders).
- Japan: Hogan Lovells, Japan's new chip equipment export rules take effect, 17 August 2023,
  https://www.hlc.com/en/publications/japans-new-chip-equipment-export-rules-take-effect: from 23 July 2023, METI
  "imposed export regulations on 23 types of advanced semiconductor manufacturing equipment"; exports to China need a
  specific license.

The total processing performance is a measure of the rules, not of what a chip does in practice: a training also
depends on memory, the links between chips and the software. Not legal advice. The pictures show the learner's numbers
and names with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-export-controls"
LANGS = ("en", "nl")

# the dense tera operations per second of five chips at each bit length, from the makers and others (see above)
FORMATS = {
    "A800": {8: 624, 16: 312},
    "H20": {8: 296, 16: 148, 64: 1},
    "H100": {8: 1979, 16: 989.5, 64: 67},
    "H200": {8: 1979, 16: 989.5},
    "MI325X": {8: 2610, 16: 1300, 64: 163.4},
}
LINE = 4800           # the TPP from which a data-center chip is controlled, since 2022 (3A090.a)
H200_LINE = 21000     # below it, with less than 6,500 GB/s of memory bandwidth, China gets a case-by-case review (2026)
SITE = 12000000       # the aggregate TPP above which a data center may not serve D:5 or Macau companies (2026)


def tpp(formats):
    best = 0
    for bits, tera_ops in formats.items():
        value = tera_ops * bits
        if value > best:
            best = value
    return best


def under(tpps, line):
    room = {}
    for name, value in tpps.items():
        if value < line:
            room[name] = line - value
    return room


def aggregate(counts, tpps):
    total = 0
    for name, count in counts.items():
        total = total + count * tpps[name]
    return total


TPPS = {name: tpp(formats) for name, formats in FORMATS.items()}   # the total processing performance of each chip
SITES = {"1000 H100": {"H100": 1000}, "500 H200, 2000 H20": {"H200": 500, "H20": 2000},
         "4000 H20": {"H20": 4000}}   # three data centers, for the picture of aggregate


def numbers() -> dict:
    """The numbers and names the text uses, worked out from the lists."""
    return {
        "tpps": dict(TPPS),
        "under_line": under(TPPS, LINE),
        "under_h200": under(TPPS, H200_LINE),
        "sites": {name: aggregate(counts, TPPS) for name, counts in SITES.items()},
        "fewest_h100": math.floor(SITE / TPPS["H100"]) + 1,
        "h20_share": TPPS["H20"] / LINE,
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
        "title": "Five chips and two lines",
        "caption": "The TPP of five chips against the lines of 2022 and 2026",
        "axis": "total processing performance (TPP)",
        "note": "TPP worked out by the course from the published numbers",
        "lines": ["4800 (2022)", "21,000 (2026)"],
        "alt": "Bars for the total processing performance of five chips: A800, 4992; H20, 2368; H100, 15,832; H200, "
               "15,832; and MI325X, 20,880. A dashed line marks the 4800 from which a chip is controlled "
               "since 2022: only the H20 stays below it. A second dashed line marks the 21,000 below which China gets "
               "a case-by-case review since January 2026: all five stay below it, the MI325X by only 120.",
    },
    "nl": {
        "title": "Vijf chips en twee grenzen",
        "caption": "De TPP van vijf chips tegen de grenzen van 2022 en 2026",
        "axis": "total processing performance (TPP)",
        "note": "TPP berekend door de course uit de gepubliceerde getallen",
        "lines": ["4800 (2022)", "21.000 (2026)"],
        "alt": "Balken voor de total processing performance van vijf chips: A800, 4992; H20, 2368; H100, 15.832; "
               "H200, 15.832; en MI325X, 20.880. Een streepjeslijn markeert de 4800 vanaf waar een chip sinds "
               "2022 onder de controle valt: alleen de H20 blijft eronder. Een tweede streepjeslijn "
               "markeert de 21.000 waaronder China sinds januari 2026 een beoordeling per geval krijgt: alle vijf "
               "blijven eronder, de MI325X met slechts 120.",
    },
}

_LX0, _LW, _LMAX = 92.0, 222.0, 22000.0   # the scale of TPP: left side, width, and its highest value


def _fmt(v: float, lang: str) -> str:
    """A number as the text writes it: whole numbers with a thousands separator from 10,000 on, others with one
    decimal; a comma for thousands in English and a point in Dutch, the other way round for decimals. A number
    from a trillion on, which no chip of the lesson comes near, in scientific notation, so it stays short."""
    if not math.isfinite(v):
        return str(v)
    if abs(v) >= 1e12:
        text_ = f"{v:.2e}"
    elif abs(v - round(v)) < 1e-6:
        text_ = f"{round(v):,}" if abs(v) >= 10000 else str(round(v))
    else:
        text_ = f"{v:,.1f}" if abs(v) >= 10000 else f"{v:.1f}"
    if lang == "nl":
        text_ = text_.replace(",", "_").replace(".", ",").replace("_", ".")
    return text_


def _x(v: float, top: float = _LMAX) -> float:
    """Where a number sits on a linear scale from 0 to top, kept on the scale."""
    if not math.isfinite(v):
        return _LX0 + _LW if v > 0 else _LX0
    return _LX0 + _LW * min(max(v, 0.0), top) / top


def _scale(y: float, ink2: str, ink3: str, lang: str, top: float = _LMAX, step: float = 5000.0,
           label=None) -> list:
    """The axis of a linear scale at height y, with a mark and a label at every step."""
    parts = [_line(_LX0, y, _LX0 + _LW, y, ink3, 1)]
    v = 0.0
    while v <= top + 1e-9:
        x = _x(v, top)
        parts += [_line(x, y, x, y + 3, ink3, 1), _t(x, y + 12, label(v) if label else _fmt(v, lang), 8, 500, ink2,
                                                       "middle")]
        v += step
    return parts


def _chip_lines(top: float, bottom: float, ink2: str, ink3: str, lang: str, labels: bool = True) -> list:
    """The dashed lines at 4800 and 21,000, with their labels above them."""
    parts = []
    for k, (value, label) in enumerate(zip((LINE, H200_LINE), IDEA_TEXT[lang]["lines"])):
        x = _x(value)
        parts.append(_line(x, top, x, bottom, ink3, 1, "3 2"))
        if labels:
            parts.append(_t(x + 2 if k == 0 else x - 2, top - 3, label, 8.5, 700, ink2, "start" if k == 0 else "end"))
    return parts


_IY0, _IROW = 58.0, 18.0   # the first row of the idea picture, and the height of a row


def idea_picture(lang: str) -> str:
    """A bar for the TPP of each of the five chips of C.TPPS, with the dashed lines at 4800 and 21,000. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    bottom = _IY0 + len(TPPS) * _IROW
    parts += _chip_lines(_IY0 - 4, bottom, ink2, ink3, lang)
    for k, (name, value) in enumerate(TPPS.items()):
        y = _IY0 + k * _IROW
        parts += [_t(8, y + 10, name, 8.5, 500, ink2),
                  _t(_LX0 - 4, y + 10, _fmt(value, lang), 8.5, 700, ink, "end"),
                  _rect(_LX0, y + 2.5, _x(value) - _LX0, 11, "var(--ea-inset)", ink2, rx=2)]
    parts += _scale(bottom + 2, ink2, ink3, lang)
    parts += [_t(_LX0 + _LW / 2, bottom + 26, w["axis"], 8, 500, ink2, "middle"),
              _t(8, bottom + 40, w["note"], 8, 500, ink3)]
    return _svg(bottom + 46, w["alt"], parts)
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
        "tpp": {
            "title": "Your tpp, chip by chip",
            "intro": "A bar for each of the five chips of `C.FORMATS`: the TPP your `tpp(formats)` gives, with the "
                     "line of 4800. A dashed outline: what the course gives, where yours differs.",
            "none": "Here come the bars, once `tpp(formats)` gives back a number.",
            "right": "Right: only the H20 stays below 4800, at 2368, and the MI325X comes highest, at 20,880.",
            "off": "The bars with a dashed outline differ from what the course gives: the highest of the trillion "
                   "operations per second times the bit length.",
            "elsewhere": "Right for the five chips, but not for the other cases of the check. Does your function use "
                         "`formats`, and not fixed numbers?",
            "eight": "Right for these five chips, whose highest TPP comes from 8-bit operations. Does your function "
                     "use `bits`, or a fixed 8?",
            "double": "Your bars are twice as long. A data sheet counts a multiply-accumulate as two operations "
                      "already: do you need the 2 of the rule once more?",
            "ops": "Your numbers are operations per second, without the bit length. What does the rule multiply them "
                   "by?",
            "plus": "Your numbers are far too small: the bit length was added, not multiplied. Which sign multiplies?",
            "count": "right for {n} of 5 chips",
        },
        "under": {
            "title": "Your under, at two lines",
            "intro": "A row for each chip of `C.TPPS`, with its TPP, and a cell for each of two lines: the room your "
                     "`under(C.TPPS, line)` gives, how far below the line the chip stays.",
            "none": "Here come the cells, once `under(tpps, line)` gives back a dict.",
            "right": "Right: below 4800 stays only the H20, and below 21,000 all five, the MI325X by only 120.",
            "off": "The cells with a dashed outline differ from what the course gives: for each chip with less than "
                   "the line, the line minus its TPP.",
            "elsewhere": "Right at these two lines, but not for the other cases of the check. What does your function "
                         "give for a chip with exactly the line?",
            "above": "Your rooms are below zero: your cells hold the chips at or above the line. Which chips stay "
                     "below a line?",
            "heads": ["< 4800", "< 21,000"],
            "count": "right in {n} of 10 cells",
            "extra": "not in C.TPPS: {names}",
        },
        "aggregate": {
            "title": "Your aggregate, site by site",
            "intro": "A bar for each of three data centers: the aggregate TPP your `aggregate(counts, C.TPPS)` gives, "
                     "with the 12 million of the rule of November 2026. A dashed outline: what the course gives, "
                     "where yours differs.",
            "none": "Here come the bars, once `aggregate(counts, tpps)` gives back a number.",
            "right": "Right: 1000 H100 chips come to 15.8 million, above the line, and 4000 H20 chips to only 9.5 "
                     "million.",
            "off": "The bars with a dashed outline differ from what the course gives: for each kind of chip, how "
                   "many there are times the TPP of one.",
            "elsewhere": "Right for the three data centers, but not for the other cases of the check. Does your "
                         "function use `counts` and `tpps`, and not fixed numbers?",
            "once": "Your bars count each kind of chip once, whatever the number. How many chips of each kind does "
                    "`count` say there are?",
            "chips": "Your bars count chips, not TPP. What does each chip add?",
            "million": "million",
            "count": "right for {n} of 3 data centers",
        },
        "yours": {"tpp": "yours: tpp", "under": "yours: under", "aggregate": "yours: aggregate"},
        "alt": {"tpp": "Your tpp for five chips: {rows}.",
                "under": "Your under at two lines: {rows}.",
                "aggregate": "Your aggregate for three data centers: {rows}."},
    },
    "nl": {
        "tpp": {
            "title": "Je tpp, chip voor chip",
            "intro": "Een balk voor elk van de vijf chips van `C.FORMATS`: de TPP uit je `tpp(formats)`, met de "
                     "grens van 4800. Een streepjesrand: de uitkomst van de course, waar jouw balk afwijkt.",
            "none": "Hier komen de balken, zodra `tpp(formats)` een getal teruggeeft.",
            "right": "Goed: alleen de H20 blijft onder 4800, op 2368, en de MI325X komt het hoogst, op 20.880.",
            "off": "De balken met een streepjesrand wijken af van de uitkomst van de course: het hoogste getal van "
                   "biljoen rekenstappen per seconde keer de bitlengte.",
            "elsewhere": "Goed voor de vijf chips, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `formats`, en geen vaste getallen?",
            "eight": "Goed voor deze vijf chips, met de hoogste TPP bij rekenstappen met 8 bits. Gebruikt je functie `bits`, "
                     "of een vaste 8?",
            "double": "Je balken zijn twee keer te lang. Een datasheet telt een multiply-accumulate al als twee "
                      "rekenstappen: is de 2 uit de regel dan nog nodig?",
            "ops": "Je getallen zijn rekenstappen per seconde, zonder de bitlengte. Waarmee vermenigvuldigt de regel "
                   "deze getallen?",
            "plus": "Je getallen zijn veel te klein: de bitlengte is erbij opgeteld, niet vermenigvuldigd. Welk teken "
                    "vermenigvuldigt?",
            "count": "goed voor {n} van de 5 chips",
        },
        "under": {
            "title": "Je under, bij twee grenzen",
            "intro": "Een rij per chip van `C.TPPS`, met de TPP, en een vak voor elk van twee grenzen: de ruimte uit "
                     "je `under(C.TPPS, line)`, hoe ver de chip onder de grens blijft.",
            "none": "Hier komen de vakken, zodra `under(tpps, line)` een dict teruggeeft.",
            "right": "Goed: onder 4800 blijft alleen de H20, en onder 21.000 alle vijf, de MI325X met slechts 120.",
            "off": "De vakken met een streepjesrand wijken af van de uitkomst van de course: voor elke chip met "
                   "minder dan de grens, de grens min de TPP.",
            "elsewhere": "Goed bij deze twee grenzen, maar niet voor de andere gevallen van de check. Wat geeft je "
                         "functie voor een chip met precies de grens?",
            "above": "Je ruimtes zijn kleiner dan nul: je vakken bevatten de chips op of boven de grens. Welke chips "
                     "blijven onder een grens?",
            "heads": ["< 4800", "< 21.000"],
            "count": "goed in {n} van de 10 vakken",
            "extra": "niet in C.TPPS: {names}",
        },
        "aggregate": {
            "title": "Je aggregate, datacenter voor datacenter",
            "intro": "Een balk voor elk van drie datacenters: de aggregate TPP uit je `aggregate(counts, C.TPPS)`, "
                     "met de 12 miljoen uit de regel van november 2026. Een streepjesrand: de uitkomst van de course, "
                     "waar jouw balk afwijkt.",
            "none": "Hier komen de balken, zodra `aggregate(counts, tpps)` een getal teruggeeft.",
            "right": "Goed: 1000 H100-chips komen op 15,8 miljoen, boven de grens, en 4000 H20-chips op slechts 9,5 "
                     "miljoen.",
            "off": "De balken met een streepjesrand wijken af van de uitkomst van de course: voor elke soort chip het "
                   "aantal keer de TPP van één chip.",
            "elsewhere": "Goed voor de drie datacenters, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `counts` en `tpps`, en geen vaste getallen?",
            "once": "Je balken tellen elke soort chip één keer, hoe groot het aantal ook is. Hoeveel chips van elke "
                    "soort geeft `count`?",
            "chips": "Je balken tellen chips, geen TPP. Wat voegt elke chip toe?",
            "million": "miljoen",
            "count": "goed voor {n} van de 3 datacenters",
        },
        "yours": {"tpp": "jouw tpp", "under": "jouw under", "aggregate": "jouw aggregate"},
        "alt": {"tpp": "Je tpp voor vijf chips: {rows}.",
                "under": "Je under bij twee grenzen: {rows}.",
                "aggregate": "Je aggregate voor drie datacenters: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"
_SHOWN = 8   # the most names a message writes out
LINES = [LINE, H200_LINE]   # the columns of the picture of under
_EDGE = {"A": 16000, "B": 4800}   # a dict with a chip at exactly the line, for the picture of under


def _num(v) -> float | None:
    """The learner's number as a float; None for anything that is not an int or a float."""
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return float(v)
    return None


def _room(v) -> dict | None:
    """The learner's dict of rooms: names as keys and numbers as values; None for anything else."""
    if isinstance(v, dict) and all(isinstance(k, str) and _num(x) is not None for k, x in v.items()):
        return {k: float(x) for k, x in v.items()}
    return None


def _same(a, b) -> bool:
    """Two dicts with the same keys and values, or two values; numbers within a small margin."""
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(check.same_value(a[k], b[k]) for k in a)
    return check.same_value(a, b)


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a dict by its keys in its own order, a number as
    Python prints it."""
    if isinstance(v, dict) and len(v) > _SHOWN:
        inner = ", ".join(f"{check._as_code(k)}: {check._as_value(x)}" for k, x in list(v.items())[:_SHOWN])
        return {"en": f"`{{{inner}, …}}` ({len(v)} keys in all)", "nl": f"`{{{inner}, …}}` ({len(v)} keys in totaal)"}
    text_ = check._as_value(v)
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(_same(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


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
    return out


def _close(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


_TY0, _TROW = 46.0, 20.0   # the picture of tpp: the first row, and the height of a row


def tpp_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["tpp"]
    fn = _fn(seen)
    got = []
    for formats in FORMATS.values() if fn else []:   # no more calls once one stops
        got.append(_num(_call(lambda formats=formats: fn(dict(formats)))))
        if got[-1] is None:
            break
    if fn is None or len(got) < len(FORMATS):
        return _none(w)
    want = list(TPPS.values())
    pred, loss, ink, ink2, ink3 = _COLORS
    ok = [_close(g, v) for g, v in zip(got, want)]
    off = not all(ok)
    bottom = _TY0 + len(FORMATS) * _TROW
    parts_ = [_t(322, 12, words_["yours"]["tpp"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    parts_ += _chip_lines(_TY0 - 4, bottom, ink2, ink3, lang, labels=False)
    parts_.append(_t(_x(LINE) + 2, _TY0 - 7, IDEA_TEXT[lang]["lines"][0], 8.5, 700, ink2))
    alt_rows = []
    for k, (name, g, v, good) in enumerate(zip(FORMATS, got, want, ok)):
        y = _TY0 + k * _TROW
        parts_ += [_t(8, y + 10.5, name, 8.5, 500, ink2 if good else loss),
                   _t(_LX0 - 4, y + 10.5, _fmt(g, lang), 8.5, 700, _PRED_TEXT if good else loss, "end"),
                   _rect(_LX0, y + 3, _x(g) - _LX0, 11, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                         pred if good else loss, rx=2)]
        if not good:
            parts_.append(_rect(_LX0, y + 3, _x(v) - _LX0, 11, "none", ink2, "2 1.5", rx=2))
        alt_rows.append(f"{name}: {_fmt(g, lang)}")
    parts_ += _scale(bottom + 2, ink2, ink3, lang)
    right_ = sum(ok)
    parts_.append(_t(8, bottom + 30, w["count"].format(n=right_), 9, 700, loss if off else _PRED_TEXT))
    if off:
        if all(_close(g, 2 * v) for g, v in zip(got, want)):
            note = _note(w["double"], _LOSS_UI)
        elif all(_close(g, max(f.values())) for g, f in zip(got, FORMATS.values())):
            note = _note(w["ops"], _LOSS_UI)
        elif all(_close(g, max(o + b for b, o in f.items())) for g, f in zip(got, FORMATS.values())):
            note = _note(w["plus"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif not _close(_num(_call(lambda: fn({16: 300, 32: 100}))) or 0.0, 4800):
        note = _note(w["eight"], _LOSS_UI)
    elif _elsewhere(seen, fn, tpp):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["tpp"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(bottom + 38, alt, parts_) + note, alt=w["title"])


_UX0, _USTEP, _UY0, _UROW, _UW = 150.0, 84.0, 42.0, 17.0, 60.0   # the grid of under: column, step, row, height, width


def _room_cell(x: float, y: float, mine, good: bool, lang: str) -> list:
    """One cell of the grid of under: the learner's room as a number in a filled cell, a small dot when the learner
    gives no room for the chip, and a dashed outline when it differs from the course's."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = []
    if mine is not None:
        out += [_rect(x, y, _UW, 12, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss,
                      rx=2),
                _t(x + _UW / 2, y + 9, _fmt(mine, lang), 8, 700, _PRED_TEXT if good else loss, "middle")]
    elif good:
        out.append(f'<circle cx="{x + _UW / 2:.1f}" cy="{y + 6:.1f}" r="1.3" style="fill:{ink3}"/>')
    if not good:
        out.append(_rect(x - 2, y - 2, _UW + 4, 16, "none", ink, "2 1.5", rx=3))
    return out


def _extra_lines(w, extra: list, y: float) -> tuple:
    """The learner's names that the course does not know, escaped and cut, under the grid."""
    out = []
    lines = _wrap(w["extra"].format(names=", ".join(sorted(extra))), 70) if extra else []
    for j, line in enumerate(lines):
        out.append(_t(8, y + 10 * j, line, 8, 500, _COLORS[1]))
    return out, 10 * len(lines)


def under_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["under"]
    fn = _fn(seen)
    got = []
    for line in LINES if fn else []:   # no more calls once one stops
        got.append(_room(_call(lambda line=line: fn(dict(TPPS), line))))
        if got[-1] is None:
            break
    if fn is None or len(got) < len(LINES):
        return _none(w)
    want = [under(TPPS, line) for line in LINES]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = not all(_same(g, v) for g, v in zip(got, want))
    parts = [_t(322, 12, words_["yours"]["under"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    for k, head in enumerate(w["heads"]):
        parts.append(_t(_UX0 + k * _USTEP + _UW / 2, _UY0 - 6, head, 8, 700, ink2, "middle"))
    right_, alt_rows = 0, []
    for r, (name, value) in enumerate(TPPS.items()):
        y = _UY0 + r * _UROW
        parts += [_t(8, y + 9, name, 8.5, 500, ink2), _t(_UX0 - 14, y + 9, _fmt(value, lang), 8, 500, ink2, "end")]
        cells = []
        for k in range(len(LINES)):
            mine, course = got[k].get(name), want[k].get(name)
            good = (mine is None and course is None) or (mine is not None and course is not None
                                                          and _close(mine, course))
            right_ += good
            parts += _room_cell(_UX0 + k * _USTEP, y, mine, good, lang)
            cells.append(f"{w['heads'][k]}: {_fmt(mine, lang) if mine is not None else '-'}")
        alt_rows.append(f"{name}: " + ", ".join(cells))
    y = _UY0 + len(TPPS) * _UROW + 6
    parts += [_line(8, y, 322, y, ink3, 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, loss if off else _PRED_TEXT)]
    extra, height = _extra_lines(w, sorted(set().union(*[set(g) for g in got]) - set(TPPS)), y + 27)
    parts += extra
    y += 22 + height
    if off:
        if any(x < 0 for g in got for x in g.values()):
            note = _note(w["above"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, under):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["under"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


_AY0, _AROW, _ATOP = 46.0, 22.0, 18000000.0   # the picture of aggregate: first row, row height, top of the scale


def _millions(v: float, lang: str, w) -> str:
    """A number of TPP in millions, with one decimal, such as 15.8 million; a number below 100,000, such as the TPP
    of a few chips, as it is, since in millions it would read 0.0."""
    if not math.isfinite(v) or abs(v) >= 1e12 or abs(v) < 100000:
        return _fmt(v, lang)
    text_ = f"{v / 1e6:.1f}"
    return f"{text_.replace('.', ',') if lang == 'nl' else text_} {w['million']}"


def aggregate_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["aggregate"]
    fn = _fn(seen)
    got = []
    for counts in SITES.values() if fn else []:   # no more calls once one stops
        got.append(_num(_call(lambda counts=counts: fn(dict(counts), dict(TPPS)))))
        if got[-1] is None:
            break
    if fn is None or len(got) < len(SITES):
        return _none(w)
    want = [aggregate(counts, TPPS) for counts in SITES.values()]
    pred, loss, ink, ink2, ink3 = _COLORS
    ok = [_close(g, v) for g, v in zip(got, want)]
    off = not all(ok)
    bottom = _AY0 + len(SITES) * _AROW
    x_site = _x(SITE, _ATOP)
    parts_ = [_t(322, 12, words_["yours"]["aggregate"], 10.5, 700, loss if off else _PRED_TEXT, "end"),
              _line(x_site, _AY0 - 4, x_site, bottom, ink3, 1, "3 2"),
              _t(x_site - 2, _AY0 - 7, _millions(SITE, lang, w).replace(",0", "").replace(".0", ""), 8.5, 700, ink2,
                 "end")]
    alt_rows = []
    for k, (name, g, v, good) in enumerate(zip(SITES, got, want, ok)):
        y = _AY0 + k * _AROW
        parts_ += [_t(8, y + 6, name, 8, 500, ink2 if good else loss),
                   _t(8, y + 16, _millions(g, lang, w), 8.5, 700, _PRED_TEXT if good else loss),
                   _rect(_LX0, y + 4, _x(g, _ATOP) - _LX0, 12, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                         pred if good else loss, rx=2)]
        if not good:
            parts_.append(_rect(_LX0, y + 4, _x(v, _ATOP) - _LX0, 12, "none", ink2, "2 1.5", rx=2))
        alt_rows.append(f"{name}: {_fmt(g, lang)}")
    parts_ += _scale(bottom + 2, ink2, ink3, lang, _ATOP, 3000000.0,
                     label=lambda v: f"{v / 1e6:.0f}")
    right_ = sum(ok)
    parts_.append(_t(_LX0 + _LW, bottom + 26, w["million"], 8, 500, ink2, "end"))
    parts_.append(_t(8, bottom + 30, w["count"].format(n=right_), 9, 700, loss if off else _PRED_TEXT))
    if off:
        if all(_close(g, sum(TPPS[n] for n in c)) for g, c in zip(got, SITES.values())):
            note = _note(w["once"], _LOSS_UI)
        elif all(_close(g, sum(c.values())) for g, c in zip(got, SITES.values())):
            note = _note(w["chips"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, aggregate):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["aggregate"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(bottom + 38, alt, parts_) + note, alt=w["title"])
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
    """A number or dict of the lesson's, written in the check's messages by its name, such as C.TPPS or
    C.FORMATS["H20"]; the learner's function gets its own plain copy."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _named(value) -> Named:
    """A dict made up for a case, written as Python writes it."""
    return Named(value, repr(value).replace("'", '"'))


_H20 = Named(FORMATS["H20"], 'C.FORMATS["H20"]')
_MI = Named(FORMATS["MI325X"], 'C.FORMATS["MI325X"]')
_H100 = Named(FORMATS["H100"], 'C.FORMATS["H100"]')
_TPPS = Named(TPPS, "C.TPPS")


# exercise 1: tpp, the highest of the operations per second times the bit length
def _tp(fill: str) -> str:
    return ("def tpp(formats):\n    best = 0\n    for bits, tera_ops in formats.items():\n"
            f"        value = {fill}\n        if value > best:\n            best = value\n    return best\n")


_TP_START = _tp("...")
_TP = _tp("tera_ops * bits")
_TP_RETURN = "    return best\n"
_TP_EIGHT = _tp("tera_ops * 8")
_TP_DOUBLE = _tp("2 * tera_ops * bits")
_TP_OPS = _tp("tera_ops")
_TP_PLUS = _tp("tera_ops + bits")
_TP_QUOTED = _tp('"tera_ops * bits"')


# exercise 2: under, how far below the line each chip below it stays
def _un(fill: str) -> str:
    return ("def under(tpps, line):\n    room = {}\n    for name, value in tpps.items():\n"
            f"        if {fill}:\n            room[name] = line - value\n    return room\n")


_UN_START = _un("...")
_UN = _un("value < line")
_UN_EQUAL = _un("value <= line")
_UN_ABOVE = _un("value > line")
_UN_FIXED = _un("value < 4800")
_UN_QUOTED = _un('"value < line"')
_UN_NAME = _un("name < line")


# exercise 3: aggregate, the sum of the TPP of all chips of a group
def _ag(fill: str) -> str:
    return ("def aggregate(counts, tpps):\n    total = 0\n    for name, count in counts.items():\n"
            f"        total = total + {fill}\n    return total\n")


_AG_START = _ag("...")
_AG = _ag("count * tpps[name]")
_AG_ONCE = _ag("tpps[name]")
_AG_CHIPS = _ag("count")
_AG_PLUS = _ag("count + tpps[name]")
_AG_NAME = _ag("count * name")
_AG_QUOTED = _ag('"count * tpps[name]"')

# The visible cases of tpp are chips whose highest TPP comes from 8-bit operations, so that a function that always
# multiplies by 8 gives the same; in the hidden cases, a made-up chip has no 8-bit operations. The visible cases of
# under have no chip with exactly the line, so that `<=` gives the same; in the hidden cases, one chip has exactly 4800.
# The visible cases of aggregate have one chip of each kind, so that a function that forgets `count` gives the same; in
# the hidden cases, a data center has 1000 H100 chips.


def _text_compare(e: BaseException) -> bool:
    """A TypeError from comparing a piece of text with a number, such as a name with a line."""
    return isinstance(e, TypeError) and "not supported between instances of 'str' and" in str(e)


def _text_add(e: BaseException) -> bool:
    """A TypeError from adding a piece of text to a number."""
    return isinstance(e, TypeError) and "unsupported operand type(s) for +: 'int' and 'str'" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "tpp": FunctionBox(
        name="tpp",
        function="tpp",
        start=_TP_START,
        solution=_TP,
        visible=[(_H20,), (_MI,)],
        hidden=[(_named({16: 300, 32: 100}),), (_H100,), (_named({}),), (_named({8: 50}),),
                (_named({64: 10, 16: 20}),)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=tpp_picture,
        mistakes=[
            Mistake("double", wrong=_TP_DOUBLE,
                    en="`{call}` gives {got}, and it should give {want}: twice as much. A data sheet counts a "
                       "multiply-accumulate as two operations already, so `tera_ops` holds the 2 of the rule. What is "
                       "left to multiply by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: twee keer zo veel. Een datasheet telt een "
                       "multiply-accumulate al als twee operaties, dus `tera_ops` bevat de 2 uit de regel al. Waarmee "
                       "vermenigvuldig je dan nog?"),
            Mistake("ops", wrong=_TP_OPS,
                    en="`{call}` gives {got}, and it should give {want}: your function keeps the highest number of "
                       "operations per second. What does the rule multiply each number by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie houdt het hoogste aantal operaties "
                       "per seconde over. Waarmee vermenigvuldigt de regel elk getal?"),
            Mistake("plus", wrong=_TP_PLUS,
                    en="`{call}` gives {got}, and it should give {want}: your function adds the bit length to the "
                       "operations. Which sign multiplies the two?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie telt de bitlengte op bij de "
                       "operaties. Welk teken vermenigvuldigt de twee?"),
            Mistake("quoted", error=_text_compare,
                    en="With `{call}`, your function stops with a `TypeError`: `value` is a piece of text, and Python "
                       "cannot compare a piece of text with a number. Is your new value in quotes?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `value` is een stuk tekst, en Python kan een "
                       "stuk tekst niet met een getal vergelijken. Staat je nieuwe waarde tussen aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with `value`: the trillion operations per second times the bit length.",
                      "nl": "Vervang de `...` door `value`: de biljoenen operaties per seconde keer de bitlengte."},
            "arguments": _args_text("formats", {"en": "one dict of bit lengths and operations per second",
                                                "nl": "één dict met bitlengtes en operaties per seconde"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `value` the number of `tera_ops` "
                            "times `bits`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `value` het aantal `tera_ops` keer "
                            "`bits`?"},
            "almost": {"en": "Right for the cases the check shows first, whose highest TPP comes from 8-bit "
                             "operations. But `{call}` gives {got}, and it should give {want}. Does your function use "
                             "`bits`, or a fixed 8?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met de hoogste TPP bij 8-bit "
                             "operaties. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie "
                             "`bits`, of een vaste 8?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which of the five chips stays below the line "
                              "of 4800?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke van de vijf chips blijft onder de "
                              "grens van 4800?"},
        },
    ),
    "under": FunctionBox(
        name="under",
        function="under",
        start=_UN_START,
        solution=_UN,
        visible=[(_TPPS, 4800), (_TPPS, 21000)],
        hidden=[(_named({"A": 4800, "B": 4000}), 4800), (_TPPS, 1600), (_named({}), 4800), (_TPPS, 30000),
                (_named({"A": 2368, "B": 15832}), 2400)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=under_picture,
        mistakes=[
            Mistake("name", error=_text_compare,
                    en="With `{call}`, your function stops with a `TypeError`: `name` is a piece of text, and Python "
                       "cannot compare a piece of text with a number. Which of the two names holds the TPP?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `name` is een stuk tekst, en Python kan een "
                       "stuk tekst niet met een getal vergelijken. Welke van de twee namen bevat de TPP?"),
            Mistake("above", wrong=_UN_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the chips above the "
                       "line, with a room below zero. Which chips stay below a line?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de chips boven de grens, met "
                       "een ruimte kleiner dan nul. Welke chips blijven onder een grens?"),
            Mistake("fixed", wrong=_UN_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your condition uses a fixed number. Which "
                       "name holds the line the check gives?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde gebruikt een vast getal. Welke "
                       "naam bevat de grens van de check?"),
            Mistake("quoted", wrong=_UN_QUOTED,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your condition is a piece of "
                       "text, and `if` counts every piece of text that is not empty as true. What happens without "
                       "the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je voorwaarde een stuk "
                       "tekst, en `if` telt elk stuk tekst dat niet leeg is als waar. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition that `value` is less than `line`.",
                      "nl": "Vervang de `...` door de voorwaarde dat `value` kleiner is dan `line`."},
            "arguments": _args_text("tpps, line", {"en": "a dict of chips and a line",
                                                   "nl": "een dict met chips en een grens"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold exactly when "
                            "`value` is less than `line`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde precies als `value` "
                            "kleiner is dan `line`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no chip has exactly the line. But "
                             "`{call}` gives {got}, and it should give {want}. A chip with exactly the line is "
                             "controlled: does it stay below the line?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder chip met precies de "
                             "grens. Maar `{call}` geeft {got}, en het moet {want} zijn. Een chip met precies de grens "
                             "valt onder de controle: blijft deze chip onder de grens?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how far below 21,000 does the MI325X stay?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe ver blijft de MI325X onder 21.000?"},
        },
    ),
    "aggregate": FunctionBox(
        name="aggregate",
        function="aggregate",
        start=_AG_START,
        solution=_AG,
        visible=[(_named({"H100": 1, "H20": 1}), _TPPS), (_named({"MI325X": 1}), _TPPS)],
        hidden=[(_named({"H100": 1000}), _TPPS), (_named({"H200": 500, "H20": 2000}), _TPPS), (_named({}), _TPPS),
                (_named({"A800": 3, "MI325X": 2}), _TPPS), (_named({"X": 10}), _named({"X": 1600}))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=aggregate_picture,
        mistakes=[
            Mistake("text", error=_text_add,
                    en="With `{call}`, your function stops with a `TypeError`: your new value is a piece of text, and "
                       "Python cannot add text to a number. Is it in quotes, or does it use `name` where the TPP of "
                       "the chip belongs?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: je nieuwe waarde is een stuk tekst, en "
                       "Python kan geen tekst bij een getal optellen. Staat de waarde tussen aanhalingstekens, of "
                       "gebruikt je code `name` op de plek van de TPP van de chip?"),
            Mistake("chips", wrong=_AG_CHIPS,
                    en="`{call}` gives {got}, and it should give {want}: your function counts chips. How much TPP does "
                       "each chip add?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie telt chips. Hoeveel TPP voegt elke "
                       "chip toe?"),
            Mistake("plus", wrong=_AG_PLUS,
                    en="`{call}` gives {got}, and it should give {want}: your function adds the number of chips to "
                       "the TPP of one. What do `count` chips with the same TPP give together?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie telt het aantal chips op bij de TPP "
                       "van één chip. Wat geven `count` chips met dezelfde TPP samen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what this kind of chip adds: `count` chips, each with the TPP "
                            "`tpps[name]`.",
                      "nl": "Vervang de `...` door wat deze soort chip toevoegt: `count` chips, elk met de TPP "
                            "`tpps[name]`."},
            "arguments": _args_text("counts, tpps", {"en": "a dict of numbers of chips and a dict of TPP",
                                                     "nl": "een dict met aantallen chips en een dict met TPP"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `total` grow by `count` times the "
                            "TPP of the chip?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit `total` met `count` keer de TPP van "
                            "de chip?"},
            "almost": {"en": "Right for the cases the check shows first, with one chip of each kind. But `{call}` "
                             "gives {got}, and it should give {want}. How many chips of this kind does `count` say "
                             "there are?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met één chip van elke soort. "
                             "Maar `{call}` geeft {got}, en het moet {want} zijn. Hoeveel chips van deze soort geeft "
                             "`count`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which data centers cross the 12 million?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke datacenters gaan over de 12 "
                              "miljoen?"},
        },
    ),
}

REQUIRED = ["tpp", "under", "aggregate", "reach"]

CASES = [
    ("tpp", _TP_START, "empty", None),
    ("tpp", "", "empty", None),
    ("tpp", _TP, "correct", None),
    ("tpp", _tp("bits * tera_ops"), "correct", None),
    ("tpp", _tp("2 * (tera_ops / 2) * bits"), "correct", None),
    ("tpp", _tp("tera_ops * bits + 0"), "correct", None),
    ("tpp", _TP_EIGHT, "almost", None),
    ("tpp", _TP_DOUBLE, "wrong", "double"),
    ("tpp", _TP_OPS, "wrong", "ops"),
    ("tpp", _TP_PLUS, "wrong", "plus"),
    ("tpp", _TP_QUOTED, "error", "quoted"),
    ("tpp", _tp("tera_ops * bits * 3"), "wrong", None),
    ("tpp", _tp("tera_ops * bits)"), "error", None),
    ("tpp", _tp("tera_ops * bit"), "error", None),
    ("tpp", _TP.replace("def tpp(formats):", "def tpp():"), "error", "arguments"),
    ("tpp", _TP.replace(_TP_RETURN, "    if len(formats) == -1:\n    " + _TP_RETURN), "wrong", "unreached"),
    ("tpp", _TP.replace("return ", "answer = "), "wrong", "no-return"),
    ("tpp", _TP.replace(_TP_RETURN, "    print(best)\n"), "wrong", "prints"),
    ("tpp", _TP + "    more = ...\n", "wrong", "dots-left"),
    ("tpp", "x = 1\n", "wrong", "no-function"),
    ("under", _UN_START, "empty", None),
    ("under", "", "empty", None),
    ("under", _UN, "correct", None),
    ("under", _un("line > value"), "correct", None),
    ("under", _un("not value >= line"), "correct", None),
    ("under", _un("line - value > 0"), "correct", None),
    ("under", _UN_EQUAL, "almost", None),
    ("under", _UN_ABOVE, "wrong", "above"),
    ("under", _UN_FIXED, "wrong", "fixed"),
    ("under", _UN_QUOTED, "wrong", "quoted"),
    ("under", _un("value < 2 * line"), "wrong", None),
    ("under", _UN_NAME, "error", "name"),
    ("under", _un("value < line)"), "error", None),
    ("under", _UN.replace("def under(tpps, line):", "def under(tpps):"), "error", "arguments"),
    ("under", _UN.replace("    return room\n", "    if len(room) == -1:\n        return room\n"), "wrong",
     "unreached"),
    ("under", _UN.replace("return ", "answer = "), "wrong", "no-return"),
    ("under", _UN.replace("    return room\n", "    print(room)\n"), "wrong", "prints"),
    ("under", _UN + "    more = ...\n", "wrong", "dots-left"),
    ("under", "x = 1\n", "wrong", "no-function"),
    ("aggregate", _AG_START, "empty", None),
    ("aggregate", "", "empty", None),
    ("aggregate", _AG, "correct", None),
    ("aggregate", _ag("tpps[name] * count"), "correct", None),
    ("aggregate", _ag("count * tpps.get(name)"), "correct", None),
    ("aggregate", _AG.replace("total = total + count * tpps[name]", "total += count * tpps[name]"), "correct", None),
    ("aggregate", _AG_ONCE, "almost", None),
    ("aggregate", _AG_CHIPS, "wrong", "chips"),
    ("aggregate", _AG_PLUS, "wrong", "plus"),
    ("aggregate", _AG_QUOTED, "error", "text"),
    ("aggregate", _ag("2 * count * tpps[name]"), "wrong", None),
    ("aggregate", _AG_NAME, "error", "text"),
    ("aggregate", _ag("count * tpps[name])"), "error", None),
    ("aggregate", _AG.replace("def aggregate(counts, tpps):", "def aggregate(counts):"), "error", "arguments"),
    ("aggregate", _AG.replace("    return total\n", "    if len(counts) == -1:\n        return total\n"), "wrong",
     "unreached"),
    ("aggregate", _AG.replace("return ", "answer = "), "wrong", "no-return"),
    ("aggregate", _AG.replace("    return total\n", "    print(total)\n"), "wrong", "prints"),
    ("aggregate", _AG + "    more = ...\n", "wrong", "dots-left"),
    ("aggregate", "x = 1\n", "wrong", "no-function"),
]
