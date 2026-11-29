# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-profiler. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-profiler", "en")
    C = L.checks   # the profile of the lesson, the demo, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [How fast is your model? FLOPs, FLOP/s and tokens per second](/course/open/sys-how-fast?lang=en) and [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_clock():
    quick_clock = L.choice(
        "quick-clock",
        question="Two readings of `time.perf_counter()`, right before and right after one call of a function, give 3.21402 and 3.21455. How long did the call take?",
        options={
            "clock": "3.21455 seconds: the second reading, as the clock counts from the moment the function was called",
            "right": "530 µs: the difference, 0.00053 seconds",
            "digits": "53 µs: the last digits, 455 minus 402",
            "ms": "0.53 seconds",
        },
        correct="right",
        why={
            "right": "The clock counts in seconds: 3.21455 − 3.21402 = 0.00053 seconds, or 530 µs. Only the difference of two readings means something. In this lesson, a profiler reads the clock around every operation of a training step.",
            "clock": "`time.perf_counter()` counts from a moment of its own, not from the call. What tells you how long the call took? See [How fast is your model? FLOPs, FLOP/s and tokens per second](/course/open/sys-how-fast?lang=en).",
            "digits": "The readings are in seconds, so the fifth decimal counts steps of 10 µs. How many µs are 0.00053 seconds? See [How fast is your model? FLOPs, FLOP/s and tokens per second](/course/open/sys-how-fast?lang=en).",
            "ms": "0.53 seconds would be half a second. Is the difference of the two readings that large? See [How fast is your model? FLOPs, FLOP/s and tokens per second](/course/open/sys-how-fast?lang=en).",
        },
    )
    quick_clock
    return (quick_clock,)


@app.cell(hide_code=True)
def quick_check_batches():
    quick_batches = L.choice(
        "quick-batches",
        question="Your MLP of the project trains on 6,000 digits, in mini-batches of 64 from a DataLoader. How many mini-batches does one epoch have?",
        options={
            "size": "64, as many as fit in a mini-batch",
            "right": "94: 93 full ones and a last one of 48",
            "exact": "93.75: 6,000 divided by 64",
            "all": "6,000: the DataLoader hands out the digits one at a time, in a shuffled order",
        },
        correct="right",
        why={
            "right": "6,000 / 64 = 93.75: 93 full mini-batches hold 5,952 digits, and the last 48 digits make a 94th, smaller one. This lesson counts the time of those 94 steps.",
            "size": "64 is the number of digits in one mini-batch. How many of those fit in 6,000 digits? See [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).",
            "exact": "A mini-batch holds whole digits. What happens to the 48 digits that are left after 93 full mini-batches? See [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).",
            "all": "The DataLoader hands out 64 digits at a time, and the MLP takes one step for each mini-batch. How many steps make one epoch? See [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).",
        },
    )
    quick_batches
    return (quick_batches,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A training that takes twice as long costs twice as much: twice the electricity, or twice the rent of the computer. Before you make it faster, you need to know where its time goes, and a guess is often wrong: the part that looks heavy is not always the part that takes the time. This lesson measures it, operation by operation, in one epoch of the digit MLP of your project, and then speeds up the part that takes the most time.

    **An everyday example.** The battery screen of a phone lists which apps used the battery today, each with its share. The app you would name first is often not at the top: a map that ran in the background may have used more than the game you played for an hour.
    """)
    return


@app.cell(hide_code=True)
def predict_matrix():
    guess_matrix = L.guess(
        "matrix",
        question="One epoch of the digit MLP of the project runs on the course's computer, with a DataLoader and mini-batches of 64. What share of its time goes to the matrix products of its two layers, forward and backward, do you think?",
        options={
            "most": "About 90%: a neural network is mostly matrix products, so they take almost all of the time",
            "half": "About 50%: half of the time, the rest goes to the other steps",
            "right": "About 12%: an eighth of the time",
            "none": "Less than 1%: on a modern CPU they take no time",
        },
        reveal="**About 12%**: in the profile of this lesson, the two matrix products take 10.1 of the 83.1 ms. Almost half of the time goes to handing out the mini-batches. Where the time really goes is often not where you expect it, and so you measure it.",
    )
    guess_matrix
    return (guess_matrix,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **What a profiler measures.** A **profiler** runs your program and measures how long each part of it takes. PyTorch has one built in: everything you run inside `with profile() as prof:` is measured, operation by operation, and `prof.key_averages()` then gives one row for each kind of operation, with the times of all its calls added up. A row has a `key`, the name of the operation; a `count`, how often it ran; the **self time**, `self_cpu_time_total`, the time of the operation's own work; and the **total time**, `cpu_time_total`, its own work plus that of the operations it calls. Both times are in µs.

        **Self time and total time.** Operations call other operations. `aten::linear`, the operation behind `nn.Linear`, calls `aten::t`, which turns the weights around, and `aten::addmm`, the matrix product with the bias added. In the profile of this lesson, its total time is 8.5 ms and its self time 0.3 ms: almost all of its time goes to the operations it calls. Added up, the total times count the same work several times; the self times of all rows add up to the time of the run, each moment once. So the exercises use the self time. The picture shows the row that hands out the mini-batches: of its 48.1 ms, 20.5 ms are its own work, and the rest goes to `aten::select`, which takes one digit out of the tensor, and `aten::stack`, which puts 64 of them together.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Names in a profile.** Rows that start with `aten::` are PyTorch's own operations, written in C++. Other rows are labels around a piece of Python: the DataLoader labels the handing out of each mini-batch, `enumerate(DataLoader)#_SingleProcessDataLoaderIter.__next__`, and the optimizer its step, `Optimizer.step#SGD.step`. You can add labels of your own: everything inside `with record_function("data"):` gets a row called `data`, with its total time. The demo of this lesson labels the four parts of a training step that way.

        **Measure, speed up, measure again.** Speed up the row with the most self time first. An operation that takes 7% of the time saves at most 7%, however fast you make it; one that takes a quarter can save a quarter. The profiler slows the run down while it measures: one epoch of this lesson takes 0.065 seconds without it and 0.19 to 0.31 seconds with it. So the profiler tells you where the time goes, and `time.perf_counter()`, without the profiler, how much faster a change made the run.

        **On a GPU.** On a GPU, PyTorch hands each operation over to the GPU and goes on with the next line of Python at once, without waiting until the GPU is done; the GPU works through the operations afterwards, in order. The PyTorch profiler can record the time on the GPU as well, and NVIDIA's Nsight Systems draws a timeline of what the CPU and the GPU did at each moment. The worked example and the demo of this lesson stay on the CPU, where every computer can follow them.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **profiler** | "PROH-fy-ler" | a program that runs your code and measures how long each part of it takes | `profile()` |
        | **self time** | "self tyme" | the time an operation spends on its own work, without the operations it calls | `self_cpu_time_total` |
        | **total time** | "TOH-tul tyme" | the time of an operation together with the operations it calls | `cpu_time_total` |
        """),
        L.watch_out("Operations that run very often get the most of the profiler's own time added: `aten::select` runs 12,000 times in one epoch. The shares of a profile point to the slow part; time a speed-up without the profiler."),
        L.watch_out("The first profile of a program also measures the profiler starting up: on the course's computer, it added 169 ms to the first operation of the epoch. Run once to warm up, as the worked example does, and profile more than once before you trust a number."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out where the time of a training goes:

    1. Run the code once to warm up, so the costs of starting up are out of the way.
    2. Profile a part that is like the whole, such as one epoch or a few steps, inside `with profile() as prof:`.
    3. Work out the share of each row of `prof.key_averages()` in the self time, and look at the largest shares.
    4. Speed up the row with the largest share first.
    5. Time the run again without the profiler, and profile again: the slowest row may now be another one.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    One epoch of the digit MLP of the project, profiled: the digits and the network as in the project, an epoch to warm up, an epoch inside `with profile() as prof:`, and every row with more than 5% of the self time, with its share and how often it ran. The network is an `nn.Sequential`: Sequential runs a list of layers one after the other, so the network needs no class of its own. Running takes a second or two. Run the cell.
    """)
    return


@app.cell
def example_profile():
    import numpy as np
    import torch
    from torch import nn
    from torch.profiler import profile
    from torch.utils.data import DataLoader, TensorDataset

    # 1. the digits and the MLP of the project, in a DataLoader that shuffles
    data = np.load("data/qmnist-small.npz")
    X = torch.tensor(data["train_images"], dtype=torch.float32) / 255
    y = torch.tensor(data["train_labels"], dtype=torch.int64)
    loader = DataLoader(TensorDataset(X, y), batch_size=64, shuffle=True)
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(784, 64), nn.ReLU(), nn.Linear(64, 10))
    loss_fn = nn.CrossEntropyLoss()
    opt = torch.optim.SGD(model.parameters(), lr=0.5)

    def epoch():
        for xb, yb in loader:
            loss = loss_fn(model(xb), yb)
            opt.zero_grad()
            loss.backward()
            opt.step()

    # 2. warm up: the first epoch and the first profile pay for starting up
    with profile():
        epoch()

    # 3. profile one epoch
    with profile() as prof:
        epoch()

    # 4. one row per operation: the self time of all rows, then each row above 5% of it
    rows = prof.key_averages()
    total = 0
    for op in rows:
        total = total + op.self_cpu_time_total
    print("self time of the epoch:", round(total / 1000, 1), "ms in", len(rows), "rows")
    for op in rows:
        share = 100 * op.self_cpu_time_total / total
        if share > 5:
            print(op.key, round(share, 1), "% of the time,", op.count, "calls")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    On the course's computer, the epoch had 83.1 ms of self time, in 60 rows. Six rows took more than 5%: the DataLoader's own work 24.6%, 95 times, once for each of the 94 mini-batches and once more to find that none are left; `aten::select` 13.1%, 12,000 times, twice for each digit, once for its pixels and once for its label; the matrix product `aten::addmm` 7.6%; `aten::cat` 7.1%; `aten::as_strided` 6.2%; and `Optimizer.step#SGD.step` 5.3%. Your computer gives other numbers, and the same computer gives slightly different ones each time: run the cell again and compare.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_slowest():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The slowest operation

        `slowest(rows)` should give back the `key` of the row with the most self time. In the check, each row is a small object with the four attributes of a row of `key_averages()` that this lesson uses: `key`, `count`, `self_cpu_time_total` and `cpu_time_total`. The check writes one as `Row(key, count, self time, total time)`, such as `Row("mm", 2, 300, 310)`. `best` starts at the first row, and the loop goes through all of them as `row`. Replace the `...` with a condition that is true when `row` has more self time than `best`; then `best` becomes `row`. The check calls `slowest(ROWS)`, with `ROWS` the 60 rows of one epoch on the course's computer. That should give `"enumerate(DataLoader)#_SingleProcessDataLoaderIter.__next__"`.
        """),
        L.task("Make `slowest` give back the name of the row with the most self time."),
    ])
    return


@app.cell(hide_code=True)
def exercise_slowest():
    box_slowest = L.code_box("slowest", lines=7)
    box_slowest
    return (box_slowest,)


@app.cell(hide_code=True)
def check_slowest(box_slowest):
    result_slowest = L.check("slowest", box_slowest.value)
    result_slowest
    return (result_slowest,)


@app.cell(hide_code=True)
def hints_slowest():
    L.hints(
        "slowest",
        [
            "Compare the self time of `row`, its `self_cpu_time_total`, with the self time of `best`: `best.self_cpu_time_total`. Use `>` for more.",
            "In a table with `Row(\"load\", 10, 20, 900)` and `Row(\"mm\", 2, 300, 310)`, the slowest row is `\"mm\"`: 300 µs of its own work, against 20 µs for `\"load\"`, although `\"load\"` has the larger total time.",
            "`        if ___ > best.self_cpu_time_total:`",
        ],
        why="`if row.self_cpu_time_total > best.self_cpu_time_total:` keeps the row with the most self time so far. In the profile of the lesson, that is the DataLoader's own work, with 20.5 ms.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shares():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The share of each row

        `shares(rows)` should give back a dict with the share of each row in the self time of the whole run, in percent, with the `key` of the row as its key. The first loop adds up the `self_cpu_time_total` of all rows in `total`; the second loop goes through the rows again as `row`, and `out` starts as an empty dict. Replace the `...` with the share of `row` in percent. The check calls `shares(ROWS)`; for the slowest row, that should give about `24.63`. Shares of the whole add up to 100.
        """),
        L.task("Make `shares` give back the share of each row in the self time, in percent."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shares():
    box_shares = L.code_box("shares", lines=9)
    box_shares
    return (box_shares,)


@app.cell(hide_code=True)
def check_shares(box_shares):
    result_shares = L.check("shares", box_shares.value)
    result_shares
    return (result_shares,)


@app.cell(hide_code=True)
def hints_shares():
    L.hints(
        "shares",
        [
            "The share of `row` is its self time as a part of `total`, times 100; it goes into `out` under the name of the row: `out[row.key]`.",
            "With `Row(\"a\", 1, 30, 30)` and `Row(\"b\", 2, 10, 50)`, `total` is 40, and the shares are 30 / 40 × 100 = 75 and 10 / 40 × 100 = 25.",
            "`        out[row.key] = 100 * ___`",
        ],
        why="`out[row.key] = 100 * row.self_cpu_time_total / total` gives each row its part of the self time, in percent. The eight largest rows take 72% together.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_speedup():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Ten times as fast

        `after_speedup(rows, key, faster)` should give back the self time of the whole run, in µs, when only the operation with the name `key` runs `faster` times as fast, and every other operation stays the same. The loop adds up the self time of each `row` in `total`; the `else` adds the whole `self_cpu_time_total` of every other row. Replace the `...` so that `total` grows by what is left of the self time of the row with the name `key`. The check calls `after_speedup(ROWS, "aten::addmm", 10)`: the matrix product ten times as fast. That should give about `77421.3`, of the 83,067 µs of the whole epoch.
        """),
        L.task("Make `after_speedup` give back the self time of the run with one operation `faster` times as fast."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speedup():
    box_speedup = L.code_box("speedup", lines=9)
    box_speedup
    return (box_speedup,)


@app.cell(hide_code=True)
def check_speedup(box_speedup):
    result_speedup = L.check("speedup", box_speedup.value)
    result_speedup
    return (result_speedup,)


@app.cell(hide_code=True)
def hints_speedup():
    L.hints(
        "speedup",
        [
            "An operation that runs `faster` times as fast takes its self time divided by `faster`; add that to `total`.",
            "An operation of 300 µs that runs 10 times as fast takes 30 µs: with `Row(\"mm\", 2, 300, 310)` and two other rows of 20 and 40 µs, the run goes from 360 to 90 µs.",
            "`            total = total + ___`",
        ],
        why="`total = total + row.self_cpu_time_total / faster` counts the faster operation at a tenth of its time. Ten times as fast, aten::addmm saves 7% of the epoch; the DataLoader's own work would save 22%.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Where the time of your epoch goes

    The profile points to the data: handing out the mini-batches takes almost half of the epoch. The demo profiles one epoch of the digit network on your computer, twice: once with the DataLoader of the worked example, and once with own slices, which take the 64 indices of each mini-batch as a slice of a shuffled order and pick all 64 digits out of the tensors in one operation. With `record_function`, each step gets four labeled parts: the data, the forward pass, the backward pass and the optimizer. Then the demo times both epochs again, without the profiler. Press the button; measuring takes a few seconds.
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
    On the course's computer, one epoch takes 71 ms with the DataLoader and 40 ms with own slices, without the profiler: 1.8 times as fast, with the same network and the same 94 steps. With the profiler on, the data took 51.0 ms with the DataLoader and 6.4 ms with the slices; the DataLoader picks the 64 digits of a mini-batch one at a time and stacks them. Now the backward pass is the largest part: profile again, and the slowest row is another one.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_gpu():
    mo.md(r"""
    ### Exercise 4. A clock on a GPU

    On a computer with an NVIDIA GPU, someone times one forward pass of a larger network with `time.perf_counter()` right before and right after `model(xb)`, and gets 0.05 ms. The PyTorch profiler, recording the GPU as well, says that the forward pass keeps the GPU busy for 2 ms.
    """)
    return


@app.cell(hide_code=True)
def choice_gpu_cell():
    choice_gpu = L.choice(
        "gpu",
        question="Where does the difference come from?",
        options={
            "profiler": "The profiler is wrong: it adds about 2 ms of its own work to every operation it measures, so the 0.05 ms of the clock is right",
            "right": "Python goes on as soon as the work is handed over to the GPU, so the clock stops before the GPU is done",
            "fast": "The GPU did the forward pass in 0.05 ms, and then waited 2 ms for the next step",
            "cpu": "The clock measures the CPU and the profiler the GPU, and the two run at different speeds",
        },
        correct="right",
        why={
            "right": "PyTorch hands the work over to the GPU and goes on at once; the GPU works through it afterwards. The clock measured the handing over. To time work on a GPU with a clock, you wait until the GPU is done before you read the clock again; a later lesson shows how.",
            "profiler": "The profiler slows a run down, but here the clock measured something else. What does Python do right after it hands work over to the GPU?",
            "fast": "The profiler counts the time in which the GPU works, not the time it waits. Does Python wait for the GPU before it reads the clock the second time?",
            "cpu": "Both measure time, in the same seconds. What did the clock time: the work on the GPU, or something that happened before it?",
        },
    )
    choice_gpu
    return (choice_gpu,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [How fast is your model? FLOPs, FLOP/s and tokens per second](/course/open/sys-how-fast?lang=en) timed a whole step with a clock, and [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en) trained the digit network of this lesson. A profiler splits the time of a step over its operations, so you see where it goes before you change anything: here almost half went to handing out the mini-batches, and a change in the data made the epoch 1.8 times as fast. The next lesson is *Counting the compute of a training run: 6ND*: how much compute a whole training needs, before you start it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_gpu, result_shares, result_slowest, result_speedup):
    L.wrap_up(result_slowest, result_shares, result_speedup, choice_gpu)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
