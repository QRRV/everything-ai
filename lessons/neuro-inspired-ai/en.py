# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson neuro-inspired-ai. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("neuro-inspired-ai", "en")
    C = L.checks   # remember and learn, the made-up agent and its visits, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [The first artificial neuron and Hebbian learning](/course/open/neuro-first-neurons?lang=en) and [From eye to object: how vision works](/course/open/cog-vision?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_unit():
    quick_unit = L.choice(
        "quick-unit",
        question="A neuron of McCulloch and Pitts has two excitatory inputs, a and b, no inhibitory input, and the limit 1. When does it fire?",
        options={
            "both": "Only when a and b are both on",
            "right": "When at least one of a and b is on",
            "never": "Never, since a neuron of McCulloch and Pitts needs an inhibitory input before it can fire at all",
            "learn": "Once it has learned the right weights from examples",
        },
        correct="right",
        why={
            "right": "Right: with the limit 1, one input is enough, so the neuron is an or. In this lesson, that neuron is the first of the ideas AI took from the brain.",
            "both": "Both inputs are needed with the limit 2. How many inputs does the limit 1 ask for? See [The first artificial neuron and Hebbian learning](/course/open/neuro-first-neurons?lang=en).",
            "never": "An inhibitory input can only stop the neuron; the excitatory inputs make it fire. How many of them must be on here? See [The first artificial neuron and Hebbian learning](/course/open/neuro-first-neurons?lang=en).",
            "learn": "The neuron of 1943 does not learn: its limit is fixed. What does the limit 1 ask for? See [The first artificial neuron and Hebbian learning](/course/open/neuro-first-neurons?lang=en).",
        },
    )
    quick_unit
    return (quick_unit,)


@app.cell(hide_code=True)
def quick_check_edge():
    quick_edge = L.choice(
        "quick-edge",
        question="Hubel and Wiesel recorded single cells in the visual cortex of cats while a slit of light shone at different angles. What did a simple cell respond to most?",
        options={
            "right": "An edge at one angle, at one place",
            "any": "Any light, wherever it fell",
            "object": "A whole object, such as a ball, in any position, at any size and at any angle, since that is what vision is for",
            "color": "The color of the light, not its shape",
        },
        correct="right",
        why={
            "right": "Right: a simple cell responds to an edge at one angle, in one small patch. In this lesson, you see how such cells became the filters of convolutional networks.",
            "any": "A simple cell is choosy: light at the wrong angle, or outside its small patch, does little. What does it respond to? See [From eye to object: how vision works](/course/open/cog-vision?lang=en).",
            "object": "Whole objects come much later along the ventral stream; a simple cell in V1 sees only a small patch. What in that patch? See [From eye to object: how vision works](/course/open/cog-vision?lang=en).",
            "color": "The slit of light kept its color, and only its angle changed, and the cells cared about that angle. What did they respond to? See [From eye to object: how vision works](/course/open/cog-vision?lang=en).",
        },
    )
    quick_edge
    return (quick_edge,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Many ideas in AI did not come from mathematics alone, but from the brain: the neuron as a unit, the filters of convolutional networks, a memory that replays old experiences, and attention. Knowing where an idea came from helps you see what it was meant to do, and where the copy differs from the brain. And the borrowing now goes the other way too: networks have become models of the brain. In this lesson, you build one borrowed idea in Python: a memory that keeps the newest experiences, and learning that draws old experiences from it at random, as the hippocampus replays the day during sleep.

    **An everyday example.** A pianist learns a new piece each week. If the pianist plays only the new piece, the old ones slowly fade. If a few old pieces come back between the new ones, in no fixed order, they stay. What decides which old piece comes back?
    """)
    return


@app.cell(hide_code=True)
def predict_order():
    guess_order = L.guess(
        "order",
        question="A made-up agent visits place A 40 times, which gives 10 each time, and then place B 40 times, which gives 30. After each visit, it moves its estimate a tenth of the way toward what the visit gave. Where does its estimate end? Answer before you read on.",
        options={
            "average": "At 20, the average of all 80 visits",
            "first": "Close to 10, since place A came first",
            "right": "Close to 30: the visits to place B push out what it learned at place A",
            "grow": "Far above 30, since every visit adds to the estimate and there are 80 visits, so it keeps going up the whole time",
        },
        reveal="**Close to 30: 29.7.** Each visit moves the estimate a tenth of the way, so after 40 visits to place B almost nothing is left of place A. A learner that learns only from its newest experiences forgets the older ones when they come in streaks. Replay mixes old experiences back in: in Exercise 2, you see the estimate end close to 20.",
    )
    guess_order
    return (guess_order,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two benefits.** In 2017, Demis Hassabis, Dharshan Kumaran, Christopher Summerfield and Matthew Botvinick, of DeepMind, wrote a review in the journal Neuron: *Neuroscience-Inspired Artificial Intelligence*. "The benefits to developing AI of closely examining biological intelligence are two-fold." "First, neuroscience provides a rich source of inspiration for new types of algorithms and architectures". "Second, neuroscience can provide validation of AI techniques that already exist." The review is about **neuroscience-inspired AI**: AI built on ideas taken from how the brain works, such as the neuron, the cells of the visual cortex, replay during sleep and attention. The picture below shows four of those ideas.

        **From the neuron.** In 1943, McCulloch and Pitts turned a neuron into a unit of logic, and in 1958, Frank Rosenblatt presented the perceptron: a neuron that finds its weights by itself, from examples. Every unit in a neural network still carries that idea, although it is far simpler than a real cell.

        **From the visual cortex.** Hubel and Wiesel found cells in the visual cortex that respond to an edge at one angle, at one place. English Wikipedia: "The neocognitron was inspired by the model proposed by Hubel & Wiesel in 1959." Kunihiko Fukushima published that network in 1980, with layers of small filters, and it "served as the inspiration for convolutional neural networks". The review says of those networks: "These operations were directly inspired by single-cell recordings from the mammalian visual cortex".

        **From sleep.** In 1994, Matthew Wilson and Bruce McNaughton recorded cells in the hippocampus of rats, cells that fire at one spot. "Cells that fired together when the animal occupied particular locations in the environment" "exhibited an increased tendency to fire together during subsequent sleep." The brain seems to replay the day. A theory of two memory systems explains why: the hippocampus learns new things fast, and the neocortex learns slowly, from what the hippocampus replays. The review speaks of "parallel or complementary learning systems in the hippocampus and neocortex", where "this information is gradually consolidated to the neocortex in sleep or resting periods".

        **Experience replay.** In a computer, the idea is older than that recording: according to a later study, "Experience replay was first introduced by Lin (1992)." It became famous in 2015 with DQN, a network that learned to play 49 Atari games from the pixels, described in *Human-level control through deep reinforcement learning* in Nature. In the paper's words, "we used a biologically inspired mechanism termed experience replay": a memory of the 1 million most recent frames, from which the update "samples uniformly at random", because "randomizing the samples breaks these correlations". That is called **experience replay**: storing past experiences in a memory, the replay buffer, and learning from experiences drawn from it at random, so that a learner does not learn only from its newest experiences, because experiences that follow each other are strongly related. In the review's words: "The replay buffer in DQN might thus be thought of as a very primitive hippocampus". Without replay, DQN showed "a severe deterioration in performance". In Exercise 1, you build such a memory; in Exercise 2, you see what replay does to learning.

        **From attention.** People do not take in a whole scene at once. The review: "Rather than processing all input in parallel, visual attention shifts strategically among locations and objects", and "attentional mechanisms have been a source of inspiration for AI architectures". Later lessons build attention into networks.

        **The other way.** A blog post of the same authors speaks of "a virtuous circle whereby AI researchers use ideas from neuroscience to build new technology", and adds: "But this exchange of knowledge cannot be a one-way street." In 2014, Daniel Yamins, James DiCarlo and others trained a network to recognize objects in photos, without any data from brains. In Exercise 3, you say what its top layer turned out to do.

        The picture shows the four borrowings, from the brain above to AI below:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        From left to right: a neuron becomes a unit with inputs and an output; a simple cell that responds to an upright edge becomes a filter of numbers, -1, 0 and 1 in each row; replay during sleep, a path of places run through again, becomes a replay buffer of experiences, with one of them picked; and attention, a circle around one dot among several, becomes a set of weights over inputs, one of them much larger.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **neuroscience-inspired AI** | NOOR-oh-sy-unss in-SPYRD AY-EYE | AI built on ideas taken from how the brain works, such as the neuron, the cells of the visual cortex, replay during sleep and attention | `C.idea_picture(L.lang)` |
        | **experience replay** | ik-SPEER-ee-unss REE-play | storing past experiences in a memory, the replay buffer, and learning from experiences drawn from it at random, so that a learner does not learn only from its newest experiences, because experiences that follow each other are strongly related | `remember(memory, experience, size)` |
        """),
        L.watch_out("Inspired is not copied. A replay buffer draws single experiences at random, while the hippocampus replays whole paths, in order and much faster than they happened."),
        L.watch_out("The agent, its two places and its visits in Exercise 2 are made up, and with one random draw per visit, the line with replay keeps wobbling."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Experience replay, at each new experience:

    1. Add the new experience at the end of the memory, after the older ones.
    2. If the memory holds more than `size` experiences, drop the oldest.
    3. Learn from an experience drawn at random from the memory, not only from the newest one.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 3 for a memory of five experiences, numbered 1 to 5: four draws at random, with a fixed seed so that you get the same draws each time. Run the cell.
    """)
    return


@app.cell
def example_replay():
    import random

    random.seed(1)
    memory = [1, 2, 3, 4, 5]
    for night in range(4):
        print(random.choice(memory))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The draws are 2, 5, 1 and 3: old and new experiences mixed, in no fixed order, and with another seed you get other ones. In Exercise 1, you write steps 1 and 2: a memory that keeps the newest experiences. In Exercise 2, you write the learning step, and the picture compares learning in order with learning with replay.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_remember():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A memory for experiences

        `remember(memory, experience, size)` gets `memory`, a list of the experiences so far with the oldest first, a new `experience`, and `size`, how many experiences fit. The first line, `memory = memory + [experience]`, adds the new experience at the end. The second should give back the newest experiences, at most `size` of them: a slice of `memory`. Replace the `...`.

        The check calls `remember([1, 2, 3], 4, 3)`, which should give `[2, 3, 4]`: the memory was full, so the oldest experience goes. Then `remember([5, 6], 7, 2)`, which should give `[6, 7]`, and `remember([8], 9, 1)`, which should give `[9]`. Then other memories, including ones with room left.
        """),
        L.task("Keep the newest experiences."),
    ])
    return


@app.cell(hide_code=True)
def exercise_remember():
    box_remember = L.code_box("remember", lines=4)
    box_remember
    return (box_remember,)


@app.cell(hide_code=True)
def check_remember(box_remember):
    result_remember = L.check("remember", box_remember.value)
    result_remember
    return (result_remember,)


@app.cell(hide_code=True)
def hints_remember():
    L.hints(
        "remember",
        [
            "`memory` is a list with the oldest experience first and the newest last, and `size` a whole number. A slice with a colon keeps a stretch of a list, and a negative place counts from the end: `[5, 6, 7, 8][-2:]` gives `[7, 8]`, the last two.",
            "Check by hand with `remember([1, 2, 3], 4, 3)`: after the first line, the memory is `[1, 2, 3, 4]`, and its last three experiences are `[2, 3, 4]`.",
            "`    return ___`",
        ],
        why="`memory[-size:]` keeps the last `size` experiences, the newest, and when the list is shorter than `size`, it keeps all of them. So the memory fills up first, and only then does each new experience push out the oldest.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_learn():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Learning with replay

        `learn(estimate, values, rate)` lets an estimate learn from a list of values, one at a time. `estimate` is the estimate at the start, and `rate` the part of the way it moves at each value. The loop `for value in values` goes through the values, and the line `estimate = estimate + ...` should move the estimate a part `rate` of the way from `estimate` toward `value`: `rate` times the difference between the two. Replace the `...`.

        The check calls `learn(0, [10, 10], 0.5)`, which should give `7.5`: halfway from 0 to 10 is 5, and halfway from 5 to 10 is 7.5. Then `learn(10, [30], 0.25)`, which should give `15.0`, and `learn(0, [10, 30], 0.5)`, which should give `17.5`. Then other estimates, values and rates, with values below the estimate as well.
        """),
        L.task("Write the learning step."),
    ])
    return


@app.cell(hide_code=True)
def exercise_learn():
    box_learn = L.code_box("learn", lines=5)
    box_learn
    return (box_learn,)


@app.cell(hide_code=True)
def check_learn(box_learn):
    result_learn = L.check("learn", box_learn.value)
    result_learn
    return (result_learn,)


@app.cell(hide_code=True)
def hints_learn():
    L.hints(
        "learn",
        [
            "`estimate` is the estimate so far, `value` one value from `values`, and `rate` the part of the way to move. The difference `value - estimate` is how far the value lies from the estimate: positive when the value is higher, negative when it is lower. `*` multiplies, and the brackets make Python subtract first.",
            "Check by hand with `learn(10, [30], 0.25)`: the value lies 20 above the estimate, a quarter of 20 is 5, so the check expects `15.0`.",
            "`        estimate = estimate + ___`",
        ],
        why="`rate * (value - estimate)` moves the estimate a part `rate` of the way toward each value: up when the value is higher, down when it is lower. The newest values count most, so in order the estimate follows the latest visits, and replay mixes the older ones back in.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. The other way

    Use what you know about vision and networks.
    """)
    return


@app.cell(hide_code=True)
def choice_which_found():
    choice_which = L.choice(
        "which",
        question="Yamins and others trained a network to recognize objects in photos, without any data from brains. Then they compared its top layer with cells far along the ventral stream of monkeys, in an area called IT. What did they find?",
        options={
            "copy": "The network had copied the wiring of the cortex during training",
            "right": "Its top layer predicted well how those cells respond to the same photos",
            "data": "The network matched the cells only after it had also been trained on recordings from those cells for many weeks",
            "nothing": "Nothing: a network and a brain are too different",
        },
        correct="right",
        why={
            "right": "Right: in their words, \"its top output layer turns out to be highly predictive of IT spiking responses\". A network built on ideas from the brain became a model of the brain. Which other borrowing would you test in this way?",
            "copy": "The network never saw the wiring of a brain, only photos and the names of the objects in them. What could its top layer still have in common with the cells?",
            "data": "The point of the study is that the network saw no data from brains at all. What did its top layer do anyway?",
            "nothing": "They found the opposite: the top layer and the cells had much in common. What could the top layer predict?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The first artificial neuron and Hebbian learning](/course/open/neuro-first-neurons?lang=en), you built the neuron of McCulloch and Pitts, the first idea in the list of borrowings. In [From eye to object: how vision works](/course/open/cog-vision?lang=en), simple cells responded to an edge at one angle, at one place: the cells that convolutional networks took as their model. In *Reading the brain: brain–computer interfaces*, you turn things round: instead of building machines like brains, you use machines to read what a brain does.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_learn, result_remember):
    L.wrap_up(result_remember, result_learn, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
