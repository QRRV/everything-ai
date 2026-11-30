# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-experiments. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-experiments", "en")
    C = L.checks   # the course's rotation_times and best_speed, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Three levels of explanation: Marr](/course/open/cog-marr-levels?lang=en), and one about [Fitting a line by hand](/course/open/ml-fit-by-hand?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_marr():
    quick_marr = L.choice(
        "quick-marr",
        question="A psychologist wants to know which steps a mind takes to compare two shapes. At which of Marr's levels is that question?",
        options={
            "theory": "At the computational level",
            "right": "At the algorithmic level, of representation and steps",
            "hardware": "At the implementation level",
            "none": "At none of them, since the steps of a mind can only be seen in a machine that someone built and can open",
        },
        correct="right",
        why={
            "right": "Right: which steps, in which representation, is the middle level. In this lesson, you see how a stopwatch gives a clue about those steps.",
            "theory": "The computational level asks what is computed and why, not which steps. Which level asks how? See [Three levels of explanation: Marr](/course/open/cog-marr-levels?lang=en).",
            "hardware": "The implementation level asks what the steps run in, such as neurons. Which level asks for the steps themselves? See [Three levels of explanation: Marr](/course/open/cog-marr-levels?lang=en).",
            "none": "Marr's levels apply to any system that processes information, a mind too. Which level asks for the steps? See [Three levels of explanation: Marr](/course/open/cog-marr-levels?lang=en).",
        },
    )
    quick_marr
    return (quick_marr,)


@app.cell(hide_code=True)
def quick_check_fit():
    quick_fit = L.choice(
        "quick-fit",
        question="You fit a line by hand and try five values for one parameter. Which value do you keep?",
        options={
            "first": "The first one you tried",
            "largest": "The largest one",
            "right": "The one with the lowest loss",
            "highest": "The one with the highest loss, since a high loss shows that the line has taken the most from the examples",
        },
        correct="right",
        why={
            "right": "Right: the lowest loss gives the line that fits the examples best. In this lesson, you fit a line through reaction times.",
            "first": "Where you start does not matter; what matters is how well the line fits. Which number tells you that? See [Fitting a line by hand](/course/open/ml-fit-by-hand?lang=en).",
            "largest": "A larger value is not a better one; the line can overshoot. Which number tells you how well the line fits? See [Fitting a line by hand](/course/open/ml-fit-by-hand?lang=en).",
            "highest": "A high loss means the line lies far from the examples. Which loss do you look for? See [Fitting a line by hand](/course/open/ml-fit-by-hand?lang=en).",
        },
    )
    quick_fit
    return (quick_fit,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Nobody can look into a mind and watch a thought. Still, psychologists have found out a lot about the steps a mind takes, with little more than a stopwatch: how long a task takes says something about how much work it needs. Brain scans add where and when the brain is active. AI research borrows both ways of looking: it measures what a model does from outside, and it looks inside while the model works. In this lesson, you meet a classic experiment, Shepard and Metzler's, with drawings turned in the head, you fit a line through reaction times, and you compare EEG, MEG and fMRI.

    **An everyday example.** Hold a map upside down, and before you can say whether to go left or right, you turn the map, or you turn it in your head. The second way leaves nothing to see. A stopwatch can still pick it up.
    """)
    return


@app.cell(hide_code=True)
def predict_line():
    guess_line = L.guess(
        "line",
        question="Shepard and Metzler showed people two drawings of an object made of cubes, the second turned by an angle from 0 to 180 degrees, and timed how long it took to say \"the same\". How does that time change with the angle?",
        options={
            "flat": "It stays the same: the same object is seen at once",
            "right": "It grows in a straight line with the angle",
            "jump": "It is short up to 90 degrees, and then jumps up",
            "back": "It grows at first, and then drops again toward 180 degrees, since an object turned all the way round is easier to see than one turned halfway",
        },
        reveal="**It grows in a straight line.** Shepard and Metzler: \"reaction time is a strikingly linear function of the angular difference between the two three-dimensional objects portrayed.\" It went from about 1 second at 0 degrees to 4 to 6 seconds at 180 degrees.",
    )
    guess_line
    return (guess_line,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Behavior as a window.** A thought cannot be watched. What a psychologist can measure is behavior: what people answer, how often they are wrong, and how long they take. That last number, the **reaction time**, runs from the moment something is shown until the answer. A task that needs more steps in the mind should take longer, so reaction times give a clue about the algorithm of a mind: the middle of Marr's three levels.

        **Mental rotation.** In 1971, Roger Shepard and Jacqueline Metzler published an experiment in the journal Science. Each of "eight adult subjects was presented with 1600 pairs of perspective line drawings" of objects that each "consisted of ten solid cubes attached face-to-face to form a rigid armlike structure with exactly three right-angled "elbows"." In half of the pairs, the second drawing showed the same object, turned by one of ten angles from 0 to 180 degrees; in the other half, a different object: a mirror image, turned too. The subjects pulled a lever on the right as soon as they saw the same object, and one on the left for a different one. "On the average only 3.2 percent of the responses were incorrect." The result: "reaction time is a strikingly linear function of the angular difference between the two three-dimensional objects portrayed." About 1 second at 0 degrees, and from 4 to 6 seconds at 180 degrees, depending on the person. A turn in depth took no longer than a turn in the flat plane of the drawing. And all subjects said "that to make the required comparison they first had to imagine one object as rotated into the same orientation as the other". That is **mental rotation**. The Stanford Encyclopedia of Philosophy puts it this way: "It was as if the subjects were rotating their mental image at a steady rate."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **A line through the times.** A straight line has two numbers: where it starts, and how steeply it rises. Here, the start is the time at 0 degrees: seeing both drawings, comparing them and pulling the lever. The rise is the turning. At a speed of 60 degrees per second, each degree adds a sixtieth of a second, so the time is the start plus the angle divided by the speed. Shepard and Metzler put the average rate at roughly 60 degrees per second. Which start and which speed fit one person best? That is fitting a line by hand: try values, and keep the one with the lowest loss.

        **What the line does not prove.** The line fits the picture of an image that turns at a steady rate, but it does not prove it. Just and Carpenter argued "that the linear increase in reaction time arose not from the inner rotation of an image", but from a need to make more eye movements. Both explanations predict the same straight line, so reaction times alone cannot choose between them. To get closer, psychologists also look at the brain itself, at the implementation level.

        **Looking at the brain.** In 1924, Hans Berger recorded the electrical activity of a human brain, and in 1929 Berger published the method in a paper titled "Über das Elektrenkephalogramm des Menschen": the **EEG**, which measures that activity with electrodes on the scalp. EEG is "sensitive to millisecond changes in neural processing", but "EEG has poor spatial resolution, limited by the number of electrodes employed". MEG picks up the "weak magnetic fields that occur as the result of brain activity": several tens to hundreds of femtotesla, while the Earth's own field is about 50 microtesla, so the scanner sits in a magnetically shielded room. "Like EEG and in contrast to fMRI, MEG excels at temporal resolution." **fMRI** follows the blood: an MRI scanner measures the "blood-oxygen-level dependent (BOLD) signal". It is sharp about where, "often at the millimeter scale", but late: "The first BOLD fluctuation occurs roughly 2–3 seconds after the onset of the neural activity", and it rises "to a peak after 4–6 seconds". So EEG and MEG are sharp about when and vague about where, and fMRI is the other way round: each trades one for the other.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **reaction time** | ree-AK-shun TYME | the time from the moment something is shown until the answer, such as a key press; in psychology, a clue to how much work a task takes in the mind | `times` |
        | **mental rotation** | MEN-tul roh-TAY-shun | turning a picture of an object in your head; in the experiment of Shepard and Metzler (1971), the time to see that two drawings show the same object grew in a straight line with the angle between them | `rotation_times` |
        | **EEG** | ee-ee-JEE | measuring the electrical activity of the brain with electrodes on the scalp; fast enough to follow changes within milliseconds, but vague about where in the brain they come from | — |
        | **fMRI** | ef-em-ar-EYE | measuring where the brain is active with an MRI scanner that follows the oxygen in the blood; precise about where, often to a millimeter, but slow about when, since the signal rises seconds after the activity | — |
        """),
        L.watch_out("A reaction time measures the whole path from seeing to answering. Only a difference between two conditions, such as two angles, points at the step in between."),
        L.watch_out("A brain scan shows where or when activity changes, not what the activity means. Which step of the algorithm it belongs to is still an explanation that someone has to give and test."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To learn about the steps of a mind from reaction times:

    1. Choose a task in which the number of steps should grow with something you can set, such as the angle.
    2. Time many answers at each setting, and take the average.
    3. Fit a line through the averages, the start plus the angle divided by the speed, with the lowest loss.
    4. Read the line: the start is the time for everything but the turning, and the speed says how fast the turning goes.
    5. Ask which other explanation predicts the same line, and which measurement could tell the two apart.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 4 of the recipe for one person who needs 1.0 second at 0 degrees and 4.0 seconds at 180 degrees: the difference is the turning, and 180 degrees divided by the turning time gives the speed. With that speed, the last line predicts the time at 90 degrees. Run the cell.
    """)
    return


@app.cell
def example_speed():
    time_0 = 1.0
    time_180 = 4.0
    turning = time_180 - time_0
    speed = 180 / turning
    print(turning)
    print(speed)
    print(time_0 + 90 / speed)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    3.0, 60.0 and 2.5: three seconds of turning for 180 degrees is 60 degrees per second, and at 90 degrees, halfway, the line predicts halfway between 1 and 4 seconds. A person who needs 6 seconds at 180 degrees turns at 180 / 5 = 36 degrees per second. In Exercise 1, you write the line for every angle at once.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rotation():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The line of a mind

        `rotation_times(angles, start, speed)` gives back the reaction time the line predicts for each angle in the list `angles`. `start` is the time at 0 degrees in seconds, and `speed` the speed of the turning in degrees per second. The list `times` begins empty, the `for` loop goes over every `angle`, and `times.append(...)` adds the time for that angle; `return times` gives the list back. Replace the `...` with the time for one `angle`: the start, plus the time the turning takes.

        The check calls `rotation_times([0, 60, 120, 180], 1, 60)`, which should give `[1.0, 2.0, 3.0, 4.0]`, and `rotation_times([0, 90, 180], 0.5, 60)`, which should give `[0.5, 2.0, 3.5]`. Then other angles, starts and speeds. The picture draws your line for a start of 1 second and a speed of 50 degrees per second over the reaction times of one made-up person.
        """),
        L.task("Give for each angle the start plus the time the turning takes."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rotation():
    box_rotation = L.code_box("rotation", lines=6)
    box_rotation
    return (box_rotation,)


@app.cell(hide_code=True)
def check_rotation(box_rotation):
    result_rotation = L.check("rotation", box_rotation.value)
    result_rotation
    return (result_rotation,)


@app.cell(hide_code=True)
def hints_rotation():
    L.hints(
        "rotation",
        [
            "`times.append` adds one time for each `angle`. That time is `start`, plus the turning: an `angle` in degrees takes `angle` divided by `speed` seconds. How do you write that sum in Python?",
            "Check by hand for 120 degrees with a start of 1 and a speed of 60: the turning takes 120 / 60 = 2 seconds, and with the start, that gives 3.0.",
            "`        times.append(___)`",
        ],
        why="`start + angle / speed` is the line of the lesson: the time without turning, plus the degrees divided by the degrees per second. Python divides before it adds, so no parentheses are needed.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_speed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The speed that fits best

        `best_speed(speeds, angles, times, start)` tries every speed in the list `speeds` and gives back the one whose line lies closest to the reaction times `times` at the angles `angles`, with a fixed `start`: fitting a line by hand, with Python doing the trying. `import numpy as np` brings in `numpy` as `np`, and the first two lines in the function make arrays of `angles` and `times` with `np.array`. The list `losses` begins empty, and the `for` loop goes over every `speed`. `residuals` holds, for each angle, how far the measured time lies from the line; `losses.append((residuals ** 2).mean())` adds the mean squared error of that speed. After the loop, `losses` becomes an array, and `speeds[losses.argmin()]` gives back the speed with the lowest loss. Replace the `...` with the residuals: the times minus the line at this speed.

        The check calls `best_speed` with the speeds 30, 40, 50, 60, 70 and 80, the ten angles and times of the made-up person from Exercise 1, and a start of 1: that should give `50`. A second call, with three angles, should give `60`. Then other people with other starts. The picture shows the loss of each speed, and draws the line of the speed your function picks, with its residuals.
        """),
        L.task("Make residuals the times minus the line at this speed."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speed():
    box_speed = L.code_box("speed", lines=13)
    box_speed
    return (box_speed,)


@app.cell(hide_code=True)
def check_speed(box_speed):
    result_speed = L.check("speed", box_speed.value)
    result_speed
    return (result_speed,)


@app.cell(hide_code=True)
def hints_speed():
    L.hints(
        "speed",
        [
            "`residuals` is the measured `times` minus what the line predicts. The line at this `speed` is `start` plus `angles` divided by `speed`; since `angles` and `times` are arrays, numpy works this out for every angle at once. What do you subtract from what?",
            "Check by hand for the angle 180, a measured time of 4.5 seconds, a start of 1 and a speed of 50: the line gives 1 + 180 / 50 = 4.6, so the residual is 4.5 − 4.6 = −0.1.",
            "`        residuals = ___`",
        ],
        why="`times - (start + angles / speed)` is the residual of every angle at once: what was measured, minus what the line predicts. The parentheses matter: without them, the angles would be added to the residual instead of subtracted.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_method():
    mo.md(r"""
    ### Exercise 3. When, or where?

    Each way of measuring is sharp about one thing. Which one fits this question?
    """)
    return


@app.cell(hide_code=True)
def choice_method_cell():
    choice_method = L.choice(
        "method",
        question="A researcher wants to know at which moment, to within a hundredth of a second, the brain starts to respond to a picture. Which measurement fits?",
        options={
            "fmri": "fMRI, since it shows the brain sharpest",
            "rt": "A reaction time, measured in milliseconds too",
            "right": "EEG or MEG, which follow changes within milliseconds",
            "any": "Any of the three, since every brain scan picks up the same activity of the same neurons at the same moment, only with other machines",
        },
        correct="right",
        why={
            "right": "Right: EEG and MEG pick up the electrical activity of the brain, and its magnetic fields, within milliseconds. fMRI would say where, but its signal comes seconds later.",
            "fmri": "fMRI is sharp about where, but its signal rises 2 to 3 seconds after the activity. Which measurement is sharp about when?",
            "rt": "A reaction time measures when the answer comes, with everything between the picture and the lever in it. Which measurement looks at the brain itself within milliseconds?",
            "any": "EEG and MEG pick up the brain's own electrical activity and magnetic fields; fMRI follows the blood, which comes seconds later. Which one is sharp about when?",
        },
    )
    choice_method
    return (choice_method,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Three levels of explanation: Marr](/course/open/cog-marr-levels?lang=en), you met three levels of explanation; here, reaction times gave a clue about the middle level, the steps of a mind, and brain scans looked at the bottom level. With [Fitting a line by hand](/course/open/ml-fit-by-hand?lang=en), you fitted a line through house prices; here, your `rotation_times` and `best_speed` fitted one through reaction times, and its speed says how fast one person turns a picture in the head. In *Heuristics and biases*, you see what such experiments found about how people judge and decide: shortcuts that usually work, and fail in ways you can predict.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_method, result_rotation, result_speed):
    L.wrap_up(result_rotation, result_speed, choice_method)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
