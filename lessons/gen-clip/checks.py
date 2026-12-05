# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-clip: pictures and words in one space with CLIP. The course's run of OpenCLIP's ViT-B/32
(data/course-clip.json and data/course-clip.npz, made by data/tools/record_course_clip.py) on the 1,000 test pictures
of Fashion-MNIST: the vector of every picture, inverted to dark clothes on white, and of every text of the lesson, and
how many pictures it sorts right with three kinds of text and with the pictures as they are or inverted. Cosine
similarities of pictures and texts in a matrix (similarities), the probabilities of the classes with softmax
(zero_shot), and the best pictures for a text (search). And the pictures: the two encoders, a batch of six pictures
with their captions, a slider through the kinds of text, what the scale does to the probabilities, and what the
learner's functions give on the course's pictures."""
import html

from everything_ai import check, imagegen, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gen-clip"
LANGS = ("en", "nl")

DATA = "data/course-clip.json"     # see data/README.md
VECTORS = "data/course-clip.npz"
FASHION = "data/fashion-mnist-small.npz"
FILE = ("laion/CLIP-ViT-B-32-laion2B-s34B-b79K", "open_clip_model.safetensors")   # everything_ai.clip.FILE
DOWNLOADS = {"CLIP": [FILE]}   # for the line under the header

CLASSES = {
    "en": ("T-shirt", "trouser", "pullover", "dress", "coat", "sandal", "shirt", "sneaker", "bag", "ankle boot"),
    "nl": ("T-shirt", "broek", "trui", "jurk", "jas", "sandaal", "overhemd", "sneaker", "tas", "enkellaars"),
}
PHRASES = ("T-shirt", "pair of trousers", "pullover", "dress", "coat", "sandal", "shirt", "sneaker", "bag", "ankle boot")
TEMPLATES = (("bare", "{name}"), ("photo", "a photo of {a_name}"), ("gray", "a low resolution gray photo of {a_name}"))
FORMS = ("plain", "inverted")   # the pictures as Fashion-MNIST has them, light on dark, and inverted, dark on white
BATCH = ((384, "a shoe with a high heel"), (86, "a dress without sleeves"), (719, "a shirt with stripes"),
         (774, "a winter coat with a hood"), (245, "a small wallet"), (61, "a sneaker for running"))
QUERIES = ("a shoe with a high heel", "a dress without sleeves", "a shirt with stripes", "a shoe for running",
           "a winter coat with a hood", "a T-shirt with a print on it", "a small wallet", "a hat")
EXAMPLE = 245          # the picture of the worked example: a small bag
SCALE = 100            # what CLIP multiplies a cosine similarity by before softmax
STOPS = [(form, name) for form in FORMS for name, _ in TEMPLATES]   # the stops of the slider, 1 to 6
WIDTH = 330


def template(form: str, name: str) -> str:
    """A text of a template for a class: "a photo of {a_name}" with "bag" gives "a photo of a bag", and with "ankle
    boot" "a photo of an ankle boot"."""
    return form.format(name=name, a_name=("an " if name[0] in "aeiou" else "a ") + name)


def texts() -> list:
    """Every text of the course's run, in the order of its vectors: the ten classes in each template, then the
    captions of the batch, then the searches that are not among those."""
    out = [template(t, p) for _, t in TEMPLATES for p in PHRASES]
    for _, caption in BATCH:
        if caption not in out:
            out.append(caption)
    for q in QUERIES:
        if q not in out:
            out.append(q)
    return out


def class_texts(name: str = "photo") -> list:
    """The ten texts of a template, in the order of the classes."""
    form = dict(TEMPLATES)[name]
    return [template(form, p) for p in PHRASES]


def _torch():
    import torch
    return torch


def _np():
    import numpy as np
    return np


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


def percent(x: float, lang: str, digits: int = 1) -> str:
    """A share from 0 to 1 as the lesson writes it: 85.3% (in Dutch 85,3%)."""
    return number(100 * x, lang, digits) + "%"


# ======== the recorded run =============================================================================================

def recorded() -> dict:
    """The course's run (data/course-clip.json): the texts, the results for every template and form, the seconds, the
    parameters and the scale."""
    import json
    return check.kept((LESSON, "recorded"), lambda: json.loads((paths.ROOT / DATA).read_text(encoding="utf-8")))


def vectors() -> dict:
    """The vectors of the course's run as float32 tensors: `pictures` (1,000 by 512) and `texts`, every row of length
    1 (rounded to float16 in the file), with `picture_lengths` and `text_lengths`, the lengths before scaling."""
    def make():
        np, torch = _np(), _torch()
        with np.load(paths.ROOT / VECTORS) as f:
            return {k: torch.tensor(f[k].astype(np.float32)) for k in f.files}
    return check.kept((LESSON, "vectors"), make)


def fashion() -> tuple:
    """The 1,000 test pictures of Fashion-MNIST (1,000 by 28 by 28, 0 to 255, light clothes on dark) and their labels."""
    def make():
        np = _np()
        with np.load(paths.ROOT / FASHION) as f:
            return f["test_images"].reshape(-1, 28, 28).astype(np.uint8), f["test_labels"].astype(int)
    return check.kept((LESSON, "fashion"), make)


def labels() -> list:
    return [int(y) for y in fashion()[1]]


def text_row(text_: str) -> int:
    return recorded()["texts"].index(text_)


def text_unit(text_: str):
    """The vector of a text of the course's run, of length 1: 512 numbers."""
    return vectors()["texts"][text_row(text_)].clone()


def text_vector(text_: str):
    """The vector the text encoder made of a text of the course's run, before it was scaled to length 1."""
    v = vectors()
    k = text_row(text_)
    return v["texts"][k] * v["text_lengths"][k]


def picture_vector(i: int):
    """The vector the image encoder made of picture i of the test pictures (inverted), before it was scaled to
    length 1."""
    v = vectors()
    return v["pictures"][int(i)] * v["picture_lengths"][int(i)]


def unit_pictures():
    """The vectors of the 1,000 pictures, each of length 1: a tensor of 1,000 by 512."""
    return vectors()["pictures"].clone()


def class_units(name: str = "photo"):
    """The vectors of the ten texts of a template, each of length 1: 10 by 512."""
    return _torch().stack([text_unit(t) for t in class_texts(name)])


def fashion_sims(name: str = "photo"):
    """The cosine similarities of the 1,000 pictures with the ten texts of a template: 1,000 by 10."""
    return check.kept((LESSON, "sims", name), lambda: unit_pictures() @ class_units(name).T).clone()


def result(form: str, name: str) -> dict:
    """How many of the 1,000 pictures the course's run sorted right ("right") and its confusion matrix ("confusion":
    a row per true class, a column per class CLIP chose), for a form of the pictures and a template."""
    return recorded()["results"][name][form]


def share(form: str, name: str) -> float:
    return result(form, name)["right"] / recorded()["pictures"]


def per_picture(name: str = "photo") -> float:
    """The milliseconds of the image encoder per picture, or of the text encoder per text ("text")."""
    r = recorded()
    return 1000 * (r["text_seconds"] if name == "text" else r["picture_seconds"])


def millions(part: str, lang: str) -> str:
    """The parameters of "image", "text" or "all" in millions."""
    return number(recorded()["parameters"][part] / 1e6, lang)


def best(text_: str, k: int) -> list:
    """The numbers of the k pictures most similar to a text of the course's run, the best first."""
    torch = _torch()
    return torch.topk(unit_pictures() @ text_unit(text_), k).indices.tolist()


# ======== HTML helpers ================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = ("font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;"
            "max-width:var(--ea-measure)")
_SMALL = "font-family:var(--ea-font-ui);font-size:12px;color:var(--ea-ink-2);line-height:1.35"
_TINY = "font-family:var(--ea-font-ui);font-size:11px;color:var(--ea-ink-2);line-height:1.3"
_CODE = "font-family:var(--ea-font-code);font-size:11px;color:var(--ea-ink-2)"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code and *words* in italics."""
    import re
    return "".join(f"<code>{part}</code>" if k % 2 else re.sub(r"\*([^*]+)\*", r"<em>\1</em>", part)
                   for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def thumb_source(i: int, inverted: bool = True) -> str:
    """Picture i of the test pictures as a data address for <img>: inverted (dark on white), as CLIP saw it in the
    course's run, or as Fashion-MNIST has it."""
    def make():
        np = _np()
        gray = fashion()[0][int(i)]
        gray = 255 - gray if inverted else gray
        return imagegen.png(np.stack([gray, gray, gray], axis=-1))
    return check.kept((LESSON, "thumb", int(i), bool(inverted)), make)


def _thumb(i: int, size: int, alt: str, inverted: bool = True) -> str:
    return (f'<img src="{thumb_source(i, inverted)}" alt="{html.escape(alt)}" width="{size}" height="{size}" '
            f'style="display:block;width:{size}px;height:{size}px;border-radius:2px;image-rendering:pixelated;'
            f'border:1px solid var(--ea-line)">')


def _mix(role: str, amount: float) -> str:
    """A color of a role, from transparent (0) to full (1)."""
    p = round(100 * max(0.0, min(1.0, amount)))
    return f"color-mix(in srgb, var(--ea-{role}) {p}%, transparent)"


def _sim(x: float, lang: str) -> str:
    return number(x, lang, 2)


# ======== the two encoders =============================================================================================

ENCODERS_TEXT = {
    "en": {
        "title": "Two encoders, one space",
        "picture": "picture {i} of Fashion-MNIST",
        "image": "image encoder", "image_lines": ["a Vision Transformer, ViT-B/32", "{m} million parameters"],
        "text": "text encoder", "text_lines": ["a transformer for text", "{m} million parameters"],
        "out": "512 numbers, length 1",
        "dot": "dot product of the two: cosine similarity {s}",
        "note": "Both encoders end in 512 numbers, scaled to length 1. Their dot product is then their cosine "
                "similarity: high for a picture and a text that belong together, low for the others.",
        "alt": "A picture of a small bag goes into the image encoder, the text a photo of a bag into the text encoder; "
               "each gives 512 numbers of length 1, and their dot product is {s}.",
    },
    "nl": {
        "title": "Twee encoders, één ruimte",
        "picture": "beeld {i} van Fashion-MNIST",
        "image": "image encoder", "image_lines": ["een Vision Transformer, ViT-B/32", "{m} miljoen parameters"],
        "text": "text encoder", "text_lines": ["een transformer voor tekst", "{m} miljoen parameters"],
        "out": "512 getallen, lengte 1",
        "dot": "inproduct van de twee: cosine similarity {s}",
        "note": "Beide encoders eindigen in 512 getallen, geschaald naar lengte 1. Het inproduct is dan de cosine "
                "similarity: hoog voor een beeld en een tekst met dezelfde inhoud, lager voor de andere.",
        "alt": "Een beeld van een kleine tas gaat de image encoder in, een tekst over een tas de text encoder; elk "
               "geeft 512 getallen met lengte 1, en het inproduct is {s}.",
    },
}


def _box(name: str, lines: list) -> str:
    rest = "".join(f'<div style="{_TINY}">{html.escape(x)}</div>' for x in lines)
    return (f'<div style="border:1.5px solid var(--ea-ink);border-radius:6px;padding:4px 8px;background:var(--ea-page);'
            f'flex:1"><div style="font-family:var(--ea-font-ui);font-size:13px;font-weight:600;'
            f'color:var(--ea-ink)">{html.escape(name)}</div>{rest}</div>')


def _arrow() -> str:
    return f'<div style="{_SMALL};flex:none">→</div>'


def _numbers_chip(text_: str) -> str:
    return (f'<div style="{_TINY};flex:none;width:62px;border:1px dashed var(--ea-pred);border-radius:4px;'
            f'padding:2px 4px;text-align:center">{html.escape(text_)}</div>')


def encoders_html(lang: str) -> str:
    """A picture and a text, each through its encoder to 512 numbers, and the cosine similarity of the two."""
    lang = _lang(lang)
    w = ENCODERS_TEXT[lang]
    caption = template(dict(TEMPLATES)["photo"], "bag")
    s = float(text_unit(caption) @ unit_pictures()[EXAMPLE])
    row = 'display:flex;align-items:center;gap:6px;margin:4px 0'
    image = (f'<div style="{row}">{_thumb(EXAMPLE, 40, w["picture"].format(i=EXAMPLE))}{_arrow()}'
             + _box(w["image"], [x.format(m=millions("image", lang)) for x in w["image_lines"]])
             + _arrow() + _numbers_chip(w["out"]) + '</div>')
    words = (f'<div style="{row}"><div style="{_CODE};flex:none;width:40px">{html.escape(caption)}</div>{_arrow()}'
             + _box(w["text"], [x.format(m=millions("text", lang)) for x in w["text_lines"]])
             + _arrow() + _numbers_chip(w["out"]) + '</div>')
    dot = (f'<div style="font-family:var(--ea-font-ui);font-size:13px;color:var(--ea-pred-text);margin:4px 0 0;'
           f'text-align:right">{html.escape(w["dot"].format(s=_sim(s, lang)))}</div>')
    alt = w["alt"].format(s=_sim(s, lang))
    body = f'<div role="img" aria-label="{html.escape(alt)}" style="max-width:{WIDTH}px">{image}{words}{dot}</div>'
    return yours.figure(w["title"], body + _note(w["note"]), alt=alt)


# ======== a batch of six pictures and their captions ===================================================================

BATCH_TEXT = {
    "en": {
        "title": "A batch of six pictures with their captions",
        "row": "picture {i}",
        "note": "The cosine similarity of each picture with each caption, from the course's run. Each picture's own "
                "caption, on the diagonal, is the highest in its row and in its column. Training makes these "
                "numbers high and the others low, for batches of 32,768 pairs.",
        "alt": "A table of six rows, one per picture, and six columns, one per caption. The numbers on the diagonal, "
               "from {lo} to {hi}, are the highest of their row and column; the others lie between {olo} and {ohi}.",
    },
    "nl": {
        "title": "Een batch van zes beelden met de bijschriften",
        "row": "beeld {i}",
        "note": "De cosine similarity van elk beeld met elk bijschrift, uit de run van de course. Het eigen bijschrift "
                "van een beeld (op de diagonaal) is het hoogst in de rij en in de kolom. De training maakt deze getallen "
                "hoger en de andere lager, voor batches van 32.768 paren.",
        "alt": "Een tabel met zes rijen (één per beeld) en zes kolommen (één per bijschrift). De getallen op de "
               "diagonaal (van {lo} tot {hi}) zijn het hoogst in de rij en de kolom; de andere liggen tussen {olo} en {ohi}.",
    },
}


def batch_pictures(unit: bool = False):
    """The vectors of the six pictures of the batch, 6 by 512: as the image encoder made them, or of length 1."""
    torch = _torch()
    if unit:
        return torch.stack([unit_pictures()[i] for i, _ in BATCH])
    return torch.stack([picture_vector(i) for i, _ in BATCH])


def batch_captions(unit: bool = False):
    torch = _torch()
    return torch.stack([text_unit(c) if unit else text_vector(c) for _, c in BATCH])


def batch_sims():
    """The cosine similarities of the six pictures of the batch with the six captions: 6 by 6."""
    return batch_pictures(True) @ batch_captions(True).T


def _matrix_html(m, lang: str, row_label, bad=None) -> str:
    """A 6 by 6 table of similarities: a picture at the start of each row, the caption's number above each column,
    each cell as dark as its number is high; `bad` marks the cells of a row whose own caption is not the highest."""
    n = len(BATCH)
    head = (f'<div style="display:grid;grid-template-columns:34px repeat({n}, 40px);gap:2px;align-items:center">'
            f'<div></div>' + "".join(f'<div style="{_TINY};text-align:center">{k + 1}</div>' for k in range(n)))
    cells = []
    for r in range(n):
        cells.append(f'<div>{_thumb(BATCH[r][0], 30, row_label(r))}</div>')
        for c in range(n):
            x = float(m[r][c])
            ring = "outline:1.5px solid var(--ea-ink);outline-offset:-1.5px;" if r == c else ""
            if bad is not None and r == c and bad[r]:
                ring = "outline:2px solid var(--ea-loss);outline-offset:-2px;"
            cells.append(f'<div style="height:30px;display:flex;align-items:center;justify-content:center;'
                         f'background:{_mix("pred", (x - 0.0) / 0.32)};border-radius:2px;{ring}'
                         f'font-family:var(--ea-font-ui);font-size:11px;color:var(--ea-ink)">{_sim(x, lang)}</div>')
    captions = "".join(f'<div style="{_TINY}">{k + 1}. <span style="font-family:var(--ea-font-code)">'
                       f'{html.escape(c)}</span></div>' for k, (_, c) in enumerate(BATCH))
    return head + "".join(cells) + f'</div><div style="margin-top:6px">{captions}</div>'


def batch_html(lang: str) -> str:
    lang = _lang(lang)
    w = BATCH_TEXT[lang]
    m = batch_sims()
    n = len(BATCH)
    diag = [float(m[k][k]) for k in range(n)]
    other = [float(m[r][c]) for r in range(n) for c in range(n) if r != c]
    alt = w["alt"].format(lo=_sim(min(diag), lang), hi=_sim(max(diag), lang), olo=_sim(min(other), lang),
                          ohi=_sim(max(other), lang))
    body = (f'<div role="img" aria-label="{html.escape(alt)}" style="max-width:{WIDTH}px">'
            + _matrix_html(m, lang, lambda r: w["row"].format(i=BATCH[r][0])) + '</div>')
    return yours.figure(w["title"], body + _note(w["note"]), alt=alt)


# ======== the slider through the kinds of text =========================================================================

EXPLORE_TEXT = {
    "en": {
        "texts": {"bare": "the name alone: *bag*", "photo": "*a photo of a bag*",
                  "gray": "*a low resolution gray photo of a bag*"},
        "forms": {"plain": "as they are, light on dark", "inverted": "inverted, dark on white"},
        "head": "Texts: {t}. Pictures: {f}.",
        "right": "{p} right",
        "rows": "true class", "cols": "CLIP's choice",
        "said": "{p} of the 1,000 pictures right. The most common mistakes: {a}, and {b}.",
        "mistake": "{n} times {x} read as {y}",
        "alt": "A table of ten rows, the true classes, and ten columns, the classes CLIP chose, with how often each "
               "happened. {said}",
    },
    "nl": {
        "texts": {"bare": "alleen de naam: *bag*", "photo": "*a photo of a bag*",
                  "gray": "*a low resolution gray photo of a bag*"},
        "forms": {"plain": "onveranderd, licht op donker", "inverted": "omgekeerd, donker op wit"},
        "head": "Teksten: {t}. Beelden: {f}.",
        "right": "{p} goed",
        "rows": "echte klasse", "cols": "keuze van CLIP",
        "said": "{p} van de 1.000 beelden goed. De vaakste fouten: {a}, en {b}.",
        "mistake": "{n} keer {x} gelezen als {y}",
        "alt": "Een tabel met tien rijen (de echte klassen) en tien kolommen (de klassen gekozen door CLIP), met hoe "
               "vaak elk paar voorkwam. {said}",
    },
}


def mistakes(form: str, name: str, k: int = 2) -> list:
    """The k most common mistakes of a stop: (count, true class, chosen class), the most common first."""
    m = result(form, name)["confusion"]
    out = [(m[a][b], a, b) for a in range(10) for b in range(10) if a != b]
    return sorted(out, key=lambda t: (-t[0], t[1], t[2]))[:k]


def _confusion_html(m, lang: str) -> str:
    names = CLASSES[lang]
    top = max(m[a][b] for a in range(10) for b in range(10) if a != b) or 1
    head = (f'<div style="display:grid;grid-template-columns:76px repeat(10, 22px);gap:1px;align-items:center">'
            f'<div style="{_TINY}"></div>' + "".join(f'<div style="{_TINY};text-align:center">{c}</div>' for c in range(10)))
    cells = []
    for a in range(10):
        cells.append(f'<div style="{_TINY};white-space:nowrap;overflow:hidden">{a} {html.escape(names[a])}</div>')
        for b in range(10):
            n = m[a][b]
            color = _mix("pred", n / 110) if a == b else _mix("loss", n / top * 0.85)
            cells.append(f'<div style="height:20px;display:flex;align-items:center;justify-content:center;'
                         f'background:{color};font-family:var(--ea-font-ui);font-size:11px;color:var(--ea-ink)">'
                         f'{n if n else ""}</div>')
    return head + "".join(cells) + '</div>'


def explore_frame(stop, lang: str) -> tuple[str, str]:
    """A stop of the slider, 1 to 6: the confusion matrix of a form and a template, and the sentence under it."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    k = min(max(int(round(float(stop))), 1), len(STOPS)) - 1
    form, name = STOPS[k]
    r = result(form, name)
    names = CLASSES[lang]
    a, b = (w["mistake"].format(n=n, x=names[x], y=names[y]) for n, x, y in mistakes(form, name))
    said = w["said"].format(p=percent(share(form, name), lang), a=a, b=b)
    pics = "".join(_thumb(i, 30, names[labels()[i]], inverted=(form == "inverted")) for i in (0, 1, 2, 3, 4, 5))
    head = _note(w["head"].format(t=w["texts"][name], f=w["forms"][form]), _SMALL)
    body = (f'<div role="img" aria-label="{html.escape(w["alt"].format(said=said))}" style="max-width:{WIDTH}px">'
            f'{head}<div style="display:flex;gap:4px;margin:4px 0">{pics}</div>'
            f'<div style="{_TINY};margin:4px 0 2px">{html.escape(w["rows"])} ↓ · {html.escape(w["cols"])} →</div>'
            + _confusion_html(r["confusion"], lang)
            + f'<div style="font-family:var(--ea-font-ui);font-size:13px;color:var(--ea-pred-text);margin-top:4px">'
              f'{html.escape(w["right"].format(p=percent(share(form, name), lang)))}</div></div>')
    return body, said


# ======== what the scale does ==========================================================================================

SCALE_TEXT = {
    "en": {
        "title": "Ten classes for picture {i}, with and without the scale",
        "sim": "similarity", "times1": "softmax ×1", "times100": "softmax ×100",
        "note": "The texts are *a photo of a …*. With the similarities themselves (between {lo} and {hi}) softmax "
                "gives every class about a tenth. Times 100 the differences grow a hundredfold, and the bag gets "
                "{p}.",
        "alt": "Ten rows, one per class: the similarity, and a bar for its probability with softmax of the similarities "
               "times 1 and times 100. Times 1 every bar is about a tenth; times 100 the bag gets {p}.",
    },
    "nl": {
        "title": "Tien klassen voor beeld {i}, met en zonder de schaal",
        "sim": "similarity", "times1": "softmax ×1", "times100": "softmax ×100",
        "note": "De teksten zijn *a photo of a …*. Met de similarities zelf (tussen {lo} en {hi}) geeft softmax elke "
                "klasse ongeveer een tiende. Keer 100 worden de verschillen honderd keer zo groot, en de tas krijgt "
                "{p}.",
        "alt": "Tien rijen, één per klasse: de similarity, en een balk voor de kans met softmax van de similarities keer "
               "1 en keer 100. Keer 1 is elke balk ongeveer een tiende; keer 100 krijgt de tas {p}.",
    },
}


def example_probs(scale: float):
    """The probabilities of the ten classes for the worked example's picture, with softmax of its similarities with
    the ten texts of "a photo of …" times `scale`."""
    torch = _torch()
    return torch.softmax(scale * fashion_sims("photo")[EXAMPLE], dim=0)


def _bar(p: float, width: int, role: str) -> str:
    w = max(1, round(width * p))
    return (f'<span style="display:inline-block;width:{width}px"><span style="display:inline-block;height:10px;'
            f'width:{w}px;background:var(--ea-{role});border-radius:2px;vertical-align:middle"></span></span>')


def scale_html(lang: str) -> str:
    lang = _lang(lang)
    w = SCALE_TEXT[lang]
    sims = fashion_sims("photo")[EXAMPLE]
    one, hundred = example_probs(1), example_probs(SCALE)
    names = CLASSES[lang]
    head = (f'<div style="display:flex;gap:6px;{_TINY}"><span style="width:70px"></span><span style="width:56px">'
            f'{w["sim"]}</span><span style="width:72px">{w["times1"]}</span><span>{w["times100"]}</span></div>')
    rows = []
    for c in range(10):
        rows.append(f'<div style="display:flex;gap:6px;align-items:center;margin:1px 0;{_TINY}">'
                    f'<span style="width:70px">{c} {html.escape(names[c])}</span>'
                    f'<span style="width:56px">{_sim(float(sims[c]), lang)}</span>'
                    f'<span style="width:72px">{_bar(float(one[c]), 70, "ink-3")}</span>'
                    f'{_bar(float(hundred[c]), 70, "pred")}'
                    f'<span>{percent(float(hundred[c]), lang, 0)}</span></div>')
    p = percent(float(hundred[8]), lang)
    alt = w["alt"].format(p=p)
    body = (f'<div style="display:flex;gap:8px;align-items:flex-start">{_thumb(EXAMPLE, 40, names[8])}</div>'
            f'<div role="img" aria-label="{html.escape(alt)}" style="max-width:{WIDTH}px;margin-top:4px">'
            f'{head}{"".join(rows)}</div>')
    note = w["note"].format(lo=_sim(float(sims.min()), lang), hi=_sim(float(sims.max()), lang), p=p)
    return yours.figure(w["title"].format(i=EXAMPLE), body + _note(note), alt=alt)


# ======== the course's answers ========================================================================================

def similarities(pictures, texts):
    pictures = pictures / pictures.norm(dim=1, keepdim=True)
    texts = texts / texts.norm(dim=1, keepdim=True)
    return pictures @ texts.T


def zero_shot(sims, scale):
    import torch
    return torch.softmax(scale * sims, dim=1)


def search(text, pictures, k):
    import torch
    scores = pictures @ text
    return torch.topk(scores, k).indices


class _Value:
    """A value of the check that names itself in a call, as `C.SIMS`, and is made new for every call."""

    def __init__(self, name: str, make):
        self.name, self.make = name, make

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.make()


def _t(rows):
    return _torch().tensor(rows, dtype=_torch().float32)


def _random(shape, seed: int):
    torch = _torch()
    return torch.randn(shape, generator=torch.Generator().manual_seed(seed))


SMALL_PICTURES = _Value("C.SMALL_PICTURES", lambda: _t([[3.0, 4.0], [1.0, 0.0]]))
SMALL_TEXTS = _Value("C.SMALL_TEXTS", lambda: _t([[1.0, 0.0], [0.0, 2.0], [1.0, 1.0]]))
BATCH_PICTURES = _Value("C.BATCH_PICTURES", lambda: batch_pictures())
BATCH_CAPTIONS = _Value("C.BATCH_CAPTIONS", lambda: batch_captions())
FIVE = _Value("C.FIVE", lambda: _random((5, 7), 1) * 3)
FOUR = _Value("C.FOUR", lambda: _random((4, 7), 2) * 0.5)
SIMS = _Value("C.SIMS", lambda: _t([[0.24, 0.19, 0.18], [0.20, 0.21, 0.23]]))
FASHION_SIMS = _Value("C.FASHION_SIMS", lambda: fashion_sims("photo"))
ONE_ROW = _Value("C.ONE_ROW", lambda: _t([[0.3, 0.1, 0.25, 0.28]]))
TEXT = _Value("C.TEXT", lambda: _t([0.6, 0.8]))
POINTS = _Value("C.POINTS", lambda: _t([[1.0, 0.0], [0.0, 1.0], [0.6, 0.8], [-1.0, 0.0]]))
PICTURES = _Value("C.PICTURES", lambda: unit_pictures())
HEEL = _Value("C.HEEL", lambda: text_unit("a shoe with a high heel"))
STRIPES = _Value("C.STRIPES", lambda: text_unit("a shirt with stripes"))
HAT = _Value("C.HAT", lambda: text_unit("a hat"))


# ======== under the checks: what the learner's functions give ========================================================

PICTURE_SECONDS = 3   # what the learner's function gets for a picture
SEARCHES = ("a shoe with a high heel", "a shirt with stripes", "a hat")   # the searches of the picture under search
SHOWN = 5             # pictures per search in that picture
SAMPLE = (0, 1, 2, 3, 4, 5, 6, 7)   # the pictures of the picture under zero_shot

YOURS_TEXT = {
    "en": {
        "similarities": {"title": "Your similarities for the batch",
                         "intro": "Your `similarities(C.BATCH_PICTURES, C.BATCH_CAPTIONS)`: the six pictures and six captions of *The idea*, as the encoders made them, before scaling. A row per picture, a column per caption.",
                         "row": "picture {i}",
                         "ok": "Every number is the course's, and each picture's own caption is the highest in its row: CLIP pairs all six right.",
                         "big": "Your numbers go up to {x}: a cosine similarity lies between −1 and 1. Are both `pictures` and `texts` scaled to length 1 before the `@`?",
                         "swapped": "Your table has a row per caption and a column per picture: the course's table turned over. Which of the two goes before the `@`?",
                         "off": "At picture {i} and caption {c} your number is {x}, and the course's {y}. Is every row of both scaled to length 1, with `dim=1`?",
                         "shape": "Your function gives a tensor of the shape {shape} for 6 pictures and 6 captions: it should be 6 × 6.",
                         "none": "Here you see your table of similarities, once your `similarities` gives back a tensor without an error.",
                         "alt": "A table of six rows of pictures and six columns of captions with your similarities."},
        "zero_shot": {"title": "Your zero-shot classification of 1,000 pictures",
                      "intro": "Your `zero_shot(C.FASHION_SIMS, 100)`: the similarities of the 1,000 test pictures with the texts *a photo of a …*. Under each picture: the class with the highest probability, and that probability.",
                      "right": "right", "wrong": "true: {c}",
                      "ok": "Every row of your probabilities adds up to 1, and the class with the highest probability is right for {n} of the 1,000 pictures: {p}, the course's result.",
                      "sum": "The probabilities of picture 0 add up to {s}, and they should add up to 1. Does the softmax run over each row, with `dim=1`?",
                      "flat": "Your highest probability for picture 0 is {p}: hardly more than a tenth for each class. Are the similarities multiplied by `scale` before the softmax?",
                      "off": "Your probabilities differ from the course's: for picture 0 and class {c} yours is {x}, the course's {y}.",
                      "shape": "Your function gives {shape} for 1,000 pictures and 10 classes: it should be a tensor of 1,000 × 10.",
                      "none": "Here you see what your `zero_shot` makes of the 1,000 pictures, once it gives back a tensor without an error.",
                      "alt": "Eight pictures of Fashion-MNIST, each with the class your probabilities pick and its probability."},
        "search": {"title": "Your search in 1,000 pictures",
                   "intro": "Your `search` with three texts and `k` = 5, over the vectors of the 1,000 pictures. Under each picture its cosine similarity with the text.",
                   "ok": "Your search finds the course's pictures, the best first. The 1,000 hold no hat: CLIP gives back its best guesses, with lower similarities.",
                   "order": "Your search finds pictures, but not the five most similar ones in the course's order: compare the similarities under them. Should the best come first?",
                   "count": "Your search gives back {n} pictures for `k` = 5.",
                   "none": "Here you see the pictures your `search` finds, once it gives back the numbers of pictures without an error.",
                   "alt": "Three rows of five pictures, the pictures your search finds for each text."},
    },
    "nl": {
        "similarities": {"title": "Jouw similarities voor de batch",
                         "intro": "Je `similarities(C.BATCH_PICTURES, C.BATCH_CAPTIONS)`: de zes beelden en zes bijschriften uit *Het idee*, zoals de encoders de vectoren maakten, nog niet geschaald. Een rij per beeld, een kolom per bijschrift.",
                         "row": "beeld {i}",
                         "ok": "Elk getal is gelijk aan het getal van de course, en het eigen bijschrift van elk beeld is het hoogst in de rij: CLIP koppelt alle zes goed.",
                         "big": "Je getallen gaan tot {x}: een cosine similarity ligt tussen −1 en 1. Zijn `pictures` en `texts` allebei geschaald naar lengte 1, en pas daarna de `@`?",
                         "swapped": "Je tabel heeft een rij per bijschrift en een kolom per beeld: de tabel van de course omgedraaid. Welke van de twee hoort links van de `@`?",
                         "off": "Bij beeld {i} en bijschrift {c} is je getal {x}, en het getal van de course {y}. Is elke rij van allebei geschaald naar lengte 1, met `dim=1`?",
                         "shape": "Je functie geeft een tensor met de vorm {shape} voor 6 beelden en 6 bijschriften: het hoort 6 × 6 te zijn.",
                         "none": "Hier zie je je tabel met similarities, zodra je `similarities` zonder fout een tensor teruggeeft.",
                         "alt": "Een tabel met zes rijen beelden en zes kolommen bijschriften met jouw similarities."},
        "zero_shot": {"title": "Jouw zero-shot classification van 1.000 beelden",
                      "intro": "Je `zero_shot(C.FASHION_SIMS, 100)`: de similarities van de 1.000 testbeelden met de teksten *a photo of a …*. Onder elk beeld: de klasse met de hoogste kans, en deze kans.",
                      "right": "goed", "wrong": "echt: {c}",
                      "ok": "Elke rij van je kansen telt op tot 1, en de klasse met de hoogste kans is goed bij {n} van de 1.000 beelden: {p}, de uitkomst van de course.",
                      "sum": "De kansen van beeld 0 tellen op tot {s}, en het hoort 1 te zijn. Gaat de softmax over elke rij, met `dim=1`?",
                      "flat": "Je hoogste kans voor beeld 0 is {p}: nauwelijks meer dan een tiende per klasse. Gaan de similarities eerst keer `scale`, en daarna de softmax in?",
                      "off": "Je kansen verschillen van de kansen van de course: bij beeld 0 en klasse {c} is je kans {x}, de kans van de course {y}.",
                      "shape": "Je functie geeft {shape} voor 1.000 beelden en 10 klassen: het hoort een tensor van 1.000 × 10 te zijn.",
                      "none": "Hier zie je wat je `zero_shot` van de 1.000 beelden maakt, zodra je functie zonder fout een tensor teruggeeft.",
                      "alt": "Acht beelden van Fashion-MNIST, elk met de klasse met de hoogste kans volgens jouw functie, en deze kans."},
        "search": {"title": "Jouw zoektocht in 1.000 beelden",
                   "intro": "Je `search` met drie teksten en `k` = 5, over de vectoren van de 1.000 beelden. Onder elk beeld de cosine similarity met de tekst.",
                   "ok": "Je zoekfunctie vindt de beelden van de course, het beste eerst. Er zit geen hoed bij de 1.000: CLIP geeft de beste gokken, met lagere similarities.",
                   "order": "Je zoekfunctie vindt beelden, maar niet de vijf meest gelijkende in de volgorde van de course: vergelijk de similarities eronder. Hoort het beste beeld vooraan?",
                   "count": "Je zoekfunctie geeft {n} beelden terug bij `k` = 5.",
                   "none": "Hier zie je de beelden uit je `search`, zodra je functie zonder fout de nummers van beelden teruggeeft.",
                   "alt": "Drie rijen van vijf beelden, de beelden uit jouw zoekfunctie voor elke tekst."},
    },
}


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(fn, *args):
    import contextlib
    import copy
    import io
    import warnings
    try:
        with contextlib.redirect_stdout(io.StringIO()), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return check.with_time_limit(lambda: fn(*(copy.deepcopy(a) for a in args)), PICTURE_SECONDS)
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return None


def _figure(w: dict, body: str, said: str, bad: bool) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + body + _note(said, _LOSS_UI if bad else _UI), alt=w["title"])


def _none(w: dict) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _tensor(v):
    torch = _torch()
    if isinstance(v, torch.Tensor):
        return v.detach().float()
    try:
        return torch.tensor(v, dtype=torch.float32)
    except (TypeError, ValueError, RuntimeError):
        return None


def similarities_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["similarities"]
    fn = _fn(seen)
    got = _tensor(_call(fn, BATCH_PICTURES, BATCH_CAPTIONS)) if fn is not None else None
    if got is None or not bool(got.isfinite().all()):
        return _none(w)
    n = len(BATCH)
    if tuple(got.shape) != (n, n):
        return _figure(w, "", w["shape"].format(shape=_shape_text(got.shape, lang)), True)
    want = batch_sims()
    bad = [bool(got[r].argmax() != r) for r in range(n)]
    table = _matrix_html(got, lang, lambda r: w["row"].format(i=BATCH[r][0]), bad=bad)
    body = f'<div role="img" aria-label="{html.escape(w["alt"])}" style="max-width:{WIDTH}px">{table}</div>'
    if float(got.abs().max()) > 1.001:
        said = w["big"].format(x=number(float(got.abs().max()), lang, 1))
    elif bool((got - want).abs().max() < 2e-3):
        return _figure(w, body, w["ok"], False)
    elif bool((got - want.T).abs().max() < 2e-3):
        said = w["swapped"]
    else:
        d = (got - want).abs()
        r, c = divmod(int(d.argmax()), n)
        said = w["off"].format(i=BATCH[r][0], c=c + 1, x=_sim(float(got[r][c]), lang), y=_sim(float(want[r][c]), lang))
    return _figure(w, body, said, True)


def _shape_text(shape, lang: str = "en") -> str:
    return " × ".join(number(n, lang) for n in shape)


def zero_shot_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["zero_shot"]
    fn = _fn(seen)
    got = _tensor(_call(fn, FASHION_SIMS, SCALE)) if fn is not None else None
    if got is None or not bool(got.isfinite().all()):
        return _none(w)
    if tuple(got.shape) != (1000, 10):
        return _figure(w, "", w["shape"].format(shape=_shape_text(got.shape, lang)), True)
    names, truth = CLASSES[lang], labels()
    choice = got.argmax(dim=1).tolist()
    cells = []
    for i in SAMPLE:
        c, p = choice[i], float(got[i][choice[i]])
        line = f"{names[c]} {percent(p, lang, 0)}"
        under = w["right"] if c == truth[i] else w["wrong"].format(c=names[truth[i]])
        color = "var(--ea-ink-2)" if c == truth[i] else "var(--ea-loss-text)"
        cells.append(f'<div style="width:70px">{_thumb(i, 40, line)}<div style="{_TINY}">{html.escape(line)}</div>'
                     f'<div style="{_TINY};color:{color}">{html.escape(under)}</div></div>')
    body = (f'<div role="img" aria-label="{html.escape(w["alt"])}" style="display:flex;flex-wrap:wrap;gap:6px;'
            f'max-width:{WIDTH}px">{"".join(cells)}</div>')
    want = zero_shot(fashion_sims("photo"), SCALE)
    total = float(got[0].sum())
    right = sum(int(c == y) for c, y in zip(choice, truth))
    if abs(total - 1) > 1e-3:
        return _figure(w, body, w["sum"].format(s=number(total, lang, 2)), True)
    if float(got[0].max()) < 0.2:
        return _figure(w, body, w["flat"].format(p=percent(float(got[0].max()), lang)), True)
    if bool((got - want).abs().max() > 1e-3):
        c = int((got[0] - want[0]).abs().argmax())
        return _figure(w, body, w["off"].format(c=names[c], x=percent(float(got[0][c]), lang),
                                                y=percent(float(want[0][c]), lang)), True)
    return _figure(w, body, w["ok"].format(n=number(right, lang), p=percent(right / 1000, lang)), False)


def search_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["search"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    pictures = unit_pictures()
    rows, said = [], None
    for q in SEARCHES:
        got = _indices(_call(fn, text_unit(q), PICTURES, SHOWN))
        if got is None:
            return _none(w)
        if len(got) != SHOWN:
            said = said or w["count"].format(n=len(got))
        scores = pictures @ text_unit(q)
        cells = "".join(f'<div style="width:46px">{_thumb(i, 40, q)}<div style="{_TINY}">'
                        f'{_sim(float(scores[i]), lang)}</div></div>' for i in got[:8])
        rows.append(f'<div style="{_CODE};margin:6px 0 2px">{html.escape(q)}</div>'
                    f'<div style="display:flex;gap:6px;flex-wrap:wrap">{cells}</div>')
        if said is None and got != best(q, SHOWN):
            said = w["order"]
    body = f'<div role="img" aria-label="{html.escape(w["alt"])}" style="max-width:{WIDTH}px">{"".join(rows)}</div>'
    return _figure(w, body, said or w["ok"], said is not None)


def _indices(v) -> list | None:
    """What a search gave back as a list of whole numbers, or None."""
    torch = _torch()
    if isinstance(v, torch.Tensor):
        if v.dtype.is_floating_point or v.dim() != 1:
            return None
        v = v.tolist()
    if isinstance(v, (list, tuple)) and all(isinstance(x, int) and not isinstance(x, bool) and 0 <= x < 1000 for x in v):
        return list(v)
    return None


# ======== what the check shows and compares ===========================================================================

def same_tensor(got, want) -> bool:
    """Two tensors of the same shape and kind with the same numbers: floats up to 0.0001, whole numbers exactly."""
    torch = _torch()
    if not isinstance(got, torch.Tensor) or not isinstance(want, torch.Tensor) or tuple(got.shape) != tuple(want.shape):
        return False
    if got.dtype.is_floating_point != want.dtype.is_floating_point:
        return False
    if not got.dtype.is_floating_point:
        return bool(torch.equal(got, want))
    return bool(torch.allclose(got.detach().float(), want.detach().float(), atol=1e-4))


def _show_tensor(v):
    """A tensor of at most 12 numbers with its numbers, a larger one by its shape and first row."""
    torch = _torch()
    if isinstance(v, torch.Tensor):
        x = v.detach()
        if x.dtype.is_floating_point:
            x = x.float()
        if x.numel() <= 12:
            def fmt(n):
                return repr(round(float(n), 4)) if v.dtype.is_floating_point else str(int(n))
            if x.dim() == 2:
                inner = ", ".join("[" + ", ".join(fmt(n) for n in row) + "]" for row in x)
                return f"`tensor([{inner}])`"
            if x.dim() == 1:
                return "`tensor([" + ", ".join(fmt(n) for n in x) + "])`"
        en, nl = _shape_text(x.shape), _shape_text(x.shape, "nl")
        if x.dim() == 2 and x.dtype.is_floating_point:
            first = ", ".join(repr(round(float(n), 3)) for n in x[0][:4]) + (", …" if x.shape[1] > 4 else "")
            return {"en": f"a tensor of {en} whose first row starts with `{first}`",
                    "nl": f"een tensor van {nl} met een eerste rij vanaf `{first}`"}
        return {"en": f"a tensor of the shape {en}", "nl": f"een tensor met de vorm {nl}"}
    out = check._as_value(v)
    return out if out.startswith("`") else f"`{out}`"


def same_indices(got, want) -> bool:
    """The same numbers of pictures, in the same order; anything else only when it is the same tensor."""
    mine = _indices(got)
    if mine is None:
        return same_tensor(got, want)
    return mine == _indices(want)


def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(node, ast.Constant) and node.value is Ellipsis for node in ast.walk(tree))


def _topk_whole(got, text_) -> bool:
    return type(got).__name__ in ("topk", "return_types.topk") or (
        isinstance(got, tuple) and len(got) == 2 and hasattr(got, "indices"))


def _not_tensor(got, text_) -> bool:
    return not isinstance(got, _torch().Tensor) and got is not None


_DOTS = Mistake("dots-left", matches=_dots_left,
                en="There is still a `...` in your code. Can you replace it with your own code?",
                nl="Er staat nog een `...` in je code. Kun je de `...` vervangen door je eigen code?")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then begins with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: similarities
_SIM_HEAD = ("def similarities(pictures, texts):\n"
             "    pictures = pictures / pictures.norm(dim=1, keepdim=True)   # every row to length 1\n")


def _sim_code(texts_: str, back: str, head: str = _SIM_HEAD) -> str:
    return head + f"    texts = {texts_}\n" + f"    return {back}\n"


_SIM_START = _sim_code("...", "...")
_SIM = _sim_code("texts / texts.norm(dim=1, keepdim=True)", "pictures @ texts.T")
_SIM_RAW = _sim_code("texts", "pictures @ texts.T")
_SIM_NONE = _sim_code("texts", "pictures @ texts.T", head="def similarities(pictures, texts):\n")
_SIM_COLUMNS = _sim_code("texts / texts.norm(dim=0, keepdim=True)", "pictures @ texts.T")
_SIM_SWAPPED = _sim_code("texts / texts.norm(dim=1, keepdim=True)", "texts @ pictures.T")
_SIM_SQUARED = _sim_code("texts / (texts ** 2).sum(dim=1, keepdim=True)", "pictures @ texts.T")

# exercise 2: zero_shot
_Z_HEAD = "import torch\n\n\ndef zero_shot(sims, scale):\n"


def _z(back: str) -> str:
    return _Z_HEAD + f"    return {back}\n"


_Z_START = _z("...")
_Z = _z("torch.softmax(scale * sims, dim=1)")
_Z_COLUMNS = _z("torch.softmax(scale * sims, dim=0)")
_Z_NO_SCALE = _z("torch.softmax(sims, dim=1)")
_Z_AFTER = _z("scale * torch.softmax(sims, dim=1)")
_Z_EXP = _z("torch.exp(scale * sims)")
_Z_CLASS = _z("torch.softmax(scale * sims, dim=1).argmax(dim=1)")
_Z_DIVIDE = _z("torch.softmax(sims / scale, dim=1)")

# exercise 3: search
_Q_HEAD = "import torch\n\n\ndef search(text, pictures, k):\n"


def _q(scores: str, back: str) -> str:
    return (_Q_HEAD + f"    scores = {scores}   # the similarity of every picture with the text\n"
            + f"    return {back}   # the k pictures with the highest scores, the best first\n")


_Q_START = _q("...", "...")
_Q = _q("pictures @ text", "torch.topk(scores, k).indices")
_Q_LOWEST = _q("pictures @ text", "torch.topk(scores, k, largest=False).indices")
_Q_VALUES = _q("pictures @ text", "torch.topk(scores, k).values")
_Q_WHOLE = _q("pictures @ text", "torch.topk(scores, k)")
_Q_LAST = _q("pictures @ text", "torch.sort(scores).indices[-k:]")
_Q_MORE = _q("pictures @ text", "torch.topk(scores, k + 1).indices")


EXERCISES = {
    "similarities": FunctionBox(
        name="similarities",
        function="similarities",
        start=_SIM_START,
        solution=_SIM,
        visible=[(SMALL_PICTURES, SMALL_TEXTS)],
        hidden=[(BATCH_PICTURES, BATCH_CAPTIONS), (SMALL_TEXTS, SMALL_PICTURES), (FIVE, FOUR), (FOUR, FIVE)],
        compare=same_tensor,
        show=_show_tensor,
        first=[_DOTS],
        picture=similarities_picture,
        mistakes=[
            Mistake("texts-raw", wrong=_SIM_RAW,
                    en="`{call}` gives {got}, and it should give {want}: only the pictures have length 1. A text of "
                       "length 2 doubles its numbers. Scale `texts` the same way as `pictures`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: alleen de beelden hebben lengte 1. Een tekst met "
                       "lengte 2 verdubbelt de getallen. Schaal `texts` op dezelfde manier als `pictures`."),
            Mistake("none-scaled", wrong=_SIM_NONE,
                    en="`{call}` gives {got}, and it should give {want}: numbers such as 5 or 8 are dot products of "
                       "vectors of any length, not cosine similarities. Scale every row of both to length 1 first.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: getallen als 5 of 8 zijn inproducten van vectoren "
                       "met elke lengte, geen cosine similarities. Schaal eerst elke rij van allebei naar lengte 1."),
            Mistake("columns", wrong=_SIM_COLUMNS,
                    en="`{call}` gives {got}, and it should give {want}: your `texts` divides every column by its "
                       "length, with `dim=0`. A text is a row: divide every row by its own length, with `dim=1`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `texts` deelt elke kolom door de eigen lengte, "
                       "met `dim=0`. Een tekst is een rij: deel elke rij door de eigen lengte, met `dim=1`."),
            Mistake("swapped", wrong=_SIM_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: a row per text and a column per picture. The "
                       "table should have a row per picture, so `pictures` comes first.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een rij per tekst en een kolom per beeld. De tabel "
                       "hoort een rij per beeld te hebben: `pictures` komt eerst."),
            Mistake("squared", wrong=_SIM_SQUARED,
                    en="`{call}` gives {got}, and it should give {want}: your `texts` divides by the sum of the squares, "
                       "the length squared. `texts.norm(dim=1, keepdim=True)` is the length itself, the square root of "
                       "that sum.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `texts` deelt door de som van de kwadraten, de "
                       "lengte in het kwadraat. `texts.norm(dim=1, keepdim=True)` is de lengte zelf, de wortel uit deze "
                       "som."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: scale every row of `texts` to length 1, as the line above does for `pictures`, and give back the table of every picture with every text.",
                      "nl": "Vervang de twee `...`: schaal elke rij van `texts` naar lengte 1, zoals de regel erboven met `pictures` doet, en geef de tabel van elk beeld met elke tekst terug."},
            "arguments": {"en": "The check calls `{call}`, with the vectors of pictures and of texts, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(pictures, texts)`?",
                          "nl": "De check roept `{call}` aan, met de vectoren van beelden en van teksten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pictures, texts)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Are both scaled to length 1, row by row, and is the table `pictures @ texts.T`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Zijn allebei rij voor rij geschaald naar lengte 1, en is de tabel `pictures @ texts.T`?"},
            "almost": {"en": "Right for the small example. But `{call}` gives {got}, and it should give {want}. Does your function work for any number of pictures and texts, of any length?",
                       "nl": "Goed voor het kleine voorbeeld. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk aantal beelden en teksten, met elke lengte?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return` and the table?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return` en de tabel?"},
            "correct": {"en": "Right in all {n} cases. Every number in your table is a cosine similarity, between −1 and 1. In the picture: your table for the batch of *The idea*.",
                        "nl": "Goed in alle {n} gevallen. Elk getal in je tabel is een cosine similarity, tussen −1 en 1. In de afbeelding: je tabel voor de batch uit *Het idee*."},
        },
    ),
    "zero_shot": FunctionBox(
        name="zero_shot",
        function="zero_shot",
        start=_Z_START,
        solution=_Z,
        visible=[(SIMS, 100)],
        hidden=[(SIMS, 1), (SIMS, 50), (FASHION_SIMS, 100), (ONE_ROW, 100)],
        compare=same_tensor,
        show=_show_tensor,
        first=[_DOTS],
        picture=zero_shot_picture,
        mistakes=[
            Mistake("columns", wrong=_Z_COLUMNS,
                    en="`{call}` gives {got}, and it should give {want}: each column adds up to 1, so the softmax ran "
                       "over the pictures. Each picture's row should add up to 1: `dim=1`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke kolom telt op tot 1, en de softmax liep dan "
                       "over de beelden. De rij van elk beeld hoort op te tellen tot 1: `dim=1`."),
            Mistake("no-scale", wrong=_Z_NO_SCALE,
                    en="`{call}` gives {got}, and it should give {want}: every class gets about the same probability. "
                       "Cosine similarities differ by a few hundredths; multiply them by `scale` before the softmax.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke klasse krijgt ongeveer dezelfde kans. Cosine "
                       "similarities verschillen slechts een paar honderdsten; vermenigvuldig de similarities eerst "
                       "met `scale`, en doe pas daarna de softmax."),
            Mistake("scale-after", wrong=_Z_AFTER,
                    en="`{call}` gives {got}, and it should give {want}: your rows add up to `scale`, not to 1. The "
                       "similarities are multiplied by `scale` inside the softmax, before it.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je rijen tellen op tot `scale`, niet tot 1. De "
                       "similarities gaan keer `scale` binnen de softmax."),
            Mistake("exp-only", wrong=_Z_EXP,
                    en="`{call}` gives {got}, and it should give {want}: `torch.exp` is half of a softmax. The rows "
                       "should add up to 1: `torch.softmax` divides by the sum of the row as well.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `torch.exp` is de helft van een softmax. De rijen "
                       "horen op te tellen tot 1: `torch.softmax` deelt ook door de som van de rij."),
            Mistake("class-only", wrong=_Z_CLASS,
                    en="`{call}` gives {got}, and it should give {want}: the number of the best class for each picture. "
                       "The function should give back all probabilities; the lesson takes the best class from them.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het nummer van de beste klasse voor elk beeld. De "
                       "functie hoort alle kansen terug te geven; de les haalt daar de beste klasse uit."),
            Mistake("divided", wrong=_Z_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: your similarities are divided by `scale`, which "
                       "makes the differences smaller still. Multiply them by `scale`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je similarities gaan gedeeld door `scale`, en de "
                       "verschillen worden nog kleiner. Vermenigvuldig de similarities met `scale`."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the probabilities: the softmax of `scale` times `sims`, over each row.",
                      "nl": "Vervang de `...` door de kansen: de softmax van `scale` keer `sims`, over elke rij."},
            "arguments": {"en": "The check calls `{call}`, with a table of similarities and a scale, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(sims, scale)`?",
                          "nl": "De check roept `{call}` aan, met een tabel van similarities en een schaal, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(sims, scale)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is it `torch.softmax` of `scale * sims`, with `dim=1`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is het `torch.softmax` van `scale * sims`, met `dim=1`?"},
            "almost": {"en": "Right for scale 100. But `{call}` gives {got}, and it should give {want}. Does your function use the `scale` it gets?",
                       "nl": "Goed voor schaal 100. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `scale`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. Each row of your probabilities adds up to 1, and the scale makes the best class stand out. In the picture: your function on the 1,000 pictures.",
                        "nl": "Goed in alle {n} gevallen. Elke rij van je kansen telt op tot 1, en de schaal laat de beste klasse eruit springen. In de afbeelding: je functie op de 1.000 beelden."},
        },
    ),
    "search": FunctionBox(
        name="search",
        function="search",
        start=_Q_START,
        solution=_Q,
        visible=[(TEXT, POINTS, 2)],
        hidden=[(TEXT, POINTS, 4), (TEXT, POINTS, 1), (HEEL, PICTURES, 5), (STRIPES, PICTURES, 3), (HAT, PICTURES, 8)],
        compare=same_indices,
        show=_show_tensor,
        first=[_DOTS],
        picture=search_picture,
        mistakes=[
            Mistake("lowest", wrong=_Q_LOWEST,
                    en="`{call}` gives {got}, and it should give {want}: those are the pictures that fit the text "
                       "worst. A search wants the highest scores, which `torch.topk` gives by itself.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dit zijn de beelden met de laagste scores. Een "
                       "zoektocht wil de hoogste scores, en `torch.topk` geeft de hoogste vanzelf."),
            Mistake("values", wrong=_Q_VALUES,
                    en="`{call}` gives {got}, and it should give {want}: the scores themselves. The search should give "
                       "the numbers of the pictures: `.indices`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de scores zelf. De zoekfunctie hoort de nummers "
                       "van de beelden te geven: `.indices`."),
            Mistake("whole", matches=_topk_whole,
                    en="`{call}` gives both the scores and the numbers of the pictures, and it should give only the "
                       "numbers, {want}. `torch.topk` gives back two tensors: take `.indices`.",
                    nl="`{call}` geeft zowel de scores als de nummers van de beelden, en het hoort slechts de nummers te "
                       "geven, {want}. `torch.topk` geeft twee tensors terug: neem `.indices`."),
            Mistake("best-last", wrong=_Q_LAST,
                    en="`{call}` gives {got}, and it should give {want}: the right pictures, with the best last. "
                       "`torch.sort` goes from low to high; `torch.topk` puts the best first.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de goede beelden, met het beste achteraan. "
                       "`torch.sort` zet het kleinste getal vooraan; `torch.topk` zet het beste vooraan."),
            Mistake("one-more", wrong=_Q_MORE,
                    en="`{call}` gives {got}, and it should give {want}: one picture too many. `torch.topk(scores, k)` "
                       "gives exactly `k`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: één beeld te veel. `torch.topk(scores, k)` geeft "
                       "er precies `k`."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the score of every picture, its dot product with `text`, and the numbers of the `k` pictures with the highest scores.",
                      "nl": "Vervang de twee `...`: de score van elk beeld, het inproduct met `text`, en de nummers van de `k` beelden met de hoogste scores."},
            "arguments": {"en": "The check calls `{call}`, with a text, the pictures and a number, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(text, pictures, k)`?",
                          "nl": "De check roept `{call}` aan, met een tekst, de beelden en een aantal, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(text, pictures, k)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the score `pictures @ text`, and do you give back `torch.topk(scores, k).indices`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is de score `pictures @ text`, en geef je `torch.topk(scores, k).indices` terug?"},
            "almost": {"en": "Right for the small example. But `{call}` gives {got}, and it should give {want}. Does your function use the `k` it gets, and work for any number of pictures?",
                       "nl": "Goed voor het kleine voorbeeld. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `k`, en werkt je functie voor elk aantal beelden?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. Your search finds the pictures closest to a text, the best first. In the picture: what it finds for three texts in the 1,000 pictures.",
                        "nl": "Goed in alle {n} gevallen. Je zoekfunctie vindt de beelden het dichtst bij een tekst, het beste eerst. In de afbeelding: wat je functie bij drie teksten vindt in de 1.000 beelden."},
        },
    ),
}

# The lesson is done when these are correct. "dark" is the choice question at the end.
REQUIRED = ["similarities", "zero_shot", "search", "dark"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("similarities", _SIM_START, "empty", None),
    ("similarities", "", "empty", None),
    ("similarities", _SIM, "correct", None),
    ("similarities", _sim_code("texts / texts.norm(dim=-1, keepdim=True)", "pictures @ texts.t()"), "correct", None),
    ("similarities", _sim_code("torch.nn.functional.normalize(texts, dim=1)", "torch.matmul(pictures, texts.T)",
                               head="import torch\n\n\n" + _SIM_HEAD), "correct", None),
    ("similarities", _SIM_RAW, "wrong", "texts-raw"),
    ("similarities", _SIM_NONE, "wrong", "none-scaled"),
    ("similarities", _SIM_COLUMNS, "wrong", "columns"),
    ("similarities", _SIM_SWAPPED, "wrong", "swapped"),
    ("similarities", _SIM_SQUARED, "wrong", "squared"),
    ("similarities", _sim_code("texts / texts.norm(dim=1, keepdim=True)", "pictures @ texts.T[:, :3]"), "almost", None),
    ("similarities", _sim_code("texts / texts.norm(dim=1, keepdim=True)", "pictures @ text.T"), "error", None),
    ("similarities", _SIM.replace("def similarities(pictures, texts):", "def similarities(pictures):"), "error", "arguments"),
    ("similarities", _SIM.replace("    return pictures @ texts.T\n", ""), "wrong", "no-return"),
    ("similarities", _sim_code("texts / texts.norm(dim=1, keepdim=True)", "..."), "wrong", "dots-left"),
    ("similarities", "x = 1\n", "wrong", "no-function"),
    ("zero_shot", _Z_START, "empty", None),
    ("zero_shot", "", "empty", None),
    ("zero_shot", _Z, "correct", None),
    ("zero_shot", _z("(scale * sims).softmax(dim=1)"), "correct", None),
    ("zero_shot", _z("torch.exp(scale * sims) / torch.exp(scale * sims).sum(dim=1, keepdim=True)"), "correct", None),
    ("zero_shot", _Z_COLUMNS, "wrong", "columns"),
    ("zero_shot", _Z_NO_SCALE, "wrong", "no-scale"),
    ("zero_shot", _Z_AFTER, "wrong", "scale-after"),
    ("zero_shot", _Z_EXP, "wrong", "exp-only"),
    ("zero_shot", _Z_CLASS, "wrong", "class-only"),
    ("zero_shot", _Z_DIVIDE, "wrong", "divided"),
    ("zero_shot", _z("torch.softmax(100 * sims, dim=1)"), "almost", None),
    ("zero_shot", _z("torch.softmax(scale * simz, dim=1)"), "error", None),
    ("zero_shot", _Z.replace("def zero_shot(sims, scale):", "def zero_shot(sims):"), "error", "arguments"),
    ("zero_shot", _Z.replace("    return torch.softmax(scale * sims, dim=1)\n", "    torch.softmax(scale * sims, dim=1)\n"),
     "wrong", "no-return"),
    ("zero_shot", "x = 1\n", "wrong", "no-function"),
    ("search", _Q_START, "empty", None),
    ("search", "", "empty", None),
    ("search", _Q, "correct", None),
    ("search", _q("pictures @ text", "scores.argsort(descending=True)[:k]"), "correct", None),
    ("search", _q("torch.matmul(pictures, text)", "list(torch.topk(scores, k).indices.tolist())"), "correct", None),
    ("search", _Q_LOWEST, "wrong", "lowest"),
    ("search", _q("pictures @ text", "scores.argsort()[:k]"), "wrong", "lowest"),
    ("search", _Q_VALUES, "wrong", "values"),
    ("search", _Q_WHOLE, "wrong", "whole"),
    ("search", _Q_LAST, "wrong", "best-last"),
    ("search", _Q_MORE, "wrong", "one-more"),
    ("search", _q("pictures @ text", "torch.topk(scores, 2).indices"), "almost", None),
    ("search", _q("pictures @ txt", "torch.topk(scores, k).indices"), "error", None),
    ("search", _Q.replace("def search(text, pictures, k):", "def search(text, pictures):"), "error", "arguments"),
    ("search", _Q.replace("    return torch.topk(scores, k).indices", "    torch.topk(scores, k).indices"), "wrong",
     "no-return"),
    ("search", _q("pictures @ text", "..."), "wrong", "dots-left"),
    ("search", "x = 1\n", "wrong", "no-function"),
]


# ======== the demo =====================================================================================================

DEMO_TEXT = {
    "en": {
        "search_title": "Your search: {q}",
        "search_note": "The 8 pictures most similar to your text, found with {who}, with their cosine similarity.",
        "classes_title": "Your ten texts on the 1,000 pictures",
        "classes_note": "{p} of the 1,000 pictures right with your texts, sorted with {who}. Each text goes with the "
                        "class in its line, in the order of Fashion-MNIST.",
        "line": "{c}: {t}",
        "mine": {"similarities": "your `similarities`", "zero_shot": "your `zero_shot`", "search": "your `search`"},
        "course": {"similarities": "the course's `similarities`", "zero_shot": "the course's `zero_shot`",
                   "search": "the course's `search`"},
        "and": " and ",
        "lines": "Write ten texts, one per line: you wrote {n}.",
        "empty": "Write a text in the box first.",
        "seconds": "The text encoder took {s} seconds.",
        "error": "With your text, {name} stops with an error: {why}. Does it still pass its check?",
        "odd": "With your text, {name} gives back something the demo cannot use. Does it still pass its check?",
        "alt": "Eight pictures of Fashion-MNIST, the ones most similar to your text.",
        "classes_alt": "A table of ten rows, the true classes, and ten columns, the classes chosen with your texts.",
    },
    "nl": {
        "search_title": "Jouw zoektocht: {q}",
        "search_note": "De 8 beelden het meest gelijk aan je tekst, gevonden met {who}, elk met de cosine similarity.",
        "classes_title": "Jouw tien teksten op de 1.000 beelden",
        "classes_note": "{p} van de 1.000 beelden goed met je teksten, gesorteerd met {who}. Elke tekst hoort bij de "
                        "klasse van de eigen regel, in de volgorde van Fashion-MNIST.",
        "line": "{c}: {t}",
        "mine": {"similarities": "je `similarities`", "zero_shot": "je `zero_shot`", "search": "je `search`"},
        "course": {"similarities": "de `similarities` van de course", "zero_shot": "de `zero_shot` van de course",
                   "search": "de `search` van de course"},
        "and": " en ",
        "lines": "Schrijf tien teksten, één per regel: je schreef er {n}.",
        "empty": "Schrijf eerst een tekst in het vak.",
        "seconds": "De text encoder kostte {s} seconden.",
        "error": "Met je tekst stopt {name} met een fout: {why}. Slaagt je functie nog voor de check?",
        "odd": "Met je tekst geeft {name} iets terug waar de demo niets mee kan. Slaagt je functie nog voor de check?",
        "alt": "Acht beelden van Fashion-MNIST, het meest gelijk aan jouw tekst.",
        "classes_alt": "Een tabel met tien rijen (de echte klassen) en tien kolommen (de klassen gekozen met jouw teksten).",
    },
}


def learner_function(text: str, name: str):
    """The learner's function `name` from the box of its exercise, or None."""
    run_ = check.run_code(text, dict(EXERCISES[name].names))
    fn = run_.names.get(name) if run_.error is None else None
    return fn if callable(fn) else None


def model():
    """CLIP, loaded once (everything_ai.clip), or None when it is not downloaded yet."""
    from everything_ai import clip
    if not clip.downloaded():
        return None
    return check.kept((LESSON, "model"), clip.load)


def encode(texts_: list):
    """The vectors of texts, of length 1, made by the text encoder of the downloaded model, and the seconds it took."""
    import time

    from everything_ai import clip
    torch = _torch()
    start = time.perf_counter()
    with torch.no_grad():
        out = model().encode_text(clip.ids(texts_))
    return out, time.perf_counter() - start


def _demo_error(w: dict, name: str, mine: bool, why) -> str:
    who = w["mine"][name] if mine else w["course"][name]
    why = html.escape(f"{type(why).__name__}: {why}"[:160])
    return f'<div style="{_LOSS_UI}">{_marked(w["error"].format(name=who, why=why))}</div>'


def demo_search(query: str, search_fn, mine: bool, lang: str) -> str:
    """The 8 pictures most similar to the learner's text, found with their `search` or the course's."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    query = query.strip()
    if not query:
        return _note(w["empty"])
    vector, seconds = encode([query])
    try:
        got = _indices(check.with_time_limit(lambda: search_fn(vector[0].clone(), unit_pictures(), 8), PICTURE_SECONDS))
    except Exception as e:   # noqa: BLE001   the learner's code
        return _demo_error(w, "search", mine, e)
    if got is None:
        return _note(w["odd"].format(name=w["mine"]["search"] if mine else w["course"]["search"]))
    scores = unit_pictures() @ vector[0]
    cells = "".join(f'<div style="width:46px">{_thumb(i, 40, query)}<div style="{_TINY}">'
                    f'{_sim(float(scores[i]), lang)}</div></div>' for i in got[:8])
    who = w["mine"]["search"] if mine else w["course"]["search"]
    body = (f'<div role="img" aria-label="{html.escape(w["alt"])}" style="display:flex;gap:6px;flex-wrap:wrap;'
            f'max-width:{WIDTH}px">{cells}</div>'
            + _note(w["search_note"].format(who=who) + " " + w["seconds"].format(s=number(seconds, lang, 2))))
    return yours.figure(w["search_title"].format(q=query), body, alt=w["alt"])


def demo_classes(lines: str, similarities_fn, zero_shot_fn, mine: dict, lang: str) -> str:
    """The 1,000 pictures sorted with ten texts of the learner's, one per class, with their `similarities` and
    `zero_shot` or the course's: how many are right, and the confusion matrix."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    rows = [x.strip() for x in lines.splitlines() if x.strip()]
    if len(rows) != 10:
        return _note(w["lines"].format(n=len(rows)))
    vectors_, seconds = encode(rows)
    torch = _torch()
    try:
        sims = check.with_time_limit(lambda: similarities_fn(unit_pictures(), vectors_.clone()), PICTURE_SECONDS)
    except Exception as e:   # noqa: BLE001
        return _demo_error(w, "similarities", mine["similarities"], e)
    try:
        probs = check.with_time_limit(lambda: zero_shot_fn(sims, SCALE), PICTURE_SECONDS)
    except Exception as e:   # noqa: BLE001
        return _demo_error(w, "zero_shot", mine["zero_shot"], e)
    if not isinstance(probs, torch.Tensor) or tuple(probs.shape) != (1000, 10):
        return _note(w["odd"].format(name=w["mine"]["zero_shot"] if mine["zero_shot"] else w["course"]["zero_shot"]))
    choice = probs.argmax(dim=1).tolist()
    confusion = [[0] * 10 for _ in range(10)]
    for a, b in zip(labels(), choice):
        confusion[a][b] += 1
    right = sum(confusion[c][c] for c in range(10))
    who = w["and"].join(w["mine" if mine[k] else "course"][k] for k in ("similarities", "zero_shot"))
    body = (f'<div role="img" aria-label="{html.escape(w["classes_alt"])}" style="max-width:{WIDTH}px">'
            + _confusion_html(confusion, lang) + '</div>'
            + _note(w["classes_note"].format(p=percent(right / 1000, lang), who=who) + " "
                    + w["seconds"].format(s=number(seconds, lang, 2))))
    return yours.figure(w["classes_title"], body, alt=w["classes_alt"])


def class_lines() -> str:
    """The ten texts the demo starts with: "a photo of …" for every class."""
    return "\n".join(class_texts("photo"))
