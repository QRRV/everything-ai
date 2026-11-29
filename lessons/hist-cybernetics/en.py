# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-cybernetics. Route: course/route/lessen/mens.yaml. Checks, the heaters and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-cybernetics", "en")
    C = L.checks   # the heaters, their temperatures and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Thinking machines before computers: from syllogisms to the decision problem](/course/open/hist-before-computers?lang=en) and [Repeating until something happens: while](/course/open/py-while?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_rule():
    quick_rule = L.choice(
        "quick-rule",
        question="A shop says: \"If you pay by card, you type your PIN.\" In how many of the four rows of its truth table is this rule false?",
        options={
            "none": "In none",
            "right": "In one: card and no PIN",
            "two": "In two: in each row without a PIN",
            "three": "In three: in each row in which something is false, so the rule is mostly false",
        },
        correct="right",
        why={
            "right": "Only paying by card without typing the PIN breaks the rule. This lesson is about machines that notice a gap between what should be and what is, and correct it.",
            "none": "Someone breaks the rule: who pays by card and types nothing? See [Thinking machines before computers: from syllogisms to the decision problem](/course/open/hist-before-computers?lang=en).",
            "two": "Someone who pays cash and types no PIN breaks nothing: the rule says nothing about cash. Which row is left? See [Thinking machines before computers: from syllogisms to the decision problem](/course/open/hist-before-computers?lang=en).",
            "three": "\"If p, then q\" is broken only when p is true and q is false. How many rows is that? See [Thinking machines before computers: from syllogisms to the decision problem](/course/open/hist-before-computers?lang=en).",
        },
    )
    quick_rule
    return (quick_rule,)


@app.cell(hide_code=True)
def quick_check_while():
    quick_while = L.choice(
        "quick-while",
        question="What does this program show?\n\n```python\nn = 1\nwhile n < 20:\n    n = n * 3\nprint(n)\n```",
        options={
            "nine": "`9`, the last value below 20",
            "right": "`27`, the first value that is not below 20",
            "all": "`3`, `9` and `27`, each on a line",
            "never": "Nothing: the loop goes on and on, since `n` keeps growing",
        },
        correct="right",
        why={
            "right": "`n` becomes 3, 9 and 27; at 27 the condition `n < 20` is `False`, so the loop stops, and `print` shows 27. In this lesson, a loop like this one steers a heater until the room is warm enough.",
            "nine": "At 9 the condition `n < 20` is still `True`, so the loop goes one more round. What is `n` after that round? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
            "all": "`print(n)` is not indented, so it runs once, after the loop. What is `n` then? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
            "never": "The loop looks at `n < 20` before each round, and `n` grows past 20. When does the condition become `False`? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
        },
    )
    quick_while
    return (quick_while,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A thermostat keeps a room warm without knowing anything about rooms: it measures the temperature, compares it with the temperature you set, and turns the heater on or off. You steer a bike the same way, and so does your body when it keeps itself at 37 degrees. In the 1940s, scientists saw this one idea in machines, animals and people alike, and called its study cybernetics. It came just before AI, and its ideas returned in AI decades later: a neural network that learns by measuring how far its answer is from the right one, and an agent that learns from what the world sends back. In this lesson, you follow that line from the steam engine to the first robots, and you simulate a heater that steers itself.

    **An everyday example.** Under a shower, you turn the tap, wait, and feel that the water is too cold. You turn it a lot further: too hot. You turn it back a lot: too cold again. What do you have to do to stop swinging between the two?
    """)
    return


@app.cell(hide_code=True)
def predict_swing():
    guess_swing = L.guess(
        "swing",
        question="A heater measures the room at each step and adds 1.5 times the gap to the goal: a room at 15 degrees with a goal of 20 gets 1.5 × 5 = 7.5 degrees warmer. What happens to the temperature?",
        options={
            "stop": "It reaches 20 in one step, and stays there",
            "slow": "It climbs a little at each step, and never passes 20",
            "right": "It shoots past 20, comes back below it, and swings closer each time",
            "grows": "It swings past 20 and back, each time further, until the room is far too hot and too cold",
        },
        reveal="**It shoots past 20, and swings closer each time.** From 15 to 22.5, then 18.75, 20.625 and 19.6875: each time half as far from 20, on the other side. With a correction of more than twice the gap, each swing would be bigger than the last. Scientists described exactly that in 1943, and compared it with a hand that shakes more and more as it brings a glass of water to the mouth.",
    )
    guess_swing
    return (guess_swing,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Steering by measuring.** A machine can follow a fixed list of steps, as in the last lesson, or it can watch what happens and correct itself. The second needs **feedback**: information about the result of what a system did, sent back to it so that it can correct. A thermostat measures the temperature, compares it with its goal, and turns the heater on when the room is too cold. In the 19th century, steam engines had a centrifugal governor: two heavy balls that spin with the engine, fly outward when it runs too fast, and close the steam valve a little. In 1868, the Scottish physicist James Clerk Maxwell published a paper on such governors, with the mathematics of when they settle down and when they keep swinging.

        **Negative feedback.** The governor and the thermostat work against the gap: too fast means less steam, too cold means more heat. That is **negative feedback**: each correction makes the gap to the goal smaller. A heater that adds a share of the gap at each step closes the same share every time; that share is its **gain**. With a gain of 0.5 and a gap of 5 degrees, the gap becomes 2.5, then 1.25, then 0.625. The opposite is **positive feedback**: what comes back makes the change bigger, as a snowball rolling downhill picks up snow and gets bigger, so it picks up more.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Too strong a correction.** During the Second World War, the American mathematician Norbert Wiener worked with the engineer Julian Bigelow on aiming guns at planes: the gun must correct its aim from what it measures. With the physician Arturo Rosenblueth, they published *Behavior, Purpose and Teleology* in 1943, which says: "All purposeful behavior may be considered to require negative feed-back." It also says what happens when a correction is too strong: the system shoots past its goal, corrects back too far, and the swings grow until it misses. They compared it with patients with damage to the cerebellum, the part of the brain that helps control movement: when such a patient brings a glass of water to the mouth, the hand swings more and more, and the water spills. How far a system goes past its goal is its **overshoot**.

        **A science of steering.** In 1948, Wiener published the book *Cybernetics: Or Control and Communication in the Animal and the Machine*. The name comes from the Greek *kybernetes*, the one who steers a ship; in 1834, the French physicist André-Marie Ampère had used the word for the science of governing a country. **Cybernetics** is the study of control and communication in living things and machines through feedback. From 1946 to 1953, a series of meetings, the Macy conferences, brought mathematicians, engineers, biologists and psychologists together around it.

        **Machines that behave.** In 1948 and 1949, the neuroscientist William Grey Walter, in Bristol, built two robot tortoises, Elmer and Elsie. Each had two vacuum tubes for a brain, which Walter compared to two neurons, a light cell that turned to look around, and a touch sensor in its shell. A tortoise moved toward a light, but backed away from one that was too bright; when it bumped into something, it reversed and turned; and when its battery ran low, it found its way back to its hutch to recharge. Nobody had written out a plan for its path: the path came from feedback with the world around it.

        **And then AI.** In 1955, the young mathematician John McCarthy needed a name for a summer workshop, and called it artificial intelligence. Much later, McCarthy said in an interview that the workshop kept away from Wiener: McCarthy did not think Wiener would like its ideas. AI first went another way, with rules and symbols. But the ideas of cybernetics stayed: in control engineering, from thermostats to autopilots, in neural networks that learn by measuring how far their answer is from the right one and correcting a little, and in reinforcement learning, in which an agent learns from what comes back from the world.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **feedback** | | information about the result of what a system did, sent back to it so that it can correct | |
        | **negative feedback** | | feedback that works against the gap to the goal, so that each correction makes the gap smaller | |
        | **positive feedback** | | feedback that works with the change, so that the change gets bigger | |
        | **gain** | | how strongly a system corrects: the share of the gap it closes in one step | `gain` |
        | **overshoot** | | how far past its goal a system goes | |
        | **cybernetics** | sy-ber-NET-iks | the study of control and communication in living things and machines through feedback | |
        """),
        L.watch_out("In everyday language, positive feedback is praise and negative feedback is criticism. In cybernetics, the words say which way the correction works: negative feedback calms a system down, positive feedback makes it run away."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Simulating feedback in Python:

    1. Keep the state of the system in a name, such as `now` for the temperature.
    2. Measure the gap between the goal and the state.
    3. Correct: change the state by an amount that depends on the gap.
    4. Repeat with `while` until the state is close enough, with a limit on the number of rounds, in case it never gets there.
    5. Count or keep the rounds, and look at how the system behaves.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell simulates an old thermostat that can only turn the heater on or off. The room starts at 15 degrees, the goal is 20. In each minute, the heater adds 1.5 degrees when the room is below the goal; otherwise it is off, and the room loses 1 degree. The `while` loop runs ten minutes, and prints the minute and the temperature. Run the cell.
    """)
    return


@app.cell
def example_heater():
    now = 15
    goal = 20
    minute = 0
    while minute < 10:
        if now < goal:
            now = now + 1.5
        else:
            now = now - 1
        minute = minute + 1
        print(minute, now)
    return goal, minute, now


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The heater stays on until the room is at 21 degrees after four minutes; then the room cools to 20 and 19, the heater goes on again, and from there the temperature keeps swinging between 19 and 21. So an old thermostat clicks on and off all day. This is negative feedback too, but its correction is always the same size, however big the gap. In Exercise 1, the correction depends on the gap.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_steps():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A heater that steers itself

        `steps_to_goal(now, goal, gain)` simulates a heater with negative feedback. At each round of the `while` loop, it adds `gain` times the gap `goal - now` to the temperature `now`, and counts the round in `steps`. The loop stops when the room is at most 0.5 degrees below the goal, or after 100 steps, in case it never gets there. Replace the `...` with the correction.

        The check calls `steps_to_goal(15, 20, 0.5)`: from 15 degrees to 20, closing half the gap at each step. Then four more heaters, among them one with a `gain` of 0, which never heats.
        """),
        L.task("Add the correction to `now`: `gain` times the gap to the goal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steps():
    box_steps = L.code_box("steps", lines=7)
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
            "The correction is `gain` times the gap, and the gap is how far `now` is below `goal`: one subtracted from the other. The new `now` is the old `now` plus the correction.",
            "With a `gain` of 0.5 and the room at 15, the gap is 5 degrees, and the heater adds 2.5. Python multiplies before it subtracts, so put the gap between parentheses.",
            "`        now = now + gain * ___`",
        ],
        why="`now = now + gain * (goal - now)` adds the share `gain` of the gap. The gap then shrinks by the same share at every step: 5, 2.5, 1.25, 0.625 and 0.3125 degrees, so four steps with a `gain` of 0.5.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_over():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How far past the goal

        `overshoot(temps, goal)` gets a list of temperatures `temps` and the `goal`, and gives back the overshoot: how far the temperature goes past the goal at most. `most` starts at 0, the overshoot of a heater that never passes its goal. The `for` loop goes through each temperature `t`, and when `t` goes further past the goal than the overshoot so far, `most` becomes `t - goal`. Replace the `...` with that test.

        The check calls `overshoot(C.RINGING, 20)`: ten temperatures of a heater with a `gain` of 1.5 from 15 degrees, which begin with `[15, 22.5, 18.75, 20.625]`. Then `C.CALM`, with a `gain` of 0.5, `C.SPILLING`, with a `gain` of 2.2, and short lists of its own.
        """),
        L.task("Test whether temperature `t` goes further past the goal than `most`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_over():
    box_over = L.code_box("over", lines=7)
    box_over
    return (box_over,)


@app.cell(hide_code=True)
def check_over(box_over):
    result_over = L.check("over", box_over.value)
    result_over
    return (result_over,)


@app.cell(hide_code=True)
def hints_over():
    L.hints(
        "over",
        [
            "How far `t` is past the goal is `t - goal`. The test asks whether that distance is bigger than the overshoot so far.",
            "The overshoot so far is in `most`, and the comparison for bigger than is `>`. With `C.RINGING`, the second temperature, 22.5, is 2.5 past the goal and beats 0.",
            "`        if t - goal ___:`",
        ],
        why="`if t - goal > most:` is true when temperature `t` goes further past the goal than any temperature before it. `most` then becomes that distance, so after the loop it holds the largest one, and 0 when no temperature passed the goal.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_squeal():
    mo.md(r"""
    ### Exercise 3. A microphone that squeals

    Feedback without a goal.
    """)
    return


@app.cell(hide_code=True)
def choice_squeal_cell():
    choice_squeal = L.choice(
        "squeal",
        question="A microphone stands close to the speaker it plays through. A small sound comes out of the speaker, goes into the microphone and out of the speaker again, louder each round, until it squeals. What is this?",
        options={
            "negative": "Negative feedback: what comes back makes the sound smaller",
            "right": "Positive feedback: what comes back makes the change bigger",
            "none": "No feedback, since nothing here has a goal",
            "slow": "A heater with a small gain, since it takes a few rounds before the squeal is loud enough to hear",
        },
        correct="right",
        why={
            "right": "Each round, the sound that comes back adds to the sound, so the change grows: positive feedback. Moving the microphone away or turning the volume down makes each round weaker, and the squeal stops.",
            "negative": "Negative feedback makes the gap smaller each round, as a thermostat does. Does the squeal get smaller or louder?",
            "none": "Nothing here has a goal, but the sound does come back into the microphone. Does what comes back make the sound bigger or smaller?",
            "slow": "A heater with a small gain closes its gap slowly, but the gap still shrinks. Does the squeal shrink?",
        },
    )
    choice_squeal
    return (choice_squeal,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Thinking machines before computers: from syllogisms to the decision problem](/course/open/hist-before-computers?lang=en), machines followed rules, step by step. Cybernetics added a second idea: measure the result, compare it with the goal, and correct. Your `while` loops from [Repeating until something happens: while](/course/open/py-while?lang=en) did exactly that in this lesson: a heater that reaches its goal, and heaters that shoot past it when they correct too strongly. In the next lesson, *The golden years: LISP, microworlds and SHRDLU*, you follow the road AI took first after 1956: programs that reason with symbols and rules.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_squeal, result_over, result_steps):
    L.wrap_up(result_steps, result_over, choice_squeal)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
