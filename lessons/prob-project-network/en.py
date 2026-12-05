# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson prob-project-network. Route: course/route/lessen/onzekerheid.yaml. Checks, the course's network and the pictures: checks.py; the file the course puts in your project: project/prob/tools.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import draw
    from everything_ai.lesson import lesson

    L = lesson("prob-project-network", "en")
    C = L.checks   # the train network, the course's functions, the pictures and the report


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en) and [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_rows():
    quick_rows = L.choice(
        "quick-rows",
        question="A node of a Bayesian network has three yes-no parents. How many rows does its table have?",
        options={
            "right": "8",
            "three": "3",
            "six": "6",
            "four": "4, one for each parent and one for when none of them is yes",
        },
        correct="right",
        why={
            "right": "Right: 2 × 2 × 2 = 8, one row for every combination of the values of the three parents. In your project, every row of a table gets its own key.",
            "three": "A row belongs to a combination of the values of all the parents at once, not to one parent. How many combinations do three yes-no parents have? See [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en).",
            "six": "Two values for each of three parents gives 2 + 2 + 2 = 6, but a row fixes all three at once. Do the choices add up or multiply? See [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en).",
            "four": "Two of the parents can be yes while the third is no, and that is a row of its own. How many combinations do three yes-no parents have? See [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en).",
        },
    )
    quick_rows
    return (quick_rows,)


@app.cell(hide_code=True)
def quick_check_import():
    quick_import = L.choice(
        "quick-import",
        question="A check saves your function as `work/projects/prob/ask.py`. Which line imports that module in a later lesson?",
        options={
            "right": "`from prob import ask`",
            "suffix": "`import ask.py`",
            "work": "`from work.projects import ask`",
            "flip": "`from ask import prob`, with the module first and the folder after it",
        },
        correct="right",
        why={
            "right": "Right: Python looks in `work/projects/`, finds the package `prob` and the module `ask` in it, and `ask.ask(...)` then calls your function. Your project in this lesson grows the same way.",
            "suffix": "An import names a module without its `.py`, and the module lives in a package. Which package holds `ask.py`? See [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).",
            "work": "Python already looks in `work/projects/` by itself, so the import starts at the package inside it. Which package holds `ask.py`? See [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).",
            "flip": "After `from` comes the package, after `import` the module in it. Which of the two is the folder? See [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).",
        },
    )
    quick_import
    return (quick_import,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Why this matters

        In [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en), the course gave you a network with its tables, and your functions knew its five names. A network of your own needs more: a way to write down any network, a check that catches a wrong number before it spoils every answer, and an `ask` that works for every network. In this project you build all three, in your own project folder, `work/projects/prob/`: an `adds_up` that checks the rows of a table, a network for a question of your choice, and an `ask` that answers any question about any network. The course's example asks why the morning train is late. In the second step, *Project: association or cause?*, your project builds a world of causes and effects of your own design and finds out which comparison shows the effect you built in.

        **An everyday example.** A train is late, and the people on the platform guess why. One heard the storm last night; another saw works along the track last week. Each of them reasons with a small network of causes, and every guess changes once someone sees a fallen tree on the track.
        """),
        draw.project_steps(["Your Bayesian network", "Association or cause?"], 0,
                           here_label="← today", title="Where your project stands: prob"),
    ])
    return


@app.cell(hide_code=True)
def predict_total():
    guess_total = L.guess(
        "total",
        question="A row of a table holds 0.7, 0.29 and 0.01, which add up to 1. What does Python print for `print(sum([0.7, 0.29, 0.01]))`?",
        options={
            "right": "`0.9999999999999999`",
            "one": "`1.0`",
            "int": "`1`",
            "over": "`1.0000000000000002`, since Python rounds every number up a little",
        },
        reveal="**`0.9999999999999999`.** Python stores every number in binary, and 0.7, 0.29 and 0.01 have no exact binary form, just as 1/3 has no exact decimal form. Each one is stored as the nearest number Python can hold, and the tiny differences add up. A check with `total == 1` would call this good row wrong, so in this lesson a row adds up when its total lies within 0.000000001 of 1.",
    )
    guess_total
    return (guess_total,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A network as data.** In your project, a whole network is one dictionary with two keys. `"parents"` maps every node to the list of its parents, and `"tables"` maps every node to its table. A table is a dictionary from each row to the probabilities in that row: the key of a row is a tuple of the values of the parents, in the order of the list, and its value is a dictionary with the probability of `True` and of `False`. In the course's example, a storm at night can blow a tree onto the track, so the tree has one parent, the storm, and two rows: `(True,)`, a tuple with one value, gives `{True: 0.3, False: 0.7}`, and `(False,)` gives `{True: 0.01, False: 0.99}`. A node without parents has one row, the empty tuple `()`.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Rows that add up.** Every row is a probability distribution over the values of its node, so its numbers lie between 0 and 1 and add up to 1. A typo such as 0.4 for 0.04 slips in easily, and then every answer of the network is off. Python stores numbers in binary, so `sum` of 0.7, 0.29 and 0.01 gives 0.9999999999999999, and a check with `== 1` would call a good row wrong. A check allows a tiny distance instead: `abs(total - 1) > 1e-9` holds when the total lies more than 0.000000001 away from 1, above or below.

        **Any question about any network.** The `ask` of the rain network knew its five names. Your new `ask` gets the network as its arguments, so it works for the train, the rain, or any network of yours. `situations(list(parents))` gives every situation of the nodes, and `fits` keeps the ones that agree with what you see. For each node, `row(situation, parents[node])` picks the row of its table, and the value of the node in the situation picks the number. The probability of a situation is the product of those numbers, one per node, and the answer is the sum where the node you ask about is yes, divided by the sum of all situations that fit.

        **No circles.** The arrows of a Bayesian network never lead back to where they started: no node is its own parent, or the parent of its parent, and so on. With a circle, the product of the tables need not add up to 1 any more. So the check of your network looks for circles, as well as for rows that are missing or do not add up.
        """),
        L.watch_out("The probabilities of the train network are made up by the course, chosen so the numbers stay readable."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | `network` | in your project: a dictionary with `"parents"` and `"tables"` | `network["parents"]["late"]` is `["tree", "works"]` |
    | `(True,)` | a tuple with one value: the comma makes it a tuple | the row of the tree after a storm |
    | `()` | the empty tuple: the one row of a node without parents | `TABLES["storm"][()]` is `{True: 0.1, False: 0.9}` |
    | `abs(x)` | the distance of x from 0, without its sign | `abs(0.9 - 1)` is about 0.1 |
    | `1e-9` | 1 times 10 to the power −9 | 0.000000001 |
    | `situations(names)` | from your project's tools: every situation of yes-no nodes, as a list of dictionaries | `situations(["a", "b"])` gives 4 |
    | `row(situation, parents)` | from your project's tools: the values of the parents in a situation, as a tuple | `(True,)` for the tree after a storm |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how you build a Bayesian network of your own:

    1. Pick a question and the yes-no variables that matter for it, at most 12.
    2. Draw an arrow from every direct cause to its effect, with no circles.
    3. Give every node a table: a row for every combination of the values of its parents, with the probability of `True` and of `False`.
    4. Check that the numbers of every row lie between 0 and 1 and add up to 1, within a tiny distance.
    5. To ask a question, sum the probabilities of the situations that fit what you see, sum those where the node is yes as well, and divide the second sum by the first.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The course's train network, as your project stores it: every node with its parents and the number of rows of its table, steps 2 and 3 of the recipe. Then one row of the table of `late`. Run the cell.
    """)
    return


@app.cell
def example_train():
    # the course's network: parents and tables
    parents = C.PARENTS
    tables = C.TABLES
    for node in parents:
        print(node, parents[node], len(tables[node]))
    print(tables["late"][(False, True)])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The storm and the works have no parents, so their tables have one row each; the tree has two, the crowded platform two, and the late train four, for its two parents: 1 + 2 + 1 + 4 + 2 = 10 rows. The last line is one row of the table of `late`: no tree, but works on the track. Then the train is late with probability 0.6, and on time with 0.4. In Exercise 1 you check that rows like this one add up; in Exercise 2 you write a network of your own; in Exercise 3 you ask it questions.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_adds_up():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Rows that add up

        `adds_up(table)` takes one table and gives `True` when every row adds up to 1. The `for` loop goes through the rows, one `combination` of the values of the parents at a time, and `numbers` holds the probabilities of that row. The start code already gives `False` for a number below 0 or above 1, with `min` and `max`, and `total` adds up the row with `sum`. Replace the `...`, step 4 of the recipe: the condition for a row that does not add up, a `total` further than `1e-9` from 1. Once it is right, your `adds_up` goes into your project, as `work/projects/prob/tables.py`.

        The check calls `adds_up(TABLES["late"])` and `adds_up(WEATHER)`, tomorrow's weather with 0.7, 0.29 and 0.01: both should give `True`. Then five more tables: three that go wrong in their own way, an empty table and the table of the storm.
        """),
        L.task("Give the condition for a row whose total lies further than 1e-9 from 1."),
    ])
    return


@app.cell(hide_code=True)
def exercise_adds_up():
    box_adds_up = L.code_box("adds_up", lines=9)
    box_adds_up
    return (box_adds_up,)


@app.cell(hide_code=True)
def check_adds_up(box_adds_up):
    result_adds_up = L.check("adds_up", box_adds_up.value)
    result_adds_up
    return (result_adds_up,)


@app.cell(hide_code=True)
def hints_adds_up():
    L.hints(
        "adds_up",
        [
            "`abs(x)` is the distance of x from 0, without its sign, so `abs(total - 1)` is the distance of `total` from 1: about 0.1 for a total of 0.9, and for 1.1 as well.",
            "Check by hand with `adds_up(WEATHER)`: `sum` gives 0.9999999999999999, about 0.0000000000000001 away from 1, far closer than `1e-9`. So the check expects `True`.",
            "`        if abs(___) > ___:`",
        ],
        why="`abs(total - 1) > 1e-9` holds for a row whose total lies more than 0.000000001 from 1, above or below. `total != 1` would call the weather row wrong, and `total - 1 > 1e-9` would miss a row that adds up to less than 1.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_network():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Your own network

        `network` is a dictionary with two keys: `"parents"`, from every node to the list of its parents, and `"tables"`, from every node to its table. The start code holds the course's train network, with the probabilities of no left out of the table of `"late"`. Replace each `...` with 1 minus the probability of yes in the same row. Then make the network your own, if you like: change the numbers, rename the nodes, or build a network for a question of your choice, such as why your phone battery runs out early, with at most 12 nodes. Every node needs a table, with a row for every combination of the values of its parents in the order of its list, and every row a number for `True` and for `False`. Keep `network` on the last line.

        The check reads whether the course can use your network: every parent is a node, no arrows go round in a circle, every table has all its rows, and every row adds up to 1. What your network says is yours. Once it is right, your network goes into your project, as `work/projects/prob/network.py`.
        """),
        L.task("Fill in the probabilities of no in the table of late, and make the network your own if you like."),
    ])
    return


@app.cell(hide_code=True)
def exercise_network():
    box_network = L.code_box("network", lines=14)
    box_network
    return (box_network,)


@app.cell(hide_code=True)
def check_network(box_network):
    result_network = L.check("network", box_network.value)
    result_network
    return (result_network,)


@app.cell(hide_code=True)
def hints_network():
    L.hints(
        "network",
        [
            "In each row, the probability of `True` and of `False` together make 1: with 0.99 for yes, no is 0.01.",
            "Check by hand with the row `(False, False)` of `\"late\"`: without a tree and without works, the train is late with 0.05, so it is on time with 1 − 0.05. So the check expects 0.95 for no in that row.",
            "`        \"late\": {(True, True): {True: 0.99, False: ___}, (True, False): {True: 0.9, False: ___},`",
        ],
        why="Each `...` is 1 minus the probability of yes in its row: 0.01, 0.1, 0.4 and 0.95. The check only reads whether the course can use the network, so a network of your own, with other names and numbers, is right too.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ask():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Ask any network

        `ask(parents, tables, name, evidence)` gives the probability that the node `name` is yes, given `evidence`, a dictionary of what you see, for any network with these `parents` and `tables`. The first line imports three tools that the course put in your project, in `work/projects/prob/tools.py`: `situations` gives every situation of a list of nodes, here `list(parents)`, `fits` says whether a `situation` agrees with what you see, and `row` gives the values of the parents in a situation, as a tuple. For every situation that fits, `p` starts at 1 and the inner loop goes through every `node`. Replace the `...` with the number of the table of `node` for this situation: `tables[node]`, then the row of its parents, `row(situation, parents[node])`, then the value of `node` in this situation. After the inner loop, `bottom` adds up `p` for every situation that fits, and `top` for those where `name` is `True` as well. Once it is right, your `ask` goes into your project, as `work/projects/prob/ask.py`.

        The check calls `ask(PARENTS, TABLES, "storm", {"late": True})`, the train network with a late train: about 0.2539 must come back. Then six more questions, among them one about the rain network and one about a single coin.
        """),
        L.task("Multiply p by the number of the table of node for this situation."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ask():
    box_ask = L.code_box("ask", lines=15)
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
            "A table is a dictionary of dictionaries: `tables[\"tree\"][(True,)]` is the row after a storm, `{True: 0.3, False: 0.7}`, and `tables[\"tree\"][(True,)][False]` is 0.7, no tree on the track in spite of the storm.",
            "Check by hand with the situation where every node of the train is `False`: each node takes the number of `False` from its row, 0.9 × 0.99 × 0.9 × 0.95 × 0.9. So `p` should be about 0.686 for that situation.",
            "`                p = p * tables[node][row(situation, ___)][___]`",
        ],
        why="`tables[node][row(situation, parents[node])][situation[node]]` picks the table of `node`, the row for the values of its parents in this situation, and the number for its own value. The product over all nodes is the probability of the situation, and `top / bottom` gives about 0.2539 for a storm given a late train.",
    )
    return


@app.cell(hide_code=True)
def text_report():
    mo.md(r"""
    ### What your project can do now

    Your project now holds your `adds_up`, your network and your `ask`. Below, your `ask` answers questions about your network, both read from your project; a part you have not made yet comes from the course, with the train. First the beliefs before you see anything, then once you see one node: pick the node and what you see. Do the answers fit what you expect of your network? If one does not, change a number in Exercise 2 and check again, and the picture follows.
    """)
    return


@app.cell(hide_code=True)
def report_seen(result_network):
    _r = result_network   # so that the list of nodes follows your network
    _names = C.report_nodes()
    report_node = mo.ui.dropdown(options=_names, value=C.report_start(_names), label="What you see")
    report_value = mo.ui.dropdown(options=C.SEEN["en"], value="yes", label="Seen as")
    mo.hstack([report_node, report_value], justify="start")
    return report_node, report_value


@app.cell(hide_code=True)
def report_picture(report_node, report_value, result_ask):
    _r = result_ask   # so that this cell runs after every check of ask
    mo.Html(C.report(L.lang, report_node.value, report_value.value))
    return


@app.cell(hide_code=True)
def text_after_report():
    mo.md(r"""
    With the course's train, before you look at anything, the train is late on 13.6 % of mornings. A late train raises the storm from 10 % to 25.4 %, the tree from 3.9 % to 26.0 % and the works from 10 % to 45.1 %: a late train points most to the works, which are as common as a storm and make the train late more directly. Hear that there are works on the track as well, and the storm falls back to 11.7 %: the works explain the late train. A tree on the track makes the train late with 90.9 %, and the storm behind it climbs to 76.9 %.

    ### Exercise 4. A bigger network
    """)
    return


@app.cell(hide_code=True)
def choice_grow_cell():
    choice_grow = L.choice(
        "grow",
        question="Your `ask` goes through every situation of a network. How many situations is that for a network of 20 yes-no nodes?",
        options={
            "forty": "40",
            "square": "400",
            "right": "1,048,576",
            "each": "40, two values for each of the 20 nodes, one node after the other",
        },
        correct="right",
        why={
            "right": "Right: 2 ** 20 = 1,048,576 situations, each a product of 20 numbers. Every extra node doubles the work, so the course stops at 12 nodes, 4,096 situations. Later lessons show ways to answer a question without going through every situation.",
            "forty": "Each node can be yes or no, and a situation fixes all 20 at once. How many ways are there to pick yes or no for 20 nodes?",
            "square": "20 × 20 counts pairs of nodes, and a situation fixes all 20 at once. How many ways are there to pick yes or no for 20 nodes?",
            "each": "A situation gives every node a value at the same time, so the choices multiply. What is 2 × 2 × … × 2, with 20 twos?",
        },
    )
    choice_grow
    return (choice_grow,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Causes and clues in one picture: a Bayesian network](/course/open/prob-bayes-network?lang=en), the rain network had its own names, and your functions knew them; here a network is data, a dictionary of parents and tables, and your `ask` answers any question about any network. [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en) showed how a check saves your code in your project: your `adds_up`, your network and your `ask` are in `work/projects/prob/` now. In the second step, *Project: association or cause?*, your project builds a world of causes and effects and finds out when an association is a cause. The next lesson, *Learning a number with Bayes: prior, likelihood and posterior*, uses Bayes' rule to learn a number from data.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_grow, result_adds_up, result_ask, result_network):
    L.wrap_up(result_adds_up, result_network, result_ask, choice_grow)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
