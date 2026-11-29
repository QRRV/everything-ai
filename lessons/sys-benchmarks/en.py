# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-benchmarks. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-benchmarks", "en")
    C = L.checks   # the MLPerf results, the top ten of the TOP500, the demo, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [GPU generations: from Volta to Blackwell](/course/open/sys-gpu-generations?lang=en) and [Reading an abstract, a figure and a results table](/course/open/res-figure-and-table?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_flops():
    quick_flops = L.choice(
        "quick-flops",
        question="The V100 of 2017 does 125 trillion 16-bit FLOP/s, the B200 of 2024 does 2,250 trillion. How many times as many is that?",
        options={
            "diff": "2,125 times: 2,250 minus 125",
            "right": "18 times: 2,250 divided by 125",
            "double": "About 2 times, as each generation doubles them",
            "bytes": "About 281 times, the FLOPs per byte read",
        },
        correct="right",
        why={
            "right": "2,250 / 125 = 18. This lesson reads lists that compare whole systems, not only their chips.",
            "diff": "2,125 trillion is how many more, a difference. How many times does 125 fit in 2,250? See [GPU generations: from Volta to Blackwell](/course/open/sys-gpu-generations?lang=en).",
            "double": "From the V100 to the B200 are three generations, and each did more than double. What is 2,250 divided by 125? See [GPU generations: from Volta to Blackwell](/course/open/sys-gpu-generations?lang=en).",
            "bytes": "281 is how many FLOPs the B200 can do for each byte it reads from its memory. Which two numbers does the question compare? See [GPU generations: from Volta to Blackwell](/course/open/sys-gpu-generations?lang=en).",
        },
    )
    quick_flops
    return (quick_flops,)


@app.cell(hide_code=True)
def quick_check_table():
    quick_table = L.choice(
        "quick-table",
        question="A results table puts Model Y's 89.5 in bold as the best score. Y was measured only on the easy half of the test set, the other models on the full test set. What do you do?",
        options={
            "right": "Leave Y out, and compare only the rows measured on the full test set",
            "bold": "Trust the bold: the authors know their own table best",
            "halve": "Halve Y's score, as Y saw half of the test set",
            "mean": "Take the mean of all four scores, so that no row wins by luck and the table becomes one number",
        },
        correct="right",
        why={
            "right": "A table compares rows measured under the same conditions. This lesson does the same with lists of computers.",
            "bold": "Bold shows what the authors want you to see. Were all the rows measured in the same way? See [Reading an abstract, a figure and a results table](/course/open/res-figure-and-table?lang=en).",
            "halve": "A score on the easy half is not twice a score on the full set. Which rows were measured in the same way? See [Reading an abstract, a figure and a results table](/course/open/res-figure-and-table?lang=en).",
            "mean": "A mean mixes Y's easier test into every model's number. Which rows can you compare as they are? See [Reading an abstract, a figure and a results table](/course/open/res-figure-and-table?lang=en).",
        },
    )
    quick_table
    return (quick_table,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Every chip maker calls its newest chip the fastest, and every lab says its computer is the biggest. Claims like these can only be compared on a shared test: the same model trained to the same quality, or the same calculation on every computer. This lesson reads the three lists that people quote most: MLPerf for training models, the TOP500 for supercomputers, and the Green500 for energy. Each says something true, and each leaves something out.

    **An everyday example.** The fuel use of a new car is measured on a fixed test drive, so that two cars can be compared. Your own drives may use more, and a car that was never tested has no number at all. The lists in this lesson work the same way.
    """)
    return


@app.cell(hide_code=True)
def predict_speed():
    guess_speed = L.guess(
        "speed",
        question="NVIDIA trained DeepSeek-V3, a language model with 671 billion parameters, to MLPerf's quality target in 8.03 minutes on 1,024 GPUs. On ten times as many GPUs, 10,240, how many times as fast was it, do you think?",
        options={
            "slow": "About 1.5 times",
            "right": "About 6 times",
            "ten": "10 times",
            "more": "About 15 times: a bigger system also gets a faster network",
        },
        reveal="**About 6 times**: 1.38 minutes, 5.8 times as fast, in round v6.1 of MLPerf of November 2026 (MLCommons and NVIDIA). Ten times the GPUs did not make the run ten times as fast: a part of the work does not split over more GPUs, and the GPUs wait for each other. So this lesson divides by the size of a system before it compares results.",
    )
    guess_speed
    return (guess_speed,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **MLPerf.** **MLPerf** is a set of benchmarks from MLCommons, a group of chip makers, other companies and universities. In MLPerf Training, a system trains a fixed model, such as Llama 3.1 8B, until it reaches a fixed quality, and its result is the number of minutes that took: fewer is better. A new round comes out twice a year; round v6.1 of November 2026 had 250 results on 153 systems. In the **closed division**, everyone trains the same model in the same way, so that results can be compared; the open division allows changes. Each result names the GPUs it used, from 8 to more than 10,000, and only the companies that choose to send in results appear.

        **TOP500.** Since 1993, the **TOP500** has listed the 500 fastest supercomputers twice a year, in June and November. Every system runs the same test, **HPL**, which solves a huge set of equations with 64-bit numbers, and the list ranks the systems by their Rmax: the FLOP/s they reach on HPL. A PFLOP/s is 1,000 trillion FLOP/s. Since June 2026, LineShine, at the National Supercomputing Center in Shenzhen in China, has been first, with 2,198 PFLOP/s on processors without GPUs. The list also gives the power each system used during the test, in kW, when its owner reports it.

        **Green500.** The **Green500** takes the systems of the TOP500 that report their power and ranks them by FLOP/s per watt, written in GFLOP/s per watt: billions of FLOP/s for each watt. A system that does the same work with less power climbs. In November 2026, KAIROS was first, with 73.28 GFLOP/s per watt; on the TOP500 it is number 472.

        **Divide by the size.** A bigger system finishes sooner, so the fastest result is often simply the biggest. Before you compare two results, divide by their size: GPUs times minutes gives the GPU hours a run used, and FLOP/s divided by watts gives the work per watt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **MLPerf** | "EM-el-perf" | a set of benchmarks that times how long systems take to train or run fixed models to a fixed quality | `minutes` |
        | **closed division** | "klohzd di-VIZH-un" | the part of MLPerf in which everyone trains the same model in the same way | |
        | **TOP500** | "top five hundred" | the 500 fastest supercomputers, listed twice a year by the FLOP/s they reach on HPL | `rmax` |
        | **HPL** | "H P L" | the test of the TOP500: a huge set of equations, solved with 64-bit numbers | |
        | **Green500** | "green five hundred" | the systems of the TOP500 that report their power, ranked by FLOP/s per watt | `per_watt` |
        """),
        L.watch_out("A list shows only who took part. Many large computers for AI never run HPL or send in MLPerf results, so their owners can claim anything about them."),
        L.watch_out("Compare MLPerf results within one round: between rounds, the benchmarks and the software change."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To read a list of results:

    1. Read what the test measures: which model or calculation, which quality, which numbers, and whether fewer or more is better.
    2. Compare only rows of the same list: the same round and benchmark, and in MLPerf the closed division.
    3. Divide by the size: GPUs times minutes gives GPU hours, and FLOP/s divided by watts gives FLOP/s per watt.
    4. Ask what the list leaves out: the systems that did not take part, numbers other than 64-bit ones, and the price.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    NVIDIA sent in three results for DeepSeek-V3 in round v6.1: 31.40 minutes on 256 GPUs, 8.03 minutes on 1,024 and 1.38 minutes on 10,240. In the ideal case, four times the GPUs would make the run four times as fast. The cell compares each result with the one on 256 GPUs: how many times the GPUs, how many times as fast, and which share of the ideal that is. Run the cell.
    """)
    return


@app.cell
def example_scaling():
    runs = [(256, 31.40), (1024, 8.03), (10240, 1.38)]   # GPUs, minutes
    base_gpus, base_minutes = runs[0]
    for gpus, minutes in runs:
        times_gpus = gpus / base_gpus
        times_faster = base_minutes / minutes
        share = 100 * times_faster / times_gpus
        print(gpus, "GPUs:", times_gpus, "times the GPUs,",
              round(times_faster, 2), "times as fast,", round(share), "% of the ideal")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    From 256 to 1,024 GPUs, the run got 3.91 times as fast with 4 times the GPUs: 98% of the ideal. With 10,240 GPUs, 40 times as many as 256, it got 22.75 times as fast: 57%. Beyond some size, the GPUs spend more of their time waiting for each other, and each one does less of the work. The first place in minutes went to the biggest system, and it used the most GPU time.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_hours():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The GPU hours of a result

        A result in MLPerf gives the number of GPUs and the minutes the run took. `gpu_hours(gpus, minutes)` should give back the GPU hours of the run: each of the `gpus` GPUs counts every minute, and 60 minutes make an hour. Replace the `...` so that `hours` gets them. The check calls `gpu_hours(128, 14.073931)`: Crusoe's result for Llama 3.1 8B on 128 MI355X GPUs in round v6.1. That should give about `30.02`.
        """),
        L.task("Make `gpu_hours` give back the GPU hours of a run."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hours():
    box_hours = L.code_box("hours", lines=4)
    box_hours
    return (box_hours,)


@app.cell(hide_code=True)
def check_hours(box_hours):
    result_hours = L.check("hours", box_hours.value)
    result_hours
    return (result_hours,)


@app.cell(hide_code=True)
def hints_hours():
    L.hints(
        "hours",
        [
            "Multiply `gpus` by the minutes for the GPU minutes, and give `hours` the GPU hours. An hour is longer than a minute, so there are fewer of them.",
            "Crusoe's 8 GPUs for 78.3 minutes: 8 × 78.3 = 626.7 GPU minutes, which is about 10.4 GPU hours.",
            "`    hours = gpus * ___`",
        ],
        why="`hours = gpus * minutes / 60` counts every minute of every GPU, in hours. Crusoe's 128 GPUs: 30.02 GPU hours for 14.1 minutes; AMD's 8 GPUs: 9.73 GPU hours for 72.9 minutes.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_watt():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. FLOP/s per watt

        The check's list `TOP10` holds the ten fastest systems of the TOP500 of November 2026, in their order on the list. Each system is a dict with `"name"`, `"rmax"`, its Rmax in PFLOP/s, and `"power"`, the kW it used during the test, as the TOP500 gives them; the list begins with `{"name": "LineShine", "rmax": 2198.4, "power": 42220}`. Eagle, a system of Microsoft, did not report its power, so its `"power"` is `0`. `per_watt(systems)` should give back a dict with the GFLOP/s per watt of each system that reported its power, under its name; `result` starts empty. A PFLOP/s is a million GFLOP/s, and a kW is 1,000 watts. Replace the `...`: for each `s` in `systems` whose `s["power"]` is above 0, put its GFLOP/s per watt in `result` under `s["name"]`. The check calls `per_watt(TOP10)`: LineShine should get about `52.07`, as the Green500 gives it.
        """),
        L.task("Make `per_watt` give each system with reported power its GFLOP/s per watt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_watt():
    box_watt = L.code_box("watt", lines=6)
    box_watt
    return (box_watt,)


@app.cell(hide_code=True)
def check_watt(box_watt):
    result_watt = L.check("watt", box_watt.value)
    result_watt
    return (result_watt,)


@app.cell(hide_code=True)
def hints_watt():
    L.hints(
        "watt",
        [
            "First an `if` that lets through only the systems `s` with power above 0. Inside it, one line that puts a number in `result` under `s[\"name\"]`: its Rmax divided by its power, turned from PFLOP/s per kW into GFLOP/s per watt.",
            "LineShine: 2,198.4 PFLOP/s on 42,220 kW is 0.05207 PFLOP/s per kW. A PFLOP/s is a million GFLOP/s and a kW a thousand watts: 0.05207 × 1,000,000 / 1,000 = 52.07.",
            "`            result[s[\"name\"]] = ___`",
        ],
        why="`if s[\"power\"] > 0:` with `result[s[\"name\"]] = 1000 * s[\"rmax\"] / s[\"power\"]` under it gives each system with reported power its GFLOP/s per watt. Nine of the ten get one; Eagle is left out, as on the Green500.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rank():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The place on the Green500

        The check's dict `PER_WATT` is what `per_watt(TOP10)` gives: the names of the nine systems that reported their power, each with its GFLOP/s per watt. `green_rank(efficiency, name)` should give back the place of `name` when those systems are ordered by GFLOP/s per watt, the most first: 1 plus the number of systems that do more per watt. `rank` starts at 1, and the loop goes through each name `other` in `efficiency`. Replace the `...` with the test that is true when `other` does more per watt than `name`. The check calls `green_rank(PER_WATT, "LineShine")`: first on the TOP500, but that should give `7`.
        """),
        L.task("Make `green_rank` count the systems that do more per watt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rank():
    box_rank = L.code_box("rank", lines=7)
    box_rank
    return (box_rank,)


@app.cell(hide_code=True)
def check_rank(box_rank):
    result_rank = L.check("rank", box_rank.value)
    result_rank
    return (result_rank,)


@app.cell(hide_code=True)
def hints_rank():
    L.hints(
        "rank",
        [
            "`efficiency[name]` is the number of `name`; the number of the system in the loop is found the same way. The test is true when that number is higher.",
            "LineShine does 52.07. HPC7 (65.43), JUPITER Booster (63.32), Alps (61.05), El Capitan (60.94), HPC6 (56.48) and Frontier (54.98) do more: six systems, so place 7.",
            "`        if ___ > efficiency[name]:`",
        ],
        why="`if efficiency[other] > efficiency[name]:` counts the systems that do more per watt. With `>`, a system does not count itself, and two systems with the same number share a place.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### The same run on more GPUs

    Crusoe sent in results for Llama 3.1 8B on 8, 16 and 128 MI355X GPUs, the dots. The curve is a simple model through them: 548 minutes divided by the number of GPUs, plus 9.8 minutes that more GPUs do not shorten. On the dashed line, twice the GPUs would take half the time; the purple gap is the time the extra GPUs do not win. Below, the GPU hours, beside those of 8 GPUs.
    """)
    return


@app.cell(hide_code=True)
def demo_gpus():
    L.explore("gpus", "GPUs", lambda _v: C.frame(_v, L.lang), start=8, values=C.DEMO_VALUES, role="",
              task="Go from 8 to 1,024 GPUs: from how many GPUs on does the run use more than twice the GPU hours of 8 GPUs?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    At 128 GPUs, the run uses 30.0 GPU hours, nearly three times the 10.4 of 8 GPUs: that is what Crusoe measured. With 1,024 GPUs, the model says the run would take about 10.3 minutes, only 7.6 times as fast as with 8 GPUs, for 176 GPU hours. So a result with many GPUs can be first in minutes and still be a costly way to train this model: read the minutes for speed, and the GPU hours for the work.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_hpl():
    mo.md(r"""
    ### Exercise 4. What a first place says

    LineShine has been first on the TOP500 since June 2026, with processors without GPUs: 2,198 PFLOP/s on HPL, with 64-bit numbers. A lab wants to train a language model and reads the list.
    """)
    return


@app.cell(hide_code=True)
def choice_hpl_cell():
    choice_hpl = L.choice(
        "hpl",
        question="What does LineShine's first place tell the lab?",
        options={
            "fastest": "That LineShine trains the model fastest, since it is first",
            "right": "Little: HPL counts FLOP/s with 64-bit numbers, and training uses 16-bit numbers or fewer",
            "nothing": "Nothing at all: HPL is a test that no real program resembles",
            "energy": "That LineShine also does the most per watt, as the fastest systems are always the most efficient",
        },
        correct="right",
        why={
            "right": "HPL measures 64-bit math, the way scientific simulations need it. Training runs on 16-bit numbers or fewer, where a GPU does many times as many FLOP/s as with 64-bit numbers. For training, MLPerf, which trains real models, is the list to read.",
            "fastest": "First on HPL means the most 64-bit FLOP/s on one test. Which numbers does training use?",
            "nothing": "HPL is a real calculation, and scientific programs do similar work with 64-bit numbers. What does it leave out for training?",
            "energy": "Look at your picture of Exercise 3. Where does LineShine stand per watt?",
        },
    )
    choice_hpl
    return (choice_hpl,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [GPU generations: from Volta to Blackwell](/course/open/sys-gpu-generations?lang=en) compared chips by their datasheets; MLPerf, the TOP500 and the Green500 compare whole systems on a fixed test. As in [Reading an abstract, a figure and a results table](/course/open/res-figure-and-table?lang=en), only rows measured under the same conditions can be compared, and before comparing, you divide by the size: GPU hours for MLPerf, FLOP/s per watt for the TOP500. The next lesson is *How much energy does one answer cost?*: from the energy of a whole run to the energy of a single answer of a model.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_hpl, result_hours, result_rank, result_watt):
    L.wrap_up(result_hours, result_watt, result_rank, choice_hpl)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
