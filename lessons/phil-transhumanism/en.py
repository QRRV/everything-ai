# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-transhumanism. Route: course/route/lessen/mens.yaml. Checks, the numbers and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-transhumanism", "en")
    C = L.checks   # the numbers of the brains mapped so far, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [An intelligence explosion? Self-improvement, takeoff and the singularity](/course/open/phil-intelligence-explosion?lang=en), and one about [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_returns():
    quick_returns = L.choice(
        "quick-returns",
        question="In the course's model of self-improvement, each step adds a tenth of `level ** returns`. With which returns does the level grow faster than a steady doubling?",
        options={
            "zero": "With returns 0",
            "one": "With returns 1, since each step adds 10 percent",
            "right": "With returns above 1",
            "below": "With returns below 1, since each step then costs less effort, so the system saves its strength for the next step",
        },
        correct="right",
        why={
            "right": "Right: above 1, each step makes the next one bigger in proportion, and the level explodes. In this lesson, you meet people who do not only expect such a singularity, but welcome it.",
            "zero": "With returns 0, each step adds the same 0.1, however capable the system already is. Which returns make the level grow faster than a steady doubling? See [An intelligence explosion? Self-improvement, takeoff and the singularity](/course/open/phil-intelligence-explosion?lang=en).",
            "one": "With returns 1, the level grows by the same factor each step: that is exactly a steady doubling. Which returns make it grow faster? See [An intelligence explosion? Self-improvement, takeoff and the singularity](/course/open/phil-intelligence-explosion?lang=en).",
            "below": "Below 1, the share of the level that each step adds shrinks, and the growth slows down. Which returns make the level grow faster than a steady doubling? See [An intelligence explosion? Self-improvement, takeoff and the singularity](/course/open/phil-intelligence-explosion?lang=en).",
        },
    )
    quick_returns
    return (quick_returns,)


@app.cell(hide_code=True)
def quick_check_realize():
    quick_realize = L.choice(
        "quick-realize",
        question="What does multiple realizability say?",
        options={
            "places": "That a mind can be in many places at once",
            "right": "That one kind of mental state, such as pain, can be realized in many materials",
            "all": "That every material has a mind",
            "identity": "That each kind of mental state is one kind of brain state, so a being needs a brain like ours before it can feel pain or believe anything",
        },
        correct="right",
        why={
            "right": "Right: neurons in you, chips in an android. Mind uploading needs exactly this idea, since an upload runs on a computer and not on neurons.",
            "places": "Being in many places at once is not what the idea is about. In what can one kind of mental state be realized? See [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en).",
            "all": "The idea does not give every material a mind; it says a mind is not tied to one material. In what can one kind of mental state be realized? See [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en).",
            "identity": "That is the identity theory, which functionalists call chauvinism. What does multiple realizability say instead? See [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en).",
        },
    )
    quick_realize
    return (quick_realize,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Some people do not only expect a singularity, they welcome it, and some want more: live much longer, think faster, merge with machines, or copy their mind into a computer. These hopes have names: transhumanism, singularitarianism and mind uploading. Others think the line between human and machine was never sharp, and call themselves posthumanists. The ideas sound like science fiction, but they come up in debates about the future of AI, and their critics take them seriously. In this lesson, you meet the movements, their critics and the philosophy under them: mind uploading only works if functionalism is right. And you put a brain into numbers: how many synapses would a copy need, how much data, and how would a brain be replaced bit by bit?

    **An everyday example.** Glasses, a pacemaker and a cochlear implant all make a body work together with technology. Or take an old bike whose parts you replace one at a time: a new chain, new tires, new wheels, at last a new frame. After a few years, not one original part is left. Is it still the same bike? Mind uploading asks the same question about a brain.
    """)
    return


@app.cell(hide_code=True)
def predict_h01():
    guess_h01 = L.guess(
        "h01",
        question="In 2024, researchers mapped one cubic millimeter of human brain, about the size of a grain of sand, down to each synapse. How much data did that take?",
        options={
            "film": "About 1.4 gigabytes, one film",
            "right": "About 1.4 petabytes, 1.4 million gigabytes",
            "disk": "About 1.4 terabytes, one large disk",
            "text": "Very little: a cubic millimeter holds only a few cells, so a list of all their connections fits in a short text file",
        },
        reveal="**About 1.4 petabytes.** The sample, a cubic millimeter of human temporal cortex called H01, holds about 57,000 cells, 230 millimeters of blood vessels and 150 million synapses (Shapson-Coe and others, 2024). A whole human brain is about a liter and a half: some 1.5 million cubic millimeters. In Exercise 1, you scale the sample up to that size.",
    )
    guess_h01
    return (guess_h01,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Transhumanism.** In 1957, the biologist Julian Huxley wrote in an essay: "I believe in transhumanism". Huxley used the word for humanity going beyond itself by realizing new possibilities of its own nature. In 1990, the philosopher Max More described transhumanism as "a class of philosophies" with a posthuman condition as their aim. In early 1998, Nick Bostrom and David Pearce founded the World Transhumanist Association, now Humanity+, and that year a group of authors wrote the Transhumanist Declaration. It begins: "Humanity stands to be profoundly affected by science and technology in the future." And it says: "We believe that humanity's potential is still mostly unrealized." **Transhumanism** became the name of a movement with a clear program: to use technology, such as AI, genetics and brain implants, to overcome human limits like aging, illness and death.

        **Singularitarians.** Some go one step further: they expect the singularity of [An intelligence explosion? Self-improvement, takeoff and the singularity](/course/open/phil-intelligence-explosion?lang=en) and want to bring it about. Eliezer Yudkowsky wrote in 2000: "A Singularitarian is someone who believes that technologically creating a greater-than-human intelligence is desirable, and who works to that end." Ray Kurzweil, who set the singularity at 2045, called a chapter of "The Singularity Is Near" (2005) "Ich bin ein Singularitarian", German for "I am a singularitarian".

        **A warning.** In 2004, the magazine Foreign Policy asked eight thinkers which idea, if embraced, would pose the greatest threat to the welfare of humanity. The political scientist Francis Fukuyama named transhumanism, which Fukuyama called "a strange liberation movement", and warned: "The seeming reasonableness of the project, particularly when considered in small increments, is part of its danger." Each small step looks reasonable; the question is where the steps lead. Bostrom answered with an essay called "Transhumanism: The World's Most Dangerous Idea?"

        **Cyborgs.** The word cyborg is older than these movements. In 1960, Manfred Clynes and Nathan Kline wrote "Cyborgs and Space" for the journal Astronautics. They proposed to adapt the body of an astronaut to space with devices that regulate it automatically: "For the exogenously extended organizational complex functioning as an integrated homeostatic system unconsciously, we propose the term 'Cyborg.'" In plain words: a cybernetic organism, a body extended with parts from outside that keep it in balance without thought, so that "robot-like problems are taken care of automatically" and the astronaut is free to explore, create, think and feel. A cochlear implant, which turns sound into electrical signals for the auditory nerve, comes close to that picture; by December 2019, about 736,900 had been implanted worldwide. Careful: in *AI at work: centaur or cyborg*, the course uses cyborg in a different sense, for a way of working in which a person and an AI work on every step together.

        **Posthumanism.** In 1985, Donna Haraway wrote "A Cyborg Manifesto": "A cyborg is a cybernetic organism, a hybrid of machine and organism, a creature of social reality as well as a creature of fiction." For Haraway, the cyborg is a way to think about lines that were never sharp: "The second leaky distinction is between animal-human (organism) and machine." Thinkers who question the line between human and machine are called **posthumanists**. In "How We Became Posthuman" (1999), N. Katherine Hayles described, and criticized, a view in which a person is above all a pattern of information, and the body only its carrier. Mind uploading needs exactly that view.

        **Mind uploading.** In 2008, Anders Sandberg and Nick Bostrom wrote a roadmap for **mind uploading**, which they call whole brain emulation: "The basic idea is to take a particular brain, scan its structure in detail, and construct a software model of it that is so faithful to the original that, when run on appropriate hardware, it will behave in essentially the same way as the original brain." They separate two things that everyday speech calls simulation: "While a simulation mimics the outward results, an emulation mimics the internal causal dynamics (at some suitable level of description)." A chatbot trained on all the messages of one person could mimic the outward results; an **emulation** copies the workings inside. But at which level of detail? The roadmap lists eleven levels, from a few big modules down to single molecules. An informal poll at the workshop behind the roadmap agreed on levels 4 to 6: neurons that send spikes, the electrical detail of each neuron, and the chemistry in each cell.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The roadmap is open about what it assumes: "Success criterion 6b emulation assumes multiple realizability." Criterion 6b is an emulation that "is truly conscious in the same way as a normal human being." That is the premise of functionalism from [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en): if a mind is what a brain does, a computer that does the same has the same mind. Under the identity theory, a copy on chips would have no mental states at all, however well it talked.

        **In numbers.** A human brain has about 86 billion neurons (Azevedo and others, 2009). Each neuron passes signals to other neurons at contact points called synapses; their strength can change, and that is how the brain learns. The neocortex alone holds about 150 trillion synapses, and one estimate for the whole brain is 180 to 320 trillion. Compare that with what has been mapped. The 302 neurons of the worm C. elegans were mapped in 1986, but after more than 25 years of attempts, simulating the worm "remains an open problem": the map does not say how strong each connection is, or how it changes. In 2024, the FlyWire project mapped a whole fruit fly brain: 139,255 neurons and about 50 million synapses. In 2025, the MICrONS project mapped a cubic millimeter of the cortex of a mouse, with more than 200,000 cells and half a billion synapses. A Wellcome report (2023) calls a map of a whole mouse brain "a goal on a 10-15 year timeline", and the "State of Brain Emulation Report 2025" puts the data for a whole human brain at "2-2.8 zettabytes".

        **Doubts.** A map is not yet a mind. The roadmap itself counts synaptic adaptation and neuromodulators that nobody has found yet among the things an emulation very likely needs. In 2014, the philosopher David Chalmers asked two questions about an upload: "will an uploaded version of me be conscious?" and "Will it be me?" To the first, Chalmers answered: "My own view is that functionalist theories are closer to the truth here." To the second: "I am confident that the safest form of uploading is gradual uploading", replacing a brain bit by bit, so that the mind never stops working. If a scan instead leaves the original alive next to the copy, there are two, and at most one of them can be the original person: the copy problem. And Fukuyama's small increments come back here: each step of a gradual upload looks harmless.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **transhumanism** | trans-HYOO-muh-niz-um | the movement that wants to use technology, such as AI, genetics and brain implants, to overcome human limits like aging, illness and death | — |
        | **mind uploading** | MYND UP-loh-ding | the hypothetical copying of a person's mind by scanning their brain in great detail and running it as a simulation on a computer | `scale` |
        | **emulation** | em-yuh-LAY-shun | in the roadmap of Sandberg and Bostrom: a copy of the inner workings of a brain, at some level of detail; a simulation copies only the outward results | — |
        | **posthumanists** | post-HYOO-muh-nists | thinkers who question the line between human and machine | — |
        """),
        L.watch_out("Scaling up one cubic millimeter is a rough sketch. The density of synapses differs between parts of the brain, the course takes a brain of exactly 1.5 liters, and nobody knows yet which level of detail an emulation needs: one level finer can mean far more data."),
        L.watch_out("A copy that talks like you shows that the outward results match, not that a mind is there. Whether an upload would be conscious, and whether it would be you, are open questions."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To estimate what a copy of a whole brain would take:

    1. Find a sample that has been measured, and what it holds: synapses, cells or data.
    2. Divide by the size of the sample to get the count in one unit, such as one cubic millimeter.
    3. Multiply by the number of units in the whole, such as the cubic millimeters of a brain.
    4. Compare the answer with other estimates, and with what has actually been done so far.
    5. Ask what the count leaves out: a map of synapses says nothing about how strong each one is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A gradual upload could replace neurons one at a time. How long would that take for 86 billion neurons, at one neuron per second? `seconds = neurons / per_second` is the time in seconds. Dividing by 60, 60, 24 and 365 turns seconds into minutes, hours, days and years, and `round` gives the whole number closest to the result. Run the cell.
    """)
    return


@app.cell
def example_seconds():
    neurons = 86000000000
    per_second = 1
    seconds = neurons / per_second
    years = seconds / 60 / 60 / 24 / 365
    print(round(years))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    About 2,727 years: one neuron a second is far too slow for a single life. So the course's story in Exercise 2 replaces 2 billion neurons a day; at that pace, 86 billion take 43 days. Each step in the cell turns one unit into the next. In Exercise 1, your `scale` makes such a step too: from one cubic millimeter to a whole brain.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_scale():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. From a cubic millimeter to a brain

        `scale(count, sample, brain)` scales a count from a small sample of brain up to a whole brain. `count` is what the sample holds, such as synapses or terabytes of data, `sample` is the size of the sample in cubic millimeters, and `brain` is the size of the whole brain in cubic millimeters. `per_mm3 = count / sample` is the count in one cubic millimeter, and `return` gives the count for the whole brain back. Replace the `...` with the count for the whole brain.

        The check calls `scale(150000000, 1, 1500000)`, the synapses of H01 scaled to a brain of 1.5 liters, which should give `225000000000000.0`, and `scale(1400, 1, 1500000)`, its terabytes, which should give `2100000000.0`. Then samples of other sizes, such as half a cubic millimeter. The picture puts your whole human brain beside what has been mapped so far.
        """),
        L.task("Scale a sample of brain up to a whole brain."),
    ])
    return


@app.cell(hide_code=True)
def exercise_scale():
    box_scale = L.code_box("scale", lines=4)
    box_scale
    return (box_scale,)


@app.cell(hide_code=True)
def check_scale(box_scale):
    result_scale = L.check("scale", box_scale.value)
    result_scale
    return (result_scale,)


@app.cell(hide_code=True)
def hints_scale():
    L.hints(
        "scale",
        [
            "`return` gives back the count for the whole brain. `per_mm3` is the count in one cubic millimeter, and `brain` is how many cubic millimeters the whole brain has. Which operator combines the two?",
            "Check by hand: a sample of 1 cubic millimeter with 10 synapses, in a brain of 3 cubic millimeters, gives 30 synapses in all.",
            "`    return ___`",
        ],
        why="`per_mm3 * brain` takes the count of one cubic millimeter as many times as the brain has cubic millimeters. For H01, that gives 225 trillion synapses and 2.1 billion terabytes, which is 2.1 zettabytes: both inside the range of the estimates.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shares():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A brain replaced bit by bit

        In the course's story, the neurons of a brain are replaced by chips that do the same job, the same number each day, until none is left: the gradual uploading that Chalmers called the safest form. `shares(neurons, per_day)` gives back a list with, for each day, the share of the brain that is still biological, from 1 down to 0. `left` starts at `neurons`, and `result` starts as an empty list. The `while` loop runs as long as `left > 0`; each day, `left` goes down by `per_day`, and `result.append(...)` adds the share of that day to the list. `return result` gives the list back. Replace the `...` with the share that is still biological: the part of all `neurons` that is still `left`.

        `per_day` divides `neurons` evenly, so the last share is exactly 0. The check calls `shares(10, 2)`, which should give `[0.8, 0.6, 0.4, 0.2, 0.0]`, and `shares(86, 43)`, which should give `[0.5, 0.0]`. Then other brains and speeds, such as 3 neurons, one a day. The picture shows your `shares` for 86 billion neurons, 2 billion a day.
        """),
        L.task("List the share still biological after each day."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shares():
    box_shares = L.code_box("shares", lines=8)
    box_shares
    return (box_shares,)


@app.cell(hide_code=True)
def check_shares(box_shares):
    result_shares = L.check("shares", box_shares.value)
    result_shares
    return (result_shares,)


@app.cell(hide_code=True)
def hints_shares():
    L.hints(
        "shares",
        [
            "`result.append` adds one share to the list `result` each day. The share compares the neurons that are still `left` with all `neurons`. Which operator turns two numbers into a share, as 8 out of 10 gives 0.8?",
            "Check by hand for `shares(10, 2)`: after the first day, 8 of the 10 neurons are left, a share of 0.8.",
            "`        result.append(___)`",
        ],
        why="`left / neurons` divides the neurons still left by all neurons, which gives the share that is still biological. For 86 billion neurons at 2 billion a day, the share falls by the same small step each day, and after 43 days it is 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_emulation():
    mo.md(r"""
    ### Exercise 3. Simulation or emulation?

    Two programs can both talk like one person and still be very different copies. Which one does the roadmap call an emulation?
    """)
    return


@app.cell(hide_code=True)
def choice_emulation_cell():
    choice_emulation = L.choice(
        "emulation",
        question="Program A was trained on all the messages a person ever wrote, and answers just like that person. Program B was built from a scan of the person's brain, and runs a model of every neuron and synapse in it. Which one is an emulation in the sense of Sandberg and Bostrom?",
        options={
            "a": "A, because its answers are the same",
            "right": "B, because it copies the inner workings, not only the answers",
            "both": "Both, because each one behaves like the person",
            "neither": "Neither, because an emulation has to run on real neurons, and both programs run on ordinary computers, so neither of them can count",
        },
        correct="right",
        why={
            "right": "Right: B mimics the internal causal dynamics, A only the outward results. A functionalist would say B could have a mind; whether B would be the person is the second question of Chalmers.",
            "a": "The same answers are the outward results, and a simulation mimics those too. What does an emulation copy that a simulation leaves out?",
            "both": "Both behave like the person, and still the roadmap separates them. What does an emulation copy that a simulation leaves out?",
            "neither": "The roadmap assumes multiple realizability, so an emulation runs on ordinary hardware. What does it copy that a simulation leaves out?",
        },
    )
    choice_emulation
    return (choice_emulation,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [An intelligence explosion? Self-improvement, takeoff and the singularity](/course/open/phil-intelligence-explosion?lang=en), you asked how fast a system that improves itself could grow; singularitarians welcome that growth, and some transhumanists hope to join it by uploading. Uploading leans on functionalism and multiple realizability from [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en). Your `scale` showed how large a copy of a brain would be, and your `shares` how a gradual upload would go, day by day. In *Cognitive science: the mind as information processing*, you meet the science that treats the mind as information processing, the idea that uploading takes for granted.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_emulation, result_scale, result_shares):
    L.wrap_up(result_scale, result_shares, choice_emulation)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
