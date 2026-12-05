# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-denoising. Route: course/route/lessen/generatief.yaml. Checks, the network, the recorded run and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-denoising", "en")
    C = L.checks   # the spiral, the 50 noise levels, the network, the recorded run and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [One number for how wrong: the loss](/course/open/ml-mse-loss?lang=en) and [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_mse():
    quick_mse = L.choice(
        "quick-mse",
        question="A network guesses (1, 0) for a point whose right answer is (0, 0). What is the mean squared error over the two numbers?",
        options={
            "right": "0.5",
            "sum": "1, the sum of the squared differences",
            "root": "0.71, the square root of the mean of the squares",
            "late": "0.25, the square of the mean difference",
        },
        correct="right",
        why={
            "right": "The differences are 1 and 0, their squares 1 and 0, and their mean 0.5. In this lesson the network guesses the noise in a point, and its loss is this mean squared error between its guess and the real noise.",
            "sum": "The sum of the squares is 1, but the mean squared error divides by how many numbers there are. What is the mean of 1 and 0? See [One number for how wrong: the loss](/course/open/ml-mse-loss?lang=en).",
            "root": "The square root of the mean is a different measure. The mean squared error stops at the mean of the squares: what is that for 1 and 0? See [One number for how wrong: the loss](/course/open/ml-mse-loss?lang=en).",
            "late": "That is the mean of the differences, squared afterward. The mean squared error squares each difference first: what is the mean of 1² and 0²? See [One number for how wrong: the loss](/course/open/ml-mse-loss?lang=en).",
        },
    )
    quick_mse
    return (quick_mse,)


@app.cell(hide_code=True)
def quick_check_generative():
    quick_generative = L.choice(
        "quick-generative",
        question="A digit drawn by a generative model lies far from every training digit. What does that tell you?",
        options={
            "right": "That it is new, not that it looks like a digit",
            "good": "That it is a good digit, since it copies none of the training digits",
            "bad": "That the model failed, since a good digit lies close to a training digit",
        },
        correct="right",
        why={
            "right": "Far from every training digit means new, but noise is far from all of them too. This lesson starts from such noise and turns it, step by step, into points that do look like the training points.",
            "good": "Being far from every training digit is not enough: what else is far from all of them? See [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en).",
            "bad": "A drawn digit close to a training digit can be a copy. Being far says it is new: does it say more? See [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en).",
        },
    )
    quick_generative
    return (quick_generative,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en), Stable Diffusion started from random numbers and removed noise from them in steps until a picture was left. Stable Diffusion is a diffusion model, and so are image generators such as Imagen and video generators such as Sora. The idea comes from physics: in 2015 Jascha Sohl-Dickstein and colleagues borrowed it from the way a gas spreads out, and in 2020 Jonathan Ho, Ajay Jain and Pieter Abbeel showed that it makes sharp pictures. In 2021 Prafulla Dhariwal and Alex Nichol showed diffusion models beating the GANs of [Forger against detective: a GAN](/course/open/gen-gan?lang=en) on pictures. This lesson builds a diffusion model in PyTorch on points in a spiral: you write how noise is mixed in, the loss of the network that guesses the noise, and the way back from pure noise.

    **An everyday example.** A drop of ink in a glass of water spreads out until the whole glass is evenly gray. That spreading is called diffusion, and it gives the model its name. Played backward, the gray water would gather into a drop again. Water never does that, but a network can learn to do it with noise, one small step at a time.
    """)
    return


@app.cell(hide_code=True)
def predict_cloud():
    guess_cloud = L.guess(
        "cloud",
        question="Take the points of a spiral, and at each of 50 levels shrink them a little and mix in a little more noise from `torch.randn`. Where do the points end up after all 50 levels?",
        options={
            "right": "In a round cloud around the middle, the same for every point",
            "far": "Far outside the spiral, further out with each level",
            "blur": "Still on the spiral, only blurred",
        },
        reveal="**In a round cloud around the middle.** At level 49 only 0.0045 of the clean point is left: the point is shrunk to 0.067 of itself, and the rest is noise with a spread of about 1, just as `torch.randn` gives. Every point of the spiral ends in the same cloud, and the noise has forgotten where each one came from. So the way back can start from `torch.randn`, without any point of the spiral.",
    )
    guess_cloud
    return (guess_cloud,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Noise, a level at a time.** A **diffusion model** makes new examples by undoing noise. Training starts from clean examples and mixes in noise at 50 levels, from level 0, a little noise, to level 49, almost only noise. At level t a share `A_BAR[t]` of the clean example is left: 0.999 at level 0, 0.25 at level 25 and 0.0045 at level 49. A clean example x₀ with noise ε from `torch.randn` becomes, with a for `A_BAR[t]`:
        """),
        L.formula(r"x_t = \sqrt{a}\, x_0 + \sqrt{1 - a}\, \varepsilon"),
        mo.md(r"""
        The square roots keep the spread the same: points with a spread of 1 and noise with a spread of 1 give noisy points with a spread of 1 again, at every level. Here is a handwritten 8 from the training digits at six of the 50 levels, with below each the share that is left:
        """),
        mo.Html(C.strip_svg("en")),
        mo.md(r"""
        **Learning to see the noise.** The network of this lesson gets a noisy point (x, y) and its level t, and guesses the noise in it: 3 numbers in, x, y and t/50, three hidden layers of 128 neurons with ReLU, and 2 numbers out. Each training step takes 256 points of the spiral, a random level for each, and new noise, and the loss is the mean squared error of [One number for how wrong: the loss](/course/open/ml-mse-loss?lang=en) between the guess and the real noise:
        """),
        L.formula(r"[[loss:\mathcal{L}]] = \frac{1}{n} \sum \big( [[pred:\hat{\varepsilon}]] - \varepsilon \big)^2"),
        mo.md(r"""
        Taking noise out of an example and keeping what it shows is called **denoising**. With a guess of the noise, a network can denoise too: take the guessed noise out of the noisy point, and what is left is a guess of the clean point.

        **The way back.** To make something new, start from 200 points of pure noise from `torch.randn`, as if they were at level 49. At each level t, from 49 down to 0, the network guesses the noise; undo the formula with that guess, which gives a guess of the clean points; then mix the same guessed noise back in, at one level lower. At level 0 the guess of the clean points is the result. With much noise the guess of the clean points is rough, so each step goes only part of the way; the next guess, with less noise, is better. This way back draws no new noise, so the same pure noise always gives the same points: it is the sampler of DDIM, from Jiaming Song, Chenlin Meng and Stefano Ermon (2020). The sampler of Ho and colleagues mixes in a little fresh noise at each step.

        ### New words and symbols

        | Word | What it means | Example |
        |---|---|---|
        | **diffusion model** | a generative model that learns to undo noise: training mixes noise into examples at many levels, and to make something new it starts from pure noise and takes away a bit at each step | Stable Diffusion; the model of this lesson, on points in a spiral |
        | **denoising** | taking the noise out of an example and keeping what it shows | the guessed noise taken out of a noisy point |
        | level t | how much noise is mixed in, from 0, a little, to 49, almost only noise | `t = 25` |
        | `A_BAR[t]` | the share of the clean example that is left at level t | `A_BAR[25]` is 0.2477 |
        | ε (epsilon), `noise` | the noise that is mixed in: numbers from `torch.randn` | `noise = torch.randn(256, 2)` |
        | `torch.sqrt(a)` | the square root of every number of a tensor | `torch.sqrt(torch.tensor(0.64))` is `tensor(0.8000)` |
        | `torch.full((n,), t)` | a tensor of `n` times the number `t` | `torch.full((3,), 49)` is `tensor([49, 49, 49])` |
        | `A_BAR[t].unsqueeze(1)` | for a tensor `t` with a level for each point, a column with the share of each point, so that each share multiplies both numbers of its point | `A_BAR[torch.tensor([0, 49])].unsqueeze(1)` has the shape (2, 1) |

        The slider goes along the way back with the network the course trained for 4,000 steps, from the same 200 points of pure noise each time. The thin line is the spiral the training points lie on.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_way_cell():
    def _frame(n):
        return C.explore_frame("way", int(n), L.lang)

    explore_way = L.explore("way", "steps back", _frame, start=0, values=C.WAY, role="",
                            task="Go from pure noise to the end of the way back. After how many of the 50 steps can you first see the spiral?")
    explore_way
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    For most of the way the points stay a cloud that slowly draws in, and the spiral shows only at the end: a rough ring after 44 of the 50 steps, the spiral itself after 47. At the high levels each step mixes in only a little of the guess; the last few levels take away the most noise. At the start 15% of the 200 points lie within 0.1 of the spiral, by chance, and at the end 88%.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To train a diffusion model and make something new with it:

    1. Fix the levels: 50 of them, and `A_BAR`, the share of the clean example left at each level.
    2. Make noisy examples: `torch.sqrt(a) * x0 + torch.sqrt(1 - a) * noise`, with a random level for each example and new noise from `torch.randn`.
    3. Train a network that gets a noisy example and its level and guesses the noise; the loss is the mean squared error between the guess and the noise.
    4. To make something new, start from pure noise and go from level 49 down to 0: guess the noise, work out the clean example from it, and mix the guessed noise back in at one level lower.
    5. Look at what comes out, not only at the loss: the loss hardly moves while the samples are still getting better.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe for one point, and the way back with the real noise. `C.a_bar()` gives `A_BAR`, the shares of the 50 levels. The point (0, −1.56) lies on the spiral, straight below the middle. For four levels the cell mixes in the same noise, (0.8, 0.6), and then undoes the formula with that noise. Run the cell.
    """)
    return


@app.cell
def example_noise():
    import torch

    A_BAR = C.a_bar()
    x0 = torch.tensor([[0.0, -1.56]])   # a point of the spiral
    noise = torch.tensor([[0.8, 0.6]])
    for t in [0, 10, 25, 49]:
        a = A_BAR[t]
        x = torch.sqrt(a) * x0 + torch.sqrt(1 - a) * noise
        # the formula undone, with the real noise
        back = (x - torch.sqrt(1 - a) * noise) / torch.sqrt(a)
        print(t, round(float(a), 4), x, back)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    At level 0 the point hardly moved: 0.999 of it is left. At level 10 the share is 0.7883: the point shrinks to 0.89 of itself and gets 0.46 of the noise, which puts it at (0.37, −1.11). At level 25 a quarter is left, and at level 49 the point is almost only noise: (0.80, 0.49), close to (0.8, 0.6). At every level, `back` gives (0, −1.56) again: with the real noise, the formula can be undone exactly. The network does not know the real noise, only its guess, and in Exercise 3 you undo the formula with that guess.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_noisy():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Mix in the noise

        `noisy(x0, noise, a)` gets clean points `x0`, noise of the same shape `noise`, and `a`, the share of the clean points that is left, and gives the noisy points. Replace the `...` after `return` with the formula of *The idea*.

        The check calls `noisy(C.X0, C.NOISE, C.A)`: three points, (1, 0), (0, −2) and (1.5, 1.5), their noise, and `a` = 0.64. Then three more: with `a` = 1, with a share of its own for each point, and with `a` = 0.
        """),
        L.task("Mix noise into clean points at a level."),
    ])
    return


@app.cell(hide_code=True)
def exercise_noisy():
    box_noisy = L.code_box("noisy", lines=5)
    box_noisy
    return (box_noisy,)


@app.cell(hide_code=True)
def check_noisy(box_noisy):
    result_noisy = L.check("noisy", box_noisy.value)
    result_noisy
    return (result_noisy,)


@app.cell(hide_code=True)
def hints_noisy():
    L.hints(
        "noisy",
        [
            "Step 2 of the recipe: the clean points keep a share, and the noise fills up the rest. With `a` = 1 nothing should change, and with `a` = 0 only the noise should be left.",
            "The formula multiplies `x0` by the square root of `a`, and `noise` by the square root of `1 - a`. `torch.sqrt` takes the square root of a tensor.",
            "`    return torch.sqrt(___) * x0 + torch.sqrt(___) * noise`",
        ],
        why="`torch.sqrt(a) * x0 + torch.sqrt(1 - a) * noise` keeps 0.8 of each point and adds 0.6 of its noise when `a` is 0.64: (1, 0) becomes (1.1, −0.6). With the square roots the spread stays the same at every level, so at level 49 the points look like `torch.randn`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_loss():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The loss of the denoiser

        `denoise_loss(net, x0, t, noise)` gets a network `net`, a batch of clean points `x0`, a level for each point `t`, and noise for each point `noise`, and gives the loss of one training step. Its first line, `a = A_BAR[t].unsqueeze(1)`, looks up the share of each point. Replace the first `...`, after `x =`, with the noisy points, made with `noisy` of Exercise 1; then `guess = net(x, t)` lets the network guess the noise. Replace the second `...`, after `return`, with the mean squared error between `guess` and `noise`. The box knows `T`, `A_BAR` and the course's `noisy`.

        The check calls `denoise_loss(C.NET, C.POINTS, C.LEVELS, C.NOISES)`: an untrained network, four points of the spiral at the levels 0, 10, 25 and 49, and their noise. Then two more batches.
        """),
        L.task("Write the loss of a network that guesses the noise."),
    ])
    return


@app.cell(hide_code=True)
def exercise_loss():
    box_loss = L.code_box("loss", lines=8)
    box_loss
    return (box_loss,)


@app.cell(hide_code=True)
def check_loss(box_loss):
    result_loss = L.check("loss", box_loss.value)
    result_loss
    return (result_loss,)


@app.cell(hide_code=True)
def hints_loss():
    L.hints(
        "loss",
        [
            "Steps 2 and 3 of the recipe: first the noisy points, with the share `a` of each point, then the network's guess, then how far the guess is from the noise.",
            "`noisy(x0, noise, a)` makes the noisy points. The mean squared error squares each difference and takes the mean: `.mean()` of a tensor gives the mean of all its numbers.",
            "`    x = noisy(x0, noise, ___)` and `    return ((guess - ___) ** 2).mean()`",
        ],
        why="`noisy(x0, noise, a)` gives each point the noise of its own level, and `((guess - noise) ** 2).mean()` is the mean squared error over all points and both numbers: 1.2081 for the untrained network of the check.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sample():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The way back

        `sample(net, x)` gets a trained network `net` and points of pure noise `x`, and goes back from level 49 to level 0: `for t in range(T - 1, -1, -1)` goes through the levels from 49 down to 0. At each level `a = A_BAR[t]`, and the network guesses the noise in `x`: `torch.full((len(x),), t)` gives it the level once for every point, since `len(x)` is the number of points. Replace the first `...`, after `clean =`, with the guess of the clean points: the formula of `noisy` undone, with `guess` for the noise. Replace the second `...` with the share of the level one lower, where the step ends. At level 0 the function keeps `clean`.

        The check calls `sample(C.EARLY_NET, C.START)`: the course's network after its first 300 steps, and 5 points of pure noise. Then 8 other points, and a single point.
        """),
        L.task("Go back from pure noise to the spiral, a level at a time."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sample():
    box_sample = L.code_box("sample", lines=12)
    box_sample
    return (box_sample,)


@app.cell(hide_code=True)
def check_sample(box_sample):
    result_sample = L.check("sample", box_sample.value)
    result_sample
    return (result_sample,)


@app.cell(hide_code=True)
def hints_sample():
    L.hints(
        "sample",
        [
            "Step 4 of the recipe: from `guess`, work out the clean points, then mix `guess` back in at one level lower.",
            "`noisy` gave `x = torch.sqrt(a) * clean + torch.sqrt(1 - a) * guess`. Solve that for `clean`: take away the part with the noise, then divide. One level lower than `t` is `t - 1`.",
            "`        clean = (x - torch.sqrt(1 - a) * ___) / torch.sqrt(___)` and `            x = noisy(clean, guess, A_BAR[___])`",
        ],
        why="`(x - torch.sqrt(1 - a) * guess) / torch.sqrt(a)` undoes `noisy` with the guessed noise, and `noisy(clean, guess, A_BAR[t - 1])` mixes that noise back in at the level one lower: 49 times, and at level 0 only `clean` is left. With the network the course trained for 4,000 steps, 88% of the 200 points of the slider end within 0.1 of the spiral.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    Press the button: the course's network trains for 4,000 steps with your `denoise_loss`, on the same batches as the run of the slider. The chart measures the loss every 50 steps, on the same 2,000 noisy points, and beside it you see the points the network makes at that moment, from the same 200 points of pure noise.
    """)
    return


@app.cell(hide_code=True)
def demo_controls():
    train_button = mo.ui.run_button(label="Train my denoiser for 4,000 steps")
    train_button
    return (train_button,)


@app.cell(hide_code=True)
def demo_train(box_loss, result_loss, train_button):
    if not train_button.value:
        _out = mo.md("*Press the button to train the network with your `denoise_loss`.*")
    else:
        _mine = result_loss.state == "correct"
        _fn = C.learner_loss(box_loss.value) if _mine else C.denoise_loss
        _live = L.live(C.demo_labels(L.lang), C.STEPS, role="loss", low=C.DEMO_LOW, high=C.DEMO_HIGH, window=3,
                       key=C.demo_key(L.lang))
        _now = {}
        _live.watch(lambda: C.now_picture(_now["net"], _now["run"]["done"], L.lang))
        _live.line("**Training** …")
        _r = C.demo_run(_fn, _live, L.lang, now=_now)
        if _r == "error":
            _out = _live.stopped("*Your `denoise_loss` gave an error during the run. Does it still pass its check?*")
        elif _r == "slow":
            _out = _live.stopped("*The run took more than two minutes. Does your `denoise_loss` do more work than it needs?*")
        else:
            _end = C.final(_r)
            _who = "your `denoise_loss`" if _mine else "the course's `denoise_loss`, since yours does not pass its check yet"
            _out = mo.vstack([
                L.explore("rewind", "steps", lambda _v: C.rewind_frame(_r, _live, int(_v), L.lang), start=C.STEPS,
                          values=C.REWIND, role="",
                          task="Go back to 0, then forward again: when does the spiral first show, and how much does the loss change after that?"),
                mo.md(f"Run with {_who}. After 4,000 steps, {C.percent(_end['on'], 'en')} of the 200 points lie within 0.1 of the spiral, and the loss is {C.number(_end['loss'], 'en', 2)}."),
            ])
    _out
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    The loss falls fast in the first 50 steps, from 1.02 to 0.39, and then hardly moves: 0.34 after 1,000 steps and 0.31 after 4,000. The points tell another story: 48% of them lie on the spiral after 1,000 steps, and 88% after 4,000. The loss cannot reach 0, since at the lowest levels there is so little noise that it can hardly be told from the small spread of the points around the spiral. So people who train diffusion models look at the samples, not only at the loss.
    """)
    return


@app.cell(hide_code=True)
def text_few():
    mo.md(r"""
    ### Exercise 4. Fewer steps

    Each step of the way back is one pass through the network, and the network of Stable Diffusion is far bigger than this one. Stable Diffusion usually takes 25 to 50 steps, and with LCM-LoRA the course's pipeline took 4. The slider makes points with the network the course trained, in 1 to 50 steps, with the levels spread evenly from 49 to 0.
    """)
    return


@app.cell(hide_code=True)
def explore_few_cell():
    def _frame(n):
        return C.explore_frame("few", int(n), L.lang)

    explore_few = L.explore("few", "steps", _frame, start=1, values=C.FEW, role="",
                            task="Go from 1 step to 50. With how few steps do most points land on the spiral, and where do the points land with 1 step?")
    explore_few
    return


@app.cell(hide_code=True)
def text_after_few():
    mo.md(r"""
    With 10 steps 74% of the points land on the spiral, and with 25 steps 86%, almost as many as with 50. With 1 step, straight from pure noise to the network's guess of the clean points, only 10% do: the points land in a clump inside the spiral.
    """)
    return


@app.cell(hide_code=True)
def choice_one_step_cell():
    choice_one_step = L.choice(
        "one-step",
        question="In one step from pure noise, the network's guess of the clean points lands in a clump inside the spiral, though the same network puts 88% of the points on the spiral in 50 steps. Why?",
        options={
            "right": "From pure noise it can only guess the mean of all the points the noise could hide",
            "levels": "The network learned only the levels with little noise, since training left out the high ones",
            "small": "The squared error punishes big guesses, so the network keeps its guesses small",
            "size": "A network with three hidden layers of 128 neurons is too small to remember where the spiral runs, all at once",
        },
        correct="right",
        why={
            "right": "At level 49 almost nothing of the clean point is left, so a noisy point says hardly anything about where on the spiral it came from. The guess with the smallest squared error is then the mean of all the points it could have come from, and that lies inside the spiral. Each step of the way back goes only part of the way to the guess, and the next guess, with less noise, is sharper.",
            "levels": "Each training step draws a level from 0 to 49 for every point, so the high levels were trained too. What can a guess from pure noise know about where a point came from?",
            "small": "The loss punishes a guess that is far from the noise, big or small: at level 49 the network guesses the noise well, with a loss of 0.007. What can it say about the clean point there?",
            "size": "The same network puts 88% of the points on the spiral in 50 steps, so it does know where the spiral runs. What can a guess from pure noise know about where a point came from?",
        },
    )
    choice_one_step
    return (choice_one_step,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The mean squared error of [One number for how wrong: the loss](/course/open/ml-mse-loss?lang=en) trained a network here to guess noise, a small stack of layers with ReLU like the one of [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en). Like the generator of [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en), a diffusion model draws new examples, but it starts from pure noise and takes the noise away a level at a time. And as in [Reading loss curves](/course/open/torch-loss-curves?lang=en), the curve alone does not tell the whole story: the loss hardly moved while the points kept getting better. The next lesson, *Inside Stable Diffusion: text encoder, denoiser and decoder*, opens up a diffusion model that makes pictures: the same way back, in a small image of numbers, guided by a prompt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_one_step, result_loss, result_noisy, result_sample):
    L.wrap_up(result_noisy, result_loss, result_sample, choice_one_step)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
