# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson neuro-first-neurons. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("neuro-first-neurons", "en")
    C = L.checks   # fires and train, the made-up cells, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Neurons, synapses and brain areas](/course/open/neuro-neurons?lang=en) and [Neural networks come back: Hopfield, PDP and the prizes decades later](/course/open/hist-connectionist-revival?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_weak():
    quick_weak = L.choice(
        "quick-weak",
        question="In the course's neuron, the voltage leaks a little every millisecond. What happens with an input that stays too weak?",
        options={
            "later": "It adds up until the neuron fires, only later",
            "right": "The voltage stops rising below the limit, so the neuron never fires",
            "small": "The neuron fires smaller spikes, as high as the input",
            "rest": "The neuron fires once, and then needs a rest of a few seconds before it can take any input again",
        },
        correct="right",
        why={
            "right": "Right: the leak takes away as much as comes in, so the voltage settles below the limit. In this lesson, you meet a neuron with no leak at all: it only counts which inputs are on.",
            "later": "That holds for a neuron without a leak. With a leak, the voltage stops rising where as much seeps away as comes in. Where does it stop for a weak input? See [Neurons, synapses and brain areas](/course/open/neuro-neurons?lang=en).",
            "small": "A spike is all or nothing: always the same height. What happens to a voltage that never reaches the limit? See [Neurons, synapses and brain areas](/course/open/neuro-neurons?lang=en).",
            "rest": "The rest after a spike lasts a millisecond or two, not seconds, and a weak input gives no spike at all. Why not? See [Neurons, synapses and brain areas](/course/open/neuro-neurons?lang=en).",
        },
    )
    quick_weak
    return (quick_weak,)


@app.cell(hide_code=True)
def quick_check_store():
    quick_store = L.choice(
        "quick-store",
        question="A Hopfield network stores the pattern `[1, -1, 1]`. Which weight does the connection between the first and the second neuron get?",
        options={
            "right": "−1, since the two neurons differ in the pattern",
            "one": "1, since every connection that stores a pattern gets the weight 1",
            "zero": "0, since a neuron is not linked to itself",
            "sum": "1, the sum of the three values of the pattern, 1 − 1 + 1, since the network adds them all up",
        },
        correct="right",
        why={
            "right": "Right: 1 times −1 gives −1, the weight of two neurons that differ. In this lesson, you meet the idea behind such a rule, from Donald Hebb.",
            "one": "Only neurons that agree get 1, and here the first neuron is 1 and the second −1. Which weight do two neurons that differ get? See [Neural networks come back: Hopfield, PDP and the prizes decades later](/course/open/hist-connectionist-revival?lang=en).",
            "zero": "The weight 0 belongs to a neuron and itself, and here two different neurons meet. Which weight do they get? See [Neural networks come back: Hopfield, PDP and the prizes decades later](/course/open/hist-connectionist-revival?lang=en).",
            "sum": "The weight of one connection comes from the two neurons it joins, not from the whole pattern. What do 1 and −1 give? See [Neural networks come back: Hopfield, PDP and the prizes decades later](/course/open/hist-connectionist-revival?lang=en).",
        },
    )
    quick_store
    return (quick_store,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A real neuron leaks, adds up and fires spikes over time. To reason about what networks of neurons can do, Warren McCulloch and Walter Pitts left almost all of that out in 1943: their neuron is on or off, and it fires when enough of its inputs are on. With that, a brain became a network of logic. Their networks did not learn, though. Six years later, Donald Hebb proposed how learning could work: a synapse grows stronger when the cells on both sides fire together. In this lesson, you build the neuron of McCulloch and Pitts in Python, make it compute and, or and not, and let a weight grow with the rule of Hebb.

    **An everyday example.** A path across a lawn. Nobody plans it: each time someone walks the same line, the grass there is pressed down a little more, the path gets easier to follow, and so it gets used even more. Hebb thought synapses work in a similar way: a connection that is used grows. What would stop such a path from getting wider and wider?
    """)
    return


@app.cell(hide_code=True)
def predict_logic():
    guess_logic = L.guess(
        "logic",
        question="McCulloch and Pitts had only units that are on or off, each with a fixed limit. Can a network of such units compute a statement such as \"a and not b, or c\"? Answer before you read on.",
        options={
            "no": "No: logic needs a real computer with a memory",
            "right": "Yes: and, or and not each take one unit, and units can be chained",
            "learn": "Only after the network has learned the statement from many examples",
            "two": "Only statements with two inputs, since one unit compares two numbers, and this statement has three inputs",
        },
        reveal="**Yes.** In the words of their paper, \"neural events and the relations among them can be treated by means of propositional logic\": for any logical expression satisfying certain conditions, \"one can find a net behaving in the fashion it describes\". A unit with the limit 2 and two inputs is an and, with the limit 1 an or, and an inhibitory input gives a not. Chain them, and \"a and not b, or c\" takes two units: one for a and not b, and one for the or with c.",
    )
    guess_logic
    return (guess_logic,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two authors.** Warren McCulloch (1898–1969) was, in the words of a course chapter on their neuron, "a Yale-trained physician and neurophysiologist"; Walter Pitts (1923–1969), "a self-taught teenage logician". According to English Wikipedia, Pitts had run away from home in Detroit at 15. In 1943, the two published *A logical calculus of the ideas immanent in nervous activity* in the Bulletin of Mathematical Biophysics.

        **A neuron of logic.** The paper starts from five assumptions about neurons. The first: "The activity of the neuron is an 'all-or-none' process." The second: "A certain fixed number of synapses must be excited within the period of latent addition", a window of less than a quarter of a millisecond. And the fourth: "The activity of any inhibitory synapse absolutely prevents excitation of the neuron at that time." A **McCulloch-Pitts neuron** is a model of a neuron from 1943 with inputs that are on or off: it fires when enough of its excitatory inputs are on and none of its inhibitory inputs, and networks of such units can compute logical statements. Every input that is on counts 1, and a single inhibitory input that is on stops the neuron, however many other inputs are on. In Exercise 1, you write it.

        **Logic from neurons.** With the limit 2 and two inputs, the neuron fires only when both are on: and. With the limit 1, one input is enough: or. With the limit 0, the neuron fires by itself, unless its inhibitory input is on: not. The paper goes further: a net furnished with a tape "can compute only such numbers as can a Turing machine", and each of those numbers can be computed by such a net. The nets do not learn, though: "The structure of the net does not change with time."

        **Hebb's rule.** In 1949, the Canadian psychologist Donald Hebb published *The Organization of Behavior*, with a proposal about learning: "When an axon of cell A is near enough to excite a cell B and repeatedly or persistently takes part in firing it, some growth process or metabolic change takes place in one or both cells such that A's efficiency, as one of the cells firing B, is increased." **Hebbian learning** is the learning rule that a connection between two neurons gets stronger when both neurons are active at the same time; the rule needs no teacher, only the activity on both sides of the connection. The short version, "cells that fire together wire together", is not Hebb's: it appeared in 1992, in an article by Carla Shatz in Scientific American, and Löwel and Singer wrote "neurons wire together if they fire together" in Science that same year. As a formula, the change of a weight is a rate times the activity before the synapse times the activity after it; slides of a course at MIT write it as "Δw = α x v". If either cell is silent, the product is 0, and nothing changes. In Exercise 2, you write that rule.

        **Evidence, and a problem.** For decades, Hebb's rule was a proposal. In 1973, Bliss and Lømo showed that repeated stimulation of cells in the hippocampus of a rabbit made their connections stronger, an effect called long-term potentiation. And the plain rule has a problem: the weights only grow. English Wikipedia puts it like this: "Hebb's rule has synaptic weights approaching infinity with a positive learning rate." In 1982, Erkki Oja changed the rule so that the weights stay in bounds, "through multiplicative normalization"; with Oja's rule, one neuron learns the direction in which its inputs vary most. In Exercise 3, you say what happens without such a change.

        **And AI?** The neuron of *A neuron* is a McCulloch-Pitts neuron with two changes: weights, so that some inputs count more than others, and a bias term in place of the fixed limit. With weights that change, a network no longer needs every connection set by hand. Most neural networks today learn from examples with the right answer, not with the rule of Hebb, as later lessons show.

        The picture shows the three ideas side by side:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Left: a neuron of logic, with two inputs, a and b, and an inhibitory input, stop, which ends in a short bar; it fires when at least 2 inputs are on and stop is off. Middle: the table of all four pairs of a and b: with the limit 2, the neuron is an and; with the limit 1, an or. Right: cell A and cell B fire at the same moments, and the connection from A to B grows from thin to thick.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **McCulloch-Pitts neuron** | muh-KUL-uk PITS NOOR-on | a model of a neuron from 1943 with inputs that are on or off: it fires when enough of its excitatory inputs are on and none of its inhibitory inputs, and networks of such units can compute logical statements | `fires(excite, inhibit, threshold)` |
        | **Hebbian learning** | HEB-ee-un LUR-ning | the learning rule that a connection between two neurons gets stronger when both neurons are active at the same time; the rule needs no teacher, only the activity on both sides of the connection | `train(pairs, weight, rate)` |
        """),
        L.watch_out("The neuron of McCulloch and Pitts is a model of logic, not of a real cell: it leaves out the leak, the timing of spikes and synapses of different strengths."),
        L.watch_out("The cells in Exercise 2 are made up, and with the plain rule of Hebb, a weight only grows: nothing in the rule makes it smaller."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    A neuron of McCulloch and Pitts, at one moment:

    1. If an inhibitory input is on, the neuron stays silent: 0.
    2. Otherwise, count the excitatory inputs that are on.
    3. If that count reaches the limit, the neuron fires: 1. If not, 0.

    And the rule of Hebb, at one moment: the weight grows by the rate times the activity before the synapse times the activity after it.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 2 and 3 for two excitatory inputs, a and b, and the limit 2: all four pairs. Run the cell.
    """)
    return


@app.cell
def example_gate():
    for a in [0, 1]:
        for b in [0, 1]:
            print(a, b, a + b >= 2)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Only the pair 1 and 1 reaches the limit, so the neuron is an and. With `a + b >= 1`, three pairs would reach it: an or. In Exercise 1, you write the test for any list of inputs and any limit, after the stop of step 1; in Exercise 2, you let a weight learn.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fires():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A neuron of logic

        `fires(excite, inhibit, threshold)` gets two lists of inputs, each input 0 or 1: `excite`, the excitatory inputs, and `inhibit`, the inhibitory ones; and `threshold`, how many excitatory inputs must be on. The first test, `if 1 in inhibit`, gives back 0 as soon as one inhibitory input is on. After it, the neuron should give back 1 when at least `threshold` of the inputs in `excite` are on, and 0 when not. Replace the `...` with that test.

        The check calls `fires([1, 1], [], 2)`, which should give `1`: both inputs are on, so this is an and. Then `fires([1, 0], [], 2)`, which should give `0`, and `fires([1, 0], [0], 1)`, which should give `1`, since the inhibitory input is off. Then other inputs and limits.
        """),
        L.task("Write the test for firing."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fires():
    box_fires = L.code_box("fires", lines=7)
    box_fires
    return (box_fires,)


@app.cell(hide_code=True)
def check_fires(box_fires):
    result_fires = L.check("fires", box_fires.value)
    result_fires
    return (result_fires,)


@app.cell(hide_code=True)
def hints_fires():
    L.hints(
        "fires",
        [
            "`excite` is a list of 0s and 1s, and `threshold` a whole number. `sum` adds up the numbers in a list, so it counts the inputs that are on; `>=` asks whether one number is at least as large as another, the limit itself included.",
            "Check by hand with `fires([1, 0], [], 2)`: one input is on, and the limit asks for two, so the neuron stays silent and the check expects `0`.",
            "`    if ___:`",
        ],
        why="`sum(excite) >= threshold` is true as soon as enough excitatory inputs are on, and the stop before it has already given back 0 if an inhibitory input is on. With the limit 2 and two inputs, that is an and; with the limit 1, an or.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_train():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Fire together, wire together

        `train(pairs, weight, rate)` lets the weight of one synapse learn. `pairs` is a list of moments, each a pair: `pre` is the activity of the cell before the synapse, and `post` the activity of the cell after it, 0 for silent and 1 for firing. `weight` is the weight at the start, and `rate` sets how much it can grow at one moment. The loop `for pre, post in pairs` goes through the moments, and the line `weight = weight + ...` should add the growth of one moment, by the rule of Hebb: `rate` times the activity on both sides. Replace the `...`.

        The check calls `train([(1, 1), (1, 1), (1, 1)], 0, 0.5)`, which should give `1.5`: three moments of firing together. Then `train([(1, 0), (0, 1), (0, 1), (1, 1)], 0, 0.5)`, which should give `0.5`, and `train([(0, 0), (1, 1)], 2, 0.5)`, which should give `2.5`. Then other moments and rates, with cells that fire at half their rate as well.
        """),
        L.task("Write the growth of one moment."),
    ])
    return


@app.cell(hide_code=True)
def exercise_train():
    box_train = L.code_box("train", lines=5)
    box_train
    return (box_train,)


@app.cell(hide_code=True)
def check_train(box_train):
    result_train = L.check("train", box_train.value)
    result_train
    return (result_train,)


@app.cell(hide_code=True)
def hints_train():
    L.hints(
        "train",
        [
            "`pre` and `post` are the activity before and after the synapse, and `rate` how fast the weight learns. `*` multiplies, and a product is 0 as soon as one of its numbers is 0: the growth is `rate` times both activities, on top of `weight`.",
            "Check by hand with `train([(1, 0), (0, 1), (0, 1), (1, 1)], 0, 0.5)`: only at the last moment do both cells fire, so the weight grows once, by 0.5, and the check expects `0.5`.",
            "`        weight = weight + ___`",
        ],
        why="`rate * pre * post` is 0 unless both cells are active, and grows with how strongly both fire: the rule of Hebb as a formula. Nothing in it says whether an output was right, so the rule needs no teacher.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A thousand times together

    Use what you know about the rule of Hebb.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="Two cells fire together a thousand times, and the synapse between them learns with the plain rule of Hebb, with a rate of 0.25. What happens to its weight?",
        options={
            "limit": "It grows until it reaches the limit of the cell after the synapse, and from then on it stays at that value, however often the two cells fire together",
            "back": "It grows and shrinks in turn, so it stays near 0.25",
            "right": "It grows by 0.25 each time, to 250, and would keep growing: the plain rule has no upper limit",
            "teacher": "It grows only at the moments when a teacher marks the output as right",
        },
        correct="right",
        why={
            "right": "Right: a thousand times 0.25 is 250, and nothing in the plain rule stops it. Oja's rule of 1982 keeps the weights in bounds. What would a real synapse need, to stay in range?",
            "limit": "The plain rule has no limit: each moment of firing together adds the rate times 1 times 1. Where does the weight end after a thousand such moments?",
            "back": "The rule only adds, and never takes anything off: with both cells firing, the product is positive every time. Where does the weight end?",
            "teacher": "The rule of Hebb looks only at the activity of the two cells, not at whether an output was right. What does it add each time both fire?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Neurons, synapses and brain areas](/course/open/neuro-neurons?lang=en), a neuron leaked and fired spikes over time; McCulloch and Pitts kept only on and off, and found logic in it. In [Neural networks come back: Hopfield, PDP and the prizes decades later](/course/open/hist-connectionist-revival?lang=en), you stored a pattern with `pattern[i] * pattern[j]`: a weight that is high where two neurons agree, a rule of the same kind as Hebb's. In *What AI took from the brain*, you see which other ideas AI took from the brain, and how the borrowing now goes the other way too.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_fires, result_train):
    L.wrap_up(result_fires, result_train, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
