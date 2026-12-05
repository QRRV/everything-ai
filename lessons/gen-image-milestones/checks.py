# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-image-milestones: milestones of image generation, from DALL-E (January 2021) to ChatGPT
Images 2.5 (September 2026), in a table the course chose (milestones.csv in this folder, with the source of every row
in its column `source`). The names of the milestones with open weights (open_names), the newest one with open weights
on a given day (newest_open), and the days from a milestone to the next one with open weights (wait). And the
pictures: a timeline through the years, and the same timeline with what the learner's function gives."""
import copy
import datetime
import html
import re
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gen-image-milestones"
LANGS = ("en", "nl")
HERE = Path(__file__).parent
PATH = "lessons/gen-image-milestones/milestones.csv"   # as the lesson reads it, from the course's folder
START = datetime.date(2021, 1, 5)                       # the day of DALL-E: day 0 of the column `day`
DAY = 1000                                             # the day of Exercise 2: 2 October 2023


def _read() -> pd.DataFrame:
    return pd.read_csv(HERE / "milestones.csv")


class _Table(pd.DataFrame):
    """A table the check hands to the learner's function, shown in a message by its name, such as C.MILESTONES.
    What comes out of it (rows, a column) is a plain DataFrame or Series, and the learner's function gets a plain
    copy of it."""
    _metadata = ["_ea_name"]

    @property
    def _constructor(self):
        return pd.DataFrame

    def __repr__(self) -> str:
        return self._ea_name


def _named(df: pd.DataFrame, name: str) -> _Table:
    t = _Table(df.reset_index(drop=True))
    t._ea_name = name
    return t


def _made_up() -> pd.DataFrame:
    """Six made-up models, in order of date, with the same columns as the milestones but no sources."""
    rows = [("2021-03-01", "Model A", "Lab One", "closed"), ("2021-09-10", "Model B", "Lab Two", "open"),
            ("2022-02-14", "Model C", "Lab One", "closed"), ("2022-06-30", "Model D", "Lab Three", "closed"),
            ("2023-01-20", "Model E", "Lab Two", "open"), ("2023-05-05", "Model F", "Lab Three", "open")]
    out = []
    for date, name, maker, weights in rows:
        d = datetime.date.fromisoformat(date)
        out.append({"date": date, "day": (d - START).days, "year": d.year, "name": name, "maker": maker,
                    "weights": weights})
    return pd.DataFrame(out)


TABLE = _read()
ROWS = TABLE.to_dict("records")
NAMES = [r["name"] for r in ROWS]
MILESTONES = _named(TABLE, "C.MILESTONES")
MADE_UP = _named(_made_up(), "C.MADE_UP")
BEFORE_SD = _named(TABLE[TABLE["day"] < 594], "C.BEFORE_SD")   # the milestones before Stable Diffusion
YEARS = sorted(set(TABLE["year"]))


# --- the course's own answers ------------------------------------------------------------------------------------------

def open_names(table):
    """Exercise 1: the names of the milestones with open weights."""
    opened = table[table["weights"] == "open"]
    return opened["name"]


def newest_open(table, day):
    """Exercise 2: the name of the newest milestone with open weights that was out on that day."""
    opened = table[table["weights"] == "open"]
    known = opened[opened["day"] <= day]
    return known["name"].iloc[-1]


def wait(table, name):
    """Exercise 3: the days from a milestone to the next one with open weights."""
    start = table[table["name"] == name]["day"].iloc[0]
    opened = table[table["weights"] == "open"]
    later = opened[opened["day"] > start]
    return later["day"].min() - start


def _row(name: str) -> dict:
    return next(r for r in ROWS if r["name"] == name)


# --- words and numbers ---------------------------------------------------------------------------------------------------

def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
           "November", "December"],
    "nl": ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober",
           "november", "december"],
}
SHORT = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "nl": ["jan", "feb", "mrt", "apr", "mei", "jun", "jul", "aug", "sep", "okt", "nov", "dec"],
}


def long_date(d, lang: str) -> str:
    """A date in words: 2 October 2023, 2 oktober 2023."""
    d = datetime.date.fromisoformat(d) if isinstance(d, str) else d
    return f"{d.day} {MONTHS[_lang(lang)][d.month - 1]} {d.year}"


def short_date(d, lang: str) -> str:
    """A date in the timeline: Oct 2 in English, 2 okt in Dutch."""
    d = datetime.date.fromisoformat(d) if isinstance(d, str) else d
    month = SHORT[_lang(lang)][d.month - 1]
    return f"{month} {d.day}" if _lang(lang) == "en" else f"{d.day} {month}"


def day_date(day: int, lang: str) -> str:
    """The date of a day of the column `day`."""
    return long_date(START + datetime.timedelta(days=int(day)), lang)


def sources_md(lang: str) -> str:
    """Where every date of the table comes from, as a Markdown list: the milestone, its date and a link."""
    lines = []
    for r in ROWS:
        host = urlparse(r["source"]).netloc.removeprefix("www.")
        lines.append(f"- {r['name']}, {long_date(r['date'], lang)}: [{host}]({r['source']})")
    return "\n".join(lines)


# --- the timeline ---------------------------------------------------------------------------------------------------------

WIDTH = 330
_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = ("font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;"
            "max-width:var(--ea-measure)")
MARK = {"open": ("var(--ea-group-1)", "●"), "closed": ("var(--ea-group-2)", "■")}

TIMELINE_TEXT = {
    "en": {"open": "open weights", "closed": "closed", "legend": "color and shape both say which"},
    "nl": {"open": "open weights", "closed": "closed", "legend": "kleur en vorm zeggen allebei welke"},
}


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code and *words* in italics."""
    return "".join(f"<code>{part}</code>" if k % 2 else re.sub(r"\*([^*]+)\*", r"<em>\1</em>", part)
                   for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _legend(lang: str) -> str:
    w = TIMELINE_TEXT[lang]
    keys = " &nbsp; ".join(f'<span style="color:{MARK[k][0]}">{MARK[k][1]}</span> {w[k]}' for k in ("open", "closed"))
    return (f'<div style="font-family:var(--ea-font-ui);font-size:12px;color:var(--ea-ink-2);margin-bottom:4px">'
            f'{keys} · {w["legend"]}</div>')


def _line(text_: str) -> str:
    return (f'<div style="border-top:2px dashed var(--ea-ink-2);margin:3px 0;padding-top:1px;'
            f'font-family:var(--ea-font-ui);font-size:12px;color:var(--ea-ink-2)">{html.escape(text_)}</div>')


def timeline(rows: list, lang: str, *, strong=(), bad=(), faded=(), notes=None, cut=None, alt: str = "") -> str:
    """The milestones under each other, by year: the date, a mark for open or closed weights, the name and the maker.
    `strong` names are bold and highlighted, `bad` ones in the color of mistakes, `faded` ones gray; `notes` puts a short
    text under a name, and `cut` = (day, text) draws a dashed line where that day falls."""
    lang = _lang(lang)
    notes = notes or {}
    out = [_legend(lang)]
    year = None
    cut_done = cut is None
    for r in rows:
        if not cut_done and r["day"] > cut[0]:
            out.append(_line(cut[1]))
            cut_done = True
        if r["year"] != year:
            year = r["year"]
            out.append(f'<div style="font-family:var(--ea-font-ui);font-size:12px;font-weight:600;'
                       f'color:var(--ea-ink-2);margin:6px 0 1px">{year}</div>')
        color, shape = MARK[r["weights"]]
        name = r["name"]
        ink = ("var(--ea-loss-text)" if name in bad else "var(--ea-ink-3)" if name in faded else "var(--ea-ink)")
        band = "background:var(--ea-inset);font-weight:600;" if name in strong else ""
        note = (f'<div style="font-size:12px;font-weight:400;color:{"var(--ea-loss-text)" if name in bad else "var(--ea-ink-2)"}">'
                f'{html.escape(notes[name])}</div>' if name in notes else "")
        out.append(
            f'<div style="display:grid;grid-template-columns:3.4rem 1.1rem 1fr;align-items:baseline;padding:2px 4px;'
            f'border-radius:3px;{band}">'
            f'<span style="font-family:var(--ea-font-code);font-size:12px;color:var(--ea-ink-2)">{short_date(r["date"], lang)}</span>'
            f'<span style="color:{color};font-size:13px">{shape}</span>'
            f'<span style="font-family:var(--ea-font-ui);font-size:13px;color:{ink}">{html.escape(name)} '
            f'<span style="font-size:12px;font-weight:400;color:var(--ea-ink-2)">· {html.escape(r["maker"])}</span>{note}</span>'
            f'</div>')
    if not cut_done:
        out.append(_line(cut[1]))
    return (f'<div role="img" aria-label="{html.escape(alt)}" style="max-width:{WIDTH}px">{"".join(out)}</div>')


EXPLORE_TEXT = {
    "en": {
        "alt": "A timeline of the milestones of image generation up to and including {year}, with those of {year} in bold.",
        2021: "**2021: tokens, then noise.** DALL-E (January) cuts a picture into tokens, and a transformer predicts "
              "them one by one after the tokens of the prompt, as a language model predicts words. GLIDE (December) "
              "starts from noise and removes it in steps: diffusion. That same month, a paper describes latent "
              "diffusion, the idea behind Stable Diffusion. Both OpenAI models stay closed. OpenAI did publish a "
              "smaller GLIDE, trained on filtered pictures, but the table counts GLIDE as closed, because the "
              "model of the paper stayed closed.",
        2022: "**2022: diffusion, and open weights.** DALL-E 2 (April) and Imagen (May) use diffusion on the pixels "
              "themselves: a small picture first, then models that make it larger. Midjourney opens its beta to "
              "everyone in July. In August Stable Diffusion comes out with open weights: it removes noise from a "
              "latent of 64 by 64 instead of 512 by 512 pixels, and Stability AI said it needed 6.9 GB of memory "
              "on the graphics card.",
        2023: "**2023: larger, and better captions.** SDXL (July), with open weights, has a denoiser about three times "
              "larger and a second **text encoder**, the part that turns the prompt into numbers. DALL-E 3 (September) "
              "learned from captions written by a model, longer and more detailed than the text that came with "
              "pictures on the web: 95% of the captions it trained on came from that model. Its pictures follow a "
              "prompt better.",
        2024: "**2024: a transformer as denoiser.** Stable Diffusion 3 Medium (June) and FLUX.1 (August) replace the "
              "denoiser of Stable Diffusion with a transformer, trained with flow matching, a close relative of "
              "diffusion. FLUX.1 comes from Black Forest Labs, founded by researchers behind latent diffusion and "
              "Stable Diffusion: [schnell] is open under Apache 2.0, [dev] open for non-commercial use, and [pro] "
              "only through an API.",
        2025: "**2025: pictures in a conversation.** 4o image generation (March) makes pictures inside a chat model: "
              "you ask for a picture, then for a change, and another. Google's Gemini 2.5 Flash Image, known as Nano "
              "Banana (August), edits pictures from words, and Nano Banana Pro follows in November. Open weights "
              "keep coming: Alibaba's Qwen-Image (August, Apache 2.0, 20 billion parameters) and FLUX.2 (November; its [dev] version has 32 billion).",
        2026: "**2026: open and closed side by side.** Nano Banana 2 (February), ChatGPT Images 2.0 (April) and "
              "ChatGPT Images 2.5 (September) stay closed; ChatGPT Images 2.0 can look things up and reason before it draws. "
              "Ideogram 4.0 (June) comes with open weights, under a license that requires payment for commercial use.",
    },
    "nl": {
        "alt": "Een tijdlijn van de mijlpalen van beeldgeneratie tot en met {year}, met de mijlpalen van {year} vetgedrukt.",
        2021: "**2021: tokens, dan ruis.** DALL-E (januari) knipt een beeld in tokens, en een transformer voorspelt "
              "de tokens één voor één na de tokens van de prompt, zoals een language model woorden voorspelt. GLIDE "
              "(december) begint bij ruis en haalt de ruis in stappen weg: diffusion. In dezelfde maand beschrijft een "
              "paper latent diffusion, het idee achter Stable Diffusion. Beide modellen van OpenAI blijven closed. "
              "OpenAI publiceerde wel een kleinere GLIDE, getraind op gefilterde beelden; toch telt de tabel GLIDE "
              "als closed, want het model uit de paper bleef closed.",
        2022: "**2022: diffusion, en open weights.** DALL-E 2 (april) en Imagen (mei) gebruiken diffusion op de pixels "
              "zelf: eerst een klein beeld, dan modellen die het beeld groter maken. Midjourney opent in juli de beta "
              "voor iedereen. In augustus komt Stable Diffusion uit met open weights: het model haalt ruis weg uit "
              "een latent van 64 bij 64 in plaats van 512 bij 512 pixels, en volgens Stability AI was 6,9 GB "
              "geheugen op de videokaart nodig.",
        2023: "**2023: groter, en betere bijschriften.** SDXL (juli), met open weights, heeft een ongeveer drie keer "
              "zo grote denoiser en een tweede **text encoder**, het deel dat de prompt in getallen omzet. DALL-E 3 "
              "(september) leerde van bijschriften die een model schreef, langer en gedetailleerder dan de tekst bij "
              "beelden op het web: 95% van de bijschriften in de training kwam van dat model. De beelden volgen een "
              "prompt beter.",
        2024: "**2024: een transformer als denoiser.** Stable Diffusion 3 Medium (juni) en FLUX.1 (augustus) vervangen "
              "de denoiser van Stable Diffusion door een transformer, getraind met flow matching, een naaste "
              "verwant van diffusion. FLUX.1 komt van Black Forest Labs, opgericht door onderzoekers achter latent "
              "diffusion en Stable Diffusion: [schnell] is open onder Apache 2.0, [dev] open voor niet-commercieel "
              "gebruik, en [pro] alleen via een API.",
        2025: "**2025: beelden in een gesprek.** 4o image generation (maart) maakt beelden in een chat model: je vraagt "
              "om een beeld, dan om een verandering, en nog een. In augustus volgt Gemini 2.5 Flash Image van Google, "
              "bekend als Nano Banana: het model past beelden aan op basis van woorden. In november volgt Nano "
              "Banana Pro. Er blijven open weights komen: "
              "Qwen-Image van Alibaba (augustus, Apache 2.0, 20 miljard parameters) en FLUX.2 (november; de versie "
              "[dev] heeft er 32 miljard).",
        2026: "**2026: open en closed naast elkaar.** Nano Banana 2 (februari), ChatGPT Images 2.0 (april) en ChatGPT "
              "Images 2.5 (september) blijven closed; ChatGPT Images 2.0 kan dingen opzoeken en redeneren voordat het "
              "tekent. Ideogram 4.0 (juni) komt met open weights, en volgens de licentie kost commercieel gebruik "
              "geld.",
    },
}


def explore_frame(year: int, lang: str) -> tuple[str, str]:
    """A stop of the slider: the milestones up to and including that year, those of that year in bold, and what
    changed in it."""
    lang = _lang(lang)
    year = int(year)
    w = EXPLORE_TEXT[lang]
    rows = [r for r in ROWS if r["year"] <= year]
    strong = {r["name"] for r in rows if r["year"] == year}
    return timeline(rows, lang, strong=strong, alt=w["alt"].format(year=year)), w[year]


# --- under the checks ---------------------------------------------------------------------------------------------------

YOURS_TEXT = {
    "en": {
        "open": {"title": "Your open-weights image models",
                 "intro": "`open_names(C.MILESTONES)`: the milestones your function names are bold and highlighted:",
                 "none": "Your `open_names` does not give a column of names yet: the timeline appears when it does.",
                 "ok": "7 of the 19 milestones in the table have open weights, from Stable Diffusion in August 2022 "
                       "to Ideogram 4.0 in June 2026; the other 12 are closed.",
                 "off": "Your function names {got} milestones; the table has 7 with open weights. In purple: where "
                        "your function and the table differ.",
                 "missing": "open weights, but not named", "extra": "named, but closed",
                 "alt": "A timeline of the 19 milestones from 2021 to 2026, with the names your open_names gives in "
                        "bold: {names}."},
        "newest": {"title": "Your newest open model on 2 October 2023",
                   "intro": "`newest_open(C.MILESTONES, 1000)`: the dashed line is day 1000; what came after it is gray:",
                   "cut": "day 1000 · 2 October 2023",
                   "none": "Your `newest_open` does not give a name yet: the timeline appears when it does.",
                   "ok": "SDXL, from July 2023. DALL-E 3 was announced 12 days before day 1000, but it is closed: on that day, "
                         "SDXL was the newest image generator in the table that you could download.",
                   "off": "Your function gives {got}; on day 1000 the newest milestone with open weights is SDXL.",
                   "yours": "your answer", "right": "the newest open one on day 1000",
                   "alt": "A timeline of the milestones with a dashed line at day 1000, 2 October 2023; your answer: "
                          "{got}."},
        "wait": {"title": "Your wait after DALL-E 2",
                 "intro": "`wait(C.MILESTONES, \"DALL-E 2\")`: from DALL-E 2 to the next milestone with open weights:",
                 "none": "Your `wait` does not give a number yet: the timeline appears when it does.",
                 "ok": "131 days, about four months: on 22 August 2022 Stable Diffusion came out, and anyone could "
                       "download it.",
                 "off": "Your function gives {got}; from DALL-E 2 to Stable Diffusion is 131 days.",
                 "start": "the start", "right": "131 days later: the next one with open weights",
                 "yours": "your answer: {n} days later",
                 "alt": "A timeline from DALL-E 2 in April 2022 to Stable Diffusion in August 2022, 131 days later; "
                        "your answer: {got}."},
    },
    "nl": {
        "open": {"title": "Je open-weights image models",
                 "intro": "`open_names(C.MILESTONES)`: de mijlpalen die je functie noemt staan vetgedrukt en gemarkeerd:",
                 "none": "Je `open_names` geeft nog geen kolom met namen: de tijdlijn verschijnt zodra dat zo is.",
                 "ok": "7 van de 19 mijlpalen in de tabel hebben open weights, van Stable Diffusion in augustus 2022 "
                       "tot Ideogram 4.0 in juni 2026; de andere 12 zijn closed.",
                 "off": "Je functie noemt {got} mijlpalen; de tabel heeft er 7 met open weights. In paars: waar je "
                        "functie en de tabel verschillen.",
                 "missing": "open weights, maar niet genoemd", "extra": "genoemd, maar closed",
                 "alt": "Een tijdlijn van de 19 mijlpalen van 2021 tot 2026, met vetgedrukt de namen die je "
                        "open_names geeft: {names}."},
        "newest": {"title": "Je nieuwste open model op 2 oktober 2023",
                   "intro": "`newest_open(C.MILESTONES, 1000)`: de gestippelde lijn is dag 1000; wat daarna kwam is grijs:",
                   "cut": "dag 1000 · 2 oktober 2023",
                   "none": "Je `newest_open` geeft nog geen naam: de tijdlijn verschijnt zodra dat zo is.",
                   "ok": "SDXL, van juli 2023. DALL-E 3 werd 12 dagen eerder dan dag 1000 aangekondigd, maar is closed: "
                         "op dag 1000 was SDXL de nieuwste downloadbare beeldgenerator in de tabel.",
                   "off": "Je functie geeft {got}; op dag 1000 is de nieuwste mijlpaal met open weights SDXL.",
                   "yours": "je antwoord", "right": "de nieuwste open op dag 1000",
                   "alt": "Een tijdlijn van de mijlpalen met een gestippelde lijn bij dag 1000, 2 oktober 2023; je "
                          "antwoord: {got}."},
        "wait": {"title": "Je wachttijd na DALL-E 2",
                 "intro": "`wait(C.MILESTONES, \"DALL-E 2\")`: van DALL-E 2 tot de volgende mijlpaal met open weights:",
                 "none": "Je `wait` geeft nog geen getal: de tijdlijn verschijnt zodra dat zo is.",
                 "ok": "131 dagen, ongeveer vier maanden: op 22 augustus 2022 kwam Stable Diffusion uit, en iedereen "
                       "kon het model downloaden.",
                 "off": "Je functie geeft {got}; van DALL-E 2 tot Stable Diffusion is 131 dagen.",
                 "start": "het begin", "right": "131 dagen later: de volgende met open weights",
                 "yours": "je antwoord: {n} dagen later",
                 "alt": "Een tijdlijn van DALL-E 2 in april 2022 tot Stable Diffusion in augustus 2022, 131 dagen "
                        "later; je antwoord: {got}."},
    },
}

PICTURE_SECONDS = 3   # what the learner's function gets for each call of a picture


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(fn, *args):
    try:
        return check.with_time_limit(lambda: fn(*(copy.deepcopy(a) for a in args)), PICTURE_SECONDS)
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return None


def _figure(w: dict, body: str, said: str, bad: bool) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + body + _note(said, _LOSS_UI if bad else _UI), alt=w["title"])


def _none(w: dict) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _as_names(v):
    """A column or a list of names as a list of texts, or None."""
    if isinstance(v, pd.Series):
        v = v.tolist()
    if isinstance(v, (list, tuple)) and all(isinstance(x, str) for x in v):
        return list(v)
    return None


def _as_whole(v):
    """A whole number of days, from Python or NumPy, or None."""
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return int(f) if f == f and abs(f) < 1e6 and f == int(f) and not isinstance(v, bool) else None


def open_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["open"]
    fn = _fn(seen)
    got = _as_names(_call(fn, MILESTONES)) if fn is not None else None
    if got is None:
        return _none(w)
    want = open_names(TABLE).tolist()
    missing = [n for n in want if n not in got]
    extra = [n for n in NAMES if n in got and n not in want]
    notes = {n: w["missing"] for n in missing} | {n: w["extra"] for n in extra}
    bad = bool(missing or extra or len(got) != len(want))
    body = timeline(ROWS, lang, strong=set(got), bad=set(missing) | set(extra), notes=notes,
                    alt=w["alt"].format(names=", ".join(got) or "-"))
    said = w["off"].format(got=len(got)) if bad else w["ok"]
    return _figure(w, body, said, bad)


def newest_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["newest"]
    fn = _fn(seen)
    got = _call(fn, MILESTONES, DAY) if fn is not None else None
    if got is None:
        return _none(w)
    want = newest_open(TABLE, DAY)
    shown = _shown(got)
    shown = shown[lang] if isinstance(shown, dict) else shown
    mine = got if isinstance(got, str) and got in NAMES else None
    notes = {want: w["right"]} | ({mine: w["yours"]} if mine and mine != want else {})
    later = {r["name"] for r in ROWS if r["day"] > DAY}
    body = timeline(ROWS, lang, strong={mine} if mine else set(), bad={mine} if mine and mine != want else set(),
                    faded=later, notes=notes, cut=(DAY, w["cut"]), alt=w["alt"].format(got=shown.strip("`")))
    ok = isinstance(got, str) and got == want
    return _figure(w, body, w["ok"] if ok else w["off"].format(got=shown), not ok)


def wait_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["wait"]
    fn = _fn(seen)
    got = _call(fn, MILESTONES, "DALL-E 2") if fn is not None else None
    n = _as_whole(got)
    if n is None:
        return _none(w)
    start = _row("DALL-E 2")
    want = wait(TABLE, "DALL-E 2")
    target = next(r["name"] for r in ROWS if r["day"] == start["day"] + want)
    mine = next((r["name"] for r in ROWS if r["day"] == start["day"] + n), None)
    years = {start["year"], _row(target)["year"]} | ({_row(mine)["year"]} if mine else set())
    rows = [r for r in ROWS if min(years) <= r["year"] <= max(years)]
    notes = {"DALL-E 2": w["start"], target: w["right"]}
    if mine and mine not in notes:
        notes[mine] = w["yours"].format(n=number(n, lang))
    ok = n == want
    body = timeline(rows, lang, strong={"DALL-E 2", target}, bad={mine} if mine and mine not in ("DALL-E 2", target) else set(),
                    notes=notes, alt=w["alt"].format(got=n))
    return _figure(w, body, w["ok"] if ok else w["off"].format(got=f"`{n}`"), not ok)


# --- the exercises -------------------------------------------------------------------------------------------------------

def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(node, ast.Constant) and node.value is Ellipsis for node in ast.walk(tree))


_DOTS = Mistake("dots-left", matches=_dots_left,
                en="There is still a `...` in your code. Can you replace it with your own code?",
                nl="Er staat nog een `...` in je code. Kun je de `...` vervangen door je eigen code?")
_NO_COLUMN = Mistake("no-column", error=lambda e: isinstance(e, KeyError) and bool(e.args) and isinstance(e.args[0], str),
                     en="`{call}` stops: the table has no column with that name. Its columns are `date`, `day`, "
                        "`year`, `name`, `maker` and `weights`, in small letters, each between quotes.",
                     nl="`{call}` stopt: de tabel heeft geen kolom met de naam uit je code. De kolommen zijn `date`, `day`, "
                        "`year`, `name`, `maker` en `weights`, in kleine letters, elk tussen aanhalingstekens.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then begins with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


def _shown(value):
    """What a function gave back, in one line: a column as the list of its values, in code; a table by its size, in
    words, in the lesson's language; a NumPy number as the number it is."""
    if isinstance(value, pd.Series):
        return f"`{check._as_code(value.tolist())}`"
    if isinstance(value, pd.DataFrame):
        rows, cols = value.shape
        return {"en": f"a table of {rows} row{'' if rows == 1 else 's'} and {cols} column{'' if cols == 1 else 's'}",
                "nl": f"een tabel van {rows} {'rij' if rows == 1 else 'rijen'} en {cols} {'kolom' if cols == 1 else 'kolommen'}"}
    n = _as_whole(value) if not isinstance(value, (bool, str)) else None
    if n is not None:
        return f"`{n}`"
    text_ = check._as_value(value)
    return text_ if text_.startswith("`") else f"`{text_}`"


def _is_mask(got) -> bool:
    return isinstance(got, pd.Series) and str(got.dtype) == "bool"


# exercise 1: open_names
def _o(mask: str, back: str = 'opened["name"]') -> str:
    return f"def open_names(table):\n    opened = {mask}\n    return {back}\n"


_O_MASK = 'table[table["weights"] == "open"]'
_O_START = _o("...", "...")
_O = _o(_O_MASK)
_O_CLOSED = _o('table[table["weights"] == "closed"]')
_O_CAPITAL = _o('table[table["weights"] == "Open"]')
_O_ROWS = _o(_O_MASK, "opened")
_O_ONLY_MASK = _o('table["weights"] == "open"', "opened")
_O_ALL = _o(_O_MASK, 'table["name"]')

# exercise 2: newest_open
_N_HEAD = 'def newest_open(table, day):\n    opened = table[table["weights"] == "open"]\n'


def _nw(known: str, back: str) -> str:
    return _N_HEAD + f"    known = {known}\n    return {back}\n"


_N_KNOWN = 'opened[opened["day"] <= day]'
_N_START = _nw("...", "...")
_N = _nw(_N_KNOWN, 'known["name"].iloc[-1]')
_N_BEFORE = _nw('opened[opened["day"] < day]', 'known["name"].iloc[-1]')
_N_OLDEST = _nw(_N_KNOWN, 'known["name"].iloc[0]')
_N_ANY = _nw('table[table["day"] <= day]', 'known["name"].iloc[-1]')
_N_NO_DAY = _nw("opened", 'known["name"].iloc[-1]')
_N_COLUMN = _nw(_N_KNOWN, 'known["name"]')
_N_TAIL = _nw(_N_KNOWN, 'known["name"].tail(1)')
_N_AFTER = _nw('opened[opened["day"] >= day]', 'known["name"].iloc[-1]')

# exercise 3: wait
_W_HEAD = ('def wait(table, name):\n    start = table[table["name"] == name]["day"].iloc[0]\n'
           '    opened = table[table["weights"] == "open"]\n')


def _w(later: str, back: str) -> str:
    return _W_HEAD + f"    later = {later}\n    return {back}\n"


_W_LATER = 'opened[opened["day"] > start]'
_W_BACK = 'later["day"].min() - start'
_W_START = _w("...", "...")
_W = _w(_W_LATER, _W_BACK)
_W_AT = _w('opened[opened["day"] >= start]', _W_BACK)
_W_DAY = _w(_W_LATER, 'later["day"].min()')
_W_ANY = _w('table[table["day"] > start]', _W_BACK)
_W_LAST = _w(_W_LATER, 'later["day"].max() - start')
_W_REVERSED = _w(_W_LATER, 'start - later["day"].min()')

EXERCISES = {
    "open": FunctionBox(
        name="open",
        function="open_names",
        start=_O_START,
        solution=_O,
        visible=[(MILESTONES,)],
        hidden=[(MADE_UP,), (BEFORE_SD,)],
        show=_shown,
        first=[_DOTS],
        picture=open_picture,
        mistakes=[
            _NO_COLUMN,
            Mistake("closed", wrong=_O_CLOSED,
                    en="`{call}` gives {got}: those are the closed models, which keep their weights with their maker. "
                       "Which value of `weights` marks the ones anyone can download?",
                    nl="`{call}` geeft {got}: dat zijn de closed models, en de maker houdt de weights bij zich. Welke "
                       "waarde van `weights` hoort bij de modellen die iedereen kan downloaden?"),
            Mistake("capital", wrong=_O_CAPITAL,
                    en="`{call}` gives {got}: not one name. The column `weights` holds `\"open\"` and `\"closed\"`, in "
                       "small letters, and a text matches only when it is the same letter for letter. Is yours?",
                    nl="`{call}` geeft {got}: geen enkele naam. De kolom `weights` bevat `\"open\"` en `\"closed\"`, "
                       "in kleine letters, en een tekst is alleen gelijk als elke letter klopt. Klopt de jouwe?"),
            Mistake("whole-rows", matches=lambda got, text_: isinstance(got, pd.DataFrame),
                    en="`{call}` gives {got}: the whole rows of the open models. The exercise asks for their names "
                       "only. Which column of `opened` do you take?",
                    nl="`{call}` geeft {got}: de hele rijen van de open modellen. De oefening vraagt alleen om de "
                       "namen. Welke kolom van `opened` neem je?"),
            Mistake("mask-itself", matches=lambda got, text_: _is_mask(got),
                    en="`{call}` gives a column of `True` and `False`: that is the mask itself. Put it between the "
                       "square brackets of `table`, to keep the rows where it is `True`.",
                    nl="`{call}` geeft een kolom met `True` en `False`: dat is het mask zelf. Zet het mask tussen de "
                       "vierkante haken van `table`, om de rijen over te houden waar het `True` is."),
            Mistake("all-names", wrong=_O_ALL,
                    en="`{call}` gives every name of the table, open or closed: the column comes from `table`, not "
                       "from the rows you kept. Which one holds only the open rows?",
                    nl="`{call}` geeft elke naam van de tabel, open of closed: de kolom komt uit `table`, niet uit de "
                       "rijen die je overhield. Welke tabel bevat alleen de open rijen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the rows of `table` whose `weights` is `\"open\"`, and their column `name`.",
                      "nl": "Vervang de twee `...`: de rijen van `table` met `\"open\"` in `weights`, en de kolom `name` daarvan."},
            "arguments": {"en": "The check calls `{call}`, with one table, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(table)`?",
                          "nl": "De check roept `{call}` aan, met één tabel, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(table)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `opened` keep the rows whose `weights` is `\"open\"`, and does your function give back their column `name`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt `opened` de rijen met `\"open\"` in `weights` over, en geeft je functie de kolom `name` daarvan terug?"},
            "almost": {"en": "Right for the milestones. But `{call}` gives {got}, and it should give {want}. Does your function work on the `table` it gets?",
                       "nl": "Goed voor de mijlpalen. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie met de meegegeven `table`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it end with `return` and the column of names?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie met `return` en de kolom met namen?"},
            "correct": {"en": "Right in all {n} cases. Seven of the 19 milestones have open weights, and none of them is older than Stable Diffusion. In the picture: the timeline, with the names your function gives.",
                        "nl": "Goed in alle {n} gevallen. Zeven van de 19 mijlpalen hebben open weights, en geen enkele daarvan is ouder dan Stable Diffusion. In de afbeelding: de tijdlijn, met de namen die je functie geeft."},
        },
    ),
    "newest": FunctionBox(
        name="newest",
        function="newest_open",
        start=_N_START,
        solution=_N,
        visible=[(MILESTONES, DAY)],
        hidden=[(MADE_UP, 800), (MILESTONES, 1254), (MILESTONES, 594), (MILESTONES, 1700), (MILESTONES, 2072)],
        show=_shown,
        first=[_DOTS],
        picture=newest_picture,
        mistakes=[
            _NO_COLUMN,
            Mistake("no-rows", error=lambda e: isinstance(e, IndexError),
                    en="`{call}` stops with an error: `known` has no rows, so `.iloc[-1]` has no last value to take. "
                       "Which rows should `known` keep: those with a `day` up to and including `day`?",
                    nl="`{call}` stopt met een fout: `known` heeft geen rijen, en `.iloc[-1]` heeft geen laatste waarde "
                       "om te pakken. Welke rijen hoort `known` over te houden: de rijen met een `day` tot en met `day`?"),
            Mistake("before", wrong=_N_BEFORE,
                    en="`{call}` gives {got}, and it should give {want}: Stable Diffusion 3 Medium came out on day "
                       "1254 itself, and on that day you could download it. Which comparison lets that day through?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: Stable Diffusion 3 Medium kwam uit op dag "
                       "1254 zelf, en op dag 1254 kon je het model al downloaden. Welke vergelijking laat dag 1254 door?"),
            Mistake("oldest", wrong=_N_OLDEST,
                    en="`{call}` gives {got}, and it should give {want}: that is the oldest one with open weights, the "
                       "first row of `known`. The rows are in order of date: which row holds the newest?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de oudste met open weights, de bovenste "
                       "rij van `known`. De rijen staan op volgorde van datum: in welke rij staat de nieuwste?"),
            Mistake("any-model", wrong=_N_ANY,
                    en="`{call}` gives {got}, and it should give {want}: DALL-E 3 is the newest milestone of all on "
                       "that day, and it is closed. From which rows should `known` come?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: DALL-E 3 is op dag 1000 de nieuwste mijlpaal van "
                       "allemaal, en is closed. Uit welke rijen hoort `known` te komen?"),
            Mistake("no-day", wrong=_N_NO_DAY,
                    en="`{call}` gives {got}, and it should give {want}: Ideogram 4.0 is the newest one with open "
                       "weights in the whole table, from 2026; on day 1000 it was not out yet. Which rows of `opened` "
                       "were out on day `day`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: Ideogram 4.0 is de nieuwste met open weights in "
                       "de hele tabel, uit 2026; op dag 1000 was het model nog niet uit. Welke rijen van `opened` "
                       "waren uit op dag `day`?"),
            Mistake("one-row", matches=lambda got, text_: isinstance(got, pd.Series) and len(got) == 1,
                    en="`{call}` gives {got}: a column with one name in it. The exercise asks for the name itself, a "
                       "text. What gives the last value of a column?",
                    nl="`{call}` geeft {got}: een kolom met één naam erin. De oefening vraagt om de naam zelf, een "
                       "tekst. Wat geeft de laatste waarde van een kolom?"),
            Mistake("label", error=lambda e: isinstance(e, KeyError) and bool(e.args) and isinstance(e.args[0], int),
                    en="`{call}` stops with a `KeyError`: `[-1]` after a column looks up a row label `-1`, and the rows "
                       "keep the labels they had in the table. `.iloc[-1]` takes the last value by its place.",
                    nl="`{call}` stopt met een `KeyError`: `[-1]` na een kolom zoekt een rij met label `-1`, en de rijen "
                       "houden de labels uit de tabel. `.iloc[-1]` pakt de waarde op de laatste plaats."),
            Mistake("last-row", matches=lambda got, text_: isinstance(got, pd.Series) and "name" in got.index,
                    en="`{call}` gives the whole last row: its date, day, name and more. The exercise asks for the name "
                       "only. Which column do you take before `.iloc[-1]`?",
                    nl="`{call}` geeft de hele laatste rij: de datum, de dag, de naam en meer. De oefening vraagt alleen "
                       "om de naam. Welke kolom neem je eerst, met daarna `.iloc[-1]`?"),
            Mistake("a-column", matches=lambda got, text_: isinstance(got, pd.Series) and all(isinstance(x, str) for x in got),
                    en="`{call}` gives {got}: every name with open weights up to that day. The exercise asks for the "
                       "newest one only, the last name of the column. How do you take it?",
                    nl="`{call}` geeft {got}: elke naam met open weights tot en met dag `day`. De oefening vraagt alleen om de "
                       "nieuwste, de laatste naam van de kolom. Hoe pak je de laatste naam?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the rows of `opened` with a `day` up to and including `day`, and the last name among them.",
                      "nl": "Vervang de twee `...`: de rijen van `opened` met een `day` tot en met `day`, en de laatste naam daarvan."},
            "arguments": {"en": "The check calls `{call}`, with a table and a day, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(table, day)`?",
                          "nl": "De check roept `{call}` aan, met een tabel en een dag, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(table, day)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `known` keep the rows of `opened` with a `day` up to and including `day`, and does your function give back the last name among them?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt `known` de rijen van `opened` met een `day` tot en met `day` over, en geeft je functie de laatste naam daarvan terug?"},
            "almost": {"en": "Right for day 1000. But `{call}` gives {got}, and it should give {want}. Does your function use the `table` and the `day` it gets?",
                       "nl": "Goed voor dag 1000. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `table` en `day`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it end with `return` and the name?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie met `return` en de naam?"},
            "correct": {"en": "Right in all {n} cases. On day 594 Stable Diffusion itself counts: it came out that day. In the picture: the timeline on 2 October 2023, with your answer.",
                        "nl": "Goed in alle {n} gevallen. Op dag 594 telt Stable Diffusion zelf mee: het model kwam precies op dag 594 uit. In de afbeelding: de tijdlijn op 2 oktober 2023, met je antwoord."},
        },
    ),
    "wait": FunctionBox(
        name="wait",
        function="wait",
        start=_W_START,
        solution=_W,
        visible=[(MILESTONES, "DALL-E 2")],
        hidden=[(MILESTONES, "Imagen"), (MILESTONES, "DALL-E"), (MILESTONES, "Stable Diffusion"),
                (MILESTONES, "DALL-E 3"), (MILESTONES, "4o image generation"), (MADE_UP, "Model C")],
        show=_shown,
        first=[_DOTS],
        picture=wait_picture,
        mistakes=[
            _NO_COLUMN,
            Mistake("at-start", wrong=_W_AT,
                    en="`{call}` gives {got}, and it should give {want}: Stable Diffusion has open weights itself, and "
                       "your function finds it again, on its own day. The next one comes after `start`: which "
                       "comparison leaves `start` out?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: Stable Diffusion heeft zelf open weights, en je "
                       "functie vindt het model opnieuw, op de dag van het model zelf. De volgende komt na `start`: welke "
                       "vergelijking laat `start` weg?"),
            Mistake("day-itself", wrong=_W_DAY,
                    en="`{call}` gives {got}, and it should give {want}: {got} is the day of the next one with open "
                       "weights, counted from DALL-E in 2021. How many days is that after `start`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: {got} is de dag van de volgende met open "
                       "weights, geteld vanaf DALL-E in 2021. Hoeveel dagen is dat na `start`?"),
            Mistake("any-model", wrong=_W_ANY,
                    en="`{call}` gives {got}, and it should give {want}: your function counts to the next milestone of "
                       "any kind, such as Imagen after DALL-E 2, which is closed. From which rows should `later` come?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie telt tot de volgende mijlpaal van elk "
                       "soort, zoals Imagen na DALL-E 2, en Imagen is closed. Uit welke rijen hoort `later` te komen?"),
            Mistake("last", wrong=_W_LAST,
                    en="`{call}` gives {got}, and it should give {want}: that is the wait until the last one with "
                       "open weights in the table, in 2026. The next one has the smallest `day` after `start`: what "
                       "gives the smallest value of a column?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de wachttijd tot de laatste met open "
                       "weights in de tabel, in 2026. De volgende heeft de kleinste `day` na `start`: wat geeft de "
                       "kleinste waarde van een kolom?"),
            Mistake("reversed", wrong=_W_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: a wait of fewer than zero days. Which of the "
                       "two days is the larger one, and which goes first in the subtraction?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een wachttijd van minder dan nul dagen. Welke "
                       "van de twee dagen is de grootste, en welke komt vooraan bij het aftrekken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the rows of `opened` with a `day` after `start`, and the days from `start` to the smallest `day` among them.",
                      "nl": "Vervang de twee `...`: de rijen van `opened` met een `day` na `start`, en het aantal dagen van `start` tot de kleinste `day` daarvan."},
            "arguments": {"en": "The check calls `{call}`, with a table and a name, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(table, name)`?",
                          "nl": "De check roept `{call}` aan, met een tabel en een naam, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(table, name)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `later` keep the rows of `opened` with a `day` after `start`, and does your function give back the smallest `day` among them minus `start`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt `later` de rijen van `opened` met een `day` na `start` over, en geeft je functie de kleinste `day` daarvan min `start` terug?"},
            "almost": {"en": "Right for DALL-E 2. But `{call}` gives {got}, and it should give {want}. Does your function use the `table` and the `name` it gets?",
                       "nl": "Goed voor DALL-E 2. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `table` en `name`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it end with `return` and the number of days?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie met `return` en het aantal dagen?"},
            "correct": {"en": "Right in all {n} cases. For Stable Diffusion itself it is 316 days, to SDXL: the next one after it, not Stable Diffusion again. In the picture: from DALL-E 2 to Stable Diffusion.",
                        "nl": "Goed in alle {n} gevallen. Voor Stable Diffusion zelf is het 316 dagen, tot SDXL: de volgende erna, niet opnieuw Stable Diffusion. In de afbeelding: van DALL-E 2 tot Stable Diffusion."},
        },
    ),
}

# The lesson is done when these are correct. "latent" is the choice question at the end.
REQUIRED = ["open", "newest", "wait", "latent"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("open", _O_START, "empty", None),
    ("open", "", "empty", None),
    ("open", _O, "correct", None),
    ("open", _o(_O_MASK, 'opened["name"].tolist()'), "correct", None),
    ("open", 'def open_names(table):\n    return table[table["weights"] == "open"]["name"]\n', "correct", None),
    ("open", _o('table[table["weights"] != "closed"]'), "correct", None),
    ("open", _O_CLOSED, "wrong", "closed"),
    ("open", _O_CAPITAL, "wrong", "capital"),
    ("open", _O_ROWS, "wrong", "whole-rows"),
    ("open", _O_ONLY_MASK, "wrong", "mask-itself"),
    ("open", _O_ALL, "wrong", "all-names"),
    ("open", _o('table[table["Weights"] == "open"]'), "error", "no-column"),
    ("open", _o(_O_MASK, 'opend["name"]'), "error", None),
    ("open", _O.replace("def open_names(table):", "def open_names():"), "error", "arguments"),
    ("open", _O.replace('    return opened["name"]\n', ""), "wrong", "no-return"),
    ("open", _O.replace('    return opened["name"]\n', '    print(opened["name"])\n'), "wrong", "prints"),
    ("open", _o(_O_MASK, "..."), "wrong", "dots-left"),
    ("open", "x = 1\n", "wrong", "no-function"),
    ("newest", _N_START, "empty", None),
    ("newest", "", "empty", None),
    ("newest", _N, "correct", None),
    ("newest", _nw(_N_KNOWN, 'known["name"].tolist()[-1]'), "correct", None),
    ("newest", _nw(_N_KNOWN, 'known.iloc[-1]["name"]'), "correct", None),
    ("newest", _nw(_N_KNOWN, 'known[known["day"] == known["day"].max()]["name"].iloc[0]'), "correct", None),
    ("newest", _N_BEFORE, "wrong", "before"),
    ("newest", _N_OLDEST, "wrong", "oldest"),
    ("newest", _N_ANY, "wrong", "any-model"),
    ("newest", _N_NO_DAY, "wrong", "no-day"),
    ("newest", _N_AFTER, "wrong", None),
    ("newest", _N_TAIL, "wrong", "one-row"),
    ("newest", _N_COLUMN, "wrong", "a-column"),
    ("newest", _nw(_N_KNOWN, 'known.iloc[-1]'), "wrong", "last-row"),
    ("newest", _nw(_N_KNOWN, 'known["name"][-1]'), "error", "label"),
    ("newest", _nw('opened[opened["day"] < 0]', 'known["name"].iloc[-1]'), "error", "no-rows"),
    ("newest", _nw('opened[opened["Day"] <= day]', 'known["name"].iloc[-1]'), "error", "no-column"),
    ("newest", _nw('opened[opened["day"] <= day]', 'knwon["name"].iloc[-1]'), "error", None),
    ("newest", _nw('opened[opened["day"] <= 1000]', 'known["name"].iloc[-1]'), "almost", None),
    ("newest", _N.replace("def newest_open(table, day):", "def newest_open(table):"), "error", "arguments"),
    ("newest", _N.replace('    return known["name"].iloc[-1]\n', ""), "wrong", "no-return"),
    ("newest", _N.replace('    return known["name"].iloc[-1]\n', '    print(known["name"].iloc[-1])\n'), "wrong", "prints"),
    ("newest", "x = 1\n", "wrong", "no-function"),
    ("wait", _W_START, "empty", None),
    ("wait", "", "empty", None),
    ("wait", _W, "correct", None),
    ("wait", _w(_W_LATER, 'later["day"].iloc[0] - start'), "correct", None),
    ("wait", _w(_W_LATER, 'min(later["day"]) - start'), "correct", None),
    ("wait", _W_AT, "wrong", "at-start"),
    ("wait", _W_DAY, "wrong", "day-itself"),
    ("wait", _W_ANY, "wrong", "any-model"),
    ("wait", _W_LAST, "wrong", "last"),
    ("wait", _W_REVERSED, "wrong", "reversed"),
    ("wait", _w(_W_LATER, 'later["day"].min() - 463'), "almost", None),
    ("wait", _w('opened[opened["Day"] > start]', _W_BACK), "error", "no-column"),
    ("wait", _w('opened[opened["day"] > strat]', _W_BACK), "error", None),
    ("wait", _W.replace("def wait(table, name):", "def wait(table):"), "error", "arguments"),
    ("wait", _W.replace(f"    return {_W_BACK}\n", ""), "wrong", "no-return"),
    ("wait", _W.replace(f"    return {_W_BACK}\n", f"    print({_W_BACK})\n"), "wrong", "prints"),
    ("wait", "x = 1\n", "wrong", "no-function"),
]
