# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-tribes. Route: course/route/lessen/mens.yaml. Checks, the log of mornings, the three answers and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-tribes", "en")
    C = L.checks   # the lesson's log of mornings, the course's three answers and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [The statistical turn: from rules to counting](/course/open/hist-statistical-turn?lang=en), and one about [A neuron](/course/open/nn-neuron?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_counting():
    quick_counting = L.choice(
        "quick-counting",
        question='In the lesson on the statistical turn, a program chose between "then" and "than" by counting. What did it count?',
        options={
            "rules": "The rules of English grammar it was given",
            "right": "How often each word came before then and before than in example sentences",
            "letters": "The letters at the end of the word before the gap, such as er",
            "dictionary": "How often each word turns up in a dictionary of English, from the most common word to the least common one",
        },
        correct="right",
        why={
            "right": "The counter learned from example sentences, not from rules. In this lesson, that is one of three tribes in AI: the one that counts.",
            "rules": "Rules written by hand were what the counter replaced. What did it learn from instead? See [The statistical turn: from rules to counting](/course/open/hist-statistical-turn?lang=en).",
            "letters": "Looking at the ending er was the rule written by hand, before the counter. What did the counter look at? See [The statistical turn: from rules to counting](/course/open/hist-statistical-turn?lang=en).",
            "dictionary": "A dictionary lists each word once, so it says nothing about the gap. Which sentences did the counter learn from? See [The statistical turn: from rules to counting](/course/open/hist-statistical-turn?lang=en).",
        },
    )
    quick_counting
    return (quick_counting,)


@app.cell(hide_code=True)
def quick_check_neuron():
    quick_neuron = L.choice(
        "quick-neuron",
        question="A neuron has the weights `w = np.array([2, -1])` and the bias term `b = -0.5`, and gives 1 when `np.dot(w, x) + b` is above 0, and 0 otherwise. What does it give for `x = [1, 1]`?",
        options={
            "zero": "`0`, since one of the weights is negative",
            "two": "`2`, the weighted sum",
            "right": "`1`, since 2 − 1 − 0.5 is 0.5, which is above 0",
            "error": "An error, since `x` is a list and `w` is an array from NumPy, and `np.dot` cannot take one of each",
        },
        correct="right",
        why={
            "right": "The weighted sum is 2 · 1 + (−1) · 1 = 1, and with the bias term it is 0.5: above 0, so 1. In this lesson, you look for a bias term yourself.",
            "zero": "A negative weight only makes its own input count against the sum. Work out `np.dot(w, x) + b`: is it above 0? See [A neuron](/course/open/nn-neuron?lang=en).",
            "two": "The neuron gives 1 or 0, not the sum itself. What is `np.dot(w, x) + b`, and is it above 0? See [A neuron](/course/open/nn-neuron?lang=en).",
            "error": "`np.dot` takes a list and an array alike. What is `np.dot(w, x) + b` for `x = [1, 1]`? See [A neuron](/course/open/nn-neuron?lang=en).",
        },
    )
    quick_neuron
    return (quick_neuron,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    For decades, AI researchers argued about how to build intelligence. Write the knowledge down as rules? Count it from data? Or let a network of simple units learn it? Each answer was a bet, and the bets decided which ideas got money and attention, and which ones were forgotten for years. In this lesson, you meet the three tribes behind these bets and a second quarrel, between the neats and the scruffies; and you answer one question in three ways, in Python.

    **An everyday example.** A spelling checker can work in three ways: with rules a person wrote down, such as "i before e, except after c"; with counts of which spelling turns up most often in a lot of text; or with a neural network trained on text. The three can give the same advice, while the knowledge behind it comes from three different places.
    """)
    return


@app.cell(hide_code=True)
def predict_mix():
    guess_mix = L.guess(
        "mix",
        question="In 2016, a paper in the journal Nature described AlphaGo, a program that beat the European Go champion 5 games to 0. What was AlphaGo built from?",
        options={
            "networks": "Only neural networks, trained on games",
            "search": "Only a search through possible moves",
            "right": "Neural networks and a search through moves",
            "rules": "Thousands of rules that Go experts wrote down by hand",
        },
        reveal="**Neural networks and a search through moves.** Two kinds of neural network judged positions and suggested moves, and a search tried moves ahead, with many quick simulated games: Monte Carlo simulation, a method from statistics. A mix of tribes in one program. In this lesson, you meet the tribes behind such parts.",
    )
    guess_mix
    return (guess_mix,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three bets.** Since the 1950s, AI researchers have bet on different ways to build intelligence. In "The Master Algorithm" (2015), Pedro Domingos even counts five tribes. This lesson keeps to three that the course has met:

        - **Symbolic AI** bets on symbols and rules that people can read: facts, logic and if-then rules. In 1976, Allen Newell and Herbert Simon put the bet into words: "A physical symbol system has the necessary and sufficient means for general intelligent action." The programs of *The golden years: LISP, microworlds and SHRDLU* and *Expert systems and the boom of the 1980s* belong to this tribe; in 1985, the philosopher John Haugeland called it "good old-fashioned AI".
        - **Statistical AI** bets on chances counted from data, as in [The statistical turn: from rules to counting](/course/open/hist-statistical-turn?lang=en).
        - **Connectionism** bets on networks of simple units, such as [A neuron](/course/open/nn-neuron?lang=en), whose weights are learned from examples. *Neural networks come back: Hopfield, PDP and the prizes decades later* told its history.

        **One question, three answers.** Will it rain this afternoon? The course made up a log of 44 mornings: was the sky cloudy or clear, was the air pressure falling or steady, and did the afternoon bring rain? Each tribe answers in its own way. Symbols: a person writes the rule "rain when the morning is cloudy and the pressure is falling". Statistics: for each kind of morning, count how many afternoons were rainy, and say rain when that is more than half. Networks: a neuron with a weight for clouds and a weight for falling pressure; a neuron trained on the 44 mornings gives falling pressure about twice the weight of clouds.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        On three kinds of morning, the three answers agree. On clear mornings with falling pressure, the rule says dry, but 7 of the 10 such afternoons were rainy. The counts and the weights come from the data; the rule comes from what one person believed. Knowledge written by hand can be read and checked, but misses what nobody wrote down; knowledge learned from data finds it, but only where there is data.

        **Neats and scruffies.** A second quarrel cut across the tribes. In the mid-1970s, Roger Schank, a scruffy by Schank's own account, gave two camps their names. The neats wanted one formal method, such as logic, optimization or neural networks, and mathematics to prove that a program is correct; John McCarthy, Herbert Simon and Allen Newell were neats. The scruffies used whatever worked, many methods mixed and tested step by step; much of the work at MIT under Marvin Minsky in the 1970s was scruffy. In 1983, Nils Nilsson argued that the field needed both. In 2003, Stuart Russell and Peter Norvig wrote of "the victory of the neats" in their textbook; by 2021, they had changed their minds.

        **Today: a mix.** Today's systems mix the tribes. AlphaGo, described in Nature in 2016, combined neural networks that judge positions and suggest moves with a search through possible moves: an idea from symbolic AI, which Newell and Simon put in the title of their 1976 paper, "Computer Science as Empirical Inquiry: Symbols and Search". And the search used many quick simulated games, a method from statistics.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **symbolic AI** | sim-BOL-ic A-I | AI that works with symbols and rules that people can read, such as logic, facts and if-then rules, instead of numbers learned from data | `C.rule(1, 1)` |
        | **neats and scruffies** | NEETS and SKRUFF-eez | two old camps in AI: neats want one elegant method, backed by mathematics; scruffies build whatever works, with many methods mixed | — |
        """),
        L.watch_out("Tribe is a way of speaking: many researchers worked in more than one, and the borders were never sharp. Neat or scruffy is a different split from the three tribes: a neat can work with logic, and a neat can work with neural networks."),
        L.watch_out("The 44 mornings are made up by the course, to show the three ways side by side. A real weather forecast uses many more measurements and far more data."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Answer one question in three ways:

    1. Symbols: write the rule down as an `if` with `and`.
    2. Statistics: for each kind of case, divide the number of cases with a yes by the number of all cases of that kind: a chance.
    3. Networks: multiply each input by its weight, add the bias term, and say yes when the result is above 0.
    4. Compare the three answers for each kind of case.
    5. Ask where each answer comes from: a person, counts or weights.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.RAIN` is a dictionary with a key for each kind of morning, such as `(0, 1)`: not cloudy, and the pressure falling. The value is the number of mornings of that kind with a rainy afternoon. `C.DRY` has the mornings with a dry afternoon, and `C.rule(cloudy, falling)` is the rule a person wrote: 1 for rain, 0 for dry. The cell shows each kind of morning, its two numbers and the answer of the rule. Run the cell.
    """)
    return


@app.cell
def example_log():
    for _key in C.RAIN:
        print(_key, C.RAIN[_key], C.DRY[_key], C.rule(_key[0], _key[1]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    On cloudy mornings with falling pressure (9 against 1), the rule says rain, as most afternoons did. On clear mornings with falling pressure (7 against 3), the rule says dry, although most afternoons were rainy. In Exercise 1, you count like the statistical tribe; in Exercise 2, you set a neuron like the connectionists.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_chance():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Counting, like the statistical tribe

        `chance(rain, dry, key)` gets two dictionaries, `rain` and `dry`, with the number of rainy and dry afternoons for each kind of morning, and one kind of morning, `key`. `days` is the number of all mornings of that kind. Replace the `...` with the chance of rain: the part of these mornings with a rainy afternoon.

        The check calls `chance({(0, 1): 7, (1, 1): 9}, {(0, 1): 3, (1, 1): 1}, (0, 1))`, which should give `0.7`. Then other kinds of morning and other logs. The picture runs your function on the four kinds of morning in the log.
        """),
        L.task("Compute the chance of rain for one kind of morning."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chance():
    box_chance = L.code_box("chance", lines=4)
    box_chance
    return (box_chance,)


@app.cell(hide_code=True)
def check_chance(box_chance):
    result_chance = L.check("chance", box_chance.value)
    result_chance
    return (result_chance,)


@app.cell(hide_code=True)
def hints_chance():
    L.hints(
        "chance",
        [
            "`days` is the number of mornings of the kind `key`, and `rain[key]` the number of those mornings with a rainy afternoon. The chance of rain is the part of the `days` with rain.",
            "Divide with `/`: 7 rainy afternoons out of 10 mornings give `7 / 10`, which is `0.7`.",
            "`    return ___`",
        ],
        why="`rain[key] / days` divides the rainy afternoons by all mornings of that kind. In the log, that gives 0.7 for clear mornings with falling pressure and 0.9 for cloudy ones, and about 0.08 and 0.33 for the mornings with steady pressure.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_network():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A neuron, like the connectionists

        `network(x)` gets a morning `x` as a list `[cloudy, falling]`, such as `[0, 1]`: clear, with falling pressure. The neuron has the weights `w = np.array([1, 2])`, made with NumPy, which `import numpy as np` loads as `np`. It adds the bias term `b` to the weighted sum `np.dot(w, x)`, and when the result `z` is above 0, it says rain: 1. Replace the `...` with a bias term so that the neuron says rain on exactly the kinds of morning where most afternoons in the log were rainy: the mornings with falling pressure.

        The check calls `network([0, 1])`, which should give `1`, and `network([1, 0])`, which should give `0`. Then the other two kinds of morning. Training would find a bias term in the data; here, you look for one yourself. The picture puts your neuron on the four kinds of morning.
        """),
        L.task("Find a bias term that makes the neuron agree with the log."),
    ])
    return


@app.cell(hide_code=True)
def exercise_network():
    box_network = L.code_box("network", lines=11)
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
            "`b` is the bias term. The weighted sum `np.dot(w, x)` is 0, 1, 2 or 3 for the four kinds of morning; with `b` added, it should come out above 0 only for the mornings with falling pressure, where the weighted sum is 2 or 3.",
            "Try a number and work it out: with `b = -0.5`, a cloudy morning with steady pressure gives `1 - 0.5`, which is 0.5, above 0, so the neuron says rain there, and it should not. Should `b` be larger or smaller?",
            "`    b = ___`",
        ],
        why="`b = -1.5` puts the line between a weighted sum of 1 and one of 2: a cloudy morning with steady pressure gives `1 - 1.5`, which is −0.5, below 0, and a clear morning with falling pressure gives `2 - 1.5`, which is 0.5, above it. Every bias term above −2, up to −1, works as well.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_neat():
    mo.md(r"""
    ### Exercise 3. Neat or scruffy?

    Back to the second quarrel, with two teams of today.
    """)
    return


@app.cell(hide_code=True)
def choice_neat_cell():
    choice_neat = L.choice(
        "neat",
        question="Two teams build a program that plans routes for delivery vans. Team A uses one method from mathematics and proves that it always finds the shortest route. Team B combines rules of thumb from drivers with counts of past traffic jams, and keeps whatever works best in tests. Which team works like the neats?",
        options={
            "right": "Team A, while team B works like the scruffies",
            "swapped": "Team B, while team A works like the scruffies",
            "both": "Both teams, since both of them test their programs",
            "tribes": "Neither: neats and scruffies are two of the three tribes, so a route planner belongs to symbols, statistics or networks instead",
        },
        correct="right",
        why={
            "right": "Team A works like the neats: one formal method, with a proof that it is correct. Team B works like the scruffies: many methods mixed, tested until it works. Team B also mixes two tribes: rules written by hand and counts.",
            "swapped": "Team B mixes methods and keeps whatever works in tests. Which team has one method with a proof, as the neats wanted?",
            "both": "Testing is part of all work, but only one team proves its method correct. Which team wants one method with a proof?",
            "tribes": "Neat and scruffy is a different split from the three tribes: a neat can work with logic or with networks. Which team wants one method with a proof?",
        },
    )
    choice_neat
    return (choice_neat,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The statistical turn: from rules to counting](/course/open/hist-statistical-turn?lang=en), counts took the place of rules; in [A neuron](/course/open/nn-neuron?lang=en), you built the unit that connectionism is made of. Here, you saw them as two of three tribes, next to the symbolic AI of rules, and answered one question with a rule, a chance and a neuron. In *What counts as an AI system? Definitions in standards and law*, you look at how standards and laws draw the line around what counts as AI.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_neat, result_chance, result_network):
    L.wrap_up(result_chance, result_network, choice_neat)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
