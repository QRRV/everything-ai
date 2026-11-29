# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-energy-per-answer. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-energy-per-answer", "en")
    C = L.checks   # the GPUs, the published numbers, the everyday things, the demo, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Power and cooling: the data center](/course/open/sys-data-centers?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_kwh():
    quick_kwh = L.choice(
        "quick-kwh",
        question="Ten H100 GPUs of 700 W each run for 3 hours. How many kilowatt-hours do the GPUs use?",
        options={
            "one": "2.1 kWh: 3 hours times 0.7 kW of one GPU",
            "right": "21 kWh: 30 GPU hours times 0.7 kW",
            "hours": "7 kWh: 10 GPUs times 0.7 kW",
            "thousand": "21,000 kWh: 30 GPU hours times 700 watts, for all ten GPUs",
        },
        correct="right",
        why={
            "right": "10 × 3 = 30 GPU hours, and 30 × 0.7 kW = 21 kWh. This lesson goes from the energy of many GPU hours to the energy of one answer.",
            "one": "2.1 kWh is what one GPU uses in 3 hours. How many GPUs run? See [Power and cooling: the data center](/course/open/sys-data-centers?lang=en).",
            "hours": "7 kWh is what ten GPUs use in one hour. How many hours do they run? See [Power and cooling: the data center](/course/open/sys-data-centers?lang=en).",
            "thousand": "30 GPU hours times 700 watts gives 21,000 watt-hours. How many watt-hours make one kWh? See [Power and cooling: the data center](/course/open/sys-data-centers?lang=en).",
        },
    )
    quick_kwh
    return (quick_kwh,)


@app.cell(hide_code=True)
def quick_check_pue():
    quick_pue = L.choice(
        "quick-pue",
        question="The computers of a data center use 1,000 kWh in a day, and its PUE is 1.2. How much energy does the data center take from the grid that day?",
        options={
            "less": "833 kWh: 1,000 divided by 1.2",
            "extra": "200 kWh: only the cooling and the conversion",
            "right": "1,200 kWh: 1,000 times 1.2, with cooling and conversion",
            "same": "1,000 kWh: the PUE says how good the building is, not how much more energy it takes",
        },
        correct="right",
        why={
            "right": "The PUE divides the energy from the grid by the energy of the computers, so 1,000 × 1.2 = 1,200 kWh. This lesson puts the PUE on top of the energy of one answer.",
            "less": "The grid gives the computers their energy and the cooling on top. Is the energy from the grid more or less than 1,000 kWh? See [Power and cooling: the data center](/course/open/sys-data-centers?lang=en).",
            "extra": "200 kWh is the part on top of the computers. What does the data center take in all? See [Power and cooling: the data center](/course/open/sys-data-centers?lang=en).",
            "same": "The PUE is the energy from the grid divided by the energy of the computers. What does a PUE of 1.2 make of 1,000 kWh? See [Power and cooling: the data center](/course/open/sys-data-centers?lang=en).",
        },
    )
    quick_pue
    return (quick_pue,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Each time you ask a chat model a question, GPUs in a data center work out the answer, and that takes energy. How much? The numbers people quote go from about 3 watt-hours, an estimate from 2023, to 0.24 watt-hours, which Google measured in 2025: more than ten times apart. This lesson shows where such numbers come from. You estimate the energy of an answer yourself, from its FLOPs, and you learn to see what each published number counts and leaves out.

    **An everyday example.** How much fuel does a trip take? That depends on the car, on the distance, and on whether you count the drive to the gas station. Two people with different numbers for the same trip can both be right, as they counted different things. Numbers for the energy of an answer differ for the same reasons.
    """)
    return


@app.cell(hide_code=True)
def predict_lamp():
    guess_lamp = L.guess(
        "lamp",
        question="Google measured the energy of the median text answer of its Gemini app in May 2025, for the whole data center. How long could a 10 W LED lamp burn on that energy, do you think?",
        options={
            "second": "About a second",
            "right": "About a minute and a half",
            "hour": "About an hour",
            "day": "About a day, as one answer keeps thousands of GPUs busy for a while",
        },
        reveal="**About a minute and a half**: the 0.24 Wh is 864 joules, and a 10 W lamp uses 10 joules each second, so 86 seconds (Cooper Elsworth and others, Google, August 2025). Google wrote it as less energy than watching nine seconds of TV. One answer takes little; billions of answers a day add up.",
    )
    guess_lamp
    return (guess_lamp,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Watt-hours and joules.** A **watt-hour**, Wh, is the energy of 1 watt for one hour; a kilowatt-hour is 1,000 of them. Small amounts of energy are often given in **joules**, J: one joule is the energy of 1 watt for one second, so 1 Wh is 3,600 J. A 10 W LED lamp uses 10 joules every second.

        **Energy per answer.** The **energy per answer** is the energy a chat model uses to answer one question, usually given in Wh. In 2023, Alex de Vries estimated about 3 Wh for ChatGPT. In 2025, Epoch AI estimated about 0.3 Wh for GPT-4o, OpenAI gave 0.34 Wh as the average of ChatGPT, and Google measured 0.24 Wh for the median text answer of its Gemini app. In 2026, Microsoft gave 0.16 to 0.60 Wh for a typical question to some of the largest models. The numbers differ with the model, the length of the question and the answer, the hardware, and what is counted.

        **From tokens to FLOPs.** For every token it writes, a model does about 2 FLOPs for each parameter it uses: one multiplication and one addition, as in a forward pass. An answer of 500 tokens from a model that uses 100 billion parameters per token takes 2 × 100 billion × 500 = 100 trillion FLOPs. Large models often use only a part of their parameters for each token; Epoch AI guessed 100 billion for GPT-4o, as OpenAI does not publish the number. The tokens of the question cost FLOPs too, which for a short question is little.

        **Energy per FLOP.** The **energy per FLOP** is the energy a chip uses for one FLOP: its watts divided by the FLOP/s it reaches. An H100 does up to about 989 trillion 16-bit FLOP/s at 700 W, so at full speed it uses 700 / 989 trillion = 0.71 picojoules per FLOP. A **picojoule**, pJ, is a trillionth of a joule. A GPU that answers questions reaches far fewer FLOP/s than its maximum, as it waits for its memory and for new questions; Epoch AI assumed a tenth. Then the H100 uses about 7.1 pJ per FLOP.

        **The building on top.** The rest of each server, the cooling and the conversion of power come on top of the GPUs. The PUE of [Power and cooling: the data center](/course/open/sys-data-centers?lang=en) adds them: Google's data centers had a PUE of 1.09 in 2025.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **watt-hour** (Wh) | "WOT OW-er" | the energy of 1 watt for one hour: 3,600 joules | `wh` |
        | **joule** (J) | "jool" | the energy of 1 watt for one second | `joules` |
        | **energy per answer** | "EN-er-jee per AN-ser" | the energy a chat model uses to answer one question, usually in Wh | `answer_wh` |
        | **energy per FLOP** | "EN-er-jee per flop" | the energy a chip uses for one FLOP: its watts divided by the FLOP/s it reaches | `per_flop` |
        | **picojoule** (pJ) | "PEE-koh-jool" | a trillionth of a joule | |
        """),
        L.watch_out("Ask what a number counts. Google's 0.24 Wh counts the busy chips, the CPUs and memory of their servers, the machines kept ready for busy moments, and the building; the busy chips alone used 0.10 Wh, 2.4 times less. Both numbers are true."),
        L.watch_out("A long question costs energy even when the answer is short: every token of input costs FLOPs. Epoch AI estimated about 2.5 Wh for a question with 10,000 tokens of input, and almost 40 Wh with 100,000."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To estimate the energy of one answer:

    1. Count the FLOPs: 2 × the parameters used per token × the tokens written.
    2. Find the energy per FLOP: the watts of the GPU divided by the FLOP/s it reaches, about a tenth of its maximum while it answers.
    3. Multiply the FLOPs by the energy per FLOP and by the PUE for the joules from the grid, and divide by 3,600 for watt-hours.
    4. Compare with published numbers and with things you know, and say what you counted.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Epoch AI estimated the energy of a typical answer of GPT-4o in February 2025 in a slightly different way. It counted the seconds one H100 needs for the FLOPs, at a tenth of its 989 trillion FLOP/s, and gave each GPU 1,500 W for itself, the rest of its server and the data center, of which it used 70% on average. Run the cell.
    """)
    return


@app.cell
def example_epoch():
    active = 100e9                        # parameters used per token
    tokens = 500                          # tokens of the answer
    flops = 2 * active * tokens
    seconds = flops / (989e12 * 0.10)     # one H100 at a tenth of its FLOP/s
    joules = seconds * 1500 * 0.70        # 1,500 W with server and data center, used at 70%
    print("trillion FLOPs:", flops / 1e12)
    print("seconds of one H100:", round(seconds, 2))
    print("joules:", round(joules), "  watt-hours:", round(joules / 3600, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    One answer keeps an H100 busy for about a second, and takes about 1,062 joules: 0.29 Wh, close to OpenAI's 0.34 and Google's 0.24. In the exercises you take the same steps one by one, with the energy per FLOP and the PUE as separate numbers.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_flop():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The energy per FLOP

        `joules_per_flop(watts, flop_s, used)` should give back the joules per FLOP of a GPU that uses `watts` watts and does at most `flop_s` FLOP/s, of which it reaches the share `used`: 0.1 for a tenth. Replace the `...` so that `per_flop` gets the watts divided by the FLOP/s the GPU really reaches. The check calls `joules_per_flop(700, 989.4e12, 0.1)`: an H100 at 700 W and 989.4 trillion FLOP/s, as its datasheet gives them, reaching a tenth. That should give about `7.07e-12`: 7.07 picojoules.
        """),
        L.task("Make `joules_per_flop` give back the energy per FLOP of a GPU."),
    ])
    return


@app.cell(hide_code=True)
def exercise_flop():
    box_flop = L.code_box("flop", lines=4)
    box_flop
    return (box_flop,)


@app.cell(hide_code=True)
def check_flop(box_flop):
    result_flop = L.check("flop", box_flop.value)
    result_flop
    return (result_flop,)


@app.cell(hide_code=True)
def hints_flop():
    L.hints(
        "flop",
        [
            "Divide `watts` by the FLOP/s the GPU really reaches, which is its maximum times the share it reaches, and give the result to `per_flop`.",
            "A GPU of 2 W that reaches half of its 4 FLOP/s does 2 FLOP/s: 2 joules each second for 2 FLOPs, so 1 joule per FLOP.",
            "`    per_flop = watts / ___`",
        ],
        why="`per_flop = watts / (flop_s * used)` divides the power by the FLOP/s the GPU really reaches. Without the brackets, Python would divide by `flop_s` and then multiply by `used`. An H100 uses 7.07 pJ per FLOP at a tenth of its FLOP/s, and 0.71 at full speed.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_answer():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The watt-hours of an answer

        `answer_wh(params, tokens, per_flop, pue)` should give back the energy of one answer from the grid, in Wh: a model that uses `params` parameters per token writes `tokens` tokens, on GPUs that use `per_flop` joules per FLOP, in a data center with PUE `pue`. The first line gives `flops` the FLOPs of the answer. Replace the `...` so that `wh` gets the energy from the grid in watt-hours. The check calls `answer_wh(100e9, 500, 7.1e-12, 1.09)`: a typical answer on H100 GPUs at a tenth of their FLOP/s, in a data center like Google's. That should give about `0.215`.
        """),
        L.task("Make `answer_wh` give back the watt-hours of one answer from the grid."),
    ])
    return


@app.cell(hide_code=True)
def exercise_answer():
    box_answer = L.code_box("answer", lines=5)
    box_answer
    return (box_answer,)


@app.cell(hide_code=True)
def check_answer(box_answer):
    result_answer = L.check("answer", box_answer.value)
    result_answer
    return (result_answer,)


@app.cell(hide_code=True)
def hints_answer():
    L.hints(
        "answer",
        [
            "Multiply `flops` by `per_flop` for the joules in the GPUs, and by the PUE for the joules from the grid. Then give `wh` the watt-hours: one watt-hour is 3,600 joules.",
            "100 trillion FLOPs at 7.1 pJ each are 710 joules in the GPUs. Times 1.09 that makes 774 joules from the grid, and 774 joules are 0.215 Wh.",
            "`    wh = flops * per_flop * ___`",
        ],
        why="`wh = flops * per_flop * pue / 3600` goes from FLOPs to joules in the GPUs, to joules from the grid, to watt-hours. The typical answer takes 0.215 Wh; 400 billion parameters and 5,000 tokens take 8.6 Wh, 40 times as much.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_seconds():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. As long as a lamp burns

        Is 0.24 Wh a lot? Compare it with things you know. The check's dict `EVERYDAY` gives the watts of five everyday things: `{"lamp": 10, "pc": 40, "tv": 100, "microwave": 1000, "kettle": 2000}`. `seconds_of(wh, things)` should give back a dict with, for each `name` in `things`, the seconds that thing can run on `wh` watt-hours; `result` starts empty. Replace the `...` so that `result[name]` gets those seconds: the joules in `wh` watt-hours, divided by the joules the thing uses each second. The check calls `seconds_of(0.24, EVERYDAY)`: the `"lamp"` should get `86.4` seconds.
        """),
        L.task("Make `seconds_of` give back how long each thing runs on the energy."),
    ])
    return


@app.cell(hide_code=True)
def exercise_seconds():
    box_seconds = L.code_box("seconds", lines=6)
    box_seconds
    return (box_seconds,)


@app.cell(hide_code=True)
def check_seconds(box_seconds):
    result_seconds = L.check("seconds", box_seconds.value)
    result_seconds
    return (result_seconds,)


@app.cell(hide_code=True)
def hints_seconds():
    L.hints(
        "seconds",
        [
            "For each `name`, put a number in `result` under `name`: the joules of `wh` watt-hours, divided by `things[name]`, the watts of that thing.",
            "0.24 Wh is 0.24 × 3,600 = 864 joules. A TV of 100 W uses 100 joules each second: 864 / 100 = 8.64 seconds.",
            "`        result[name] = ___ / things[name]`",
        ],
        why="`result[name] = 3600 * wh / things[name]` turns watt-hours into joules and divides by the joules per second of each thing. On Google's 0.24 Wh, an LED lamp burns 86.4 seconds, a TV runs 8.64 seconds, as Google wrote, and a kettle 0.43 seconds.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### One answer, longer and longer

    The same calculation as `answer_wh`, with 100 billion parameters on H100 GPUs at a tenth of their FLOP/s and a PUE of 1.09. Choose how many tokens the answer has, from 100 to 20,000. The vertical line is the estimate; the dots are the published numbers, and the bar is Microsoft's range, all on a log scale.
    """)
    return


@app.cell(hide_code=True)
def demo_tokens():
    L.explore("tokens", "tokens", lambda _v: C.frame(_v, L.lang), start=500, values=C.DEMO_VALUES, role="",
              task="Go from 100 to 20,000 tokens: from how many tokens on does the estimate pass the 3 Wh of 2023?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    At 10,000 tokens, the estimate passes the 3 Wh of 2023: 4.30 Wh. So the old estimate was not simply wrong. It rested on an older model of 175 billion parameters, on older A100 GPUs, and on long questions with long answers. Since then, chips and software have become more efficient, and Google reported that the energy of its median text answer fell 33 times from May 2024 to May 2025. The number of questions grows as well: Microsoft estimated about 700 MWh for 1 billion questions.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_agree():
    mo.md(r"""
    ### Exercise 4. When two numbers agree

    Your estimate of a typical answer gives 0.21 Wh, and Google measured 0.24 Wh for the median text answer of its Gemini app. Google did not publish the size of the model or the number of tokens.
    """)
    return


@app.cell(hide_code=True)
def choice_agree_cell():
    choice_agree = L.choice(
        "agree",
        question="What does that agreement show?",
        options={
            "proven": "That your estimate is right, as it lands within 15% of a measurement",
            "right": "Not much: the parameters, the tokens and the share of the FLOP/s are guesses, and other guesses move it tenfold",
            "size": "That Gemini uses 100 billion parameters",
            "high": "That Google counts too much, as the machines kept ready and the CPUs should not be part of the energy of an answer at all",
        },
        correct="right",
        why={
            "right": "Without the size of the model and the number of tokens, Google's number cannot confirm your guesses. Your estimate shows the size of the energy, a fraction of a watt-hour, and which numbers move it most: the parameters and the tokens.",
            "proven": "Your 0.21 Wh rests on three guesses: 100 billion parameters, 500 tokens and a tenth of the FLOP/s. What happens to it with 400 billion parameters and 5,000 tokens?",
            "size": "Google did not publish the size of Gemini. Could other numbers of parameters and tokens give the same 0.24 Wh?",
            "high": "Google counts the machines kept ready for busy moments, as answering needs them. Which of the numbers in your estimate are guesses?",
        },
    )
    choice_agree
    return (choice_agree,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Power and cooling: the data center](/course/open/sys-data-centers?lang=en) turned the GPU hours of a whole run into kilowatt-hours; this lesson does the same for one answer, from its FLOPs and the energy per FLOP, with the same PUE on top. One answer takes a fraction of a watt-hour, and the published numbers differ more than tenfold with the model, the length and what is counted. The next lesson is *Measuring the energy of your own run*: instead of estimating, you measure the energy of your own training.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_agree, result_answer, result_flop, result_seconds):
    L.wrap_up(result_flop, result_answer, result_seconds, choice_agree)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
