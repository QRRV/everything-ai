# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-export-controls. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-export-controls", "en")
    C = L.checks   # tpp, under and aggregate, the chips, the lines, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Chips as leverage: compute governance](/course/open/gov-chips-as-leverage?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_flop():
    quick_flop = L.choice(
        "quick-flop",
        question="What did `training_flop(C.DEEPSEEK, C.RATE)` give?",
        options={
            "hours": "2,788,000 GPU hours: the three parts added up",
            "right": "About 3.4 × 10²⁴ FLOP: the GPU hours of all three parts, times 3600, times the rate",
            "last": "Only the FLOPs of the last part, the 5000 GPU hours of post-training",
            "rules": "A list of the rules whose threshold DeepSeek-V3 crosses, which stays empty, since 3.4 × 10²⁴ is below both lines",
        },
        correct="right",
        why={
            "right": "Right: the compute of a training is its GPU hours, times 3600, times what each GPU does per second. What would a rule count to tell one chip from another?",
            "hours": "Adding up the GPU hours was only a part of the work. What did `training_flop` multiply them by? See [Chips as leverage: compute governance](/course/open/gov-chips-as-leverage?lang=en).",
            "last": "A function that forgets `total` keeps only the last part, and the right one adds up all three. What does `total + hours * 3600 * rate` keep? See [Chips as leverage: compute governance](/course/open/gov-chips-as-leverage?lang=en).",
            "rules": "The rules a training crosses came from `rules_crossed`. What kind of value did `training_flop` give back? See [Chips as leverage: compute governance](/course/open/gov-chips-as-leverage?lang=en).",
        },
    )
    quick_flop
    return (quick_flop,)


@app.cell(hide_code=True)
def quick_check_above():
    quick_above = L.choice(
        "quick-above",
        question="What did `above(C.MODELS, 1e25)` give?",
        options={
            "below": "The six models below the line, from BERT-Large to Llama 3.1 70B",
            "right": "`{\"Llama 3.1 405B\"}`: the only one of the seven above 10²⁵",
            "all": "All seven models",
            "count": "The number 1: how many of the seven models have more training compute than 10²⁵ FLOP, as an int",
        },
        correct="right",
        why={
            "right": "Right: one line, one number per model, and a set of the names above it. Could a line on chips work the same way?",
            "below": "The models below the line are the ones a rule leaves alone. Which side of the line does `flop > threshold` keep? See [Chips as leverage: compute governance](/course/open/gov-chips-as-leverage?lang=en).",
            "all": "Most of the seven took far less than 10²⁵ FLOP. Which of them crossed the line of the AI Act? See [Chips as leverage: compute governance](/course/open/gov-chips-as-leverage?lang=en).",
            "count": "`above` put names in a `set()`, and did not count them. What did `names.add(name)` collect? See [Chips as leverage: compute governance](/course/open/gov-chips-as-leverage?lang=en).",
        },
    )
    quick_above
    return (quick_above,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Chips as leverage: compute governance](/course/open/gov-chips-as-leverage?lang=en), you saw why compute is a lever: chips are things, made in few places, and you can count them. A lever only works when someone uses it. Since October 2022, the United States has done so with export controls: a company that wants to sell the most advanced AI chips to China, or the machines to make them, needs a license, and mostly does not get one. Such a rule needs one number for each chip, and a line. Chip makers then design chips just below the line, and the rule moves. In this lesson, you work out that number for real chips, see how far below a line they stay, and add it up for a whole data center.

    **An everyday example.** A parcel service charges a higher price from 2 kilograms on. Shops soon pack their parcels at 1.95 kilograms, just under the line. The service can lower the line, or start to count something else as well, such as the size of a parcel. Chip makers and the rules on chips play the same game, with total processing performance as the weight.
    """)
    return


@app.cell(hide_code=True)
def predict_h20():
    guess_h20 = L.guess(
        "h20",
        question="In October 2022, the US drew the line for AI chips at a total processing performance of 4800. In 2024, Nvidia brought out the H20 for China. Where do you think the H20 lies? Answer before you read on.",
        options={
            "right": "At about half of the line: near 2400",
            "just": "Just below the line: near 4700",
            "tenth": "Far below: near 500",
            "above": "Above the line: Nvidia sells it with a license, as it does with its other chips",
        },
        reveal="**At about half: 2368.** By the numbers Tom's Hardware published in February 2024, the H20 does 148 trillion 16-bit operations per second, and 296 trillion 8-bit ones: 148 × 16 and 296 × 8 both give 2368. That is also just below 2400, where one of the lines for a notification starts since November 2023. Such a chip does not come about by accident: chip designers \"legally developed chips below the control thresholds\", in the words of CSET. In Exercise 1, you work out this number yourself.",
    )
    guess_h20
    return (guess_h20,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Export controls.** An export control is a rule that requires a license for selling certain goods or technology abroad, or forbids it. In the United States, the Bureau of Industry and Security (BIS), part of the Department of Commerce, keeps the list of controlled goods. On 7 October 2022, BIS announced rules to "restrict the PRC's ability to obtain advanced computing chips"; PRC stands for the People's Republic of China. The rules covered the machines to make advanced chips as well. Their purpose, in the words of BIS: to keep China from using such chips for "advanced military systems including weapons of mass destruction". The controls on chips took effect on 21 October 2022.

        **One number per chip.** A rule needs a measure that anyone can check: the total processing performance, TPP for short. The rule defines it as 2 × MacTOPS × the bit length of the operation. MacTOPS counts how many trillion multiply-accumulate operations a chip can do per second at most: a multiplication followed by an addition, the step a neural network does most. A data sheet counts a multiply-accumulate as two operations, so 2 × MacTOPS is simply the number of trillion operations per second on a data sheet. The bit length is how many bits each number of the operation has: 32 for a float32, 16 or 8 for the smaller formats that AI chips use. A chip that does twice as many 8-bit operations as 16-bit ones gets the same TPP for both. A chip can work with several bit lengths, and the rule takes the highest TPP of them. It counts dense numbers: some data sheets give numbers "with sparsity", a trick that skips half of the multiplications, and those are twice as large.

        **Lines and workarounds.** In 2022, a chip was controlled from a TPP of 4800, if it also reached a certain speed of the links between chips, its interconnect bandwidth. Nvidia then made versions of its chips with slower links: the A800, whose NVLink runs at 400 GB/s, and the H800, an H100 with its links cut "by about half". According to CSET, chip designers "legally developed chips below the control thresholds". On 17 October 2023, BIS announced an update, in effect since 17 November 2023. It took the interconnect bandwidth out of the rule, so the A800, with a TPP of 4992, now fell under the rule. It also added a second measure: the performance density, the TPP divided by the area of the chip in square millimeters, which, in the words of BIS, "is designed to preempt future workarounds". Since then, a chip is controlled with a TPP of 4800 or more, or with a TPP of 1600 or more and a performance density of 5.92 or more. Some chips just below these lines need a notification.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Reaching companies abroad.** The US rules reach goods made outside the US too. The Entity List names companies and organizations that need a license for almost anything under US export rules; the rules of 2022 applied to "twenty-eight existing entities on the Entity List that are located in the PRC". A foreign direct product rule puts a product made abroad under US rules when it was made with certain US technology, software or tools. The rules of 2022 brought two new rules of this kind, and in the words of BIS, the package "Expands the scope of the Export Administration Regulations (EAR) over certain foreign-produced advanced computing items".

        **The Netherlands and Japan.** Many machines to make chips do not come from the US, such as those of ASML in Veldhoven. The Netherlands has had a national export control measure for advanced machines to make chips since 1 September 2023. From 7 September 2024, it covers more deep ultraviolet (DUV) lithography machines, and from 1 April 2025, specific measuring and inspection equipment as well. The measure applies to exports to every destination outside the EU, and "The government will assess applications on a case-by-case basis, so this is not an export ban." From 23 July 2023, Japan's ministry METI "imposed export regulations on 23 types of advanced semiconductor manufacturing equipment"; exports to China need a specific license.

        **The rules keep moving.** On 15 January 2025, BIS published the AI Diffusion Rule, which sorted the countries of the world into tiers, each with its own rules for getting advanced chips. It was to apply from 15 May 2025, but on 13 May 2025, the Department of Commerce announced its rescission. Since 15 January 2026, BIS reviews licenses for China and Macau case by case, instead of with a presumption of denial, for "the Nvidia H200 and its equivalents": chips with a TPP below 21,000 and a memory bandwidth below 6500 GB/s. No more than half of the total of such a product may go to China and Macau, and a third-party lab tests each shipment. An interim final rule, in effect since 19 November 2026, formally rescinded the AI Diffusion Rule and its tiers. It looks at whole data centers as well: no advanced chips may go to a data center that gives companies headquartered in China, another country of Country Group D:5, or Macau access to more than 12 million aggregate TPP, the sum of the TPP of all its chips. Five more countries need a license: Indonesia, Malaysia, Singapore, Thailand and Brazil.

        **The numbers in code.** `C.FORMATS` is a dict with five chips. For each chip, it holds a dict with a bit length as key and the dense trillion operations per second at that bit length as value, as the makers or others published them; the course halved the numbers Nvidia gives with sparsity. `C.FORMATS["H20"]` is `{8: 296, 16: 148, 64: 1}`. `C.TPPS` holds the TPP of each chip, worked out by the course from these numbers. `C.LINE` is `4800`, `C.H200_LINE` is `21000`, and `C.SITE` is `12000000`, the aggregate TPP of the rule on data centers of November 2026.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **export control** | EK-sport kun-TROHL | a rule that requires a license for selling certain goods or technology abroad, or forbids it | `C.LINE` |
        | **total processing performance** (TPP) | TOH-tul PROSS-ess-ing per-FOR-munss | 2 × MacTOPS × the bit length: the trillion operations per second of a chip times the bits of each number, the highest over its bit lengths | `C.TPPS` |
        | **bit length** | BIT length | how many bits each number of an operation has, such as 8, 16 or 32 | the keys of `C.FORMATS["H20"]` |
        """),
        L.watch_out("This lesson is not legal advice. The course read the rules as they stood on 3 December 2026. Export controls on chips change often, sometimes within months, and a license depends on the buyer, the country and the use as well."),
        L.watch_out("A foreign direct product rule has nothing to do with the product rule for derivatives in mathematics: product here means a thing that is made."),
        L.watch_out("TPP is a measure of the rules, not of how fast a chip trains a model: memory, the links between chips and the software count too. The H20 has a far lower TPP than the H100, but more memory bandwidth: 4.0 TB/s against 3.35 TB/s."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To check chips against a line:

    1. Find the operations per second of a chip at each bit length, on a data sheet. Take the dense numbers: halve a number with sparsity.
    2. Multiply each number by its bit length.
    3. Keep the highest: that is the TPP of the chip.
    4. Compare it with the line, such as 4800: from the line on, a chip is controlled. A chip with less stays below it, by the line minus its TPP.
    5. For a group of chips, such as a data center: multiply the TPP of each kind of chip by how many there are, and add it all up. That is the aggregate TPP.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in `C.FORMATS` and `C.TPPS`? The cell shows the numbers of the H100, the TPP at its three bit lengths, the TPP of all five chips, the lines `C.LINE`, `C.H200_LINE` and `C.SITE`, and whether the H20 stays below the line of 4800. Run the cell.
    """)
    return


@app.cell
def example_formats():
    print(C.FORMATS["H100"])
    print(1979 * 8, 989.5 * 16, 67 * 64)
    print(C.TPPS)
    print(C.LINE, C.H200_LINE, C.SITE)
    print(C.TPPS["H20"] < C.LINE)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The H100 does `1979` trillion 8-bit operations per second, `989.5` trillion 16-bit ones and `67` trillion 64-bit ones. Times the bit lengths, that gives `15832`, `15832.0` and `4288`: Python writes a float with `.0`. The highest is 15832, the TPP of the H100, more than three times the line. `C.TPPS` holds `{'A800': 4992, 'H20': 2368, 'H100': 15832, 'H200': 15832, 'MI325X': 20880}`, the lines are `4800 21000 12000000`, and `True` says that the H20 stays below 4800. In Exercise 1, `tpp` works out the TPP of a chip; in Exercise 2, `under` gives how far chips stay below a line; in Exercise 3, `aggregate` adds up the TPP of a data center.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_tpp():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One number per chip

        `tpp(formats)` gives the total processing performance of a chip. `formats` is a dict like `C.FORMATS["H20"]`, with a bit length as key and the trillion operations per second at that bit length as value. `best` starts at 0, and the loop goes through `formats.items()`, one `bits` and `tera_ops` at a time; when `value` is greater than `best`, `best` becomes `value`. Replace the `...` with what `value` should be: the trillion operations per second times the bit length.

        The check calls `tpp(C.FORMATS["H20"])`, which should give `2368`. Then `tpp(C.FORMATS["MI325X"])`, which should give `20880`. Then more cases, with the H100, an empty dict, and a made-up chip without 8-bit operations among them.
        """),
        L.task("Make `value` the TPP at this bit length."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tpp():
    box_tpp = L.code_box("tpp", lines=8)
    box_tpp
    return (box_tpp,)


@app.cell(hide_code=True)
def check_tpp(box_tpp):
    result_tpp = L.check("tpp", box_tpp.value)
    result_tpp
    return (result_tpp,)


@app.cell(hide_code=True)
def hints_tpp():
    L.hints(
        "tpp",
        [
            "`value` is the TPP at one bit length. `tera_ops` is the number of trillion operations per second, and `bits` the bit length of each number, and the rule multiplies the two. Which sign multiplies in Python?",
            "Check by hand with `tpp(C.FORMATS[\"H20\"])`: 296 × 8 is 2368, 148 × 16 is 2368 too, and 1 × 64 is only 64. So the check expects `2368`.",
            "`        value = tera_ops ___ bits`",
        ],
        why="`tera_ops * bits` gives the TPP at one bit length, and the `if` keeps the highest. The check first shows cases in which the highest TPP comes from 8-bit operations, so a function that always multiplies by 8 only goes wrong in the other cases, such as `tpp({16: 300, 32: 100})`, a made-up chip without 8-bit operations.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_under():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Just below the line

        `under(tpps, line)` gives, for each chip below `line`, how far below it the chip stays. `tpps` is a dict like `C.TPPS`, with the name of a chip as key and its TPP as value. `room` starts as an empty dict, and the loop goes through `tpps.items()`, one `name` and `value` at a time; when the condition after `if` holds, `room[name] = line - value` stores how far the chip stays below the line. Replace the `...` with that condition: `value` is less than `line`. A chip with exactly the line is controlled, so it does not stay below it.

        The check calls `under(C.TPPS, 4800)`, which should give `{"H20": 2432}`. Then `under(C.TPPS, 21000)`, which should give `{"A800": 16008, "H20": 18632, "H100": 5168, "H200": 5168, "MI325X": 120}`. Then more cases, with a chip with exactly the line, a line of 1600, and an empty dict among them.
        """),
        L.task("Make the condition hold when `value` is less than `line`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_under():
    box_under = L.code_box("under", lines=7)
    box_under
    return (box_under,)


@app.cell(hide_code=True)
def check_under(box_under):
    result_under = L.check("under", box_under.value)
    result_under
    return (result_under,)


@app.cell(hide_code=True)
def hints_under():
    L.hints(
        "under",
        [
            "The condition compares two numbers: `value`, the TPP of one chip, and `line`. Which sign asks whether the first is less than the second, as in the last line of the worked example?",
            "Check by hand with `under(C.TPPS, 4800)`: only the H20, with 2368, has less than 4800, and 4800 - 2368 is 2432. So the check expects `{\"H20\": 2432}`.",
            "`        if value ___ line:`",
        ],
        why="`value < line` holds for each chip with less than the line; a chip with exactly the line falls under the rule. The check first shows cases in which no chip has exactly the line, so a function with `<=` only goes wrong in the other cases, such as `under({\"A\": 4800, \"B\": 4000}, 4800)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_aggregate():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A whole data center

        `aggregate(counts, tpps)` gives the aggregate TPP of a group of chips: the sum of the TPP of all chips in it. `counts` is a dict with the name of a chip as key and how many of that chip there are as value, such as `{"H100": 1000}`; `tpps` is a dict like `C.TPPS`. `total` starts at 0, and the loop goes through `counts.items()`, one `name` and `count` at a time. Replace the `...` with what this kind of chip adds: `count` chips, each with the TPP `tpps[name]`.

        The check calls `aggregate({"H100": 1, "H20": 1}, C.TPPS)`, which should give `18200`. Then `aggregate({"MI325X": 1}, C.TPPS)`, which should give `20880`. Then more cases, with 1000 H100 chips, a mix of H200 and H20 chips, and an empty dict among them.
        """),
        L.task("Make `total` grow by the TPP of all chips of this kind."),
    ])
    return


@app.cell(hide_code=True)
def exercise_aggregate():
    box_aggregate = L.code_box("aggregate", lines=6)
    box_aggregate
    return (box_aggregate,)


@app.cell(hide_code=True)
def check_aggregate(box_aggregate):
    result_aggregate = L.check("aggregate", box_aggregate.value)
    result_aggregate
    return (result_aggregate,)


@app.cell(hide_code=True)
def hints_aggregate():
    L.hints(
        "aggregate",
        [
            "`count` says how many chips of this kind there are, and `tpps[name]` gives the TPP of one of them. What do `count` chips add to `total` together?",
            "Check by hand with `aggregate({\"H100\": 1000}, C.TPPS)`: one H100 has a TPP of 15832, and 1000 of them have 15,832,000. So the check expects `15832000`.",
            "`        total = total + count ___ tpps[name]`",
        ],
        why="`count * tpps[name]` gives the TPP of all chips of one kind. The check first shows cases in which each kind of chip comes once, so a function that adds `tpps[name]` once only goes wrong in the other cases, such as `aggregate({\"H100\": 1000}, C.TPPS)`, where 1000 chips would count as one.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reach():
    mo.md(r"""
    ### Exercise 4. Rules that reach abroad

    A US rule cannot simply give orders to a factory in another country, and still the rules of 2022 reach chips made abroad.
    """)
    return


@app.cell(hide_code=True)
def choice_reach_cell():
    choice_reach = L.choice(
        "reach",
        question="How do the US rules of 2022 reach chips made outside the US?",
        options={
            "own": "The US owns the chip factories in other countries",
            "right": "Through foreign direct product rules: a chip made abroad with certain US technology or tools falls under US rules",
            "pact": "Every country signed a pact to follow US rules on trade",
            "list": "Through the Entity List, which names every chip that may not go to China, wherever it is made, with its TPP and its maker",
        },
        correct="right",
        why={
            "right": "Right: with such a rule, US technology brings US rules along, into the chips made with it. What does that mean for a factory abroad that wants to keep its US tools?",
            "own": "A country needs no factory of its own to set rules for it. What do factories abroad use that comes from the US?",
            "pact": "No pact like that exists; the Netherlands and Japan made measures of their own. What do factories abroad use that comes from the US?",
            "list": "The Entity List names companies and organizations, not chips. How do US rules reach a chip that a factory abroad makes with US technology?",
        },
    )
    choice_reach
    return (choice_reach,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Chips as leverage: compute governance](/course/open/gov-chips-as-leverage?lang=en), rules drew a line at the compute of a training; here, export controls draw a line at the compute of a chip. By your `tpp`, the H20 has a TPP of 2368, about half the line of 4800, and the MI325X 20,880. By your `under`, only the H20 of `C.TPPS` stays below 4800, and all five stay below the 21,000 of the rule on the H200 of January 2026, the MI325X by only 120. By your `aggregate`, a data center with 1000 H100 chips has an aggregate TPP of 15,832,000, above the 12 million of the rule of November 2026. A line on one number invites chips just below it, so the rules keep moving. Next on the route of this domain comes *More than a model: what an ML system is*: a model needs much more than chips before it works for the people who use it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_reach, result_aggregate, result_tpp, result_under):
    L.wrap_up(result_tpp, result_under, result_aggregate, choice_reach)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
