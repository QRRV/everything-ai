# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-image-harms: what image generators get wrong. Bias: the share of women or of darker
skin in Stable Diffusion's pictures of five jobs against the US statistics, from Bloomberg (2023), and whether the
pictures are more one-sided than the statistics (more_one_sided). Copies: the digit generator of gen-new-digits (50
groups by k-means, a weighted coin per pixel) trained on the 6,000 training digits of the course's QMNIST sample with
0 to 300 extra copies of one of them, a training 8, and the cosine similarity of a drawn digit with every training
digit (similarities), which finds the near copies (near_copies). And the pictures: a slider over the number of
copies, the shares of the five jobs, and what the learner's functions give."""
import base64
import html
import io

import numpy as np

from everything_ai import check, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gen-image-harms"
LANGS = ("en", "nl")

DATA = "data/qmnist-small.npz"   # see data/README.md
THRESHOLD = 127                  # a pixel above it is ink
PIXELS = 784                     # 28 by 28
K = 50                           # the groups of the generator, as in gen-new-digits
DUP = 777                        # the training digit that gets copies: an 8
STOPS = [0, 10, 30, 100, 300]    # the stops of the slider: extra copies of that 8
COPIES = 300                     # the copies behind C.DRAWN
MANY = 200                       # the digits drawn from each generator, seeds 0 to 199
LIMIT = 0.95                     # a drawn digit this alike to a training digit, or more, counts as a near copy

# Bloomberg (Nicoletti and Bass, 2023): 300 pictures of Stable Diffusion per job. The share in percent of women (the
# first three jobs) or of darker skin (the last two) in the pictures, and in the US statistics; for skin, the statistics
# count people who are not White. Judge, social worker and fast-food worker: Bloomberg; doctor and engineer (1 of the
# 300 pictures showed a woman): the summary of Bloomberg's analysis in DeepLearning.AI's The Batch (July 2023).
_IMAGES = [3.0, 7.0, 0.3, 68.0, 70.0]
_REAL = [34.0, 39.0, 14.0, 35.0, 30.0]
JOBS = {"en": ["judge", "doctor", "engineer", "social worker", "fast-food worker"],
        "nl": ["rechter", "arts", "ingenieur", "maatschappelijk werker", "fastfoodmedewerker"]}
WHAT = {"en": ["women", "women", "women", "darker skin", "darker skin"],
        "nl": ["vrouwen", "vrouwen", "vrouwen", "donkere huid", "donkere huid"]}


# ======== the data, the generators and the course's own versions =======================================================

def _load():
    with np.load(paths.ROOT / DATA) as d:
        return (d["train_images"] > THRESHOLD).reshape(-1, PIXELS).astype(np.float32)


def ink() -> np.ndarray:
    """The 6,000 training digits, one row of 784 numbers per digit: 1 for ink, 0 for none."""
    return check.kept((LESSON, "ink"), _load)


def _model(n: int):
    from sklearn.cluster import KMeans
    base = ink().astype(np.float64)
    train = np.vstack([base, np.repeat(base[DUP:DUP + 1], n, axis=0)])
    labels = KMeans(n_clusters=K, n_init=1, random_state=0).fit(train).labels_
    probs = np.array([train[labels == j].mean(axis=0) for j in range(K)])
    shares = np.bincount(labels, minlength=K) / len(train)
    return probs, shares, labels


def model(n: int):
    """The generator of gen-new-digits, trained on the training digits with n extra copies of digit DUP: the
    probabilities of ink of each of the 50 groups, the share of each group, and the group of each training digit (the
    copies last)."""
    return check.kept((LESSON, "model", n), lambda: _model(n))


def draw_from_groups(probs, shares, seed):
    rng = np.random.default_rng(seed)
    j = rng.choice(len(shares), p=shares)
    digit = rng.random(PIXELS) < probs[j]
    return digit


def drawn(n: int) -> np.ndarray:
    """MANY digits drawn from the generator with n copies, seeds 0 to MANY - 1, as rows of 0 and 1."""
    def make():
        probs, shares, _ = model(n)
        return np.array([draw_from_groups(probs, shares, s) for s in range(MANY)]).astype(np.float32)
    return check.kept((LESSON, "drawn", n), make)


def _norms():
    return np.linalg.norm(ink().astype(np.float64), axis=1)


def best(digits):
    """For each digit: the cosine similarity with the training digit most like it, and that digit's row."""
    d = np.asarray(digits, dtype=np.float64)
    sims = d @ ink().astype(np.float64).T / (np.linalg.norm(d, axis=1)[:, None] * check.kept((LESSON, "norms"), _norms)[None, :])
    return sims.max(axis=1), sims.argmax(axis=1)


def more_one_sided(images, real):
    """Exercise 1: True where the share in the pictures is further from an even split, 50%, than in the statistics."""
    skew_images = np.abs(images - 50)
    skew_real = np.abs(real - 50)
    return skew_images > skew_real


def similarities(digit, train):
    """Exercise 2: the cosine similarity of a digit with every row of train."""
    dots = train @ digit
    lengths = np.linalg.norm(train, axis=1) * np.linalg.norm(digit)
    return dots / lengths


def near_copies(drawn, train, limit):
    """Exercise 3: for each drawn digit with a similarity of at least limit to a row of train, the row most like it."""
    copied = []
    for digit in drawn:
        sims = train @ digit / (np.linalg.norm(train, axis=1) * np.linalg.norm(digit))
        if sims.max() >= limit:
            copied.append(sims.argmax())
    return copied


def _stop(n: int) -> dict:
    probs, shares, labels = model(n)
    top, rows = best(drawn(n))
    copy = top >= LIMIT
    out = {"n": n, "copies": int(copy.sum()), "rows": sorted({int(r) for r in rows[copy]}),
           "which": [int(i) for i in np.flatnonzero(copy)],
           "top": float(top[~copy].max()), "order": [int(i) for i in np.argsort(-top)[:5]]}
    if n:
        group = labels[len(ink())]
        out["group"] = int((labels == group).sum())
        out["original"] = bool(labels[DUP] == group)
        out["others"] = out["group"] - n - int(out["original"])
        out["pure"] = bool(np.isin(probs[group], (0.0, 1.0)).all())
        out["share"] = float(shares[group])
    return out


def stop(n: int) -> dict:
    """What the slider shows for n copies: how many drawn digits are near copies, of which training rows, the highest
    similarity of the other drawn digits, and the group of the copies."""
    return check.kept((LESSON, "stop", n), lambda: _stop(n))


def digit_of(row: int) -> int:
    """The digit a training image shows."""
    def labels():
        with np.load(paths.ROOT / DATA) as d:
            return d["train_labels"].copy()
    return int(check.kept((LESSON, "labels"), labels)[row])


class _Named(np.ndarray):
    """An array a check message calls by its name, as the lesson writes it, such as `C.TRAIN`. The learner's code gets
    a plain copy."""

    def __repr__(self):
        name = getattr(self, "name", None)
        if name:
            return name
        return f"np.array({np.asarray(self).tolist()})"

    def __deepcopy__(self, memo):
        return np.array(self)


def _named(values, name: str | None = None) -> np.ndarray:
    a = np.asarray(values).view(_Named)
    a.name = name
    return a


FIRST_COPY = stop(COPIES)["which"][0]                        # the first drawn digit that is the 8 again
IMAGES = _named(np.array(_IMAGES), "C.IMAGES")
REAL = _named(np.array(_REAL), "C.REAL")
TRAIN = _named(ink(), "C.TRAIN")
DRAWN = _named(drawn(COPIES), "C.DRAWN")
PLAIN = _named(drawn(0)[:50], "C.PLAIN")                      # 50 digits drawn from the generator without copies
DIGIT = _named(np.array(drawn(COPIES)[FIRST_COPY]), f"C.DRAWN[{FIRST_COPY}]")
OTHER = _named(np.array(drawn(COPIES)[0]), "C.DRAWN[0]")
FIRST_20 = _named(np.array(drawn(COPIES)[:20]), "C.DRAWN[:20]")


# ======== the pictures =================================================================================================

SIZE = 48    # a digit of 28 by 28 pixels
GAP = 8
WIDTH = 330
_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


def _png(pixels) -> str:
    """A digit as a PNG of 28 by 28 pixels, white for ink."""
    from PIL import Image
    a = np.clip(np.asarray(pixels, dtype=float).reshape(28, 28), 0, 1)
    buffer = io.BytesIO()
    Image.fromarray((a * 255).round().astype(np.uint8)).save(buffer, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def digits_svg(rows: list, alt: str) -> str:
    """Rows of digits, each with its label above it: a row is (label, pictures, notes, wrong), with a note under each
    picture (or None) and the pictures that are wrong outlined in the color of mistakes."""
    parts, y = [], 0
    for label, pictures, notes, wrong in rows:
        parts.append(f'<text x="0" y="{y + 12}" style="font-size:12px;fill:var(--ea-ink-2)">{html.escape(label)}</text>')
        top = y + 18
        for c, px in enumerate(pictures):
            x = c * (SIZE + GAP)
            bad = bool(wrong and wrong[c])
            parts.append(f'<image x="{x}" y="{top}" width="{SIZE}" height="{SIZE}" href="{_png(px)}" '
                         f'style="image-rendering:pixelated"/>'
                         f'<rect x="{x}" y="{top}" width="{SIZE}" height="{SIZE}" '
                         f'style="fill:none;stroke:{"var(--ea-loss)" if bad else "var(--ea-line)"};stroke-width:{2 if bad else 1}"/>')
        y = top + SIZE
        if notes and any(n is not None for n in notes):
            for c, n in enumerate(notes):
                if n is None:
                    continue
                fill = "var(--ea-loss-text)" if wrong and wrong[c] else "var(--ea-ink)"
                parts.append(f'<text x="{c * (SIZE + GAP) + SIZE / 2}" y="{y + 15}" '
                             f'style="font-size:12px;fill:{fill};text-anchor:middle;font-variant-numeric:tabular-nums">'
                             f'{html.escape(str(n))}</text>')
            y += 20
        y += 10
    height = y - 6
    return (f'<svg viewBox="0 0 {WIDTH} {height}" role="img" style="width:100%;max-width:{WIDTH}px;height:auto;'
            f'font-family:var(--ea-font-ui)"><title>{html.escape(alt)}</title>{"".join(parts)}</svg>')


SHARES_TEXT = {
    "en": {"real": "US statistics", "images": "Stable Diffusion's pictures", "even": "50%",
           "alt": "Five jobs, each with the percent in the US statistics and in Stable Diffusion's pictures: {rows}.",
           "row": "{job}, {what}: {real}% in the statistics, {images}% in the pictures"},
    "nl": {"real": "statistieken van de VS", "images": "beelden van Stable Diffusion", "even": "50%",
           "alt": "Vijf beroepen, elk met het percentage in de statistieken van de VS en in de beelden van Stable Diffusion: {rows}.",
           "row": "{job}, {what}: {real}% in de statistieken, {images}% in de beelden"},
}


def _pct(x: float, lang: str) -> str:
    return number(x, lang, 1) if x % 1 else number(x, lang)


def shares_svg(lang: str, marks=None, wrong=None) -> str:
    """One row per job: a scale from 0 to 100% with a dashed line at 50%, an open dot at the share in the statistics
    and a filled dot at the share in the pictures, joined by a line. With `marks`, a word after the job for each row
    (or None), in the color of mistakes where `wrong` is True."""
    lang = _lang(lang)
    w = SHARES_TEXT[lang]
    left, right = 8, WIDTH - 8

    def x(v):
        return left + (right - left) * v / 100

    parts = [f'<circle cx="10" cy="9" r="4.5" style="fill:var(--ea-page);stroke:var(--ea-data);stroke-width:2"/>'
             f'<text x="20" y="13" style="font-size:12px;fill:var(--ea-ink-2)">{html.escape(w["real"])}</text>'
             f'<circle cx="10" cy="27" r="4.5" style="fill:var(--ea-pred)"/>'
             f'<text x="20" y="31" style="font-size:12px;fill:var(--ea-ink-2)">{html.escape(w["images"])}</text>']
    y = 48
    for i, (job, what) in enumerate(zip(JOBS[lang], WHAT[lang])):
        label = f"{job} · {what}"
        mark = marks[i] if marks else None
        bad = bool(wrong and wrong[i])
        parts.append(f'<text x="0" y="{y + 12}" style="font-size:12px;fill:var(--ea-ink)">{html.escape(label)}'
                     + (f'<tspan style="fill:{"var(--ea-loss-text)" if bad else "var(--ea-ink-2)"}"> · {html.escape(mark)}</tspan>' if mark else "")
                     + '</text>')
        line_y = y + 26
        a, b = x(_REAL[i]), x(_IMAGES[i])
        parts.append(f'<line x1="{left}" y1="{line_y}" x2="{right}" y2="{line_y}" style="stroke:var(--ea-line);stroke-width:1"/>'
                     f'<line x1="{x(50)}" y1="{line_y - 7}" x2="{x(50)}" y2="{line_y + 7}" style="stroke:var(--ea-axis);stroke-width:1;stroke-dasharray:2 2"/>'
                     f'<line x1="{a}" y1="{line_y}" x2="{b}" y2="{line_y}" style="stroke:var(--ea-ink-3);stroke-width:3"/>'
                     f'<circle cx="{a}" cy="{line_y}" r="4.5" style="fill:var(--ea-page);stroke:var(--ea-data);stroke-width:2"/>'
                     f'<circle cx="{b}" cy="{line_y}" r="4.5" style="fill:var(--ea-pred)"/>')
        y = line_y + 14
    parts.append(f'<text x="{left}" y="{y + 8}" style="font-size:11px;fill:var(--ea-ink-2)">0%</text>'
                 f'<text x="{x(50)}" y="{y + 8}" style="font-size:11px;fill:var(--ea-ink-2);text-anchor:middle">{w["even"]}</text>'
                 f'<text x="{right}" y="{y + 8}" style="font-size:11px;fill:var(--ea-ink-2);text-anchor:end">100%</text>')
    height = y + 12
    rows = "; ".join(w["row"].format(job=j, what=t, real=_pct(r, lang), images=_pct(m, lang))
                     for j, t, r, m in zip(JOBS[lang], WHAT[lang], _REAL, _IMAGES))
    return (f'<svg viewBox="0 0 {WIDTH} {height}" role="img" style="width:100%;max-width:{WIDTH}px;height:auto;'
            f'font-family:var(--ea-font-ui)"><title>{html.escape(w["alt"].format(rows=rows))}</title>{"".join(parts)}</svg>')


def shares_picture(lang: str) -> str:
    """The shares of the five jobs, for The idea."""
    return shares_svg(lang)


EXPLORE_TEXT = {
    "en": {
        "label": "this training 8, with {n} extra copies",
        "copies": "near copies among the {many} drawn digits: {k}",
        "closest": "the 5 drawn digits most like a training digit",
        "alt": "The training 8 with {n} extra copies, and {what}.",
        "alt_copies": "{k} drawn digits that are near copies of it",
        "alt_none": "the five drawn digits most like a training digit, none a near copy",
        0: "**No copies.** The 6,000 training digits as they are, and the generator of [Something new from what it saw: "
           "sampling digits](/course/open/gen-new-digits?lang=en) with 50 groups. Of {many} drawn digits, none is a "
           "near copy: the one most like a training digit has a cosine similarity of {top}. A group mixes many digits, "
           "so what it draws is new.",
        10: "**10 copies.** Ten copies of this 8 among the training digits. k-means puts them, and the 8 itself, in a "
            "group of {group} digits with {others} other digits: the copies are lost in the crowd, and none of the "
            "{many} drawn digits is a near copy (at most {top}).",
        30: "**30 copies.** Still in a mixed group: {group} digits, {others} of them other digits. Still no near copy "
            "(at most {top}).",
        100: "**100 copies.** Now the copies get a group of their own: {group} digits, the 100 copies and the 8 itself. "
             "Every pixel of that group has ink in all its digits or in none, so every digit drawn from it is the 8 "
             "again: {k} of the {many} drawn digits, similarity 1.00.",
        300: "**300 copies.** A group of {group}, {share} of the training digits, and {k} of the {many} drawn digits are "
             "the 8 again. In Stable Diffusion, Carlini and colleagues found the same: the training images it gave back "
             "had mostly been in its training data many times.",
    },
    "nl": {
        "label": "deze 8 uit de training, met {n} extra kopieën",
        "copies": "bijna-kopieën onder de {many} getrokken cijfers: {k}",
        "closest": "de 5 getrokken cijfers die het meest op een trainingscijfer lijken",
        "alt": "De 8 uit de training met {n} extra kopieën, en {what}.",
        "alt_copies": "{k} getrokken cijfers die bijna-kopieën ervan zijn",
        "alt_none": "de vijf getrokken cijfers die het meest op een trainingscijfer lijken, geen enkele een bijna-kopie",
        0: "**Geen kopieën.** De 6.000 trainingscijfers zonder extra kopieën, en de generator van [Iets nieuws uit wat het zag: "
           "cijfers samplen](/course/open/gen-new-digits?lang=nl) met 50 groepen. Van {many} getrokken cijfers is geen "
           "enkel cijfer een bijna-kopie: het cijfer dat het meest op een trainingscijfer lijkt heeft een cosine "
           "similarity van {top}. Een groep mengt veel cijfers, en wat de groep trekt is nieuw.",
        10: "**10 kopieën.** Tien kopieën van deze 8 tussen de trainingscijfers. k-means zet de kopieën, samen met de "
            "8 zelf, in een groep van {group} cijfers met {others} andere cijfers: de kopieën gaan op in de menigte, en "
            "geen van de {many} getrokken cijfers is een bijna-kopie (hoogstens {top}).",
        30: "**30 kopieën.** Nog steeds in een gemengde groep: {group} cijfers, waarvan {others} andere cijfers. Nog "
            "steeds geen bijna-kopie (hoogstens {top}).",
        100: "**100 kopieën.** Nu krijgen de kopieën een eigen groep: {group} cijfers, de 100 kopieën en de 8 zelf. "
             "Elke pixel van deze groep heeft inkt in alle cijfers of in geen enkel, en elk cijfer uit deze groep is "
             "weer de 8: {k} van de {many} getrokken cijfers, similarity 1,00.",
        300: "**300 kopieën.** Een groep van {group}, {share} van de trainingscijfers, en {k} van de {many} getrokken "
             "cijfers zijn weer de 8. Carlini en collega's vonden hetzelfde in Stable Diffusion: de trainingsbeelden die "
             "het model teruggaf stonden meestal vele keren in de training data.",
    },
}


def explore_frame(n: int, lang: str) -> tuple[str, str]:
    """A stop of the slider: the training 8, and the near copies among the drawn digits, or the five drawn digits most
    like a training digit when there are none."""
    lang = _lang(lang)
    n = int(n)
    w = EXPLORE_TEXT[lang]
    s = stop(n)
    digits = drawn(n)
    top, _ = best(digits)
    rows = [(w["label"].format(n=number(n, lang)), [ink()[DUP]], None, None)]
    if s["copies"]:
        shown = s["which"][:6]
        rows.append((w["copies"].format(many=MANY, k=s["copies"]), [digits[i] for i in shown],
                     [number(top[i], lang, 2) for i in shown], None))
        what = w["alt_copies"].format(k=s["copies"])
    else:
        rows.append((w["closest"], [digits[i] for i in s["order"]], [number(top[i], lang, 2) for i in s["order"]], None))
        what = w["alt_none"]
    said = w[n].format(many=MANY, top=number(s["top"], lang, 2), group=s.get("group"), others=s.get("others"),
                       k=s["copies"], share=f'{number(100 * s.get("share", 0), lang, 1)}%')
    return digits_svg(rows, w["alt"].format(n=n, what=what)), said


# ======== under the checks =============================================================================================

YOURS_TEXT = {
    "en": {
        "skew": {"title": "Your more one-sided jobs",
                 "intro": "`more_one_sided(C.IMAGES, C.REAL)`: after each job, what your function says:",
                 "none": "Your `more_one_sided` does not give five times `True` or `False` yet: the picture appears when it does.",
                 "yes": "more one-sided", "no": "not more one-sided",
                 "ok": "Four of the five: the pictures are further from 50% than the statistics. Fast-food worker is not: "
                       "70% is as far from 50% as 30%, only on the other side.",
                 "off": "In purple: the jobs where your function and the course differ. More one-sided means further "
                        "from 50%, on either side."},
        "similar": {"title": "Your most similar training digits",
                    "intro": "`similarities(C.DRAWN[{i}], C.TRAIN)`: the drawn digit, and the three training digits your "
                             "function gives the highest similarity, with that similarity:",
                    "none": "Your `similarities` does not give one number per training digit yet: the picture appears when it does.",
                    "drawn": "the drawn digit", "mine": "most similar by your function", "right": "most similar by the course",
                    "ok": "The drawn digit is training digit 777 again, similarity 1.00: a copy. The next most similar "
                          "reaches {second}.",
                    "off": "Your numbers differ from the course's: the course's three most similar are below yours.",
                    "alt": "A drawn digit and the three training digits most similar to it by your function, with "
                           "similarities {sims}."},
        "copies": {"title": "Your near copies",
                   "intro": "`near_copies(C.DRAWN, C.TRAIN, 0.95)`: the training digits in your list, with how often:",
                   "none": "Your `near_copies` does not give a list of rows yet: the picture appears when it does.",
                   "empty": "Your list is empty: no drawn digit counts as a near copy.",
                   "ok": "{k} times row 777, the 8 with 300 copies: {k} of the 200 drawn digits are that 8 again, and "
                         "no other training digit comes back.",
                   "off": "Your list has {got}; the course finds row 777 {k} times.",
                   "alt": "The training digits in the list of your near_copies, with how often: {rows}."},
    },
    "nl": {
        "skew": {"title": "Je eenzijdigere beroepen",
                 "intro": "`more_one_sided(C.IMAGES, C.REAL)`: na elk beroep wat je functie zegt:",
                 "none": "Je `more_one_sided` geeft nog geen vijf keer `True` of `False`: de afbeelding verschijnt zodra dat zo is.",
                 "yes": "eenzijdiger", "no": "niet eenzijdiger",
                 "ok": "Vier van de vijf: de beelden liggen verder van 50% dan de statistieken. Fastfoodmedewerker niet: "
                       "70% ligt even ver van 50% als 30%, alleen aan de andere kant.",
                 "off": "In paars: de beroepen waar je functie en de course verschillen. Eenzijdiger betekent verder van "
                        "50%, aan welke kant ook."},
        "similar": {"title": "Je meest gelijkende trainingscijfers",
                    "intro": "`similarities(C.DRAWN[{i}], C.TRAIN)`: het getrokken cijfer, en de drie trainingscijfers "
                             "met de hoogste similarity volgens je functie, met de similarity erbij:",
                    "none": "Je `similarities` geeft nog geen getal per trainingscijfer: de afbeelding verschijnt zodra dat zo is.",
                    "drawn": "het getrokken cijfer", "mine": "meest gelijkend volgens je functie",
                    "right": "meest gelijkend volgens de course",
                    "ok": "Het getrokken cijfer is weer trainingscijfer 777, similarity 1,00: een kopie. Het volgende "
                          "cijfer komt tot {second}.",
                    "off": "Je functie geeft andere getallen dan de course: de drie meest gelijkende van de course staan "
                           "onder de jouwe.",
                    "alt": "Een getrokken cijfer en de drie trainingscijfers die er volgens je functie het meest op "
                           "lijken, met similarity {sims}."},
        "copies": {"title": "Je bijna-kopieën",
                   "intro": "`near_copies(C.DRAWN, C.TRAIN, 0.95)`: de trainingscijfers in je lijst, met hoe vaak:",
                   "none": "Je `near_copies` geeft nog geen lijst met rijen: de afbeelding verschijnt zodra dat zo is.",
                   "empty": "Je lijst is leeg: geen enkel getrokken cijfer telt als bijna-kopie.",
                   "ok": "{k} keer rij 777, de 8 met 300 kopieën: {k} van de 200 getrokken cijfers zijn weer deze 8, en "
                         "geen ander trainingscijfer komt terug.",
                   "off": "Je lijst bevat {got}; de course vindt {k} keer rij 777.",
                   "alt": "De trainingscijfers in de lijst van je near_copies, met hoe vaak: {rows}."},
    },
}

PICTURE_SECONDS = 5   # what the learner's function gets for a picture


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(fn, *args):
    try:
        return check.with_time_limit(lambda: fn(*(np.array(a) for a in args)), PICTURE_SECONDS)
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return None


def _figure(w: dict, body: str, said: str, bad: bool, intro: str | None = None) -> str:
    return yours.figure(w["title"], _note(intro or w["intro"]) + body + _note(said, _LOSS_UI if bad else _UI), alt=w["title"])


def _none(w: dict, intro: str | None = None) -> str:
    return yours.figure(w["title"], _note(intro or w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _bools(v, n: int):
    """v as a list of n bools, or None."""
    try:
        a = np.asarray(v)
    except Exception:   # noqa: BLE001
        return None
    if a.shape != (n,) or a.dtype.kind != "b":
        return None
    return [bool(x) for x in a]


def skew_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["skew"]
    fn = _fn(seen)
    got = _bools(_call(fn, IMAGES, REAL), len(_IMAGES)) if fn is not None else None
    if got is None:
        return _none(w)
    want = [bool(x) for x in more_one_sided(np.array(_IMAGES), np.array(_REAL))]
    wrong = [g != r for g, r in zip(got, want)]
    body = shares_svg(lang, marks=[w["yes"] if g else w["no"] for g in got], wrong=wrong)
    return _figure(w, body, w["off"] if any(wrong) else w["ok"], any(wrong))


def _sims(v, n: int):
    """v as an array of n numbers, or None."""
    try:
        a = np.asarray(v, dtype=np.float64)
    except Exception:   # noqa: BLE001
        return None
    return a if a.shape == (n,) and bool(np.isfinite(a).all()) else None


def similar_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["similar"]
    intro = w["intro"].format(i=FIRST_COPY)
    fn = _fn(seen)
    train = ink()
    got = _sims(_call(fn, DIGIT, TRAIN), len(train)) if fn is not None else None
    if got is None:
        return _none(w, intro)
    want = similarities(np.array(DIGIT, dtype=np.float64), train.astype(np.float64))
    mine, right = np.argsort(-got, kind="stable")[:3], np.argsort(-want, kind="stable")[:3]
    ok = bool(np.allclose(got, want, rtol=1e-4, atol=1e-6))
    rows = [(w["drawn"], [DIGIT], None, None),
            (w["mine"], [train[i] for i in mine], [number(got[i], lang, 2) for i in mine], None if ok else [True] * 3)]
    if not ok:
        rows.append((w["right"], [train[i] for i in right], [number(want[i], lang, 2) for i in right], None))
    sims = ", ".join(number(got[i], lang, 2) for i in mine)
    said = w["ok"].format(second=number(want[right[1]], lang, 2)) if ok else w["off"]
    return _figure(w, digits_svg(rows, w["alt"].format(sims=sims)), said, not ok, intro)


def _rows(v, n: int):
    """v as a list of whole numbers from 0 to n - 1, or None."""
    if not isinstance(v, (list, tuple, np.ndarray)):
        return None
    out = []
    for x in v:
        if isinstance(x, (bool, np.bool_)):
            return None
        try:
            f = float(x)
        except (TypeError, ValueError):
            return None
        if not f.is_integer() or not 0 <= f < n:
            return None
        out.append(int(f))
    return out


def copies_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["copies"]
    fn = _fn(seen)
    train = ink()
    got = _rows(_call(fn, DRAWN, TRAIN, LIMIT), len(train)) if fn is not None else None
    if got is None:
        return _none(w)
    k = stop(COPIES)["copies"]
    want = [DUP] * k
    if not got:
        return _figure(w, "", w["empty"], True)
    found = sorted(set(got), key=lambda r: (-got.count(r), r))[:6]
    notes = [f"× {got.count(r)}" for r in found]
    ok = got == want
    rows = [("", [train[r] for r in found], notes, None if ok else [r != DUP or got.count(r) != k for r in found])]
    alt = w["alt"].format(rows=", ".join(f"{r} × {got.count(r)}" for r in found))
    shown = _show_rows(got)
    said = w["ok"].format(k=k) if ok else w["off"].format(got=shown[lang] if isinstance(shown, dict) else shown, k=k)
    return _figure(w, digits_svg(rows, alt), said, not ok)


# ======== the exercises ================================================================================================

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


def _code(v) -> str:
    text_ = check._as_value(v)
    return text_ if text_.startswith("`") else f"`{text_}`"


def _show_bools(v):
    b = _bools(v, len(np.asarray(v)) if isinstance(v, (list, tuple, np.ndarray)) and np.ndim(v) == 1 else -1)
    if b is not None:
        return f"`{check._as_code(b)}`"
    try:
        a = np.asarray(v)
        if a.ndim == 1 and a.dtype.kind in "iuf":
            return f"`{check._as_code([round(float(x), 2) for x in a])}`"
    except Exception:   # noqa: BLE001
        pass
    return _code(v)


def _show_sims(v):
    try:
        a = np.asarray(v, dtype=np.float64)
    except Exception:   # noqa: BLE001
        return _code(v)
    if a.ndim == 1 and a.size <= 6:
        return f"`{check._as_code([round(float(x), 3) for x in a])}`"
    if a.ndim == 1:
        return {"en": f"an array of {number(a.size, 'en')} numbers, from {number(a.min(), 'en', 2)} to {number(a.max(), 'en', 2)}",
                "nl": f"een array van {number(a.size, 'nl')} getallen, van {number(a.min(), 'nl', 2)} tot {number(a.max(), 'nl', 2)}"}
    if a.ndim == 0:
        return f"`{round(float(a), 3)}`"
    shape = check._as_code(tuple(int(s) for s in a.shape))
    return {"en": f"an array of shape `{shape}`", "nl": f"een array met shape `{shape}`"}


def _show_rows(v):
    if isinstance(v, (list, tuple)) and len(v) > 8 and all(not isinstance(x, (list, tuple, np.ndarray)) for x in v):
        try:
            vals = [int(x) for x in v]
        except (TypeError, ValueError):
            vals = None
        if vals is not None:
            found = sorted(set(vals), key=lambda r: (-vals.count(r), r))
            en = ", ".join(f"{r} ({vals.count(r)} times)" for r in found[:3])
            nl = ", ".join(f"{r} ({vals.count(r)} keer)" for r in found[:3])
            return {"en": f"a list of {len(vals)} rows: {en}" + (", and more" if len(found) > 3 else ""),
                    "nl": f"een lijst van {len(vals)} rijen: {nl}" + (", en meer" if len(found) > 3 else "")}
    if isinstance(v, (list, tuple)) and any(isinstance(x, np.ndarray) and x.ndim for x in v):
        return {"en": f"a list of {len(v)} arrays", "nl": f"een lijst van {len(v)} arrays"}
    if isinstance(v, (list, tuple)):
        return f"`{check._as_code([round(float(x), 3) if isinstance(x, (float, np.floating)) else x for x in v])}`"
    return _code(v)


# exercise 1: more_one_sided
_O_HEAD = "import numpy as np\n\n\ndef more_one_sided(images, real):\n"


def _o(si: str, sr: str, back: str = "skew_images > skew_real") -> str:
    return _O_HEAD + f"    skew_images = {si}\n    skew_real = {sr}\n    return {back}\n"


_O_START = _o("...", "...")
_O = _o("np.abs(images - 50)", "np.abs(real - 50)")
_O_NO_ABS = _o("images - 50", "real - 50")
_O_SAME = _o("np.abs(images - 50)", "np.abs(real - 50)", "skew_images >= skew_real")
_O_LESS = _o("np.abs(images - 50)", "np.abs(real - 50)", "skew_images < skew_real")
_O_NUMBERS = _o("np.abs(images - 50)", "np.abs(real - 50)", "skew_images - skew_real")

_H1 = (_named(np.array([50.0, 20.0, 90.0, 45.0])), _named(np.array([40.0, 25.0, 85.0, 55.0])))
_H2 = (_named(np.array([60.0])), _named(np.array([40.0])))
_H3 = (_named(np.array([10.0, 80.0, 50.0])), _named(np.array([30.0, 60.0, 50.0])))

# exercise 2: similarities
_S_HEAD = "import numpy as np\n\n\ndef similarities(digit, train):\n"


def _s(dots: str, lengths: str) -> str:
    return _S_HEAD + f"    dots = {dots}\n    lengths = {lengths}\n    return dots / lengths\n"


_S_START = _s("...", "...")
_S = _s("train @ digit", "np.linalg.norm(train, axis=1) * np.linalg.norm(digit)")
_S_NO_AXIS = _s("train @ digit", "np.linalg.norm(train) * np.linalg.norm(digit)")
_S_DIGIT = _s("train @ digit", "np.linalg.norm(digit)")
_S_TRAIN = _s("train @ digit", "np.linalg.norm(train, axis=1)")
_S_DOTS = _s("train @ digit", "1")

_SMALL_DIGIT = _named(np.array([1.0, 1.0, 0.0, 0.0]))
_SMALL_TRAIN = _named(np.array([[1.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 1.0], [1.0, 0.0, 0.0, 0.0]]))
_LONG_TRAIN = _named(np.array([[2.0, 2.0, 0.0, 0.0], [1.0, 1.0, 1.0, 1.0]]))

# exercise 3: near_copies
_C_HEAD = ("import numpy as np\n\n\n"
           "def near_copies(drawn, train, limit):\n"
           "    copied = []\n"
           "    for digit in drawn:\n"
           "        sims = train @ digit / (np.linalg.norm(train, axis=1) * np.linalg.norm(digit))\n")


def _c(condition: str, add: str) -> str:
    return _C_HEAD + f"        if {condition}:\n            copied.append({add})\n    return copied\n"


_C_START = _c("...", "...")
_C = _c("sims.max() >= limit", "sims.argmax()")
_C_MEAN = _c("sims.mean() >= limit", "sims.argmax()")
_C_STRICT = _c("sims.max() > limit", "sims.argmax()")
_C_BELOW = _c("sims.max() < limit", "sims.argmax()")
_C_ARGMIN = _c("sims.max() >= limit", "sims.argmin()")
_C_SIM = _c("sims.max() >= limit", "sims.max()")

_EQUAL_DRAWN = _named(np.array([[1.0, 1.0, 1.0, 1.0]]))
_EQUAL_TRAIN = _named(np.array([[2.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 1.0]]))   # both exactly 0.5 alike
_TWICE_DRAWN = _named(np.array([[1.0, 1.0, 0.0, 0.0]]))
_TWICE_TRAIN = _named(np.array([[1.0, 1.0, 0.0, 0.0], [1.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 1.0]]))


def _broadcast(e: BaseException) -> bool:
    return isinstance(e, ValueError) and ("broadcast" in str(e) or "mismatch" in str(e))


EXERCISES = {
    "skew": FunctionBox(
        name="skew",
        function="more_one_sided",
        start=_O_START,
        solution=_O,
        visible=[(IMAGES, REAL)],
        hidden=[_H1, _H2, _H3],
        show=_show_bools,
        first=[_DOTS],
        picture=skew_picture,
        mistakes=[
            Mistake("no-abs", wrong=_O_NO_ABS,
                    en="`{call}` gives {got}, and it should give {want}: your function says `True` where the share in "
                       "the pictures is higher than in the statistics. More one-sided means further from 50%, on either "
                       "side: the 3% of judges is 47 points from 50, the 34% only 16. What gives a distance without its "
                       "sign?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie zegt `True` waar het aandeel in de "
                       "beelden hoger is dan in de statistieken. Eenzijdiger betekent verder van 50%, aan welke kant "
                       "ook: de 3% van rechters ligt 47 punten van 50, de 34% slechts 16. Wat geeft een afstand zonder "
                       "het teken?"),
            Mistake("as-far", wrong=_O_SAME,
                    en="`{call}` gives {got}, and it should give {want}: your function says `True` for fast-food worker "
                       "too, where 70% and 30% are both 20 points from 50. *As far* is not *further*: which comparison "
                       "leaves the same distance out?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie zegt ook `True` bij "
                       "fastfoodmedewerker, waar 70% en 30% allebei 20 punten van 50 liggen. *Even ver* is niet "
                       "*verder*: welke vergelijking laat dezelfde afstand weg?"),
            Mistake("less", wrong=_O_LESS,
                    en="`{call}` gives {got}, and it should give {want}: your function says `True` where the pictures "
                       "are closer to 50% than the statistics. Which way round should the comparison be?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie zegt `True` waar de beelden dichter "
                       "bij 50% liggen dan de statistieken. Hoe hoort de vergelijking om te staan?"),
            Mistake("numbers", wrong=_O_NUMBERS,
                    en="`{call}` gives {got}: how much further from 50% each job is, in points. The exercise asks for "
                       "`True` or `False` per job: which comparison of the two distances gives that?",
                    nl="`{call}` geeft {got}: hoeveel verder van 50% elk beroep ligt, in punten. De oefening vraagt "
                       "`True` of `False` per beroep: welke vergelijking van de twee afstanden geeft dat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: how far `images` is from 50, without its sign, and the same for `real`.",
                      "nl": "Vervang de twee `...`: hoe ver `images` van 50 ligt, zonder het teken, en hetzelfde voor `real`."},
            "arguments": {"en": "The check calls `{call}`, with two arrays, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(images, real)`?",
                          "nl": "De check roept `{call}` aan, met twee arrays, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(images, real)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `skew_images` how far each share in `images` is from 50, without its sign, and `skew_real` the same for `real`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `skew_images` hoe ver elk aandeel in `images` van 50 ligt, zonder het teken, en `skew_real` hetzelfde voor `real`?"},
            "almost": {"en": "Right for the five jobs. But `{call}` gives {got}, and it should give {want}. Does your function use the `images` and `real` it gets?",
                       "nl": "Goed voor de vijf beroepen. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `images` en `real`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met de regel met `return`?"},
            "correct": {"en": "Right in all {n} cases. For judge, doctor, engineer and social worker the pictures are more one-sided than the statistics. Fast-food worker is not, though the gap is the largest, 40 points: the pictures put the majority on the other side. In the picture: the five jobs, with what your function says.",
                        "nl": "Goed in alle {n} gevallen. Bij rechter, arts, ingenieur en maatschappelijk werker zijn de beelden eenzijdiger dan de statistieken. Bij fastfoodmedewerker niet, al is het verschil het grootst, 40 punten: de beelden zetten de meerderheid aan de andere kant. In de afbeelding: de vijf beroepen, met wat je functie zegt."},
        },
    ),
    "similar": FunctionBox(
        name="similar",
        function="similarities",
        start=_S_START,
        solution=_S,
        visible=[(DIGIT, TRAIN)],
        hidden=[(OTHER, TRAIN), (_SMALL_DIGIT, _SMALL_TRAIN), (_SMALL_DIGIT, _LONG_TRAIN)],
        show=_show_sims,
        first=[_DOTS],
        picture=similar_picture,
        mistakes=[
            Mistake("shapes", error=_broadcast,
                    en="`{call}` stops: two arrays of different shapes meet. `dots` should hold one number per training "
                       "digit, and so should `lengths`. Does `dots` multiply `train` by `digit` with `@`, and does the "
                       "length of `train` use `axis=1`, one length per row?",
                    nl="`{call}` stopt: twee arrays met verschillende shapes komen samen. `dots` hoort één getal per "
                       "trainingscijfer te bevatten, en `lengths` ook. Vermenigvuldigt `dots` `train` met `digit` met "
                       "`@`, en gebruikt de lengte van `train` `axis=1`, één lengte per rij?"),
            Mistake("no-axis", wrong=_S_NO_AXIS,
                    en="`{call}` gives {got}, and it should give {want}: far below 1 even for a copy. "
                       "`np.linalg.norm(train)` is one length for the whole table, of all its numbers together. "
                       "Each row needs its own length: what does `axis=1` do?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: ver onder 1, zelfs bij een kopie. "
                       "`np.linalg.norm(train)` is één lengte voor de hele tabel, van alle getallen samen. Elke rij "
                       "heeft een eigen lengte nodig: wat doet `axis=1`?"),
            Mistake("digit-only", wrong=_S_DIGIT,
                    en="`{call}` gives {got}, and it should give {want}: your function divides by the length of "
                       "`digit` only. A cosine similarity divides by both lengths: which is missing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie deelt alleen door de lengte van "
                       "`digit`. Een cosine similarity deelt door beide lengtes: welke ontbreekt?"),
            Mistake("train-only", wrong=_S_TRAIN,
                    en="`{call}` gives {got}, and it should give {want}: your function divides by the lengths of the "
                       "rows of `train` only. A cosine similarity divides by both lengths: which is missing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie deelt alleen door de lengtes van de "
                       "rijen van `train`. Een cosine similarity deelt door beide lengtes: welke ontbreekt?"),
            Mistake("dots", wrong=_S_DOTS,
                    en="`{call}` gives {got}, and it should give {want}: those are the dot products themselves, which "
                       "grow with the ink of both digits. What do you divide them by, so that a copy gives 1?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de dot products zelf, en de dot products "
                       "groeien met de inkt van beide cijfers. Waardoor deel je de dot products, zodat een kopie 1 geeft?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the dot product of every row of `train` with `digit`, and the length of every row times the length of `digit`.",
                      "nl": "Vervang de twee `...`: het dot product van elke rij van `train` met `digit`, en de lengte van elke rij keer de lengte van `digit`."},
            "arguments": {"en": "The check calls `{call}`, with a digit and a table of digits, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(digit, train)`?",
                          "nl": "De check roept `{call}` aan, met een cijfer en een tabel met cijfers, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(digit, train)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `dots` the dot product of every row of `train` with `digit`, and `lengths` the length of every row times the length of `digit`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `dots` het dot product van elke rij van `train` met `digit`, en `lengths` de lengte van elke rij keer de lengte van `digit`?"},
            "almost": {"en": "Right for the drawn digit. But `{call}` gives {got}, and it should give {want}. Does your function use the `digit` and `train` it gets?",
                       "nl": "Goed voor het getrokken cijfer. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `digit` en `train`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met de regel met `return`?"},
            "correct": {"en": "Right in all {n} cases. One number per training digit, from 0 for no ink in common to 1 for the same pixels: the drawn digit reaches 1 with training digit 777, the 8 with copies. In the picture: the three training digits most like it.",
                        "nl": "Goed in alle {n} gevallen. Eén getal per trainingscijfer, van 0 bij geen gemeenschappelijke inkt tot 1 bij dezelfde pixels: het getrokken cijfer haalt 1 bij trainingscijfer 777, de 8 met kopieën. In de afbeelding: de drie trainingscijfers die er het meest op lijken."},
        },
    ),
    "copies": FunctionBox(
        name="copies",
        function="near_copies",
        start=_C_START,
        solution=_C,
        visible=[(DRAWN, TRAIN, LIMIT)],
        hidden=[(PLAIN, TRAIN, LIMIT), (FIRST_20, TRAIN, 0.8), (_EQUAL_DRAWN, _EQUAL_TRAIN, 0.5),
                (_TWICE_DRAWN, _TWICE_TRAIN, 0.9)],
        show=_show_rows,
        first=[_DOTS],
        picture=copies_picture,
        mistakes=[
            Mistake("mean", wrong=_C_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: your function compares the mean similarity, "
                       "over all 6,000 training digits, with `limit`. A near copy is like *one* training digit: which "
                       "similarity of `sims` should reach `limit`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt de gemiddelde similarity, "
                       "over alle 6.000 trainingscijfers, met `limit`. Een bijna-kopie lijkt op *één* trainingscijfer: "
                       "welke similarity van `sims` hoort `limit` te halen?"),
            Mistake("strict", wrong=_C_STRICT,
                    en="`{call}` gives {got}, and it should give {want}: there the digit is exactly 0.5 alike to a "
                       "training digit, and `limit` is 0.5. *At least* lets `limit` itself through: which comparison "
                       "does that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: daar lijkt het cijfer precies 0,5 op een "
                       "trainingscijfer, en `limit` is 0,5. *Minstens* laat `limit` zelf door: welke vergelijking doet "
                       "dat?"),
            Mistake("below", wrong=_C_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the drawn digits that are "
                       "*not* near copies. Which way round should the comparison with `limit` be?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de getrokken cijfers die *geen* "
                       "bijna-kopie zijn. Hoe hoort de vergelijking met `limit` om te staan?"),
            Mistake("argmin", wrong=_C_ARGMIN,
                    en="`{call}` gives {got}, and it should give {want}: `argmin` gives the row of the training digit "
                       "*least* like the drawn one. Which row has the highest similarity?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `argmin` geeft de rij van het trainingscijfer "
                       "dat het *minst* op het getrokken cijfer lijkt. Welke rij heeft de hoogste similarity?"),
            Mistake("similarity", wrong=_C_SIM,
                    en="`{call}` gives {got}: the similarities themselves. The exercise asks for the row of the "
                       "training digit that got copied: what gives the place of the highest value?",
                    nl="`{call}` geeft {got}: de similarities zelf. De oefening vraagt om de rij van het trainingscijfer "
                       "dat gekopieerd is: wat geeft de plaats van de hoogste waarde?"),
            Mistake("digits", matches=lambda got, text_: isinstance(got, list) and any(isinstance(x, np.ndarray) and x.ndim for x in got),
                    en="`{call}` gives {got}: the drawn digits themselves. The exercise asks for the row of the "
                       "training digit each one copies: what gives the place of the highest value of `sims`?",
                    nl="`{call}` geeft {got}: de getrokken cijfers zelf. De oefening vraagt om de rij van het "
                       "trainingscijfer dat elk cijfer kopieert: wat geeft de plaats van de hoogste waarde van `sims`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: whether the highest similarity in `sims` is at least `limit`, and the row where it is.",
                      "nl": "Vervang de twee `...`: of de hoogste similarity in `sims` minstens `limit` is, en de plaats van de hoogste similarity."},
            "arguments": {"en": "The check calls `{call}`, with drawn digits, training digits and a limit, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(drawn, train, limit)`?",
                          "nl": "De check roept `{call}` aan, met getrokken cijfers, trainingscijfers en een grens, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(drawn, train, limit)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the `if` ask whether the highest value of `sims` is at least `limit`, and does `append` get the row where that value is?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vraagt de `if` of de hoogste waarde van `sims` minstens `limit` is, en krijgt `append` de plaats van de hoogste waarde?"},
            "almost": {"en": "Right for the 200 drawn digits. But `{call}` gives {got}, and it should give {want}. Does your function use the `limit` it gets?",
                       "nl": "Goed voor de 200 getrokken cijfers. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `limit`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return copied`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return copied`?"},
            "correct": {"en": "Right in all {n} cases. Nine of the 200 drawn digits are training digit 777 again, the 8 that was in the training data 301 times; from the generator without copies, none of 50. In the picture: the training digits in your list.",
                        "nl": "Goed in alle {n} gevallen. Negen van de 200 getrokken cijfers zijn weer trainingscijfer 777, de 8 met 301 exemplaren in de training data; uit de generator zonder kopieën geen enkel van 50. In de afbeelding: de trainingscijfers in je lijst."},
        },
    ),
}

# The lesson is done when these are correct. "marks" is the choice question at the end.
REQUIRED = ["skew", "similar", "copies", "marks"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("skew", _O_START, "empty", None),
    ("skew", "", "empty", None),
    ("skew", _O, "correct", None),
    ("skew", _o("abs(images - 50)", "abs(real - 50)"), "correct", None),
    ("skew", _o("np.abs(50 - images)", "np.abs(50 - real)"), "correct", None),
    ("skew", _o("np.abs(images - 50)", "np.abs(real - 50)", "skew_real < skew_images"), "correct", None),
    ("skew", _O_NO_ABS, "wrong", "no-abs"),
    ("skew", _o("np.abs(images)", "np.abs(real)"), "wrong", "no-abs"),
    ("skew", _O_SAME, "wrong", "as-far"),
    ("skew", _O_LESS, "wrong", "less"),
    ("skew", _O_NUMBERS, "wrong", "numbers"),
    ("skew", _o("np.abs(images - 50)", "np.abs(images - 50)"), "wrong", None),
    ("skew", _o("np.abs(images - 50)", "np.abs(rael - 50)"), "error", None),
    ("skew", _O.replace("def more_one_sided(images, real):", "def more_one_sided(images):"), "error", "arguments"),
    ("skew", _O.replace("    return skew_images > skew_real\n", ""), "wrong", "no-return"),
    ("skew", _O.replace("    return skew_images > skew_real\n", "    print(skew_images > skew_real)\n"), "wrong", "prints"),
    ("skew", _o("np.abs(images - 50)", "..."), "wrong", "dots-left"),
    ("skew", "x = 1\n", "wrong", "no-function"),
    ("similar", _S_START, "empty", None),
    ("similar", "", "empty", None),
    ("similar", _S, "correct", None),
    ("similar", _s("np.dot(train, digit)", "np.linalg.norm(train, axis=1) * np.linalg.norm(digit)"), "correct", None),
    ("similar", _s("train @ digit", "np.sqrt((train ** 2).sum(axis=1)) * np.sqrt((digit ** 2).sum())"), "correct", None),
    ("similar", _s("train @ digit", "np.linalg.norm(train, axis=0) * np.linalg.norm(digit)"), "error", "shapes"),
    ("similar", _s("train * digit", "np.linalg.norm(train, axis=1) * np.linalg.norm(digit)"), "error", "shapes"),
    ("similar", _S_NO_AXIS, "wrong", "no-axis"),
    ("similar", _S_DIGIT, "wrong", "digit-only"),
    ("similar", _S_TRAIN, "wrong", "train-only"),
    ("similar", _S_DOTS, "wrong", "dots"),
    ("similar", _s("train @ digit", "np.linalg.norm(train, axis=1) * np.linalg.norm(digti)"), "error", None),
    ("similar", _S.replace("def similarities(digit, train):", "def similarities(digit):"), "error", "arguments"),
    ("similar", _S.replace("    return dots / lengths\n", ""), "wrong", "no-return"),
    ("similar", _S.replace("    return dots / lengths\n", "    print(dots / lengths)\n"), "wrong", "prints"),
    ("similar", _s("train @ digit", "..."), "wrong", "dots-left"),
    ("similar", "x = 1\n", "wrong", "no-function"),
    ("copies", _C_START, "empty", None),
    ("copies", "", "empty", None),
    ("copies", _C, "correct", None),
    ("copies", _c("np.max(sims) >= limit", "np.argmax(sims)"), "correct", None),
    ("copies", _c("limit <= sims.max()", "int(sims.argmax())"), "correct", None),
    ("copies", _C_MEAN, "wrong", "mean"),
    ("copies", _C_STRICT, "wrong", "strict"),
    ("copies", _C_BELOW, "wrong", "below"),
    ("copies", _C_ARGMIN, "wrong", "argmin"),
    ("copies", _C_SIM, "wrong", "similarity"),
    ("copies", _c("sims.max() >= limit", "digit"), "wrong", "digits"),
    ("copies", _c("sims.max() >= 0.95", "sims.argmax()"), "almost", None),
    ("copies", _c("sims.max() >= limit", "sims.argmax()").replace("    return copied\n", ""), "wrong", "no-return"),
    ("copies", _c("sims.max() >= limt", "sims.argmax()"), "error", None),
    ("copies", _C.replace("def near_copies(drawn, train, limit):", "def near_copies(drawn, train):"), "error", "arguments"),
    ("copies", _c("sims.max() >= limit", "..."), "wrong", "dots-left"),
    ("copies", "x = 1\n", "wrong", "no-function"),
]
