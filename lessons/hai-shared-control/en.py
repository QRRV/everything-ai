# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-shared-control. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-shared-control", "en")
    C = L.checks   # blend and steer, the made-up drive, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_kind():
    quick_kind = L.choice(
        "quick-kind",
        question="A team of a person and an AI gets 15 of 20 mails right. The AI alone gets 16 right, and the person alone 13. What does the team show?",
        options={
            "synergy": "Synergy",
            "right": "Augmentation",
            "neither": "Neither of the two",
            "both": "Synergy, since the team gets more right than the person, and that is all synergy asks",
        },
        correct="right",
        why={
            "right": "Right: the team beats the person, not the AI, and that is augmentation. In this lesson, a person and a system do not take turns with whole answers: they act on the same thing at once.",
            "synergy": "Synergy asks more: the team has to beat both of its members, and the AI alone gets 16. Which of the two does the team beat? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
            "neither": "The team does beat one of the two: 15 is more than the person's 13. What is it called when a team only beats the person? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
            "both": "Beating the person is augmentation; synergy means beating the AI too, and the AI alone gets 16. Which word is left? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
        },
    )
    quick_kind
    return (quick_kind,)


@app.cell(hide_code=True)
def quick_check_trust():
    quick_trust = L.choice(
        "quick-trust",
        question="In that lesson, a made-up team took the AI's answer when the AI was sure enough, and the person's answer otherwise. Why did that team beat both of them alone?",
        options={
            "right": "The AI was mostly wrong where it was unsure",
            "more": "The AI got more right than the person",
            "always": "The team always followed the AI",
            "explain": "The AI explained each answer, and explanations make people accept the right answers and turn down the wrong ones",
        },
        correct="right",
        why={
            "right": "Right: the confidence of the AI pointed at its mistakes, so the team knew whom to trust when. In this lesson, a person and a system steer at once, and a limit decides who can take over.",
            "more": "The AI got 14 right and the person 13, but a better member alone does not make a team beat both. What did the confidence of the AI tell the team? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
            "always": "A team that always follows the AI gets exactly what the AI gets, 14 of 20. When did the team follow the person? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
            "explain": "In the study of Bansal and others (2021), explanations made people accept the AI's advice whether it was right or not. What did the made-up team go by instead? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
        },
    )
    quick_trust
    return (quick_trust,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    You steer a car, and the car steers too. Since 7 July 2024, every new car and van registered in the EU must have an emergency lane-keeping system: a system that "assists the driver in keeping a safe position of the vehicle with respect to the lane or road boundary" (Regulation (EU) 2019/2144, as it stood on 1 December 2026; cars with hydraulic power steering follow later dates). When the car drifts toward the line, the wheel turns back by itself. You and the system act on the same wheel at the same moment. As long as you want the same, you hardly notice it; when you want something else, such as steering around an obstacle, it can feel like a fight. In this lesson, you mix how a person and a system steer, on one made-up drive with a tired person and an obstacle, and you find out who should be able to override whom.

    **An everyday example.** Two people carry a table through a door. Both push and pull at the same time, and each feels what the other does. As long as they want the same, it goes smoothly; when one turns left and the other right, the table hits the door frame.
    """)
    return


@app.cell(hide_code=True)
def predict_split():
    guess_split = L.guess(
        "split",
        question="A robot wheelchair and its user both see a pole straight ahead. The user steers 10 to the left to pass it there, and the system of the wheelchair steers 10 to the right to pass it on the other side. The wheelchair mixes the two, half and half. What does it do? Answer before you read on.",
        options={
            "left": "It passes the pole on the left",
            "other": "It passes the pole on the right",
            "right": "It rolls straight at the pole",
            "stop": "It stops, since a mix of two commands that point in opposite directions tells the system to wait for the user",
        },
        reveal="**Straight at the pole.** Half of 10 plus half of −10 is 0: two safe plans, mixed, give a third plan that is not safe. In 2015, Pete Trautman put it like this: \"the weighted average of two safe trajectories can be averaged into an unsafe trajectory.\" In 2016, Trautman drew the picture: the plan of the operator on the left, the plan of the system on the right, and their mix in the middle, \"resulting in an operator-disagreeable solution and a possible collision.\" Mixing works when the two roughly agree; when they do not, someone has to decide.",
    )
    guess_split
    return (guess_split,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Steering at once.** In [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en), a team took either the AI's answer or the person's, mail by mail. Often, the two do not take turns: a lane-keeping system steers while you steer. That is called **shared control**: control over a task that is divided between a person and an AI system at the same moment, such as a car that corrects the steering while the driver steers.

        **Feeling the system.** At TU Delft, David Abbink and Mark Mulder study shared control through the steering wheel itself: the person and the support system both "exert forces on a control interface", so the driver feels what the system does. In their words, the driver "is not only aware of the system's actions, but can also choose to overrule the system's activity." The system does not take the wheel away: it pushes, and the driver can push harder.

        **Mixing with a share.** In 2013, Anca Dragan and Siddhartha Srinivasa wrote about a robot that a person operates and that tries to help. At each moment, the robot combines what the person does with what it predicts the person wants, using "a state-dependent arbitration function α ∈ [0, 1]": a share between 0 and 1. With 0, the person steers alone; with 1, the robot does. How large the share should be depends on how sure the robot is: "arbitration should be moderated by the robot's confidence in the prediction".

        **Who can override whom.** The EU rule says it too: "it shall be possible for the driver to override such systems." The driver can also switch the system off, one system at a time, and it is on again each time the car starts. In two crashes of a Boeing 737 MAX, in October 2018 and March 2019, 346 people died. A system called MCAS, which worked on one of the two angle-of-attack sensors of the plane, pushed the nose down on false readings from that sensor. On the first flight, a report of the US House of Representatives (2020) says: "This occurred more than 20 times as the pilots fought MCAS while struggling to maintain control of the aircraft." A system that acts again and again on one wrong signal, and that the people at the controls cannot easily stop, turns shared control into a fight.

        **Making something together.** Shared control is not only about steering. In 2017, David Ha and Douglas Eck of Google Brain trained sketch-rnn, a model that draws, on many drawings: "We can use sketch-rnn to finish an incomplete sketch." You start a drawing, and the model suggests ways to finish it. That is **co-creation**: making something together with an AI system, such as a text, a design or a piece of music, where both the person and the AI contribute and the person stays in charge of the result. Georgios Yannakakis and colleagues (2014) describe it as "both the human and the computer proactively making contributions". Here too, the question is who gets which share, and who can override whom: in co-creation, the person can take a suggestion, change it or throw it away.

        The picture shows a mix with a share. The person steers 12, the system −4, and the five points are the mix at five shares of the system:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        With share 0, the mix is what the person does, and with share 1, what the system does. In between, it slides from one to the other in equal steps.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **co-creation** | koh-kree-AY-shun | making something together with an AI system, such as a text, a design or a piece of music, where both the person and the AI contribute and the person stays in charge of the result | — |
        | **shared control** | SHAIRD kun-TROHL | control over a task that is divided between a person and an AI system at the same moment, such as a car that corrects the steering while the driver steers | `blend(person, system, share)` |
        """),
        L.watch_out("The drive in the pictures, the obstacle and how the person steers are made up by the course. Real systems do not mix with one fixed share: they adapt it, for instance to how sure they are. What this lesson says about the EU rule describes the rule; it is not legal advice."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To share the steering of a car between a person and a system, moment by moment:

    1. Take how the person steers and how the system steers: positive to the left, negative to the right.
    2. Mix the two: the system gets its share, from 0 to 1, and the person the rest.
    3. If the person steers harder than a limit, to either side, the person takes over, whatever the mix.
    4. Steer the car with the result, and look where it goes: does it stay on the road, and does it get past the obstacle?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A person steers 12, and a system −4. Each line below gives the system a part and the person the rest. Run the cell.
    """)
    return


@app.cell
def example_mix():
    person = 12
    system = -4

    print(0.25 * system + 0.75 * person)
    print(0.5 * system + 0.5 * person)
    print(0.75 * system + 0.25 * person)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The two parts on each line add up to 1. The larger the part of the system, the closer the mix lies to its −4: 8.0, then 4.0, then 0.0, the points of the picture. In Exercise 1, you write the mix for any share. In Exercise 2, you write step 3 of the recipe.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_blend():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Mix the two

        `blend(person, system, share)` gives how the car steers when a person and a system steer at once. `person` and `system` are how each of them steers: positive is to the left, negative to the right. `share` is the share of the system, from 0 to 1, and the person gets the rest. Replace the `...`.

        The check calls `blend(10, -10, 0.5)`, which should give `0.0`. Then `blend(12, 0, 0.25)`, which should give `9.0`, and `blend(8, -4, 0.75)`, which should give `-1.0`. Then other shares, and mixes that are not whole numbers.
        """),
        L.task("Give the system its share and the person the rest."),
    ])
    return


@app.cell(hide_code=True)
def exercise_blend():
    box_blend = L.code_box("blend", lines=3)
    box_blend
    return (box_blend,)


@app.cell(hide_code=True)
def check_blend(box_blend):
    result_blend = L.check("blend", box_blend.value)
    result_blend
    return (result_blend,)


@app.cell(hide_code=True)
def hints_blend():
    L.hints(
        "blend",
        [
            "`share` is the part of `system`, from 0 to 1. The part of `person` is what is left of the whole: with a share of 0.25, that is 0.75. Each of the two counts for its own part.",
            "Check by hand with `blend(4, 8, 0.75)`: the system gets 0.75 of 8, which is 6, and the person 0.25 of 4, which is 1. So the check expects `7.0`.",
            "`    return ___`",
        ],
        why="`share * system + (1 - share) * person` gives the system its share and the person the rest, so the two parts always add up to 1. With a share of 0, the person steers alone, and with 1, the system.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steer():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Who can override whom?

        `steer(person, blended, limit)` gives how the car steers in the end. `person` is how the person steers, `blended` is the mix of Exercise 1, and `limit` is how hard the person has to steer to take over. The `if` should be `True` when the person steers harder than the limit, to the left or to the right; then the function gives `person`, and otherwise `blended`. `abs` gives the size of a number without its sign: `abs(-12)` is `12`. Replace the `...`.

        The check calls `steer(12, 1.5, 8)`, which should give `12`. Then `steer(6, 1.5, 8)`, which should give `1.5`, and `steer(6, 1.5, 4)`, which should give `6`. Then the person steering to the right, and cases right at the limit.
        """),
        L.task("Let the person take over when the person steers harder than the limit."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steer():
    box_steer = L.code_box("steer", lines=5)
    box_steer
    return (box_steer,)


@app.cell(hide_code=True)
def check_steer(box_steer):
    result_steer = L.check("steer", box_steer.value)
    result_steer
    return (result_steer,)


@app.cell(hide_code=True)
def hints_steer():
    L.hints(
        "steer",
        [
            "`abs(person)` is how hard `person` steers, to the left or to the right. `limit` is the line the person has to cross, and `>` asks whether the left value is larger than the right one.",
            "Check by hand with `steer(-12, 1.5, 8)`: the person steers hard to the right, harder than the limit of 8. So the check expects `-12`.",
            "`    if ___:`",
        ],
        why="`abs(person) > limit` is `True` when the person steers harder than the limit, to either side. Then the person takes over, and below the limit, the mix steers.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. Where the limit sits

    Use what the pictures of Exercise 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_limit():
    choice_which = L.choice(
        "which",
        question="In Exercise 2, the person took over when steering harder than the limit. On the made-up drive, the tired person drifted with 6, and steered around the obstacle with 12. Where should the limit sit?",
        options={
            "low": "Below 6, so the person can always take over",
            "right": "Above 6 and below 12",
            "exact": "At exactly 12",
            "high": "Above 12, since a system that never lets go cannot be pushed off the road by a tired or distracted driver",
        },
        correct="right",
        why={
            "right": "Right: above 6, a tired drift does not take over, so the system keeps the car on the road; below 12, a swerve in an emergency does take over. Real systems face the same question with many drivers and roads: how hard does a person steer on purpose, and how hard by accident?",
            "low": "Then the drift of 6 is hard enough to take over too, and the tired person drives off the road, as at limit 4. Who should win when the person drifts?",
            "exact": "The person takes over only when steering harder than the limit, and 12 is not harder than 12: the swerve stays a mix, as at limit 12. Which limits let the swerve through?",
            "high": "Then the swerve of 12 never takes over, and the car hits the obstacle, as at limits 12 and 16. The EU rule even says the driver must be able to override the system: who should win in an emergency?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en), a team took either the AI's answer or the person's, and a threshold on the confidence of the AI decided which; here, a person and a system act at the same moment, a share decides how much of each goes into the mix, and a limit decides who can override whom. In *Many judges: the wisdom of crowds, with people and AI*, you combine the guesses of many people and systems, and look at when their errors cancel.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_blend, result_steer):
    L.wrap_up(result_blend, result_steer, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
