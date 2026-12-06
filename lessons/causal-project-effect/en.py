# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson causal-project-effect. Route: course/route/lessen/onzekerheid.yaml. Checks, the course's world, the pictures and the report: checks.py; the file the course puts in your project: project/prob/sim.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import draw
    from everything_ai.lesson import lesson

    L = lesson("causal-project-effect", "en")
    C = L.checks   # the world of tutoring, the course's functions, the pictures and the report


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Confounder, mediator or collider: reading a causal diagram](/course/open/causal-diagrams?lang=en) and [Project: your own Bayesian network](/course/open/prob-project-network?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_groups():
    quick_groups = L.choice(
        "quick-groups",
        question="Rain makes people take the bus, and rain makes them late; the bus itself changes how late they are too. To find what the bus does to being late, how do you compare?",
        options={
            "right": "Within the groups of rain: on rainy days, then on dry days",
            "all": "Everyone together, without groups",
            "late": "Within the groups of being late",
            "bus": "Within the groups of the bus, so that people who took the bus are compared with each other",
        },
        correct="right",
        why={
            "right": "Right: rain causes the bus and being late, so it is a confounder. Within one kind of day, rain no longer mixes into the comparison. Your project does the same in this lesson, for any confounders.",
            "all": "On rainy days more people take the bus and more people are late anyway. What does that do to the comparison of everyone together? See [Confounder, mediator or collider: reading a causal diagram](/course/open/causal-diagrams?lang=en).",
            "late": "Being late is the outcome you want to explain. What is left to compare within a group where everyone is late? See [Confounder, mediator or collider: reading a causal diagram](/course/open/causal-diagrams?lang=en).",
            "bus": "Within a group of the bus, everyone took the bus, or nobody did. What is left to compare? See [Confounder, mediator or collider: reading a causal diagram](/course/open/causal-diagrams?lang=en).",
        },
    )
    quick_groups
    return (quick_groups,)


@app.cell(hide_code=True)
def quick_check_row():
    quick_row = L.choice(
        "quick-row",
        question="In your network, `parents[\"late\"]` is `[\"tree\", \"works\"]`. Which key of the table of late belongs to a tree on the track and no works?",
        options={
            "right": "`(True, False)`",
            "flip": "`(False, True)`",
            "dict": "`{\"tree\": True, \"works\": False}`",
            "names": "`(\"tree\", \"works\")`, the names of the parents in the order of the list",
        },
        correct="right",
        why={
            "right": "Right: the key of a row is a tuple of the values of the parents, in the order of the list: first the tree, then the works. In this lesson, the parents of your world follow its rows the same way.",
            "flip": "Which parent comes first in the list `[\"tree\", \"works\"]`, and which value does it have here? See [Project: your own Bayesian network](/course/open/prob-project-network?lang=en).",
            "dict": "That says the same, but a table uses a shorter key for each row. What kind of key did `row` give? See [Project: your own Bayesian network](/course/open/prob-project-network?lang=en).",
            "names": "The names are the same for every row of the table. What changes from one row to the next? See [Project: your own Bayesian network](/course/open/prob-project-network?lang=en).",
        },
    )
    quick_row
    return (quick_row,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Why this matters

        In [Confounder, mediator or collider: reading a causal diagram](/course/open/causal-diagrams?lang=en), the course built three worlds and you compared within groups. With real data, nobody tells you whether an estimate found the true effect. A simulated world is the one place where you know it, because you wrote it into the tables yourself: there you can test a way of estimating before you trust it on data of the real world. In this second step of your project, your world gets a `draw` that makes people from it, an `intervene` that sets a cause, and a `within` that compares within groups; a report puts three estimates next to the effect you built in.

        **An everyday example.** A school sees that students who get tutoring pass less often than students who do not. Should it stop the tutoring? First it should ask who gets tutoring: mostly the students who were already behind.
        """),
        draw.project_steps(["Your Bayesian network", "Association or cause?"], 1,
                           here_label="← today", title="Where your project stands: prob"),
    ])
    return


@app.cell(hide_code=True)
def predict_tutoring():
    guess_tutoring = L.guess(
        "tutoring",
        question="In the course's world of 5,000 students, 69 % of the students with tutoring pass, and 80 % of those without. What did the course build into the tables of its world?",
        options={
            "right": "Tutoring raises the chance to pass, by 0.13",
            "lowers": "Tutoring lowers the chance to pass, by about 0.11",
            "nothing": "Tutoring does not change the chance to pass",
            "mixed": "Tutoring lowers the chance to pass for students who are behind, and raises it for the rest",
        },
        reveal="**Tutoring raises the chance to pass by 0.13.** For a student who is behind it adds 0.2, for the rest 0.1. But students who are behind get tutoring far more often, 70 % against 10 %, and they pass less often anyway. So most students with tutoring were behind, and everyone together, the comparison points the wrong way. In this lesson you build such a world yourself and find the 0.13 back.",
    )
    guess_tutoring
    return (guess_tutoring,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A simulated world.** Your world is a network like the one of [Project: your own Bayesian network](/course/open/prob-project-network?lang=en), with `"parents"` and `"tables"`, and now every arrow claims a cause. To draw one person, go through the nodes so that every node comes after its parents: `order(parents)` gives such an order. Every node gets a random number between 0 and 1 of its own, and is yes when that number lies below the probability of yes in its row. A row with 0.3 then makes about 30 % of the people yes. Do it 5,000 times, and you have 5,000 people of a world you know completely: a **simulation**.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **The effect you built in.** The **causal effect** of a cause on an outcome is how much the chance of the outcome changes when you change the cause. In your world you can work it out from the tables: give everyone the cause, then nobody, and ask your network how often the outcome is yes. In the course's world, 84.5 % of the students pass when everyone gets tutoring, and 71.5 % when nobody does: an effect of 0.13. To give everyone the cause, `intervene` takes away the arrows into the cause and gives it a table with one row, yes with probability `p`: with `p` 1 everyone gets it, with 0 nobody.

        **Three estimates.** With real data you do not know the tables, only the people. The *raw comparison* takes the share of yes for the outcome among the people with the cause, minus the share among the people without it: `gap` in your project. *Within groups* of a confounder, you compare inside each group and weight each group by its share; with several confounders, every combination of their values is a group, and `situations` of your first step gives them all. In an *experiment*, a coin decides who gets the cause: `intervene` with `p` 0.5. The coin knows nothing about the people, so nothing else goes together with the cause any more, and the raw comparison of the experiment gives the causal effect. A **randomized controlled trial**, the way new medicines are tested, works the same way: chance decides who gets the medicine.
        """),
        L.watch_out("Within groups finds the effect only when your diagram is right and no confounder is missing. A coin needs no diagram, but you cannot always use one: nobody may make people smoke by a coin."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | **simulation** | data made with random numbers by a model whose rules you chose yourself | 5,000 students drawn from the world of tutoring |
    | **causal effect** | how much the chance of an outcome changes when you change the cause: with the cause for everyone, minus with the cause for nobody | 0.845 − 0.715 = 0.13 for tutoring |
    | **randomized controlled trial** | an experiment in which chance decides who gets the treatment | a coin decides who gets tutoring |
    | `order(parents)` | the nodes in an order in which every node comes after its parents | `["behind", "tutoring", "passes"]` |
    | `numbers[node] < p` | `True` with probability `p`, for a random number between 0 and 1 | `0.12 < 0.3` is `True` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how you find out whether an estimate finds a causal effect:

    1. Write a world with the effect built in: a network whose arrows are causes.
    2. Draw people from it: go through the nodes in order, and make each node yes when its random number lies below the probability of yes in its row.
    3. Work out the effect built in: the chance of the outcome with the cause for everyone, minus with the cause for nobody.
    4. Estimate it from the people alone: the raw comparison, the comparison within groups of the confounders, and an experiment with a coin.
    5. Put each estimate next to the effect built in.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 for one student, by hand, and then for the same student when a coin decides. Run the cell.
    """)
    return


@app.cell
def example_one():
    tables = C.WORLD["tables"]
    numbers = {"behind": 0.12, "tutoring": 0.62, "passes": 0.55}
    behind = numbers["behind"] < tables["behind"][()][True]
    tutoring = numbers["tutoring"] < tables["tutoring"][(behind,)][True]
    passes = numbers["passes"] < tables["passes"][(tutoring, behind)][True]
    print(behind, tutoring, passes)
    tutoring = numbers["tutoring"] < 0.5
    passes = numbers["passes"] < tables["passes"][(tutoring, behind)][True]
    print(tutoring, passes)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    0.12 lies below 0.3, so this student is behind. 0.62 lies below 0.7, the chance of tutoring for a student who is behind, so the student gets tutoring; 0.55 lies below 0.6, so the student passes. In the experiment a coin decides: 0.62 does not lie below 0.5, so no tutoring. With the same 0.55 the student now fails, because without tutoring a student who is behind passes with a chance of 0.4. The same student with the same luck, in another world.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_world():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Your world

        A world is a dictionary like the network of your first step, with `"parents"` and `"tables"`. The tables of the course's world are there already: being behind (`behind`) for 30 % of the students, tutoring (`tutoring`) for 70 % of the students who are behind and 10 % of the rest, and passing (`passes`) for every combination of tutoring and being behind. Replace the two `...` with the lists of parents of `tutoring` and of `passes`: the nodes with an arrow into it. The rows of `passes` are written for tutoring first, then being behind: row `(True, False)` is a student with tutoring who is not behind. Then make `world` your own if you like, with other numbers, other names or more nodes.

        The check reads whether the course can use your world: a table for every node, a row for every combination of the values of its parents, and no arrows that go round in a circle. When it can, the check saves your world in your project, as `work/projects/prob/world.py`.
        """),
        L.task("Fill in the parents of `tutoring` and of `passes`, and make the world your own if you like."),
    ])
    return


@app.cell(hide_code=True)
def exercise_world():
    box_world = L.code_box("world", lines=11)
    box_world
    return (box_world,)


@app.cell(hide_code=True)
def check_world(box_world):
    result_world = L.check("world", box_world.value)
    result_world
    return (result_world,)


@app.cell(hide_code=True)
def hints_world():
    L.hints(
        "world",
        [
            "An arrow goes from each cause to what it affects. Being behind changes the chance of tutoring; which two nodes change the chance to pass?",
            "A list of parents follows the order of the values in the rows of the table. A row of `tutoring` holds one value, being behind; a row of `passes` holds two, tutoring first.",
            "`    \"parents\": {\"behind\": [], \"tutoring\": [\"behind\"], \"passes\": [___, ___]},`",
        ],
        why="`\"tutoring\": [\"behind\"]` and `\"passes\": [\"tutoring\", \"behind\"]`: tutoring has one parent, being behind, and passing has two, in the order of the values in its rows.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_draw():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Draw a person

        `draw(network, numbers)` makes one person of a network: a dictionary from every node to `True` or `False`. `numbers` holds a random number between 0 and 1 for every node, and `person` grows one node at a time, in the order of `order(parents)`, from `work/projects/prob/sim.py`, a file the course put in your project. Replace the `...`: `p` is the probability that `node` is yes, the number for `True` in the row of its parents in `tables[node]`. `row(person, parents[node])` from your first step gives the key of that row: the values the parents already have in `person`.

        The check calls `draw(WORLD, {"behind": 0.12, "tutoring": 0.62, "passes": 0.55})`, the student of the worked example, and `{"behind": True, "tutoring": True, "passes": True}` must come back. Then five more: two other students, the same world written with `passes` first (`BACKWARDS`), the train network of your first step (`TRAIN`) and one coin (`COIN`). When it is right, the check saves your function in your project, as `work/projects/prob/draw.py`.
        """),
        L.task("Give `p` the probability of yes from the row of the parents of `node`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_draw():
    box_draw = L.code_box("draw", lines=12)
    box_draw
    return (box_draw,)


@app.cell(hide_code=True)
def check_draw(box_draw):
    result_draw = L.check("draw", box_draw.value)
    result_draw
    return (result_draw,)


@app.cell(hide_code=True)
def hints_draw():
    L.hints(
        "draw",
        [
            "In the worked example, `tables[\"tutoring\"][(behind,)][True]` was the probability of tutoring for a student who is behind.",
            "Here the row is `row(person, parents[node])`, for any node.",
            "`        p = tables[node][___][True]`",
        ],
        why="`tables[node][row(person, parents[node])][True]` takes the table of the node, the row of the values its parents have in `person`, and the probability of yes in that row.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_intervene():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Set the cause

        `intervene(network, cause, p)` gives a new network in which nothing decides `cause` any more but chance, with probability `p`. `parents` and `tables` start as copies made with `dict`, so the old network stays as it was. Replace the two `...`: the cause gets no parents, and a table with one row, the empty tuple `()`, in which yes has probability `p` and no `1 - p`. With `p` 1 everyone gets the cause, with 0 nobody, and with 0.5 a coin decides.

        The check calls `intervene(WORLD, "tutoring", 0.5)`, and the world with `parents["tutoring"] = []` and `tables["tutoring"] = {(): {True: 0.5, False: 0.5}}` must come back. Then five more: tutoring for everyone and for nobody, passing and being behind set, and the late train of `TRAIN`. When it is right, the check saves your function in your project, as `work/projects/prob/intervene.py`.
        """),
        L.task("Take the parents away from the cause, and give it one row with `p` for yes."),
    ])
    return


@app.cell(hide_code=True)
def exercise_intervene():
    box_intervene = L.code_box("intervene", lines=7)
    box_intervene
    return (box_intervene,)


@app.cell(hide_code=True)
def check_intervene(box_intervene):
    result_intervene = L.check("intervene", box_intervene.value)
    result_intervene
    return (result_intervene,)


@app.cell(hide_code=True)
def hints_intervene():
    L.hints(
        "intervene",
        [
            "A node without parents, such as `behind`, has the parents `[]` and a table with one row: `{(): {True: 0.3, False: 0.7}}`.",
            "The cause becomes such a node, with `p` for yes.",
            "`    tables[cause] = {(): {True: ___, False: ___}}`",
        ],
        why="`parents[cause] = []` takes away the arrows into the cause, and `tables[cause] = {(): {True: p, False: 1 - p}}` gives it one row: yes with probability `p`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_within():
    mo.vstack([
        mo.md(r"""
        ### Exercise 4. Within groups, for any confounders

        `within(people, cause, effect, confounders)` compares within groups, as the `within` of [Confounder, mediator or collider: reading a causal diagram](/course/open/causal-diagrams?lang=en) did, now for a list of people and any number of confounders. `situations(confounders)` from your first step gives every combination of their values, one `values` at a time: with `["behind"]` two, `{"behind": True}` and `{"behind": False}`; with no confounders one, `{}`, which every person fits. Replace the two `...`: `group`, the people for whom `fits(person, values)` holds, and the weight of the group, its share of all `people`, with `len`. `gap(group, cause, effect)` from `work/projects/prob/sim.py` gives the raw comparison inside the group, and `total` adds up the weighted gaps.

        `PEOPLE` holds the 5,000 students of the course's world, drawn with the course's `draw`. The check calls `within(PEOPLE, "tutoring", "passes", ["behind"])`, and about 0.134 must come back. Then five more, among them no confounders at all, the students of the experiment (`COIN_PEOPLE`) and two confounders in the train network (`TRAIN_PEOPLE`). When it is right, the check saves your function in your project, as `work/projects/prob/within.py`.
        """),
        L.task("Keep the people who fit these values, and weight each group by its share of all people."),
    ])
    return


@app.cell(hide_code=True)
def exercise_within():
    box_within = L.code_box("within", lines=10)
    box_within
    return (box_within,)


@app.cell(hide_code=True)
def check_within(box_within):
    result_within = L.check("within", box_within.value)
    result_within
    return (result_within,)


@app.cell(hide_code=True)
def hints_within():
    L.hints(
        "within",
        [
            "`[person for person in people if ...]` keeps the people for whom the condition holds.",
            "The condition is `fits(person, values)`, and the share of a group is its size divided by the number of all people.",
            "`        total = total + len(group) / ___ * gap(group, cause, effect)`",
        ],
        why="`[person for person in people if fits(person, values)]` keeps the group, and `len(group) / len(people)` is its share: weighted and added up, 0.134 within the groups of being behind, close to the 0.13 built in.",
    )
    return


@app.cell(hide_code=True)
def text_report():
    mo.md(r"""
    ### Your report

    The report runs your project on your world. Your `draw` makes 5,000 people, and your `intervene` with `p` 0.5 makes the world of the experiment, with 5,000 people of its own, drawn with the same random numbers. Then three estimates: the raw comparison with `gap`, your `within` with the groups you pick, and `gap` in the experiment. The effect built in comes from your `ask` of the first step, on your world with the cause for everyone and for nobody. Pick a cause, an effect and the groups: the picture marks them in your world. Until a part of your project passes its check, the course's version takes its place, and the picture says which.
    """)
    return


@app.cell(hide_code=True)
def report_choose(result_draw, result_intervene, result_within, result_world):
    (result_world, result_draw, result_intervene, result_within)   # made again after a check, which saves your code
    _start = C.report_choices()
    report_cause = mo.ui.dropdown(options=_start["names"], value=_start["cause"], label="Cause")
    report_effect = mo.ui.dropdown(options=_start["names"], value=_start["effect"], label="Effect")
    report_groups = mo.ui.multiselect(options=_start["names"], value=_start["groups"], label="Compare within groups of")
    mo.hstack([report_cause, report_effect, report_groups], justify="start", wrap=True)
    return report_cause, report_effect, report_groups


@app.cell(hide_code=True)
def report_picture(report_cause, report_effect, report_groups):
    mo.Html(C.report(L.lang, report_cause.value, report_effect.value, report_groups.value))
    return


@app.cell(hide_code=True)
def save_cell():
    save_button = mo.ui.run_button(label="Save the report")
    save_button
    return (save_button,)


@app.cell(hide_code=True)
def demo_save(report_cause, report_effect, report_groups, save_button):
    _msg = None
    if save_button.value:
        try:
            _text = C.report_text(L.lang, report_cause.value, report_effect.value, report_groups.value)
            _msg = f"*Saved as `{C.save(_text)}`, with your cause, effect and groups.*"
        except OSError:
            _msg = "*The report could not be saved: is the folder `work/projects/prob/` there, and may the course write in it?*"
    mo.output.replace(mo.md(_msg)) if _msg else mo.output.clear()
    return


@app.cell(hide_code=True)
def text_after_report():
    mo.md(r"""
    In the course's world, the raw comparison gives −0.107: the students with tutoring pass less often. Within the groups of `behind` it gives 0.134, and the experiment 0.130, both close to the 0.130 built in. Try another question in the same world as well: `behind` as the cause and `passes` as the effect, within the groups of `tutoring`. Now `tutoring` is a mediator, and within its groups the estimate misses the part of the effect that runs through tutoring.

    ### Exercise 5. Why the coin works
    """)
    return


@app.cell(hide_code=True)
def choice_coin_cell():
    choice_coin = L.choice(
        "coin",
        question="In your report, the experiment with a coin finds the effect built in without knowing anything about `behind`. Why does that work?",
        options={
            "right": "The coin decides who gets tutoring, so being behind no longer changes who gets it",
            "more": "The experiment has more students than the world as it is",
            "bigger": "A coin makes the effect of tutoring larger",
            "arrow": "The coin takes away the arrow from `tutoring` to `passes`, so passing no longer depends on tutoring",
        },
        correct="right",
        why={
            "right": "Right: the coin knows nothing about the students, so the students with tutoring and those without are alike in everything else, being behind included. What is left of the raw comparison is the effect of tutoring. In the picture of your world, the arrow from `behind` into `tutoring` is gone.",
            "more": "Both worlds have 5,000 students, drawn with the same random numbers. What decides who gets tutoring in each?",
            "bigger": "The tables of passing are the same in both worlds. What changes about who gets tutoring?",
            "arrow": "If passing no longer depended on tutoring, the experiment would find 0. Which arrows does `intervene` take away: the ones into the cause, or the ones out of it?",
        },
    )
    choice_coin
    return (choice_coin,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1926 the statistician Ronald Fisher, of the agricultural research station at Rothamsted in England, argued in *The arrangement of field experiments* that the plots of a field trial should get their treatment by chance, so that no difference in the soil can pass for the effect of a fertilizer. In 1951 Edward Simpson described in the *Journal of the Royal Statistical Society* how an association in a whole table can point the other way from the association in each of its parts; this is now called Simpson's paradox, and the world of tutoring is an example of it. In 1974 Donald Rubin wrote in the *Journal of Educational Psychology* how to estimate the causal effect of a treatment, in studies with chance deciding and in studies without.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Project: your own Bayesian network](/course/open/prob-project-network?lang=en) gave your project a way to write down a network and an `ask` that answers any question about it; here the network became a world of causes, and your `ask` works out the effect built into it. [Confounder, mediator or collider: reading a causal diagram](/course/open/causal-diagrams?lang=en) compared within the groups of a confounder in three worlds of the course; here your `within` does it for any confounders in a world of your own, and an experiment with a coin finds the effect without them. Your project now holds `world.py`, `draw.py`, `intervene.py`, `within.py` and your report.

    This is the last lesson of the basis of Uncertainty and causality. You scored forecasts and saw why beliefs must follow the rules of probability, told chance from not knowing, built a fuzzy controller, built and asked your own Bayesian network, learned a number with Bayes, chose with expected utility and the price of a year of health, and found a cause behind an association. Beyond the basis, this domain follows uncertainty over time with hidden Markov models and the Kalman filter, and finds a posterior by sampling and with variational inference.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_coin, result_draw, result_intervene, result_within, result_world):
    L.wrap_up(result_world, result_draw, result_intervene, result_within, choice_coin)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
