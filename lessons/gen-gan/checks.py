# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-gan: a generative adversarial network on eight spots in a ring. A generator turns two
random numbers into a point, a discriminator gives the probability that a point is real, and they take turns: the
discriminator's loss (d_loss), the generator's loss (g_loss), and a train loop that keeps the discriminator's step
away from the generator with .detach() (train). Two recorded runs of the course's GAN, in runs.json: with Adam, the
fakes spread over all eight spots; with plain SGD, they crowd onto a few. And the pictures: the real points, the fakes
and where the discriminator says real, the losses of both networks, and what the learner's functions give."""
import html
import json
import math

import numpy as np

from everything_ai import check, chart, live, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gen-gan"
LANGS = ("en", "nl")

SPOTS = 8            # the real points lie around eight spots on a circle
RADIUS = 2.0         # of that circle
SPREAD = 0.05        # how far a real point lies from its spot, as a standard deviation
NOISE = 2            # the random numbers a fake starts from
HIDDEN = 32          # neurons in each of the two hidden layers of both networks
BATCH = 128          # real points and fakes per step
SEED = 2             # of the networks and of the batches of the course's runs
LR = 0.005           # Adam's learning rate
BETAS = (0.5, 0.999)  # Adam keeps half of its earlier step, not the usual 0.9: steadier for a GAN
SGD_LR = 0.1         # the plain SGD of the run that goes wrong
STEPS = 1000         # of the run with Adam, and of the demo
COLLAPSE_STEPS = 2000
RING_STOPS = [0, 50, 100, 200, 300, 500, 1000]
COLLAPSE_STOPS = [0, 250, 500, 750, 1000, 1250, 1500, 1750, 2000]
SHOWN = 200          # fakes in a picture, always from the same random numbers
GRID = 20            # the picture of the discriminator: GRID by GRID squares
BOX = 3.0            # a picture shows x and y from -BOX to BOX
NEAR = 0.4           # a fake this close to a spot is on it
ON_SPOT = 5          # a spot has fakes when at least this many of the SHOWN fakes are on it
LOSS_EVERY = 10      # the recorded runs keep the losses of every 10th step
RUNS = "runs.json"   # the recorded runs, made by record()
TWO_LN2 = 2 * math.log(2)   # the discriminator's loss when it says 0.5 to every point: it cannot tell


def _torch():
    import torch
    return torch


def spots():
    """The eight spots, as a tensor of 8 rows (x, y)."""
    torch = _torch()
    angle = torch.arange(SPOTS, dtype=torch.float32) * 2 * math.pi / SPOTS
    return torch.stack([RADIUS * torch.cos(angle), RADIUS * torch.sin(angle)], 1)


def real_points(n: int, gen=None):
    """n real points: each at a spot picked at random, plus a little noise."""
    torch = _torch()
    which = torch.randint(0, SPOTS, (n,), generator=gen)
    return spots()[which] + SPREAD * torch.randn(n, 2, generator=gen)


def batches(steps: int, seed: int = SEED, batch: int = BATCH):
    """The real points and the random numbers of every step of a run: two lists of tensors."""
    torch = _torch()
    gen = torch.Generator().manual_seed(seed)
    reals, zs = [], []
    for _ in range(steps):
        reals.append(real_points(batch, gen))
        zs.append(torch.randn(batch, NOISE, generator=gen))
    return reals, zs


def _nets_classes():
    torch = _torch()
    nn = torch.nn

    class Generator(nn.Module):
        """Two random numbers in, a point (x, y) out: two hidden layers of 32 neurons with ReLU."""

        def __init__(self):
            super().__init__()
            self.hidden1 = nn.Linear(NOISE, HIDDEN)
            self.hidden2 = nn.Linear(HIDDEN, HIDDEN)
            self.out = nn.Linear(HIDDEN, 2)

        def forward(self, z):
            return self.out(torch.relu(self.hidden2(torch.relu(self.hidden1(z)))))

    class Discriminator(nn.Module):
        """A point (x, y) in, one logit out: sigmoid of it is the probability that the point is real."""

        def __init__(self):
            super().__init__()
            self.hidden1 = nn.Linear(2, HIDDEN)
            self.hidden2 = nn.Linear(HIDDEN, HIDDEN)
            self.out = nn.Linear(HIDDEN, 1)

        def forward(self, x):
            return self.out(torch.relu(self.hidden2(torch.relu(self.hidden1(x))))).squeeze(-1)

    return Generator, Discriminator


def nets(seed: int = SEED):
    """A new generator and discriminator, after torch.manual_seed(seed)."""
    torch = _torch()
    Generator, Discriminator = check.kept((LESSON, "classes"), _nets_classes)
    torch.manual_seed(seed)
    return Generator(), Discriminator()


# ======== the course's answers ========================================================================================

def d_loss(p_real, p_fake):
    """Exercise 1: the discriminator's loss, the log loss of the real points (label 1) plus that of the fakes (label 0)."""
    torch = _torch()
    loss_real = -torch.log(p_real).mean()
    loss_fake = -torch.log(1 - p_fake).mean()
    return loss_real + loss_fake


def g_loss(p_fake):
    """Exercise 2: the generator's loss, the log loss of its fakes as if they were real (label 1)."""
    torch = _torch()
    loss = -torch.log(p_fake).mean()
    return loss


def _steps(G, D, reals, zs, opt_g, opt_d, heard=None):
    """The course's train loop with any optimizer: heard(step, G, D, loss_d, loss_g) after every step."""
    torch = _torch()
    losses = []
    for i, (real, z) in enumerate(zip(reals, zs), 1):
        fake = G(z)
        p_real = torch.sigmoid(D(real))
        p_fake = torch.sigmoid(D(fake.detach()))
        loss_d = -torch.log(p_real).mean() - torch.log(1 - p_fake).mean()
        opt_d.zero_grad()
        loss_d.backward()
        opt_d.step()
        p_fake = torch.sigmoid(D(fake))
        loss_g = -torch.log(p_fake).mean()
        opt_g.zero_grad()
        loss_g.backward()
        opt_g.step()
        losses.append((loss_d.item(), loss_g.item()))
        if heard is not None:
            heard(i, G, D, *losses[-1])
    return losses


def train(G, D, reals, zs):
    """Exercise 3: a step of the discriminator and a step of the generator for every batch; the losses of each step."""
    torch = _torch()
    opt_g = torch.optim.Adam(G.parameters(), lr=LR, betas=BETAS)
    opt_d = torch.optim.Adam(D.parameters(), lr=LR, betas=BETAS)
    return _steps(G, D, reals, zs, opt_g, opt_d)


# ======== looking at a run =============================================================================================

def _shown_z():
    torch = _torch()
    return torch.randn(SHOWN, NOISE, generator=torch.Generator().manual_seed(99))


def _grid_points():
    torch = _torch()
    centres = (torch.arange(GRID, dtype=torch.float32) + 0.5) * (2 * BOX / GRID) - BOX
    ys, xs = torch.meshgrid(centres.flip(0), centres, indexing="ij")   # row 0 at the top
    return torch.stack([xs.reshape(-1), ys.reshape(-1)], 1)


def shown_real() -> list:
    """The real points of every picture: 200, always the same."""
    torch = _torch()
    def make():
        return [[round(float(a), 3), round(float(b), 3)] for a, b in real_points(SHOWN, torch.Generator().manual_seed(7))]
    return check.kept((LESSON, "real"), make)


def look(G, D) -> dict:
    """What a run has made at this moment, without a graph and without drawing a random number, so looking never
    changes the run: the SHOWN fakes, and the discriminator's probability on a grid of GRID by GRID squares."""
    torch = _torch()
    z, grid = check.kept((LESSON, "z"), _shown_z), check.kept((LESSON, "grid"), _grid_points)
    with torch.no_grad():
        fakes = G(z)
        p = torch.sigmoid(D(grid)).reshape(GRID, GRID)
    return {"fakes": [[round(float(a), 3), round(float(b), 3)] for a, b in fakes.tolist()],
            "grid": [[round(float(v), 2) for v in row] for row in p.tolist()]}


def counts(fakes: list) -> list:
    """How many of the fakes are on each spot."""
    out = [0] * SPOTS
    for x, y in fakes:
        k = round(math.atan2(y, x) / (2 * math.pi / SPOTS)) % SPOTS
        a = 2 * math.pi * k / SPOTS
        if math.hypot(x - RADIUS * math.cos(a), y - RADIUS * math.sin(a)) < NEAR:
            out[k] += 1
    return out


def summary(fakes: list) -> dict:
    """The spots with fakes on them, and the share of fakes on a spot."""
    c = counts(fakes)
    return {"counts": c, "spots": sum(1 for v in c if v >= ON_SPOT), "on": sum(c) / len(fakes)}


def record() -> dict:
    """The two runs of the course, as runs.json holds them: the GAN with Adam for STEPS steps, and with plain SGD for
    COLLAPSE_STEPS, both from the same networks and batches, with a look at every stop and the losses of every 10th step."""
    torch = _torch()
    out = {}
    for name, steps, stops, make in (
            ("adam", STEPS, RING_STOPS, lambda p: torch.optim.Adam(p, lr=LR, betas=BETAS)),
            ("sgd", COLLAPSE_STEPS, COLLAPSE_STOPS, lambda p: torch.optim.SGD(p, lr=SGD_LR))):
        G, D = nets(SEED)
        reals, zs = batches(steps, SEED)
        frames = {0: look(G, D)}
        losses = []

        def heard(i, G_, D_, ld, lg, frames=frames, losses=losses, stops=stops):
            if i % LOSS_EVERY == 0:
                losses.append([i, round(ld, 4), round(lg, 4)])
            if i in stops:
                frames[i] = look(G_, D_)

        _steps(G, D, reals, zs, make(G.parameters()), make(D.parameters()), heard)
        out[name] = {"steps": steps, "frames": {str(k): v for k, v in frames.items()}, "losses": losses}
    return out


def write_runs() -> None:
    """Make runs.json again, after a change to the runs: `python -c "..."` from the root of the course."""
    text = json.dumps(record(), separators=(",", ":"))
    (paths.LESSONS / LESSON / RUNS).write_text(text + "\n", encoding="utf-8")


def runs() -> dict:
    def load():
        return json.loads((paths.LESSONS / LESSON / RUNS).read_text(encoding="utf-8"))
    return check.kept((LESSON, "runs"), load)


# ======== the pictures =================================================================================================

WIDTH = 330
_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_LEFT, _TOP, _SIDE = 24, 4, 300   # the square of a points picture, in pixels
SHADE = 0.4                        # the darkest gray of the discriminator's picture, where it says 1


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    out = out.replace("-", "−")
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


def percent(x: float, lang: str) -> str:
    return number(100 * x, lang) + "%"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


POINTS_TEXT = {
    "en": {"real": "real points", "fake": "fakes", "shade": "darker: the discriminator says real",
           "alt": "Eight spots in a ring with real points as open circles, {n} fakes as dots, and a gray background, "
                  "darker where the discriminator says real: {what}"},
    "nl": {"real": "echte punten", "fake": "vervalsingen", "shade": "donkerder: de discriminator zegt echt",
           "alt": "Acht plekken in een ring met echte punten als open rondjes, {n} vervalsingen als stippen, en een grijze "
                  "achtergrond, donkerder waar de discriminator echt zegt: {what}"},
}


def _sample(kind: str) -> str:
    inner = {"real": '<circle cx="7" cy="6" r="3.6" style="fill:var(--ea-page);stroke:var(--ea-data);stroke-width:1.4"/>',
             "fake": '<circle cx="7" cy="6" r="3.6" style="fill:var(--ea-pred)"/>',
             "shade": f'<rect x="1" y="0" width="12" height="12" style="fill:var(--ea-ink-3);fill-opacity:{SHADE}"/>'}[kind]
    return (f'<svg width="14" height="12" viewBox="0 0 14 12" aria-hidden="true" '
            f'style="flex:none;display:inline-block;width:14px;height:12px">{inner}</svg>')


def points_key(lang: str) -> str:
    w = POINTS_TEXT[_lang(lang)]
    items = "".join(f'<span style="display:inline-flex;align-items:center;gap:0.3rem">{_sample(k)}{html.escape(w[k])}</span>'
                    for k in ("real", "fake", "shade"))
    return (f'<div class="ea-linekey" style="font-family:var(--ea-font-ui);font-size:12px;color:var(--ea-ink-2);'
            f'display:flex;flex-wrap:wrap;gap:0.2rem 1rem;margin:0.2rem 0 0">{items}</div>')


def _px(v: float) -> float:
    return _LEFT + (v + BOX) / (2 * BOX) * _SIDE


def _py(v: float) -> float:
    return _TOP + (BOX - v) / (2 * BOX) * _SIDE


def points_svg(frame: dict, lang: str, what: str, width: int = WIDTH) -> str:
    """The real points, the fakes of a look at a run, and the discriminator's probability as a gray background: GRID by
    GRID squares, darker where it says real. Points outside the square are drawn on its edge."""
    lang = _lang(lang)
    cell = _SIDE / GRID
    parts = []
    for r, row in enumerate(frame["grid"]):
        for c, p in enumerate(row):
            if p > 0.005:
                parts.append(f'<rect x="{_LEFT + c * cell:.1f}" y="{_TOP + r * cell:.1f}" width="{cell:.1f}" '
                             f'height="{cell:.1f}" style="fill:var(--ea-ink-3);fill-opacity:{SHADE * p:.3f}" '
                             f'shape-rendering="crispEdges"/>')
    parts.append(f'<rect x="{_LEFT}" y="{_TOP}" width="{_SIDE}" height="{_SIDE}" style="fill:none;stroke:var(--ea-line)"/>')
    for v in (-2, 0, 2):
        label = number(v, lang)
        parts.append(f'<text x="{_LEFT - 5}" y="{_py(v) + 4:.1f}" style="font-size:11px;fill:var(--ea-ink-2);'
                     f'text-anchor:end">{label}</text>'
                     f'<text x="{_px(v):.1f}" y="{_TOP + _SIDE + 14}" style="font-size:11px;fill:var(--ea-ink-2);'
                     f'text-anchor:middle">{label}</text>')
    lo, hi = -BOX + 0.02, BOX - 0.02

    def edge(v):
        return min(hi, max(lo, v))

    for x, y in shown_real():
        parts.append(f'<circle cx="{_px(edge(x)):.1f}" cy="{_py(edge(y)):.1f}" r="2.6" '
                     f'style="fill:var(--ea-page);stroke:var(--ea-data);stroke-width:1.1"/>')
    for x, y in frame["fakes"]:
        parts.append(f'<circle cx="{_px(edge(x)):.1f}" cy="{_py(edge(y)):.1f}" r="2.3" style="fill:var(--ea-pred)"/>')
    height = _TOP + _SIDE + 20
    alt = POINTS_TEXT[lang]["alt"].format(n=SHOWN, what=what)
    return (f'<svg viewBox="0 0 {WIDTH} {height}" role="img" style="width:100%;max-width:{width}px;height:auto;'
            f'font-family:var(--ea-font-ui)"><title>{html.escape(alt)}</title>{"".join(parts)}</svg>'
            + points_key(lang))


GAME_TEXT = {
    "en": {"z": "2 random numbers", "g": "generator", "fake": "fake point", "real": "real point", "d": "discriminator",
           "p": "probability: real", "g_turn": ["generator's turn:", "wants 1 for its fakes"],
           "d_turn": ["discriminator's turn:", "1 for real points, 0 for fakes"],
           "alt": "The game of a GAN: two random numbers go into the generator, which makes a fake point. The discriminator "
                  "gets fake points and real points and gives the probability that a point is real. In the "
                  "discriminator's turn it learns to say 1 for real points and 0 for fakes; in the generator's turn the "
                  "generator learns to make the discriminator say 1 for its fakes."},
    "nl": {"z": "2 willekeurige getallen", "g": "generator", "fake": "nep-punt", "real": "echt punt", "d": "discriminator",
           "p": "kans: echt", "g_turn": ["beurt van de generator:", "wil 1 bij de nep-punten"],
           "d_turn": ["beurt van de discriminator:", "1 bij echt, 0 bij nep"],
           "alt": "Het spel van een GAN: twee willekeurige getallen gaan de generator in, en de generator maakt er een "
                  "nep-punt van. De discriminator krijgt nep-punten en echte punten en geeft de kans dat een punt echt is. "
                  "Is de discriminator aan de beurt, dan leert het netwerk 1 te zeggen bij echte punten en 0 bij "
                  "nep-punten; is de generator aan de beurt, dan leert de generator de discriminator 1 te laten zeggen "
                  "bij de nep-punten."},
}


def game_svg(lang: str) -> str:
    """The two networks and what goes between them: orange for the networks, which learn, a filled dot for a fake, an
    open dot for a real point, and the two turns in the color of the loss."""
    w = GAME_TEXT[_lang(lang)]

    def box(x, y, wd, words, role):
        return (f'<rect x="{x}" y="{y}" width="{wd}" height="30" rx="6" style="fill:var(--ea-{role}-wash);'
                f'stroke:var(--ea-{role});stroke-width:1.6"/>'
                f'<text x="{x + wd / 2}" y="{y + 19.5}" style="font-size:13px;fill:var(--ea-ink);text-anchor:middle">'
                f'{html.escape(words)}</text>')

    def arrow(x1, y1, x2, y2):
        return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke:var(--ea-ink-3);stroke-width:1.4" '
                f'marker-end="url(#gan-arrow)"/>')

    def label(x, y, words, fill="var(--ea-ink-2)", anchor="middle"):
        return (f'<text x="{x}" y="{y}" style="font-size:12px;fill:{fill};text-anchor:{anchor}">'
                f'{html.escape(words)}</text>')

    def turn(x, y, lines, anchor):
        return "".join(label(x, y + 15 * k, line, "var(--ea-loss-text)", anchor) for k, line in enumerate(lines))

    parts = [
        '<defs><marker id="gan-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--ea-ink-3)"/></marker></defs>',
        label(80, 13, w["z"], "var(--ea-ink)"),
        arrow(80, 18, 80, 32),
        box(20, 34, 120, w["g"], "param"),
        turn(150, 46, w["g_turn"], "start"),
        arrow(80, 66, 80, 92),
        '<circle cx="80" cy="102" r="5" style="fill:var(--ea-pred)"/>',
        label(92, 106, w["fake"], "var(--ea-ink)", "start"),
        '<circle cx="250" cy="102" r="5" style="fill:var(--ea-page);stroke:var(--ea-data);stroke-width:1.6"/>',
        label(238, 106, w["real"], "var(--ea-ink)", "end"),
        arrow(86, 112, 148, 138),
        arrow(244, 112, 182, 138),
        box(105, 140, 120, w["d"], "param"),
        arrow(165, 172, 165, 190),
        label(165, 204, w["p"], "var(--ea-ink)"),
        turn(165, 226, w["d_turn"], "middle"),
    ]
    return (f'<svg viewBox="0 0 {WIDTH} 248" role="img" style="width:100%;max-width:{WIDTH}px;height:auto;'
            f'font-family:var(--ea-font-ui)"><title>{html.escape(w["alt"])}</title>{"".join(parts)}</svg>')


def game_picture(lang: str) -> str:
    return game_svg(lang)


# ======== the two sliders: a run with Adam, and the same GAN with plain SGD =========================================

EXPLORE_TEXT = {
    "en": {
        "numbers": "{k} of the 8 spots have at least 5 fakes on them, and {share} of the fakes lie within 0.4 of a spot.",
        "what": "after {n} steps, {k} of the 8 spots have at least 5 fakes on them.",
        "adam": {
            0: "**Before training.** The generator is a random network: its fakes lie in a small cloud near the middle, "
               "far from every spot. The discriminator says about 0.5 everywhere: it cannot tell anything yet.",
            50: "**After 50 steps.** The discriminator has learned that the middle is fake, and the generator has pulled its "
                "fakes out of the middle into a long line. Not one spot has fakes on it yet.",
            100: "**After 100 steps.** The fakes form a short curve, and 18 of them have reached the spot at the upper left.",
            200: "**After 200 steps.** The fakes lie along a curve at the top, a few of them outside the picture. The "
                 "discriminator soon says fake where many fakes lie, and the fakes keep moving.",
            300: "**After 300 steps.** Now the fakes form a line from top to bottom, through the spot at the bottom.",
            500: "**After 500 steps.** The fakes go around the ring, and 7 of the 8 spots have fakes on them, but many still "
                 "lie between two spots. The discriminator says real only near the ring.",
            1000: "**After 1,000 steps.** All 8 spots have fakes on them, and the discriminator says real near the spots and "
                  "fake in the middle and outside. The generator learned the ring from the discriminator's judgment alone: it "
                  "never got a real point.",
        },
        "sgd": {
            0: "**Before training.** The same two networks as in the run with Adam, with the same batches: only the "
               "optimizer differs.",
            250: "**After 250 steps.** The fakes lie on a line through the spot at the left, with 27 fakes on it.",
            500: "**After 500 steps.** The fakes are scattered over the middle and the lower half.",
            750: "**After 750 steps.** For a moment the fakes go around the ring, near 7 spots.",
            1000: "**After 1,000 steps.** The fakes still go around, but on a ring that misses most spots.",
            1250: "**After 1,250 steps.** The fakes crowd onto three spots at the upper left, and five spots stay empty. "
                  "The discriminator says real at the lower right, where no fakes are.",
            1500: "**After 1,500 steps.** The fakes are still crowded at the top and the upper left.",
            1750: "**After 1,750 steps.** 120 of the 200 fakes are on one spot, at the upper left.",
            2000: "**After 2,000 steps.** The fakes have moved to the left, the lower left and the lower right, and the "
                  "discriminator now says real at the top and the right, where no fakes are. The fakes hop from a few "
                  "spots to a few others and never cover all eight: **mode collapse**.",
        },
    },
    "nl": {
        "numbers": "{k} van de 8 plekken hebben minstens 5 vervalsingen, en {share} van de vervalsingen ligt binnen 0,4 van "
                   "een plek.",
        "what": "na {n} stappen hebben {k} van de 8 plekken minstens 5 vervalsingen.",
        "adam": {
            0: "**Bij de start.** De generator is een willekeurig netwerk: de vervalsingen liggen in een kleine wolk bij het "
               "midden, ver van elke plek. De discriminator zegt overal ongeveer 0,5: het netwerk kan nog niets "
               "onderscheiden.",
            50: "**Na 50 stappen.** De discriminator heeft geleerd dat het midden nep is, en de generator heeft de "
                "vervalsingen uit het midden getrokken, in een lange lijn. Nog geen enkele plek heeft vervalsingen.",
            100: "**Na 100 stappen.** De vervalsingen vormen een korte boog, en 18 vervalsingen hebben de plek linksboven "
                 "bereikt.",
            200: "**Na 200 stappen.** De vervalsingen liggen langs een boog bovenaan, een paar buiten het plaatje. De "
                 "discriminator zegt al snel nep waar veel vervalsingen liggen, en de vervalsingen blijven bewegen.",
            300: "**Na 300 stappen.** Nu vormen de vervalsingen een lijn van boven naar beneden, door de plek onderaan.",
            500: "**Na 500 stappen.** De vervalsingen gaan de ring rond, en 7 van de 8 plekken hebben vervalsingen, toch "
                 "liggen er nog veel tussen twee plekken. De discriminator zegt alleen bij de ring echt.",
            1000: "**Na 1.000 stappen.** Alle 8 plekken hebben vervalsingen, en de discriminator zegt echt bij de plekken en "
                  "nep in het midden en erbuiten. De generator leerde de ring alleen uit het oordeel van de discriminator: "
                  "de generator kreeg nooit een echt punt.",
        },
        "sgd": {
            0: "**Bij de start.** Dezelfde twee netwerken als in de run met Adam, met dezelfde batches: alleen de optimizer "
               "verschilt.",
            250: "**Na 250 stappen.** De vervalsingen liggen op een lijn door de plek links, met 27 vervalsingen op de plek.",
            500: "**Na 500 stappen.** De vervalsingen liggen verspreid over het midden en de onderste helft.",
            750: "**Na 750 stappen.** Even gaan de vervalsingen de ring rond, bij 7 plekken.",
            1000: "**Na 1.000 stappen.** De vervalsingen gaan nog steeds rond, maar op een ring langs de meeste plekken heen.",
            1250: "**Na 1.250 stappen.** De vervalsingen kruipen samen op drie plekken linksboven, en vijf plekken blijven "
                  "leeg. De discriminator zegt echt rechtsonder, waar geen vervalsingen zijn.",
            1500: "**Na 1.500 stappen.** De vervalsingen liggen nog steeds op een kluitje bovenaan en linksboven.",
            1750: "**Na 1.750 stappen.** 120 van de 200 vervalsingen liggen op één plek, linksboven.",
            2000: "**Na 2.000 stappen.** De vervalsingen zijn verhuisd naar links, linksonder en rechtsonder, en de "
                  "discriminator zegt nu echt bovenaan en rechts, waar geen vervalsingen zijn. De vervalsingen springen "
                  "van een paar plekken naar een paar andere en bedekken nooit alle acht: **mode collapse**.",
        },
    },
}


def explore_frame(run: str, n: int, lang: str) -> tuple[str, str]:
    """A stop of a slider: the look at the run with Adam ("adam") or with plain SGD ("sgd") after n steps, and what it
    shows."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    n = int(n)
    frame = runs()[run]["frames"][str(n)]
    s = summary(frame["fakes"])
    picture = points_svg(frame, lang, w["what"].format(n=number(n, lang), k=s["spots"]))
    said = w[run][n] + " " + w["numbers"].format(k=s["spots"], share=percent(s["on"], lang))
    return picture, said


# ======== under the checks: what the learner's functions give ========================================================

PICTURE_SECONDS = 8   # what the learner's function gets for a picture: exercise 3 trains 500 steps
TRAIN_STEPS = 500     # the steps of the check of exercise 3 and of its picture

YOURS_TEXT = {
    "en": {
        "dloss": {"title": "Your d_loss as the discriminator gets surer",
                  "intro": "Your `d_loss` for one real point and one fake. To the right, the discriminator says more for the "
                           "real point and less for the fake: at 0.9, it says 0.9 for the real point and 0.1 for the fake.",
                  "x": "what it says for the real point", "y": "loss", "mine": "yours", "course": "course",
                  "ok": "At 0.5 the discriminator cannot tell, and your loss is {v}: 2 log 2. The surer it is and right, the "
                        "closer to 0; sure and wrong, at the left, costs the most.",
                  "off": "At 0.5 your loss is {v}, and the course's is 2 log 2, about 1.39.",
                  "none": "Your function did not give a number for one real point and one fake, so there is nothing to draw yet.",
                  "alt": "Your d_loss and the course's for one real point and one fake, against what the discriminator says "
                         "for the real point, from 0.05 to 0.95: at 0.5 yours gives {v}."},
        "gloss": {"title": "Your g_loss for one fake",
                  "intro": "Your `g_loss` for one fake: at the left the discriminator is sure that it is fake, at the right it "
                           "takes it for real.",
                  "x": "what it says for the fake", "y": "loss", "mine": "yours", "course": "course",
                  "ok": "Where the discriminator is sure that the fake is fake, your loss is high and steep: {v} at 0.02. "
                        "That is where the generator gets the strongest push.",
                  "off": "At 0.02 your loss is {v}, and the course's {c}.",
                  "none": "Your function did not give a number for one fake, so there is nothing to draw yet.",
                  "alt": "Your g_loss and the course's for one fake, against what the discriminator says for it, from 0.02 to "
                         "0.98: at 0.02 yours gives {v}."},
        "train": {"title": "Your GAN after 500 steps",
                  "intro": "The fakes of the GAN of the check after the 500 steps of your `train`, with the course's `d_loss` "
                           "and `g_loss`.",
                  "said": "{k} of the 8 spots have at least 5 fakes on them. The last step gave a loss of {d} for the "
                          "discriminator and {g} for the generator.",
                  "still": "The fakes are still near the middle: your generator did not learn.",
                  "none": "Your `train` stopped before the end, or took too long, so there is nothing to draw yet.",
                  "what": "after 500 steps of your train, {k} of the 8 spots have at least 5 fakes on them."},
    },
    "nl": {
        "dloss": {"title": "Je d_loss terwijl de discriminator zekerder wordt",
                  "intro": "Je `d_loss` voor één echt punt en één vervalsing. Naar rechts zegt de discriminator meer bij het "
                           "echte punt en minder bij de vervalsing: bij 0,9 zegt het netwerk 0,9 bij het echte punt en 0,1 "
                           "bij de vervalsing.",
                  "x": "wat het netwerk zegt bij het echte punt", "y": "loss", "mine": "jouw", "course": "course",
                  "ok": "Bij 0,5 kan de discriminator niets onderscheiden, en je loss is {v}: 2 log 2. Hoe zekerder en "
                        "juister, hoe dichter bij 0; zeker en fout, links, kost het meest.",
                  "off": "Bij 0,5 is je loss {v}, en de loss van de course 2 log 2, ongeveer 1,39.",
                  "none": "Je functie gaf geen getal voor één echt punt en één vervalsing, en er is nog niets te tekenen.",
                  "alt": "Je d_loss en de d_loss van de course voor één echt punt en één vervalsing, tegen wat de "
                         "discriminator zegt bij het echte punt, van 0,05 tot 0,95: bij 0,5 geeft jouw functie {v}."},
        "gloss": {"title": "Je g_loss voor één vervalsing",
                  "intro": "Je `g_loss` voor één vervalsing: links weet de discriminator zeker dat het punt nep is, rechts "
                           "houdt de discriminator het punt voor echt.",
                  "x": "wat het netwerk zegt bij de vervalsing", "y": "loss", "mine": "jouw", "course": "course",
                  "ok": "Je loss is hoog en steil waar de discriminator zeker weet dat de vervalsing nep is: {v} bij 0,02. "
                        "Juist daar krijgt de generator de sterkste duw.",
                  "off": "Bij 0,02 is je loss {v}, en de loss van de course {c}.",
                  "none": "Je functie gaf geen getal voor één vervalsing, en er is nog niets te tekenen.",
                  "alt": "Je g_loss en de g_loss van de course voor één vervalsing, tegen wat de discriminator zegt bij de "
                         "vervalsing, van 0,02 tot 0,98: bij 0,02 geeft jouw functie {v}."},
        "train": {"title": "Je GAN na 500 stappen",
                  "intro": "De vervalsingen van de GAN van de check na de 500 stappen van je `train`, met de `d_loss` en "
                           "`g_loss` van de course.",
                  "said": "{k} van de 8 plekken hebben minstens 5 vervalsingen. De laatste stap gaf een loss van {d} voor de "
                          "discriminator en {g} voor de generator.",
                  "still": "De vervalsingen liggen nog bij het midden: je generator leerde niets.",
                  "none": "Je `train` stopte te vroeg, of duurde te lang, en er is nog niets te tekenen.",
                  "what": "na 500 stappen van je train hebben {k} van de 8 plekken minstens 5 vervalsingen."},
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


def _figure(w: dict, body: str, said: str, bad: bool) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + body + _note(said, _LOSS_UI if bad else _UI), alt=w["title"])


def _none(w: dict) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _curve(xs, mine, course, w, lang, alt) -> str:
    """Two curves against what the discriminator says: the learner's, solid, and the course's, dashed."""
    shown = [min(8.0, max(-8.0, v)) for v in mine]
    low = min(0.0, min(shown))
    high = max(max(course), max(shown)) * 1.05
    p = chart.Panel((0, 1), (low, high), title="", xlabel=w["x"], ylabel=w["y"])
    p.line(xs, course, "loss", 1.4, dashed=True)
    p.line(xs, shown, "loss", 2.4)
    svg = chart.figure([p], alt=alt, width=WIDTH, height=220)
    svg = chart.with_decimal_comma(svg) if lang == "nl" else svg
    return svg + live.key_html([("loss", False, w["mine"]), ("loss", True, w["course"])])


def dloss_picture(seen) -> str:
    torch = _torch()
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["dloss"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    xs = [round(0.05 * k, 2) for k in range(1, 20)]
    got = _call(lambda: [_float(fn(torch.tensor([x]), torch.tensor([1 - x]))) for x in xs])
    if got is _STOPPED or any(v is None for v in got):
        return _none(w)
    course = [-2 * math.log(x) for x in xs]
    v = got[9]   # at 0.5
    ok = all(math.isclose(a, b, rel_tol=1e-4, abs_tol=1e-6) for a, b in zip(got, course))
    said = (w["ok"] if ok else w["off"]).format(v=number(v, lang, 2))
    return _figure(w, _curve(xs, got, course, w, lang, w["alt"].format(v=number(v, lang, 2))), said, not ok)


def gloss_picture(seen) -> str:
    torch = _torch()
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["gloss"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    xs = [0.02] + [round(0.05 * k, 2) for k in range(1, 20)] + [0.98]
    got = _call(lambda: [_float(fn(torch.tensor([x]))) for x in xs])
    if got is _STOPPED or any(v is None for v in got):
        return _none(w)
    course = [-math.log(x) for x in xs]
    ok = all(math.isclose(a, b, rel_tol=1e-4, abs_tol=1e-6) for a, b in zip(got, course))
    said = (w["ok"] if ok else w["off"]).format(v=number(got[0], lang, 2), c=number(course[0], lang, 2))
    return _figure(w, _curve(xs, got, course, w, lang, w["alt"].format(v=number(got[0], lang, 2))), said, not ok)


def train_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["train"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    G, D = nets(SEED)
    reals, zs = batches(TRAIN_STEPS, SEED)
    got = _call(lambda: fn(G, D, reals, zs))
    if got is _STOPPED:
        return _none(w)
    frame = look(G, D)
    s = summary(frame["fakes"])
    try:
        d, g = (float(x) for x in got[-1])
    except Exception:   # noqa: BLE001   what it gave back is not a list of pairs: the check says so
        d = g = None
    still = max(math.hypot(x, y) for x, y in frame["fakes"]) < 0.6
    if still:
        said = w["still"]
    elif d is None:
        said = w["said"].split(". ")[0].format(k=s["spots"]) + "."
    else:
        said = w["said"].format(k=s["spots"], d=number(d, lang, 2), g=number(g, lang, 2))
    body = points_svg(frame, lang, w["what"].format(k=s["spots"]))
    return _figure(w, body, said, still)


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
    if isinstance(v, torch.Tensor) and v.ndim == 1 and v.numel() <= 6:
        return "torch.tensor([" + ", ".join(f"{float(x):g}" for x in v) + "])"
    return check._as_code(v)


class _Box(FunctionBox):
    """A FunctionBox whose messages write its tensors and networks short: `train(G, D, reals, zs)`."""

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


def _show_loss(v):
    """What a loss function gave: a number with four decimals, or what kind of thing it is."""
    torch = _torch()
    f = _float(v)
    if f is not None:
        return f"`{round(f, 4)}`"
    if isinstance(v, torch.Tensor):
        shape = check._as_code(tuple(int(s) for s in v.shape))
        return {"en": f"a tensor of shape `{shape}`", "nl": f"een tensor met shape `{shape}`"}
    return f"`{check._as_value(v)}`"


def _show_losses(v):
    """What train gave: how many pairs, and the last one."""
    if isinstance(v, (list, tuple)) and v and all(isinstance(x, (list, tuple)) and len(x) == 2 for x in v):
        try:
            last = "(" + ", ".join(str(round(float(x), 3)) for x in v[-1]) + ")"
        except (TypeError, ValueError):
            last = None
        if last is not None:
            return {"en": f"a list of {len(v)} pairs, the last `{last}`",
                    "nl": f"een lijst van {len(v)} paren, het laatste `{last}`"}
    if isinstance(v, (list, tuple)):
        return {"en": f"a list of {len(v)} values", "nl": f"een lijst van {len(v)} waarden"}
    return f"`{check._as_value(v)}`"


def _many(got, text_) -> bool:
    """A loss per point instead of one number: a tensor with more than one value."""
    torch = _torch()
    return isinstance(got, torch.Tensor) and got.numel() > 1


# exercise 1: d_loss
_D_HEAD = "import torch\n\n\ndef d_loss(p_real, p_fake):\n"


def _d(real: str, fake: str) -> str:
    return _D_HEAD + f"    loss_real = {real}\n    loss_fake = {fake}\n    return loss_real + loss_fake\n"


_D_START = _d("...", "...")
_D = _d("-torch.log(p_real).mean()", "-torch.log(1 - p_fake).mean()")
_D_NO_MINUS = _d("torch.log(p_real).mean()", "torch.log(1 - p_fake).mean()")
_D_FAKE_LABEL = _d("-torch.log(p_real).mean()", "-torch.log(p_fake).mean()")
_D_SWAPPED = _d("-torch.log(1 - p_real).mean()", "-torch.log(p_fake).mean()")
_D_SUM = _d("-torch.log(p_real).sum()", "-torch.log(1 - p_fake).sum()")



def _t(*values):
    torch = _torch()
    return torch.tensor(values)


P_REAL = _named(_t(0.9, 0.6, 0.8, 0.7), "C.P_REAL")   # what a discriminator says for four real points
P_FAKE = _named(_t(0.2, 0.5, 0.1, 0.4), "C.P_FAKE")   # and for four fakes


# exercise 2: g_loss
_G_HEAD = "import torch\n\n\ndef g_loss(p_fake):\n"


def _g(loss: str) -> str:
    return _G_HEAD + f"    loss = {loss}\n    return loss\n"


_G_START = _g("...")
_G = _g("-torch.log(p_fake).mean()")
_G_MINIMAX = _g("torch.log(1 - p_fake).mean()")
_G_D_GOAL = _g("-torch.log(1 - p_fake).mean()")
_G_NO_MINUS = _g("torch.log(p_fake).mean()")
_G_SUM = _g("-torch.log(p_fake).sum()")

# exercise 3: train
_T_HEAD = ("import torch\n\n\n"
           "def train(G, D, reals, zs):\n"
           "    opt_g = torch.optim.Adam(G.parameters(), lr=0.005, betas=(0.5, 0.999))\n"
           "    opt_d = torch.optim.Adam(D.parameters(), lr=0.005, betas=(0.5, 0.999))\n"
           "    losses = []\n"
           "    for real, z in zip(reals, zs):\n"
           "        fake = G(z)\n")


def _tr(first: str, second: str) -> str:
    return _T_HEAD + (
        "        # the discriminator's turn: real points and fakes\n"
        "        p_real = torch.sigmoid(D(real))\n"
        f"        p_fake = torch.sigmoid(D({first}))\n"
        "        loss_d = d_loss(p_real, p_fake)\n"
        "        opt_d.zero_grad()\n"
        "        loss_d.backward()\n"
        "        opt_d.step()\n"
        "        # the generator's turn: the same fakes, judged again\n"
        f"        p_fake = torch.sigmoid(D({second}))\n"
        "        loss_g = g_loss(p_fake)\n"
        "        opt_g.zero_grad()\n"
        "        loss_g.backward()\n"
        "        opt_g.step()\n"
        "        losses.append((loss_d.item(), loss_g.item()))\n"
        "    return losses\n")


_T_START = _tr("...", "...")
_T = _tr("fake.detach()", "fake")
_T_NO_DETACH = _tr("fake", "fake")
_T_BOTH = _tr("fake.detach()", "fake.detach()")

TRAIN_NAMES = {"d_loss": d_loss, "g_loss": g_loss}   # the train box uses the course's two losses


def _case(seed: int, steps: int, batch: int, prefix: str = "") -> tuple:
    G, D = nets(seed)
    reals, zs = batches(steps, seed, batch)
    return _named(G, prefix + "G"), _named(D, prefix + "D"), _named(reals, prefix + "reals"), _named(zs, prefix + "zs")


def _second_time(e: BaseException) -> bool:
    return isinstance(e, RuntimeError) and "second time" in str(e)


def learner_train(text: str):
    """The learner's train from the box, with the course's d_loss and g_loss, or None."""
    run_ = check.run_code(text, dict(TRAIN_NAMES))
    fn = run_.names.get("train") if run_.error is None else None
    return fn if callable(fn) else None


EXERCISES = {
    "dloss": _Box(
        name="dloss",
        function="d_loss",
        start=_D_START,
        solution=_D,
        visible=[(P_REAL, P_FAKE)],
        hidden=[(_t(0.5), _t(0.5)), (_t(0.99, 0.01), _t(0.3, 0.7)), (_t(0.25, 0.5, 0.75), _t(0.6))],
        show=_show_loss,
        first=[_DOTS],
        picture=dloss_picture,
        mistakes=[
            Mistake("many", matches=_many,
                    en="`{call}` gives {got}: one loss per point. The loss of a batch is one number, the mean over its "
                       "points: which method of a tensor gives that?",
                    nl="`{call}` geeft {got}: één loss per punt. De loss van een batch is één getal, het gemiddelde over "
                       "de punten: welke methode van een tensor geeft dat?"),
            Mistake("no-minus", wrong=_D_NO_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: a negative loss. The log of a probability is 0 or "
                       "less, so log loss puts a minus in front of it. What is missing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een negatieve loss. De log van een kans is 0 of "
                       "kleiner, en log loss zet er een min voor. Wat ontbreekt er?"),
            Mistake("fake-label", wrong=_D_FAKE_LABEL,
                    en="`{call}` gives {got}, and it should give {want}: your `loss_fake` is low when the discriminator "
                       "says real for a fake. A fake has label 0, so the probability of the right answer is not "
                       "`p_fake`. What is it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `loss_fake` is klein als de discriminator echt "
                       "zegt bij een vervalsing. Een vervalsing heeft label 0, en de kans op het goede antwoord is dan "
                       "niet `p_fake`. Welke kans is het dan wel?"),
            Mistake("swapped", wrong=_D_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your function treats the real points as fakes and "
                       "the fakes as real points. Which label belongs to a real point?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie behandelt de echte punten als "
                       "vervalsingen en de vervalsingen als echte punten. Welk label hoort bij een echt punt?"),
            Mistake("sum", wrong=_D_SUM,
                    en="`{call}` gives {got}, and it should give {want}: your loss grows with the number of points. The "
                       "loss of a batch is the mean over its points: which method gives that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loss groeit met het aantal punten. De loss van "
                       "een batch is het gemiddelde over de punten: welke methode geeft dat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the log loss of the real points, with label 1, and the log loss of the fakes, with label 0.",
                      "nl": "Vervang de twee `...`: de log loss van de echte punten, met label 1, en de log loss van de vervalsingen, met label 0."},
            "arguments": {"en": "The check calls `{call}`, with two tensors of probabilities, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(p_real, p_fake)`?",
                          "nl": "De check roept `{call}` aan, met twee tensors met kansen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(p_real, p_fake)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `loss_real` the log loss of the real points with label 1, and `loss_fake` the log loss of the fakes with label 0, each a mean over its points?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `loss_real` de log loss van de echte punten met label 1, en `loss_fake` de log loss van de vervalsingen met label 0, elk een gemiddelde over de punten?"},
            "almost": {"en": "Right for `C.P_REAL` and `C.P_FAKE`. But `{call}` gives {got}, and it should give {want}. Does your function use the `p_real` and `p_fake` it gets?",
                       "nl": "Goed voor `C.P_REAL` en `C.P_FAKE`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `p_real` en `p_fake`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met de regel met `return`?"},
            "correct": {"en": "Right in all {n} cases. For the four real points and four fakes the loss is 0.6821. When the discriminator says 0.5 for every point, it is 2 log 2, about 1.39: the loss of a discriminator that cannot tell. In the picture: your loss as the discriminator gets surer.",
                        "nl": "Goed in alle {n} gevallen. Voor de vier echte punten en vier vervalsingen is de loss 0,6821. Zegt de discriminator 0,5 bij elk punt, dan is de loss 2 log 2, ongeveer 1,39: de loss van een discriminator zonder enig onderscheid. In de afbeelding: je loss terwijl de discriminator zekerder wordt."},
        },
    ),
    "gloss": _Box(
        name="gloss",
        function="g_loss",
        start=_G_START,
        solution=_G,
        visible=[(P_FAKE,)],
        hidden=[(_t(0.5),), (_t(0.01, 0.99),), (_t(0.3, 0.6, 0.9),)],
        show=_show_loss,
        first=[_DOTS],
        picture=gloss_picture,
        mistakes=[
            Mistake("many", matches=_many,
                    en="`{call}` gives {got}: one loss per fake. The loss of a batch is one number, the mean over its "
                       "points: which method of a tensor gives that?",
                    nl="`{call}` geeft {got}: één loss per vervalsing. De loss van een batch is één getal, het "
                       "gemiddelde over de punten: welke methode van een tensor geeft dat?"),
            Mistake("minimax", wrong=_G_MINIMAX,
                    en="`{call}` gives {got}, and it should give {want}. Yours is the generator's side of the game as the "
                       "2014 paper on GANs first writes it: make log(1 − p) as small as possible. That has the same best "
                       "point, but where the discriminator is sure that a fake is fake, its slope is almost flat, and the "
                       "generator hardly learns at the start. The same paper advises the loss of label 1 instead: which "
                       "loss is that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Jouw loss is de kant van de generator zoals de "
                       "paper uit 2014 over GAN's het spel eerst opschrijft: maak log(1 − p) zo klein mogelijk. Het beste "
                       "punt is hetzelfde, alleen is de helling bijna vlak waar de discriminator zeker weet dat een "
                       "vervalsing nep is, en de generator leert in het begin nauwelijks iets. Dezelfde paper raadt de loss "
                       "van label 1 aan: welke loss is dat?"),
            Mistake("d-goal", wrong=_G_D_GOAL,
                    en="`{call}` gives {got}, and it should give {want}: that is the discriminator's loss for fakes, with "
                       "label 0. It goes down when the discriminator spots the fakes. The generator wants the opposite: "
                       "which label does it want for its fakes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de loss van de discriminator voor "
                       "vervalsingen, met label 0. Deze loss daalt als de discriminator de vervalsingen herkent. De "
                       "generator wil het omgekeerde: welk label wil de generator voor de vervalsingen?"),
            Mistake("no-minus", wrong=_G_NO_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: a negative loss. The log of a probability is 0 or "
                       "less, so log loss puts a minus in front of it. What is missing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een negatieve loss. De log van een kans is 0 of "
                       "kleiner, en log loss zet er een min voor. Wat ontbreekt er?"),
            Mistake("sum", wrong=_G_SUM,
                    en="`{call}` gives {got}, and it should give {want}: your loss grows with the number of fakes. The "
                       "loss of a batch is the mean over its points: which method gives that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loss groeit met het aantal vervalsingen. De loss "
                       "van een batch is het gemiddelde over de punten: welke methode geeft dat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: the log loss of the fakes as if they had label 1, as a mean over the fakes.",
                      "nl": "Vervang de `...`: de log loss van de vervalsingen alsof de vervalsingen label 1 hadden, als gemiddelde over de vervalsingen."},
            "arguments": {"en": "The check calls `{call}`, with one tensor of probabilities, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(p_fake)`?",
                          "nl": "De check roept `{call}` aan, met één tensor met kansen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(p_fake)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `loss` the log loss of the fakes with label 1, the label the generator wants, as a mean over the fakes?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `loss` de log loss van de vervalsingen met label 1, het label dat de generator wil, als gemiddelde over de vervalsingen?"},
            "almost": {"en": "Right for `C.P_FAKE`. But `{call}` gives {got}, and it should give {want}. Does your function use the `p_fake` it gets?",
                       "nl": "Goed voor `C.P_FAKE`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `p_fake`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return loss`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return loss`?"},
            "correct": {"en": "Right in all {n} cases. For the four fakes the loss is 1.3804: the discriminator says 0.5 or less for each of them. At 0.5 the loss is log 2, about 0.69. In the picture: your loss for one fake.",
                        "nl": "Goed in alle {n} gevallen. Voor de vier vervalsingen is de loss 1,3804: de discriminator zegt bij elk 0,5 of minder. Bij 0,5 is de loss log 2, ongeveer 0,69. In de afbeelding: je loss voor één vervalsing."},
        },
    ),
    "train": _Box(
        name="train",
        function="train",
        start=_T_START,
        solution=_T,
        visible=[_case(SEED, TRAIN_STEPS, BATCH)],
        hidden=[_case(5, 30, 16, "other_"), _case(11, 3, 8, "small_")],
        show=_show_losses,
        first=[_DOTS],
        picture=train_picture,
        names=TRAIN_NAMES,
        time_limit=30.0,
        mistakes=[
            Mistake("no-detach", error=_second_time,
                    en="`{call}` stops in the generator's turn: PyTorch cannot go back through `fake` a second time. In "
                       "the discriminator's turn, `loss_d.backward()` already went back through `fake` into the generator, "
                       "and after a backward, PyTorch clears that way back. Which version of `fake` stops `backward` "
                       "before the generator, in the discriminator's turn?",
                    nl="`{call}` stopt in de beurt van de generator: PyTorch kan niet voor een tweede keer terug door "
                       "`fake`. In de beurt van de discriminator ging `loss_d.backward()` al terug door `fake` tot in de "
                       "generator, en na een backward ruimt PyTorch de weg terug op. Welke versie van `fake` laat "
                       "`backward` stoppen voor de generator, in de beurt van de discriminator?"),
            Mistake("never-learns", wrong=_T_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: your generator never changes. In its turn, "
                       "`D(fake.detach())` cuts the way back to the generator, so `loss_g.backward()` gives the "
                       "generator's weights no gradient. Which version of `fake` keeps that way open?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je generator verandert nooit. In de beurt van de "
                       "generator knipt `D(fake.detach())` de weg terug naar de generator door, en `loss_g.backward()` "
                       "geeft de weights van de generator geen gradient. Welke versie van `fake` houdt de weg open?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: in the discriminator's turn, the fakes without the way back to the generator; in the generator's turn, the fakes with it.",
                      "nl": "Vervang de twee `...`: in de beurt van de discriminator de vervalsingen zonder de weg terug naar de generator, in de beurt van de generator de vervalsingen met de weg terug."},
            "arguments": {"en": "The check calls `{call}`, with two networks and two lists of batches, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(G, D, reals, zs)`?",
                          "nl": "De check roept `{call}` aan, met twee netwerken en twee lijsten met batches, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(G, D, reals, zs)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the discriminator's turn get the fakes without the way back to the generator, and the generator's turn the fakes with it?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt de beurt van de discriminator de vervalsingen zonder de weg terug naar de generator, en de beurt van de generator de vervalsingen met de weg terug?"},
            "almost": {"en": "Right for the GAN of the check. But `{call}` gives {got}, and it should give {want}. Does your function use the `G`, `D`, `reals` and `zs` it gets?",
                       "nl": "Goed voor de GAN van de check. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `G`, `D`, `reals` en `zs`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return losses`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return losses`?"},
            "correct": {"en": "Right in all {n} cases. After 500 steps the last losses are 1.26 for the discriminator and 0.87 for the generator, both near where neither network wins: 2 log 2 and log 2. In the picture: the fakes after the 500 steps of your `train`, from a cloud in the middle to a ring through 7 of the 8 spots. The demo below trains to 1,000 steps.",
                        "nl": "Goed in alle {n} gevallen. Na 500 stappen zijn de laatste losses 1,26 voor de discriminator en 0,87 voor de generator, allebei dicht bij het punt waar geen van beide netwerken wint: 2 log 2 en log 2. In de afbeelding: de vervalsingen na de 500 stappen van je `train`, van een wolk in het midden tot een ring door 7 van de 8 plekken. De demo hieronder traint tot 1.000 stappen."},
        },
    ),
}

# The lesson is done when these are correct. "collapse" is the choice question at the end.
REQUIRED = ["dloss", "gloss", "train", "collapse"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("dloss", _D_START, "empty", None),
    ("dloss", "", "empty", None),
    ("dloss", _D, "correct", None),
    ("dloss", _d("-torch.mean(torch.log(p_real))", "-torch.mean(torch.log(1 - p_fake))"), "correct", None),
    ("dloss", _d("-(torch.log(p_real)).mean()", "-torch.log(1 - p_fake).sum() / len(p_fake)"), "correct", None),
    ("dloss", _d("torch.nn.functional.binary_cross_entropy(p_real, torch.ones_like(p_real))",
                 "torch.nn.functional.binary_cross_entropy(p_fake, torch.zeros_like(p_fake))"), "correct", None),
    ("dloss", _d("-torch.log(p_real)", "-torch.log(1 - p_fake).mean()"), "wrong", "many"),
    ("dloss", _D_NO_MINUS, "wrong", "no-minus"),
    ("dloss", _D_FAKE_LABEL, "wrong", "fake-label"),
    ("dloss", _D_SWAPPED, "wrong", "swapped"),
    ("dloss", _D_SUM, "wrong", "sum"),
    ("dloss", _d("-torch.log(p_real).mean()", "torch.log(1 - p_fake).mean()"), "wrong", None),
    ("dloss", _d("-torch.log(torch.tensor([0.9, 0.6, 0.8, 0.7])).mean()", "-torch.log(1 - p_fake).mean()"), "almost", None),
    ("dloss", _d("-torch.log(p_reel).mean()", "-torch.log(1 - p_fake).mean()"), "error", None),
    ("dloss", _D.replace("def d_loss(p_real, p_fake):", "def d_loss(p_real):"), "error", "arguments"),
    ("dloss", _D.replace("    return loss_real + loss_fake\n", ""), "wrong", "no-return"),
    ("dloss", _D.replace("    return loss_real + loss_fake\n", "    print(loss_real + loss_fake)\n"), "wrong", "prints"),
    ("dloss", _d("-torch.log(p_real).mean()", "..."), "wrong", "dots-left"),
    ("dloss", "x = 1\n", "wrong", "no-function"),
    ("gloss", _G_START, "empty", None),
    ("gloss", "", "empty", None),
    ("gloss", _G, "correct", None),
    ("gloss", _g("torch.mean(-torch.log(p_fake))"), "correct", None),
    ("gloss", _g("-torch.log(p_fake).sum() / len(p_fake)"), "correct", None),
    ("gloss", _g("-torch.log(p_fake)"), "wrong", "many"),
    ("gloss", _G_MINIMAX, "wrong", "minimax"),
    ("gloss", _G_D_GOAL, "wrong", "d-goal"),
    ("gloss", _G_NO_MINUS, "wrong", "no-minus"),
    ("gloss", _G_SUM, "wrong", "sum"),
    ("gloss", _g("-torch.log(1 - p_fake).sum()"), "wrong", None),
    ("gloss", _g("-torch.log(torch.tensor([0.2, 0.5, 0.1, 0.4])).mean()"), "almost", None),
    ("gloss", _g("-torch.log(p_fak).mean()"), "error", None),
    ("gloss", _G.replace("def g_loss(p_fake):", "def g_loss(p_real, p_fake):"), "error", "arguments"),
    ("gloss", _G.replace("    return loss\n", ""), "wrong", "no-return"),
    ("gloss", _G.replace("    return loss\n", "    print(loss)\n"), "wrong", "prints"),
    ("gloss", "x = 1\n", "wrong", "no-function"),
    ("train", _T_START, "empty", None),
    ("train", "", "empty", None),
    ("train", _T, "correct", None),
    ("train", _tr("G(z).detach()", "fake"), "correct", None),
    ("train", _tr("fake.detach()", "G(z)"), "correct", None),
    ("train", _T_NO_DETACH, "error", "no-detach"),
    ("train", _T_BOTH, "wrong", "never-learns"),
    ("train", _tr("fake", "fake.detach()"), "wrong", "never-learns"),
    ("train", _tr("fake.detach()", "real"), "wrong", None),
    ("train", _tr("fake.detach()", "fak"), "error", None),
    ("train", _T.replace("def train(G, D, reals, zs):", "def train(G, D, reals):"), "error", "arguments"),
    ("train", _T.replace("    return losses\n", ""), "wrong", "no-return"),
    ("train", _tr("fake.detach()", "..."), "wrong", "dots-left"),
    ("train", "x = 1\n", "wrong", "no-function"),
]


# ======== the demo: the learner's train for 1,000 steps, with the chart and the fakes beside it ======================

MEASURE_EVERY = 10    # the chart measures both losses every 10 steps
LOOK_EVERY = 50       # the rewind keeps a look every 50 steps
REWIND = list(range(0, STEPS + 1, LOOK_EVERY))
DEMO_SECONDS = 120
DEMO_LOW, DEMO_HIGH = 0.4, 2.2

DEMO_TEXT = {
    "en": {"title": "Your GAN: both losses", "x": "steps", "y": "loss",
           "alt": "The losses of the discriminator, solid, and the generator, dashed, on the 200 real points and 200 fakes "
                  "of the picture, every 10 steps, with a thin line at 2 log 2.",
           "d": "discriminator", "g": "generator", "line": "2 log 2: it cannot tell",
           "progress": "**Step {n} of {steps}**",
           "what": "after {n} steps, {k} of the 8 spots have at least 5 fakes on them.",
           "rewind": "After {n} steps: {k} of the 8 spots have at least 5 fakes on them, and {share} of the fakes lie "
                     "within 0.4 of a spot. On the points of the picture, the discriminator's loss is {d} and the "
                     "generator's {g}."},
    "nl": {"title": "Je GAN: beide losses", "x": "stappen", "y": "loss",
           "alt": "De losses van de discriminator, doorgetrokken, en de generator, gestreept, op de 200 echte punten en "
                  "200 vervalsingen van het plaatje, elke 10 stappen, met een dunne lijn bij 2 log 2.",
           "d": "discriminator", "g": "generator", "line": "2 log 2: geen onderscheid",
           "progress": "**Stap {n} van {steps}**",
           "what": "na {n} stappen hebben {k} van de 8 plekken minstens 5 vervalsingen.",
           "rewind": "Na {n} stappen: {k} van de 8 plekken hebben minstens 5 vervalsingen, en {share} van de vervalsingen "
                     "ligt binnen 0,4 van een plek. Op de punten van het plaatje is de loss van de discriminator {d} en "
                     "de loss van de generator {g}."},
}


def demo_labels(lang: str) -> dict:
    w = DEMO_TEXT[_lang(lang)]
    return {"title": w["title"], "x": w["x"], "y": w["y"], "alt": w["alt"]}


def demo_key(lang: str) -> list:
    w = DEMO_TEXT[_lang(lang)]
    return [("loss", False, w["d"]), ("loss", True, w["g"]), ("ink-2", True, w["line"])]


def measure(G, D) -> tuple:
    """Both losses on the points of the pictures: the 200 real points and the 200 fakes from the same random numbers,
    without a graph and without drawing a random number, so measuring never changes the run."""
    torch = _torch()
    real = check.kept((LESSON, "real-tensor"), lambda: torch.tensor(shown_real()))
    z = check.kept((LESSON, "z"), _shown_z)
    with torch.no_grad():
        p_real = torch.sigmoid(D(real))
        p_fake = torch.sigmoid(D(G(z)))
        return float(d_loss(p_real, p_fake)), float(g_loss(p_fake))


class _Told(list):
    """The batches of real points of the demo: when the learner's train asks for batch i, i steps are done, and the
    list says so, so that the chart can follow a train it does not see inside."""

    def __init__(self, items, told):
        super().__init__(items)
        self.told = told

    def __iter__(self):
        for i, item in enumerate(list.__iter__(self)):
            self.told(i)
            yield item

    def __getitem__(self, k):
        if isinstance(k, int):
            self.told(k if k >= 0 else len(self) + k)
        return list.__getitem__(self, k)


def now_picture(G, D, n: int, lang: str) -> str:
    """Beside the chart of the demo: the fakes and the discriminator as they are now."""
    lang = _lang(lang)
    frame = look(G, D)
    k = summary(frame["fakes"])["spots"]
    return points_svg(frame, lang, DEMO_TEXT[lang]["what"].format(n=number(max(n, 0), lang), k=k))


def demo_run(fn, chart_=None, lang: str = "en", seconds: float = DEMO_SECONDS, now: dict | None = None):
    """The GAN of the lesson, trained by fn(G, D, reals, zs) for STEPS steps: both losses every 10 steps, measured on
    the points of the pictures, and a look every 50 steps for the rewind. With `chart_` (a live.Live), the chart grows;
    `now` gets the networks and the run, for the picture the lesson watches beside the chart. "error" when fn stops
    with an error, "slow" when it takes longer than `seconds`."""
    import contextlib
    import io
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    G, D = nets(SEED)
    reals, zs = batches(STEPS, SEED)
    run = {"looks": {}, "losses": [], "done": -1}
    if now is not None:
        now.update(G=G, D=D, run=run)
    if chart_ is not None:
        chart_.reference([(0, TWO_LN2), (STEPS, TWO_LN2)], "", role="ink-2")

    def told(n):
        if n <= run["done"]:
            return
        run["done"] = n
        if n % MEASURE_EVERY == 0 or n == STEPS:
            d, g = measure(G, D)
            run["losses"].append((n, d, g))
            if chart_ is not None:
                chart_.reference([(m, gl) for m, _, gl in run["losses"]], "", role="loss", replace=True)
                chart_.add(n, d, w["progress"].format(n=number(n, lang), steps=number(STEPS, lang)))
        if n % LOOK_EVERY == 0 or n == STEPS:
            run["looks"][n] = look(G, D)

    told(0)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            check.with_time_limit(lambda: fn(G, D, _Told(reals, told), zs), seconds)
    except check.Timeout:
        return "slow"
    except Exception:   # noqa: BLE001   the learner's code: the cell says that it stopped
        return "error"
    told(STEPS)
    return run


def final(run: dict) -> dict:
    """The end of a demo run: the spots with fakes, the share on a spot, and both losses."""
    s = summary(run["looks"][max(run["looks"])]["fakes"])
    _, d, g = run["losses"][-1]
    return {"spots": s["spots"], "on": s["on"], "d": d, "g": g}


def rewind_frame(run: dict, chart_, n: int, lang: str) -> tuple:
    """A stop of the rewind after the demo: the chart of the run with a line at n, the fakes then beside it, and a
    sentence."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    n = min(run["looks"], key=lambda k: abs(k - int(n)))
    frame = run["looks"][n]
    s = summary(frame["fakes"])
    _, d, g = min(run["losses"], key=lambda r: abs(r[0] - n))
    curve = chart_.picture(at=n) + live.key_html(demo_key(lang))
    picture = points_svg(frame, lang, w["what"].format(n=number(n, lang), k=s["spots"]))
    said = w["rewind"].format(n=number(n, lang), k=s["spots"], share=percent(s["on"], lang), d=number(d, lang, 2),
                              g=number(g, lang, 2))
    return live.rewound(curve, [picture]), said
