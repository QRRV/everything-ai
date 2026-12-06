# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson causal-diagrams. Route: course/route/lessen/onzekerheid.yaml. Checks and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("causal-diagrams", "en")
    C = L.checks   # the three worlds, their diagrams, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Seeing, doing, imagining: the ladder of causation](/course/open/causal-ladder?lang=en) and [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_ladder():
    quick_ladder = L.choice(
        "quick-ladder",
        question="In the town with the vitamin pill, seeing gave 7.63 and doing gave 3.20. Where do the other 4.43 points come from?",
        options={
            "right": "From sport, which makes people take the pill and score higher anyway",
            "luck": "From luck: the noise of each person",
            "pill": "From the pill, which works better than doing shows",
            "coin": "From the coin, because a coin experiment always finds a smaller effect than people who choose for themselves",
        },
        correct="right",
        why={
            "right": "Sporty people take the pill more often and score 10 points higher anyway, so seeing mixes sport into the effect of the pill. This lesson draws that as a diagram, with sport as a confounder.",
            "luck": "Luck evens out over 2,000 people. What did the people with the pill have more often than the rest? See [Seeing, doing, imagining: the ladder of causation](/course/open/causal-ladder?lang=en).",
            "pill": "Doing sets the pill for everyone and measures the pill alone. What else differs between the people with the pill and without it? See [Seeing, doing, imagining: the ladder of causation](/course/open/causal-ladder?lang=en).",
            "coin": "The coin did not change the pill; it changed who takes it. What decides that when people choose for themselves? See [Seeing, doing, imagining: the ladder of causation](/course/open/causal-ladder?lang=en).",
        },
    )
    quick_ladder
    return (quick_ladder,)


@app.cell(hide_code=True)
def quick_check_parents():
    quick_parents = L.choice(
        "quick-parents",
        question="In the rain network, wet grass has two parents: rain and the sprinkler. What does that say about the arrows?",
        options={
            "right": "An arrow goes from rain and one from the sprinkler to wet grass",
            "reverse": "Arrows go from wet grass to rain and to the sprinkler",
            "each": "Rain and the sprinkler cause each other",
            "both": "Wet grass is only wet when it rained and the sprinkler was on, both at the same time",
        },
        correct="right",
        why={
            "right": "The parents of a node are the nodes with an arrow into it. In this lesson, the same dictionary of parents says which role a third variable plays.",
            "reverse": "Which way does an arrow point: from a cause to its effect, or back? See [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en).",
            "each": "Is there an arrow between rain and the sprinkler in the network? See [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en).",
            "both": "The table of wet grass gave 0.9 with rain alone and 0.8 with the sprinkler alone. What do the parents say, apart from the numbers? See [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en).",
        },
    )
    quick_parents
    return (quick_parents,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A model that learns from data finds what goes together. A decision needs to know what causes what, and that often hangs on a third variable: who chose a treatment, which patients reached the hospital, which applicants were hired and so ended up in the data. Taking that variable into account, by comparing within its groups or by looking at one group alone, can fix an estimate or break it. A causal diagram, a drawing of what causes what, says which of the two will happen before you look at a single number.

    **An everyday example.** Does studying raise a grade? Compare only students who got the same number of questions right, and studying seems to do nothing: answering questions right is the way studying raises the grade. Holding the right answers fixed hides the very effect you are looking for.
    """)
    return


@app.cell(hide_code=True)
def predict_academy():
    guess_academy = L.guess(
        "academy",
        question="2,000 young athletes apply to a sports academy, and 555 get in. Among the athletes who got in, the ones with talent score 7.6 points lower on effort than the rest. Among all 2,000 who applied, how far apart are the athletes with talent and without?",
        options={
            "right": "Close to 0 points",
            "same": "7.6 points, the same",
            "more": "More than 7.6 points",
            "half": "About 4 points, because the academy makes only part of the gap",
        },
        reveal="**0.00 points.** In this made-up world, talent and effort have nothing to do with each other. The academy takes athletes whose talent and effort together are high enough, so an athlete with talent gets in with less effort. Among the admitted, talent and effort seem to go against each other. This lesson shows when a comparison like that misleads.",
    )
    guess_academy
    return (guess_academy,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A causal diagram.** A **causal diagram** draws every variable as a box, with an arrow from each cause to what it affects. It looks like the Bayesian network of [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en), and it claims more: each arrow says that changing one box changes the other. To ask what X does to Y, look at how a third variable Z hangs together with the two. Three shapes cover the basic cases.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Confounder.** Z causes X and Y: sport makes people take a pill more often, and makes them fitter anyway. Everyone together, the comparison mixes the effect of the pill with that of sport, as in the town of [Seeing, doing, imagining: the ladder of causation](/course/open/causal-ladder?lang=en). Compare within each group of sport instead, and weight each group by its share of the people: the confounder drops out.

        **Mediator.** X causes Z, and Z causes Y: part of the effect runs along a path through Z. A learning app makes people practice more, and practice raises their test score; the app adds a little by itself as well. A **mediator** is a variable on such a path. To see the whole effect of the app, leave practice alone: within a group of practice, the part that runs through practice is gone.

        **Collider.** X and Y both cause Z: talent and effort both help an athlete get into an academy, and they do not affect each other. A **collider** is a variable with two arrows pointing into it. Everyone together, talent and effort do not go together, which is right. Look at the admitted athletes alone, or compare within the groups of admission, and an association appears out of nothing: an athlete with talent got in with less effort. This is **Berkson's paradox**, and choosing data by a collider is a form of **selection bias**.
        """),
        mo.Html(C.academy_html(L.lang)),
        mo.md(r"""
        **Three worlds.** The course simulated each shape with 2,000 made-up people and an effect built in. In the world of the pill, the pill adds 3 points of fitness. In the world of the app, a coin decides who gets the app; the app adds 1 point by itself and makes people practice a lot more often, 80 % against 30 %, and practice adds 4 points: 3 points on average. In the world of the academy, talent adds nothing to effort.
        """),
        L.watch_out("Data alone does not tell a confounder from a mediator or a collider: in all three shapes, Z goes together with X and with Y. The diagram comes from what you know about the world, such as which came first: sport before the pill, the app before practice."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | **causal diagram** | boxes for variables, with an arrow from each cause to what it affects | sport → pill |
    | **mediator** | a variable on a path from the cause to the outcome | practice, between the app and the score |
    | **collider** | a variable that two others both cause: two arrows point into it | admission, caused by talent and effort |
    | **selection bias** | an association that comes from the way the data was chosen, such as only the people a collider let through | the admitted athletes alone |
    | `len(x_g) / len(x)` | the share of all people that is in a group | 5 of 8 people: 0.625 |
    | `"Z" in parents["Y"]` | `True` when `"Z"` is in the list of parents of Y: an arrow goes from Z to Y | `"Z" in ["X", "Z"]` is `True` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how you read a causal diagram to estimate what X does to Y:

    1. Draw the diagram from what you know about the world: an arrow from each cause to what it affects.
    2. Find the role of the third variable Z: it causes X and Y (confounder), it lies on a path from X to Y (mediator), or X and Y both cause it (collider).
    3. For a confounder, compare within the groups of Z and weight each group by its share. For a mediator or a collider, compare everyone together, and do not choose the data by Z.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 3 for a confounder, with eight people of a small town. Run the cell.
    """)
    return


@app.cell
def example_eight():
    import numpy as np

    pill = np.array([1, 1, 0, 1, 0, 0, 0, 0])
    sporty = np.array([1, 1, 1, 0, 0, 0, 0, 0])
    fitness = np.array([72.0, 74.0, 70.0, 64.0, 58.0, 60.0, 61.0, 61.0])
    print(fitness[pill == 1].mean() - fitness[pill == 0].mean())
    for group in (0, 1):
        p = pill[sporty == group]
        f = fitness[sporty == group]
        print(group, f[p == 1].mean() - f[p == 0].mean(), len(p) / len(pill))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Everyone together, the people with the pill score 8.0 higher. Within sport, the pill adds 4.0 among the five people without sport and 3.0 among the three with sport. Group 0, without sport, holds 0.625 of the people, and group 1 holds 0.375. Weighted: 4.0 × 0.625 + 3.0 × 0.375 = 3.625, less than half of the 8.0.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_within():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Within groups

        `within(x, y, z)` takes three arrays of the same length: `x`, 1 for the cause and 0 without it, `y`, the outcome, and `z`, 1 or 0 for the third variable. The `for` loop goes through the two groups of `z`, one `group` at a time: `x_g` and `y_g` hold the `x` and `y` of the people with `z == group`. Replace the two `...`, step 3 of the recipe: `gap`, the mean of `y_g` where `x_g == 1` minus the mean where `x_g == 0`, and the share of all people in this group. `total` adds up the weighted gaps.

        `PILL`, `FITNESS` and `SPORTY` hold the world of the pill. The check calls `within(PILL, FITNESS, SPORTY)`, and about 3.00 must come back. Then five more, among them the worlds of the app and the academy and the eight people of the worked example.
        """),
        L.task("Compare within each group of `z`, and weight each gap by the share of its group."),
    ])
    return


@app.cell(hide_code=True)
def exercise_within():
    box_within = L.code_box("within", lines=8)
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
            "In the worked example, `f[p == 1].mean() - f[p == 0].mean()` gave the gap within one group, and `len(p) / len(pill)` its share.",
            "Here the arrays of the group are `x_g` and `y_g`, and all people are in `x`.",
            "`        gap = y_g[x_g == 1].mean() - y_g[x_g == 0].mean()` and `        total = total + gap * len(x_g) / ___`",
        ],
        why="`y_g[x_g == 1].mean() - y_g[x_g == 0].mean()` is the gap within one group, and `len(x_g) / len(x)` the share of the group: weighted and added up, 3.00 in the world of the pill, the effect built in.",
    )
    return


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Three worlds side by side

    Pick a world: the picture draws its diagram, and compares everyone together, within the groups of the third variable, and one group of it alone. Dashed: the effect built in. Once your `within` passes its check, the picture uses it.
    """)
    return


@app.cell(hide_code=True)
def explore_choose():
    explore_world = mo.ui.dropdown(options={"The pill, with sport": "confounder", "The app, with practice": "mediator",
                                            "Talent, with admission": "collider"},
                                   value="The pill, with sport", label="World")
    explore_world
    return (explore_world,)


@app.cell(hide_code=True)
def explore_picture(box_within, explore_world):
    mo.Html(C.explore_html(explore_world.value, L.lang, C.learner_fn("within", box_within.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    In the world of the pill, everyone together gives 7.98 and within sport 3.00: the comparison within groups finds the 3 built in. In the world of the app, it goes the other way: everyone together gives 2.99, and within practice 1.00. In the academy, everyone together gives 0.00, which is right, and within admission −6.69; the admitted alone give −7.56.

    ### Exercise 2. What a mediator hides
    """)
    return


@app.cell(hide_code=True)
def choice_mediator_cell():
    choice_mediator = L.choice(
        "mediator",
        question="In the world of the app, your `within` gives 1.00 with practice as `z`, and the app adds 3 points on average. Why does the comparison within groups find only 1?",
        options={
            "right": "Within a group, practice is fixed, so the 2 points through practice drop out",
            "small": "The groups are too small to measure the effect",
            "confounder": "Practice is a confounder, so the comparison is mixed",
            "weaker": "The app works worse for people who practice a lot, because they would have scored high anyway, so the effect shrinks",
        },
        correct="right",
        why={
            "right": "Among the people who practice a lot, the app changed nobody's practice, and the same holds among the rest. What is left is the 1 point the app adds by itself. To see the whole effect, compare everyone together: 2.99.",
            "small": "Each group holds about 1,000 people. Would a larger world change what is held fixed within a group?",
            "confounder": "Does practice cause the app, or does the app cause practice? Which way does the arrow go?",
            "weaker": "In this world, the app adds 1 point by itself for everyone, and practice adds 4 for everyone. Where do the other 2 points go when practice is held fixed?",
        },
    )
    choice_mediator
    return (choice_mediator,)


@app.cell(hide_code=True)
def text_exercise_role():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Read the diagram

        A diagram fits in a dictionary, like `PARENTS` in [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en): `parents` maps every variable to the list of its parents, the variables with an arrow into it. `role(parents)` gives the role of Z for the effect of X on Y. The first `if` finds a confounder: `"Z"` is in the parents of X and in those of Y. Replace the two `...`: the condition for a mediator, where X causes Z and Z causes Y, and the condition for a collider, where X and Y both cause Z.

        `MEDIATOR` is the diagram of the world of the app: `{"X": [], "Y": ["X", "Z"], "Z": ["X"]}`. The check calls `role(MEDIATOR)`, and `"mediator"` must come back. Then eight more diagrams, among them `COLLIDER` and `CONFOUNDER`.
        """),
        L.task("Write the condition for a mediator and the condition for a collider."),
    ])
    return


@app.cell(hide_code=True)
def exercise_role():
    box_role = L.code_box("role", lines=8)
    box_role
    return (box_role,)


@app.cell(hide_code=True)
def check_role(box_role):
    result_role = L.check("role", box_role.value)
    result_role
    return (result_role,)


@app.cell(hide_code=True)
def hints_role():
    L.hints(
        "role",
        [
            'In the new words, `"Z" in parents["Y"]` was `True` when an arrow goes from Z to Y.',
            "A mediator needs an arrow from X to Z and one from Z to Y; a collider needs an arrow from X to Z and one from Y to Z. Join two conditions with `and`.",
            '`    if "X" in parents["Z"] and "Z" in parents["Y"]:` and `    if "X" in parents["Z"] and ___ in parents["Z"]:`',
        ],
        why='`"X" in parents["Z"] and "Z" in parents["Y"]` finds the path X → Z → Y of a mediator, and `"X" in parents["Z"] and "Y" in parents["Z"]` the two arrows into a collider.',
    )
    return


@app.cell(hide_code=True)
def text_exercise_estimate():
    mo.vstack([
        mo.md(r"""
        ### Exercise 4. Pick the comparison

        `estimate(x, y, z, parents)` takes the three arrays of a world and its diagram, and gives the estimate of the effect of `x` on `y` that the diagram calls for. The course gives three functions: its `role` reads the diagram, `within` compares within the groups of `z`, and `seeing(x, y)` compares everyone together, `y[x == 1].mean() - y[x == 0].mean()`. Replace the two `...`, step 3 of the recipe.

        The check calls `estimate(PILL, FITNESS, SPORTY, CONFOUNDER)`, and about 3.00 must come back. Then five more, among them the worlds of the app and the academy with their diagrams.
        """),
        L.task("Compare within the groups of `z` for a confounder, and everyone together for every other diagram."),
    ])
    return


@app.cell(hide_code=True)
def exercise_estimate():
    box_estimate = L.code_box("estimate", lines=4)
    box_estimate
    return (box_estimate,)


@app.cell(hide_code=True)
def check_estimate(box_estimate):
    result_estimate = L.check("estimate", box_estimate.value)
    result_estimate
    return (result_estimate,)


@app.cell(hide_code=True)
def hints_estimate():
    L.hints(
        "estimate",
        [
            "Step 3 of the recipe: for a confounder, compare within the groups of Z; for a mediator or a collider, compare everyone together.",
            "`within(x, y, z)` compares within the groups, and `seeing(x, y)` compares everyone together. Each goes after a `return`.",
            "`        return within(x, y, z)` and `    return ___(x, y)`",
        ],
        why="`within(x, y, z)` removes a confounder, and `seeing(x, y)` keeps the whole effect past a mediator and makes none up at a collider: 3.00, 2.99 and 0.00 in the three worlds.",
    )
    return


@app.cell(hide_code=True)
def text_berkson():
    mo.md(r"""
    Your `estimate` left the collider alone. Outside a simulation, data often comes already chosen by a collider, and nobody tells you.

    ### Exercise 5. Berkson's paradox
    """)
    return


@app.cell(hide_code=True)
def choice_berkson_cell():
    choice_berkson = L.choice(
        "berkson",
        question="A food guide lists the restaurants of a city. In the guide, the places with the best food often have a poor location, and the other way around. What is the most likely reason?",
        options={
            "right": "A place with poor food and a poor location closes, so it is missing from the guide",
            "cooks": "Good cooks pick cheap places in poor locations",
            "lazy": "A good location makes a kitchen lazy",
            "hungry": "Guests in a poor location are hungrier when they arrive, so the same food tastes better to them than in the center",
        },
        correct="right",
        why={
            "right": "Staying open is a collider: good food and a good location both keep a place open. Among the places still open, a poor location goes with good food, even when the two have nothing to do with each other across all places that ever opened. That is Berkson's paradox.",
            "cooks": "Some may, but what would the guide show if food and location had nothing to do with each other, and only places that survive are listed?",
            "lazy": "Which places never make it into the guide? What keeps a restaurant open?",
            "hungry": "That would change how the food is rated, but which places are missing from the guide altogether?",
        },
    )
    choice_berkson
    return (choice_berkson,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1946 the statistician Joseph Berkson showed in *Biometrics Bulletin* that patients in a hospital can show an association between two diseases that does not hold outside it: when each disease raises the chance of ending up in the hospital, the patients are a selection, and in today's words the hospital is a collider. In 1995 the computer scientist Judea Pearl published "Causal diagrams for empirical research" in *Biometrika*: it shows how to read from a diagram which variables to take into account when you estimate an effect, and which ones to leave alone.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Seeing, doing, imagining: the ladder of causation](/course/open/causal-ladder?lang=en) measured how much of an association is a cause by setting the pill; here a diagram says when comparing within groups gets that answer from data you only watch: it removes a confounder, hides part of the effect behind a mediator, and makes an association out of nothing at a collider. [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en) drew arrows to share out probabilities; here the arrows claim causes, and the same dictionary of parents says which role a variable plays. The next lesson, *Project: association or cause?*, builds a world from your own diagram in your project folder and checks which estimate finds the effect you built in.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_berkson, choice_mediator, result_estimate, result_role, result_within):
    L.wrap_up(result_within, choice_mediator, result_role, result_estimate, choice_berkson)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
