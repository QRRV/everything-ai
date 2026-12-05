# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-denoising: a small diffusion model on points in a spiral. Noise is mixed into a point in 50
levels (noisy), a network learns to guess the noise in a noisy point (denoise_loss), and from pure noise the points go
back to the spiral in 50 steps, each time through a guess of the clean point (sample). One recorded run of the
course's network, in runs.json: how it learns, the way back from noise to the spiral, and what fewer steps give. And
the pictures: a digit under more and more noise, the points of a run, and what the learner's functions give."""
import html
import json
import math

import numpy as np

from everything_ai import check, chart, live, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gen-denoising"
LANGS = ("en", "nl")

T = 50               # noise levels: 0 is a little noise, T - 1 almost only noise
BETA = (0.001, 0.2)  # how much noise each level adds, from level 0 up to level 49, in a straight line
START, END = 1.5 * math.pi, 4.5 * math.pi   # the angles of the spiral
RADIUS = 2.0         # the spiral ends at this distance from the middle
SPREAD = 0.03        # how far a point lies from the spiral, as a standard deviation
HIDDEN = 128         # neurons in each of the three hidden layers
BATCH = 256          # points per step
SEED = 1             # of the network and of the batches of the course's run
LR = 0.003           # Adam's learning rate
STEPS = 4000         # training steps of the course's run and of the demo
SHOWN = 200          # points in a picture, always from the same pure noise
NEAR = 0.1           # a point this close to the spiral is on it
BOX = 2.6            # a picture shows x and y from -BOX to BOX
MEASURE_EVERY = 50   # the loss of a run is measured every 50 steps, on the same 2,000 noisy points
LOOK_EVERY = 250     # a run keeps the points it makes every 250 steps
WAY_BACK = [50, 25, 15, 10, 6, 3, 1, 0]   # the stops of the slider from noise to the spiral
FEW = [1, 2, 5, 10, 25, 50]                 # the numbers of steps of the slider in exercise 4
RUNS = "runs.json"   # the recorded run, made by record()


def _torch():
    import torch
    return torch


def a_bar():
    """For each noise level t, how much of the clean point is left: 1 minus the noise of each level, multiplied."""
    torch = _torch()
    def make():
        return torch.cumprod(1 - torch.linspace(BETA[0], BETA[1], T), 0)
    return check.kept((LESSON, "a_bar"), make)


def spiral(n: int, gen=None):
    """n points in the spiral: at an angle picked at random, plus a little noise."""
    torch = _torch()
    angle = START + (END - START) * torch.rand(n, generator=gen)
    r = angle / END * RADIUS
    return torch.stack([r * torch.cos(angle), r * torch.sin(angle)], 1) + SPREAD * torch.randn(n, 2, generator=gen)


def curve(n: int = 2000):
    """The spiral itself, without noise: n points along it."""
    torch = _torch()
    angle = torch.linspace(START, END, n)
    r = angle / END * RADIUS
    return torch.stack([r * torch.cos(angle), r * torch.sin(angle)], 1)


def batches(steps: int, seed: int = SEED, batch: int = BATCH) -> list:
    """The clean points, noise levels and noise of every step of a run: a list of (x0, t, noise)."""
    torch = _torch()
    gen = torch.Generator().manual_seed(seed)
    out = []
    for _ in range(steps):
        x0 = spiral(batch, gen)
        t = torch.randint(0, T, (batch,), generator=gen)
        out.append((x0, t, torch.randn(batch, 2, generator=gen)))
    return out


def _net_class():
    torch = _torch()
    nn = torch.nn

    class Denoiser(nn.Module):
        """A noisy point (x, y) and its noise level t in, a guess of the noise in it out: three hidden layers of 128
        neurons with ReLU. t goes in as t / 50, a number from 0 to 1."""

        def __init__(self):
            super().__init__()
            self.hidden1 = nn.Linear(3, HIDDEN)
            self.hidden2 = nn.Linear(HIDDEN, HIDDEN)
            self.hidden3 = nn.Linear(HIDDEN, HIDDEN)
            self.out = nn.Linear(HIDDEN, 2)

        def forward(self, x, t):
            h = torch.cat([x, (t.float() / T).unsqueeze(1)], 1)
            h = torch.relu(self.hidden1(h))
            h = torch.relu(self.hidden2(h))
            return self.out(torch.relu(self.hidden3(h)))

    return Denoiser


def net(seed: int = SEED):
    """A new denoiser, after torch.manual_seed(seed)."""
    torch = _torch()
    Denoiser = check.kept((LESSON, "class"), _net_class)
    torch.manual_seed(seed)
    return Denoiser()


# ======== the course's answers ========================================================================================

def noisy(x0, noise, a):
    """Exercise 1: the clean points with noise mixed in, at a level where a share a of the clean point is left."""
    torch = _torch()
    return torch.sqrt(a) * x0 + torch.sqrt(1 - a) * noise


def denoise_loss(net_, x0, t, noise):
    """Exercise 2: the mean squared error between the network's guess of the noise and the noise itself."""
    a = a_bar()[t].unsqueeze(1)
    x = noisy(x0, noise, a)
    guess = net_(x, t)
    return ((guess - noise) ** 2).mean()


def sample(net_, x):
    """Exercise 3: from pure noise x back to the spiral in T steps, each through a guess of the clean points."""
    torch = _torch()
    A = a_bar()
    for t in range(T - 1, -1, -1):
        a = A[t]
        guess = net_(x, torch.full((len(x),), t))
        clean = (x - torch.sqrt(1 - a) * guess) / torch.sqrt(a)
        if t > 0:
            x = noisy(clean, guess, A[t - 1])
        else:
            x = clean
    return x


def sample_steps(net_, x, k: int, stops=None):
    """The way back in k steps instead of T: the levels T - 1 down to 0, spread evenly. stops(t, x) after each step."""
    torch = _torch()
    A = a_bar()
    levels = [round(T - 1 - i * (T - 1) / (k - 1)) for i in range(k)] if k > 1 else [T - 1]
    for j, t in enumerate(levels):
        a = A[t]
        guess = net_(x, torch.full((len(x),), t))
        clean = (x - torch.sqrt(1 - a) * guess) / torch.sqrt(a)
        x = noisy(clean, guess, A[levels[j + 1]]) if j + 1 < len(levels) else clean
        if stops is not None:
            stops(t, x)
    return x


def train_steps(net_, steps: list, loss_fn=None, heard=None):
    """The course's train loop: Adam, one step per batch, with loss_fn (the course's denoise_loss if None);
    heard(i, net_, loss) after step i."""
    torch = _torch()
    loss_fn = loss_fn or denoise_loss
    opt = torch.optim.Adam(net_.parameters(), lr=LR)
    for i, (x0, t, noise) in enumerate(steps, 1):
        loss = loss_fn(net_, x0, t, noise)
        opt.zero_grad()
        loss.backward()
        opt.step()
        if heard is not None:
            heard(i, net_, loss)
    return net_


# ======== looking at a run =============================================================================================

def pure_noise():
    """The pure noise every picture starts from: SHOWN points, always the same."""
    torch = _torch()
    return check.kept((LESSON, "noise"), lambda: torch.randn(SHOWN, 2, generator=torch.Generator().manual_seed(99)))


def _measured():
    torch = _torch()
    gen = torch.Generator().manual_seed(7)
    return spiral(2000, gen), torch.randint(0, T, (2000,), generator=gen), torch.randn(2000, 2, generator=gen)


def measure(net_) -> float:
    """The loss on the same 2,000 noisy points, without a graph and without drawing a random number."""
    torch = _torch()
    x0, t, noise = check.kept((LESSON, "measured"), _measured)
    with torch.no_grad():
        return float(denoise_loss(net_, x0, t, noise))


def _points(x) -> list:
    return [[round(float(a), 3), round(float(b), 3)] for a, b in x.tolist()]


def look(net_, k: int = T) -> list:
    """The points the network makes now from the same pure noise, in k steps, without a graph."""
    torch = _torch()
    with torch.no_grad():
        return _points(sample_steps(net_, pure_noise().clone(), k))


def near(points: list) -> list:
    """For each point, its distance to the spiral."""
    torch = _torch()
    c = check.kept((LESSON, "curve"), curve)
    return torch.cdist(torch.tensor(points, dtype=torch.float32), c).min(1).values.tolist()


def on_share(points: list) -> float:
    """The share of the points within NEAR of the spiral."""
    d = near(points)
    return sum(1 for v in d if v < NEAR) / len(d)


def pieces(points: list) -> int:
    """In how many of 20 equal pieces of the spiral the points within NEAR of it lie: all 200 points on one spot of the
    spiral count as 1."""
    torch = _torch()
    c = check.kept((LESSON, "curve"), curve)
    d = torch.cdist(torch.tensor(points, dtype=torch.float32), c)
    best = d.min(1)
    return len({int(i) * 20 // len(c) for i, v in zip(best.indices.tolist(), best.values.tolist()) if v < NEAR})


def record() -> dict:
    """The course's run, as runs.json holds it: the loss every 50 steps and the points every 250 steps while it
    trains, then with the trained network the way back from noise at the stops of WAY_BACK, and the points made in
    each number of steps of FEW."""
    torch = _torch()
    d = net(SEED)
    losses, looks = [[0, round(measure(d), 4)]], {"0": look(d)}

    def heard(i, net_, loss):
        if i % MEASURE_EVERY == 0:
            losses.append([i, round(measure(net_), 4)])
        if i % LOOK_EVERY == 0:
            looks[str(i)] = look(net_)

    train_steps(d, batches(STEPS, SEED), heard=heard)
    way = {str(T): _points(pure_noise())}

    def stop(t, x):
        if t in WAY_BACK:
            way[str(t)] = _points(x)

    with torch.no_grad():
        sample_steps(d, pure_noise().clone(), T, stop)
    few = {str(k): look(d, k) for k in FEW}
    return {"losses": losses, "looks": looks, "way": way, "few": few}


def write_runs() -> None:
    """Make runs.json again, after a change to the run: `python -c "..."` from the root of the course."""
    text = json.dumps(record(), separators=(",", ":"))
    (paths.LESSONS / LESSON / RUNS).write_text(text + "\n", encoding="utf-8")


def runs() -> dict:
    def load():
        return json.loads((paths.LESSONS / LESSON / RUNS).read_text(encoding="utf-8"))
    return check.kept((LESSON, "runs"), load)


# ======== the pictures =================================================================================================

WIDTH = 330
DATA = "data/qmnist-small.npz"   # see data/README.md
DIGIT = 17                       # the training digit of the strip: an 8
STRIP = [0, 5, 10, 20, 30, 49]   # its noise levels
_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_LEFT, _TOP, _SIDE = 24, 4, 300   # the square of a points picture, in pixels


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    out = out.replace("-", "−")
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


def percent(x: float, lang: str) -> str:
    return number(100 * x, lang) + "%"


def _share(a: float, lang: str) -> str:
    """A share of the clean point as a percentage, with a decimal below 1%: 0.5%, not 0%."""
    return number(100 * a, lang, 1 if a < 0.01 else 0) + "%"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def digit() -> np.ndarray:
    """The training digit of the strip, with its pixels from -1 (no ink) to 1 (ink)."""
    def load():
        with np.load(paths.ROOT / DATA) as d:
            return d["train_images"][DIGIT].astype(np.float32) / 127.5 - 1
    return check.kept((LESSON, "digit"), load)


def _png(pixels) -> str:
    """Pixels from -1 to 1 as a PNG of 28 by 28, white for ink; noise beyond -1 and 1 is clipped."""
    import base64
    import io
    from PIL import Image
    a = np.clip((np.asarray(pixels, dtype=float).reshape(28, 28) + 1) / 2, 0, 1)
    buffer = io.BytesIO()
    Image.fromarray((a * 255).round().astype(np.uint8)).save(buffer, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


STRIP_TEXT = {
    "en": {"t": "t = {t}", "kept": "{a}",
           "alt": "A handwritten 8 at the noise levels 0, 5, 10, 20, 30 and 49, with below each the share of the 8 that is "
                  "left: the 8 fades into noise, and at level 49 only noise is left."},
    "nl": {"t": "t = {t}", "kept": "{a}",
           "alt": "Een handgeschreven 8 bij de ruisniveaus 0, 5, 10, 20, 30 en 49, met onder elk beeld het deel van de 8 "
                  "dat over is: de 8 verdwijnt in de ruis, en bij niveau 49 is er alleen ruis over."},
}


def strip_svg(lang: str, fn=None) -> str:
    """The digit at the levels of STRIP, made with noisy (or fn): the noise of every pixel always the same."""
    torch = _torch()
    lang = _lang(lang)
    w = STRIP_TEXT[lang]
    fn = fn or noisy
    x0 = torch.tensor(digit())
    noise = torch.randn(784, generator=torch.Generator().manual_seed(3))
    size, gap = 48, 8
    parts = []
    for c, t in enumerate(STRIP):
        a = a_bar()[t]
        with torch.no_grad():
            px = fn(x0, noise, a)
        x = c * (size + gap)
        parts.append(f'<image x="{x}" y="0" width="{size}" height="{size}" href="{_png(px.numpy())}" '
                     f'style="image-rendering:pixelated"/>'
                     f'<rect x="{x}" y="0" width="{size}" height="{size}" style="fill:none;stroke:var(--ea-line)"/>'
                     f'<text x="{x + size / 2}" y="{size + 15}" style="font-size:12px;fill:var(--ea-ink);'
                     f'text-anchor:middle">{html.escape(w["t"].format(t=t))}</text>'
                     f'<text x="{x + size / 2}" y="{size + 30}" style="font-size:11px;fill:var(--ea-ink-2);'
                     f'text-anchor:middle">{html.escape(w["kept"].format(a=_share(float(a), lang)))}</text>')
    return (f'<svg viewBox="0 0 {WIDTH} {size + 36}" role="img" style="width:100%;max-width:{WIDTH}px;height:auto;'
            f'font-family:var(--ea-font-ui)"><title>{html.escape(w["alt"])}</title>{"".join(parts)}</svg>')


POINTS_TEXT = {
    "en": {"curve": "the spiral the training points lie on", "point": "points of the model",
           "alt": "The spiral of the training points as a thin line, and {n} points as dots: {what}"},
    "nl": {"curve": "de spiraal van de trainingspunten", "point": "punten van het model",
           "alt": "De spiraal van de trainingspunten als dunne lijn, en {n} punten als stippen: {what}"},
}


def _sample(kind: str) -> str:
    inner = {"curve": '<line x1="1" y1="6" x2="13" y2="6" style="stroke:var(--ea-data);stroke-width:1.6"/>',
             "point": '<circle cx="7" cy="6" r="3.4" style="fill:var(--ea-pred)"/>'}[kind]
    return (f'<svg width="14" height="12" viewBox="0 0 14 12" aria-hidden="true" '
            f'style="flex:none;display:inline-block;width:14px;height:12px">{inner}</svg>')


def points_key(lang: str) -> str:
    w = POINTS_TEXT[_lang(lang)]
    items = "".join(f'<span style="display:inline-flex;align-items:center;gap:0.3rem">{_sample(k)}{html.escape(w[k])}</span>'
                    for k in ("curve", "point"))
    return (f'<div class="ea-linekey" style="font-family:var(--ea-font-ui);font-size:12px;color:var(--ea-ink-2);'
            f'display:flex;flex-wrap:wrap;gap:0.2rem 1rem;margin:0.2rem 0 0">{items}</div>')


def _px(v: float) -> float:
    return _LEFT + (v + BOX) / (2 * BOX) * _SIDE


def _py(v: float) -> float:
    return _TOP + (BOX - v) / (2 * BOX) * _SIDE


def _curve_path() -> str:
    def make():
        return "M" + " L".join(f"{_px(float(x)):.1f},{_py(float(y)):.1f}" for x, y in curve(240).tolist())
    return check.kept((LESSON, "curve-path"), make)


def points_svg(points: list, lang: str, what: str, width: int = WIDTH) -> str:
    """The spiral as a thin line and the points as dots. Points outside the square are drawn on its edge."""
    lang = _lang(lang)
    parts = [f'<rect x="{_LEFT}" y="{_TOP}" width="{_SIDE}" height="{_SIDE}" style="fill:none;stroke:var(--ea-line)"/>',
             f'<path d="{_curve_path()}" style="fill:none;stroke:var(--ea-data);stroke-width:1.6;stroke-opacity:0.7"/>']
    for v in (-2, 0, 2):
        label = number(v, lang)
        parts.append(f'<text x="{_LEFT - 5}" y="{_py(v) + 4:.1f}" style="font-size:11px;fill:var(--ea-ink-2);'
                     f'text-anchor:end">{label}</text>'
                     f'<text x="{_px(v):.1f}" y="{_TOP + _SIDE + 14}" style="font-size:11px;fill:var(--ea-ink-2);'
                     f'text-anchor:middle">{label}</text>')
    lo, hi = -BOX + 0.03, BOX - 0.03
    for x, y in points:
        x, y = min(hi, max(lo, x)), min(hi, max(lo, y))
        parts.append(f'<circle cx="{_px(x):.1f}" cy="{_py(y):.1f}" r="2.3" style="fill:var(--ea-pred);fill-opacity:0.85"/>')
    height = _TOP + _SIDE + 20
    alt = POINTS_TEXT[lang]["alt"].format(n=len(points), what=what)
    return (f'<svg viewBox="0 0 {WIDTH} {height}" role="img" style="width:100%;max-width:{width}px;height:auto;'
            f'font-family:var(--ea-font-ui)"><title>{html.escape(alt)}</title>{"".join(parts)}</svg>'
            + points_key(lang))


def mean_distance(points: list) -> float:
    d = near(points)
    return sum(d) / len(d)


# ======== the two sliders: the way back from noise, and fewer steps ==================================================

WAY = [0, 25, 35, 40, 44, 47, 49, 50]   # steps taken on the way back; after s steps the points are at level 50 - s

EXPLORE_TEXT = {
    "en": {
        "numbers": "The points lie on average {d} from the spiral, and {share} of them within 0.1 of it.",
        "way_what": "after {n} of the 50 steps back from pure noise.",
        "few_what": "made in {n} steps from pure noise.",
        "way": {
            0: "**Pure noise.** 200 points from `torch.randn`, spread around the middle. Some of them lie near the spiral "
               "by chance.",
            25: "**After 25 steps.** Halfway, and the cloud hardly changed: with this much noise, each step keeps almost "
                "all of the noise and mixes in only a little of the network's guess.",
            35: "**After 35 steps.** The cloud is a little tighter, and fewer points lie at the edge of the picture.",
            40: "**After 40 steps.** Still a cloud, but it is drawing in toward the spiral.",
            44: "**After 44 steps.** A rough ring shows: the points start to gather where the spiral runs.",
            47: "**After 47 steps.** The spiral is clear now, with a band of points around it.",
            49: "**After 49 steps.** Most points sit on the spiral; the last step takes away the last bit of noise.",
            50: "**After all 50 steps.** The points lie on the spiral. It showed up only in the last few steps: the early "
                "steps, with a lot of noise, only bring the cloud closer.",
        },
        "few": {
            1: "**1 step.** Straight from pure noise to the network's guess of the clean points: a clump inside the "
               "spiral.",
            2: "**2 steps.** Still a clump, a little more spread out.",
            5: "**5 steps.** A ring starts to show, with many points inside it.",
            10: "**10 steps.** Most points are on the spiral, some still between its turns.",
            25: "**25 steps.** Almost as good as 50.",
            50: "**50 steps**, one for every noise level, as in Exercise 3.",
        },
    },
    "nl": {
        "numbers": "De punten liggen gemiddeld {d} van de spiraal, en {share} van de punten binnen 0,1.",
        "way_what": "na {n} van de 50 stappen terug vanuit pure ruis.",
        "few_what": "gemaakt in {n} stappen vanuit pure ruis.",
        "way": {
            0: "**Pure ruis.** 200 punten uit `torch.randn`, verspreid rond het midden. Een paar punten liggen toevallig "
               "bij de spiraal.",
            25: "**Na 25 stappen.** Halverwege, en de wolk is nauwelijks veranderd: met zoveel ruis houdt elke stap bijna "
                "alle ruis en mengt een stap er maar weinig van de gok van het netwerk door.",
            35: "**Na 35 stappen.** De wolk is iets kleiner, en er liggen minder punten aan de rand van het plaatje.",
            40: "**Na 40 stappen.** Nog steeds een wolk, wel trekt de wolk samen naar de spiraal.",
            44: "**Na 44 stappen.** Er verschijnt een ruwe ring: de punten verzamelen zich waar de spiraal loopt.",
            47: "**Na 47 stappen.** De spiraal is nu duidelijk, met een band punten eromheen.",
            49: "**Na 49 stappen.** De meeste punten zitten op de spiraal; de laatste stap haalt het laatste beetje ruis weg.",
            50: "**Na alle 50 stappen.** De punten liggen op de spiraal. De spiraal kwam pas in de laatste paar stappen "
                "tevoorschijn: de eerste stappen, met veel ruis, brengen de wolk alleen dichterbij.",
        },
        "few": {
            1: "**1 stap.** In één keer van pure ruis naar de gok van het netwerk voor de schone punten: een kluit binnen "
               "de spiraal.",
            2: "**2 stappen.** Nog steeds een kluit, iets meer verspreid.",
            5: "**5 stappen.** Er verschijnt een ring, met veel punten erbinnen.",
            10: "**10 stappen.** De meeste punten liggen op de spiraal, een paar nog tussen de windingen.",
            25: "**25 stappen.** Bijna net zo goed als 50.",
            50: "**50 stappen**, één per ruisniveau, zoals in Oefening 3.",
        },
    },
}


def explore_frame(kind: str, n: int, lang: str) -> tuple[str, str]:
    """A stop of a slider: after n steps of the way back from noise ("way"), or the points made in n steps ("few")."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    n = int(n)
    points = runs()["way"][str(T - n)] if kind == "way" else runs()["few"][str(n)]
    picture = points_svg(points, lang, w[f"{kind}_what"].format(n=n))
    said = w[kind][n] + " " + w["numbers"].format(d=number(mean_distance(points), lang, 2), share=percent(on_share(points), lang))
    return picture, said


# ======== under the checks: what the learner's functions give ========================================================

PICTURE_SECONDS = 15   # what the learner's function gets for a picture: exercise 2 trains 1,000 steps with it
TRAIN_STEPS = 1000     # the steps of the picture of exercise 2

YOURS_TEXT = {
    "en": {
        "noisy": {"title": "Your noisy on a handwritten 8",
                  "intro": "The 8 of the strip, made with your `noisy` at the same levels and with the same noise.",
                  "ok": "At level 49 the pixels have a spread of {s}: almost pure noise, as `torch.randn` gives.",
                  "off": "At level 20 the pixels have a spread of {s}, and with the course's `noisy` {c}.",
                  "none": "Your function did not give pixels for the 8, so there is nothing to draw yet."},
        "loss": {"title": "A network trained with your loss",
                 "intro": "The course's network after 1,000 steps with your `denoise_loss`, then 50 steps back from the "
                          "same pure noise as in the slider.",
                 "said": "{share} of the 200 points lie within 0.1 of the spiral.",
                 "still": "The points do not land on the spiral: with your loss the network did not learn to guess the "
                          "noise.",
                 "none": "Training with your `denoise_loss` stopped with an error, or took too long, so there is nothing "
                         "to draw yet.",
                 "what": "after 1,000 steps of training with your denoise_loss."},
        "sample": {"title": "Your sample with the course's trained network",
                   "intro": "Your `sample`, from the same 200 points of pure noise as in the slider, with the network the "
                            "course trained for 4,000 steps.",
                   "said": "{share} of the 200 points lie within 0.1 of the spiral, spread over {p} of its 20 equal pieces.",
                   "off": "{share} of the 200 points lie within 0.1 of the spiral, spread over {p} of its 20 equal pieces; "
                          "with the course's `sample`, {c} over {cp}.",
                   "none": "Your `sample` stopped with an error, or took too long, so there is nothing to draw yet.",
                   "what": "made by your sample in 50 steps."},
    },
    "nl": {
        "noisy": {"title": "Je noisy op een handgeschreven 8",
                  "intro": "De 8 van de strook, gemaakt met je `noisy` bij dezelfde niveaus en met dezelfde ruis.",
                  "ok": "Bij niveau 49 hebben de pixels een spreiding van {s}: bijna pure ruis, zoals `torch.randn` geeft.",
                  "off": "Bij niveau 20 hebben de pixels een spreiding van {s}, en met de `noisy` van de course {c}.",
                  "none": "Je functie gaf geen pixels voor de 8, en er is nog niets te tekenen."},
        "loss": {"title": "Een netwerk getraind met je loss",
                 "intro": "Het netwerk van de course na 1.000 stappen met je `denoise_loss`, en daarna 50 stappen terug "
                          "vanuit dezelfde pure ruis als in de slider.",
                 "said": "{share} van de 200 punten ligt binnen 0,1 van de spiraal.",
                 "still": "De punten komen niet op de spiraal: met je loss leerde het netwerk de ruis niet te raden.",
                 "none": "Het trainen met je `denoise_loss` stopte met een fout, of duurde te lang, en er is nog niets te "
                         "tekenen.",
                 "what": "na 1.000 stappen trainen met je denoise_loss."},
        "sample": {"title": "Je sample met het getrainde netwerk van de course",
                   "intro": "Je `sample`, vanuit dezelfde 200 punten pure ruis als in de slider, met het netwerk dat de "
                            "course 4.000 stappen trainde.",
                   "said": "{share} van de 200 punten ligt binnen 0,1 van de spiraal, verspreid over {p} van de 20 even "
                           "lange stukken.",
                   "off": "{share} van de 200 punten ligt binnen 0,1 van de spiraal, verspreid over {p} van de 20 even "
                          "lange stukken; met de `sample` van de course {c}, over {cp} stukken.",
                   "none": "Je `sample` stopte met een fout, of duurde te lang, en er is nog niets te tekenen.",
                   "what": "gemaakt door je sample in 50 stappen."},
    },
}

_STOPPED = object()   # what _call gives for a function that stopped with an error or ran out of time


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make, seconds: float = PICTURE_SECONDS):
    """make() within a time limit, with what it prints thrown away; _STOPPED when it stops or runs out of time."""
    import contextlib
    import io
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return check.with_time_limit(make, seconds)
    except Exception:   # noqa: BLE001   the check above says what went wrong; Timeout is an Exception too
        return _STOPPED


def _figure(w: dict, body: str, said: str, bad: bool) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + body + _note(said, _LOSS_UI if bad else _UI), alt=w["title"])


def _none(w: dict) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def trained():
    """The course's network after its 4,000 steps: the same network as at the end of the recorded run."""
    def make():
        d = net(SEED)
        with _torch().enable_grad():   # even when the first call comes from inside torch.no_grad()
            train_steps(d, batches(STEPS, SEED))
        return d
    return check.kept((LESSON, "trained"), make)


def noisy_picture(seen) -> str:
    torch = _torch()
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["noisy"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    x0 = torch.tensor(digit())
    noise = torch.randn(784, generator=torch.Generator().manual_seed(3))

    def levels():
        out = []
        with torch.no_grad():
            for t in STRIP:
                px = fn(x0.clone(), noise.clone(), a_bar()[t].clone())
                if not (isinstance(px, torch.Tensor) and px.shape == x0.shape):
                    return None
                out.append(px.float())
        return out

    got = _call(levels)
    if got is _STOPPED or got is None:
        return _none(w)
    strip = _call(lambda: strip_svg(lang, lambda a, b, c: fn(a.clone(), b.clone(), c.clone())))
    if strip is _STOPPED:
        return _none(w)
    course = [noisy(x0, noise, a_bar()[t]) for t in STRIP]
    ok = all(_close(a, b) for a, b in zip(got, course))
    at = STRIP.index(T - 1) if ok else STRIP.index(20)
    said = (w["ok"] if ok else w["off"]).format(s=number(float(got[at].std()), lang, 2),
                                                c=number(float(course[at].std()), lang, 2))
    return _figure(w, strip, said, not ok)


def loss_picture(seen) -> str:
    torch = _torch()
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["loss"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    d = net(SEED)

    def go():
        train_steps(d, batches(TRAIN_STEPS, SEED), loss_fn=fn)
        return look(d)

    points = _call(go)
    if points is _STOPPED or any(not all(math.isfinite(v) for v in p) for p in points):
        return _none(w)
    share = on_share(points)
    still = share < 0.25
    said = w["still"] if still else w["said"].format(share=percent(share, lang))
    return _figure(w, points_svg(points, lang, w["what"]), said, still)


def sample_picture(seen) -> str:
    torch = _torch()
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["sample"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    d = trained()

    def go():
        with torch.no_grad():
            out = fn(d, pure_noise().clone())
        return _points(out) if isinstance(out, torch.Tensor) and tuple(out.shape) == (SHOWN, 2) else None

    points = _call(go)
    if points is _STOPPED or points is None or any(not all(math.isfinite(v) for v in p) for p in points):
        return _none(w)
    share, course = on_share(points), on_share(runs()["way"]["0"])
    p, cp = pieces(points), pieces(runs()["way"]["0"])
    ok = abs(share - course) < 0.005 and p == cp
    said = (w["said"] if ok else w["off"]).format(share=percent(share, lang), c=percent(course, lang), p=p, cp=cp)
    return _figure(w, points_svg(points, lang, w["what"]), said, not ok)


# ======== the exercises ================================================================================================

_NAMES: dict = {}   # id of a value the check passes -> how the message writes it


def _named(value, name: str):
    _NAMES[id(value)] = name
    return value


def _as_arg(v) -> str:
    """How a message writes a value the check passes: its name, or a short tensor as code."""
    torch = _torch()
    if id(v) in _NAMES:
        return _NAMES[id(v)]
    if isinstance(v, torch.Tensor) and v.ndim == 0:
        return f"torch.tensor({float(v):g})"
    return check._as_code(v)


class _Box(FunctionBox):
    """A FunctionBox whose messages write its tensors and networks short: `sample(C.NET, C.START)`."""

    def _call_text(self, case) -> str:
        return f"{self.function}({', '.join(_as_arg(a) for a in case)})"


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


def _float(v):
    """v as a float when it is one number (a tensor with one value too), else None."""
    torch = _torch()
    try:
        if isinstance(v, torch.Tensor):
            return float(v.detach().reshape(-1)[0]) if v.numel() == 1 else None
        if isinstance(v, bool):
            return None
        out = float(v)
        return out if math.isfinite(out) else None
    except Exception:   # noqa: BLE001
        return None


def _show_tensor(v):
    """What a function gave: a tensor rounded to three decimals, a number with four, or what kind of thing it is."""
    torch = _torch()
    if isinstance(v, torch.Tensor):
        v = v.detach()
        if v.numel() == 1:
            return f"`{round(float(v), 4)}`"
        if v.numel() <= 12:
            rows = v.reshape(-1, v.shape[-1]).tolist() if v.ndim >= 1 else []
            inner = ", ".join("[" + ", ".join(f"{x:.3f}" for x in row) + "]" for row in rows) if v.ndim == 2 else \
                ", ".join(f"{x:.3f}" for x in v.reshape(-1).tolist())
            return f"`tensor([{inner}])`"
        shape = check._as_code(tuple(int(s) for s in v.shape))
        return {"en": f"a tensor of shape `{shape}`", "nl": f"een tensor met de vorm `{shape}`"}
    return f"`{check._as_value(v)}`"


def _close(a, b) -> bool:
    """The same tensor up to the small differences of another order of the same sums: 50 steps add them up."""
    torch = _torch()
    if not (isinstance(a, torch.Tensor) and isinstance(b, torch.Tensor)):
        return check.same_value(a, b)
    if a.shape != b.shape:
        return False
    return bool(torch.allclose(a.detach().float(), b.detach().float(), rtol=1e-4, atol=1e-5))


def _t(*values):
    torch = _torch()
    return torch.tensor(values)


# exercise 1: noisy
_N_HEAD = "import torch\n\n\ndef noisy(x0, noise, a):\n"


def _n(body: str) -> str:
    return _N_HEAD + f"    return {body}\n"


_N_START = _n("...")
_N = _n("torch.sqrt(a) * x0 + torch.sqrt(1 - a) * noise")
_N_NO_SQRT = _n("a * x0 + (1 - a) * noise")
_N_SWAPPED = _n("torch.sqrt(1 - a) * x0 + torch.sqrt(a) * noise")
_N_NO_SHRINK = _n("x0 + torch.sqrt(1 - a) * noise")

X0 = _named(_t([1.0, 0.0], [0.0, -2.0], [1.5, 1.5]), "C.X0")       # three points
NOISE = _named(_t([0.5, -1.0], [2.0, 0.3], [-0.4, 0.8]), "C.NOISE")   # and the noise for each
A = _named(_t(0.64), "C.A")                                           # 64% left: 0.8 of the point, 0.6 of the noise


def _many(got, text_) -> bool:
    """A loss per point instead of one number: a tensor with more than one value."""
    torch = _torch()
    return isinstance(got, torch.Tensor) and got.numel() > 1


# exercise 2: denoise_loss
_L_HEAD = ("import torch\n\n\n"
           "def denoise_loss(net, x0, t, noise):\n"
           "    a = A_BAR[t].unsqueeze(1)\n")


def _l(x: str, loss: str, guess: str = "net(x, t)") -> str:
    return _L_HEAD + f"    x = {x}\n    guess = {guess}\n    return {loss}\n"


_L_START = _l("...", "...")
_L = _l("noisy(x0, noise, a)", "((guess - noise) ** 2).mean()")
_L_X0 = _l("noisy(x0, noise, a)", "((guess - x0) ** 2).mean()")
_L_CLEAN = _l("noisy(x0, noise, a)", "((guess - noise) ** 2).mean()", guess="net(x0, t)")
_L_NO_SQUARE = _l("noisy(x0, noise, a)", "(guess - noise).abs().mean()")
_L_SUM = _l("noisy(x0, noise, a)", "((guess - noise) ** 2).sum()")
_L_PER_POINT = _l("noisy(x0, noise, a)", "((guess - noise) ** 2).mean(1)")


def _loss_case(seed: int, n: int, levels, prefix: str = "") -> tuple:
    torch = _torch()
    gen = torch.Generator().manual_seed(seed + 40)
    points = spiral(n, gen)
    t = torch.tensor(levels) if levels is not None else torch.randint(0, T, (n,), generator=gen)
    noise = torch.randn(n, 2, generator=gen)
    return (_named(net(seed), prefix + "NET"), _named(points, prefix + "POINTS"), _named(t, prefix + "LEVELS"),
            _named(noise, prefix + "NOISES"))


LOSS_CASE = _loss_case(0, 4, [0, 10, 25, 49], "C.")


# exercise 3: sample
_S_HEAD = ("import torch\n\n\n"
           "def sample(net, x):\n"
           "    for t in range(T - 1, -1, -1):\n"
           "        a = A_BAR[t]\n"
           "        guess = net(x, torch.full((len(x),), t))\n")


def _s(clean: str, level: str, step: str = "noisy(clean, guess, {level})") -> str:
    return _S_HEAD + (f"        clean = {clean}\n"
                      "        if t > 0:\n"
                      f"            x = {step.format(level=level)}\n"
                      "        else:\n"
                      "            x = clean\n"
                      "    return x\n")


_S_START = _s("...", "...")
_S = _s("(x - torch.sqrt(1 - a) * guess) / torch.sqrt(a)", "A_BAR[t - 1]")
_S_SAME_LEVEL = _s("(x - torch.sqrt(1 - a) * guess) / torch.sqrt(a)", "A_BAR[t]")
_S_NO_DIVIDE = _s("x - torch.sqrt(1 - a) * guess", "A_BAR[t - 1]")
_S_PLAIN = _s("x - guess", "A_BAR[t - 1]")
_S_NO_GUESS = _s("(x - torch.sqrt(1 - a) * guess) / torch.sqrt(a)", "A_BAR[t - 1]", step="clean")


EARLY = 300   # the steps of the network of the check of exercise 3: it has learned a little


def early():
    """The course's network after its first 300 steps: an untrained network guesses noise that is far too big, and
    dividing by `torch.sqrt(a)` at the last levels then throws the points far away."""
    def make():
        d = net(SEED)
        with _torch().enable_grad():
            train_steps(d, batches(EARLY, SEED))
        return d
    return check.kept((LESSON, "early"), make)


def _start(seed: int, n: int, name: str):
    torch = _torch()
    return _named(torch.randn(n, 2, generator=torch.Generator().manual_seed(seed + 60)), name)


SAMPLE_NET = _named(early(), "C.EARLY_NET")
SAMPLE_CASE = (SAMPLE_NET, _start(0, 5, "C.START"))


def names() -> dict:
    """What the boxes of exercises 2 and 3 know besides torch: the 50 levels, A_BAR and the course's noisy."""
    return {"T": T, "A_BAR": a_bar(), "noisy": noisy}


EXERCISES = {
    "noisy": _Box(
        name="noisy",
        function="noisy",
        start=_N_START,
        solution=_N,
        visible=[(X0, NOISE, A)],
        hidden=[(X0, NOISE, _t(1.0)), (X0, NOISE, _t([0.9], [0.5], [0.1])), (_t([2.0, -1.0]), _t([0.3, 0.7]), _t(0.0))],
        show=_show_tensor,
        compare=_close,
        first=[_DOTS],
        picture=noisy_picture,
        mistakes=[
            Mistake("no-sqrt", wrong=_N_NO_SQRT,
                    en="`{call}` gives {got}, and it should give {want}. You mix with `a` and `1 - a` themselves: then "
                       "the points shrink toward the middle along the way, and at the last level the noise has a spread "
                       "of less than 1. Which function of `a` and of `1 - a` keeps the spread the same?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je mengt met `a` en `1 - a` zelf: dan krimpen de "
                       "punten onderweg naar het midden, en bij het laatste niveau heeft de ruis een spreiding van minder "
                       "dan 1. Welke functie van `a` en van `1 - a` houdt de spreiding gelijk?"),
            Mistake("swapped", wrong=_N_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your mix keeps the share `a` of the noise "
                       "instead of the point. With `a` close to 1 almost all of the clean point should be left: which of "
                       "the two gets `torch.sqrt(a)`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je mengsel houdt het deel `a` van de ruis over "
                       "in plaats van het punt. Met `a` dicht bij 1 moet bijna het hele schone punt over zijn: welke van "
                       "de twee krijgt `torch.sqrt(a)`?"),
            Mistake("no-shrink", wrong=_N_NO_SHRINK,
                    en="`{call}` gives {got}, and it should give {want}: you add noise but keep all of the clean point. "
                       "Then the spiral never goes away, however much noise you add. What should the clean point be "
                       "multiplied by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voegt ruis toe en houdt het hele schone punt. "
                       "Dan verdwijnt de spiraal nooit, hoeveel ruis je ook toevoegt. Waarmee moet het schone punt "
                       "vermenigvuldigd worden?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: the clean points `x0` times the square root of `a`, plus the noise times the square root of `1 - a`.",
                      "nl": "Vervang de `...`: de schone punten `x0` keer de wortel van `a`, plus de ruis keer de wortel van `1 - a`."},
            "arguments": {"en": "The check calls `{call}`, with the points, the noise and `a`, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(x0, noise, a)`?",
                          "nl": "De check roept `{call}` aan, met de punten, de ruis en `a`, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(x0, noise, a)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is it `torch.sqrt(a) * x0` plus `torch.sqrt(1 - a) * noise`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is het `torch.sqrt(a) * x0` plus `torch.sqrt(1 - a) * noise`?"},
            "almost": {"en": "Right for `C.A`, 0.64. But `{call}` gives {got}, and it should give {want}. Does your function use the `a` it gets, with a value of its own for each point?",
                       "nl": "Goed voor `C.A`, 0,64. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `a`, met een eigen waarde voor elk punt?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. With `a` = 0.64, each point keeps 0.8 of itself and gets 0.6 of its noise: (1, 0) becomes (1.1, −0.6). With `a` = 1 nothing changes, and with `a` = 0 only the noise is left. In the picture: your `noisy` on a handwritten 8.",
                        "nl": "Goed in alle {n} gevallen. Met `a` = 0,64 houdt elk punt 0,8 van zichzelf en krijgt het 0,6 van de ruis: (1, 0) wordt (1,1, −0,6). Met `a` = 1 verandert er niets, en met `a` = 0 is alleen de ruis over. In de afbeelding: je `noisy` op een handgeschreven 8."},
        },
    ),
    "loss": _Box(
        name="loss",
        function="denoise_loss",
        start=_L_START,
        solution=_L,
        visible=[LOSS_CASE],
        hidden=[_loss_case(5, 8, None, "other_"), _loss_case(0, 4, [49, 49, 49, 49], "high_")],
        show=_show_tensor,
        compare=_close,
        first=[_DOTS],
        picture=loss_picture,
        names=names(),
        time_limit=30.0,
        mistakes=[
            Mistake("many", matches=_many,
                    en="`{call}` gives {got}: more than one number. The loss of a batch is one number, the mean of the "
                       "squared differences over all points and both coordinates: which method gives that?",
                    nl="`{call}` geeft {got}: meer dan één getal. De loss van een batch is één getal, het gemiddelde van "
                       "de gekwadrateerde verschillen over alle punten en beide coördinaten: welke methode geeft dat?"),
            Mistake("guess-x0", wrong=_L_X0,
                    en="`{call}` gives {got}, and it should give {want}: your loss compares the guess with the clean "
                       "points. The network of this lesson guesses the noise in a point, and Exercise 3 uses that guess "
                       "as noise. What should `guess` be compared with?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loss vergelijkt de gok met de schone punten. "
                       "Het netwerk van deze les raadt de ruis in een punt, en Oefening 3 gebruikt de gok als ruis. "
                       "Waarmee moet `guess` vergeleken worden?"),
            Mistake("clean-input", wrong=_L_CLEAN,
                    en="`{call}` gives {got}, and it should give {want}: the network gets `x0`, the clean points, so "
                       "it never sees the noise it should guess. Which points should go into the network?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het netwerk krijgt `x0`, de schone punten, en "
                       "ziet nooit de ruis in een punt. Welke punten moeten het netwerk in?"),
            Mistake("no-square", wrong=_L_NO_SQUARE,
                    en="`{call}` gives {got}, and it should give {want}: you take the mean of the differences without "
                       "squaring them. The mean squared error squares each difference first: how do you write that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt het gemiddelde van de verschillen zonder "
                       "de verschillen te kwadrateren. De mean squared error kwadrateert eerst elk verschil: hoe schrijf je dat?"),
            Mistake("sum", wrong=_L_SUM,
                    en="`{call}` gives {got}, and it should give {want}: your loss grows with the number of points. The "
                       "loss of a batch is the mean: which method gives that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loss groeit met het aantal punten. De loss van "
                       "een batch is het gemiddelde: welke methode geeft dat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the noisy points made with `noisy`, and the mean squared error between `guess` and `noise`.",
                      "nl": "Vervang de twee `...`: de punten met ruis, gemaakt met `noisy`, en de mean squared error tussen `guess` en `noise`."},
            "arguments": {"en": "The check calls `{call}`, with a network, points, noise levels and noise, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(net, x0, t, noise)`?",
                          "nl": "De check roept `{call}` aan, met een netwerk, punten, ruisniveaus en ruis, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(net, x0, t, noise)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `x` made with `noisy(x0, noise, a)`, and is the loss the mean of `(guess - noise) ** 2`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `x` gemaakt met `noisy(x0, noise, a)`, en is de loss het gemiddelde van `(guess - noise) ** 2`?"},
            "almost": {"en": "Right for the batch of the check. But `{call}` gives {got}, and it should give {want}. Does your function use the `net`, `x0`, `t` and `noise` it gets?",
                       "nl": "Goed voor de batch van de check. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `net`, `x0`, `t` en `noise`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met de regel met `return`?"},
            "correct": {"en": "Right in all {n} cases. The network of the check has not learned anything yet, so its loss is about 1: as big as the spread of the noise itself. Training brings it down to about 0.31, and not to 0: at the lowest levels there is so little noise that it can hardly be told from the small spread of the points around the spiral. In the picture: the course's network after 1,000 steps with your loss.",
                        "nl": "Goed in alle {n} gevallen. Het netwerk van de check heeft nog niets geleerd, en de loss is ongeveer 1: net zo groot als de spreiding van de ruis zelf. Trainen brengt de loss naar ongeveer 0,31, en niet naar 0: bij de laagste niveaus is er zo weinig ruis dat de ruis nauwelijks te onderscheiden is van de kleine spreiding van de punten rond de spiraal. In de afbeelding: het netwerk van de course na 1.000 stappen met je loss."},
        },
    ),
    "sample": _Box(
        name="sample",
        function="sample",
        start=_S_START,
        solution=_S,
        visible=[SAMPLE_CASE],
        hidden=[(SAMPLE_NET, _start(5, 8, "other_START")), (SAMPLE_NET, _named(_t([0.5, -1.5]).reshape(1, 2), "one_START"))],
        show=_show_tensor,
        compare=_close,
        first=[_DOTS],
        picture=sample_picture,
        names=names(),
        time_limit=30.0,
        mistakes=[
            Mistake("same-level", wrong=_S_SAME_LEVEL,
                    en="`{call}` gives {got}, and it should give {want}: after each step the points get the noise of "
                       "the same level `t` again, so they never get less noisy. Each step should end one level lower: "
                       "which `A_BAR` is that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: na elke stap krijgen de punten weer de ruis van "
                       "hetzelfde niveau `t`, en de punten worden nooit minder ruizig. Elke stap moet één niveau lager eindigen: "
                       "welke `A_BAR` is dat?"),
            Mistake("no-divide", wrong=_S_NO_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: you take the noise out, but the point is still "
                       "shrunk by `torch.sqrt(a)`, as `noisy` made it. What undoes a multiplication?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je haalt de ruis eruit, maar het punt is nog "
                       "gekrompen met `torch.sqrt(a)`, zoals `noisy` het maakte. Wat maakt een vermenigvuldiging ongedaan?"),
            Mistake("plain", wrong=_S_PLAIN,
                    en="`{call}` gives {got}, and it should give {want}: `x - guess` takes out all of the guessed noise, "
                       "but `noisy` mixed in only `torch.sqrt(1 - a)` of it, and shrank the point by `torch.sqrt(a)`. "
                       "Can you undo both, in the reverse order of `noisy`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `x - guess` haalt alle geraden ruis eruit, maar "
                       "`noisy` mengde er maar `torch.sqrt(1 - a)` van door, en kromp het punt met `torch.sqrt(a)`. Kun "
                       "je beide ongedaan maken, in de omgekeerde volgorde van `noisy`?"),
            Mistake("no-guess", wrong=_S_NO_GUESS,
                    en="`{call}` gives {got}, and it should give {want}: you jump to the guess of the clean points at "
                       "every step, so the points get no noise back for the next level. Which call mixes the guessed "
                       "noise back in, at one level lower?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je springt bij elke stap naar de gok van de schone "
                       "punten, en de punten krijgen geen ruis terug voor het volgende niveau. Welke aanroep mengt de "
                       "geraden ruis er weer door, één niveau lager?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the guess of the clean points, and the level of the next step.",
                      "nl": "Vervang de twee `...`: de gok van de schone punten, en het niveau van de volgende stap."},
            "arguments": {"en": "The check calls `{call}`, with a network and points of pure noise, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(net, x)`?",
                          "nl": "De check roept `{call}` aan, met een netwerk en punten pure ruis, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(net, x)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `clean` what `noisy` undone gives, `(x - torch.sqrt(1 - a) * guess) / torch.sqrt(a)`, and does the step end at the level `A_BAR[t - 1]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `clean` wat `noisy` ongedaan gemaakt geeft, `(x - torch.sqrt(1 - a) * guess) / torch.sqrt(a)`, en eindigt de stap bij het niveau `A_BAR[t - 1]`?"},
            "almost": {"en": "Right for the points of the check. But `{call}` gives {got}, and it should give {want}. Does your function use the `net` and `x` it gets?",
                       "nl": "Goed voor de punten van de check. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `net` en `x`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return x`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return x`?"},
            "correct": {"en": "Right in all {n} cases. The network of the check trained for only 300 steps, so about a third of its points land on the spiral; with the network the course trained for 4,000 steps, the same 50 steps put 88% of them on it. In the picture: your `sample` with the network the course trained.",
                        "nl": "Goed in alle {n} gevallen. Het netwerk van de check trainde pas 300 stappen, en ongeveer een derde van de punten komt op de spiraal; dezelfde 50 stappen zetten met het netwerk dat de course 4.000 stappen trainde 88% van de punten op de spiraal. In de afbeelding: je `sample` met het netwerk dat de course trainde."},
        },
    ),
}

# The lesson is done when these are correct. "one-step" is the choice question at the end.
REQUIRED = ["noisy", "loss", "sample", "one-step"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("noisy", _N_START, "empty", None),
    ("noisy", "", "empty", None),
    ("noisy", _N, "correct", None),
    ("noisy", _n("a ** 0.5 * x0 + (1 - a) ** 0.5 * noise"), "correct", None),
    ("noisy", _n("torch.sqrt(1 - a) * noise + torch.sqrt(a) * x0"), "correct", None),
    ("noisy", _N_NO_SQRT, "wrong", "no-sqrt"),
    ("noisy", _N_SWAPPED, "wrong", "swapped"),
    ("noisy", _N_NO_SHRINK, "wrong", "no-shrink"),
    ("noisy", _n("torch.sqrt(a) * x0 + torch.sqrt(a) * noise"), "wrong", None),
    ("noisy", _n("0.8 * x0 + 0.6 * noise"), "almost", None),
    ("noisy", _n("torch.sqrt(a) * x0 + torch.sqrt(1 - a) * nois"), "error", None),
    ("noisy", _N.replace("def noisy(x0, noise, a):", "def noisy(x0, a):"), "error", "arguments"),
    ("noisy", _N.replace("    return ", "    "), "wrong", "no-return"),
    ("noisy", _N.replace("    return ", "    print(") .replace("noise\n", "noise)\n"), "wrong", "prints"),
    ("noisy", "x = 1\n", "wrong", "no-function"),
    ("loss", _L_START, "empty", None),
    ("loss", "", "empty", None),
    ("loss", _L, "correct", None),
    ("loss", _l("torch.sqrt(a) * x0 + torch.sqrt(1 - a) * noise", "torch.mean((guess - noise) ** 2)"), "correct", None),
    ("loss", _l("noisy(x0, noise, a)", "torch.nn.functional.mse_loss(guess, noise)"), "correct", None),
    ("loss", _L_PER_POINT, "wrong", "many"),
    ("loss", _L_X0, "wrong", "guess-x0"),
    ("loss", _L_CLEAN, "wrong", "clean-input"),
    ("loss", _L_NO_SQUARE, "wrong", "no-square"),
    ("loss", _L_SUM, "wrong", "sum"),
    ("loss", _l("x0 + noise", "((guess - noise) ** 2).mean()"), "wrong", None),
    ("loss", _l("noisy(x0, noise, a)", "((guess - noise) ** 2).mean()", guess="net(x, t * 0)"), "wrong", None),
    ("loss", _l("noisy(x0, noise, a)", "((guess - nois) ** 2).mean()"), "error", None),
    ("loss", _L.replace("def denoise_loss(net, x0, t, noise):", "def denoise_loss(net, x0, noise):"), "error", "arguments"),
    ("loss", _L.replace("    return ((guess - noise) ** 2).mean()\n", ""), "wrong", "no-return"),
    ("loss", _l("noisy(x0, noise, a)", "..."), "wrong", "dots-left"),
    ("loss", "x = 1\n", "wrong", "no-function"),
    ("sample", _S_START, "empty", None),
    ("sample", "", "empty", None),
    ("sample", _S, "correct", None),
    ("sample", _s("x / torch.sqrt(a) - torch.sqrt(1 / a - 1) * guess", "A_BAR[t - 1]"), "correct", None),
    ("sample", _s("(x - (1 - a) ** 0.5 * guess) / a ** 0.5", "A_BAR[t - 1]",
                  step="torch.sqrt({level}) * clean + torch.sqrt(1 - {level}) * guess"), "correct", None),
    ("sample", _S_SAME_LEVEL, "wrong", "same-level"),
    ("sample", _S_NO_DIVIDE, "wrong", "no-divide"),
    ("sample", _S_PLAIN, "wrong", "plain"),
    ("sample", _S_NO_GUESS, "wrong", "no-guess"),
    ("sample", _s("(x - torch.sqrt(1 - a) * guess) / torch.sqrt(a)", "A_BAR[0]"), "wrong", None),
    ("sample", _s("(x - torch.sqrt(1 - a) * gues) / torch.sqrt(a)", "A_BAR[t - 1]"), "error", None),
    ("sample", _S.replace("def sample(net, x):", "def sample(net):"), "error", "arguments"),
    ("sample", _S.replace("    return x\n", ""), "wrong", "no-return"),
    ("sample", _s("(x - torch.sqrt(1 - a) * guess) / torch.sqrt(a)", "..."), "wrong", "dots-left"),
    ("sample", "x = 1\n", "wrong", "no-function"),
]


# ======== the demo: the network trained with the learner's loss, with the chart and the points beside it ============

REWIND = list(range(0, STEPS + 1, LOOK_EVERY))
DEMO_SECONDS = 120
DEMO_LOW, DEMO_HIGH = 0.25, 1.1

DEMO_TEXT = {
    "en": {"title": "Your denoiser: the loss", "x": "steps", "y": "loss",
           "alt": "The loss of the network on the same 2,000 noisy points, every 50 steps.",
           "key": "loss on 2,000 noisy points",
           "progress": "**Step {n} of {steps}**",
           "what": "after {n} training steps, made in 50 steps from pure noise.",
           "rewind": "After {n} training steps: {share} of the 200 points lie within 0.1 of the spiral, and the loss on "
                     "the 2,000 noisy points is {loss}."},
    "nl": {"title": "Je denoiser: de loss", "x": "stappen", "y": "loss",
           "alt": "De loss van het netwerk op dezelfde 2.000 punten met ruis, elke 50 stappen.",
           "key": "loss op 2.000 punten met ruis",
           "progress": "**Stap {n} van {steps}**",
           "what": "na {n} trainingsstappen, gemaakt in 50 stappen vanuit pure ruis.",
           "rewind": "Na {n} trainingsstappen: {share} van de 200 punten ligt binnen 0,1 van de spiraal, en de loss op de "
                     "2.000 punten met ruis is {loss}."},
}


def demo_labels(lang: str) -> dict:
    w = DEMO_TEXT[_lang(lang)]
    return {"title": w["title"], "x": w["x"], "y": w["y"], "alt": w["alt"]}


def demo_key(lang: str) -> list:
    return [("loss", False, DEMO_TEXT[_lang(lang)]["key"])]


def learner_loss(text: str):
    """The learner's denoise_loss from the box, with the course's A_BAR and noisy, or None."""
    run_ = check.run_code(text, names())
    fn = run_.names.get("denoise_loss") if run_.error is None else None
    return fn if callable(fn) else None


def now_picture(net_, n: int, lang: str) -> str:
    """Beside the chart of the demo: the points the network makes now."""
    lang = _lang(lang)
    return points_svg(look(net_), lang, DEMO_TEXT[lang]["what"].format(n=number(max(n, 0), lang)))


def demo_run(loss_fn, chart_=None, lang: str = "en", seconds: float = DEMO_SECONDS, now: dict | None = None):
    """The course's network trained for STEPS steps with loss_fn: the loss every 50 steps, measured on the same 2,000
    noisy points, and the points it makes every 250 steps for the rewind. With `chart_` (a live.Live), the chart
    grows; `now` gets the network and the run, for the picture the lesson watches beside the chart. "error" when
    loss_fn stops with an error, "slow" when the run takes longer than `seconds`."""
    import contextlib
    import io
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    d = net(SEED)
    steps = batches(STEPS, SEED)
    run = {"looks": {0: look(d)}, "losses": [(0, measure(d))], "done": 0}
    if now is not None:
        now.update(net=d, run=run)
    if chart_ is not None:
        chart_.add(0, run["losses"][0][1], w["progress"].format(n=number(0, lang), steps=number(STEPS, lang)))

    def heard(i, net_, loss):
        run["done"] = i
        if i % MEASURE_EVERY == 0:
            run["losses"].append((i, measure(net_)))
            if chart_ is not None:
                chart_.add(i, run["losses"][-1][1], w["progress"].format(n=number(i, lang), steps=number(STEPS, lang)))
        if i % LOOK_EVERY == 0:
            run["looks"][i] = look(net_)

    try:
        with contextlib.redirect_stdout(io.StringIO()):
            check.with_time_limit(lambda: train_steps(d, steps, loss_fn, heard), seconds)
    except check.Timeout:
        return "slow"
    except Exception:   # noqa: BLE001   the learner's code: the cell says that it stopped
        return "error"
    return run


def final(run: dict) -> dict:
    """The end of a demo run: the share of the points on the spiral, and the loss."""
    return {"on": on_share(run["looks"][max(run["looks"])]), "loss": run["losses"][-1][1]}


def rewind_frame(run: dict, chart_, n: int, lang: str) -> tuple:
    """A stop of the rewind after the demo: the chart of the run with a line at n, the points then beside it, and a
    sentence."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    n = min(run["looks"], key=lambda k: abs(k - int(n)))
    points = run["looks"][n]
    _, loss = min(run["losses"], key=lambda r: abs(r[0] - n))
    curve_ = chart_.picture(at=n) + live.key_html(demo_key(lang))
    picture = points_svg(points, lang, w["what"].format(n=number(n, lang)))
    said = w["rewind"].format(n=number(n, lang), share=percent(on_share(points), lang), loss=number(loss, lang, 2))
    return live.rewound(curve_, [picture]), said
