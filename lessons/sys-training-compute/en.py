# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-training-compute. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-training-compute", "en")
    C = L.checks   # the 6ND rule, the demo, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Where the time goes: a profiler](/course/open/sys-profiler?lang=en) and [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_timer():
    quick_timer = L.choice(
        "quick-timer",
        question="The PyTorch profiler slows a run down while it measures. You want to know how many seconds one epoch of your training takes. What do you use?",
        options={
            "self": "The self time of all rows of a profile, added up",
            "right": "`time.perf_counter()` before and after the epoch, without the profiler",
            "slowest": "The total time of the slowest row of a profile",
            "count": "The `count` of the DataLoader's row, times the time of one step in a profile of a single step",
        },
        correct="right",
        why={
            "right": "The profiler tells you where the time goes, and `time.perf_counter()`, without the profiler, how long the run takes. This lesson times an epoch that way, to find out how many FLOPs per second your computer really does.",
            "self": "The self times add up to the profiled epoch, and the profiler made that epoch slower: 0.19 to 0.31 seconds, where it took 0.065 seconds without. What measures the run without slowing it down? See [Where the time goes: a profiler](/course/open/sys-profiler?lang=en).",
            "slowest": "The slowest row is one part of the epoch, measured with the profiler on. What gives the time of the whole epoch? See [Where the time goes: a profiler](/course/open/sys-profiler?lang=en).",
            "count": "A profile measures with the profiler on, which makes every step slower. What measures the epoch the way it runs without the profiler? See [Where the time goes: a profiler](/course/open/sys-profiler?lang=en).",
        },
    )
    quick_timer
    return (quick_timer,)


@app.cell(hide_code=True)
def quick_check_hours():
    quick_hours = L.choice(
        "quick-hours",
        question="A training run uses 8 GPUs for 10 days, day and night. How many GPU hours is that?",
        options={
            "days": "80 GPU hours",
            "one": "240 GPU hours",
            "right": "1,920 GPU hours",
            "more": "19,200 GPU hours",
        },
        correct="right",
        why={
            "right": "8 GPUs × 10 days × 24 hours = 1,920 GPU hours. This lesson works out the GPU hours of a run before it starts, from the FLOPs it needs.",
            "days": "80 counts GPU days: 8 GPUs for 10 days. How many hours does a day have? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "one": "240 is the hours of one GPU: 10 days × 24 hours. How many GPUs ran at the same time? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "more": "19,200 is ten times too many. How many hours do 8 GPUs run in 10 days? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
        },
    )
    quick_hours
    return (quick_hours,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Before a training run starts, you want to know how long it takes and what it costs: a minute on your laptop, a night on a rented GPU, or more than you can pay. Labs plan runs of months on thousands of GPUs, and you can plan your own runs the same way, with one rule of thumb and three numbers: the size of the model, how many examples it trains on, and how many FLOPs per second your computer really does.

    **An everyday example.** Before a long drive, you work out the time from the distance and the speed: 300 km at 100 km an hour takes 3 hours. On the road you never drive 100 the whole way, so you add time for traffic and stops. A training run works the same way: the FLOPs are the distance, the FLOP/s of a GPU the speed, and the share of that speed a run really reaches is the traffic.
    """)
    return


@app.cell(hide_code=True)
def predict_counted():
    guess_counted = L.guess(
        "counted",
        question="In *Why AI uses GPUs, and the same code on yours*, you counted about 6 FLOPs per weight per example for a training step: about 20 million for a mini-batch of 64 digits in the digit network. PyTorch can count the FLOPs a step really does. What does it count for one step of 64 digits, do you think?",
        options={
            "same": "About 20 million: the count is exact for a network like this",
            "more": "About 40 million: the step of the optimizer costs as much again",
            "right": "About 13 million: two thirds of it",
            "less": "About 2 million: PyTorch skips most of the work",
        },
        reveal="**About 13 million**: 13,090,816 FLOPs, two thirds of the 19.5 million of the rule. The first layer of the digit network gets the digits themselves, not the output of another layer, so it passes no gradient back: its backward pass costs 2 FLOPs per weight, not 4. And that layer holds 50,176 of the 50,890 parameters. *The idea* below shows where each FLOP goes.",
    )
    guess_counted
    return (guess_counted,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The 6ND rule.** Training on one example costs about 6 FLOPs for each parameter: 2 for the forward pass, where each weight does one multiplication and one addition, and 4 for the backward pass, where each weight is used twice, once for its own gradient and once to pass the gradient back to the layer before. A model with *N* parameters that trains on *D* examples then costs about
        """),
        L.formula(r"\text{FLOPs} \approx 6 \cdot N \cdot D"),
        mo.md(r"""
        This is the **6ND rule**. *D* counts every example the model trains on, epochs included: 10 epochs over 6,000 digits is *D* = 60,000. For a language model, *D* counts tokens. The step of the optimizer comes once per mini-batch, not once per example, and adds a few FLOPs per parameter per step: too few to count.

        **From FLOPs to days.** The specifications of a GPU give the most FLOP/s it can do: an A100 does at most 312 trillion FLOP/s on the numbers large runs train with. A real run reaches a share of that, for large runs about 30 to 50%. Llama 2 70B has 70 billion parameters and trained on 2 trillion tokens: at 312 trillion FLOP/s, that would take 747,863 GPU hours, and its paper reports 1,720,320 GPU hours on A100 GPUs, so the run reached about 43%. The time of a run is its FLOPs divided by what all GPUs together really do in a second:
        """),
        L.formula(r"\text{seconds} = \frac{6 \cdot N \cdot D}{\text{FLOP/s} \times \text{share} \times \text{GPUs}}"),
        mo.md(r"""
        Twice as many GPUs make a run about twice as short, for the same GPU hours, and the GPU hours times the price of one GPU hour give the bill.

        **A compute budget.** Turned around, the rule tells you what fits in a **compute budget**, the FLOPs, GPU hours or money you can spend on a run: *D* = budget / (6 · *N*). With the same budget, a model twice as big trains on half as many examples.

        **Checking the rule.** The rule counts 4 FLOPs per parameter for the backward pass, in every layer. But the first layer of a network gets the examples themselves, and an example needs no gradient, so PyTorch skips the gradient that would go back to it. The picture shows what training on one example costs for each weight: in a layer after another layer, and in the first layer. For the digit network, whose first layer holds 50,176 of its 50,890 parameters, the count is two thirds of the rule; the more layers a network has, the closer it gets. `FlopCounterMode`, from `torch.utils.flop_counter`, counts the FLOPs of everything you run inside `with FlopCounterMode(display=False) as counter:`, and `counter.get_total_flops()` gives the total. It counts the matrix products; the bias, the ReLU, the loss and the step of the optimizer add about 1% more.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **6ND rule** | "six N D rule" | training a model of *N* parameters on *D* examples costs about 6 · *N* · *D* FLOPs | `6 * n * d` |
        | **compute budget** | "kum-PYOOT BUJ-it" | the FLOPs, GPU hours or money you can spend on a run | `budget / (6 * n)` |
        | *D* | "dee" | the number of examples a model trains on, epochs included: tokens for a language model | `examples * epochs` |
        """),
        L.watch_out("An estimate with the most FLOP/s a GPU can do is always too short: no real run reaches them. Use a share, from a short run of your own or from a report such as the 43% of Llama 2."),
        L.watch_out("*D* counts every pass over the data: a digit seen in 10 epochs counts 10 times."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To estimate a training run before it starts:

    1. Count the parameters *N*, and the examples *D* the model trains on: the examples in the data times the epochs.
    2. Multiply: 6 · *N* · *D* FLOPs.
    3. Divide by the FLOP/s of one GPU, by the share of it you expect to reach, and by the number of GPUs: that is the time in seconds, and divided by 24 · 3,600 the time in days.
    4. Multiply the hours by the number of GPUs for the GPU hours, and those by the price of one GPU hour for the bill.
    5. After a short first run, count its FLOPs and time it, and correct the share.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The digit network of the project, checked against the rule: count its parameters, let `FlopCounterMode` count one training step of 64 digits, and time one epoch with `time.perf_counter()`, to see how many FLOPs per second your computer really does. `p.numel()` gives the number of numbers in the tensor `p`, and `X[:64]` the first 64 digits. The network is an `nn.Sequential`: Sequential runs a list of layers one after the other. Running takes a second or two. Run the cell.
    """)
    return


@app.cell
def example_count():
    import time
    import numpy as np
    import torch
    from torch import nn
    from torch.utils.data import DataLoader, TensorDataset
    from torch.utils.flop_counter import FlopCounterMode

    # 1. the digits and the MLP of the project, in a DataLoader that shuffles
    data = np.load("data/qmnist-small.npz")
    X = torch.tensor(data["train_images"], dtype=torch.float32) / 255
    y = torch.tensor(data["train_labels"], dtype=torch.int64)
    loader = DataLoader(TensorDataset(X, y), batch_size=64, shuffle=True)
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(784, 64), nn.ReLU(), nn.Linear(64, 10))
    loss_fn = nn.CrossEntropyLoss()
    opt = torch.optim.SGD(model.parameters(), lr=0.5)

    def step(xb, yb):
        loss = loss_fn(model(xb), yb)
        opt.zero_grad()
        loss.backward()
        opt.step()

    # 2. the parameters N, and one step of 64 digits counted by PyTorch
    params = 0
    for p in model.parameters():
        params = params + p.numel()
    with FlopCounterMode(display=False) as counter:
        step(X[:64], y[:64])
    counted = counter.get_total_flops() / 64     # FLOPs for one digit
    print("parameters:", params)
    print("FLOPs for one digit, by the rule:", 6 * params, " counted:", round(counted))

    # 3. one epoch, timed: the FLOPs your computer really does in a second
    start = time.perf_counter()
    for xb, yb in loader:
        step(xb, yb)
    seconds = time.perf_counter() - start
    print("one epoch:", round(seconds, 3), "seconds")
    print("billions of FLOP/s:", round(counted * len(X) / seconds / 10 ** 9, 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The digit network has 50,890 parameters, so the rule gives 305,340 FLOPs for one digit; PyTorch counts 204,544, two thirds of it. On the course's computer, one epoch took about 0.083 seconds: about 14.8 billion FLOP/s, less than 4% of the 413 billion FLOP/s that a product of two 512 × 512 matrices reached in *How fast is your model? FLOPs, FLOP/s and tokens per second*. Two things take the rest: handing out the mini-batches, which took almost half of the epoch in [Where the time goes: a profiler](/course/open/sys-profiler?lang=en), and matrices too small to keep the computer busy, which the demo below measures. Your computer gives other numbers, and the same computer gives slightly different ones each time: run the cell again and compare.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_flops():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The FLOPs of a run

        `train_flops(n_params, n_examples, epochs)` should give back the FLOPs of a training run by the 6ND rule: a model of `n_params` parameters, trained for `epochs` epochs over `n_examples` examples. Replace the `...`. The check calls `train_flops(50890, 6000, 10)`, ten epochs of the digit network, which should give `18320400000`, and tries other runs, among them GPT-3.
        """),
        L.task("Make `train_flops` give back the FLOPs of the run: 6 for every parameter, for every example, in every epoch."),
    ])
    return


@app.cell(hide_code=True)
def exercise_flops():
    box_flops = L.code_box("flops", lines=3)
    box_flops
    return (box_flops,)


@app.cell(hide_code=True)
def check_flops(box_flops):
    result_flops = L.check("flops", box_flops.value)
    result_flops
    return (result_flops,)


@app.cell(hide_code=True)
def hints_flops():
    L.hints(
        "flops",
        [
            "Step 2 of the recipe: 6 FLOPs for each of the `n_params` parameters, for each of the `n_examples` examples, and that again for each of the `epochs`.",
            "For a model of 1,000 parameters, 100 examples and 1 epoch: 6 · 1,000 · 100 = 600,000 FLOPs. With 3 epochs, three times as many: 1,800,000.",
            "`    return ___ * epochs`",
        ],
        why="`return 6 * n_params * n_examples * epochs`: 6 FLOPs per parameter per example, and *D* is the examples times the epochs. Ten epochs of the digit network: 6 · 50,890 · 60,000 = 18,320,400,000, about 18.3 billion.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_days():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How many days?

        `train_days(flops, flop_per_second, share, gpus)` should give back how many days a run of `flops` FLOPs takes on `gpus` GPUs that each do at most `flop_per_second` FLOP/s, of which the run reaches the part `share`, such as `0.4`. The last line divides the FLOPs by `per_second` and turns the seconds into days. Replace the `...` with the FLOPs that all GPUs together really do in one second. The check calls `train_days(3.15e23, 312e12, 0.4, 1024)`: GPT-3 on 1,024 A100 GPUs. `3.15e23` is how Python writes 3.15 × 10<sup>23</sup>, and `312e12` is 312 × 10<sup>12</sup>. That should give about `28.53`, and the check tries other runs.
        """),
        L.task("Make `per_second` the FLOPs that all GPUs together really do in one second."),
    ])
    return


@app.cell(hide_code=True)
def exercise_days():
    box_days = L.code_box("days", lines=5)
    box_days
    return (box_days,)


@app.cell(hide_code=True)
def check_days(box_days):
    result_days = L.check("days", box_days.value)
    result_days
    return (result_days,)


@app.cell(hide_code=True)
def hints_days():
    L.hints(
        "days",
        [
            "Step 3 of the recipe: one GPU really does its `flop_per_second` times its `share`, and `per_second` counts all `gpus` of them.",
            "A GPU of 100 FLOP/s that reaches a share of 0.5 really does 50 FLOP/s, and 4 of them together 200. A run of 1,000 FLOPs then takes 5 seconds.",
            "`    per_second = ___ * gpus`",
        ],
        why="`per_second = flop_per_second * share * gpus`. On 1,024 A100 GPUs that each really do 0.4 · 312 trillion FLOP/s, the 3.15 × 10<sup>23</sup> FLOPs of GPT-3 take 2,464,881 seconds: 28.5 days, or 701,122 GPU hours.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Counting like PyTorch

        `step_flops(sizes, batch)` should give back the FLOPs of one training step of an MLP with the layer sizes in `sizes`, such as `[784, 64, 10]`, for a mini-batch of `batch` examples, counted the way `FlopCounterMode` counts them. The loop `for i in range(len(sizes) - 1)` goes over the layers, and layer `i` has `weights` weights. Each weight costs 2 FLOPs per example in each of its `passes`: 2 for the first layer, which passes no gradient back, and 3 for every other layer. Replace the `...` so that `flops` grows by the FLOPs of layer `i`. The check calls `step_flops([784, 64, 10], 64)`, which should give `13090816`, and tries other networks.
        """),
        L.task("Make `flops` grow by the FLOPs of each layer, for the whole mini-batch."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count", lines=11)
    box_count
    return (box_count,)


@app.cell(hide_code=True)
def check_count(box_count):
    result_count = L.check("count", box_count.value)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count",
        [
            "Each of the `weights` of a layer costs 2 FLOPs per example, for each of the `batch` examples, in each of its `passes`; add that to `flops`.",
            "A first layer of 10 × 5 = 50 weights, with a mini-batch of 1, costs 2 · 50 · 1 · 2 = 200 FLOPs. With 4 examples, 800.",
            "`        flops = flops + ___`",
        ],
        why="`flops = flops + 2 * weights * batch * passes`. For the digit network, the first layer costs 2 · 50,176 · 64 · 2 = 12,845,056 FLOPs and the second 2 · 640 · 64 · 3 = 245,760, together 13,090,816: what PyTorch counts. The rule gives 6 · 50,890 · 64 = 19,541,760.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### How much of your computer a step uses

    The rule gives days only once you know the share. The demo measures it on your computer for the digit network with four widths of its hidden layer: 16, 64, 256 and 1,024 units. For each, `FlopCounterMode` counts one training step of 64 digits, and `time.perf_counter()` times 30 such steps, without a DataLoader, so the data takes no time. The demo also times a product of two 512 × 512 matrices, as in *How fast is your model? FLOPs, FLOP/s and tokens per second*, as the line to compare with. Press the button; measuring takes a few seconds.
    """)
    return


@app.cell(hide_code=True)
def demo_controls():
    measure_button = mo.ui.run_button(label="Measure on my computer")
    measure_button
    return (measure_button,)


@app.cell(hide_code=True)
def demo_measure(measure_button):
    if not measure_button.value:
        _out = mo.md("*Press the button to measure on your computer.*")
    else:
        _m = C.demo()
        _out = mo.vstack([mo.Html(C.demo_picture(_m, L.lang)), mo.md(C.demo_say(_m, L.lang))])
    _out
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    On the course's computer, a step with 16 hidden units reached 12.2 billion FLOP/s, 3% of the 441 billion FLOP/s of the 512 × 512 product, and a step with 1,024 hidden units 187.5 billion FLOP/s, 43%. Small matrices leave most of the computer idle, and every operation costs some time to start, however little work it has. So a small model reaches a far smaller share than a large one, and a share measured on one model says little about a model ten times as wide. The numbers also move from run to run: on the course's computer, the product alone went from 304 to 600 billion FLOP/s in five runs. Measure more than once before you plan with a share.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_budget():
    mo.md(r"""
    ### Exercise 4. A compute budget

    Your compute budget is the FLOPs of 10 epochs of the digit network: about 18.3 billion by the 6ND rule. A network with a hidden layer of 256 units has four times as many parameters.
    """)
    return


@app.cell(hide_code=True)
def choice_budget_cell():
    choice_budget = L.choice(
        "budget",
        question="By the rule, how many epochs over the 6,000 digits fit in the same budget for the larger network?",
        options={
            "ten": "10 epochs: a budget counts epochs, not parameters",
            "forty": "40 epochs: four times as many parameters learn four times as fast",
            "five": "5 epochs: half as many digits",
            "right": "2.5 epochs: a quarter as many digits",
        },
        correct="right",
        why={
            "right": "The rule: FLOPs = 6 · N · D. With four times N and the same FLOPs, D is a quarter: 15,000 digits, 2.5 epochs. In time, the larger network costs less than four times as much on the course's computer, because its wider layer uses more of the computer, as the demo showed. Whether 2.5 epochs of it beat 10 epochs of the small one, only a run can tell.",
            "ten": "The FLOPs of an epoch grow with the parameters: an epoch of the larger network costs four times as much. How many of those epochs fit in the same budget?",
            "forty": "Every parameter costs 6 FLOPs per example, so more parameters cost more FLOPs for each digit. How many epochs of four times the cost fit in the budget?",
            "five": "Four times as many parameters make each epoch four times as expensive, not twice. What is a quarter of 10 epochs?",
        },
    )
    choice_budget
    return (choice_budget,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Where the time goes: a profiler](/course/open/sys-profiler?lang=en) showed where the time of a run goes once it runs; the 6ND rule tells you before the run how much work there is, and the GPU hours and the bill of [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en) follow from it. The rule needs a share, and the demo showed that the share depends on the size of the matrices. That ends the module on training fast. The next lesson is *Quick or cheap: the latency and the cost of an answer*: what a model costs once people use it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_budget, result_count, result_days, result_flops):
    L.wrap_up(result_flops, result_days, result_count, choice_budget)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
