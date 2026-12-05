# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson prob-bayes-network. Route: course/route/lessen/onzekerheid.yaml. Checks and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("prob-bayes-network", "en")
    C = L.checks   # the network, its tables, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Why beliefs must add up: the Dutch book](/course/open/prob-dutch-book?lang=en) and [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_not():
    quick_not = L.choice(
        "quick-not",
        question="Your belief that it rains tomorrow is 0.2. Which belief that it stays dry keeps you safe from a Dutch book?",
        options={
            "right": "0.8",
            "same": "0.2",
            "one": "1",
            "any": "Any belief from 0 to 1, since the two beliefs are about different outcomes",
        },
        correct="right",
        why={
            "right": "Rain and dry cover every outcome, so the two beliefs must add up to 1: 1 − 0.2 = 0.8. In this lesson, the probability of no is always 1 minus the probability of yes.",
            "same": "0.2 + 0.2 is 0.4. What must the beliefs of all outcomes add up to? See [Why beliefs must add up: the Dutch book](/course/open/prob-dutch-book?lang=en).",
            "one": "0.2 + 1 is 1.2, and a bookmaker can sell you both tickets for more than they pay. What must the two add up to? See [Why beliefs must add up: the Dutch book](/course/open/prob-dutch-book?lang=en).",
            "any": "Rain and dry together cover every outcome. What happens to beliefs that do not add up to 1? See [Why beliefs must add up: the Dutch book](/course/open/prob-dutch-book?lang=en).",
        },
    )
    quick_not
    return (quick_not,)


@app.cell(hide_code=True)
def quick_check_into():
    quick_into = L.choice(
        "quick-into",
        question="A directed graph has the edges A → C, B → C and C → D. Which nodes have an edge pointing into C?",
        options={
            "right": "A and B",
            "d": "D",
            "all": "A, B and D",
            "none": "None, because in a directed graph only the edges that leave a node belong to it",
        },
        correct="right",
        why={
            "right": "A → C and B → C end at C. In this lesson, the nodes with an edge into a node are its parents.",
            "d": "C → D starts at C and points away from it. Where do the edges A → C and B → C end? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
            "all": "An edge points one way, from its first node to its second. Which way does C → D point? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
            "none": "A directed edge has two ends: it leaves one node and points into another. Which edges end at C? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
        },
    )
    quick_into
    return (quick_into,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Real questions involve many uncertain things at once: did it rain, was the sprinkler on, is the street wet? A table with the probability of every combination grows fast: 5 yes-no variables have 32 situations, 30 have more than a billion. A Bayesian network keeps it small by writing down only what directly affects what, and it still answers any question about any of its variables. Networks like this help doctors weigh symptoms, engineers find faults and spam filters weigh words.

    **An everyday example.** In the morning you see that the grass is wet. Did it rain, or was the sprinkler on? You look at the street: it is dry. Now rain seems unlikely, and the sprinkler likely. Without writing anything down, you reasoned along the arrows of a network: rain would have made the street wet too.
    """)
    return


@app.cell(hide_code=True)
def predict_numbers():
    guess_numbers = L.guess(
        "numbers",
        question="Five yes-no variables together have 32 situations, such as rain, no sprinkler, wet grass, wet street and drops on the window. How many numbers do you need to give the probability of every situation?",
        options={
            "right": "31",
            "all": "32",
            "five": "5",
            "ten": "10, two for each of the five variables: one for yes and one for no",
        },
        reveal="**31.** One probability per situation makes 32, but together they must add up to 1, so the last one follows from the other 31. With 30 variables you would need more than a billion. The Bayesian network of this lesson needs only 10.",
    )
    guess_numbers
    return (guess_numbers,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## The idea

    **Nodes and arrows.** A **Bayesian network** draws every variable as a node and every direct influence as an arrow, from cause to effect. Rain can make the grass wet, and so can the sprinkler; rain also makes the street wet and puts drops on the window. The parents of a node are the nodes with an arrow into it: the grass has two parents, rain and the sprinkler; the street and the drops have one, rain.

    **A table per node.** Every node has a **conditional probability table**: the probability of yes for every combination of the values of its parents. Rain has no parents, so its table is one number, 0.2; the sprinkler is on with 0.3. Wet grass has four rows: 0.99 with rain and sprinkler, 0.9 with rain alone, 0.8 with the sprinkler alone and 0.05 with neither, from dew. The street is wet with 0.9 after rain and 0.1 without, and the drops are there with 0.8 after rain and 0.02 without. That makes ten numbers; the probability of no is 1 minus the probability of yes.

    **A whole situation.** The **joint distribution** gives the probability of every whole situation. In a Bayesian network it is the product of one number from each table. Rain (0.2), no sprinkler (0.7), wet grass with rain and no sprinkler (0.9), a wet street after rain (0.9) and drops after rain (0.8) give 0.2 × 0.7 × 0.9 × 0.9 × 0.8 = 0.09072. This works because every node depends only on its parents: once you know whether it rained, the drops say nothing more about the street.

    **Asking a question.** To find the probability of rain when the grass is wet, go through all 32 situations, keep the ones with wet grass, and divide the probability of those with rain by the probability of all of them. You sum over everything you do not know. With wet grass, rain goes from 20 % to 45.7 %. Judea Pearl developed Bayesian networks in the 1980s, and a book by Pearl from 1988 made them a standard tool of AI.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("en"))
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | **Bayesian network** | variables as nodes and direct influences as arrows, with a table per node | rain → wet grass ← sprinkler |
    | parents | the nodes with an arrow into a node | the grass has rain and the sprinkler |
    | **conditional probability table** | the probability of yes of a node for every combination of the values of its parents | wet grass: 0.99, 0.9, 0.8 and 0.05 |
    | **joint distribution** | the probability of every whole situation, all variables at once | 0.09072 for one morning |
    | P(A \| B) | the probability of A, given that B is true | P(rain \| wet grass) is about 0.457 |
    | `2 ** k` | 2 to the power of k: 2 multiplied by itself k times | `2 ** 3` is 8 |
    | `GRASS[(rain, sprinkler)]` | a dictionary with pairs as keys: the number for one combination | `GRASS[(True, False)]` is 0.9 |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how a Bayesian network answers a question:

    1. Draw a node for every variable, and an arrow from every direct cause to its effect.
    2. Give every node a table: the probability of yes for every combination of the values of its parents.
    3. For a whole situation, multiply one number from each table, with 1 minus the number when a node is no.
    4. For a question such as P(rain | wet grass), add up the probabilities of the situations that fit what you see, add up those where rain is yes as well, and divide the second sum by the first.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 3 of the recipe by hand, for this morning: rain, no sprinkler, wet grass, a wet street and drops on the window. Each number comes from one table. Run the cell.
    """)
    return


@app.cell
def example_joint():
    # one number per table
    rain, sprinkler, grass, street, drops = 0.2, 0.7, 0.9, 0.9, 0.8
    p = 1
    for factor in [rain, sprinkler, grass, street, drops]:
        p = p * factor
        print(factor, round(p, 5))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Each line shows the number from one table and the product so far. Rain gives 0.2; no sprinkler 1 − 0.3 = 0.7; wet grass with rain and without the sprinkler 0.9; a wet street after rain 0.9; drops after rain 0.8. The product, 0.09072, is the probability of this whole morning: about 9 mornings in 100 look like this one.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Count the numbers

        `count(parents)` takes a dictionary `parents` from every node to the list of its parents, such as `PARENTS` for the rain network, and gives the numbers its tables need. The `for` loop goes through the nodes, one `node` at a time, and `total` adds them up. Replace the `...`, step 2 of the recipe: the numbers in the table of `node`, 2 to the power of its number of parents, `len(parents[node])`.

        The check calls `count(PARENTS)`: 10 must come back. Then five more: a chain of three nodes, three parents of one child, five nodes where each one has all earlier nodes as parents, one node alone, and no nodes at all.
        """),
        L.task("Add 2 to the power of the number of parents of every node."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count", lines=5)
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
            "A node without parents has a table of one number; with one yes-no parent, two rows; with two parents, four rows.",
            "`parents[node]` is the list of parents of `node`, `len(...)` gives its length, and `2 ** k` is 2 to the power of k.",
            "`        total = total + 2 ** len(___)`",
        ],
        why="`2 ** len(parents[node])` is the number of combinations of the values of the parents of `node`, one number each: 1 + 1 + 4 + 2 + 2 = 10 for the rain network.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_joint():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. One whole situation

        `joint(rain, sprinkler, grass, street, drops)` takes five values, `True` or `False`, and gives the probability of that whole situation. `chance(p_yes, value)` gives `p_yes` when `value` is `True`, and `1 - p_yes` when it is `False`. The first line already multiplies `chance(RAIN, rain)` and `chance(SPRINKLER, sprinkler)` into `p`. Replace the three `...`, step 3 of the recipe: one number from each of the tables `GRASS`, `STREET` and `DROPS`, picked by the values of the parents, such as `GRASS[(rain, sprinkler)]`, and turned into the probability of the node's own value with `chance`.

        The check calls `joint(True, False, True, True, True)`, this morning: about 0.09072 must come back. Then five more situations, among them a dry morning without anything.
        """),
        L.task("Multiply p by one number from each of the other three tables."),
    ])
    return


@app.cell(hide_code=True)
def exercise_joint():
    box_joint = L.code_box("joint", lines=6)
    box_joint
    return (box_joint,)


@app.cell(hide_code=True)
def check_joint(box_joint):
    result_joint = L.check("joint", box_joint.value)
    result_joint
    return (result_joint,)


@app.cell(hide_code=True)
def hints_joint():
    L.hints(
        "joint",
        [
            "In the worked example, wet grass with rain and no sprinkler gave 0.9: the row of `GRASS` for `(True, False)`.",
            "`GRASS[(rain, sprinkler)]` is the probability of wet grass for this rain and sprinkler, and `chance(..., grass)` turns it into the probability of the value of `grass`. The street and the drops only have rain as their parent.",
            "`    p = p * chance(GRASS[(rain, sprinkler)], ___)`, `    p = p * chance(STREET[___], street)` and `    p = p * chance(DROPS[rain], ___)`",
        ],
        why="Each line multiplies `p` by the number of one table, picked by the values of the parents, as the probability of the node's own value: 0.2 × 0.7 × 0.9 × 0.9 × 0.8 = 0.09072 for this morning.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ask():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Ask the network

        `ask(name, evidence)` gives the probability that the node `name` is yes, given `evidence`, a dictionary of what you see, such as `{"grass": True}`. `SITUATIONS` is a list of all 32 situations, each a dictionary from the five names to `True` or `False`. `fits(situation, evidence)` says whether a situation agrees with what you see, and `prob(situation)` gives its probability with the course's `joint`. Replace the two `...`, step 4 of the recipe: `bottom` adds up the probabilities of the situations that fit, and `top` those where `name` is `True` as well.

        The check calls `ask("rain", {"grass": True})`: about 0.4573 must come back. Then five more: rain with wet grass and the sprinkler on, rain with nothing seen, the street given drops, the sprinkler given wet grass without drops, and the drops given a wet street.
        """),
        L.task("Add the probability of every situation that fits to bottom, and to top when name is True."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ask():
    box_ask = L.code_box("ask", lines=9)
    box_ask
    return (box_ask,)


@app.cell(hide_code=True)
def check_ask(box_ask):
    result_ask = L.check("ask", box_ask.value)
    result_ask
    return (result_ask,)


@app.cell(hide_code=True)
def hints_ask():
    L.hints(
        "ask",
        [
            "P(rain | wet grass) = P(rain and wet grass) / P(wet grass): `top` collects the situations with both, `bottom` all situations with wet grass.",
            "`prob(situation)` is the probability of one situation; the two `if` lines already pick which situations count.",
            "`            bottom = bottom + ___(situation)` and `                top = top + prob(___)`",
        ],
        why="`bottom` collects the probability of every situation that fits what you see, `top` only those where `name` is `True` as well, and `top / bottom` is the conditional probability: 0.1854 / 0.4054, about 0.4573, for rain given wet grass.",
    )
    return


@app.cell(hide_code=True)
def text_explain():
    mo.md(r"""
    With wet grass, your `ask` makes both causes more likely: rain goes from 20 % to 45.7 %, the sprinkler from 30 % to 62.0 %. What happens when you learn one of them for sure?

    ### Exercise 4. One cause explains it away
    """)
    return


@app.cell(hide_code=True)
def choice_explain_cell():
    choice_explain = L.choice(
        "explain",
        question="The grass is wet, and rain stands at 45.7 %. Then you hear that the sprinkler was on. What happens to the probability of rain?",
        options={
            "right": "It falls, to about 23.6 %",
            "rises": "It rises, to about 81.8 %",
            "zero": "It falls to 0 %",
            "same": "It stays at 45.7 %, because rain and the sprinkler have no arrow between them",
        },
        correct="right",
        why={
            "right": "The sprinkler explains the wet grass, so rain no longer has to explain it: 23.6 %, just above the 20 % before you looked. Rain and the sprinkler do not affect each other, but once you know their common effect, news about one changes your belief in the other.",
            "rises": "81.8 % is what you get when you hear that the sprinkler was off. Does a second explanation of the wet grass make rain more needed, or less?",
            "zero": "Rain and the sprinkler can both happen on the same morning. Can the sprinkler rule out rain?",
            "same": "Before you look at anything, rain and the sprinkler are indeed independent. What changes once you know that their common effect, the wet grass, happened?",
        },
    )
    choice_explain
    return (choice_explain,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Look, and believe

    Set what you see for each node: unknown, yes or no. The picture shows the probability of yes of every node you have not seen, given what you have. Once your `ask` passes its check, the picture uses your own function.
    """)
    return


@app.cell(hide_code=True)
def explore_seen():
    seen_rain = mo.ui.dropdown(options=C.CHOICES["en"], value="unknown", label="Rain")
    seen_sprinkler = mo.ui.dropdown(options=C.CHOICES["en"], value="unknown", label="Sprinkler")
    seen_grass = mo.ui.dropdown(options=C.CHOICES["en"], value="yes", label="Wet grass")
    seen_street = mo.ui.dropdown(options=C.CHOICES["en"], value="unknown", label="Wet street")
    seen_drops = mo.ui.dropdown(options=C.CHOICES["en"], value="unknown", label="Drops")
    mo.hstack([seen_rain, seen_sprinkler, seen_grass, seen_street, seen_drops], wrap=True, justify="start")
    return seen_drops, seen_grass, seen_rain, seen_sprinkler, seen_street


@app.cell(hide_code=True)
def explore_picture(box_ask, seen_drops, seen_grass, seen_rain, seen_sprinkler, seen_street):
    _seen = {"rain": seen_rain.value, "sprinkler": seen_sprinkler.value, "grass": seen_grass.value,
             "street": seen_street.value, "drops": seen_drops.value}
    mo.Html(C.explore_html(_seen, L.lang, C.learner_fn("ask", box_ask.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    With wet grass alone, rain stands at 45.7 % and the sprinkler at 62.0 %. Set the sprinkler to yes, and rain falls to 23.6 %; set it to no, and rain climbs to 81.8 %. A dry street with the wet grass brings rain down to 8.6 %, as in the everyday example. Drops on the window alone push rain up to 90.9 %, and through rain they make a wet street (82.7 %) and wet grass (86.8 %) more likely too: news travels along the arrows in both directions.

    ### Bayesian networks in practice

    Bayesian networks help doctors weigh symptoms and test results, help engineers find the likely cause of a fault, and help spam filters weigh words. The tables can come from experts, from data, or from both. With many nodes, summing over all situations takes too long: a network of 30 yes-no nodes has more than a billion situations, and later lessons show smarter ways to answer a question.

    ### Exercise 5. What the drops add
    """)
    return


@app.cell(hide_code=True)
def choice_screen_cell():
    choice_screen = L.choice(
        "screen",
        question="You know that it rained. Then you see drops on the window. What happens to the probability of a wet street?",
        options={
            "right": "Nothing: it stays at 90 %",
            "rises": "It rises above 90 %",
            "falls": "It falls below 90 %",
            "proof": "It rises to 100 %, because drops on the window prove that the street got wet as well",
        },
        correct="right",
        why={
            "right": "The drops and the street only hang together through rain. Once you know whether it rained, the table of the street gives 0.9, whatever the drops say. This is what makes the joint distribution a product of one number per table.",
            "rises": "Without knowing about rain, drops do push up the wet street. What do they add once rain is known?",
            "falls": "Nothing in the network lets drops dry the street. Which node connects the drops and the street?",
            "proof": "The street has its own table, with rain as its only parent. Does that table look at the drops?",
        },
    )
    choice_screen
    return (choice_screen,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Why beliefs must add up: the Dutch book](/course/open/prob-dutch-book?lang=en) made probabilities add up to 1, here over all 32 situations of a joint distribution, and [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en) gave the nodes and the arrows. A Bayesian network stores a table per node, ten numbers instead of 31, multiplies one number per table for a whole situation, and answers a question by summing over what you do not know. The next lesson, *Project: your own Bayesian network*, puts this to work in your own project folder, for a question of your choice.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_explain, choice_screen, result_ask, result_count, result_joint):
    L.wrap_up(result_count, result_joint, result_ask, choice_explain, choice_screen)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
