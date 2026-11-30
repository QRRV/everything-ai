# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson neuro-neurons. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("neuro-neurons", "en")
    C = L.checks   # the made-up neuron, update and count_spikes, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Cognitive science: the mind as information processing](/course/open/cog-cognitive-science?lang=en) and [A neuron](/course/open/nn-neuron?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_steps():
    quick_steps = L.choice(
        "quick-steps",
        question="A reaction takes a few hundred milliseconds, and a neuron needs a few milliseconds for each step. What did Feldman conclude from this?",
        options={
            "faster": "A brain is about a hundred times faster than a chip",
            "right": "A brain has time for only about 100 steps in a row, so it must work in parallel",
            "behavior": "Psychology should study only stimulus and response, since what happens in between is too fast to measure",
            "billion": "Neurons fire about a billion times a second",
        },
        correct="right",
        why={
            "right": "Right: about 100 steps in a row, so billions of neurons must work at the same time. In this lesson, you see what one such step of a neuron is: a spike.",
            "faster": "A chip switches about a billion times a second, and a neuron fires at most about 1,000 times: the chip is far faster. What follows for a brain that still reacts in a few hundred milliseconds? See [Cognitive science: the mind as information processing](/course/open/cog-cognitive-science?lang=en).",
            "behavior": "That is the program of behaviorism, which the cognitive revolution left behind. What did Feldman conclude about the number of steps in a row? See [Cognitive science: the mind as information processing](/course/open/cog-cognitive-science?lang=en).",
            "billion": "Neurons fire at most about 1,000 times a second; a chip switches about a billion times. What follows from a step of a few milliseconds? See [Cognitive science: the mind as information processing](/course/open/cog-cognitive-science?lang=en).",
        },
    )
    quick_steps
    return (quick_steps,)


@app.cell(hide_code=True)
def quick_check_fires():
    quick_fires = L.choice(
        "quick-fires",
        question="A neuron in a neural network has the weights 2 and −1, the bias term −0.5 and a step as its activation function: 1 when z is above 0, else 0. What does it give for the inputs 1 and 1?",
        options={
            "zero": "0, since z is below 0",
            "half": "0.5",
            "right": "1, since z is 0.5",
            "two": "2, the inputs times the weights added up, without the bias term",
        },
        correct="right",
        why={
            "right": "Right: z is 2 − 1 − 0.5 = 0.5, above 0, so the neuron fires. In this lesson, you meet the cell in the brain that such a neuron is named after.",
            "zero": "z is 2 times 1, plus −1 times 1, plus −0.5: that gives 0.5, above 0. What does the step give then? See [A neuron](/course/open/nn-neuron?lang=en).",
            "half": "0.5 is z itself, before the activation function, and the step turns z into 1 or 0. Which of the two? See [A neuron](/course/open/nn-neuron?lang=en).",
            "two": "The bias term counts too: z is 2 − 1 − 0.5, and the step turns z into 1 or 0. Which of the two? See [A neuron](/course/open/nn-neuron?lang=en).",
        },
    )
    quick_fires
    return (quick_fires,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    The neural networks of this course are named after cells in your head. A neuron in a neural network weighs its inputs and fires when their sum passes a limit, an idea taken from real neurons. But a real neuron works in time: it adds up small signals millisecond by millisecond, loses some of them again, and fires short spikes, all of the same height. In this lesson, you see the parts of a neuron, what a spike is, how synapses pass signals on, and how some 86 billion neurons form areas in the brain. With Python, you write a neuron that adds up, leaks and fires, and count how often it fires at a weak and at a strong input.

    **An everyday example.** Pour water into a bucket with a small hole in the bottom. Pour slowly, and the water stops rising at a level where as much leaks out as comes in: the bucket never fills. Pour faster, and it fills to the brim. A neuron is such a bucket, one that empties at once each time it is full. How often does that happen, at a slow and at a fast pour?
    """)
    return


@app.cell(hide_code=True)
def predict_leak():
    guess_leak = L.guess(
        "leak",
        question="A neuron gets the same weak input every millisecond, far too weak to reach the limit in one millisecond. Will the neuron fire sooner or later? Answer before you read on.",
        options={
            "sum": "Yes: the inputs add up, so it fires sooner or later",
            "once": "Yes, at once, since every input makes a small spike",
            "right": "Not if the input is too weak",
            "fixed": "Yes, after a fixed number of milliseconds, which is the same for every input, weak or strong",
        },
        reveal="**Not if the input is too weak.** A neuron leaks. In the model Louis Lapicque made in 1907, the membrane is \"an electric circuit consisting of a parallel capacitor and resistor\", and through the resistor, charge seeps away. The higher the voltage, the faster it seeps away, so a weak input stops rising at a level where as much seeps away as comes in. Below \"the minimal sustained current necessary to trigger an action potential\", as a handout on the model puts it, the neuron never fires.",
    )
    guess_leak
    return (guess_leak,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Separate cells.** A brain is made of cells, like the rest of the body. In the words of a history of the synapse (2022), Santiago Ramón y Cajal proposed "that the nervous system was discontinuous": made of a great many separate nerve cells, neurons. In 1906, Cajal shared the Nobel Prize in Physiology or Medicine with Camillo Golgi. A **biological neuron** is a nerve cell in a brain or a body: it collects signals on its dendrites, adds them up in its cell body, and sends a spike along its axon to other cells when its voltage reaches a limit. An open neurobiology text of the University of Oregon puts the parts like this: dendrites "are the main target for incoming signals received from other cells"; "The cell body is responsible for deciding whether to pass a signal onto the next cell."; and "The axon is the main output extension of the neuron."

        **A spike.** At rest, the membrane of a neuron carries a voltage of about −70 millivolts (mV): the inside of the cell is more negative than the outside. Signals from other cells push this voltage up or down. When it reaches the threshold, most often between −50 and −55 mV according to English Wikipedia, the neuron fires. An **action potential** is the short electrical pulse a neuron fires when its voltage reaches a limit: the voltage shoots up to about +30 millivolts and falls back, always to the same height, whatever the input; also called a spike. It starts at the axon hillock, where the axon leaves the cell body, and runs down the axon. After a spike, the neuron needs a rest: on Kenhub, the refractory periods "together they last about 1-2 milliseconds in neurons", so a neuron fires at most about 1,000 times a second.

        **All or nothing.** A stronger input does not make a spike higher. The all-or-none law, first established by Henry Pickering Bowditch in 1871 for the muscle of the heart, says it plainly: "If the intensity or duration of the stimulus is increased, the height of the impulse will remain the same." What changes is how often a neuron fires. The physiologist Edgar Adrian found that a nerve fiber carries information "by variations in the frequency" of its impulses: a weak input gives a few spikes, a strong input many. In Exercise 2, you count them.

        **Leak and limit.** In 1907, Louis Lapicque modeled a neuron as "an electric circuit consisting of a parallel capacitor and resistor". The capacitor adds up the input, charge seeps away through the resistor, and at the threshold, in the words of L. F. Abbott (1999), "an action potential would be generated and the capacitor would discharge, resetting the membrane potential". The model led to the integrate-and-fire model, "a neuron model that is still widely used today". In this lesson, you build it in steps of one millisecond: the neuron keeps a share of its voltage, the input comes on top, and at the limit, it fires and starts again from rest. In Exercise 1, you write the leak.

        **Synapses.** A neuron passes its signal on at a **synapse**: the contact point where one neuron passes a signal to the next, usually with chemical messengers; its strength can change, and such changes are seen as the basis of learning. The word was "introduced in 1897 by the English neurophysiologist Charles Sherrington", says English Wikipedia, and first appeared in the seventh edition of Michael Foster's *Textbook of Physiology*. At a chemical synapse, the end of the axon releases neurotransmitters, which reach the next cell; at an electrical synapse, the two cells are joined directly, through tiny channels called gap junctions. Some synapses push the voltage of the next neuron up; inhibitory synapses push it down, and make a spike less likely. And a strong synapse passes on more than a weak one.

        **Billions, in areas.** Often, you read that a brain has 100 billion neurons. In 2009, Azevedo and colleagues counted the cells of human brains with a method called the isotropic fractionator, and found on average 86.1 billion neurons, give or take 8.1 billion, and about as many other cells, "despite the widespread quotes that the human brain contains 100 billion neurons and ten times more glial cells." The synapses between them number perhaps 100 trillion; estimates differ, up to several hundred trillion. Neurons form areas. In 1909, Korbinian Brodmann published a map of the cortex with 52 areas, which Brodmann told apart by how their cells look and are arranged under the microscope. "Many of the areas Brodmann defined based solely on their neuronal organization have since been closely correlated with diverse cortical functions": area 4 is the primary motor cortex, which steers movement; area 17 is the first area for seeing, where the signals of the eyes reach the cortex; and areas 44 and 45 form Broca's area, which plays a role in speech. The borders are rough: in any one brain, they can only be found under the microscope, so a brain scan places activity in an area only approximately.

        **And AI?** The neuron of [A neuron](/course/open/nn-neuron?lang=en) borrows three things from this cell: inputs that count more or less, as synapses are stronger or weaker; a sum; and a limit above which it fires. It leaves out time: it gives one number at once, with no spikes, no leak and no rest. And the brain does all of this on about 20 watts, as you saw in [Cognitive science: the mind as information processing](/course/open/cog-cognitive-science?lang=en).

        The picture shows the three ideas side by side:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Left: a neuron, with its dendrites, its cell body, its axon and the synapses at the end; the signal goes from left to right. Middle: the voltage of one spike, from rest at −70 mV past the threshold at −55 mV up to about +30 mV, below rest for a moment, and back, within a few milliseconds. Right: a weak and a strong input give spikes of the same height, and the strong input gives more of them.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **biological neuron** | by-uh-LOJ-ih-kul NOOR-on | a nerve cell in a brain or a body: it collects signals on its dendrites, adds them up in its cell body, and sends a spike along its axon to other cells when its voltage reaches a limit | `count_spikes(current)` |
        | **synapse** | SIN-aps | the contact point where one neuron passes a signal to the next, usually with chemical messengers; its strength can change, and such changes are seen as the basis of learning | `current` |
        | **action potential** | AK-shun puh-TEN-shul | the short electrical pulse a neuron fires when its voltage reaches a limit: the voltage shoots up to about +30 millivolts and falls back, always to the same height, whatever the input; also called a spike | `spikes = spikes + 1` |
        """),
        L.watch_out("The neuron in the exercises is made up and much simpler than a real one: its voltage leaks far faster, a spike takes no time, and it needs no rest after a spike, so at a strong input it fires every millisecond."),
        L.watch_out("A neuron in a neural network is only loosely modeled on a biological neuron: it gives one number at once, without spikes, leak or time."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    One millisecond of the course's neuron, with its voltage counted in millivolts above rest:

    1. Leak: keep the share 0.75 of the voltage; the rest seeps away.
    2. Add the input of this millisecond.
    3. If the voltage has reached the limit of 15 millivolts above rest, about −55 mV, count a spike and start again from rest, 0.
    4. Go on with the next millisecond.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 1 alone, for a voltage of 12 millivolts above rest and no input at all: four milliseconds of leaking. Run the cell.
    """)
    return


@app.cell
def example_leak():
    voltage = 12
    for millisecond in range(4):
        voltage = voltage * 0.75
        print(millisecond + 1, voltage)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The voltage sinks from 12 to 9, 6.75, about 5.06 and about 3.80 millivolts above rest. Each millisecond, a quarter of it leaks away, and since a quarter of a lower voltage is less, the voltage sinks back to rest ever more slowly. In Exercise 1, you write this leak for any share and add the input; in Exercise 2, you add the limit.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_update():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One millisecond

        `update(voltage, current, keep)` gets the voltage now, `voltage`, in millivolts above rest; the input of this millisecond, `current`, in millivolts as well; and `keep`, the share of the voltage that stays after one millisecond. The neuron of this lesson keeps 0.75, the value of `KEEP`, which the box knows; other neurons leak faster or more slowly. The line `voltage = ...` should give the voltage that is left after one millisecond of leaking, and `return voltage + current` puts the input on top. Replace the `...`.

        The check calls `update(0, 4, 0.75)`, which should give `4.0`: at rest, nothing leaks, and the input comes on top. Then `update(8, 4, 0.75)`, which should give `10.0`, and `update(12, 0, 0.75)`, which should give `9.0`, as in the worked example. Then other voltages, inputs and shares.
        """),
        L.task("Write the voltage that is left after one millisecond of leaking."),
    ])
    return


@app.cell(hide_code=True)
def exercise_update():
    box_update = L.code_box("update", lines=4)
    box_update
    return (box_update,)


@app.cell(hide_code=True)
def check_update(box_update):
    result_update = L.check("update", box_update.value)
    result_update
    return (result_update,)


@app.cell(hide_code=True)
def hints_update():
    L.hints(
        "update",
        [
            "`voltage` is the voltage now, and `keep` the share of it that stays. `*` multiplies two numbers, and the share 0.75 of 8 is 8 times 0.75: the line should give the share `keep` of `voltage`.",
            "Check by hand with `update(8, 4, 0.75)`: three quarters of 8 millivolts is 6, and the input of 4 comes on top, so the check expects `10.0`.",
            "`    voltage = ___`",
        ],
        why="`voltage * keep` is the voltage that is left: a share, so a high voltage loses more millivolts than a low one, and the voltage sinks back to rest ever more slowly. That is the leak in the model of Lapicque.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_spikes():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Count the spikes

        `count_spikes(current)` runs the course's neuron for 100 milliseconds with the same input, `current`, each millisecond, and counts its spikes. `voltage` starts at rest, 0, and `spikes` at 0. The loop `for millisecond in range(MS)` goes through the milliseconds, since `MS` is 100, and each time, `update(voltage, current, KEEP)` gives the new voltage: the course's own `update` from Exercise 1, which the box knows, with `KEEP`. When the test is true, `spikes = spikes + 1` counts a spike, and `voltage = 0` starts again from rest. `THRESHOLD` is the limit, 15 millivolts above rest. Replace the `...` with the test for a spike: the neuron fires as soon as its voltage reaches the limit.

        The check calls `count_spikes(3)`, which should give `0`: the voltage stops rising at 12, below the limit. Then `count_spikes(5)`, which should give `20`, a spike every 5 milliseconds, and `count_spikes(20)`, which should give `100`, a spike every millisecond. Then other inputs.
        """),
        L.task("Write the test for a spike."),
    ])
    return


@app.cell(hide_code=True)
def exercise_spikes():
    box_spikes = L.code_box("spikes", lines=10)
    box_spikes
    return (box_spikes,)


@app.cell(hide_code=True)
def check_spikes(box_spikes):
    result_spikes = L.check("spikes", box_spikes.value)
    result_spikes
    return (result_spikes,)


@app.cell(hide_code=True)
def hints_spikes():
    L.hints(
        "spikes",
        [
            "`voltage` is the voltage after this millisecond, and `THRESHOLD` the limit. `>=` asks whether one number is at least as large as another: the test is whether `voltage` has reached `THRESHOLD`, a voltage of exactly 15 included.",
            "Check by hand with `count_spikes(5)`: the voltage goes 5, 8.75, about 11.56, about 13.67 and about 15.25, so the fifth millisecond gives the first spike and a fresh start; that happens 20 times in 100 milliseconds. The check expects `20`.",
            "`        if ___:`",
        ],
        why="`voltage >= THRESHOLD` is true from the moment the voltage reaches the limit: the neuron fires and starts again from rest, and a stronger input gets there sooner, so the neuron fires more often.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A stronger input

    Use what you know about spikes.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="A neuron gets a stronger and stronger input, from many synapses at once. What happens to the spikes it sends along its axon?",
        options={
            "higher": "They get higher, as the input does",
            "right": "They come more often, and each is as high as before",
            "same": "Nothing changes: a neuron fires at one fixed rate",
            "steady": "They merge into one long, steady voltage instead of separate spikes",
        },
        correct="right",
        why={
            "right": "Right: each spike is all or nothing, so the strength of the input is in how often the neuron fires, up to the rest it needs after each spike. What would a neuron in a neural network give instead?",
            "higher": "The all-or-none law says that a spike keeps the same height, however strong the input. What changes instead?",
            "same": "In your `count_spikes`, a stronger input gave more spikes, and Adrian found the same in real nerve fibers. What changes, then?",
            "steady": "After each spike, a neuron needs a rest of a millisecond or two, so the spikes stay separate, even at the strongest input. What changes, then?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Cognitive science: the mind as information processing](/course/open/cog-cognitive-science?lang=en), you compared a brain with a computer: about 86 billion neurons that fire at most about 1,000 times a second. Here, you saw where that limit comes from: a spike, and a rest of a millisecond or two after it. In [A neuron](/course/open/nn-neuron?lang=en), a neuron weighed its inputs and fired with a step, all at once; a biological neuron adds up its inputs over time, leaks, and fires spikes. In *The first artificial neuron and Hebbian learning*, you see how McCulloch and Pitts turned such a cell into logic, and how Hebb thought synapses learn.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_spikes, result_update):
    L.wrap_up(result_update, result_spikes, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
