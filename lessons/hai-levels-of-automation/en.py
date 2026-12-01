# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-levels-of-automation. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-levels-of-automation", "en")
    C = L.checks   # consent and veto, the made-up suggestions to block a payment, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_gulf():
    quick_gulf = L.choice(
        "quick-gulf",
        question="An AI assistant turns a long text into a neat table of numbers. The user cannot tell whether the numbers in it are right. Which gulf is the user facing?",
        options={
            "execution": "The gulf of execution, since the user does not know how to ask the assistant for a better table",
            "right": "The gulf of evaluation: working out what the system did",
            "model": "The conceptual model, which the designer chose",
            "image": "The system image",
        },
        correct="right",
        why={
            "right": "Right: the table is there, but whether it is right is hard to tell from the answer itself. In this lesson, the question is what happens when nobody checks in time: who acts, the person or the system?",
            "execution": "The user got the table, so making the system do it worked. What is hard here: getting the system to act, or telling what it did? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "model": "The conceptual model is the explanation that the designer has in mind, not a distance the user has to cross. Which gulf is about telling what the system did? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "image": "The system image is what the user sees of the system, such as the table itself. Which gulf lies between that and knowing whether the numbers are right? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
        },
    )
    quick_gulf
    return (quick_gulf,)


@app.cell(hide_code=True)
def quick_check_game():
    quick_game = L.choice(
        "quick-game",
        question="In the game of Bansal and colleagues, an AI is right on 80% of the objects. Accepting a right answer earns 4 cents, and accepting a wrong one costs 16 cents. What does a player earn per object who accepts every answer?",
        options={
            "reward": "3.2 cents, 80% of 4 cents",
            "right": "0 cents: the wrong answers cost what the right ones earn",
            "loss": "−3.2 cents",
            "all": "4 cents, since every accepted answer earns 4 cents in the game, whatever the AI said",
        },
        correct="right",
        why={
            "right": "Right: 0.8 × 4 − 0.2 × 16 = 0. A player who accepts every answer is like a system at level 7 in this lesson: it acts every time, and a person looks only afterwards. What would change if a person looked first?",
            "reward": "3.2 cents is what a player earns who accepts only the right answers. What do the 20% wrong answers cost? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "loss": "That would be the outcome if the AI were wrong more often than right. What do 80% of 4 cents and 20% of 16 cents give together? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "all": "Accepting a wrong answer costs 16 cents. What do the right and the wrong answers give together, per object? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
        },
    )
    quick_game
    return (quick_game,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    AI systems do more and more by themselves: they sort mail, flag payments, write code and carry out steps for an agent. For each of these, someone decides how much the system does on its own, and where a person comes in. Too little help leaves people with work they cannot keep up with; too much takes the control away where people need it. Ben Shneiderman (2020) gives the MCAS system of the Boeing 737 MAX, after two crashes of the plane, as an example of excessive automation. In [What users think the system does: mental models](/course/open/hai-mental-models?lang=en), you looked at what people believe about how a system works. Here, the question is how the work is divided between the system and the person, and why one number for that is not enough.

    **An everyday example.** You step into an elevator and press 5. The elevator does the rest by itself: it closes the doors, and chooses how fast to go and where to stop on the way. Yet you keep control where it matters: you can hold the doors open, press another floor or sound the alarm. In the words of Shneiderman: "Well-designed user interfaces in elevators enable substantial automation while providing appropriate human control." The elevator does a lot by itself, and you are still in control: two things that a single scale from manual to automatic cannot show at once.
    """)
    return


@app.cell(hide_code=True)
def predict_tower():
    guess_tower = L.guess(
        "tower",
        question="Thomas Sheridan, one of the two authors of a well-known scale of ten levels of automation, wrote in 2014 about the tools of air traffic controllers, who guide planes through the sky. Which levels did Sheridan see appearing in the tools that help controllers decide? Answer before you read on.",
        options={
            "high": "Levels 7 to 9: tools that act by themselves, and inform the controller afterwards or only when asked",
            "veto": "Level 6: tools that act unless the controller objects in time",
            "right": "Levels 2 to 5: tools that offer options or suggest one, and act at most with approval",
            "none": "None: controllers still decide everything without help",
        },
        reveal="**Levels 2 to 5.** \"Decision support tools at the 2-5 levels however, are appearing,\" Sheridan wrote: tools that offer options, narrow them down or suggest one, and at most act when the controller approves. Sheridan also wrote: \"But this is not a binary choice.\" The question is not whether to automate, but how far: \"The implication from much research is that some intermediate level between full automation (what is possible) and full human control is best.\"",
    )
    guess_tower
    return (guess_tower,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Ten levels.** Thomas Sheridan and William Verplank (1978) drew up a scale of ten levels for how much of a task a computer does. Raja Parasuraman, Thomas Sheridan and Christopher Wickens (2000) give it like this. At level 1, "The computer offers no assistance: human must make all decisions and actions." At level 4, it "suggests one alternative"; at level 5, it "executes that suggestion if the human approved"; at level 6, it "allows the human a restricted time to veto before automatic execution"; and at level 7, it "executes automatically, then necessarily informs the human". At level 10, "The computer decides everything, acts autonomously, ignoring the human." Between 5 and 6 lies a big step: at level 5, nothing happens until a person says yes; at level 6, everything happens unless a person says no in time. That is a **level of automation**: how much of a task a system does by itself, on a scale from fully manual, through suggestions that a person approves, to fully autonomous action.

        **Four stages.** Parasuraman, Sheridan and Wickens split a task into four stages: gathering information, analyzing it, choosing a decision or action, and carrying it out. A system can sit at a different level in each stage. A system that checks payments for fraud can read every payment by itself and give each a score, so it is high in the first two stages, while it only suggests a block in the third and waits for a person. One number for the whole system hides that difference, and the stage where a mistake costs the most can get the lowest level.

        **Supervisory control.** As systems do more by themselves, the work of a person shifts from doing to watching. Thomas Sheridan (1992) described supervisory control as follows: "one or more human operators are intermittently programming and continually receiving information from a computer that itself closes an autonomous control loop". An autopilot is an example: the pilot sets the course and the height, the autopilot flies the plane, and the pilot watches and takes over when needed. That is **supervisory control**: a way of working in which a computer carries out a task by itself, step by step, while a person sets its goals from time to time, watches what it does and steps in when needed. A person can only step in on what the person sees: at level 6, a suggestion that nobody looks at in time goes ahead.

        **Two axes.** Ben Shneiderman (2020) calls the scale of Sheridan and Verplank "widely cited, but mind-limiting", since it suggests "that increases in automation must come at the cost of lowering human control." Sheridan wrote in 2000 that "surprisingly, the level descriptions as published have been taken more seriously than were expected". Shneiderman draws two axes instead: how much the computer automates, and how much control people keep. Some systems need high automation with little human control, for rapid action: "airbag deployment, anti-lock brakes, pacemakers". Others leave the control with people, as in "bicycle riding, piano playing, baking". Clocks and mousetraps are low on both. And some are high on both, such as a digital camera that sets the focus and the light by itself, while the person holding it chooses the picture. "The new goal is to seek high levels of human control AND high levels of automation". That is **human-centered AI**: a way of designing AI systems that aims at high automation and high human control at the same time: the system does much of the work, and people can see what it does, steer it and step in.

        The picture shows the ten levels, the two axes and the four stages.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        In the ten levels, the system does more toward the top. On the two axes, the top right is the goal: much automation, and people still in control. In the four stages, the same system has a different level in each stage.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **level of automation** | LEV-ul uv aw-tuh-MAY-shun | how much of a task a system does by itself, on a scale from fully manual, through suggestions that a person approves, to fully autonomous action | `consent`, `veto` |
        | **supervisory control** | soo-per-VY-zuh-ree kun-TROHL | a way of working in which a computer carries out a task by itself, step by step, while a person sets its goals from time to time, watches what it does and steps in when needed | `seen` |
        | **human-centered AI** | HYOO-mun SEN-terd AY-EYE | a way of designing AI systems that aims at high automation and high human control at the same time: the system does much of the work, and people can see what it does, steer it and step in | — |
        """),
        L.watch_out("The 20 payments, the suggestions of the AI system and which of them the analyst looks at are made up by the course. The analyst in the exercises judges every suggestion right; in *Following the machine when it is wrong*, people accepted wrong suggestions as well."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To choose how much a system does by itself:

    1. Split the task into stages: gathering information, analyzing it, choosing a decision and carrying it out.
    2. For each stage, ask what a mistake costs, and how fast a decision must be made.
    3. Ask how much attention people have: at level 5, what nobody approves does not happen; at level 6, what nobody stops does happen.
    4. Choose a level for each stage, and give people control where it matters: let them see what the system does, steer it, undo it and stop it.
    5. Count the outcomes of each level, as in the exercises: what is missed, and what goes wrong.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    At level 7, the system carries out every suggestion and informs the analyst afterwards. Take five suggestions to block a payment: `right` has a 1 where the payment is fraud, and `seen` has a 1 where the analyst looks at the suggestion in time. `1 - right` has a 1 for each payment that is fine. Run the cell.
    """)
    return


@app.cell
def example_level_seven():
    import numpy as np

    right = np.array([1, 1, 0, 1, 0])
    seen = np.array([1, 0, 1, 1, 0])
    print((1 - right).sum())
    print(len(seen) - seen.sum())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    At level 7, both payments that are fine are blocked: 2. The analyst learns about them only afterwards, and can lift the blocks then. The analyst looks at 3 of the 5 suggestions in time, and 2 go unseen. In Exercise 1, you work out what is blocked at level 5, where nothing happens without approval. In Exercise 2, you do the same for level 6, where everything happens unless the analyst objects in time.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_consent():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Level 5: blocking only with approval

        `consent(right, seen)` gives which payments are blocked at level 5. `right` has a 1 for each suggestion that is right, a payment that is fraud, and a 0 for a payment that is fine; `seen` has a 1 for each suggestion that the analyst looks at in time, and a 0 for the others. The analyst approves each right suggestion and rejects each wrong one, but only among the suggestions the analyst looks at. After `import numpy as np`, `np.array` turns them into the arrays `r` and `s`. Your function gives a 1 for each payment that is blocked and a 0 for the others. Replace the `...`.

        The check calls `consent([1, 1, 0, 1], [1, 1, 1, 1])`, which should give `[1, 1, 0, 1]`: the analyst looks at all four and rejects the third. Then `consent([1, 0, 1, 0], [1, 0, 1, 1])`, which should give `[1, 0, 1, 0]`, and `consent([1, 1, 0, 1, 0], [1, 1, 0, 1, 1])`, which should give `[1, 1, 0, 1, 0]`. Then cases with suggestions that nobody looks at.
        """),
        L.task("Give a 1 for each payment that is blocked at level 5."),
    ])
    return


@app.cell(hide_code=True)
def exercise_consent():
    box_consent = L.code_box("consent", lines=8)
    box_consent
    return (box_consent,)


@app.cell(hide_code=True)
def check_consent(box_consent):
    result_consent = L.check("consent", box_consent.value)
    result_consent
    return (result_consent,)


@app.cell(hide_code=True)
def hints_consent():
    L.hints(
        "consent",
        [
            "`r` has a 1 where the suggestion is right, and `s` a 1 where the analyst looks at it in time. At level 5, a payment is blocked only when both hold. Which operation on two numbers that are each 1 or 0 gives a 1 only when both are 1?",
            "Check by hand with `consent([1, 0, 1], [1, 1, 0])`: the first suggestion is right and seen, so the analyst approves it; the second is seen but wrong, so the analyst rejects it; nobody looks at the third, so nobody approves it. So the check expects `[1, 0, 0]`.",
            "`    return ___`",
        ],
        why="`r * s` is 1 only where both are 1: the suggestion is right, and the analyst looks at it in time. `np.minimum(r, s)` and `r & s` give the same. `r` alone also blocks the right suggestions that nobody looks at, and at level 5, those go through, since nobody approved them.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_veto():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Level 6: blocking unless someone objects

        `veto(right, seen)` gives which payments are blocked at level 6, with the same `right` and `seen`. The system blocks each payment it flags, unless the analyst looks at the suggestion in time and finds it wrong. After `import numpy as np`, `np.array` turns them into the arrays `r` and `s`. Replace the `...`.

        The check calls `veto([1, 1, 0, 1], [1, 1, 1, 1])`, which should give `[1, 1, 0, 1]`, as at level 5, since the analyst looks at all four. Then `veto([1, 0, 1, 0], [1, 0, 1, 1])`, which should give `[1, 1, 1, 0]`: nobody looks at the second, so it is blocked, although it is wrong. Then `veto([0, 1, 0], [0, 1, 0])`, which should give `[1, 1, 1]`. Then more cases with suggestions that nobody looks at.
        """),
        L.task("Give a 1 for each payment that is blocked at level 6."),
    ])
    return


@app.cell(hide_code=True)
def exercise_veto():
    box_veto = L.code_box("veto", lines=8)
    box_veto
    return (box_veto,)


@app.cell(hide_code=True)
def check_veto(box_veto):
    result_veto = L.check("veto", box_veto.value)
    result_veto
    return (result_veto,)


@app.cell(hide_code=True)
def hints_veto():
    L.hints(
        "veto",
        [
            "`1 - r` has a 1 where the suggestion is wrong, and `s` a 1 where the analyst looks at it in time. A veto needs both. At level 6, what happens to every suggestion without a veto, and how do you turn a 1 for each veto into a 0 for that payment?",
            "Check by hand with `veto([1, 0, 0], [0, 1, 0])`: nobody looks at the first, so it is blocked; the analyst looks at the second and finds it wrong, so the analyst vetoes it; nobody looks at the third, so it is blocked as well, although it is wrong. So the check expects `[1, 0, 1]`.",
            "`    return ___`",
        ],
        why="`1 - s * (1 - r)` gives a 0 where the analyst looks at a suggestion and finds it wrong, and a 1 for every other suggestion. `np.maximum(r, 1 - s)` gives the same: blocked when the suggestion is right, or when nobody looks at it. `r + 1 - s` adds the two, and gives a 2 for a right suggestion that nobody looks at.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A level for the bank

    Use what the pictures of Exercises 1 and 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="A bank wants to use the fraud system. A fraud that goes through costs the bank much more than a payment of a customer that is blocked for an hour, and the analysts can look at only part of the suggestions in time. Which design fits best?",
        options={
            "consent": "Level 5, since nothing should be blocked without the approval of a person",
            "all": "Level 10, since the system is right on 80% of the payments it flags",
            "right": "Level 6, with the reasons on screen, and an easy way to lift a block",
            "manual": "Level 1: the analysts check every payment themselves, since a system should not decide about money",
        },
        correct="right",
        why={
            "right": "Right: in the picture of Exercise 2, level 6 let no fraud through and blocked 2 payments that are fine; with the reasons on screen and a quick way back, the analysts and the customers keep control over those 2. That is high automation and high human control at once. In which of the four stages would you still keep a person?",
            "consent": "In the picture of Exercise 1, level 5 let 6 frauds through: the analysts did not look at them in time, so nobody approved. With little time to look, which mistake does level 5 make?",
            "all": "At level 10, the system ignores the analysts. In the picture, level 7 already blocked 4 payments that are fine, and level 10 would not even inform anyone. Who would then notice the wrong blocks?",
            "manual": "The analysts cannot even look at every suggestion in time, and there are many more payments than suggestions. What would the bank lose without the first two stages of the system, gathering information and analyzing it?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What users think the system does: mental models](/course/open/hai-mental-models?lang=en), you looked at what people believe about how a system works. Here, you looked at how the work is divided: a level of automation says how much a system does by itself, from no help to acting while it ignores people. Levels 5 and 6 differ only in what happens to a suggestion that nobody looks at: at level 5, it does not happen, and at level 6, it does. One scale is not enough: a system can have a different level in each of the four stages, and the two axes of Shneiderman show that much automation and much human control can go together, as in an elevator. In *Following the machine when it is wrong*, people accepted suggestions that were wrong; at level 6, a wrong suggestion goes ahead even without that mistake, as soon as nobody looks. In *The ironies of automation*, you look at what happens to the people who watch while the system does the work.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_consent, result_veto):
    L.wrap_up(result_consent, result_veto, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
