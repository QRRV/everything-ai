# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-ironies-of-automation. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-ironies-of-automation", "en")
    C = L.checks   # left_over and in_time, the made-up tasks and takeover times, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Levels of automation, and why one axis is not enough](/course/open/hai-levels-of-automation?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_veto():
    quick_veto = L.choice(
        "quick-veto",
        question="An AI system works at level 6. It suggests blocking a payment, and the analyst does not look at the suggestion in time. What happens to the payment?",
        options={
            "consent": "It goes through, since at level 6 nothing happens without the approval of the analyst",
            "right": "It is blocked, since nobody objected in time",
            "wait": "It waits until the analyst looks",
            "again": "The system asks again",
        },
        correct="right",
        why={
            "right": "Right: at level 6, the system acts unless a person objects in time, so a suggestion that nobody looks at goes ahead. In this lesson, the question is what that does to the person who is supposed to look: can anyone watch every suggestion, all day?",
            "consent": "Nothing happens without approval at level 5. What happens at level 6 to a suggestion that nobody looks at in time? See [Levels of automation, and why one axis is not enough](/course/open/hai-levels-of-automation?lang=en).",
            "wait": "At level 6, the analyst gets a restricted time to object. What happens when that time is over? See [Levels of automation, and why one axis is not enough](/course/open/hai-levels-of-automation?lang=en).",
            "again": "At level 6, the system suggests once and acts when nobody objects in time. What does it do with the payment? See [Levels of automation, and why one axis is not enough](/course/open/hai-levels-of-automation?lang=en).",
        },
    )
    quick_veto
    return (quick_veto,)


@app.cell(hide_code=True)
def quick_check_axes():
    quick_axes = L.choice(
        "quick-axes",
        question="On the two axes of Shneiderman, where does a well-designed elevator sit?",
        options={
            "airbag": "High in automation and low in human control, like an airbag that goes off by itself",
            "right": "High in automation and high in human control",
            "clock": "Low on both",
            "bicycle": "Low in automation and high in human control",
        },
        correct="right",
        why={
            "right": "Right: the elevator does most of the work, and you can still hold the doors, choose a floor or sound the alarm. In this lesson, you see that much automation does not make the part of the person smaller: it can make it harder. What is left for you to do when the elevator gets stuck?",
            "airbag": "An airbag acts by itself, with no say for the person. What can you still do in an elevator? See [Levels of automation, and why one axis is not enough](/course/open/hai-levels-of-automation?lang=en).",
            "clock": "A clock does little and lets you do little. How much does an elevator do by itself, and how much can you still decide? See [Levels of automation, and why one axis is not enough](/course/open/hai-levels-of-automation?lang=en).",
            "bicycle": "On a bicycle, you do the work yourself. Who closes the doors and chooses the speed in an elevator? See [Levels of automation, and why one axis is not enough](/course/open/hai-levels-of-automation?lang=en).",
        },
    )
    quick_axes
    return (quick_axes,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    More and more systems do a task by themselves and leave a person to watch: a car that drives itself on the highway, a system that writes code for a developer to approve, a system that flags payments. The idea is that the person has less to do and makes fewer mistakes. Lisanne Bainbridge (1983) argued in a short paper that automation may "expand rather than eliminate problems with the human operator", and called these the ironies of automation. In [Levels of automation, and why one axis is not enough](/course/open/hai-levels-of-automation?lang=en), you chose how much a system does by itself. Here, the question is what that choice leaves to the person who watches it.

    **An everyday example.** You drive to the house of a friend a dozen times with a navigation app, and the app tells you every turn. Then the app stops halfway, and you notice that you do not know the way, nor even where you are: you never had to keep track. The app did the easy part, every day; the hard part, finding the way without it, is left to you, on the one day it fails.
    """)
    return


@app.cell(hide_code=True)
def predict_takeover():
    guess_takeover = L.guess(
        "takeover",
        question="Alexander Eriksson and Neville Stanton (2017) had 26 drivers ride in a driving simulator at 70 mph while the car drove itself. At random moments, the car asked the driver to take back control, with no emergency and no hurry. How long did the drivers need? Answer before you read on.",
        options={
            "fast": "Between 1 and 3 seconds, all of them",
            "seven": "All of them in less than 7 seconds, even while reading a newspaper",
            "right": "Between 1.9 and 25.7 seconds, depending on the driver",
            "minute": "More than a minute each",
        },
        reveal="**Between 1.9 and 25.7 seconds.** \"Such a large range reflects a variety of driver behavior and environmental conditions,\" Eriksson said in a press release. Drivers who were reading a newspaper responded more slowly, and with a larger spread, than drivers who watched the road. A lead time that is too short, such as seven seconds, \"could prevent drivers from responding optimally\", and the focus \"shouldn't just be on the average time\" but \"rather on the range of resumption times\".",
    )
    guess_takeover
    return (guess_takeover,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Ironies.** Bainbridge gives a definition of irony: a "combination of circumstances, the result of which is the direct opposite of what might be expected". Automation is expected to take work away from people. Yet Bainbridge points to "the irony that the more advanced a control system is, so the more crucial may be the contribution of the human operator". Designers automate what they can, and leave the person "the tasks which the designer cannot think how to automate", which can be "an arbitrary collection of tasks". The easy, everyday tasks go to the system; the rare and hard ones stay with the person, who now does them less often, as in *Losing a skill to the machine*. These are the **ironies of automation**: the ways in which automating a task makes the remaining work of people more important and harder instead of easier, such as watching a system for hours and taking over in seconds when it fails.

        **Out of the loop.** Watching is a job in itself, and a hard one. Bainbridge writes that it is "impossible for even a highly motivated human being to maintain effective visual attention" to a source on which very little happens "for more than about half an hour". And a person cannot check in real time whether a computer follows its rules: "The human monitor has been given an impossible task." A person who only watches loses track of what is going on, too. In plants that people ran by hand, "Manual operators may come into the control room quarter to half an hour before they are due to take over control." Nadine Sarter and David Woods (1993) write that automation "may remove the pilot from the loop decreasing system awareness". That is being **out of the loop**: the state of a person who no longer takes part in a task that a system does by itself, and so loses track of what is going on and the skill to do it, which makes taking over slow and error-prone.

        **Modes.** Many automated systems have modes: the same button or the same input does something different in each mode. The system can change its mode by itself: "Automatic mode changes can occur automatically when a target value is reached", Sarter and Woods write, such as when a plane levels off at a set altitude. Anthony Andre and Asaf Degani (1997) describe an incident with a car in which "there was no indication in this type of car that the cruise control was on and engaged". In a survey of Boeing 757 pilots by Earl Wiener (1989), as Sarter and Woods sum it up, about 55% of the pilots said "they are still being surprised by the automation", and about 20% did not understand all of its modes. A person who is out of the loop, and does not know the mode, cannot tell what the system will do next.

        **Taking over.** Some cars can drive by themselves on the highway, and hand control back to the driver at a situation they cannot handle, such as the end of the highway. The car then sends a **takeover request**: a signal from an automated system, such as a car that drives itself, that a person must take back control within a set time. That set time is the lead time. In it, a driver who was out of the loop has to see what is going on, find out the mode and act. In the conclusion, Bainbridge comes back to this: "humans working without time-pressure can be impressive problem solvers", but they are "less effective when under time pressure".

        The picture shows what is left to the person, and a takeover request.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        On top, the system takes the easy tasks, and the person keeps the hardest. Below, the drivers of Eriksson and Stanton needed between 1.9 and 25.7 seconds, and a lead time of 7 seconds leaves some of them too late.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **ironies of automation** | EYE-ruh-neez uv aw-tuh-MAY-shun | the ways in which automating a task makes the remaining work of people more important and harder instead of easier, such as watching a system for hours and taking over in seconds when it fails | `left_over` |
        | **out of the loop** | OWT uv thuh LOOP | the state of a person who no longer takes part in a task that a system does by itself, and so loses track of what is going on and the skill to do it, which makes taking over slow and error-prone | `times` |
        | **takeover request** | TAYK-oh-ver ri-KWEST | a signal from an automated system, such as a car that drives itself, that a person must take back control within a set time | `in_time`, `lead` |
        """),
        L.watch_out("The 20 tasks with their difficulty and the takeover times of the 26 drivers are made up by the course; only the shortest and the longest time, 1.9 and 25.7 seconds, are those of Eriksson and Stanton (2017). A real task does not have a single number for its difficulty."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To keep the person able to take over:

    1. List the tasks the system leaves to people, and ask which of them are rare and hard.
    2. Let people practice those tasks: one remedy of Bainbridge is to "allow the operator to use hands-on control for a short period in each shift", and another is practice in a simulator.
    3. Show what the system does and in which mode, and make every change of mode clear.
    4. Set the lead time of a takeover request for the slow end of the range of people, not for the average.
    5. Count, as in the exercises: what is left to people, and who is in time.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Eriksson and Stanton found a wide range of takeover times. Take five made-up drivers: `times` holds the seconds each driver needs to take over. `times.mean()` gives the average, and `times > times.mean()` gives a `True` for each driver who needs longer than that. Run the cell.
    """)
    return


@app.cell
def example_takeover():
    import numpy as np

    times = np.array([2.1, 3.4, 2.8, 15.0, 4.2])
    print(times.mean())
    print(times > times.mean())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The average is 5.5 seconds, and 1 of the 5 drivers needs 15.0 seconds. A lead time of 5.5 seconds, the average, leaves that driver too late. In Exercise 1, you work out what a system leaves to the person, with a comparison like this one. In Exercise 2, you work out which share of the drivers takes over in time.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_left_over():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. What is left to the person

        `left_over(difficulty, limit)` gives the mean difficulty of the tasks that a system leaves to the person. `difficulty` holds a number for each task, from easy to hard, in any order; the system does every task up to `limit`, the limit included, and leaves the harder ones. After `import numpy as np`, `np.array` turns `difficulty` into the array `d`. Replace the `...`.

        The check calls `left_over([1, 2, 3, 4, 5, 6], 3)`, which should give `5.0`: the system does the tasks 1, 2 and 3, and the person gets 4, 5 and 6. Then `left_over([1, 2, 3, 4], 1)`, which should give `3.0`, and `left_over([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 7)`, which should give `9.0`. Then cases with the tasks in another order.
        """),
        L.task("Give the mean difficulty of the tasks harder than `limit`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_left_over():
    box_left_over = L.code_box("left_over", lines=7)
    box_left_over
    return (box_left_over,)


@app.cell(hide_code=True)
def check_left_over(box_left_over):
    result_left_over = L.check("left_over", box_left_over.value)
    result_left_over
    return (result_left_over,)


@app.cell(hide_code=True)
def hints_left_over():
    L.hints(
        "left_over",
        [
            "`d` holds the difficulty of each task, and `limit` the hardest task the system does itself. Which comparison gives a `True` for each task the system leaves, how do you keep only those values of `d`, and which method gives their average: `.sum()` or `.mean()`?",
            "Check by hand with `left_over([3, 8, 5, 9], 5)`: the system does the tasks 3 and 5, the 5 included, and the person gets 8 and 9. So the check expects `8.5`.",
            "`    return ___`",
        ],
        why="`d > limit` gives a `True` for each task harder than `limit`, `d[d > limit]` keeps those tasks, and `.mean()` gives their average. `np.mean(d[d > limit])` gives the same. `d[limit:]` skips the first `limit` tasks, and those are the easy ones only when the tasks are in order of difficulty, as in the first cases of the check.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_in_time():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. In time for a takeover request

        `in_time(times, lead)` gives the share of drivers who take back control in time. `times` holds the takeover time of each driver in seconds, and `lead` is the lead time: a driver who needs at most `lead` seconds, the lead time itself included, is in time. After `import numpy as np`, `np.array` turns `times` into the array `t`. Replace the `...`.

        The check calls `in_time([2.0, 3.5, 9.0, 4.0], 5)`, which should give `0.75`: 3 of the 4 drivers are in time. Then `in_time([1.9, 25.7], 7)`, which should give `0.5`, with the shortest and the longest time of Eriksson and Stanton, and `in_time([3.1, 6.4, 7.7, 12.5, 2.6], 10)`, which should give `0.8`. Then more cases.
        """),
        L.task("Give the share of drivers whose takeover time is at most `lead`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_in_time():
    box_in_time = L.code_box("in_time", lines=7)
    box_in_time
    return (box_in_time,)


@app.cell(hide_code=True)
def check_in_time(box_in_time):
    result_in_time = L.check("in_time", box_in_time.value)
    result_in_time
    return (result_in_time,)


@app.cell(hide_code=True)
def hints_in_time():
    L.hints(
        "in_time",
        [
            "`t` holds the takeover time of each driver, and `lead` the lead time. Which comparison gives a `True` for each driver in time, the lead time included, and which of `.sum()` and `.mean()` turns those into a share between 0 and 1?",
            "Check by hand with `in_time([7.0, 3.0, 9.5, 5.2], 7)`: the drivers with 7.0, 3.0 and 5.2 seconds are in time, the 7.0 included, and the driver with 9.5 seconds is too late. So the check expects `0.75`.",
            "`    return ___`",
        ],
        why="`t <= lead` gives a `True` for each driver in time, and `.mean()` counts each `True` as 1 and each `False` as 0, so it gives the share. `np.mean(t <= lead)` and `(t <= lead).sum() / len(t)` give the same. With `<` in place of `<=`, a driver who takes exactly the lead time counts as too late.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A plan for the car maker

    Use what the pictures of Exercises 1 and 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="A car maker builds a car that drives itself on the highway and sends a takeover request when it cannot go on. Which plan takes the ironies of automation into account best?",
        options={
            "reliable": "Make the car so reliable that it hardly ever asks, so that drivers rarely have to take over",
            "watch": "Ask drivers to watch the road for the whole trip, so that they are always ready",
            "right": "A lead time for the slow drivers too, a clear sign of the mode, and regular driving by hand",
            "average": "Set the lead time to the average takeover time of drivers in a test, which is fair to the typical driver",
        },
        correct="right",
        why={
            "right": "Right: in the picture of Exercise 2, a lead time of 7 seconds left 9 of the 26 drivers too late, and only 26 seconds was enough for all of them. A clear sign of the mode helps a driver who was out of the loop, and driving by hand keeps the skill, as Bainbridge suggests. What should the car do when a driver still does not take over?",
            "reliable": "In the picture of Exercise 1, the more the system could do, the fewer and the harder the tasks left to the person. What happens to a driver who takes over once a year, on the hardest day?",
            "watch": "Bainbridge writes that nobody keeps effective visual attention on a source on which very little happens for more than about half an hour. How long is a trip on the highway?",
            "average": "In the picture of Exercise 2, a lead time at the average, 7.6 seconds, left 9 of the 26 drivers too late. Who is the takeover request for: the average driver, or every driver?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Levels of automation, and why one axis is not enough](/course/open/hai-levels-of-automation?lang=en), you chose how much a system does by itself. Here, you saw what that leaves to the person: the rare and hard tasks, watching for hours, modes that change by themselves, and taking over in seconds. These are the ironies of automation of Bainbridge (1983): the more a system does, the more the remaining work of people matters, and the harder it gets. In Exercise 1, the tasks of the person got fewer and harder as the system could do more; in Exercise 2, a lead time at the average left 9 of the 26 drivers too late. In *Losing a skill to the machine*, you saw how a skill fades when a system does the work. In *In, on or out of the loop*, you look at where a person can stand around a system, and what the person needs there to act.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_in_time, result_left_over):
    L.wrap_up(result_left_over, result_in_time, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
