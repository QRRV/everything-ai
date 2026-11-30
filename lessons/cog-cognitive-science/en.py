# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-cognitive-science. Route: course/route/lessen/mens.yaml. Checks, the numbers and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-cognitive-science", "en")
    C = L.checks   # the numbers of a brain and of a GPU, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Thinking as computing: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=en), and one about [Log scales and power laws](/course/open/math-log-scales?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_symbols():
    quick_symbols = L.choice(
        "quick-symbols",
        question="What does the physical symbol system hypothesis of Newell and Simon claim?",
        options={
            "meaning": "That symbols count only when the system knows what they mean",
            "right": "That a physical symbol system has the necessary and sufficient means for general intelligent action",
            "brain": "That only a brain of neurons can think",
            "chatbot": "That every program that answers in full sentences understands them, since full sentences need the same symbols that a mind uses inside",
        },
        correct="right",
        why={
            "right": "Right: symbols, structures of symbols and processes that work on them are all that intelligence needs. In this lesson, you meet the science that took this view of thinking to the human mind.",
            "meaning": "The processes of a symbol system never look at what a symbol means; that is one of the doubts about the hypothesis. What does it claim a symbol system has? See [Thinking as computing: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=en).",
            "brain": "The hypothesis does not tie thinking to neurons: any physical symbol system could do it, of neurons or of chips. What does it claim such a system has? See [Thinking as computing: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=en).",
            "chatbot": "The hypothesis says nothing about answering in sentences. What does it claim a physical symbol system has? See [Thinking as computing: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=en).",
        },
    )
    quick_symbols
    return (quick_symbols,)


@app.cell(hide_code=True)
def quick_check_log_scale():
    quick_log_scale = L.choice(
        "quick-log-scale",
        question="On a log scale with base 10, how far apart are 20 and 20,000?",
        options={
            "difference": "19,980 apart, the difference",
            "one": "One step",
            "right": "Three steps: 20,000 is 1,000 times 20",
            "thousand": "A thousand steps, since each step on a log scale adds the smaller number once more, and 20 fits into 20,000 a thousand times",
        },
        correct="right",
        why={
            "right": "Right: equal steps are equal factors, and 1,000 is three factors of 10. In this lesson, you put a brain and a computer side by side on such a scale.",
            "difference": "On a log scale, equal steps are not equal differences. What are they instead? See [Log scales and power laws](/course/open/math-log-scales?lang=en).",
            "one": "One step is one factor of 10, such as from 20 to 200. How many factors of 10 lie between 20 and 20,000? See [Log scales and power laws](/course/open/math-log-scales?lang=en).",
            "thousand": "Each step multiplies by the same factor; it does not add. How many factors of 10 make 1,000? See [Log scales and power laws](/course/open/math-log-scales?lang=en).",
        },
    )
    quick_log_scale
    return (quick_log_scale,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    How do you see a word, remember a name or follow a sentence? For decades, many psychologists did not even ask: they studied only what goes into a person and what comes out. In the 1950s, that changed, and a new science began to study the mind as a system that processes information, much like a computer. That science, cognitive science, grew up together with AI: the same researchers wrote the first programs that reasoned and asked how people reason. Much of what AI is compared with, such as human memory, attention and language, cognitive science measured first. In this lesson, you meet the turn from behaviorism to the cognitive revolution and the fields that make up cognitive science, and you put a brain and a computer side by side in numbers: both process information, in very different ways.

    **An everyday example.** You read the word "train" and know at once what it means. Light falls into your eyes, and a moment later you could say the word, picture a train or think of the trip home. Nobody can watch what happens in between. One kind of psychologist says: then do not talk about it, and measure only what goes in and what comes out. Another says: what happens in between is exactly what we want to explain, and our ideas about it can be tested.
    """)
    return


@app.cell(hide_code=True)
def predict_power():
    guess_power = L.guess(
        "power",
        question="A brain does all its seeing, remembering and thinking on the energy of the food you eat. About how much power does a human brain use?",
        options={
            "two": "About 2 watts, like a small night light",
            "right": "About 20 watts, like a dim light bulb",
            "two_hundred": "About 200 watts, like a desktop computer at work",
            "kilowatt": "About 2,000 watts, like a kettle, since thinking is the hardest work a body does and takes most of its energy",
        },
        reveal="**About 20 watts.** A resting adult body uses about 100 watts, and the brain, at 2% of the body's mass, uses about 20% of that (Herculano-Houzel, 2011). One H100 GPU uses up to 700 watts. In Exercise 1, you compare such numbers on a log scale.",
    )
    guess_power
    return (guess_power,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Behaviorism.** In 1913, the psychologist John B. Watson set out a program: "Psychology as the behaviorist views it is a purely objective experimental branch of natural science. Its theoretical goal is the prediction and control of behavior." Watson wanted a psychology without introspection, the method of describing your own thoughts, and without talk of a mind. What remained was what anyone can see from outside: a stimulus that goes in, and a response that comes out. Watson wrote that "given the stimuli the response can be predicted." In *What is a mind? Dualism, behaviorism, identity and functionalism*, you met behaviorism as a view in philosophy; in psychology, it set the rules for decades, and researchers such as B. F. Skinner explained behavior with stimuli, responses and rewards. What happens in between stayed a closed box.

        **The cognitive revolution.** By the 1950s, many researchers doubted that behaviorism could explain language, memory or planning. The psychologist George A. Miller wrote in 2003 that "by the mid-1950s it had become apparent that it could not succeed." Miller even gave a date: "I date the moment of conception of cognitive science as 11 September, 1956, the second day of a symposium organized by the 'Special Interest Group in Information Theory' at the Massachusetts Institute of Technology." That day, Allen Newell and Herbert Simon presented their "logic machine", a program that searched for proofs in logic; Noam Chomsky presented a grammar with rules that generate the sentences of a language; and Miller "talked about how we avoid the bottleneck created by our limited short-term memory." Miller called the change "a counterrevolution" against behaviorism; it is now known as the **cognitive revolution**. Miller recalls a remark of Chomsky's: "defining psychology as the science of behavior was like defining physics as the science of meter reading."

        **Information processing.** What took the place of behaviorism was a new picture: the mind takes in information through the senses, represents it, transforms it, stores it in memory and uses it to act. A computer works with the same steps: input, steps on representations, output. The physical symbol system of [Thinking as computing: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=en) is one version of this picture of **information processing**. The difference with behaviorism is in the picture below: behaviorism draws a closed box between stimulus and response; cognitive science opens the box, asks which steps happen inside, and tests its answers with experiments, such as Miller's on how much people can keep in mind at once.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Cognitive science.** The new field had several names. Miller recalls that Harvard spoke of cognitive studies, Carnegie Mellon of information-processing psychology, and La Jolla of cognitive science. In 1978, a report for the Alfred P. Sloan Foundation drew the field as a hexagon, and Miller "argued that at least six disciplines were involved: psychology, linguistics, neuroscience, computer science, anthropology and philosophy." Each line between two of them stood for research they shared, such as cybernetics, which "used concepts developed by computer science to model brain functions elucidated in neuroscience." **Cognitive science** is the study of the mind and how it works, combining psychology, neuroscience, linguistics, philosophy, anthropology and AI; it treats thinking as a form of information processing. Miller preferred to speak of "the cognitive sciences, in the plural."

        **Brain and computer.** If a brain and a computer both process information, how do the two compare? A human brain has about 86 billion neurons (Azevedo and others, 2009); NVIDIA's H100 GPU holds about 80 billion transistors: nearly the same count. In speed, they are far apart. "Neurons operate in the time scale of milliseconds, whereas computer components operate in the time scale of nanoseconds", the cognitive scientist David Rumelhart wrote in 1989. After each spike, a neuron needs at least about a millisecond before it can fire again, so it fires at most about 1,000 times a second, and on average far less: a best guess for the human brain is 0.1 to 2 times a second (AI Impacts, 2015). The parts of a chip switch about a billion times a second. And the power: a resting adult body uses about 100 watts, and the brain about 20% of that, some 20 watts; one H100 uses up to 700. Numbers this far apart fit only on a log scale, where each factor of 10 is one **order of magnitude**: 20 and 2,000 are two orders of magnitude apart.

        **A hundred steps.** Speed decides how a mind can work. Jerome Feldman wrote in 1986: "Human reactions, over a wide range of tasks, take a few hundred milliseconds or about 100 times the switching time of individual neurons." Rumelhart drew the conclusion: "human processes that take on the order of a second or less can involve only a hundred or so time steps." Feldman called it the **100-step rule**. A program of a hundred steps in a row does very little. A brain cannot recognize a word step by step, as a chip would; billions of neurons must work at the same time, in parallel. So many cognitive scientists looked for models in which many simple units work at once.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **cognitive science** | KOG-nih-tiv SY-uns | the study of the mind and how it works, combining psychology, neuroscience, linguistics, philosophy, anthropology and AI; it treats thinking as a form of information processing | — |
        | **cognitive revolution** | KOG-nih-tiv rev-uh-LOO-shun | the turn, in the 1950s, from behaviorism to the study of the mind as a system that processes information | — |
        | **information processing** | in-fer-MAY-shun PRAH-ses-ing | taking in information, representing it, transforming and storing it, and using it to act: what cognitive science says a mind does | — |
        | **order of magnitude** | OR-der uv MAG-nih-tood | a factor of 10: 20 and 2,000 are two orders of magnitude apart | `orders` |
        | **100-step rule** | HUN-dred step rool | Feldman's point that a reaction of a few hundred milliseconds leaves neurons time for only about 100 steps in a row | `steps` |
        """),
        L.watch_out("A neuron is not a transistor. A neuron is a living cell that combines the signals of many synapses; a transistor is a switch. Counting both compares numbers, not what each part can do."),
        L.watch_out("Information processing describes what a mind does; it does not say that a brain is built like a laptop. And behaviorism left lasting tools: careful experiments on behavior are still how cognitive science tests its ideas."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To compare a brain and a computer in numbers:

    1. Pick a quantity that both have: units, steps per second or watts.
    2. Find one number for each, with its source.
    3. Divide the computer's number by the brain's: how many times as much.
    4. Take the power of 10 that gives that: the orders of magnitude between them. Below 0, the brain has more.
    5. Ask what the numbers leave out: a neuron is not a transistor, and a fast step is not a smart one.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A neuron fires at most about 1,000 times a second, and the parts of a chip switch about a billion times a second. How many times as fast is the chip, and how many factors of 10 is that? `times = chip / neuron` gives the first. For the second, the cell counts digits: `round` makes a whole number, `str` turns it into text, `len` counts its characters, and one less than that is the number of zeros after the 1. Run the cell.
    """)
    return


@app.cell
def example_times():
    neuron = 1000
    chip = 1000000000
    times = chip / neuron
    print(times)
    print(len(str(round(times))) - 1)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    A million times, with six zeros: six orders of magnitude. Counting digits works for a power of 10, but not in between: for 35, the watts of an H100 over those of a brain, it gives 1, while 35 lies a bit past the middle between 10 and 100 on a log scale. `math.log10` gives the exact power of 10, in between too, and in Exercise 1, your `orders` uses it.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_orders():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Brain against chip on a log scale

        `orders(brain, chip)` gives back how many orders of magnitude a chip's number lies above a brain's, and a number below 0 when the brain's number is the larger one. `import math` makes `math.log10` available, which does for one number what `np.log10` does. `ratio = chip / brain` is how many times as large the chip's number is, and `return` gives the orders of magnitude back. Replace the `...` with the orders of magnitude: the power of 10 that gives `ratio`.

        The check calls `orders(20, 700)`, the watts of a brain and of an H100, which should give `1.5440680443502757`, and `orders(1000, 1000000000)`, steps per second, which should give `6.0`. Then other pairs, such as 86 billion neurons against 80 billion transistors. The picture puts the brain and the chip on one log scale, with the chip where your `orders` puts it.
        """),
        L.task("Give the orders of magnitude between a brain and a chip."),
    ])
    return


@app.cell(hide_code=True)
def exercise_orders():
    box_orders = L.code_box("orders", lines=7)
    box_orders
    return (box_orders,)


@app.cell(hide_code=True)
def check_orders(box_orders):
    result_orders = L.check("orders", box_orders.value)
    result_orders
    return (result_orders,)


@app.cell(hide_code=True)
def hints_orders():
    L.hints(
        "orders",
        [
            "`return` gives back the orders of magnitude. `ratio` is how many times as large the chip's number is, and `math` has a function for the power of 10 that gives a number. Which one, from the worked example's last sentence?",
            "Check by hand: a brain of 10 and a chip of 1,000 give a `ratio` of 100, which is 10 times 10: two orders of magnitude.",
            "`    return ___`",
        ],
        why="`math.log10(ratio)` gives the power of 10 that makes `ratio`: 2 for 100, and 1.54 for 35. For the watts, the chip is 1.54 orders of magnitude above the brain; for steps per second, 6; for units, the brain is slightly ahead.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steps():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The 100-step rule

        How many steps in a row fit into a reaction of half a second? `steps(limit, step)` gives back how many steps, one after the other, fit into `limit` milliseconds when each step takes `step` milliseconds. `count` starts at 0 and counts the steps; `time` starts at `step`, the moment the first step ends. The `while` loop adds one step as long as that step ends within the limit: `count = count + 1` counts it, and `time = time + step` moves on to the end of the next step. `return count` gives the count back. Replace the `...` with the condition: the step that ends at `time` still fits within `limit`.

        The check calls `steps(500, 5)`, half a second with neurons that take 5 milliseconds a step, which should give `100`, and `steps(300, 4)`, which should give `75`. Then steps that do not fit a whole number of times, such as `steps(500, 7)`. The picture shows your steps in half a second, beside what a chip does in the same time.
        """),
        L.task("Count the steps in a row that fit within a limit."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steps():
    box_steps = L.code_box("steps", lines=8)
    box_steps
    return (box_steps,)


@app.cell(hide_code=True)
def check_steps(box_steps):
    result_steps = L.check("steps", box_steps.value)
    result_steps
    return (result_steps,)


@app.cell(hide_code=True)
def hints_steps():
    L.hints(
        "steps",
        [
            "The `while` loop goes on as long as its condition is true. `time` is when the next step ends, and `limit` is the end of the time there is. Which comparison says that `time` is at most `limit`?",
            "Check by hand for `steps(10, 5)`: the first step ends at 5 and the second at 10, both within 10, and the third would end at 15: 2 steps.",
            "`    while ___:`",
        ],
        why="`time <= limit` keeps the loop going as long as the next step ends within the limit, also exactly at the limit. Half a second of steps of 5 milliseconds gives 100 steps: the 100-step rule. A chip takes 500 million steps in the same time.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_approach():
    mo.md(r"""
    ### Exercise 3. Behaviorism or cognitive science?

    Two research plans study the same thing. Which one is the plan of cognitive science?
    """)
    return


@app.cell(hide_code=True)
def choice_approach_cell():
    choice_approach = L.choice(
        "approach",
        question="Researchers want to explain how people keep a phone number in mind long enough to type it. Which plan is that of cognitive science?",
        options={
            "watch": "Show numbers and record only which digits people type, without any claim about what happens in between",
            "right": "Propose how the number is held and rehearsed in memory, and test that with experiments on what people recall",
            "ask": "Ask people to describe their own thoughts, and take that as the answer",
            "count": "Count the neurons that are active in a brain scan, since a mind consists of nothing but active neurons, so the count alone explains how memory works",
        },
        correct="right",
        why={
            "right": "Right: a model of what happens inside, tested on behavior from outside. Miller's talk on memory, on the day the field began, worked this way.",
            "watch": "That is the plan of a behaviorist: only stimulus and response. What does cognitive science add about what happens in between?",
            "ask": "That is introspection, which Watson wanted to drop, and cognitive science does not rely on it alone. How does cognitive science test an idea about what happens inside?",
            "count": "A count of active neurons says where something happens, not how the number is held. What does cognitive science want to describe, and how does it test that?",
        },
    )
    choice_approach
    return (choice_approach,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Thinking as computing: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=en), Newell and Simon described thinking as computing with symbols; on the day Miller called the start of cognitive science, the two presented a program that did just that, and cognitive science took the view to the human mind. With [Log scales and power laws](/course/open/math-log-scales?lang=en), a brain and a chip fit on one scale: your `orders` showed that they have about as many parts, while the chip takes six orders of magnitude more steps per second on far more watts, and your `steps` showed why a brain has to work in parallel. In *Three levels of explanation: Marr*, you meet a way to explain any system that processes information, a brain or a program, at three levels.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_approach, result_orders, result_steps):
    L.wrap_up(result_orders, result_steps, choice_approach)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
