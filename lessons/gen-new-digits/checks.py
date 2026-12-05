# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-new-digits: a generative model of handwritten digits made of counts. The 6,000 training
digits of the course's QMNIST sample (data/qmnist-small.npz) as ink or no ink; the share of them with ink at each pixel
(P); 50 groups found by k-means, with the probabilities of ink of each group (PROBS, the means of its digits, which are
its centroids) and the share of the digits in each group (SHARES); a digit drawn with one weighted coin per pixel
(draw), a digit drawn from a group (draw_from_groups), and the nearest training digit (nearest), which tells a new
digit from a copy. And the pictures: a slider over the number of groups, from 1 to 6,000, and the learner's digits."""
import base64
import html
import io

import numpy as np

from everything_ai import check, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gen-new-digits"
LANGS = ("en", "nl")

DATA = "data/qmnist-small.npz"   # see data/README.md
THRESHOLD = 127                  # a pixel above it is ink
PIXELS = 784                     # 28 by 28
K = 50                           # the groups of the worked example and the exercises
KS = [1, 10, 50, 200, 6000]      # the stops of the slider; 6,000 groups is one group per training digit
SEEDS = list(range(5))           # the seeds of the digits in the pictures
MANY = 200                       # the drawn digits, seeds 0 to 199, behind the averages of the slider


# ======== the data, the groups and the course's own versions ===========================================================

def _load():
    with np.load(paths.ROOT / DATA) as d:
        return d["train_images"] > THRESHOLD, d["test_images"] > THRESHOLD, d["train_labels"].copy()


def data():
    """The 6,000 training digits and the 1,000 test digits as ink or no ink, and the digit each training image shows."""
    return check.kept((LESSON, "data"), _load)


def _groups(k: int):
    ink = data()[0]
    if k == len(ink):   # one group per training digit: its probabilities are its own pixels, 0 or 1
        return ink.astype(float), np.full(k, 1 / k), np.arange(k)
    from sklearn.cluster import KMeans
    km = KMeans(n_clusters=k, n_init=1, random_state=0).fit(ink)
    labels = km.labels_
    probs = np.array([ink[labels == j].mean(axis=0) for j in range(k)])
    shares = np.array([np.mean(labels == j) for j in range(k)])
    return probs, shares, labels


def groups(k: int):
    """k groups of the training digits by k-means, as in the worked example: the probabilities of ink of each group,
    one row per group, the share of the digits in each group, and the group of each digit."""
    return check.kept((LESSON, "groups", k), lambda: _groups(k))


def draw(p, seed):
    rng = np.random.default_rng(seed)
    digit = rng.random(784) < p
    return digit


def draw_from_groups(probs, shares, seed):
    rng = np.random.default_rng(seed)
    j = rng.choice(len(shares), p=shares)
    digit = rng.random(784) < probs[j]
    return digit


def group_of(shares, seed) -> int:
    """The group that draw_from_groups draws with this seed."""
    return int(np.random.default_rng(seed).choice(len(shares), p=shares))


def nearest(digit, ink):
    diffs = (ink != digit).sum(axis=1)
    i = np.argmin(diffs)
    return i, diffs[i]


def _ink_floats():
    ink = data()[0].astype(np.float32)
    return ink, ink.sum(axis=1)


def nearest_many(digits):
    """nearest() for many digits at once: the row of the nearest training digit of each, and how many pixels differ,
    with a matrix product (the pixels two pictures share count twice in a sum of both, once in a product). In float32,
    which counts whole numbers up to 784 exactly, and fast."""
    ink, sums = check.kept((LESSON, "ink-floats"), _ink_floats)
    d = np.asarray(digits).astype(np.float32)
    diffs = np.rint(d.sum(axis=1)[:, None] + sums[None, :] - 2 * d @ ink.T).astype(np.int64)
    return diffs.argmin(axis=1), diffs.min(axis=1)


def _drawn(k: int, seeds) -> np.ndarray:
    probs, shares, _ = groups(k)
    return np.array([draw_from_groups(probs, shares, s) for s in seeds])


def _spread(k: int) -> dict:
    found, diffs = nearest_many(_drawn(k, range(MANY)))
    return {"mean": float(diffs.mean()), "copies": int((diffs == 0).sum()), "min": int(diffs.min())}


def spread(k: int) -> dict:
    """For MANY digits drawn from k groups: how many pixels differ from the nearest training digit on average, how
    many are copies, and the fewest."""
    return check.kept((LESSON, "spread", k), lambda: _spread(k))


def _facts() -> dict:
    ink, test, labels = data()
    p = ink.mean(axis=0)
    probs, shares, labs = groups(K)
    main = [np.bincount(labels[labs == j], minlength=10) for j in range(K)]
    j0 = group_of(shares, 0)
    found, diffs = nearest_many(_drawn(K, SEEDS))
    return {
        "n": len(ink), "share": float(ink.mean()), "ink": float(ink.sum(axis=1).mean()), "fewest": int(ink.sum(axis=1).min()),
        "p_max": float(p.max()), "p_at": int(p.argmax()), "never": int((p == 0).sum()),
        "test": float(nearest_many(test)[1].mean()),
        "size_min": int(round(shares.min() * len(ink))), "size_max": int(round(shares.max() * len(ink))),
        "share_min": float(shares.min()), "share_max": float(shares.max()),
        "purity": float(np.mean([m.max() / m.sum() for m in main])),
        "digits": [int(x) for x in np.bincount([int(m.argmax()) for m in main], minlength=10)],
        "group0": j0, "group0_size": int((labs == j0).sum()), "group0_digit": int(main[j0].argmax()),
        "group0_same": int(main[j0].max()),
        "drawn0": (int(found[0]), int(diffs[0])), "seen": [int(x) for x in diffs],
        "greedy": len({row.tobytes() for row in probs > 0.5}),
    }


def facts() -> dict:
    """The numbers the lesson names, worked out from the data."""
    return check.kept((LESSON, "facts"), _facts)


class _Named(np.ndarray):
    """An array a check message calls by its name, as the lesson writes it, such as `C.P`. The learner's code gets a
    plain copy."""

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


_INK, _TEST, _ = data()
_PROBS, _SHARES, _ = groups(K)
INK = _named(_INK, "C.INK")
TEST = _named(_TEST, "C.TEST")
P = _named(_INK.mean(axis=0), "C.P")
PROBS = _named(_PROBS, "C.PROBS")
SHARES = _named(_SHARES, "C.SHARES")
DRAWN = _named(draw_from_groups(_PROBS, _SHARES, 0), "C.DRAWN")
# three made-up groups for the checks: all ink in the top half, all ink in the bottom half, and half a chance everywhere
_TOP = np.zeros(PIXELS)
_TOP[:PIXELS // 2] = 1
THREE = _named(np.array([_TOP, 1 - _TOP, np.full(PIXELS, 0.5)]), "C.THREE")
THREE_SHARES = _named(np.array([0.1, 0.3, 0.6]), "C.THREE_SHARES")


# ======== the pictures =================================================================================================

SIZE = 56    # a digit of 28 by 28 pixels, drawn twice as large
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
    """A digit or the probabilities of a group as a PNG of 28 by 28 pixels, white for ink."""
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
            line = "var(--ea-loss)" if wrong and wrong[c] else "var(--ea-line)"
            width = 2 if wrong and wrong[c] else 1
            parts.append(f'<image x="{x}" y="{top}" width="{SIZE}" height="{SIZE}" href="{_png(px)}" '
                         f'style="image-rendering:pixelated"/>'
                         f'<rect x="{x}" y="{top}" width="{SIZE}" height="{SIZE}" '
                         f'style="fill:none;stroke:{line};stroke-width:{width}"/>')
        y = top + SIZE
        if notes and any(n is not None for n in notes):
            for c, n in enumerate(notes):
                if n is None:
                    continue
                ink = "var(--ea-loss-text)" if wrong and wrong[c] else "var(--ea-ink)"
                parts.append(f'<text x="{c * (SIZE + GAP) + SIZE / 2}" y="{y + 15}" '
                             f'style="font-size:12px;fill:{ink};text-anchor:middle;font-variant-numeric:tabular-nums">'
                             f'{html.escape(str(n))}</text>')
            y += 20
        y += 10
    height = y - 6
    return (f'<svg viewBox="0 0 {WIDTH} {height}" role="img" style="width:100%;max-width:{WIDTH}px;height:auto;'
            f'font-family:var(--ea-font-ui)"><title>{html.escape(alt)}</title>{"".join(parts)}</svg>')


EXPLORE_TEXT = {
    "en": {
        "probs": "The probabilities of ink of its group",
        "probs-one": "Its group: one training digit",
        "drawn": "Drawn: one coin per pixel",
        "nearest": "The nearest training digit; pixels that differ",
        "alt": "Three rows of five digits for {k} groups: the probabilities of ink of the group each digit is drawn "
               "from, in gray where only some of its digits have ink; the drawn digits; and the nearest of the 6,000 "
               "training digits to each, with {diffs} pixels that differ.",
        1: "**1 group**: every digit is drawn with the same 784 probabilities, so you get speckled blobs that no one "
           "could read. Of {n} drawn digits, {d} pixels on average differ from the nearest training digit: new, but "
           "no digits.",
        10: "**10 groups**: here and there a shape you can read, such as a 1 or a 0, but many blobs still mix two digits. Of "
            "{n} drawn digits, {d} pixels on average differ from the nearest training digit.",
        50: "**50 groups**: most drawn digits can be read, with speckles around and inside the stroke. Of {n} drawn "
            "digits, {d} pixels on average differ from the nearest training digit, and none is a copy.",
        200: "**200 groups** of about 30 digits each: sharper digits. Of {n} drawn digits, {d} pixels on average "
             "differ from the nearest training digit, and still none is a copy.",
        6000: "**6,000 groups**, one per training digit: every probability is 0 or 1, so every drawn digit is a "
              "training digit, 0 pixels away. The model knows its 6,000 digits by heart and draws nothing new.",
    },
    "nl": {
        "probs": "De kansen op inkt van de groep",
        "probs-one": "De groep: één trainingscijfer",
        "drawn": "Getrokken: één munt per pixel",
        "nearest": "Het dichtstbijzijnde trainingscijfer; pixels die verschillen",
        "alt": "Drie rijen van vijf cijfers voor {k} groepen: de kansen op inkt van de groep waaruit elk cijfer "
               "getrokken is, grijs waar slechts een deel van de cijfers inkt heeft; de getrokken cijfers; en bij elk het "
               "dichtstbijzijnde van de 6.000 trainingscijfers, met {diffs} pixels verschil.",
        1: "**1 groep**: elk cijfer wordt getrokken met dezelfde 784 kansen, en je krijgt onleesbare gespikkelde "
           "vlekken. Bij {n} getrokken cijfers verschillen gemiddeld {d} pixels van het dichtstbijzijnde "
           "trainingscijfer: nieuw, maar geen cijfers.",
        10: "**10 groepen**: hier en daar een leesbare vorm, zoals een 1 of een 0, maar veel vlekken mengen nog "
            "twee cijfers. Bij {n} getrokken cijfers verschillen gemiddeld {d} pixels van het dichtstbijzijnde "
            "trainingscijfer.",
        50: "**50 groepen**: de meeste getrokken cijfers zijn te lezen, met spikkels rond en in de lijn. Bij {n} "
            "getrokken cijfers verschillen gemiddeld {d} pixels van het dichtstbijzijnde trainingscijfer, en geen "
            "enkel cijfer is een kopie.",
        200: "**200 groepen** van zo'n 30 cijfers: scherpere cijfers. Bij {n} getrokken cijfers verschillen "
             "gemiddeld {d} pixels van het dichtstbijzijnde trainingscijfer, en nog altijd is geen enkel cijfer een "
             "kopie.",
        6000: "**6.000 groepen**, één per trainingscijfer: elke kans is 0 of 1, en elk getrokken cijfer is een "
              "trainingscijfer, met 0 pixels verschil. Het model kent de 6.000 cijfers uit het hoofd en trekt niets "
              "nieuws.",
    },
}


def _and(items: list, lang: str) -> str:
    word = " en " if lang == "nl" else " and "
    return ", ".join(items[:-1]) + word + items[-1] if len(items) > 1 else "".join(items)


def explore_frame(k: int, lang: str) -> tuple[str, str]:
    """The slider: five digits drawn from k groups, with the probabilities of their groups above them and the nearest
    training digit under them, and what MANY drawn digits say about new and copied."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    k = int(k)
    probs, shares, _ = groups(k)
    digits = _drawn(k, SEEDS)
    found, diffs = nearest_many(digits)
    ink = data()[0]
    rows = [(w["probs-one"] if k == len(ink) else w["probs"], [probs[group_of(shares, s)] for s in SEEDS], None, None),
            (w["drawn"], list(digits), None, None),
            (w["nearest"], [ink[i] for i in found], [number(d, lang) for d in diffs], None)]
    alt = w["alt"].format(k=number(k, lang), diffs=_and([number(d, lang) for d in diffs], lang))
    s = spread(k)
    said = w[k].format(n=MANY, d=number(s["mean"], lang))
    return digits_svg(rows, alt), said


# --- under the checks ---------------------------------------------------------------------------------------------------

YOURS_TEXT = {
    "en": {
        "draw": {"title": "Your drawn digits",
                 "intro": "`draw(C.P, seed)` for the seeds 0 to 4, with the number of ink pixels under each:",
                 "mine": "Yours", "right": "The right ones",
                 "none": "Your `draw` does not give 784 times `True` or `False` for every seed yet: the digits appear "
                         "when it does.",
                 "ok": "Speckled blobs, each with about as many ink pixels as a real digit, {ink} on average, but without a "
                       "shape: every coin is flipped on its own.",
                 "off": "For seed {seed}, your digit differs from the right one in {n} pixels.",
                 "alt": "Five digits drawn by your draw function for the seeds 0 to 4, with the number of ink pixels "
                        "of each: {counts}."},
        "groups": {"title": "Your digits, drawn from the groups",
                   "intro": "`draw_from_groups(C.PROBS, C.SHARES, seed)` for the seeds 0 to 4:",
                   "group": "The probabilities of the group each seed draws",
                   "mine": "Yours", "right": "The right ones",
                   "none": "Your `draw_from_groups` does not give 784 times `True` or `False` for every seed yet: the "
                           "digits appear when it does.",
                   "ok": "Digits you can read: each drawn with the probabilities of its group, with speckles of its "
                         "own.",
                   "off": "For seed {seed}, your digit differs from the right one in {n} pixels.",
                   "alt": "Above, the probabilities of ink of the group each of the seeds 0 to 4 draws; below, the "
                          "digits your draw_from_groups draws for them."},
        "nearest": {"title": "New, or a copy?",
                    "intro": "Five digits drawn from the 50 groups, and under each the training digit your `nearest` "
                             "finds, with how many pixels differ:",
                    "drawn": "Drawn from the 50 groups, seeds 0 to 4",
                    "mine": "Found by your nearest", "right": "The nearest one",
                    "none": "Your `nearest` does not give the row of a training digit and a number of pixels for every "
                            "digit yet: the picture appears when it does.",
                    "ok": "None is a copy: from {low} to {high} pixels differ from the nearest of the 6,000 training "
                          "digits.",
                    "off": "For the digit of seed {seed}, your `nearest` finds row {got}, and the nearest is row {want}.",
                    "alt": "Five drawn digits, and under each the training digit your nearest function finds, with "
                           "{counts} pixels that differ."},
    },
    "nl": {
        "draw": {"title": "Je getrokken cijfers",
                 "intro": "`draw(C.P, seed)` voor de seeds 0 tot en met 4, met onder elk het aantal pixels met inkt:",
                 "mine": "Van jou", "right": "Zo hoort het",
                 "none": "Je `draw` geeft nog niet voor elke seed 784 keer `True` of `False`: de cijfers verschijnen "
                         "zodra dat zo is.",
                 "ok": "Gespikkelde vlekken, elk met ongeveer evenveel pixels met inkt als een echt cijfer, gemiddeld "
                       "{ink}, maar zonder vorm: elke munt wordt los van de andere opgegooid.",
                 "off": "Bij seed {seed} verschilt je cijfer {n} pixels van het goede.",
                 "alt": "Vijf cijfers, getrokken door je functie draw voor de seeds 0 tot en met 4, met het aantal "
                        "pixels met inkt van elk: {counts}."},
        "groups": {"title": "Je cijfers, getrokken uit de groepen",
                   "intro": "`draw_from_groups(C.PROBS, C.SHARES, seed)` voor de seeds 0 tot en met 4:",
                   "group": "De kansen van de groep die elke seed trekt",
                   "mine": "Van jou", "right": "Zo hoort het",
                   "none": "Je `draw_from_groups` geeft nog niet voor elke seed 784 keer `True` of `False`: de cijfers "
                           "verschijnen zodra dat zo is.",
                   "ok": "Leesbare cijfers: elk getrokken met de kansen van de eigen groep, met eigen spikkels.",
                   "off": "Bij seed {seed} verschilt je cijfer {n} pixels van het goede.",
                   "alt": "Bovenaan de kansen op inkt van de groep die elk van de seeds 0 tot en met 4 trekt; onderaan de "
                          "cijfers die je draw_from_groups daarbij trekt."},
        "nearest": {"title": "Nieuw, of een kopie?",
                    "intro": "Vijf cijfers, getrokken uit de 50 groepen, en onder elk het trainingscijfer dat je "
                             "`nearest` vindt, met het aantal pixels dat verschilt:",
                    "drawn": "Getrokken uit de 50 groepen, seeds 0 tot en met 4",
                    "mine": "Gevonden door je nearest", "right": "Het dichtstbijzijnde",
                    "none": "Je `nearest` geeft nog niet voor elk cijfer de rij van een trainingscijfer en een aantal "
                            "pixels: de afbeelding verschijnt zodra dat zo is.",
                    "ok": "Geen enkel cijfer is een kopie: {low} tot {high} pixels verschillen van het dichtstbijzijnde "
                          "van de 6.000 trainingscijfers.",
                    "off": "Bij het cijfer van seed {seed} vindt je `nearest` rij {got}, en het dichtstbijzijnde is "
                           "rij {want}.",
                    "alt": "Vijf getrokken cijfers, en onder elk het trainingscijfer dat je functie nearest vindt, met "
                           "{counts} pixels verschil."},
    },
}

PICTURE_SECONDS = 3   # what the learner's function gets for each call of a picture


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _digit(v):
    """v as an array of 784 zeros and ones, or None."""
    try:
        a = np.asarray(v)
    except Exception:   # noqa: BLE001
        return None
    if a.dtype.kind not in "biuf" or a.shape != (PIXELS,):
        return None
    a = a.astype(float)
    return a if bool(np.isin(a, (0.0, 1.0)).all()) else None


def _row_and_count(v):
    """v as (row, number of pixels), two whole numbers, or None."""
    if not isinstance(v, (tuple, list)) or len(v) != 2:
        return None
    out = []
    for x in v:
        if isinstance(x, (bool, np.bool_)):
            return None
        try:
            f = float(x)
        except (TypeError, ValueError):
            return None
        if not f.is_integer():
            return None
        out.append(int(f))
    return tuple(out)


def _calls(fn, args_of, pick):
    """fn on the arguments of each seed, through pick; None as soon as one fails."""
    out = []
    for s in SEEDS:
        try:
            got = check.with_time_limit(lambda: fn(*args_of(s)), PICTURE_SECONDS)
        except Exception:   # noqa: BLE001   the check above says what went wrong
            return None
        got = pick(got)
        if got is None:
            return None
        out.append(got)
    return out


def _figure(w: dict, rows: list, said: str, bad: bool, alt: str) -> str:
    body = _note(w["intro"]) + digits_svg(rows, alt) + _note(said, _LOSS_UI if bad else _UI)
    return yours.figure(w["title"], body, alt=w["title"])


def draw_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["draw"]
    fn = _fn(seen)
    mine = _calls(fn, lambda s: (np.array(P), s), _digit) if fn is not None else None
    if mine is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [draw(np.array(P), s).astype(float) for s in SEEDS]
    wrong = [bool((m != r).any()) for m, r in zip(mine, want)]
    counts = [number(m.sum(), lang) for m in mine]
    rows = [(w["mine"], mine, counts, wrong)]
    if any(wrong):
        rows.append((w["right"], want, [number(r.sum(), lang) for r in want], None))
        s = wrong.index(True)
        said = w["off"].format(seed=s, n=number((mine[s] != want[s]).sum(), lang))
    else:
        said = w["ok"].format(ink=number(facts()["ink"], lang))
    return _figure(w, rows, said, any(wrong), w["alt"].format(counts=_and(counts, lang)))


def groups_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["groups"]
    fn = _fn(seen)
    mine = _calls(fn, lambda s: (np.array(PROBS), np.array(SHARES), s), _digit) if fn is not None else None
    if mine is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    probs, shares = np.array(PROBS), np.array(SHARES)
    want = [draw_from_groups(probs, shares, s).astype(float) for s in SEEDS]
    wrong = [bool((m != r).any()) for m, r in zip(mine, want)]
    rows = [(w["group"], [probs[group_of(shares, s)] for s in SEEDS], None, None), (w["mine"], mine, None, wrong)]
    if any(wrong):
        rows.append((w["right"], want, None, None))
        s = wrong.index(True)
        said = w["off"].format(seed=s, n=number((mine[s] != want[s]).sum(), lang))
    else:
        said = w["ok"]
    return _figure(w, rows, said, any(wrong), w["alt"])


def nearest_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["nearest"]
    fn = _fn(seen)
    digits = _drawn(K, SEEDS)
    ink = data()[0]

    def pick(v):
        got = _row_and_count(v)
        return got if got is not None and 0 <= got[0] < len(ink) else None
    mine = _calls(fn, lambda s: (digits[s].copy(), ink.copy()), pick) if fn is not None else None
    if mine is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    found, diffs = nearest_many(digits)
    wrong = [(m[0], m[1]) != (int(i), int(d)) for m, i, d in zip(mine, found, diffs)]
    counts = [number(m[1], lang) for m in mine]
    rows = [(w["drawn"], list(digits), None, None), (w["mine"], [ink[m[0]] for m in mine], counts, wrong)]
    if any(wrong):
        rows.append((w["right"], [ink[i] for i in found], [number(d, lang) for d in diffs], None))
        s = wrong.index(True)
        said = w["off"].format(seed=s, got=number(mine[s][0], lang), want=number(found[s], lang))
    else:
        said = w["ok"].format(low=number(diffs.min(), lang), high=number(diffs.max(), lang))
    return _figure(w, rows, said, any(wrong), w["alt"].format(counts=_and(counts, lang)))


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


def _global_random(got, text_) -> bool:
    return "np.random.random(" in text_ or "np.random.rand(" in text_ or "np.random.choice(" in text_


_GLOBAL = Mistake("global-random", matches=_global_random,
                  en="Your code draws with `np.random`, which ignores the seed: the same seed then gives another "
                     "digit every time. Can you draw with `rng`, the generator the function made with the seed?",
                  nl="Je code trekt met `np.random`, en dat negeert de seed: dezelfde seed geeft dan elke keer een "
                     "ander cijfer. Kun je trekken met `rng`, de generator van de functie, gemaakt met de seed?")

def _binomial(got, text_) -> bool:
    return "binomial(" in text_


_BINOMIAL = Mistake("binomial", matches=_binomial,
                    en="`rng.binomial(1, p)` flips a weighted coin per pixel too, and as a model that is right. But it "
                       "uses the random numbers differently from `rng.random(784) < p`, so the same seed gives "
                       "another digit, and the check compares digits. Can you write it with `rng.random(784) < p`?",
                    nl="`rng.binomial(1, p)` gooit ook per pixel een gewogen munt op, en als model klopt dat. Maar "
                       "het gebruikt de willekeurige getallen anders dan `rng.random(784) < p`, en dezelfde seed geeft "
                       "dan een ander cijfer, terwijl de check cijfers vergelijkt. Kun je `rng.random(784) < p` "
                       "schrijven?")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then begins with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


def _same_digit(a, b) -> bool:
    x, y = _digit(a), _digit(b)
    if x is None or y is None:
        return x is None and y is None and check.same_value(a, b)
    return bool((x == y).all())


def _show_digit(v):
    d = _digit(v)
    if d is None:
        try:
            a = np.asarray(v)
            shape = f"`{a.shape}`" if a.ndim else None
        except Exception:   # noqa: BLE001
            shape = None
        if shape is None:
            text_ = check._as_value(v)
            return text_ if text_.startswith("`") else f"`{text_}`"
        return {"en": f"an array of shape {shape} that is not a row of 784 times `True` or `False`",
                "nl": f"een array met shape {shape} die geen rij van 784 keer `True` of `False` is"}
    n = int(d.sum())
    return {"en": f"a digit with {n} ink pixel{'' if n == 1 else 's'}", "nl": f"een cijfer met {n} pixel{'' if n == 1 else 's'} inkt"}


def _same_pair(a, b) -> bool:
    x, y = _row_and_count(a), _row_and_count(b)
    if x is not None and y is not None:
        return x == y
    return x is None and y is None and check.same_value(a, b)


def _show_pair(v):
    x = _row_and_count(v)
    if x is not None:
        return f"`({x[0]}, {x[1]})`"
    text_ = check._as_value(v)
    return text_ if text_.startswith("`") else f"`{text_}`"


# exercise 1: draw
_D_HEAD = ("import numpy as np\n\n\n"
           "def draw(p, seed):\n"
           "    rng = np.random.default_rng(seed)\n")
_D_END = "    return digit\n"


def _d(expression: str) -> str:
    return _D_HEAD + f"    digit = {expression}\n" + _D_END


_D_START = _d("...")
_D = _d("rng.random(784) < p")
_D_ABOVE = _d("rng.random(784) > p")
_D_ONE = _d("rng.random() < p")
_D_PROBS = _d("p")
_D_HALF = _d("rng.random(784) < 0.5")

# exercise 2: draw_from_groups
_G_HEAD = ("import numpy as np\n\n\n"
           "def draw_from_groups(probs, shares, seed):\n"
           "    rng = np.random.default_rng(seed)\n")
_G_END = ("    digit = rng.random(784) < probs[j]\n"
          "    return digit\n")


def _g(expression: str) -> str:
    return _G_HEAD + f"    j = {expression}\n" + _G_END


_G_START = _g("...")
_G = _g("rng.choice(len(shares), p=shares)")
_G_EVEN = _g("rng.choice(len(shares))")
_G_INTEGERS = _g("rng.integers(0, len(shares))")
_G_FIFTY = _g("rng.choice(50, p=shares)")

# exercise 3: nearest
_N_HEAD = "import numpy as np\n\n\ndef nearest(digit, ink):\n"
_N_END = "    return i, diffs[i]\n"


def _n(diffs: str, i: str) -> str:
    return _N_HEAD + f"    diffs = {diffs}\n" + f"    i = {i}\n" + _N_END


_N_START = _n("...", "...")
_N = _n("(ink != digit).sum(axis=1)", "np.argmin(diffs)")
_N_SAME = _n("(ink == digit).sum(axis=1)", "np.argmin(diffs)")
_N_FAR = _n("(ink != digit).sum(axis=1)", "np.argmax(diffs)")
_N_NORM = _n("np.linalg.norm(ink.astype(float) - digit, axis=1)", "np.argmin(diffs)")
_N_AXIS = _n("(ink != digit).sum(axis=0)", "np.argmin(diffs)")

_SMALL_DIGIT = _named(np.array([True, False, True, True]))
_SMALL_INK = _named(np.array([[False, False, False, False], [True, True, False, False], [True, False, True, False]]))
_BLANK = _named(np.zeros(PIXELS, dtype=bool), "np.zeros(784, dtype=bool)")
_HALF = _named(np.full(PIXELS, 0.5), "np.full(784, 0.5)")
_NONE = _named(np.zeros(PIXELS), "np.zeros(784)")
_ALL = _named(np.ones(PIXELS), "np.ones(784)")
_GROUP = _named(np.array(_PROBS[29]), "C.PROBS[29]")
_INK42 = _named(np.array(_INK[42]), "C.INK[42]")
_TEST0 = _named(np.array(_TEST[0]), "C.TEST[0]")


def _boolean_minus(e: BaseException) -> bool:
    return isinstance(e, TypeError) and "boolean subtract" in str(e)


EXERCISES = {
    "draw": FunctionBox(
        name="draw",
        function="draw",
        start=_D_START,
        solution=_D,
        visible=[(P, 0)],
        hidden=[(P, 1), (P, 2), (_HALF, 3), (_NONE, 4), (_ALL, 5), (_GROUP, 6)],
        compare=_same_digit,
        show=_show_digit,
        first=[_DOTS],
        picture=draw_picture,
        mistakes=[
            _GLOBAL,
            _BINOMIAL,
            Mistake("above", wrong=_D_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: your digit has ink where the random number is "
                       "*above* the probability, so a pixel with probability 0.1 gets ink 90% of the time. Which way "
                       "round should the comparison be?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je cijfer heeft inkt waar het willekeurige getal "
                       "*boven* de kans ligt, zodat een pixel met kans 0,1 in 90% van de keren inkt krijgt. Hoe hoort de "
                       "vergelijking om te staan?"),
            Mistake("one-number", wrong=_D_ONE,
                    en="`{call}` gives {got}, and it should give {want}. `rng.random()` without a number gives one "
                       "random number, and every pixel is compared with that same number: with a probability of 0.5 "
                       "everywhere, all 784 pixels get ink or none does. How do you get one random number per pixel?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. `rng.random()` zonder getal geeft één "
                       "willekeurig getal, en elke pixel wordt met datzelfde getal vergeleken: met overal kans 0,5 "
                       "krijgen alle 784 pixels inkt of geen enkele. Hoe krijg je één willekeurig getal per pixel?"),
            Mistake("probs", wrong=_D_PROBS,
                    en="`{call}` gives {got}, and it should give {want}: your digit is the probabilities themselves, "
                       "the same for every seed. A coin is still missing: compare `p` with random numbers.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je cijfer is de kansen zelf, voor elke seed "
                       "hetzelfde. Er ontbreekt nog een munt: vergelijk `p` met willekeurige getallen."),
            Mistake("half", wrong=_D_HALF,
                    en="`{call}` gives {got}, and it should give {want}: every pixel gets ink half of the time, at the "
                       "edge as often as in the middle. Does your comparison use `p`, the probability of each pixel?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke pixel krijgt de helft van de keren inkt, "
                       "aan de rand even vaak als in het midden. Gebruikt je vergelijking `p`, de kans van elke pixel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with 784 weighted coins: `True` where a random number from 0 to 1 is below the probability of that pixel.",
                      "nl": "Vervang de `...` door 784 gewogen munten: `True` waar een willekeurig getal van 0 tot 1 onder de kans van de pixel ligt."},
            "arguments": {"en": "The check calls `{call}`, with the probabilities and a seed, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(p, seed)`?",
                          "nl": "De check roept `{call}` aan, met de kansen en een seed, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(p, seed)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `digit` compare 784 random numbers from `rng` with `p`, with `<`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijkt `digit` 784 willekeurige getallen van `rng` met `p`, met `<`?"},
            "almost": {"en": "Right for seed 0. But `{call}` gives {got}, and it should give {want}. Does your function use the `p` and the `seed` it gets?",
                       "nl": "Goed voor seed 0. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `p` en de `seed` die de functie krijgt?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return digit`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return digit`?"},
            "correct": {"en": "Right in all {n} cases. With a probability of 0.5 everywhere about half of the pixels get ink, with 0 none and with 1 all. In the picture: do your digits look like digits?",
                        "nl": "Goed in alle {n} gevallen. Met overal kans 0,5 krijgt ongeveer de helft van de pixels inkt, met 0 geen enkele en met 1 alle. In de afbeelding: lijken je cijfers op cijfers?"},
        },
    ),
    "groups": FunctionBox(
        name="groups",
        function="draw_from_groups",
        start=_G_START,
        solution=_G,
        visible=[(PROBS, SHARES, 0)],
        hidden=[(PROBS, SHARES, 1), (PROBS, SHARES, 2), (PROBS, SHARES, 3), (THREE, THREE_SHARES, 2),
                (THREE, THREE_SHARES, 3), (THREE, THREE_SHARES, 4), (THREE, THREE_SHARES, 5)],
        compare=_same_digit,
        show=_show_digit,
        first=[_DOTS],
        picture=groups_picture,
        mistakes=[
            _GLOBAL,
            Mistake("even", wrong=_G_EVEN,
                    en="`{call}` gives {got}, and it should give {want}: `rng.choice` without `p=`, like "
                       "`rng.integers`, gives every group the same chance, a group of 57 digits as often as one of "
                       "207. How do you draw with `shares` as the probabilities?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `rng.choice` zonder `p=` geeft elke groep "
                       "dezelfde kans, net als `rng.integers`, en een groep van 57 cijfers komt even vaak als een groep "
                       "van 207. Hoe trek je met `shares` als de kansen?"),
            Mistake("fifty", syntax=r"rng\.choice\(\s*50\s*,",
                    en="`{line}`: 50 is right for the groups of the worked example, but the check also gives your "
                       "function `C.THREE`, three made-up groups. Can you count the groups your function gets, with "
                       "`len(shares)`?",
                    nl="`{line}`: 50 klopt voor de groepen van het uitgewerkte voorbeeld. De check geeft je functie "
                       "ook `C.THREE`, drie verzonnen groepen. Kun je met `len(shares)` "
                       "tellen hoeveel groepen je functie krijgt?"),
            Mistake("shares-only", syntax=r"rng\.choice\(\s*shares\s*[,)]",
                    en="`{line}`: `rng.choice(shares)` draws one of the shares themselves, a number such as 0.0237, "
                       "and not the number of a group. How many groups are there, and how do you give `shares` as the "
                       "probabilities?",
                    nl="`{line}`: `rng.choice(shares)` trekt een van de aandelen zelf, een getal zoals 0,0237, en niet "
                       "het nummer van een groep. Hoeveel groepen zijn er, en hoe geef je `shares` als de kansen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the number of a group, drawn with `shares` as the probabilities.",
                      "nl": "Vervang de `...` door het nummer van een groep, getrokken met `shares` als de kansen."},
            "arguments": {"en": "The check calls `{call}`, with the probabilities of the groups, their shares and a seed, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(probs, shares, seed)`?",
                          "nl": "De check roept `{call}` aan, met de kansen van de groepen, de aandelen en een seed, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(probs, shares, seed)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `j` come from `rng.choice`, with as many numbers as there are groups and `p=shares`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Komt `j` uit `rng.choice`, met evenveel getallen als er groepen zijn en `p=shares`?"},
            "almost": {"en": "Right for seed 0 with the 50 groups. But `{call}` gives {got}, and it should give {want}. Does your function use the `shares` and the `seed` it gets, with `len(shares)` groups?",
                       "nl": "Goed voor seed 0 met de 50 groepen. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `shares` en `seed`, met `len(shares)` groepen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return digit`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return digit`?"},
            "correct": {"en": "Right in all {n} cases. Seed 0 draws group 29, 142 digits that are almost all 2s, and the coins of that group make a new 2. In the picture: which digits do the five seeds draw?",
                        "nl": "Goed in alle {n} gevallen. Seed 0 trekt groep 29, 142 cijfers die bijna allemaal een 2 zijn, en de munten van groep 29 maken een nieuwe 2. In de afbeelding: welke cijfers trekken de vijf seeds?"},
        },
    ),
    "nearest": FunctionBox(
        name="nearest",
        function="nearest",
        start=_N_START,
        solution=_N,
        visible=[(DRAWN, INK)],
        hidden=[(_INK42, INK), (_BLANK, INK), (_TEST0, INK), (_SMALL_DIGIT, _SMALL_INK)],
        compare=_same_pair,
        show=_show_pair,
        first=[_DOTS],
        picture=nearest_picture,
        mistakes=[
            Mistake("boolean-minus", error=_boolean_minus,
                    en="With `{call}`, NumPy stops: it does not subtract `True` and `False`. To find the pixels where "
                       "two pictures differ, compare them: which comparison is `True` where they differ?",
                    nl="Met `{call}` stopt NumPy: NumPy trekt `True` en `False` niet van elkaar af. Vergelijk de "
                       "pixels van de twee afbeeldingen: welke vergelijking is `True` waar twee pixels verschillen?"),
            Mistake("same", wrong=_N_SAME,
                    en="`{call}` gives {got}, and it should give {want}: your `diffs` counts the pixels that are the "
                       "*same*, so the smallest count is the training digit that is least alike. Which comparison is "
                       "`True` where two pixels differ?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `diffs` telt de *gelijke* pixels, en "
                       "het kleinste aantal hoort dan bij het trainingscijfer dat er het minst op lijkt. Welke "
                       "vergelijking is `True` waar twee pixels verschillen?"),
            Mistake("farthest", wrong=_N_FAR,
                    en="`{call}` gives {got}, and it should give {want}: `np.argmax` takes the training digit with the "
                       "*most* differing pixels, the farthest. Which function gives the place of the smallest number?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `np.argmax` neemt het trainingscijfer met de "
                       "*meeste* verschillende pixels, het verste. Welke functie geeft de plaats van het kleinste getal?"),
            Mistake("norm", wrong=_N_NORM,
                    en="`{call}` gives {got}, and it should give {want}: the right training digit, but the length of "
                       "the difference, the square root of the number of pixels that differ. Can you count the pixels "
                       "that differ instead?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het goede trainingscijfer, met als tweede getal de lengte van "
                       "het verschil, de wortel uit het aantal pixels dat verschilt. Kun je in plaats daarvan "
                       "tellen hoeveel pixels verschillen?"),
            Mistake("axis", wrong=_N_AXIS,
                    en="`{call}` gives {got}, and it should give {want}: with `axis=0` your `diffs` counts per pixel, "
                       "over all training digits, and `i` is a pixel. Along which axis is one training digit?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `axis=0` telt je `diffs` per pixel, over "
                       "alle trainingscijfers, en `i` is een pixel. Langs welke axis staat één trainingscijfer?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: for each training digit the number of pixels that differ from `digit`, and the row with the smallest number.",
                      "nl": "Vervang de twee `...`: voor elk trainingscijfer het aantal pixels dat van `digit` verschilt, en de rij met het kleinste aantal."},
            "arguments": {"en": "The check calls `{call}`, with a digit and the training digits, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(digit, ink)`?",
                          "nl": "De check roept `{call}` aan, met een cijfer en de trainingscijfers, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(digit, ink)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `diffs` count, per row of `ink`, the pixels that differ from `digit`, and is `i` the place of the smallest count?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt `diffs` per rij van `ink` hoeveel pixels van `digit` verschillen, en is `i` de plaats van het kleinste aantal?"},
            "almost": {"en": "Right for `C.DRAWN`. But `{call}` gives {got}, and it should give {want}. Does your function use the `digit` and the `ink` it gets?",
                       "nl": "Goed voor `C.DRAWN`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `digit` en de `ink` die de functie krijgt?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return i, diffs[i]`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return i, diffs[i]`?"},
            "correct": {"en": "Right in all {n} cases. `C.DRAWN` is 79 pixels from its nearest training digit, row 3179: a new 2, not a copy. A training digit itself finds its own row, 0 pixels away. In the picture: is one of the five drawn digits a copy?",
                        "nl": "Goed in alle {n} gevallen. `C.DRAWN` ligt 79 pixels van het dichtstbijzijnde trainingscijfer, rij 3179: een nieuwe 2, geen kopie. Een trainingscijfer zelf vindt de eigen rij terug, met 0 pixels verschil. In de afbeelding: is een van de vijf getrokken cijfers een kopie?"},
        },
    ),
}

# The lesson is done when these are correct. "greedy" is the choice question at the end.
REQUIRED = ["draw", "groups", "nearest", "greedy"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("draw", _D_START, "empty", None),
    ("draw", "", "empty", None),
    ("draw", _D, "correct", None),
    ("draw", _d("p > rng.random(784)"), "correct", None),
    ("draw", _d("rng.random(size=784) < p"), "correct", None),
    ("draw", _d("rng.random(len(p)) < p"), "correct", None),
    ("draw", _d("(rng.random(784) < p).astype(int)"), "correct", None),
    ("draw", _D_ABOVE, "wrong", "above"),
    ("draw", _D_ONE, "wrong", "one-number"),
    ("draw", _D_PROBS, "wrong", "probs"),
    ("draw", _D_HALF, "wrong", "half"),
    ("draw", _d("np.random.random(784) < p"), "wrong", "global-random"),
    ("draw", _d("rng.binomial(1, p) == 1"), "wrong", "binomial"),
    ("draw", _d("rng.random(784) <= p + 0.1"), "wrong", None),
    ("draw", _d("np.random.default_rng(0).random(784) < p"), "almost", None),
    ("draw", _d("rng.random(784) < q"), "error", None),
    ("draw", _D.replace("def draw(p, seed):", "def draw(p):"), "error", "arguments"),
    ("draw", _D.replace("    return digit\n", ""), "wrong", "no-return"),
    ("draw", _D.replace("    return digit\n", "    print(digit)\n"), "wrong", "prints"),
    ("draw", _D.replace("    return digit\n", "    extra = ...\n    return digit\n"), "wrong", "dots-left"),
    ("draw", "x = 1\n", "wrong", "no-function"),
    ("groups", _G_START, "empty", None),
    ("groups", "", "empty", None),
    ("groups", _G, "correct", None),
    ("groups", _g("rng.choice(len(probs), p=shares)"), "correct", None),
    ("groups", _g("rng.choice(probs.shape[0], p=shares)"), "correct", None),
    ("groups", _G_EVEN, "wrong", "even"),
    ("groups", _G_INTEGERS, "wrong", "even"),
    ("groups", _g("rng.choice(shares)"), "error", "shares-only"),
    ("groups", _G_FIFTY, "error", "fifty"),
    ("groups", _g("np.random.choice(len(shares), p=shares)"), "wrong", "global-random"),
    ("groups", _g("0"), "wrong", None),
    ("groups", _g("rng.choice(len(shares), p=sharez)"), "error", None),
    ("groups", _G.replace("def draw_from_groups(probs, shares, seed):", "def draw_from_groups(probs, seed):"), "error",
     "arguments"),
    ("groups", _G.replace("    return digit\n", ""), "wrong", "no-return"),
    ("groups", _G.replace("    return digit\n", "    print(digit)\n"), "wrong", "prints"),
    ("groups", "x = 1\n", "wrong", "no-function"),
    ("nearest", _N_START, "empty", None),
    ("nearest", "", "empty", None),
    ("nearest", _N, "correct", None),
    ("nearest", _n("np.sum(ink != digit, axis=1)", "np.argmin(diffs)"), "correct", None),
    ("nearest", _n("np.abs(ink.astype(int) - digit.astype(int)).sum(axis=1)", "diffs.argmin()"), "correct", None),
    ("nearest", _n("(ink ^ digit).sum(axis=1)", "int(np.argmin(diffs))"), "correct", None),
    ("nearest", _N_SAME, "wrong", "same"),
    ("nearest", _N_FAR, "wrong", "farthest"),
    ("nearest", _N_NORM, "wrong", "norm"),
    ("nearest", _N_AXIS, "wrong", "axis"),
    ("nearest", _n("np.linalg.norm(ink - digit, axis=1)", "np.argmin(diffs)"), "error", "boolean-minus"),
    ("nearest", _n("(ink != digit).sum(axis=1)", "np.min(diffs)"), "wrong", None),
    ("nearest", _n("(ink != C.DRAWN).sum(axis=1)", "np.argmin(diffs)"), "error", None),
    ("nearest", _N.replace("def nearest(digit, ink):", "def nearest(digit):"), "error", "arguments"),
    ("nearest", _N.replace("    return i, diffs[i]\n", ""), "wrong", "no-return"),
    ("nearest", _N.replace("    return i, diffs[i]\n", "    print(i, diffs[i])\n"), "wrong", "prints"),
    ("nearest", "x = 1\n", "wrong", "no-function"),
]
