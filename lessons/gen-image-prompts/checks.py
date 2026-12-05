# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-image-prompts: prompts for an image generator. The course's recorded pictures of Stable
Diffusion 1.5 with LCM-LoRA (data/course-image-prompts.json and the pictures in data/course-image-prompts/, made by
data/tools/record_course_image_prompts.py from RECORD), the tokenizer of its text encoder
(everything_ai.clip_tokenizer), a prompt built from parts (build_prompt), a negative prompt split off a prompt
(split_negative), and a prompt cut to the 75 tokens the text encoder reads (fit). And the pictures: a slider through a
prompt built part by part, four seeds, a harbor with and without boats, a long prompt, and the learner's prompts beside
the recorded pictures."""
import base64
import copy
import html
import json
import re

from everything_ai import check, imagegen, paths, yours
from everything_ai.check import FunctionBox, Mistake
from everything_ai.clip_tokenizer import tokenizer

LESSON = "gen-image-prompts"
LANGS = ("en", "nl")

DATA = "data/course-image-prompts.json"     # see data/README.md
FOLDER = "data/course-image-prompts"
DOWNLOADS = {"Stable Diffusion 1.5": imagegen.files()}   # what the demo downloads, for the line under the header
LIMIT = 75                                  # tokens of a prompt the text encoder reads: 77 with the start and end token

SUBJECT = "a lighthouse on a rocky coast"
STOPS = [[], ["watercolor"], ["watercolor", "at sunset"], ["watercolor", "at sunset", "aerial view"]]
STOP_KEYS = ["subject", "style", "light", "framing"]
SEED_PROMPT = SUBJECT + ", watercolor, at sunset"
SEEDS = [0, 1, 2, 3]
HARBOR = "a harbor at dawn, oil painting"
HARBOR_NO = "a harbor at dawn, no boats, oil painting"
# words that are often added to prompts, 77 tokens together: with the subject in front, the first 75 tokens of the
# prompt end exactly after "serene"
LONG = ["highly detailed", "sharp focus", "intricate", "elegant", "smooth", "digital painting", "concept art",
        "illustration", "ultra realistic", "cinematic lighting", "dramatic sky", "vibrant colors", "soft shadows",
        "golden hour", "volumetric light", "award winning", "masterpiece", "best quality", "matte painting",
        "wide angle lens", "depth of field", "crisp edges", "rich textures", "serene", "warm tones", "calm sea",
        "clear horizon"]


def count(text: str) -> int:
    """The tokens of a text, without the start and end token, as the text encoder counts them."""
    return tokenizer().count(text)


def build_prompt(subject, modifiers):
    parts = [subject.strip()] + [m.strip() for m in modifiers if m.strip()]
    return ", ".join(parts)


def split_negative(prompt):
    keep, leave_out = [], []
    for part in prompt.split(","):
        part = part.strip()
        if part.startswith("no "):
            leave_out.append(part[3:])
        else:
            keep.append(part)
    return ", ".join(keep), ", ".join(leave_out)


def fit(parts):
    prompt = parts[0]
    for part in parts[1:]:
        longer = prompt + ", " + part
        if count(longer) > 75:
            break
        prompt = longer
    return prompt


LONG_FIRST = ", ".join([SUBJECT] + LONG)
LONG_LAST = ", ".join(LONG + [SUBJECT])
FITTED = fit([SUBJECT] + LONG)

# What data/tools/record_course_image_prompts.py makes, each with seed 0 unless it says otherwise.
RECORD = (
    [{"key": key, "prompt": build_prompt(SUBJECT, mods)} for key, mods in zip(STOP_KEYS, STOPS)]
    + [{"key": f"seed-{s}", "prompt": SEED_PROMPT, "seed": s} for s in SEEDS[1:]]
    + [{"key": "harbor", "prompt": HARBOR},
       {"key": "harbor-no-boats", "prompt": HARBOR_NO},
       {"key": "harbor-negative", "prompt": HARBOR, "negative": "boats"},
       {"key": "long-last", "prompt": LONG_LAST},
       {"key": "long-first", "prompt": LONG_FIRST},
       {"key": "long-fitted", "prompt": FITTED}]
)


# ======== the recorded pictures ========================================================================================

def recorded() -> dict:
    """The course's run (data/course-image-prompts.json): its settings, and for every picture its prompt, negative
    prompt, seed, the seconds it took and the SHA-256 of its pixels."""
    return check.kept((LESSON, "recorded"), lambda: json.loads((paths.ROOT / DATA).read_text(encoding="utf-8")))


def key_of(prompt, negative="", seed=0):
    """The recorded picture of this prompt, negative prompt and seed, or None: the course recorded only its own
    prompts."""
    if not isinstance(prompt, str) or not isinstance(negative, str):
        return None
    for key, p in recorded()["pictures"].items():
        if p["prompt"] == prompt and p["negative"] == negative and p["seed"] == seed:
            return key
    return None


def jpg(key: str) -> str:
    """A recorded picture as a data address for <img>."""
    def make():
        raw = (paths.ROOT / FOLDER / f"{key}.jpg").read_bytes()
        return "data:image/jpeg;base64," + base64.b64encode(raw).decode("ascii")
    return check.kept((LESSON, "jpg", key), make)


def same_pixels(a: str, b: str) -> bool:
    """Whether two recorded pictures had the same pixels, before they were made smaller."""
    p = recorded()["pictures"]
    return p[a]["sha256"] == p[b]["sha256"]


def seconds(lang: str) -> str:
    """The seconds a picture took in the course's run, on average."""
    p = recorded()["pictures"]
    return number(sum(x["seconds"] for x in p.values()) / len(p), lang)


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = ("font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;"
            "max-width:var(--ea-measure)")
_CODE = "font-family:var(--ea-font-code);font-size:11px;line-height:1.4;overflow-wrap:anywhere;color:var(--ea-ink)"
_HEAD = "font-family:var(--ea-font-ui);font-size:0.85rem;font-weight:600;color:var(--ea-ink-2);margin:0.2rem 0 0.4rem"
WIDTH = 330


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code and *words* in italics."""
    return "".join(f"<code>{part}</code>" if k % 2 else re.sub(r"\*([^*]+)\*", r"<em>\1</em>", part)
                   for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _img(key: str, alt: str) -> str:
    return (f'<img src="{jpg(key)}" alt="{html.escape(alt)}" '
            f'style="display:block;width:100%;aspect-ratio:1;border-radius:4px">')


def _empty(text_: str) -> str:
    """The place of a picture the course did not record."""
    return (f'<div style="aspect-ratio:1;border:1px dashed var(--ea-line);border-radius:4px;display:flex;'
            f'align-items:center;justify-content:center;text-align:center;padding:0.5rem;box-sizing:border-box;'
            f'font-family:var(--ea-font-ui);font-size:12px;color:var(--ea-ink-2)">{html.escape(text_)}</div>')


def _cell(picture: str, caption: str, label: str = "", bad: bool = False) -> str:
    top = (f'<div style="font-family:var(--ea-font-ui);font-size:12px;font-weight:600;'
           f'color:{"var(--ea-loss-text)" if bad else "var(--ea-ink-2)"};margin-bottom:0.2rem">{html.escape(label)}</div>'
           if label else "")
    return f'<div>{top}{picture}<div style="{_CODE};margin-top:0.25rem">{caption}</div></div>'


def _grid(cells: list) -> str:
    return (f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;max-width:{WIDTH}px">'
            f'{"".join(cells)}</div>')


def _prompt_html(prompt: str, negative: str, lang: str) -> str:
    word = {"en": "negative prompt", "nl": "negative prompt"}[lang]
    out = html.escape(prompt)
    if negative:
        out += f'<br><span style="color:var(--ea-ink-2)">{word}:</span> {html.escape(negative)}'
    return out


def _block(title: str, body: str) -> str:
    return f'<div style="max-width:{WIDTH}px"><div style="{_HEAD}">{html.escape(title)}</div>{body}</div>'


FIGURE_TEXT = {
    "en": {
        "seed": "seed {seed}",
        "seeds-title": "One prompt, four seeds",
        "seeds-alt": "Four watercolor pictures of a lighthouse on a rocky coast at sunset, for the seeds 0 to 3.",
        "harbor-title": "A harbor without boats?",
        "harbor-plain": "The prompt",
        "harbor-no": "With no boats in the prompt",
        "harbor-negative": "With boats as the negative prompt",
        "harbor-alt": "Three oil paintings of a harbor at dawn: as asked, with no boats in the prompt, and with boats as "
                      "the negative prompt.",
        "harbor-note": "All three with seed 0. Writing *no boats* puts the word *boats* in the prompt; the negative "
                       "prompt is where they can be left out.",
        "long-title": "A long prompt",
        "long-last": "Subject last: {n} tokens",
        "long-first": "Subject first: {n} tokens",
        "long-alt": "Two pictures of the same long prompt with seed 0: with the subject at the end, and with the "
                    "subject at the start.",
        "long-tail": "… {words} more words",
    },
    "nl": {
        "seed": "seed {seed}",
        "seeds-title": "Eén prompt, vier seeds",
        "seeds-alt": "Vier aquarellen van een vuurtoren op een rotsachtige kust bij zonsondergang, voor de seeds 0 tot "
                     "en met 3.",
        "harbor-title": "Een haven zonder boten?",
        "harbor-plain": "De prompt",
        "harbor-no": "Met no boats in de prompt",
        "harbor-negative": "Met boats als negative prompt",
        "harbor-alt": "Drie olieverfschilderijen van een haven bij dageraad: zoals gevraagd, met no boats in de prompt, "
                      "en met boats als negative prompt.",
        "harbor-note": "Alle drie met seed 0. Wie *no boats* schrijft zet het woord *boats* in de prompt; in de "
                       "negative prompt kunnen de boten wegblijven.",
        "long-title": "Een lange prompt",
        "long-last": "Onderwerp achteraan: {n} tokens",
        "long-first": "Onderwerp vooraan: {n} tokens",
        "long-alt": "Twee beelden van dezelfde lange prompt met seed 0: met het onderwerp aan het eind, en met het "
                    "onderwerp aan het begin.",
        "long-tail": "… nog {words} woorden",
    },
}


def seeds_figure(lang: str) -> str:
    """The prompt of the third stop of the slider with the seeds 0 to 3."""
    lang = _lang(lang)
    w = FIGURE_TEXT[lang]
    keys = ["light"] + [f"seed-{s}" for s in SEEDS[1:]]
    cells = [_cell(_img(k, w["seed"].format(seed=s)), html.escape(w["seed"].format(seed=s))) for k, s in zip(keys, SEEDS)]
    return _block(w["seeds-title"], f'<div role="img" aria-label="{html.escape(w["seeds-alt"])}">{_grid(cells)}</div>'
                  + f'<div style="{_CODE};margin-top:0.4rem">{html.escape(SEED_PROMPT)}</div>')


def harbor_figure(lang: str) -> str:
    """The harbor as asked, with "no boats" in the prompt, and with "boats" as the negative prompt."""
    lang = _lang(lang)
    w = FIGURE_TEXT[lang]
    cells = [_cell(_img("harbor", w["harbor-plain"]), _prompt_html(HARBOR, "", lang), w["harbor-plain"]),
             _cell(_img("harbor-no-boats", w["harbor-no"]), _prompt_html(HARBOR_NO, "", lang), w["harbor-no"]),
             _cell(_img("harbor-negative", w["harbor-negative"]), _prompt_html(HARBOR, "boats", lang),
                   w["harbor-negative"]),
             f'<div style="{_UI};margin-top:1.2rem">{_inline_md(w["harbor-note"])}</div>']
    return _block(w["harbor-title"], f'<div role="img" aria-label="{html.escape(w["harbor-alt"])}">{_grid(cells)}</div>')


def _inline_md(text_: str) -> str:
    """Escaped text in which *words* are set in italics."""
    return "".join(f"<em>{part}</em>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("*")))


def _short(prompt: str, first: int, lang: str) -> str:
    """The first words of a long prompt, and how many words follow."""
    words = prompt.split()
    rest = len(words) - first
    return html.escape(" ".join(words[:first])) + (" " + html.escape(FIGURE_TEXT[lang]["long-tail"].format(words=rest))
                                                     if rest > 0 else "")


def long_figure(lang: str) -> str:
    """The long prompt with the subject last, and with the subject first."""
    lang = _lang(lang)
    w = FIGURE_TEXT[lang]
    last, first = w["long-last"].format(n=count(LONG_LAST)), w["long-first"].format(n=count(LONG_FIRST))
    cells = [_cell(_img("long-last", last), _short(", ".join(LONG), 6, lang) + "<br>… " + html.escape(SUBJECT), last),
             _cell(_img("long-first", first), html.escape(SUBJECT) + ", " + _short(", ".join(LONG), 4, lang), first)]
    return _block(w["long-title"], f'<div role="img" aria-label="{html.escape(w["long-alt"])}">{_grid(cells)}</div>')


EXPLORE_TEXT = {
    "en": {
        "tokens": "{n} tokens",
        "alt": "The recorded picture of the prompt: {prompt}",
        1: "**The subject alone.** Green cliffs, waves on dark rocks and a small white lighthouse at the top left: "
           "without a word for the style, the model made something like a photo.",
        2: "**A style.** *watercolor* changes more than the paint: flat, bright colors and soft shapes, and with the "
           "same seed the lighthouse is now large, at the top in the middle.",
        3: "**Light.** *at sunset*: an orange and purple sky with a low sun, and the cliff and the lighthouse dark "
           "against it.",
        4: "**Framing.** *aerial view*: the coast seen from high up, a cliff and a calm sea, and the lighthouse is "
           "gone. Every word pulls at the picture, and here *aerial view* pulled harder than the subject.",
    },
    "nl": {
        "tokens": "{n} tokens",
        "alt": "Het opgenomen beeld van de prompt: {prompt}",
        1: "**Alleen het onderwerp.** Groene kliffen, golven op donkere rotsen en linksboven een kleine witte "
           "vuurtoren: zonder woord voor de stijl maakte het model iets wat op een foto lijkt.",
        2: "**Een stijl.** *watercolor* verandert meer dan de verf: vlakke, felle kleuren en zachte vormen, en met "
           "dezelfde seed staat de vuurtoren nu groot in beeld, bovenaan in het midden.",
        3: "**Licht.** *at sunset*: een oranje en paarse lucht met een lage zon, en de klif en de vuurtoren steken "
           "er donker tegen af.",
        4: "**Kader.** *aerial view*: de kust van hoog boven gezien, een klif en een kalme zee, en de vuurtoren is "
           "weg. Elk woord trekt aan het beeld, en hier trok *aerial view* harder dan het onderwerp.",
    },
}


def explore_frame(i: int, lang: str) -> tuple[str, str]:
    """Stop i of the slider: the recorded picture of the prompt with the first i parts, the newest part in bold, and
    what changed."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    i = int(i)
    mods = STOPS[i - 1]
    prompt = build_prompt(SUBJECT, mods)
    parts = [html.escape(SUBJECT)] + [html.escape(m) for m in mods]
    parts[-1] = f'<strong>{parts[-1]}</strong>'
    body = (f'<div style="max-width:{WIDTH}px">{_img(STOP_KEYS[i - 1], w["alt"].format(prompt=prompt))}'
            f'<div style="{_CODE};margin-top:0.4rem">{", ".join(parts)}</div>'
            f'<div style="{_UI}">{html.escape(w["tokens"].format(n=count(prompt)))}</div></div>')
    return body, w[i]


# --- under the checks ---------------------------------------------------------------------------------------------------

YOURS_TEXT = {
    "en": {
        "build": {"title": "Your prompts, part by part",
                  "intro": "`build_prompt` for the four stops of the slider, each with the course's recorded picture of "
                           "the prompt your function builds:",
                  "missing": "Not recorded",
                  "none": "Your `build_prompt` does not give a text for every stop yet: the pictures appear when it does.",
                  "ok": "These are the course's own prompts, so every one has its recorded picture.",
                  "off": "For {mods}, your function builds `{got}`, and the course recorded `{want}`.",
                  "alt": "Four pictures, one for each prompt your build_prompt builds: {prompts}."},
        "negative": {"title": "Your negative prompt",
                     "intro": "`split_negative` takes *no boats* out of the prompt of the harbor. Left, the prompt as "
                              "written; right, what your function makes of it:",
                     "written": "As written", "yours": "Split by your function",
                     "missing": "Not recorded",
                     "none": "Your `split_negative` does not give two texts yet: the pictures appear when it does.",
                     "ok": "With *no boats* in the prompt there are boats; with *boats* as the negative prompt, they "
                           "are gone.",
                     "off": "Your function gives the prompt `{prompt}` and the negative prompt `{negative}`; the course "
                            "recorded `{want_prompt}` with `{want_negative}`.",
                     "alt": "Two pictures of a harbor at dawn: with no boats in the prompt, and as your split_negative "
                            "splits it."},
        "fit": {"title": "Your prompt within 75 tokens",
                "intro": "`fit(C.LONG_PARTS)`: the 77 places the text encoder reads, a start token, the tokens of your "
                         "prompt, and end tokens up to 77:",
                "bar": "start · your prompt: {n} tokens · end",
                "over": "{n} tokens: {extra} more than the model reads",
                "left": "Left out: {parts}",
                "whole": "The whole prompt: {n} tokens", "yours": "Your prompt: {n} tokens",
                "missing": "Not recorded",
                "none": "Your `fit` does not give a text yet: the picture appears when it does.",
                "ok": "The same picture, pixel for pixel: the model never read the words after token 75, so leaving "
                      "them out changes nothing.",
                "off": "Your prompt has {n} tokens, and `fit` should keep {want}: the parts up to and including "
                       "*serene*.",
                "alt": "A bar of 77 places with {n} tokens of your prompt, and two pictures: of the whole long prompt, "
                       "and of your prompt."},
    },
    "nl": {
        "build": {"title": "Je prompts, deel voor deel",
                  "intro": "`build_prompt` voor de vier stappen van de slider, elk met het opgenomen beeld van de course "
                           "bij de prompt die je functie bouwt:",
                  "missing": "Niet opgenomen",
                  "none": "Je `build_prompt` geeft nog niet bij elke stap een tekst: de beelden verschijnen zodra dat "
                          "zo is.",
                  "ok": "Dit zijn de prompts van de course zelf, en bij elke prompt hoort een opgenomen beeld.",
                  "off": "Bij {mods} bouwt je functie `{got}`, en de course nam `{want}` op.",
                  "alt": "Vier beelden, één bij elke prompt die je build_prompt bouwt: {prompts}."},
        "negative": {"title": "Je negative prompt",
                     "intro": "`split_negative` haalt *no boats* uit de prompt van de haven. Links de prompt zoals "
                              "geschreven; rechts wat je functie ervan maakt:",
                     "written": "Zoals geschreven", "yours": "Gesplitst door je functie",
                     "missing": "Niet opgenomen",
                     "none": "Je `split_negative` geeft nog geen twee teksten: de beelden verschijnen zodra dat zo is.",
                     "ok": "Met *no boats* in de prompt staan er boten; met *boats* als negative prompt zijn de boten weg.",
                     "off": "Je functie geeft de prompt `{prompt}` en de negative prompt `{negative}`; de course nam "
                            "`{want_prompt}` op, met `{want_negative}`.",
                     "alt": "Twee beelden van een haven bij dageraad: met no boats in de prompt, en zoals je "
                            "split_negative de prompt splitst."},
        "fit": {"title": "Je prompt binnen 75 tokens",
                "intro": "`fit(C.LONG_PARTS)`: de 77 plaatsen die de text encoder leest, een starttoken, de tokens van "
                         "je prompt, en eindtokens tot 77:",
                "bar": "start · je prompt: {n} tokens · eind",
                "over": "{n} tokens: {extra} meer dan het model leest",
                "left": "Weggelaten: {parts}",
                "whole": "De hele prompt: {n} tokens", "yours": "Je prompt: {n} tokens",
                "missing": "Niet opgenomen",
                "none": "Je `fit` geeft nog geen tekst: het beeld verschijnt zodra dat zo is.",
                "ok": "Hetzelfde beeld, pixel voor pixel: het model las de woorden na token 75 nooit, en weglaten "
                      "verandert niets.",
                "off": "Je prompt heeft {n} tokens, en `fit` hoort er {want} te houden: de delen tot en met "
                       "*serene*.",
                "alt": "Een balk van 77 plaatsen met {n} tokens van je prompt, en twee beelden: van de hele lange "
                       "prompt, en van je prompt."},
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


def build_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["build"]
    fn = _fn(seen)
    got = [_call(fn, SUBJECT, list(mods)) for mods in STOPS] if fn is not None else None
    if got is None or not all(isinstance(g, str) for g in got):
        return _none(w)
    want = [build_prompt(SUBJECT, mods) for mods in STOPS]
    cells = []
    for g, r in zip(got, want):
        key = key_of(g)
        cells.append(_cell(_img(key, g) if key else _empty(w["missing"]), html.escape(g), bad=g != r))
    wrong = [g != r for g, r in zip(got, want)]
    if any(wrong):
        k = wrong.index(True)
        said = w["off"].format(mods=check._as_code(STOPS[k]), got=got[k], want=want[k])
    else:
        said = w["ok"]
    alt = w["alt"].format(prompts="; ".join(got))
    return _figure(w, f'<div role="img" aria-label="{html.escape(alt)}">{_grid(cells)}</div>', said, any(wrong))


def _two_texts(v):
    """v as (prompt, negative prompt), two texts, or None."""
    if isinstance(v, (tuple, list)) and len(v) == 2 and all(isinstance(x, str) for x in v):
        return tuple(v)
    return None


def negative_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["negative"]
    fn = _fn(seen)
    got = _two_texts(_call(fn, HARBOR_NO)) if fn is not None else None
    if got is None:
        return _none(w)
    want = split_negative(HARBOR_NO)
    key = key_of(*got)
    cells = [_cell(_img("harbor-no-boats", HARBOR_NO), _prompt_html(HARBOR_NO, "", lang), w["written"]),
             _cell(_img(key, got[0]) if key else _empty(w["missing"]), _prompt_html(*got, lang), w["yours"],
                   bad=got != want)]
    if got != want:
        said = w["off"].format(prompt=got[0], negative=got[1], want_prompt=want[0], want_negative=want[1])
    else:
        said = w["ok"]
    return _figure(w, f'<div role="img" aria-label="{html.escape(w["alt"])}">{_grid(cells)}</div>', said, got != want)


def token_bar(n: int, lang: str) -> str:
    """The 77 places of the text encoder: the start token, n tokens of a prompt (those after 75 in the color of
    mistakes, since they are lost), and the end token with end tokens up to 77."""
    w = YOURS_TEXT[lang]["fit"]
    cell = WIDTH / 77
    parts = []
    for i in range(77):
        if i == 0 or i == min(n, LIMIT) + 1:
            fill = "var(--ea-ink)"
        elif i <= min(n, LIMIT):
            fill = "var(--ea-ink-2)"
        else:
            fill = "var(--ea-line)"
        parts.append(f'<rect x="{i * cell:.2f}" y="0" width="{cell - 0.6:.2f}" height="14" style="fill:{fill}"/>')
    label = w["bar"].format(n=n) if n <= LIMIT else w["over"].format(n=n, extra=n - LIMIT)
    ink = "var(--ea-ink-2)" if n <= LIMIT else "var(--ea-loss-text)"
    if n > LIMIT:   # the lost tokens hang under the bar
        lost = min(n - LIMIT, 77)
        parts.append(f'<rect x="{(77 - lost) * cell:.2f}" y="17" width="{lost * cell - 0.6:.2f}" height="4" '
                     f'style="fill:var(--ea-loss)"/>')
    parts.append(f'<text x="0" y="36" style="font-size:12px;fill:{ink}">{html.escape(label)}</text>')
    return (f'<svg viewBox="0 0 {WIDTH} 40" role="img" style="width:100%;max-width:{WIDTH}px;height:auto;'
            f'font-family:var(--ea-font-ui);margin:0.3rem 0"><title>{html.escape(label)}</title>{"".join(parts)}</svg>')


def fit_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["fit"]
    fn = _fn(seen)
    got = _call(fn, list(LONG_PARTS)) if fn is not None else None
    if not isinstance(got, str):
        return _none(w)
    n = count(got)
    kept = [p.strip() for p in got.split(",")]
    left = [p for p in LONG_PARTS if p not in kept]
    body = token_bar(n, lang) + f'<div style="{_CODE}">{html.escape(got)}</div>'
    if left:
        body += _note(w["left"].format(parts=", ".join(left)))
    whole, mine = w["whole"].format(n=count(LONG_FIRST)), w["yours"].format(n=n)
    key = key_of(got)
    cells = [_cell(_img("long-first", whole), "", whole),
             _cell(_img(key, mine) if key else _empty(w["missing"]), "", mine, bad=got != FITTED)]
    body += f'<div style="margin-top:0.5rem" role="img" aria-label="{html.escape(w["alt"].format(n=n))}">{_grid(cells)}</div>'
    if got == FITTED:
        said = w["ok"]
    else:
        said = w["off"].format(n=n, want=count(FITTED))
    return _figure(w, body, said, got != FITTED)


# ======== the exercises ================================================================================================

class _Named(list):
    """A list a check message calls by its name, as the lesson writes it, such as `C.LONG_PARTS`. The learner's code
    gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(list(self), memo)


LONG_PARTS = _Named([SUBJECT] + LONG, "C.LONG_PARTS")
SUBJECT_LAST = _Named(LONG + [SUBJECT], "C.SUBJECT_LAST")
WITHOUT_SERENE = _Named([SUBJECT] + [p for p in LONG if p != "serene"], "C.WITHOUT_SERENE")
HOUSES = "a long row of small white houses along the shore with red roofs and blue doors"   # 16 tokens
BIG_PART = _Named([SUBJECT] + LONG[:20] + [HOUSES, "serene"], "C.BIG_PART")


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

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then begins with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


def _show_text(v):
    """A text the way the lessons write it; a long prompt by its number of tokens and how it ends."""
    if isinstance(v, str) and len(v) > 70:
        n = count(v)
        tail = check._as_code("…" + v[-32:])
        return {"en": f"a prompt of {n} tokens that ends in {tail}", "nl": f"een prompt van {n} tokens, met aan het eind {tail}"}
    text_ = check._as_value(v)
    return text_ if text_.startswith("`") else f"`{text_}`"


def _show_two(v):
    pair = _two_texts(v)
    if pair is not None:
        return f"`({check._as_code(pair[0])}, {check._as_code(pair[1])})`"
    text_ = check._as_value(v)
    return text_ if text_.startswith("`") else f"`{text_}`"


def _same_two(a, b) -> bool:
    x, y = _two_texts(a), _two_texts(b)
    if x is not None and y is not None:
        return x == y
    return x is None and y is None and check.same_value(a, b)


# exercise 1: build_prompt
_B_HEAD = ("def build_prompt(subject, modifiers):\n"
           "    parts = [subject.strip()]\n"
           "    for modifier in modifiers:\n")


def _b(body: str, back: str) -> str:
    return _B_HEAD + body + f"    return {back}\n"


_B_START = _b("        ...\n", "...")
_B_BODY = "        if modifier.strip():\n            parts.append(modifier.strip())\n"
_B = _b(_B_BODY, '", ".join(parts)')
_B_NO_STRIP = _b("        if modifier.strip():\n            parts.append(modifier)\n", '", ".join(parts)')
_B_EMPTY = _b("        parts.append(modifier.strip())\n", '", ".join(parts)')
_B_COMMA = _b(_B_BODY, '",".join(parts)')
_B_SPACE = _b(_B_BODY, '" ".join(parts)')
_B_LIST = _b(_B_BODY, "parts")

# exercise 2: split_negative
_N_HEAD = ("def split_negative(prompt):\n"
           "    keep, leave_out = [], []\n"
           '    for part in prompt.split(","):\n'
           "        part = part.strip()\n")
_N_END = '    return ", ".join(keep), ", ".join(leave_out)\n'


def _n(body: str) -> str:
    return _N_HEAD + body + _N_END


_N_START = _n("        ...\n")


def _nb(test: str, out: str = "part[3:]") -> str:
    return _n(f"        if {test}:\n            leave_out.append({out})\n        else:\n            keep.append(part)\n")


_N = _nb('part.startswith("no ")')
_N_NO_SPACE = _nb('part.startswith("no")', "part[3:]")
_N_KEPT_NO = _nb('part.startswith("no ")', "part")
_N_ANYWHERE = _nb('"no " in part', 'part.replace("no ", "")')
_N_SLICE = _nb('part.startswith("no ")', "part[2:]")

# exercise 3: fit
_F_HEAD = ("from everything_ai.clip_tokenizer import tokenizer\n\n"
           "count = tokenizer().count\n\n\n"
           "def fit(parts):\n"
           "    prompt = parts[0]\n"
           "    for part in parts[1:]:\n")


def _f(longer: str, test: str, stop: str = "break") -> str:
    return (_F_HEAD + f"        longer = {longer}\n" + f"        if {test}:\n" + f"            {stop}\n"
            + "        prompt = longer\n" + "    return prompt\n")


_F_START = _f("...", "...")
_F = _f('prompt + ", " + part', "count(longer) > 75")
_F_AT = _f('prompt + ", " + part', "count(longer) >= 75")
_F_77 = _f('prompt + ", " + part', "count(longer) > 77")
_F_SKIP = _f('prompt + ", " + part', "count(longer) > 75", "continue")
_F_CHARS = _f('prompt + ", " + part', "len(longer) > 75")
_F_WORDS = _f('prompt + ", " + part', "len(longer.split()) > 75")
_F_PART = _f('prompt + ", " + part', "count(part) > 75")
_F_GLUED = _f("prompt + part", "count(longer) > 75")


EXERCISES = {
    "build": FunctionBox(
        name="build",
        function="build_prompt",
        start=_B_START,
        solution=_B,
        visible=[(SUBJECT, ["watercolor", "at sunset"])],
        hidden=[(SUBJECT, []), (SUBJECT, ["watercolor"]), (" a harbor at dawn ", [" oil painting "]),
                ("a red kettle on a stove", ["", "pencil drawing", "  "]),
                (SUBJECT, ["watercolor", "at sunset", "aerial view"])],
        show=_show_text,
        first=[_DOTS],
        picture=build_picture,
        mistakes=[
            Mistake("no-strip", wrong=_B_NO_STRIP,
                    en="`{call}` gives {got}, and it should give {want}: the spaces around a modifier stay in the "
                       "prompt. What takes them off?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de spaties rond een modifier blijven in de "
                       "prompt staan. Wat haalt de spaties weg?"),
            Mistake("empty-left", wrong=_B_EMPTY,
                    en="`{call}` gives {got}, and it should give {want}: an empty modifier, or one of only spaces, "
                       "leaves an empty part between two commas. How do you skip it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een lege modifier, of een met alleen spaties, "
                       "laat een leeg deel tussen twee komma's achter. Hoe sla je zo'n modifier over?"),
            Mistake("comma-only", wrong=_B_COMMA,
                    en="`{call}` gives {got}, and it should give {want}. The tokenizer reads a comma with or without a "
                       "space after it the same way, but the course's recorded prompts have a comma and a space between "
                       "the parts. Can you join with `\", \"`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. De tokenizer leest een komma met of zonder "
                       "spatie erachter op dezelfde manier, en toch hebben de opgenomen prompts van de course een komma en "
                       "een spatie tussen de delen. Kun je de delen samenvoegen met `\", \"`?"),
            Mistake("space-only", wrong=_B_SPACE,
                    en="`{call}` gives {got}, and it should give {want}: without commas the parts run into one long "
                       "phrase. What goes between two parts?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zonder komma's lopen de delen in elkaar over, "
                       "tot één lange zin. Wat komt er tussen twee delen?"),
            Mistake("a-list", wrong=_B_LIST,
                    en="`{call}` gives {got}, a list, and it should give {want}, one text: the prompt. How do you join "
                       "the parts into one text?",
                    nl="`{call}` geeft {got}, een lijst, en het moet {want} zijn, één tekst: de prompt. Hoe voeg je de "
                       "delen samen tot één tekst?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: add every modifier that is not empty to `parts`, without the spaces around it, and give back the parts joined with a comma and a space.",
                      "nl": "Vervang de twee `...`: voeg elke modifier die niet leeg is toe aan `parts`, zonder de spaties eromheen, en geef de delen terug, samengevoegd met een komma en een spatie."},
            "arguments": {"en": "The check calls `{call}`, with a subject and a list of modifiers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(subject, modifiers)`?",
                          "nl": "De check roept `{call}` aan, met een onderwerp en een lijst modifiers, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(subject, modifiers)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function put the subject first, then every modifier that is not empty without its spaces, joined with `\", \"`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Zet je functie het onderwerp vooraan, dan elke modifier die niet leeg is, zonder spaties eromheen, samengevoegd met `\", \"`?"},
            "almost": {"en": "Right for the lighthouse at sunset. But `{call}` gives {got}, and it should give {want}. Does your function use the `subject` and the `modifiers` it gets, even when a modifier is empty?",
                       "nl": "Goed voor de vuurtoren bij zonsondergang. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie het meegegeven `subject` en de `modifiers`, ook als een modifier leeg is?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it end with `return` and the joined parts?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie met `return` en de samengevoegde delen?"},
            "correct": {"en": "Right in all {n} cases. The subject comes first, so it is the first thing the model reads. In the picture: the recorded picture of each prompt your function builds.",
                        "nl": "Goed in alle {n} gevallen. Het onderwerp staat vooraan, en het model leest het als eerste. In de afbeelding: het opgenomen beeld bij elke prompt die je functie bouwt."},
        },
    ),
    "negative": FunctionBox(
        name="negative",
        function="split_negative",
        start=_N_START,
        solution=_N,
        visible=[(HARBOR_NO,)],
        hidden=[("a kitchen table, no cups, no plates, still life",), ("a lighthouse on a rocky coast, north sea, no boats",),
                ("a snowy forest at night",), ("a casino at night, neon lights, no cars",),
                ("a harbor at dawn,no boats,  oil painting",)],
        compare=_same_two,
        show=_show_two,
        first=[_DOTS],
        picture=negative_picture,
        mistakes=[
            Mistake("no-space", wrong=_N_NO_SPACE,
                    en="`{call}` gives {got}, and it should give {want}: *north sea* starts with `no` too, and it "
                       "went to the negative prompt. What comes after *no* in *no boats*, and not in *north*?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: ook *north sea* begint met `no`, en kwam in "
                       "de negative prompt. Wat komt er na *no* in *no boats*, en niet in *north*?"),
            Mistake("kept-no", wrong=_N_KEPT_NO,
                    en="`{call}` gives {got}, and it should give {want}: the negative prompt already says what to "
                       "leave out, and *no* does not belong there: there it is one more word the model steers away "
                       "from. How do you take the first three characters off a part?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de negative prompt zegt al wat weg moet, en *no* "
                       "hoort daar niet bij: daar is het slechts een extra woord waar het model van wegstuurt. Hoe "
                       "haal je de eerste drie tekens van een deel af?"),
            Mistake("anywhere", wrong=_N_ANYWHERE,
                    en="`{call}` gives {got}, and it should give {want}: *casino at night* holds `no ` too, in the "
                       "middle. Which parts should go: those that contain `no `, or those that start with it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: ook in *casino at night* staat `no `, in het "
                       "midden. Welke delen moeten weg: de delen waar `no ` in staat, of de delen die ermee beginnen?"),
            Mistake("slice-two", wrong=_N_SLICE,
                    en="`{call}` gives {got}, and it should give {want}: the negative prompt starts with a space. "
                       "*no* and the space after it are three characters: from which place does the word start?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de negative prompt begint met een spatie. *no* "
                       "en de spatie erna zijn drie tekens: vanaf welke plaats begint het woord?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: a part that starts with `no ` goes into `leave_out` without the `no `, and every other part into `keep`.",
                      "nl": "Vervang de `...`: een deel dat met `no ` begint gaat zonder de `no ` naar `leave_out`, en elk ander deel naar `keep`."},
            "arguments": {"en": "The check calls `{call}`, with one prompt, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(prompt)`?",
                          "nl": "De check roept `{call}` aan, met één prompt, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(prompt)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does a part that starts with `no ` go into `leave_out`, without those three characters, and does every other part stay in `keep`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat een deel dat met `no ` begint zonder de `no ` naar `leave_out`, en blijft elk ander deel in `keep`?"},
            "almost": {"en": "Right for the harbor. But `{call}` gives {got}, and it should give {want}. Does your function work on the `prompt` it gets, also with two parts that start with `no `?",
                       "nl": "Goed voor de haven. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie met de meegegeven `prompt`, ook met twee delen die met `no ` beginnen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met de regel met `return`?"},
            "correct": {"en": "Right in all {n} cases. *north sea* and *casino at night* stay in the prompt, and *cups, plates* both go to the negative prompt. In the picture: the harbor, as written and as your function splits it.",
                        "nl": "Goed in alle {n} gevallen. *north sea* en *casino at night* blijven in de prompt, en *cups, plates* gaan allebei naar de negative prompt. In de afbeelding: de haven, zoals geschreven en na het splitsen door je functie."},
        },
    ),
    "fit": FunctionBox(
        name="fit",
        function="fit",
        start=_F_START,
        solution=_F,
        visible=[(LONG_PARTS,)],
        hidden=[([SUBJECT, "watercolor", "at sunset"],), ([SUBJECT],), (SUBJECT_LAST,), (WITHOUT_SERENE,), (BIG_PART,)],
        show=_show_text,
        first=[_DOTS],
        picture=fit_picture,
        mistakes=[
            Mistake("at-limit", wrong=_F_AT,
                    en="`{call}` gives {got}, and it should give {want}: your function stops at 75 tokens, while a "
                       "prompt of exactly 75 still fits. Which comparison lets 75 through?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie stopt bij 75 tokens, terwijl een "
                       "prompt van precies 75 nog past. Welke vergelijking laat 75 door?"),
            Mistake("seventy-seven", wrong=_F_77,
                    en="`{call}` gives {got}, and it should give {want}. 77 counts the start and the end token too, "
                       "and `count` gives the tokens of the prompt alone. How many of those does the model read?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. In 77 tellen het start- en het eindtoken mee, "
                       "en `count` geeft alleen de tokens van de prompt. Hoeveel daarvan leest het model?"),
            Mistake("skip", wrong=_F_SKIP,
                    en="`{call}` gives {got}, and it should give {want}: after a part that does not fit, your function "
                       "goes on and adds a shorter one. The parts come in the order of what matters most, so stop at "
                       "the first part that does not fit. Which word ends a loop?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: na een deel dat niet past gaat je functie "
                       "door en voegt een korter deel toe. De delen staan op volgorde van belang: stop bij het eerste "
                       "deel dat niet past. Welk woord stopt een loop?"),
            Mistake("characters", wrong=_F_CHARS,
                    en="`{call}` gives {got}, and it should give {want}: `len` counts characters, not tokens, and a "
                       "token is often a whole word. What gives the tokens of `longer`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len` telt tekens, geen tokens, en een token "
                       "is vaak een heel woord. Wat geeft de tokens van `longer`?"),
            Mistake("all-parts", wrong=_F_PART,
                    en="`{call}` gives {got}, and it should give {want}: your function adds every part, so its test "
                       "never says stop. A count of words or of one part stays under 75 here. Does the test count the "
                       "tokens of the whole `longer`, with `count`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie voegt elk deel toe, en de test zegt "
                       "nooit stop. Het aantal woorden of de tokens van één deel blijven hier onder 75. Telt de test de "
                       "tokens van de hele `longer`, met `count`?"),
            Mistake("glued", wrong=_F_GLUED,
                    en="`{call}` gives {got}, and it should give {want}: the parts are glued together without a comma "
                       "and a space. What goes between `prompt` and `part`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de delen zijn aan elkaar geplakt, zonder komma "
                       "en spatie. Wat komt er tussen `prompt` en `part`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: `longer` is the prompt with a comma, a space and the next part behind it, and the test says that `longer` has more than 75 tokens.",
                      "nl": "Vervang de twee `...`: `longer` is de prompt met een komma, een spatie en het volgende deel erachter, en de test zegt dat `longer` meer dan 75 tokens heeft."},
            "arguments": {"en": "The check calls `{call}`, with one list of parts, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(parts)`?",
                          "nl": "De check roept `{call}` aan, met één lijst delen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(parts)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `longer` the prompt with `\", \"` and the part behind it, and does the loop stop at the first `longer` with more than 75 tokens?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `longer` de prompt met `\", \"` en het deel erachter, en stopt de loop bij de eerste `longer` met meer dan 75 tokens?"},
            "almost": {"en": "Right for `C.LONG_PARTS`. But `{call}` gives {got}, and it should give {want}. Does your function use the `parts` it gets, and stop at the first part that does not fit?",
                       "nl": "Goed voor `C.LONG_PARTS`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `parts`, en stopt de functie bij het eerste deel dat niet past?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return prompt`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return prompt`?"},
            "correct": {"en": "Right in all {n} cases. `C.LONG_PARTS` keeps 75 tokens, up to and including *serene*, and `C.SUBJECT_LAST` loses its subject: it starts at token 79. In the picture: the whole prompt and yours.",
                        "nl": "Goed in alle {n} gevallen. `C.LONG_PARTS` houdt 75 tokens, tot en met *serene*, en bij `C.SUBJECT_LAST` valt het onderwerp weg, dat pas bij token 79 begint. In de afbeelding: de hele prompt en de jouwe."},
        },
    ),
}

# The lesson is done when these are correct. "seed" is the choice question at the end.
REQUIRED = ["build", "negative", "fit", "seed"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("build", _B_START, "empty", None),
    ("build", "", "empty", None),
    ("build", _B, "correct", None),
    ("build", _b("        part = modifier.strip()\n        if part != \"\":\n            parts.append(part)\n", '", ".join(parts)'), "correct", None),
    ("build", _b("        if modifier.strip():\n            parts += [modifier.strip()]\n", '", ".join(parts)'), "correct", None),
    ("build", _B_NO_STRIP, "wrong", "no-strip"),
    ("build", _B_EMPTY, "wrong", "empty-left"),
    ("build", _B_COMMA, "wrong", "comma-only"),
    ("build", _B_SPACE, "wrong", "space-only"),
    ("build", _B_LIST, "wrong", "a-list"),
    ("build", _b("        if modifier:\n            parts.append(modifier.strip())\n", '", ".join(parts)'), "almost", None),
    ("build", _b(_B_BODY, '", ".join(part)'), "error", None),
    ("build", _B.replace("def build_prompt(subject, modifiers):", "def build_prompt(subject):"), "error", "arguments"),
    ("build", _B.replace('    return ", ".join(parts)\n', ""), "wrong", "no-return"),
    ("build", _B.replace('    return ", ".join(parts)\n', '    print(", ".join(parts))\n'), "wrong", "prints"),
    ("build", _b(_B_BODY, "..."), "wrong", "dots-left"),
    ("build", "x = 1\n", "wrong", "no-function"),
    ("negative", _N_START, "empty", None),
    ("negative", "", "empty", None),
    ("negative", _N, "correct", None),
    ("negative", _nb('part.startswith("no ")', 'part.removeprefix("no ")'), "correct", None),
    ("negative", _nb('part[:3] == "no "'), "correct", None),
    ("negative", _N_NO_SPACE, "wrong", "no-space"),
    ("negative", _N_KEPT_NO, "wrong", "kept-no"),
    ("negative", _N_ANYWHERE, "wrong", "anywhere"),
    ("negative", _N_SLICE, "wrong", "slice-two"),
    ("negative", _n("        if part.startswith(\"no \"):\n            keep.append(part[3:])\n        else:\n            leave_out.append(part)\n"), "wrong", None),
    ("negative", _nb('part.startswith("no ")', "word[3:]"), "error", None),
    ("negative", _N.replace("def split_negative(prompt):", "def split_negative():"), "error", "arguments"),
    ("negative", _N.replace(_N_END, ""), "wrong", "no-return"),
    ("negative", _N.replace(_N_END, '    print(keep, leave_out)\n'), "wrong", "prints"),
    ("negative", "x = 1\n", "wrong", "no-function"),
    ("fit", _F_START, "empty", None),
    ("fit", "", "empty", None),
    ("fit", _F, "correct", None),
    ("fit", _f('", ".join([prompt, part])', "count(longer) > 75"), "correct", None),
    ("fit", _f('f"{prompt}, {part}"', "not count(longer) <= 75"), "correct", None),
    ("fit", _F_AT, "wrong", "at-limit"),
    ("fit", _F_77, "wrong", "seventy-seven"),
    ("fit", _F_SKIP, "wrong", "skip"),
    ("fit", _F_CHARS, "wrong", "characters"),
    ("fit", _F_WORDS, "wrong", "all-parts"),
    ("fit", _F_PART, "wrong", "all-parts"),
    ("fit", _F_GLUED, "wrong", "glued"),
    ("fit", _f('prompt + " " + part', "count(longer) > 75"), "wrong", None),
    ("fit", _f('prompt + ", " + part', "count(longer) > 70"), "wrong", None),
    ("fit", _f('prompt + ", " + part', "count(longr) > 75"), "error", None),
    ("fit", _F.replace("def fit(parts):", "def fit():"), "error", "arguments"),
    ("fit", _F.replace("    return prompt\n", ""), "wrong", "no-return"),
    ("fit", _F.replace("    return prompt\n", "    print(prompt)\n"), "wrong", "prints"),
    ("fit", "x = 1\n", "wrong", "no-function"),
]
