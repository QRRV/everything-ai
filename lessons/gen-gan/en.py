# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-gan. Route: course/route/lessen/generatief.yaml. Checks, the GAN, the recorded runs and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-gan", "en")
    C = L.checks   # the eight spots, the two networks, the recorded runs and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Scoring probabilities with the log: log loss](/course/open/ml-log-loss?lang=en) and [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_log_loss():
    quick_log_loss = L.choice(
        "quick-log-loss",
        question="A model gives probability 0.9 that an example has label 1, and its label is 0. What is the log loss of that one example?",
        options={
            "right": "−log(0.1), about 2.3",
            "near": "−log(0.9), about 0.1",
            "plain": "0.9, the probability itself",
            "zero": "0, since the model gave an answer",
        },
        correct="right",
        why={
            "right": "With label 0 the model gave 1 − 0.9 = 0.1 to what really happened, and log loss is the surprise of that: −log(0.1), about 2.3. In this lesson the discriminator's loss for a fake is exactly this: a fake has label 0.",
            "near": "−log(0.9) is the loss when the label is 1. Here the label is 0: what probability did the model give to that? See [Scoring probabilities with the log: log loss](/course/open/ml-log-loss?lang=en).",
            "plain": "Log loss takes −log of a probability: which probability did the model give to what really happened? See [Scoring probabilities with the log: log loss](/course/open/ml-log-loss?lang=en).",
            "zero": "Log loss is 0 only when the model gave probability 1 to what really happened. See [Scoring probabilities with the log: log loss](/course/open/ml-log-loss?lang=en).",
        },
    )
    quick_log_loss
    return (quick_log_loss,)


@app.cell(hide_code=True)
def quick_check_generative():
    quick_generative = L.choice(
        "quick-generative",
        question="What does a generative model do once it has learned from its examples?",
        options={
            "right": "It draws new examples that are spread like the ones it learned from",
            "label": "It gives every new example the label of the training example most like it",
            "copy": "It gives back the training examples it saw most often, in a new order",
        },
        correct="right",
        why={
            "right": "A generative model learns how its examples are spread and draws new ones from that, such as new digits from 50 groups. The GAN of this lesson draws new points, and learns where to put them in another way.",
            "label": "Giving a label is what a classifier does. What did the generator of digits make? See [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en).",
            "copy": "A copy is what a generative model should avoid: the nearest training example showed whether a drawn digit was new. See [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en).",
        },
    )
    quick_generative
    return (quick_generative,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Until diffusion models, the subject of the next lesson, took over around 2021, the sharpest generated images came from generative adversarial networks, or GANs: in 2019 StyleGAN made photos of faces of people who do not exist that were hard to tell from real photos. The trick of a GAN is that a network learns what looks real from a second network, which learns at the same time, instead of from a fixed score. The trick lives on: Stable Diffusion's autoencoder, which turns its small latent image into pixels, was trained with a discriminator beside it. This lesson builds a GAN in PyTorch on points in a ring, and shows why GANs are known to be hard to train.

    **An everyday example.** A forger makes banknotes, and a cashier checks them. Each time the cashier catches a fake, the forger learns what gave it away; each time a fake gets through, the cashier learns to look closer. In the 2014 paper on GANs, Ian Goodfellow and colleagues compare the two networks to forgers and the police in the same way.
    """)
    return


@app.cell(hide_code=True)
def predict_tell():
    guess_tell = L.guess(
        "tell",
        question="Suppose the generator gets so good that its fakes are spread over the ring exactly like the real points. What is the best the discriminator can say for each point?",
        options={
            "right": "0.5 for every point",
            "sure": "1 for the real points and 0 for the fakes",
            "zero": "0 for every point: all of them could be fake",
        },
        reveal="**0.5 for every point.** A fake and a real point at the same place look the same, so the discriminator cannot do better than a coin: 0.5 for every point. Its loss is then −log 0.5 for the real points plus −log(1 − 0.5) for the fakes: 2 log 2, about 1.39. In a GAN that works, the discriminator's loss stays near that number while the fakes get better: neither network wins.",
    )
    guess_tell
    return (guess_tell,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two networks, one game.** A **generative adversarial network**, or GAN, has two networks. The **generator** turns random numbers into a fake example: here 2 numbers from `torch.randn` go in, and a point (x, y) comes out. The **discriminator** gets a point and gives one number; `torch.sigmoid` of that number is the probability that the point is real. Both are small networks as in [Layers as modules: nn.Linear](/course/open/torch-nn-module?lang=en), with two hidden layers of 32 neurons and ReLU. The real points lie around eight spots in a ring, at a distance of 2 from the middle.
        """),
        mo.Html(C.game_picture("en")),
        mo.md(r"""
        **Taking turns.** Each step takes a batch of 128 real points and 128 random numbers, and the generator makes 128 fakes from them. First the discriminator takes a step: its loss is the log loss of [Scoring probabilities with the log: log loss](/course/open/ml-log-loss?lang=en), with label 1 for the real points and label 0 for the fakes. Then the generator takes a step on the same fakes, judged by the discriminator as it is after its step: its loss is the log loss of its fakes with label 1, the answer it wants. With `p_real` and `p_fake` for what the discriminator says, and a mean over the n points of a batch:
        """),
        L.formula(r"[[loss:\mathcal{L}_D]] = -\frac{1}{n} \sum \log [[pred:p_{\text{real}}]] - \frac{1}{n} \sum \log (1 - [[pred:p_{\text{fake}}]]) \qquad [[loss:\mathcal{L}_G]] = -\frac{1}{n} \sum \log [[pred:p_{\text{fake}}]]"),
        mo.md(r"""
        So the generator learns where the real points are only through the discriminator: it never gets a real point itself.

        **Cutting the way back.** In the discriminator's turn only the discriminator should learn. But `fake` remembers that the generator made it, so `backward` would go on into the generator's weights. `fake.detach()` gives the same numbers without that way back. In the generator's turn the way back is just what is needed: the gradient goes from the loss through the discriminator into the generator, and only the generator's optimizer takes a step.

        **No winner.** When the fakes are spread like the real points, the discriminator cannot do better than 0.5 for every point, and its loss is 2 log 2, about 1.39. So the losses of a GAN do not go down to 0 as in [Reading loss curves](/course/open/torch-loss-curves?lang=en): they go up and down while the two networks chase each other.

        ### New words and symbols

        | Word | What it means | Example |
        |---|---|---|
        | **generative adversarial network** (GAN) | a generative model of two networks trained against each other: a generator makes fakes, and a discriminator tells them from real examples | the GAN of this lesson, on eight spots in a ring |
        | **generator** | the network of a GAN that turns random numbers into a fake example | `G(z)`: 2 random numbers in, a point out |
        | **discriminator** | the network of a GAN that gives the probability that an example is real | `torch.sigmoid(D(points))` |
        | `torch.randn(n, 2)` | a tensor of `n` rows of 2 random numbers around 0, most of them between −2 and 2 | `z = torch.randn(128, 2)` |
        | `torch.sigmoid(x)` | the sigmoid of every number of a tensor: between 0 and 1 | `torch.sigmoid(torch.tensor([0.0]))` is `tensor([0.5000])` |
        | `torch.log(p)` | the log of every number of a tensor | `torch.log(p_real)` |
        | `fake.detach()` | the same numbers, without the way back to what made them: `backward` stops there | `D(fake.detach())` |
        | `torch.optim.Adam(params, lr=0.005, betas=(0.5, 0.999))` | an optimizer like SGD that sets the size of the step of every weight by itself; [Adam](/course/open/opt-adam?lang=en) explains how | the optimizer of both networks here |

        The slider replays the course's run of this GAN, 1,000 steps of the code you write in Exercise 3. It shows 200 fakes, always from the same random numbers, the real points as open circles, and as a gray background what the discriminator says: darker where it says real.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_ring_cell():
    def _frame(n):
        return C.explore_frame("adam", int(n), L.lang)

    explore_ring = L.explore("ring", "steps", _frame, start=0, values=C.RING_STOPS, role="",
                             task="Go from 0 to 1,000 steps. At every stop, where does the discriminator say real, and where are the fakes at the next stop?")
    explore_ring
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    The fakes go where the discriminator says real, and soon the discriminator says fake there: the dark background moves away from the fakes, and the fakes follow it. After 500 steps the fakes go around the ring, through the spots and between them; after 1,000 steps most of them sit on a spot, since the discriminator keeps saying fake between the spots.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To train a GAN:

    1. Make a generator, random numbers in and an example out, and a discriminator, an example in and one number out. Give each its own optimizer.
    2. For every step, take a batch of real examples and a batch of random numbers, and make the fakes: `fake = G(z)`.
    3. The discriminator's turn: `torch.sigmoid` of its output for the real examples and for `fake.detach()`, log loss with label 1 for the real ones and label 0 for the fakes, then `zero_grad`, `backward` and `step` of its optimizer.
    4. The generator's turn: `torch.sigmoid(D(fake))` again, with the discriminator as it is now, log loss with label 1, then `zero_grad`, `backward` and `step` of the generator's optimizer.
    5. Look at the fakes, not only at the losses: a discriminator's loss near 2 log 2 means it cannot tell, and fakes on only a few places mean the generator found a few that fool the discriminator.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 and 2 of the recipe, and the discriminator's first judgment. `C.nets()` makes the course's generator `G` and discriminator `D`, before any training, and `C.real_points(4)` draws 4 real points. Run the cell.
    """)
    return


@app.cell
def example_gan():
    import torch

    G, D = C.nets()
    torch.manual_seed(0)
    real = C.real_points(4)
    z = torch.randn(4, 2)
    fake = G(z)
    print(real)
    print(fake)
    print(fake.detach())
    # what the discriminator says: the probability that each point is real
    p_real = torch.sigmoid(D(real))
    p_fake = torch.sigmoid(D(fake))
    print(p_real)
    print(p_fake)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The 4 real points lie near the spots, at a distance of about 2 from the middle. The 4 fakes of the untrained generator lie close together near (−0.15, 0), in the middle of the ring. `grad_fn=<AddmmBackward0>` after the fakes says that the way back to the generator is still there; `fake.detach()` prints the same numbers without it. The untrained discriminator says between 0.46 and 0.48 for all 8 points: it cannot tell them apart yet. Its loss for these points is close to 2 log 2; in Exercise 1 you write the function that works it out.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_dloss():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The discriminator's loss

        `d_loss(p_real, p_fake)` gets the probabilities the discriminator gives to a batch of real points and to a batch of fakes, as tensors, and gives the discriminator's loss as one number. Replace the first `...`, after `loss_real =`, with the log loss of the real points, with label 1, as a mean, and the second, after `loss_fake =`, with the log loss of the fakes, with label 0, as a mean.

        The check calls `d_loss(C.P_REAL, C.P_FAKE)`: what a discriminator says for four real points, 0.9, 0.6, 0.8 and 0.7, and for four fakes, 0.2, 0.5, 0.1 and 0.4. Then three made-up pairs, one with 0.5 for both.
        """),
        L.task("Write the loss of a GAN's discriminator."),
    ])
    return


@app.cell(hide_code=True)
def exercise_dloss():
    box_dloss = L.code_box("dloss", lines=7)
    box_dloss
    return (box_dloss,)


@app.cell(hide_code=True)
def check_dloss(box_dloss):
    result_dloss = L.check("dloss", box_dloss.value)
    result_dloss
    return (result_dloss,)


@app.cell(hide_code=True)
def hints_dloss():
    L.hints(
        "dloss",
        [
            "Step 3 of the recipe: log loss is −log of the probability of the right answer, as a mean. For a real point the right answer is real, label 1; for a fake it is fake, label 0.",
            "`torch.log(p_real)` gives the log of every probability, and `.mean()` their mean. For a fake, the probability of the right answer is not what the discriminator says, but 1 minus that.",
            "`    loss_real = -torch.log(___).mean()` and `    loss_fake = -torch.log(1 - ___).mean()`",
        ],
        why="`-torch.log(p_real).mean()` is small when the discriminator says close to 1 for the real points, and `-torch.log(1 - p_fake).mean()` is small when it says close to 0 for the fakes: 0.2990 and 0.3831 here, together 0.6821.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gloss():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The generator's loss

        `g_loss(p_fake)` gets the probabilities the discriminator gives to a batch of fakes, and gives the generator's loss: the log loss of the fakes as if they had label 1, the answer the generator wants. Replace the `...` after `loss =`.

        The check calls `g_loss(C.P_FAKE)`, the four fakes of Exercise 1. Then three made-up tensors.
        """),
        L.task("Write the loss of a GAN's generator."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gloss():
    box_gloss = L.code_box("gloss", lines=6)
    box_gloss
    return (box_gloss,)


@app.cell(hide_code=True)
def check_gloss(box_gloss):
    result_gloss = L.check("gloss", box_gloss.value)
    result_gloss
    return (result_gloss,)


@app.cell(hide_code=True)
def hints_gloss():
    L.hints(
        "gloss",
        [
            "Step 4 of the recipe: the generator wants the discriminator to say real for its fakes. Its loss is the log loss of the fakes with label 1.",
            "With label 1, log loss is −log of the probability itself, as a mean: just as for the real points in Exercise 1.",
            "`    loss = -torch.log(___).mean()`",
        ],
        why="`-torch.log(p_fake).mean()` is large when the discriminator says close to 0 for the fakes, and goes down as the fakes fool it: 1.3804 for the four fakes.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_train():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Take turns

        `train(G, D, reals, zs)` trains a GAN: for every batch of real points `real` and random numbers `z`, a step of the discriminator and then a step of the generator, as the two comments mark. `zip(reals, zs)` gives the batches in pairs, one from each list at a time. It gives back the losses of every step, as pairs. The box uses the course's `d_loss` and `g_loss`, which give the same as yours. Replace the first `...`, in the discriminator's turn, with the fakes without the way back to the generator, and the second, in the generator's turn, with the fakes with that way back.

        The check calls `train(G, D, reals, zs)` with the networks of the worked example and the course's first 500 batches of 128 points: the run of the slider up to step 500. Then two short runs with other networks and batches.
        """),
        L.task("Train a generator and a discriminator in turns."),
    ])
    return


@app.cell(hide_code=True)
def exercise_train():
    box_train = L.code_box("train", lines=24)
    box_train
    return (box_train,)


@app.cell(hide_code=True)
def check_train(box_train):
    result_train = L.check("train", box_train.value)
    result_train
    return (result_train,)


@app.cell(hide_code=True)
def hints_train():
    L.hints(
        "train",
        [
            "Steps 3 and 4 of the recipe: in the discriminator's turn, `backward` should stop before the generator; in the generator's turn, it should go through the discriminator into the generator.",
            "Which method in *New words and symbols* gives the same numbers without the way back? The generator's turn needs `fake` just as it is.",
            "`        p_fake = torch.sigmoid(D(fake.___()))` and `        p_fake = torch.sigmoid(D(___))`",
        ],
        why="`D(fake.detach())` lets the discriminator learn without touching the generator, and keeps the way back for the generator's turn; `D(fake)` then sends the gradient through the discriminator into the generator. After 500 steps the fakes go around the ring.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    Press the button: your `train` runs the GAN of this lesson for 1,000 steps, the run of the slider. The chart measures both losses every 10 steps, on the 200 real points and 200 fakes of the picture beside it.
    """)
    return


@app.cell(hide_code=True)
def demo_controls():
    train_button = mo.ui.run_button(label="Train my GAN for 1,000 steps")
    train_button
    return (train_button,)


@app.cell(hide_code=True)
def demo_train(box_train, result_train, train_button):
    if not train_button.value:
        _out = mo.md("*Press the button to let your `train` run the GAN.*")
    else:
        _mine = result_train.state == "correct"
        _fn = C.learner_train(box_train.value) if _mine else C.train
        _live = L.live(C.demo_labels(L.lang), C.STEPS, role="loss", low=C.DEMO_LOW, high=C.DEMO_HIGH, window=3,
                       key=C.demo_key(L.lang))
        _now = {}
        _live.watch(lambda: C.now_picture(_now["G"], _now["D"], _now["run"]["done"], L.lang))
        _live.line("**Training** …")
        _r = C.demo_run(_fn, _live, L.lang, now=_now)
        if _r == "error":
            _out = _live.stopped("*Your `train` gave an error during the run. Does it still pass its check?*")
        elif _r == "slow":
            _out = _live.stopped("*The run took more than two minutes. Does your `train` do more work than it needs?*")
        else:
            _end = C.final(_r)
            _who = "your `train`" if _mine else "the course's `train`, since yours does not pass its check yet"
            _out = mo.vstack([
                L.explore("rewind", "steps", lambda _v: C.rewind_frame(_r, _live, int(_v), L.lang), start=C.STEPS,
                          values=C.REWIND, role="",
                          task="Go back to 0, then forward again: at which step do the fakes first reach a spot, and can you see that in the chart?"),
                mo.md(f"Run with {_who}. After 1,000 steps, {_end['spots']} of the 8 spots have at least 5 fakes on them, and {C.percent(_end['on'], 'en')} of the fakes lie within 0.4 of a spot."),
            ])
    _out
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    The chart hardly shows how good the fakes are. The discriminator's loss stays mostly between 1.0 and 1.4, near 2 log 2, while the fakes go from a cloud in the middle to all eight spots. Neither network wins, and that is how it should be: the loss of a GAN is not a score of its fakes, so people who train GANs look at what the generator makes.
    """)
    return


@app.cell(hide_code=True)
def text_collapse():
    mo.md(r"""
    ### Exercise 4. When the fakes crowd together

    GANs are known for going wrong. The slider shows the same GAN, with the same networks and the same batches, trained for 2,000 steps with plain SGD, `torch.optim.SGD` with a learning rate of 0.1, instead of Adam. Metz and colleagues (2016) used a ring of eight spots like this one to show how a GAN can hop from spot to spot.
    """)
    return


@app.cell(hide_code=True)
def explore_collapse_cell():
    def _frame(n):
        return C.explore_frame("sgd", int(n), L.lang)

    explore_collapse = L.explore("collapse-run", "steps", _frame, start=0, values=C.COLLAPSE_STOPS, role="",
                                 task="Go from 0 to 2,000 steps. How many spots have fakes at each stop, and where does the discriminator say real?")
    explore_collapse
    return


@app.cell(hide_code=True)
def text_after_collapse():
    mo.md(r"""
    With SGD the generator finds a few spots that fool the discriminator and puts all its fakes there. Then the discriminator says fake on those spots and real on the empty ones, and the fakes move on together: they hop around the ring and do not stay spread out. This is **mode collapse**, a GAN that makes only a few kinds of output; a GAN for photos of faces then makes the same few faces again and again. Only the optimizer differs from the run with Adam: GANs are touchy, and a small change in the optimizer or the learning rate can decide whether one works.
    """)
    return


@app.cell(hide_code=True)
def choice_collapse_cell():
    choice_collapse = L.choice(
        "collapse",
        question="With plain SGD, the fakes crowd onto a few spots, though the generator is the same network that covers all eight spots with Adam. Why does nothing in the training push the generator to spread its fakes out?",
        options={
            "right": "Its loss only asks if each fake fools the discriminator, not if the fakes together cover every spot",
            "small": "A network with 32 neurons per layer can learn only three spots at a time",
            "few": "The empty spots have too few real points for the discriminator to notice them",
            "won": "The discriminator has won: it tells every fake from a real point, so the generator gets no gradient at all",
        },
        correct="right",
        why={
            "right": "The generator's loss is a mean over its fakes, and each fake only has to fool the discriminator as it is now. A few spots where that works are enough; nothing in the loss counts the spots that stay empty. Fixes for GANs add exactly that, such as a discriminator that looks at a whole batch of fakes at once.",
            "small": "With Adam the same network, with 32 neurons per layer, covers all eight spots. What does the generator's loss ask of each fake?",
            "few": "Every spot has an eighth of the real points, and the discriminator does notice the empty spots: it says real there. What does the generator's loss ask of each fake?",
            "won": "The discriminator's loss stays well above 0, and the fakes keep moving: the generator still gets a gradient. What does its loss ask of each fake?",
        },
    )
    choice_collapse
    return (choice_collapse,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The log loss of [Scoring probabilities with the log: log loss](/course/open/ml-log-loss?lang=en) became the score of two networks here, one for each turn, and the loss curve of [Reading loss curves](/course/open/torch-loss-curves?lang=en) turned out to say little about a GAN. Like the generator of [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en), a GAN draws new examples, but it learns where to put them from a second network instead of by counting. [Adam](/course/open/opt-adam?lang=en) explains the optimizer that kept this GAN steady. The next lesson, *From noise to a picture, step by step*, trains a diffusion model on points in a spiral: a generator without a discriminator, which learns to remove noise.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_collapse, result_dloss, result_gloss, result_train):
    L.wrap_up(result_dloss, result_gloss, result_train, choice_collapse)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
