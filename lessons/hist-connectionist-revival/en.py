# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-connectionist-revival. Route: course/route/lessen/mens.yaml. Checks, the patterns and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-connectionist-revival", "en")
    C = L.checks   # the plus and the cross, the course's own Hopfield network and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Three short questions about [Expert systems and the boom of the 1980s](/course/open/hist-expert-systems?lang=en), [Backpropagation by hand on a tiny graph](/course/open/nn-backward-by-hand?lang=en) and [From lists to arrays: shape and dtype](/course/open/np-arrays?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bottleneck():
    quick_bottleneck = L.choice(
        "quick-bottleneck",
        question="Expert systems such as XCON gave good advice, and yet by the end of the 1980s the boom was over. What held them back most?",
        options={
            "slow": "The computers of the time could not go through more than a few rules",
            "right": "Getting the rules out of the heads of experts, and keeping thousands of them up to date",
            "learned": "They learned from examples, and each field had too few of them",
            "unused": "No business ever put an expert system to work, so the money stopped before a single one had been tried outside a university",
        },
        correct="right",
        why={
            "right": "That is the knowledge acquisition bottleneck: every rule came from a person, by hand. In this lesson, AI takes the other road: networks that get their knowledge from examples, in their weights.",
            "slow": "XCON went through thousands of rules for every order, and had handled 80,000 orders by 1986. Where did each of those rules come from? See [Expert systems and the boom of the 1980s](/course/open/hist-expert-systems?lang=en).",
            "learned": "Expert systems learned nothing from examples: people wrote every rule. What did that cost when a field needed thousands of rules? See [Expert systems and the boom of the 1980s](/course/open/hist-expert-systems?lang=en).",
            "unused": "XCON was in use at DEC from 1980 and saved the company millions of dollars a year. What made such systems hard to build and to keep up to date? See [Expert systems and the boom of the 1980s](/course/open/hist-expert-systems?lang=en).",
        },
    )
    quick_bottleneck
    return (quick_bottleneck,)


@app.cell(hide_code=True)
def quick_check_backward():
    quick_backward = L.choice(
        "quick-backward",
        question="In a backward pass, the slope after a node is 3, and the local gradient between a value and that node is 2. What is the slope of the value?",
        options={
            "add": "5: the slope after it plus the local gradient",
            "right": "6: the slope after it times the local gradient",
            "local": "2: only the local gradient counts, since the slope after the node belongs to a value further along the graph",
            "one": "1: the backward pass gives every value slope 1",
        },
        correct="right",
        why={
            "right": "The slope of an input is the slope after it times the local gradient between them: 3 × 2 = 6. In this lesson, you see how backpropagation became widely known in 1986, and why it took decades to win.",
            "add": "Along one arrow, the backward pass multiplies; adding is for a value that goes into more than one node. What is 3 times 2? See [Backpropagation by hand on a tiny graph](/course/open/nn-backward-by-hand?lang=en).",
            "local": "The slope after the node carries everything between that node and the loss. What do you do with it and the local gradient? See [Backpropagation by hand on a tiny graph](/course/open/nn-backward-by-hand?lang=en).",
            "one": "Only the loss starts with slope 1. How do you get the slope of a value one step further back? See [Backpropagation by hand on a tiny graph](/course/open/nn-backward-by-hand?lang=en).",
        },
    )
    quick_backward
    return (quick_backward,)


@app.cell(hide_code=True)
def quick_check_shape():
    quick_shape = L.choice(
        "quick-shape",
        question="What does this program show?\n\n```python\nimport numpy as np\n\nw = np.array([[0, 1], [1, 0], [-1, 1]])\nprint(w.shape, w.dtype)\n```",
        options={
            "swap": "`(2, 3) int64`: first the columns, then the rows",
            "float": "`(3, 2) float64`: an array always holds floats",
            "right": "`(3, 2) int64`: three rows of two whole numbers",
            "six": "`6 int64`: the shape is how many numbers the array holds, counted over all of its rows together",
        },
        correct="right",
        why={
            "right": "`.shape` gives first the rows, then the columns: three inner lists of two numbers. All of them are whole numbers, so the dtype is `int64`. In this lesson, a matrix holds the weights between every pair of neurons.",
            "swap": "`.shape` counts the inner lists first. How many inner lists are there, and how many numbers in each? See [From lists to arrays: shape and dtype](/course/open/np-arrays?lang=en).",
            "float": "An array takes the type its numbers share, and one float would make the whole array `float64`. Is there a float among these numbers? See [From lists to arrays: shape and dtype](/course/open/np-arrays?lang=en).",
            "six": "`.shape` says how many numbers there are in each direction, not in total. How many rows and columns are there? See [From lists to arrays: shape and dtype](/course/open/np-arrays?lang=en).",
        },
    )
    quick_shape
    return (quick_shape,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Every neural network in this course, from your first neuron to a language model, rests on ideas that were out of fashion for more than ten years. While expert systems drew the money, a small group kept working on networks that learn. In the 1980s they brought those networks back, and in 2024 two Nobel Prizes went to work that grew out of them. In this lesson, you build the network behind one of those prizes, and see how it remembers.

    **An everyday example.** You hear the first notes of a song you know, and the rest of the melody comes by itself. Your memory does not look up the song by its title: it works from a part to the whole. Could a network of simple neurons do the same?
    """)
    return


@app.cell(hide_code=True)
def predict_plus():
    guess_plus = L.guess(
        "plus",
        question="A network of 25 neurons, one per cell of a 5 by 5 grid, has stored two pictures: a plus and a cross. You start it from a plus with its four corners switched on as well, so it has a bit of both. Where does it settle?",
        options={
            "cross": "In the cross, since the corners belong to the cross",
            "mix": "In a mix of the two, which keeps both the plus and the corners",
            "right": "In the plus",
            "never": "Nowhere: with two pictures stored, the neurons keep switching back and forth, and the network never comes to rest",
        },
        reveal="**In the plus.** The start differs from the plus in 4 of the 25 cells, and from the cross in 12. Each neuron follows the weighted sum of the others, and most of the others fit the plus, so the corners switch off. In Exercise 2, you write that settling yourself, and the picture shows where your network ends.",
    )
    guess_plus
    return (guess_plus,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Out of fashion.** By the end of the 1960s, neural networks had fallen out of favor: a network with one layer, like the perceptron, could not learn some simple tasks, and a good way to train networks with more layers was not widely known. As you saw in [Expert systems and the boom of the 1980s](/course/open/hist-expert-systems?lang=en), the money went to rules written by hand. A small group kept going anyway. Their view became known as **connectionism**: thinking comes from many simple units with weighted connections between them, and learning means adjusting the weights, not writing rules.

        **Hopfield's network (1982).** In 1982, the physicist John Hopfield published a network in which every neuron is connected to every other one. Each neuron is on (1) or off (−1), and a 5 by 5 picture becomes a list of 25 such values. To store a pattern, each connection gets a weight: 1 when the two neurons agree in the pattern, and −1 when they differ. To recall it, you start from a damaged pattern, and the neurons take turns: each neuron looks at the weighted sum of the others, and switches on when that sum is 0 or more, and off when it is below 0. Round after round, the network settles into the stored pattern, the way a ball rolls to the bottom of a valley. Hopfield showed that no switch can raise a number taken from physics, the energy of the network, so the network always comes to rest. Such a network is called a **Hopfield network**. Its memory works from a part to the whole, but it is small: a network of n neurons holds only about 0.14 n random patterns, and with more, the memories blur into each other.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **PDP and backpropagation (1986).** In 1986, David Rumelhart, James McClelland and a group of researchers who called themselves the PDP Research Group published their work under the name **parallel distributed processing**, PDP for short: the mind as many simple units that work at the same time, with knowledge spread over the connections between them. In the same year, Rumelhart, Geoffrey Hinton and Ronald Williams showed in the journal Nature how backpropagation trains networks with hidden layers: the method you worked through in [Backpropagation by hand on a tiny graph](/course/open/nn-backward-by-hand?lang=en). Their hidden neurons came to stand for important features of a task by themselves, without anyone choosing those features. Others had described the method earlier, such as Paul Werbos in 1974, but the work of 1986 made it widely known and showed what it could do.

        **The prizes, decades later.** The ideas won only once there was enough data and computing power, which took until well into the 2000s. For 2018, Yoshua Bengio, Geoffrey Hinton and Yann LeCun received the Turing Award, the highest prize in computing, for the breakthroughs that made deep neural networks a key part of computing. In 2024, the Nobel Prize in Physics went to John Hopfield and Geoffrey Hinton, "for foundational discoveries and inventions that enable machine learning with artificial neural networks": Hopfield's network, and the work Hinton built on it. In the same year, half of the Nobel Prize in Chemistry went to Demis Hassabis and John Jumper of Google DeepMind, for predicting the shape of proteins with a neural network called AlphaFold; the other half went to David Baker, for designing new proteins with computers. Hopfield's paper was 42 years old by then.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **connectionism** | kuh-NEK-shuh-niz-um | the view that thinking comes from networks of simple units with weighted connections that learn, rather than from rules | |
        | **Hopfield network** | HOP-feeld | a network in which every neuron is connected to every other one; it stores patterns in its weights, and settles from a damaged pattern into a stored one | `weights`, `settle` |
        | **parallel distributed processing** (PDP) | | the view, and the name of the work from 1986, that the mind works with many simple units at the same time, with knowledge spread over their connections | |
        | `w[i, j] = x` | | puts `x` in row `i`, column `j` of the array `w` | `w[0, 1] = 5` |
        """),
        L.watch_out("A Hopfield network does not learn by gradient descent. Its weights are set in one go from the patterns, and recalling a pattern changes which neurons are on, not the weights."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    A small Hopfield network in NumPy:

    1. Write each pattern as a list of 1 (on) and −1 (off), one value per neuron: a 5 by 5 picture becomes a list of 25.
    2. Store a pattern in a matrix of weights: the weight between two different neurons is 1 when they agree in the pattern, and −1 when they differ. A neuron and itself get 0.
    3. To store several patterns, add up their matrices.
    4. To recall, go through the neurons one at a time: a neuron becomes 1 when the weighted sum of the others is 0 or more, and −1 when it is below 0.
    5. Repeat whole rounds, until a round changes nothing: the network has settled.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A network of three neurons has stored the pattern `[1, -1, 1]`. Neurons 0 and 2 agree, so the weight between them is 1; neuron 1 differs from both, so its weights are −1. The cell types those weights by hand, starts from `[1, 1, 1]`, where neuron 1 is wrong, and gives neuron 1 one turn. Run the cell.
    """)
    return


@app.cell
def example_three():
    import numpy as np

    _w = np.array([[0, -1, 1], [-1, 0, -1], [1, -1, 0]])
    _state = [1, 1, 1]
    _total = np.dot(_w[1], _state)
    print(_total)
    if _total < 0:
        _state[1] = -1
    print(_state)
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The weighted sum of neuron 1 is −1 × 1 + 0 × 1 + −1 × 1 = −2, below 0, so neuron 1 switches off, and the state is `[1, -1, 1]` again: the stored pattern. Its own weight is 0, so only the other neurons count. In Exercise 1, you let Python work out the weights of any pattern; in Exercise 2, every neuron takes its turn, round after round.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_weights():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Storing a pattern

        `weights(pattern)` gets a pattern as a list of 1 and −1, one value per neuron, and gives back the weights that store it. The box starts with `import numpy as np`. With `n = len(pattern)` neurons, `w = np.zeros((n, n))` is a matrix of zeros, with one row and one column per neuron. The loops `for i in range(n):` and `for j in range(n):` go through every pair of neurons, and `if i != j:` skips each neuron and itself, so that weight stays 0. Replace the `...` with the weight between neuron `i` and neuron `j`: 1 when their values in `pattern` agree, and −1 when they differ.

        The check calls `weights([1, -1, 1])`, which should give the weights of the worked example: `[[0, -1, 1], [-1, 0, -1], [1, -1, 0]]`. Then other patterns, from one neuron to eight.
        """),
        L.task("Write the weight between neuron `i` and neuron `j`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_weights():
    box_weights = L.code_box("weights", lines=11)
    box_weights
    return (box_weights,)


@app.cell(hide_code=True)
def check_weights(box_weights):
    result_weights = L.check("weights", box_weights.value)
    result_weights
    return (result_weights,)


@app.cell(hide_code=True)
def hints_weights():
    L.hints(
        "weights",
        [
            "`w[i, j]` is the weight between neuron `i` and neuron `j`, and `pattern[i]` and `pattern[j]` are their values, 1 or −1. The weight should be 1 when the two values agree, and −1 when they differ.",
            "Try the four pairs: 1 and 1, −1 and −1, 1 and −1, −1 and 1. Which arithmetic gives 1 for the first two pairs, and −1 for the other two?",
            "`                w[i, j] = ___`",
        ],
        why="`w[i, j] = pattern[i] * pattern[j]` gives 1 × 1 = 1 and −1 × −1 = 1 for two neurons that agree, and 1 × −1 = −1 for two that differ. Hopfield's network of 1982 stores a pattern with the same rule.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_settle():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Settling

        `settle(patterns, state)` lets the network settle from `state`, with every pattern of `patterns` stored. Like the box of Exercise 1, it starts with `import numpy as np`. First it stores the patterns: with `n = len(state)`, `w` starts as `np.zeros((n, n))`, and `w = w + weights(pattern)` adds the weights of each `pattern`, with the course's own `weights`, a version of your function from Exercise 1. Then the rounds: `changed` says whether a round switched a neuron, and the `while` loop goes on as long as one did. In a round, `for i in range(n):` gives each neuron `i` a turn: `new` starts at −1, and becomes 1 when the weighted sum of neuron `i` is 0 or more. When `new` differs from `state[i]`, the neuron switches. Replace the `...` with that weighted sum: the weights of neuron `i`, times the values of all neurons, added up.

        The check calls `settle([[1, 1, 1, -1, -1, -1]], [1, -1, 1, -1, -1, -1])`: one stored pattern of six neurons, and a start in which neuron 1 is off. It should give `[1, 1, 1, -1, -1, -1]`. Then other starts, and two stored patterns of eight neurons.
        """),
        L.task("Write the weighted sum of neuron `i`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_settle():
    box_settle = L.code_box("settle", lines=19)
    box_settle
    return (box_settle,)


@app.cell(hide_code=True)
def check_settle(box_settle):
    result_settle = L.check("settle", box_settle.value)
    result_settle
    return (result_settle,)


@app.cell(hide_code=True)
def hints_settle():
    L.hints(
        "settle",
        [
            "`w[i]` is row `i` of the weights: the weight of neuron `i` to every neuron. `state` holds the value of every neuron. The weighted sum multiplies each weight by the value of its neuron, and adds it all up.",
            "Multiplying pair by pair and adding it all up is a dot product, and `np.dot` works it out for two vectors of the same length.",
            "`            if ___ >= 0:`",
        ],
        why="`if np.dot(w[i], state) >= 0:` multiplies the weights of neuron `i` by the values of all neurons. The weight of a neuron to itself is 0, so only the others count. A start with one wrong neuron needs one round to fix it, and one more round that changes nothing.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_prize():
    mo.md(r"""
    ### Exercise 3. A prize for physics

    Hopfield and Hinton, 2024.
    """)
    return


@app.cell(hide_code=True)
def choice_prize_cell():
    choice_prize = L.choice(
        "prize",
        question="In 2024, the Nobel Prize in Physics went to John Hopfield and Geoffrey Hinton. What was it for?",
        options={
            "right": "Discoveries that made machine learning with neural networks possible",
            "proteins": "Predicting the shape of proteins with a neural network",
            "chatbot": "Building the first chatbot that could hold a conversation",
            "brain": "Proving that the human brain stores its memories in exactly the same way as a Hopfield network, in stable states of its neurons",
        },
        correct="right",
        why={
            "right": "The committee named \"foundational discoveries and inventions that enable machine learning with artificial neural networks\": Hopfield's network, which stores patterns and fills them in, and the work Hinton built on it. Physics came in through Hopfield's energy, a number taken from the physics of magnets.",
            "proteins": "That was the Nobel Prize in Chemistry of the same year, for Hassabis and Jumper. What did Hopfield and Hinton build, back in the 1980s?",
            "chatbot": "Neither Hopfield nor Hinton built a chatbot; the prize went to work from the 1980s. What do the network of this lesson and the work built on it make possible?",
            "brain": "A Hopfield network is a model with simple neurons, and no one has shown that the brain works exactly like it. What did the network make possible for computers?",
        },
    )
    choice_prize
    return (choice_prize,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Expert systems and the boom of the 1980s](/course/open/hist-expert-systems?lang=en), knowledge came out of the heads of experts and went into rules; in this lesson, a network keeps its knowledge in the weights between its neurons, and fills in a whole pattern from a part. You kept those weights in a matrix, as in [From lists to arrays: shape and dtype](/course/open/np-arrays?lang=en), and the method you did by hand in [Backpropagation by hand on a tiny graph](/course/open/nn-backward-by-hand?lang=en) is the one that came back in 1986 and grew into deep learning. In the next lesson, *The statistical turn: from rules to counting*, AI turns from rules written by hand to probabilities counted from data.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_prize, result_settle, result_weights):
    L.wrap_up(result_weights, result_settle, choice_prize)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
