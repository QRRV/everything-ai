# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-macroeconomics. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-macroeconomics", "en")
    C = L.checks   # tfp_gain, labor_effects and expected_change, the made-up technologies and plans, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en) and [Expected value and variance](/course/open/prob-expectation?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_productivity():
    quick_productivity = L.choice(
        "quick-productivity",
        question="With an AI assistant, support agents at one firm resolved 14 percent more issues per hour. What does that number tell you about the economy as a whole?",
        options={
            "right": "Little on its own: you also need the share of all work where AI helps that much",
            "grows": "That the economy grows 14 percent",
            "useless": "Nothing at all, since experiments say nothing",
            "every": "That every job gets 14 percent faster within a year or two, since the agents of one firm stand for all workers in the country and the tool works the same in every task",
        },
        correct="right",
        why={
            "right": "Right: the 14 percent holds for one task, at one firm, with one tool. For the economy as a whole, a gain counts only in the share of all work it reaches. How large would you guess that share is?",
            "grows": "The 14 percent holds for one task at one firm, not for all work in the economy. What else do you need to know? See [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en).",
            "useless": "An experiment with a control group says a lot, about the workers, task and tool it measured. How far does it reach? See [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en).",
            "every": "The experiment measured support agents at one firm with one tool; other jobs and tasks can differ a lot. What does one study hold for? See [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en).",
        },
    )
    quick_productivity
    return (quick_productivity,)


@app.cell(hide_code=True)
def quick_check_expected():
    quick_expected = L.choice(
        "quick-expected",
        question="A plan gives a change of -2 with a probability of 0.6, and a change of 10 with a probability of 0.4. What is its expected value?",
        options={
            "best": "10, the best outcome",
            "mean": "4, the mean of the two outcomes",
            "right": "2.8: -2 times 0.6, plus 10 times 0.4",
            "sum": "8, since you add up the two outcomes, -2 plus 10, and the probabilities only say how often each outcome comes up, which leaves the expected value as it is",
        },
        correct="right",
        why={
            "right": "Right: each outcome times its probability, added up: -1.2 plus 4 is 2.8. The plain mean, 4, would treat both outcomes as equally likely. Where could a company use this, in a choice between two plans?",
            "best": "The expected value weighs every outcome, not just the best one. What does each outcome add? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
            "mean": "The plain mean treats both outcomes as equally likely, while -2 comes up more often. How do you weigh each outcome? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
            "sum": "The probabilities matter: each outcome counts as much as its probability says. What do you multiply each outcome by? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
        },
    )
    quick_expected
    return (quick_expected,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en), AI made some workers faster in some tasks. But how much does AI add to the economy as a whole, and who gets the gain? In this lesson, you follow the simple sum of the economist Daron Acemoglu, which gives a small number; you see why automation can replace workers without making much more; and you meet the Turing trap of Erik Brynjolfsson. With the expected value of [Expected value and variance](/course/open/prob-expectation?lang=en), you compare what workers can expect from two plans.

    **An everyday example.** A supermarket replaces half of its cashiers with self-service kiosks. Customers scan their own groceries, a little slower than a cashier, and the store saves some wages, but it hardly sells more. A tool that lets each cashier also help customers find products would keep the people, and might sell more.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_tfp = L.guess(
        "tfp",
        question="In 2024, the economist Daron Acemoglu estimated how much AI raises total factor productivity in the US over ten years: the growth of output that more workers or more machines do not explain. What did Acemoglu find? Answer before you read on.",
        options={
            "zero": "Nothing: AI does not raise productivity",
            "right": "No more than about 0.7 percent in ten years",
            "ten": "About 10 percent in ten years",
            "double": "About 100 percent, a doubling in ten years, since AI can soon do almost all tasks that people do now, and much faster than people",
        },
        reveal="**No more than about 0.7 percent.** Acemoglu writes of \"no more than a 0.66% increase in total factor productivity (TFP) over 10 years\": less than 0.1 percent a year. In Exercise 1, `tfp_gain` follows the same sum.",
    )
    guess_tfp
    return (guess_tfp,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Total factor productivity.** **Total factor productivity**, or TFP, measures how much an economy makes beyond what more workers and more machines explain: better ways of working, better technology. When TFP grows 1 percent, the same people and machines make 1 percent more.

        **A simple sum.** In *The Simple Macroeconomics of AI*, of 2024, Daron Acemoglu of MIT works out the gain from AI with "a version of Hulten's theorem": the gain for the economy is the share of all tasks AI takes on, times the cost it saves there. For the share, the paper combines two studies: "This calculation implies that 20% of US labor tasks are exposed to AI." Not all of these are worth taking on: "among all exposed tasks, 23% can be profitably performed by AI". 23 percent of 20 percent is 4.6 percent of all tasks; that multiplication is the course's own. For the saving, Acemoglu takes "average overall cost savings of 14.4%" in these tasks; on labor alone, the saving is larger: "I take the average labor cost savings to be 27%". 4.6 percent times 14.4 percent gives 0.66 percent, over ten years. With more investment counted as well, GDP grows by about 1 percent in ten years in the estimate of Acemoglu. The paper appeared in *Economic Policy* in 2025.

        **And wages?** Acemoglu expects that "productivity gains from AI are unlikely to lead to sizable wage rises." More of the gain goes to the owners of machines and software, the capital: "AI will further expand the gap between capital and labor income as a whole."

        **Two effects of automation.** In *Automation and New Tasks*, of 2019, Daron Acemoglu and Pascual Restrepo split what automation does to work: "Effect of automation on labor demand = Productivity effect + Displacement effect." The **displacement effect** is negative: machines take over tasks of workers. The **productivity effect** is positive: when production gets cheaper, demand grows, for labor in other tasks too. "Automation therefore increases the size of the pie, but labor gets a smaller slice." New tasks work the other way: "Effect of new tasks on labor demand = Productivity effect + Reinstatement effect." The **reinstatement effect** comes from new tasks in which people are needed again: "The reinstatement effect is the polar opposite of the displacement effect".

        **So-so automation.** The danger for jobs and wages, Acemoglu and Restrepo write, comes from technologies "that generate small productivity improvements.": they replace workers, but they make little more. Such **so-so automation** brings the displacement effect with hardly any productivity effect. "Examples of so-so technologies include automated customer service, which has displaced human service representatives" "but is generally deemed to be low-quality and thus unlikely to have generated large productivity gains."

        **The Turing trap.** In 2022, Erik Brynjolfsson of Stanford wrote in *Daedalus* about AI built to do what people do, in the way people do it. The name comes from the Turing test, which asks whether a machine can pass for a person. Aiming AI at replacing people leads to "a situation I call the Turing Trap": "As machines become better substitutes for human labor, workers lose economic and political bargaining power". The trap means "being trapped in an equilibrium in which those without power have no way to improve their outcomes". Augmentation works the other way: "In contrast, when technologies augment human capabilities, more of the gains go to human workers." It can create new work: "With the invention of the airplane, a new job category was born: pilots." Yet, according to Brynjolfsson, "there are currently excess incentives for automation rather than augmentation": for example, "the U.S. tax code currently encourages capital investment over investment in labor".

        **Not the last word.** A sum this simple shows which numbers drive the answer, and with other shares and savings it gives other numbers, as Exercise 1 shows. Acemoglu adds that "New tasks created with AI can more significantly boost productivity.", but also that "some of the new AI-generated tasks are manipulative and may have negative social value".

        **From research to code.** The course turns these ideas into three functions on made-up data. `tfp_gain` follows the sum of Acemoglu. `labor_effects` adds up the three effects on labor demand for made-up technologies. And `expected_change` weighs each possible outcome of a made-up plan by its probability, as in [Expected value and variance](/course/open/prob-expectation?lang=en).
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Three bars: all tasks, the 20 percent exposed to AI, and the 4.6 percent AI can profitably take on. Times a cost saving of 14.4 percent, that gives 0.66 percent more TFP in ten years. Below, the two risks of this lesson: so-so automation, which replaces workers but adds little, and the Turing trap, in which AI imitates people and workers lose bargaining power.

        **The data in code.** `C.EXPOSED` is `0.2`, the share of tasks exposed to AI; `C.PROFITABLE` is `0.23`; `C.SAVING` is `0.144`, the overall cost saving; and `C.LABOR_SAVING` is `0.27`. `C.SCENARIOS` lists the four cases of the picture of Exercise 1, each as `(exposed, profitable, saving)`. `C.TECHS` is a dict of five made-up technologies, from `"kiosk"` to `"design_app"`, each with three effects on labor demand in percent: `(productivity, displacement, reinstatement)`. `C.AUTOMATION` holds the first three, without new tasks. `C.PLANS` is a dict of three made-up plans of a company, `"automate"`, `"augment"` and `"new_product"`, each a list of possible outcomes `(probability, change)`, with the change in percent of the total wages of its workers.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **total factor productivity (TFP)** | TOH-tul FAK-tur proh-duk-TIV-ih-tee | how much an economy makes beyond what more workers and more machines explain | `tfp_gain` |
        | **displacement effect** | dis-PLAYS-ment ih-FEKT | the fall in labor demand when machines take over tasks of workers | `displacement` |
        | **productivity effect** | proh-duk-TIV-ih-tee ih-FEKT | the rise in demand, for labor too, when production gets cheaper | `productivity` |
        | **reinstatement effect** | ree-in-STAYT-ment ih-FEKT | the rise in labor demand from new tasks in which people are needed | `reinstatement` |
        | **so-so automation** | SOH-soh aw-tuh-MAY-shun | automation that replaces workers but adds little productivity, such as many automated customer services | `labor_effects` |
        | **Turing trap** | TOOR-ing TRAP | Brynjolfsson's name for AI aimed at replacing people instead of helping them, so that workers lose bargaining power | |
        """),
        L.watch_out("The technologies, their effects and the plans of the company are made up by the course: they show the ideas of the sources, not their measurements."),
        L.watch_out("The 0.66 percent is an estimate of 2024 for the US, and it rests on its inputs: the share of exposed tasks, the share worth taking on, and the saving. Look at the date and the inputs before you use the number."),
        L.watch_out("A small gain for the economy as a whole is not a small change for every worker: in some tasks and jobs, AI can change a lot."),
        L.watch_out("Growth of TFP is not the same as growth of wages: Acemoglu expects more of the gain to go to capital than to workers."),
        L.watch_out("So-so automation and the Turing trap name risks, not laws of nature: which technology gets built, and how, is a choice of firms and of policy."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To weigh what a technology does for work:

        1. Find the share of all tasks it changes, not just the gain in one task.
        2. Multiply that share by the saving in these tasks, for the gain to the whole economy.
        3. Ask what it does to labor demand: the productivity effect, the displacement effect and the effect of new tasks.
        4. Check for so-so automation: does it replace workers while adding little?
        5. Compare plans by what workers can expect, each outcome weighed by its probability.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows the three numbers of Acemoglu in `C.EXPOSED`, `C.PROFITABLE` and `C.SAVING`, and the second case of `C.SCENARIOS`. Then one line splits the tuple of the made-up kiosk in `C.TECHS` into three names, and a loop goes through the outcomes of the plan `"new_product"` in `C.PLANS`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.EXPOSED, C.PROFITABLE, C.SAVING)
    print(C.SCENARIOS[1])

    productivity, displacement, reinstatement = C.TECHS["kiosk"]
    print(productivity, displacement, reinstatement)

    for probability, change in C.PLANS["new_product"]:
        print(probability, change)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.EXPOSED`, `C.PROFITABLE` and `C.SAVING` are `0.2`, `0.23` and `0.144`: shares, not percentages, so 23 percent is `0.23`. The second case of `C.SCENARIOS` has the labor saving `0.27` in the place of `0.144`. The kiosk has a productivity effect of `0.5`, a displacement effect of `-3.0` and no new tasks, `0.0`: the displacement effect is already negative. The loop gives each outcome of the new product as a probability and a change: `-2.0` percent with a probability of `0.6`, and `10.0` with `0.4`. In Exercise 1, `tfp_gain` works out the sum of Acemoglu; in Exercise 2, `labor_effects` adds up the three effects; in Exercise 3, `expected_change` weighs each change by its probability.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_tfp_gain():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A small number for the economy

        `tfp_gain(exposed, profitable, saving)` gives the growth of TFP in percent, rounded to 2 decimals. `exposed` is the share of all tasks exposed to AI, such as `0.2`; `profitable` is the share of the exposed tasks that AI can profitably take on, such as `0.23`; and `saving` is the cost AI saves in these tasks, as a share, such as `0.144`. `share` should hold the share of all tasks that AI takes on; the `return` line multiplies it by `saving` and by 100, and rounds it. Replace the `...` with the share of all tasks that AI takes on.

        The check calls `tfp_gain(0.2, 0.23, 0.144)`, which should give `0.66`. Then `tfp_gain(0.2, 0.23, 0.27)`, which should give `1.24`. Then more cases, with other shares of profitable tasks among them.
        """),
        L.task("Make `share` the share of all tasks that AI takes on."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tfp_gain():
    box_tfp_gain = L.code_box("tfp_gain", lines=4)
    box_tfp_gain
    return (box_tfp_gain,)


@app.cell(hide_code=True)
def check_tfp_gain(box_tfp_gain):
    result_tfp_gain = L.check("tfp_gain", box_tfp_gain.value)
    result_tfp_gain
    return (result_tfp_gain,)


@app.cell(hide_code=True)
def hints_tfp_gain():
    L.hints(
        "tfp_gain",
        [
            "`exposed` is a share of all tasks, `profitable` is a share of these exposed tasks, and `share` should hold the share of all tasks. Half of a half is a quarter: which sign gives a share of a share?",
            "Check by hand: 23 percent of 20 percent is 0.2 times 0.23, which is 0.046, so 4.6 percent of all tasks. Times the saving 0.144 and times 100, that gives 0.66. A hidden case has half of the exposed tasks profitable: then `tfp_gain(0.2, 0.5, 0.144)` should give `1.44`.",
            "`    share = exposed ___ ___`",
        ],
        why="`exposed * profitable` is the share of all tasks that AI takes on, a share of a share. The check first shows cases with 23 percent profitable, so `exposed * 0.23` gives the same there; but `tfp_gain(0.2, 0.5, 0.144)` should give `1.44`, not `0.66`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_labor_effects():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. More work, or less?

        `labor_effects(techs)` gives, for each technology, its effect on labor demand in percent. `techs` is a dict like `C.TECHS`, with a name and three effects for each technology. The loop goes through `techs.items()`: `name` is the name of a technology, and `productivity`, `displacement` and `reinstatement` are its productivity effect, its displacement effect and the effect of its new tasks. The displacement effect is negative, such as `-3.0`. `effects[name]` stores the total of each technology in the dict `effects`. Replace the `...` with the effect of the technology on labor demand: its three effects added up.

        The check calls `labor_effects(C.AUTOMATION)`, which should give `{"kiosk": -2.5, "callbot": -2.0, "robot": 1.5}`. Then `labor_effects({"spreadsheet": (5.0, -1.5, 0.0)})`, which should give `{"spreadsheet": 3.5}`. Then more cases, with technologies that create new tasks among them.
        """),
        L.task("Make `effects[name]` the three effects of the technology added up."),
    ])
    return


@app.cell(hide_code=True)
def exercise_labor_effects():
    box_labor_effects = L.code_box("labor_effects", lines=6)
    box_labor_effects
    return (box_labor_effects,)


@app.cell(hide_code=True)
def check_labor_effects(box_labor_effects):
    result_labor_effects = L.check("labor_effects", box_labor_effects.value)
    result_labor_effects
    return (result_labor_effects,)


@app.cell(hide_code=True)
def hints_labor_effects():
    L.hints(
        "labor_effects",
        [
            "`productivity`, `displacement` and `reinstatement` are the three effects of one technology, and `effects[name]` should hold their total. `displacement` is already negative. Which sign adds up numbers, negative ones included?",
            "Check by hand for the kiosk: 0.5 plus -3.0 plus 0.0 is -2.5, so the kiosk lowers labor demand: so-so automation. A hidden case has the assistant of `C.TECHS`, with new tasks: 1.5 plus -2.0 plus 1.0 gives `0.5`.",
            "`        effects[name] = productivity + ___ + ___`",
        ],
        why="`productivity + displacement + reinstatement` adds up all three effects; `displacement` is negative, so adding it lowers the total. The check first shows technologies without new tasks, so `productivity + displacement` gives the same there; but `labor_effects(C.TECHS)` should give `0.5` for the assistant, not `-0.5`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_expected_change():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. What can the workers expect?

        `expected_change(outcomes)` gives the expected change in percent, rounded to 2 decimals. `outcomes` is a list like `C.PLANS["new_product"]`, with a tuple `(probability, change)` for each possible outcome, and the probabilities add up to 1. `total` starts at `0`, and the loop goes through `outcomes`: `probability` is the probability of one outcome, and `change` its change in the total wages of the workers, in percent. `total += x` adds `x` to `total`, so each outcome adds its part of the expected value; the `return` line rounds the total. Replace the `...` with what each outcome adds to the expected value: its change, weighed by its probability.

        The check calls `expected_change(C.PLANS["automate"])`, which should give `-3.0`. Then `expected_change(C.PLANS["augment"])`, which should give `3.0`. Then more cases, with outcomes of different probabilities among them.
        """),
        L.task("Make each outcome add its change, weighed by its probability, to `total`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_expected_change():
    box_expected_change = L.code_box("expected_change", lines=6)
    box_expected_change
    return (box_expected_change,)


@app.cell(hide_code=True)
def check_expected_change(box_expected_change):
    result_expected_change = L.check("expected_change", box_expected_change.value)
    result_expected_change
    return (result_expected_change,)


@app.cell(hide_code=True)
def hints_expected_change():
    L.hints(
        "expected_change",
        [
            "`probability` is the probability of one outcome, `change` is its change, and `total` adds up what each outcome brings to the expected value. In [Expected value and variance](/course/open/prob-expectation?lang=en), you added each value times its probability. Which sign weighs `change` by `probability`?",
            "Check by hand for the new product: -2 times 0.6 is -1.2, and 10 times 0.4 is 4, together 2.8. The plain mean of -2 and 10 is 4: too high, since the drop is more likely than the gain. A hidden case is `C.PLANS[\"new_product\"]`, which should give `2.8`.",
            "`        total += probability ___ change`",
        ],
        why="`probability * change` weighs each change by its probability, and the loop adds these up. The check first shows plans in which every outcome has the same probability, so `change / len(outcomes)` gives the same there; but `expected_change(C.PLANS[\"new_product\"])` should give `2.8`, not `4.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A made-up Dutch insurer wants to replace its phone team with a chatbot. Customers find the chatbot worse than the people, and it saves only a little. The other option: give the team an AI assistant that drafts answers, so that the agents have time for new tasks, such as advice on a policy.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What fits the lesson best?",
        options={
            "cost": "The chatbot: any automation raises productivity, so in the end everyone gains",
            "right": "Weigh both: the chatbot looks like so-so automation, while the assistant can keep people and add new tasks",
            "neither": "Neither: AI does nothing for productivity",
            "boom": "The chatbot, since economists showed that AI makes the economy grow by 14 percent, so the jobs of the phone team come back elsewhere by themselves, in other firms and new sectors, within a year",
        },
        correct="right",
        why={
            "right": "Right: a chatbot that replaces people and saves little is so-so automation, and the assistant can add new tasks, as augmentation does. What would you ask the people in the phone team?",
            "cost": "Not all automation raises productivity much: so-so automation replaces workers and adds little, as with many automated customer services. Which option adds more?",
            "neither": "AI can raise productivity, as the experiment with support agents showed; the question is how much, and for whom. Which option adds more for the workers?",
            "boom": "The 14 percent held for support agents in one task at one firm, and Acemoglu expects far less for the economy as a whole. Which option keeps more of the gain with the workers?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en), you measured the gain of AI in one task; here, you followed what such gains add to the economy as a whole, and you weighed outcomes by their probabilities, as in [Expected value and variance](/course/open/prob-expectation?lang=en). By your `tfp_gain`, the numbers of Acemoglu give 0.66 percent more TFP in ten years, and 2.88 even if AI took on every exposed task. By your `labor_effects`, the kiosk and the callbot lower labor demand: so-so automation. By your `expected_change`, the workers can expect 3 percent less from automating and 3 percent more from augmenting. Next on the route of this domain comes *Skills for working with AI*: what people can learn to work well with AI.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_expected_change, result_labor_effects, result_tfp_gain):
    L.wrap_up(result_tfp_gain, result_labor_effects, result_expected_change, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
