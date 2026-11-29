# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-measure-energy. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-measure-energy", "en")
    C = L.checks   # the power samples, the carbon intensities, the runs of the digit MLP, the demo, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [How much energy does one answer cost?](/course/open/sys-energy-per-answer?lang=en) and [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_wh():
    quick_wh = L.choice(
        "quick-wh",
        question="A training run uses 7,200 joules. How many watt-hours is that?",
        options={
            "kilo": "7.2 Wh: 7,200 divided by 1,000",
            "right": "2 Wh: 7,200 divided by 3,600 joules per watt-hour",
            "minutes": "120 Wh: 7,200 divided by 60 seconds",
            "times": "25,920,000 Wh: 7,200 times 3,600, the seconds in an hour",
        },
        correct="right",
        why={
            "right": "One watt-hour is 1 watt for 3,600 seconds: 3,600 joules. So 7,200 joules are 2 Wh. This lesson measures the joules of your own training.",
            "kilo": "Dividing by 1,000 gives kilojoules. How many joules make one watt-hour? See [How much energy does one answer cost?](/course/open/sys-energy-per-answer?lang=en).",
            "minutes": "Dividing by 60 gives watt-minutes. How many seconds does an hour have? See [How much energy does one answer cost?](/course/open/sys-energy-per-answer?lang=en).",
            "times": "A watt-hour is more energy than a joule, so there are fewer of them. Do you multiply or divide by 3,600? See [How much energy does one answer cost?](/course/open/sys-energy-per-answer?lang=en).",
        },
    )
    quick_wh
    return (quick_wh,)


@app.cell(hide_code=True)
def quick_check_accuracy():
    quick_accuracy = L.choice(
        "quick-accuracy",
        question="Your digit MLP reads 929 of the 1,000 test digits right. What does `(pred == y_test).float().mean().item()` give?",
        options={
            "right": "0.929: the share of the test digits that the MLP reads right",
            "count": "929: the number of test digits read right",
            "percent": "92.9: the accuracy in percent",
            "miss": "0.071: the share of the test digits that the MLP reads wrong, as `mean` counts the misses",
        },
        correct="right",
        why={
            "right": "`pred == y_test` is True for each digit read right, `.float()` makes each True a 1, and `.mean()` gives the share: 0.929. This lesson counts that as 92.9 points.",
            "count": "`.mean()` divides the number of ones by the number of digits. What does 929 divided by 1,000 give? See [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).",
            "percent": "Nothing in the line multiplies by 100. What does the mean of 929 ones and 71 zeros give? See [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).",
            "miss": "`pred == y_test` is True where the guess and the label agree. Which digits give a 1? See [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).",
        },
    )
    quick_accuracy
    return (quick_accuracy,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    An estimate on paper is a start, but what does your own training use? Two numbers give the answer: how long the run takes, and how much power your computer draws meanwhile. Tools such as CodeCarbon and Zeus measure both, and papers and leaderboards print their results for models side by side. This lesson shows how such a tool works, what it can and cannot see, and how you compare runs and models by their energy.

    **An everyday example.** To find out what a washing machine uses, read the electricity meter just before a wash and just after it: the difference is the energy of the wash, as long as nothing else ran meanwhile. Processors and GPUs keep such a meter too.
    """)
    return


@app.cell(hide_code=True)
def predict_estimate():
    guess_estimate = L.guess(
        "estimate",
        question="ML.ENERGY measured the energy that GPUs really used while AI models answered, and compared it with an estimate that counts the most power the GPU may draw, from its datasheet, for the whole time. How far off was that estimate at most, do you think?",
        options={
            "close": "About right: within a tenth",
            "low": "Up to half too low",
            "right": "Up to 4.1 times too high",
            "hundred": "Up to 100 times too high, as a GPU waits most of the time",
        },
        reveal="**Up to 4.1 times too high**, for the small model CodeGemma 2B on H100 GPUs (Jae-Won Chung and others, *The ML.ENERGY Benchmark*, 2025). A GPU seldom draws its most power, least of all for a small model. A number from a datasheet is a ceiling, not a measurement.",
    )
    guess_estimate
    return (guess_estimate,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Energy is power times time.** One joule is 1 watt for one second, so a computer that draws 40 watts for 30 seconds uses 40 × 30 = 1,200 joules. You time a training with `time.perf_counter()`: read it just before the training and just after it, so that loading the data and drawing pictures do not count.

        **Measuring the energy.** **Energy measurement** of a run needs its power as well, and a tool has three ways to find it. It reads an **energy counter**: Intel and AMD processors keep one, called RAPL, which Linux shows as files under `/sys/class/powercap/`, and NVIDIA GPUs keep one that programs read through NVIDIA's library NVML. Read before and after the run, the difference is the energy, as with the electricity meter; on many Linux computers only the administrator may read the RAPL files. Or it takes **power samples**: it reads the power every few seconds and counts each reading until the next one. Or it guesses, from the type of the processor and how busy it is.

        **CodeCarbon and Zeus.** CodeCarbon, a Python package anyone may use, reads RAPL where it can and takes a sample every 15 seconds by default. Where it cannot read the processor, it guesses from its TDP (the power the maker builds its cooling for) and how busy it is, and for a processor it does not know, it takes 4 watts for each thread. The memory it guesses at about 5 W per module, and a GPU it cannot read, it does not count at all. Zeus, from the ML.ENERGY team at the University of Michigan, measures the time and the energy of GPUs. The course installs neither: in the exercises you do what they do, by hand.

        **Carbon intensity.** The **carbon intensity** of electricity is how many grams of CO2 are emitted for each kilowatt-hour; it differs by country and by hour, with how much of the power comes from the sun and the wind. In the Netherlands it was 262 grams per kWh on average in 2025, from 57 grams in the cleanest hour, on 16 September, to 534 in the dirtiest, on 22 April (Electricity Maps, with the electricity from abroad counted in). Where CodeCarbon does not know the country, it takes the world average of 475 grams. The grams of a run are its kilowatt-hours times the carbon intensity.

        **Energy per point of accuracy.** A bigger network or a longer training often buys a little accuracy with a lot of energy. Divide the energy of a run by its accuracy in points, an accuracy of 92.9% being 92.9 points, and you can compare runs on the same task: the **energy per point of accuracy**.

        **Leaderboards for energy.** A leaderboard for energy measures many models the same way: the same task, the same hardware, the same tool. The ML.ENERGY Leaderboard gives the GPU energy per answer of each model, measured with Zeus, beside its accuracy; in a study of 46 models on H100 and B200 GPUs (January 2026), an answer in the task *problem solving* took 4,625 joules on average, and an answer in a text conversation 184. The AI Energy Score of Hugging Face (since February 2025) measures the GPU energy of 1,000 examples of a task on H100 GPUs and gives each model 1 to 5 stars within its task: the range from the lowest to the highest energy is cut into five equal parts, and the stars are worked out again at every update.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **energy measurement** | "EN-er-jee MEZH-er-ment" | finding the energy of a run from its time and its power, read from a counter, sampled or guessed | `energy_wh` |
        | **energy counter** | "EN-er-jee KOWN-ter" | a number a processor or GPU keeps of the energy it has used; read before and after, the difference is the energy | |
        | **power sample** | "POW-er SAM-pul" | one reading of the power, counted until the next reading | `w` |
        | **carbon intensity** | "KAR-bun in-TEN-si-tee" | the grams of CO2 for each kilowatt-hour of electricity, different by country and by hour | `intensity` |
        | **energy per point of accuracy** | "EN-er-jee per point uv AK-yur-uh-see" | the energy of a run divided by its accuracy in points | `per_point` |
        """),
        L.watch_out("Ask what a number counts. RAPL counts the processor and NVML the GPU; neither counts the screen, the rest of the computer, or the cooling of a data center. A plug-in energy meter between the wall socket and the computer counts the whole computer."),
        L.watch_out("A guess is not a measurement. Write down how you got the power: read, sampled, or guessed from a datasheet. A guess from the most power a chip may draw can be several times too high."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To measure the energy of your own run:

    1. Read `time.perf_counter()` just before and just after the training: the difference is the seconds.
    2. Find the power: read an energy counter where you can, sample the power every few seconds, or guess, and say that you guessed.
    3. Joules are watts times seconds; divide by 3,600 for watt-hours, and by 1,000 more for kilowatt-hours.
    4. Multiply the kilowatt-hours by the carbon intensity of your grid at that hour: the grams of CO2.
    5. To compare runs or models on the same task, divide the energy by the accuracy in points.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The digit MLP of [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en), ten epochs, timed. `nn.Sequential(...)` puts layers one after the other, so `model` has the same layers as `DigitsMLP(64)`, without a class of its own. Whether you can read an energy counter differs from computer to computer, so the cell guesses the power as CodeCarbon does for a processor it does not know: 4 W for each thread, with `os.cpu_count()` giving the number of threads of your processor. The training takes a second or two. Run the cell.
    """)
    return


@app.cell
def example_measure():
    import os
    import time
    import numpy as np
    import torch
    from torch import nn
    from torch.utils.data import DataLoader, TensorDataset

    # 1. the digits, and the MLP of the digit project: 784 pixels, 64 hidden units, 10 logits
    data = np.load("data/qmnist-small.npz")
    X = torch.tensor(data["train_images"], dtype=torch.float32) / 255
    y = torch.tensor(data["train_labels"], dtype=torch.int64)
    X_test = torch.tensor(data["test_images"], dtype=torch.float32) / 255
    y_test = torch.tensor(data["test_labels"], dtype=torch.int64)
    loader = DataLoader(TensorDataset(X, y), batch_size=64, shuffle=True)
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(784, 64), nn.ReLU(), nn.Linear(64, 10))
    loss_fn = nn.CrossEntropyLoss()
    opt = torch.optim.SGD(model.parameters(), lr=0.5)

    # 2. ten epochs, with the clock read just before and just after
    torch.manual_seed(2)
    before = time.perf_counter()
    for epoch in range(10):
        for xb, yb in loader:
            loss = loss_fn(model(xb), yb)
            opt.zero_grad()
            loss.backward()
            opt.step()
    seconds = time.perf_counter() - before

    # 3. the accuracy on the test digits, in eval mode and without a graph
    model.eval()
    with torch.no_grad():
        accuracy = (model(X_test).argmax(dim=1) == y_test).float().mean().item()

    # 4. the power, guessed as CodeCarbon does: 4 W for each thread
    watts = 4 * os.cpu_count()
    joules = watts * seconds
    print("seconds:", round(seconds, 2), "  watts, guessed:", watts)
    print("joules:", round(joules, 1), "  watt-hours:", round(joules / 3600, 4))
    print("accuracy:", round(accuracy, 3), "  joules per point:", round(joules / (100 * accuracy), 3))
    print("grams of CO2 at 262 grams per kWh:", round(joules / 3600 / 1000 * 262, 5))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    On the course's computer, with 4 threads, the training took about 0.74 seconds: 16 W times 0.74 s is about 12 joules, 0.0033 Wh, and the MLP read 929 of the 1,000 test digits right, so 0.127 joules per point. A kettle of 2,000 W uses that much energy in less than a hundredth of a second. Your numbers differ with your computer, and the 4 W per thread is a guess: your processor may draw less or more.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_energy():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. From power samples to watt-hours

        A tool that samples the power reads the watts every few seconds and counts each reading for that many seconds. `energy_wh(watts, every)` should give back the watt-hours of a run from `watts`, a list of power samples in watts, one every `every` seconds. `joules` starts at 0, and the loop takes the samples one by one as `w`. Replace the `...` so that `joules` grows by the joules of each sample; the last line turns joules into watt-hours. The check calls `energy_wh(SAMPLES, 15)`, with `SAMPLES = [14, 41, 43, 42, 44, 25, 42, 19]`: a two-minute training on a laptop, sampled every 15 seconds as CodeCarbon does by default, made up. That should give `1.125`.
        """),
        L.task("Make `energy_wh` give back the watt-hours of a run from its power samples."),
    ])
    return


@app.cell(hide_code=True)
def exercise_energy():
    box_energy = L.code_box("energy", lines=6)
    box_energy
    return (box_energy,)


@app.cell(hide_code=True)
def check_energy(box_energy):
    result_energy = L.check("energy", box_energy.value)
    result_energy
    return (result_energy,)


@app.cell(hide_code=True)
def hints_energy():
    L.hints(
        "energy",
        [
            "For each sample `w`, add to `joules` the joules of that sample: `w` watts for `every` seconds.",
            "Two samples of 10 W and 20 W, one every 3 seconds: 10 × 3 + 20 × 3 = 90 joules, which are 0.025 Wh.",
            "`        joules = joules + ___`",
        ],
        why="`joules = joules + w * every` counts each sample for the seconds until the next one, and adds its joules to the joules so far. The eight samples of the laptop give 4,050 joules: about 1.13 Wh.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_grams():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Grams of CO2, hour by hour

        A long run lasts hours, each with its own carbon intensity. `grams_co2(wh, intensity)` should give back the grams of CO2 of a run from two lists of the same length: `wh[i]` is the watt-hours the run uses in hour `i`, and `intensity[i]` the carbon intensity of that hour in grams per kWh. `grams` starts at 0, and the loop goes through the hours as `i`, with `range(len(wh))`. Replace the `...` so that `grams` grows by the grams of each hour. The check calls `grams_co2([300, 300, 300, 150], [420, 380, 300, 260])`: a GPU of 300 W for three hours and a half, in an evening as the grid gets cleaner. That should give `369`.
        """),
        L.task("Make `grams_co2` give back the grams of CO2 of a run, hour by hour."),
    ])
    return


@app.cell(hide_code=True)
def exercise_grams():
    box_grams = L.code_box("grams", lines=6)
    box_grams
    return (box_grams,)


@app.cell(hide_code=True)
def check_grams(box_grams):
    result_grams = L.check("grams", box_grams.value)
    result_grams
    return (result_grams,)


@app.cell(hide_code=True)
def hints_grams():
    L.hints(
        "grams",
        [
            "For each hour `i`, add to `grams` the kilowatt-hours of that hour, `wh[i]` divided by 1,000, times `intensity[i]`.",
            "500 Wh in an hour at 200 grams per kWh: 0.5 kWh × 200 = 100 grams. A second hour of 500 Wh at 100 grams adds 50 grams.",
            "`        grams = grams + ___ * intensity[i]`",
        ],
        why="`grams = grams + wh[i] / 1000 * intensity[i]` turns the watt-hours of each hour into kilowatt-hours and multiplies them by the carbon intensity of that hour. The evening run emits 369 grams of CO2; the same energy at a steady 475 grams, CodeCarbon's world average, would give 499 grams.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_point():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Joules per point of accuracy

        `per_point(joules, accuracy)` should give back a dict with, for each run `name` in `joules`, its joules per point of accuracy: `joules[name]` is the energy of the run, and `accuracy[name]` its accuracy as a share, such as `0.929`; 92.9% is 92.9 points. `result` starts empty. Replace the `...` so that `result[name]` gets the joules per point of that run. The check calls `per_point(JOULES, ACCURACY)` with four runs of the digit MLP on the course's computer, at 16 W: `JOULES = {"mlp16": 12.0, "mlp64": 11.8, "mlp256": 49.9, "mlp1024": 78.6}` and `ACCURACY = {"mlp16": 0.902, "mlp64": 0.929, "mlp256": 0.937, "mlp1024": 0.939}`. The number in each name is the number of hidden units. `"mlp64"` should get about `0.127`.
        """),
        L.task("Make `per_point` give back the joules per point of accuracy of each run."),
    ])
    return


@app.cell(hide_code=True)
def exercise_point():
    box_point = L.code_box("point", lines=6)
    box_point
    return (box_point,)


@app.cell(hide_code=True)
def check_point(box_point):
    result_point = L.check("point", box_point.value)
    result_point
    return (result_point,)


@app.cell(hide_code=True)
def hints_point():
    L.hints(
        "point",
        [
            "For each `name`, give `result[name]` the energy `joules[name]` divided by the points of accuracy: `accuracy[name]` times 100.",
            "A run of 93 joules with an accuracy of 0.93 has 93 points: 93 / 93 = 1 joule per point.",
            "`        result[name] = joules[name] / ___`",
        ],
        why="`result[name] = joules[name] / (100 * accuracy[name])` divides the energy by the points. The brackets matter: without them, Python divides by 100 and then multiplies by the accuracy. The MLP with 64 hidden units costs 0.127 joules per point, the one with 1,024 units 0.837: 6.6 times as much, for 1 point more.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Sampled every few seconds

    The power of the two-minute laptop training of exercise 1, second by second, made up. Choose how many seconds a tool waits between two samples, from 1 to 60. The thin line is the power each second; the blocks are what the tool counts, each sample held until the next one. What it counts is the area of the blocks; the energy is the area under the line.
    """)
    return


@app.cell(hide_code=True)
def demo_every():
    L.explore("every", "seconds between samples", lambda _v: C.frame(_v, L.lang), start=15, values=C.DEMO_VALUES, role="",
              task="Go from 1 to 60 seconds: at which interval is the count furthest off, and which part of the run does it miss?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    At 60 seconds, the first sample falls before the training starts, at 14 W, and counts for a whole minute of training: the tool counts 0.967 Wh, 17% too little. At 15 seconds, one sample falls in a short pause of the training, and the count is 3.8% too low. A short run gets few samples, so one unlucky sample weighs a lot. An energy counter adds up every moment: read before and after, it misses nothing in between.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_stars():
    mo.md(r"""
    ### Exercise 4. What the stars say

    The AI Energy Score gives one model for summaries 5 stars, and another 2 stars, in the same task.
    """)
    return


@app.cell(hide_code=True)
def choice_stars_cell():
    choice_stars = L.choice(
        "stars",
        question="What do the stars tell you?",
        options={
            "better": "That the first writes better summaries, as the stars rate the model as a whole",
            "right": "That the first used less GPU energy for the same 1,000 examples, compared with the other models of the task",
            "half": "That the first uses less than half the energy of the second, as 5 is more than twice 2",
            "forever": "That the first keeps its 5 stars at the next update too, as the energy of a model on the same task and the same GPU stays the same",
        },
        correct="right",
        why={
            "right": "The stars compare GPU energy within one task, against the other models measured for it. They say nothing about how good the summaries are: for that, you put the energy beside the accuracy, as with the energy per point of accuracy.",
            "better": "The stars come from the GPU energy alone. Which number would say how good the summaries are?",
            "half": "The stars cut the range from the lowest to the highest energy into five equal parts. Do 5 and 2 stars say how many times as much the second model uses?",
            "forever": "The stars are worked out again at every update, as new models join. What happens to a model with 5 stars when many new models use even less?",
        },
    )
    choice_stars
    return (choice_stars,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [How much energy does one answer cost?](/course/open/sys-energy-per-answer?lang=en) estimated energy from FLOPs; this lesson measures it: the seconds of a run times its power, read from a counter, sampled or guessed, and the grams of CO2 from the carbon intensity of the grid. Per point of accuracy, you see what a little more accuracy costs, as on the leaderboards for energy. The next lesson is *What a GPU really costs: total cost of ownership*: the energy becomes one of the costs of a GPU, beside its price and the years it lasts.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_stars, result_energy, result_grams, result_point):
    L.wrap_up(result_energy, result_grams, result_point, choice_stars)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
