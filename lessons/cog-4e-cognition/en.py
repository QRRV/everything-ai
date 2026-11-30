# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-4e-cognition. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-4e-cognition", "en")
    C = L.checks   # the made-up day of Inga and Otto, the made-up walkers, recall and cost, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Theory of mind: what others believe and want](/course/open/cog-theory-of-mind?lang=en) and [What computers can't do: Dreyfus and embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_pen():
    quick_pen = L.choice(
        "quick-pen",
        question="Sam puts a pen in a drawer and leaves the room. While Sam is out, Kim moves the pen to a bag. Where will Sam look for the pen first?",
        options={
            "bag": "In the bag",
            "right": "In the drawer, where Sam last saw it",
            "any": "Anywhere, since Sam has no belief about the pen",
            "truth": "In the bag, since the pen is there now and a belief follows the truth",
        },
        correct="right",
        why={
            "right": "Right: Sam did not see the move, so Sam's belief stayed behind. In this lesson, you see a belief that is kept outside the head, in a notebook.",
            "bag": "The pen is in the bag, but Sam did not see it go there. What does Sam still believe? See [Theory of mind: what others believe and want](/course/open/cog-theory-of-mind?lang=en).",
            "any": "Sam saw the pen go into the drawer, so Sam does believe something about it. Where did Sam last see it? See [Theory of mind: what others believe and want](/course/open/cog-theory-of-mind?lang=en).",
            "truth": "A belief follows what a person saw, not the truth: that is the whole point of the false-belief task. What did Sam see? See [Theory of mind: what others believe and want](/course/open/cog-theory-of-mind?lang=en).",
        },
    )
    quick_pen
    return (quick_pen,)


@app.cell(hide_code=True)
def quick_check_note():
    quick_note = L.choice(
        "quick-note",
        question="A note on your fridge says when the dentist expects you, so you do not have to remember it. Which view stresses help like this from the world around a thinker?",
        options={
            "symbolic": "Symbolic AI",
            "body": "Embodied cognition, since your own hand wrote the note and the body is part of thinking",
            "right": "Situated cognition",
            "expert": "The expert stage of skill",
        },
        correct="right",
        why={
            "right": "Right: situated cognition adds the world around the thinker, such as a note that does part of the remembering. In this lesson, Clark and Chalmers go a step further.",
            "symbolic": "Symbolic AI puts the facts inside the system, as symbols and rules; the note is outside you. Which view stresses the world around the thinker? See [What computers can't do: Dreyfus and embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=en).",
            "body": "Embodied cognition stresses the body, as when gestures help us process language; here, the help comes from the note on the fridge. Which view stresses the world around the thinker? See [What computers can't do: Dreyfus and embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=en).",
            "expert": "The expert stage is about skill that no longer follows rules, not about notes. Which view stresses the world around the thinker? See [What computers can't do: Dreyfus and embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=en).",
        },
    )
    quick_note
    return (quick_note,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Where does your thinking happen? The usual answer is: in your head. But you count on your fingers, keep a shopping list and find your way with a map, and a walking robot can use far less energy when its legs swing by themselves. In this lesson, you see 4E cognition, the view that thinking is embodied, embedded, enacted and extended; the extended mind of Clark and Chalmers, with Otto's notebook; and morphological computation, with a walker that goes down a slope without a motor. With Python, you write how Otto answers from a notebook, and compute the cost of transport, which shows how much a body can save.

    **An everyday example.** Ask a friend for the date of a birthday. The answer may come from memory, or a moment later from the calendar on a phone. Either way, you get the date: does it matter where it was kept?
    """)
    return


@app.cell(hide_code=True)
def predict_walker():
    guess_walker = L.guess(
        "walker",
        question="A walker with two legs, but with no motor, no sensors and no computer, stands at the top of a gentle slope. You give it a small push. What happens? Answer before you read on.",
        options={
            "right": "It walks down the slope, step by step",
            "falls": "It falls over at once",
            "slides": "It slides down without taking a step",
            "stands": "It stands still, since without a computer nothing decides when a leg should swing",
        },
        reveal="**It walks down the slope.** On English Wikipedia: \"McGeer showed that a human-like frame can walk itself down a slope without requiring muscles or motors.\" Such walkers \"relied only on gravity and the natural swinging of their limbs to move forward down a slope\". No computer decides when a leg swings: the shape of the legs and gravity do it.",
    )
    guess_walker
    return (guess_walker,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **4E cognition.** In the words of the MIT Open Encyclopedia of Cognitive Science, "4E cognition refers to the idea that cognition is embodied, embedded, enacted, and extended." Together, these views "challenge traditional views of the mind as something that happens only inside the brain" (English Wikipedia). One by one, with the same Wikipedia article:

        - **Embodied**: the mind is "vitally interconnected with a larger physical/biological body". You met embodied cognition in [What computers can't do: Dreyfus and embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=en).
        - **Embedded**: thinking works within "the limitations placed on the body by the external environment and laws of nature", close to the situated cognition of that lesson.
        - **Enacted**: Wikipedia calls it enactive, "the argument that without dynamic processes, actions that require reactions, the mind would be ineffectual".
        - **Extended**: "the mind is supplemented and even enhanced by the exterior world".

        According to the encyclopedia, the label comes from academic meetings held in 2006 and 2007.

        **The extended mind.** In 1998, the philosophers Andy Clark and David Chalmers asked in the journal *Analysis*: "Where does the mind stop and the rest of the world begin?" Their thought experiment has two people. Inga recalls a fact from memory; Otto looks the same fact up in a notebook. Their claim: "the notebook plays for Otto the same role that memory plays for Inga", and "The information in the notebook functions just like the information constituting an ordinary non-occurrent belief", a belief you have but are not thinking of right now. Their test, in short: when a part of the world does a job that, "were it done in the head, we would have no hesitation in recognizing as part of the cognitive process", it counts as part of that process. Their summary: "Cognitive processes ain't (all) in the head!" In Exercise 1, you write how Otto answers.

        **Part or help?** The encyclopedia keeps two claims apart: thinking is embedded when it depends on the world as a cause, and extended when the world is part of what it is made of. That Otto's notebook helps is easy to accept; the debate is whether it is part of Otto's memory. In Exercise 3, you place Clark and Chalmers in this debate.

        **Morphological computation.** Walkers that use the swing of their own legs go back to Tad McGeer in the late 1980s. On English Wikipedia: "McGeer showed that a human-like frame can walk itself down a slope without requiring muscles or motors." On such a walker, in the words of the researchers Matej Hoffmann and Rolf Pfeifer, "there are no motors, no sensors, and there is no microprocessor on the robot". They speak of "'morphological computation' when morphology and materials take over some of the functions normally attributed to the brain": the shape of the legs and gravity do what a controller would otherwise compute. Wikipedia puts it like this: "Morphological computation is the ability of the mechanical system to accomplish control functions."

        **The cost of transport.** How much does the body save? The specific cost of transport is "the amount of energy required to carry a unit weight a unit distance" (Tucker, 1975, on English Wikipedia): the energy divided by the weight and by the distance, a number without a unit. "Passive dynamic walkers such as the Cornell Efficient Biped have the same specific cost of transport as humans, 0.20." "By comparison, Honda's biped ASIMO, which does not utilize the passive dynamics of its own limbs, has a specific cost of transport of 3.23." For the same weight and distance, ASIMO uses about 16 times as much energy. In Exercise 2, you compute the cost of transport.

        **And AI?** Traditional robots, in Wikipedia's words, "expend energy by using motors to control every motion"; a body that does part of the work needs less control, and Hoffmann and Pfeifer write that such properties "can be exploited to achieve stability and energy efficiency". The extended mind raises a question closer to home: when you look something up on your phone, or use a chat assistant that keeps notes on your earlier questions, is that part of your mind? For Clark and Chalmers, the test is the role the information plays, not where it is kept.

        The picture shows the notebook, the walker and the costs:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Left: Inga's memory and Otto's notebook give the same answer. Middle: a walker without a motor on a slope, one leg on the ground and one swinging forward. Right: the published costs of transport of people, the Cornell Efficient Biped and ASIMO.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **4E cognition** | FOR-EE cog-NISH-un | the view that thinking is embodied, embedded, enacted and extended: it depends on the body, on the surroundings and on acting in the world, and can even include things outside the head | — |
        | **extended mind** | ik-STEN-did MYND | the claim of Clark and Chalmers (1998) that things outside the head, such as a notebook, can be part of the mind when they play the same role as memory or other thinking inside the head | `recall(topic, head, notebook)` |
        | **morphological computation** | mor-fuh-LOJ-ih-kul kom-pyoo-TAY-shun | computation done by the shape and material of a body instead of by a brain or a controller, such as a walker without a motor that goes down a slope on gravity and the swing of its legs | `cost(energy, mass, distance)` |
        """),
        L.watch_out("`recall` models only the lookup: a real notebook can get lost, be out of date or be hard to read, and whether it counts as memory is a question for the debate above, not for code."),
        L.watch_out("The walkers in the picture of `cost` are made up: their energies are chosen to give the published values, which come from measurements of real walkers."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    How Otto, or Inga, answers a question about a topic:

    1. Look in the head first: when the topic is there, that is the answer.
    2. Otherwise, read the notebook from top to bottom, one line at a time.
    3. Stop at the first line about the topic: its fact is the answer.
    4. When no line is about the topic, the answer is `"?"`: the person does not know.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 2 and 3 for a short notebook. Each line is a list of two strings, the topic and the fact, so `line[0]` is the topic and `line[1]` the fact. Run the cell.
    """)
    return


@app.cell
def example_notebook():
    notebook = [["dentist", "9:30"], ["bakery", "7:00"]]
    for line in notebook:
        print(line[0], line[1], line[0] == "bakery")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The first line is about the dentist, `False`; the second is about the bakery, `True`. So to a question about the bakery, the notebook answers `7:00`. In Exercise 1, you write this for any topic, after a look in the head; in Exercise 2, you compute the cost of transport.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Otto's notebook

        `recall(topic, head, notebook)` gets a topic, `topic`, a dictionary of what a person knows by heart, `head`, and a notebook, `notebook`: a list of lines, where each line `line` is a list of two strings, the topic and the fact. The first test, `topic in head`, is there already, with `return head[topic]`; the loop `for line in notebook` reads the notebook from top to bottom, `return line[1]` gives the fact on a line, and `return "?"` says the person does not know. Replace the `...` with the test for a line about `topic`.

        The check calls `recall("dentist", {}, [["dentist", "9:30"], ["train", "8:15"]])`, Otto with an empty head, which should give `"9:30"`. Then `recall("train", {"train": "8:15"}, [])`, Inga, which should give `"8:15"`, and `recall("bakery", {"train": "8:15"}, [["dentist", "9:30"]])`, which should give `"?"`, since neither the head nor the notebook has it. Then other topics and other notebooks.
        """),
        L.task("Write the test for a line about `topic`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_recall():
    box_recall = L.code_box("recall", lines=8)
    box_recall
    return (box_recall,)


@app.cell(hide_code=True)
def check_recall(box_recall):
    result_recall = L.check("recall", box_recall.value)
    result_recall
    return (result_recall,)


@app.cell(hide_code=True)
def hints_recall():
    L.hints(
        "recall",
        [
            "`line` is the line the loop is at, a list of two strings: `line[0]` is its topic, and `topic` is the topic the call asks about. `==` asks whether two values are equal: the test is whether the topic of the line equals `topic`.",
            "Check by hand with `recall(\"dentist\", {}, [[\"dentist\", \"9:30\"], [\"train\", \"8:15\"]])`: the head is empty, so the loop reads the notebook; the first line is about the dentist, so the function gives its fact. The check expects `\"9:30\"`.",
            "`        if ___:`",
        ],
        why="`line[0] == topic` is true only for a line about `topic`: the loop stops at the first such line and gives its fact, just as Inga's memory gives the fact from the head.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cost():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The cost of walking

        `cost(energy, mass, distance)` gets the energy a walker uses, `energy`, in joules, its mass, `mass`, in kilograms, and the distance it walks, `distance`, in meters. `weight = mass * 9.81` is the pull of gravity on the walker, in newtons, and `round(..., 2)` rounds the result to two decimals. Replace the `...` with the cost of transport: the energy for each newton of weight and each meter.

        The check calls `cost(1962, 10, 100)`, which should give `0.2`, like the Cornell Efficient Biped. Then `cost(31689, 10, 100)`, which should give `3.23`, like ASIMO, and `cost(98100, 100, 100)`, which should give `1.0`. Then other walkers. All these walkers are made up.
        """),
        L.task("Write the cost of transport: the energy for each newton of weight and each meter."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cost():
    box_cost = L.code_box("cost", lines=4)
    box_cost
    return (box_cost,)


@app.cell(hide_code=True)
def check_cost(box_cost):
    result_cost = L.check("cost", box_cost.value)
    result_cost
    return (result_cost,)


@app.cell(hide_code=True)
def hints_cost():
    L.hints(
        "cost",
        [
            "`energy` is the energy for the whole walk, `weight` the pull of gravity in newtons, and `distance` the length of the walk in meters. For each newton and each meter, divide `energy` by the product of `weight` and `distance`; parentheses make Python multiply first, and `round` then rounds to two decimals.",
            "Check by hand with `cost(1962, 10, 100)`: `weight` is 10 × 9.81 = 98.1 newtons, and 98.1 × 100 = 9810, so the energy for each newton and each meter is 1962 / 9810. The check expects `0.2`.",
            "`    return round(___, 2)`",
        ],
        why="`energy / (weight * distance)` gives the energy for each newton of weight and each meter: with this measure, a walker that lets its legs swing by themselves scores 0.2, and one that drives every motion with motors scores far more.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. Part or help?

    Use what you know about the four Es.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="Clark and Chalmers say that Otto's notebook is not only a help for Otto's memory, but part of it. Which of the four Es is that claim?",
        options={
            "embodied": "Embodied: Otto's hand holds the notebook",
            "right": "Extended: the notebook is part of Otto's remembering",
            "embedded": "Embedded: Otto's remembering depends on the notebook, as a help from outside",
            "enacted": "Enacted: Otto opens the notebook",
        },
        correct="right",
        why={
            "right": "Right: in their words, the notebook plays for Otto the same role that memory plays for Inga. What would someone say who holds that the notebook only helps?",
            "embodied": "Embodied is about the body: thinking that depends on hands, legs or gestures. The claim here is about the notebook: is it a help, or a part?",
            "embedded": "Embedded says that thinking depends on the world as a cause, such as a notebook that helps. Clark and Chalmers claim more: that the notebook is part of the process. Which E is that?",
            "enacted": "Enacted is about thinking that consists partly in acting. The claim here is that the notebook is part of Otto's memory: which E is that?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Theory of mind: what others believe and want](/course/open/cog-theory-of-mind?lang=en), you kept track of what each person believes; here, a belief can be kept in a notebook, and Otto's notebook answers just as Inga's memory does. In [What computers can't do: Dreyfus and embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=en), you met embodied and situated cognition; 4E cognition adds enacted and extended, and the passive walker shows a body doing part of the computing. In *Architectures of the mind: unified theories and a society of agents*, you look at how the parts of a mind might be put together.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_cost, result_recall):
    L.wrap_up(result_recall, result_cost, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
