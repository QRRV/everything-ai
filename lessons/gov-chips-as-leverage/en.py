# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-chips-as-leverage. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-chips-as-leverage", "en")
    C = L.checks   # training_flop, above and rules_crossed, the rate, the models, the rules, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Who governs AI worldwide? A regime complex](/course/open/gov-multilateral?lang=en) and [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_none():
    quick_none = L.choice(
        "quick-none",
        question="What did `in_none(C.UN, C.CLUBS)` give?",
        options={
            "g7": "The 7 countries of the G7",
            "right": "The 119 member states of the UN in none of the seven efforts",
            "inside": "The 74 countries in at least one effort",
            "counts": "Every member state of the UN, with the number of efforts it takes part in, from 0 to 7",
        },
        correct="right",
        why={
            "right": "Right: 119 of the 193 take part in none. A rule that reaches further than its own members needs something that every large training uses. What could that be?",
            "g7": "The 7 countries of the G7 take part in all seven efforts, and `in_none` looks for the opposite. Which countries are left in `countries` once `inside` is taken away? See [Who governs AI worldwide? A regime complex](/course/open/gov-multilateral?lang=en).",
            "inside": "The countries in at least one effort are the ones `inside` gathered. What is left of `countries` when you take them away? See [Who governs AI worldwide? A regime complex](/course/open/gov-multilateral?lang=en).",
            "counts": "A count for each country came from `how_many`, as a dict. What kind of value did `in_none` give back? See [Who governs AI worldwide? A regime complex](/course/open/gov-multilateral?lang=en).",
        },
    )
    quick_none
    return (quick_none,)


@app.cell(hide_code=True)
def quick_check_days():
    quick_days = L.choice(
        "quick-days",
        question="What did `days(gpu_hours, gpus)` give, with `gpu_hours / (gpus * 24)`?",
        options={
            "gpus": "How many GPUs a training needs",
            "right": "How many days a training takes on that many GPUs",
            "price": "Its price in dollars",
            "hours": "How many GPU hours each GPU spends in one day, added up over all the runs of a project",
        },
        correct="right",
        why={
            "right": "Right: GPU hours divided by GPUs gives hours, and divided by 24 gives days. How much computation do all those GPU hours hold?",
            "gpus": "The number of GPUs is one of the two inputs. What do you get when you share the GPU hours out over them? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "price": "The price came from `cost(runs, price)`, with the price of one GPU hour. What does dividing by 24 turn hours into? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "hours": "The function divides one number of GPU hours by the GPUs and by 24, and adds nothing up. What is left after both divisions? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
        },
    )
    quick_days
    return (quick_days,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Who governs AI worldwide? A regime complex](/course/open/gov-multilateral?lang=en), no body stood above the others, and most agreements on AI bound no one. A rule needs something it can see and count. Data can be copied without anyone noticing, and an algorithm is an idea that fits in a paper. Chips are different: they are things, made by a few companies in a few places, and a large training needs thousands of them for months. In [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en), you counted that work in GPU hours. Rules in the EU and in California draw their line at the amount of computation itself. In this lesson, you estimate the training compute of a model, and check which models and which rules cross a line.

    **An everyday example.** A town cannot check how well each truck driver drives, but it can weigh each truck. A sign at an old bridge says: no trucks heavier than 12 tons. Weight does not say who drives safely, but it is easy to measure, and heavy trucks wear a bridge down the most. Training compute does the same for rules on AI: it does not say what a model can do, but it is easy to count, and the largest models so far came from the largest trainings.
    """)
    return


@app.cell(hide_code=True)
def predict_count():
    guess_count = L.guess(
        "count",
        question="The AI Act draws a line at 10²⁵ FLOP of training compute. Of the AI models announced by June 2025, how many were trained with more, do you think? Answer before you read on.",
        options={
            "right": "Over 30",
            "three": "About 3",
            "hundreds": "Over 300",
            "none": "None: no training has come near that line yet, it was drawn for models of the future",
        },
        reveal="**Over 30.** As of June 2025, Epoch AI counted over 30 publicly announced models from 12 developers above 10²⁵ FLOP; the earliest at that scale was GPT-4, released in March 2023. Most makers do not publish their training compute, so Epoch AI estimates it from what they do publish, such as the chips and the time. In Exercise 1, you make such an estimate yourself.",
    )
    guess_count
    return (guess_count,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Compute as a lever.** Girish Sastry, Lennart Heim and 17 others wrote in February 2024 that the compute AI needs is "a particularly effective point of intervention": "it is detectable, excludable, and quantifiable, and is produced via an extremely concentrated supply chain". Detectable: a large training fills a data center with thousands of chips that use a lot of power. Excludable: chips are physical things, so you can keep them from someone. Quantifiable: you can count chips, and the operations they do. Steering AI through the chips and the computation it needs, by tracking them, limiting them or setting conditions on them, is called compute governance. Data and algorithms have these three properties to a far lesser degree.

        **Lines in the law.** The AI Act draws a line for general-purpose AI models, such as large language models. By Article 51(2), such a model is presumed to have high impact capabilities, and with them a systemic risk, "when the cumulative amount of computation used for its training", measured in floating-point operations, is greater than 10²⁵. Its provider then has extra duties, since 2 August 2025. Compute grows fast, so the line will not stay where it is: "The Commission shall adopt delegated acts in accordance with Article 97 to amend the thresholds". California's SB 53, signed on 29 September 2025 and in effect since 1 January 2026, calls a model a frontier model when it was "trained using a quantity of computing power greater than 10²⁶ integer or floating-point operations", fine-tuning and other later changes included. A large frontier developer, with revenues above 500 million dollars a year, has to publish a framework on how it handles the risks. The same 10²⁶ was the line of Executive Order 14110 of the United States, of 30 October 2023: above it, companies had to notify the government. On 20 January 2025, a new executive order revoked it.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **A first filter.** Lennart Heim and Leonie Koessler (2024) write that "training compute currently is the most suitable metric to identify GPAI models that deserve regulatory oversight"; GPAI stands for general-purpose AI here. They see a threshold as a first filter: above it, regulators take a closer look. Compute does not say what a model can do. Better methods give a model more ability for the same compute, and according to Epoch AI, the training compute of the largest models grew about 5.3 times a year from 2010 to May 2024. A fixed line catches more models every year.

        **Counting compute.** A FLOP is one operation on floating point numbers, such as a multiplication. A GPU does a number of them each second: its rate, in FLOP/s. The training compute of a model is its GPU hours, times 3600 seconds in an hour, times the rate each GPU reached. Meta reports 3.8 × 10²⁵ FLOPs for Llama 3.1 405B, and its model card gives 30.84 million GPU hours on H100 GPUs. 3.8 × 10²⁵ / (30.84 million × 3600) gives about 3.42 × 10¹⁴ FLOP/s per GPU: the rate Meta reached, worked out by the course. Most makers publish neither number; DeepSeek published the GPU hours of DeepSeek-V3, in three parts.

        **The machines of Veldhoven.** A chip gets its patterns by lithography: a machine shines light through a mask onto a disc of silicon, layer after layer. The finer the pattern, the shorter the wavelength of the light has to be. DUV machines use deep ultraviolet light of 248 or 193 nanometers; EUV machines use extreme ultraviolet light of 13.5 nanometers. ASML, a company "headquartered in Veldhoven, the Netherlands", writes about EUV: "The technology, which is unique to ASML, prints microchips using light with a wavelength of just 13.5 nm". When others stopped working on EUV, ASML went on with its partners and suppliers until it had a working machine. "EUV systems are used to print the most intricate layers on a chip", and DUV systems print the rest. In ASML's words, EUV makes "mass production of the world's most advanced microchips possible". In 2025, ASML had more than 44,000 employees (FTE) and net sales of 32.7 billion euros. So the question of who may buy these machines became a question of world politics, and a company in Veldhoven holds a lever.

        **The numbers in code.** `C.RATE` is the rate of Meta: `3.42e14`. Python writes 3.42 × 10¹⁴ as `3.42e14`, in scientific notation, and `1e25` is 10²⁵. Python prints a large float the same way, such as `3.6e+20` for 3.6 × 10²⁰. `C.DEEPSEEK` holds the H800 GPU hours of the three parts of DeepSeek-V3: pretraining, longer texts and post-training. `C.MODELS` is a dict with the training compute of seven models in FLOP: OpenAI published that of BERT-Large, T5-11B and GPT-3 175B, and the course estimates that of three Llama 3.1 models and DeepSeek-V3 from their GPU hours and `C.RATE`. `C.RULES` holds the thresholds of the two rules: `{"AI Act": 1e25, "SB 53": 1e26}`.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **compute governance** | kum-PYOOT GUV-er-nunss | steering AI through the chips and the computation it needs: tracking them, limiting them or setting conditions on them | `C.RULES` |
        | **EUV lithography** | EE-yoo-vee lih-THOG-ruh-fee | printing the finest patterns of a chip with extreme ultraviolet light of 13.5 nanometers; only ASML makes the machines | |
        | `1e25` | one E twenty-five | scientific notation in Python: 1 × 10²⁵, as a float | `C.RULES["AI Act"]` |
        """),
        L.watch_out("This lesson is not legal advice. The course read the rules as they stood on 3 December 2026. The Commission can change the 10²⁵ of the AI Act, and it can also designate a model below that line as one with systemic risk. SB 53 counts the compute of fine-tuning and later changes as well."),
        L.watch_out("Training compute is not a measure of risk: a threshold catches large trainings, whatever the model can do. Heim and Koessler see it as a first filter, after which a closer look follows."),
        L.watch_out("The estimates of the course take one rate for every GPU: the one Meta reached. The rate of a real training depends on the chip, the number format and the software; DeepSeek trained on H800 GPUs, not on H100 GPUs."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To check a training against the lines of rules:

    1. Find the GPU hours of each part of the training, in a model card or a report.
    2. Multiply the hours by 3600 for seconds, and by the rate per GPU in FLOP/s.
    3. Add up the parts: that is the training compute, in FLOP.
    4. Compare it with a threshold, such as `1e25`, with `>`: the rules say greater than.
    5. For a dict of models: keep the names above the threshold, in a `set()`.
    6. For one training: collect the names of the rules whose threshold it crosses, in a list.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in `C.MODELS` and `C.RULES`? The cell shows `C.RATE` and `C.DEEPSEEK`, the training compute of Llama 3.1 405B worked out from its GPU hours, the number of models and the compute of GPT-3 175B, the rules, and whether Llama 3.1 405B crosses the line of the AI Act. Run the cell.
    """)
    return


@app.cell
def example_compute():
    print(C.RATE, C.DEEPSEEK)
    print(30840000 * 3600 * C.RATE)
    print(len(C.MODELS), C.MODELS["GPT-3 175B"])
    print(C.RULES)
    print(C.MODELS["Llama 3.1 405B"] > C.RULES["AI Act"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Python prints `C.RATE` as `342000000000000.0`, and uses scientific notation only from 10¹⁶ on: 30.84 million GPU hours times 3600 times `C.RATE` gives `3.7970208e+25`, about the 3.8 × 10²⁵ that Meta reports. `C.DEEPSEEK` is `[2664000, 119000, 5000]`. `C.MODELS` holds `7` models, GPT-3 175B with `3.14e+23` FLOP. `print(C.RULES)` shows `{'AI Act': 1e+25, 'SB 53': 1e+26}`, and `True` says that Llama 3.1 405B crosses the 10²⁵ of the AI Act. In Exercise 1, `training_flop` estimates the training compute from GPU hours; in Exercise 2, `above` gives the models above a threshold; in Exercise 3, `rules_crossed` gives the rules a training falls under.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_training_flop():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. From GPU hours to FLOPs

        `training_flop(parts, rate)` estimates the training compute of a model in FLOP. `parts` is a list with the GPU hours of each part of the training, such as `C.DEEPSEEK`, and `rate` the FLOP/s that each GPU reaches, such as `C.RATE`. `total` starts at 0, and the loop goes through `parts`, one `hours` at a time. Replace the `...` with the new value of `total`: what it was, plus the FLOPs of this part, with 3600 seconds in each hour.

        The check calls `training_flop([1000], 1e14)`, which should give `3.6e+20`. Then `training_flop([500000], 4e14)`, which should give `7.2e+23`. Then more cases, with `C.DEEPSEEK`, the 30.84 million GPU hours of Llama 3.1 405B, and an empty list among them.
        """),
        L.task("Make `total` grow by the FLOPs of each part."),
    ])
    return


@app.cell(hide_code=True)
def exercise_training_flop():
    box_training_flop = L.code_box("training_flop", lines=6)
    box_training_flop
    return (box_training_flop,)


@app.cell(hide_code=True)
def check_training_flop(box_training_flop):
    result_training_flop = L.check("training_flop", box_training_flop.value)
    result_training_flop
    return (result_training_flop,)


@app.cell(hide_code=True)
def hints_training_flop():
    L.hints(
        "training_flop",
        [
            "Each of the `hours` is 3600 seconds, and in each second a GPU does `rate` FLOPs. What do you add to `total` for one part, and how does `total` keep the parts before?",
            "Check by hand with `training_flop([1000], 1e14)`: 1000 hours are 3,600,000 seconds, and 3,600,000 × 10¹⁴ is 3.6 × 10²⁰. So the check expects `3.6e+20`.",
            "`        total = total ___ hours ___ 3600 ___ rate`",
        ],
        why="`total + hours * 3600 * rate` adds the FLOPs of this part to what `total` had. The check first shows cases with one part each, so a function that forgets `total` only goes wrong in the other cases, such as `training_flop(C.DEEPSEEK, C.RATE)`, where only the 5000 hours of post-training would be left.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_above():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Above the line

        `above(models, threshold)` gives the set of names of the models in `models` whose training compute is greater than `threshold`. `models` is a dict like `C.MODELS`, with a name as key and a training compute in FLOP as value. `names` starts as an empty `set()`, and the loop goes through `models.items()`, one `name` and `flop` at a time; when the condition after `if` holds, `names.add(name)` puts the name in the set. Replace the `...` with that condition: `flop` is greater than `threshold`.

        The check calls `above(C.MODELS, 1e24)`, which should give `{"DeepSeek-V3", "Llama 3.1 405B", "Llama 3.1 70B", "Llama 3.1 8B"}`. Then `above(C.MODELS, 1e25)`, which should give `{"Llama 3.1 405B"}`. Then more cases, with 1e26, an empty dict, and a model with exactly 1e25 among them.
        """),
        L.task("Make the condition hold when `flop` is greater than `threshold`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_above():
    box_above = L.code_box("above", lines=7)
    box_above
    return (box_above,)


@app.cell(hide_code=True)
def check_above(box_above):
    result_above = L.check("above", box_above.value)
    result_above
    return (result_above,)


@app.cell(hide_code=True)
def hints_above():
    L.hints(
        "above",
        [
            "The condition compares two numbers: `flop`, the training compute of one model, and `threshold`. Which sign asks whether the first is greater than the second, as in the last line of the worked example?",
            "Check by hand with `above(C.MODELS, 1e25)`: Llama 3.1 405B has about 3.8 × 10²⁵ FLOP, and Llama 3.1 70B about 8.6 × 10²⁴, below the line. So the check expects `{\"Llama 3.1 405B\"}`.",
            "`        if flop ___ threshold:`",
        ],
        why="`flop > threshold` holds for each model with more training compute than the line, as the AI Act says: greater than. The check first shows cases in which no model has exactly the threshold, so a function with `>=` only goes wrong in the other cases, such as `above({\"A\": 1e25, \"B\": 2e25}, 1e25)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rules_crossed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Which rules?

        `rules_crossed(flop, rules)` gives the list of names of the rules in `rules` whose threshold the training compute `flop` crosses. `rules` is a dict like `C.RULES`. `names` starts as an empty list, and the loop goes through `rules.items()`, one `name` and `threshold` at a time; when `flop` is greater than `threshold`, `names` gets a new value. Replace the `...` with that value: the list `names` with `name` added at the end. In Python, `+` joins two lists into one: `[1, 2] + [3]` gives `[1, 2, 3]`.

        The check calls `rules_crossed(3.8e25, C.RULES)`, which should give `["AI Act"]`. Then `rules_crossed(5e24, C.RULES)`, which should give `[]`. Then more cases, with 2e26, exactly 1e25, and a dict of three made-up rules among them.
        """),
        L.task("Make `names` get `name` at the end, when the training crosses the threshold."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rules_crossed():
    box_rules_crossed = L.code_box("rules_crossed", lines=7)
    box_rules_crossed
    return (box_rules_crossed,)


@app.cell(hide_code=True)
def check_rules_crossed(box_rules_crossed):
    result_rules_crossed = L.check("rules_crossed", box_rules_crossed.value)
    result_rules_crossed
    return (result_rules_crossed,)


@app.cell(hide_code=True)
def hints_rules_crossed():
    L.hints(
        "rules_crossed",
        [
            "`name` is a piece of text, and `+` only joins a list to a list. How do you turn `name` into a list with one item, and join it to `names`?",
            "Check by hand with `rules_crossed(3.8e25, C.RULES)`: 3.8 × 10²⁵ is greater than the 10²⁵ of the AI Act and less than the 10²⁶ of SB 53. So the check expects `[\"AI Act\"]`.",
            "`            names = names ___ [name]`",
        ],
        why="`names + [name]` makes a new list with all the names so far and this one at the end. The check first shows cases in which a training crosses one rule at most, so a function that writes `[name]` only goes wrong in the other cases, such as `rules_crossed(2e26, C.RULES)`, where both rules apply.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_lever():
    mo.md(r"""
    ### Exercise 4. A lever in Veldhoven

    A company in Veldhoven plays a part in world politics, without making a single AI chip itself.
    """)
    return


@app.cell(hide_code=True)
def choice_lever_cell():
    choice_lever = L.choice(
        "lever",
        question="Why is ASML a lever in compute governance?",
        options={
            "chips": "It makes more AI chips than any other company",
            "right": "Only ASML makes EUV machines, which print the finest layers of the most advanced chips",
            "models": "It trains the largest AI models in Europe",
            "law": "The AI Act lets it decide which models above 10²⁵ FLOP may be trained in the EU, after a check of their risks",
        },
        correct="right",
        why={
            "right": "Right: no one else makes these machines, so the factories that make the most advanced chips depend on them. Who should decide where they may go?",
            "chips": "ASML makes the machines that print chips, not the chips themselves. What does a chip factory need from ASML?",
            "models": "ASML builds lithography machines and trains no large models. Which machines are unique to ASML?",
            "law": "The AI Act gives a company no such power; above 10²⁵ FLOP, the provider of a model gets extra duties. What do others need from ASML?",
        },
    )
    choice_lever
    return (choice_lever,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who governs AI worldwide? A regime complex](/course/open/gov-multilateral?lang=en), no body stood above the others. Here, rules in two places draw a line at an amount of computation, because compute can be seen and counted. In [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en), GPU hours gave the cost of a training; here, they give its compute. By your `training_flop`, DeepSeek-V3 took about 3.4 × 10²⁴ FLOP and Llama 3.1 405B about 3.8 × 10²⁵. By your `above`, only Llama 3.1 405B of `C.MODELS` is above the 10²⁵ of the AI Act, and by your `rules_crossed`, none of them falls under the 10²⁶ of SB 53. The most advanced chips need EUV machines, and only ASML in Veldhoven makes them: a lever of compute governance. In *Export controls on chips*, you see how countries use that lever.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_lever, result_above, result_rules_crossed, result_training_flop):
    L.wrap_up(result_training_flop, result_above, result_rules_crossed, choice_lever)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
