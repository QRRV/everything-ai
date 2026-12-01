# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-in-the-loop. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-in-the-loop", "en")
    C = L.checks   # judged and position, the made-up agents and situations, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [The ironies of automation](/course/open/hai-ironies-of-automation?lang=en) and [A person in the loop](/course/open/rai-human-oversight?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_takeover():
    quick_takeover = L.choice(
        "quick-takeover",
        question="A driver reads a book for an hour while the car drives itself on the highway. Then the car sends a takeover request. What does the driver need most?",
        options={
            "aware": "Nothing extra, since a driver who sat in the car the whole time knows what is going on",
            "right": "Time to see what is going on, and in which mode the car is",
            "louder": "A louder alarm, and then a second is enough",
            "less": "Less time than a driver who watched the road",
        },
        correct="right",
        why={
            "right": "Right: a driver who was out of the loop has lost track, and needs time to find out what is going on before acting; the drivers of Eriksson and Stanton needed 1.9 to 25.7 seconds. In this lesson, you choose where a person stands around a system, and look at the time each place needs. What if a decision leaves no time at all?",
            "aware": "Sitting in the car is not the same as taking part in the driving. What does a driver who reads know about the road? See [The ironies of automation](/course/open/hai-ironies-of-automation?lang=en).",
            "louder": "An alarm can get the attention of the driver, but what does the driver still have to find out before acting? See [The ironies of automation](/course/open/hai-ironies-of-automation?lang=en).",
            "less": "Drivers who read took longer, with a larger spread, than drivers who watched the road. Why would that be? See [The ironies of automation](/course/open/hai-ironies-of-automation?lang=en).",
        },
    )
    quick_takeover
    return (quick_takeover,)


@app.cell(hide_code=True)
def quick_check_count():
    quick_count = L.choice(
        "quick-count",
        question="A bank has a person check every decision of a model on loans. How do you find out whether that oversight works?",
        options={
            "agree": "Count how often the person agrees with the model, since agreeing a lot means the model is good",
            "right": "Count how many of the model's mistakes the person catches",
            "ask": "Ask the person whether the work goes well",
            "rule": "Check that the bank has a rule for it",
        },
        correct="right",
        why={
            "right": "Right: a person who agrees with every decision also agrees with the mistakes, and oversight only works with time, information and the power to say no. In this lesson, you count the time: what happens when one person has to check many systems at once?",
            "agree": "A person who agrees with everything also agrees with the mistakes of the model. What tells you that the person catches them? See [A person in the loop](/course/open/rai-human-oversight?lang=en).",
            "ask": "A person can feel that the work goes well and still miss the mistakes of the model. What can you count? See [A person in the loop](/course/open/rai-human-oversight?lang=en).",
            "rule": "A rule says that a person must check, not whether the checks work. What can you count? See [A person in the loop](/course/open/rai-human-oversight?lang=en).",
        },
    )
    quick_count
    return (quick_count,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    An AI agent can send emails, pay invoices and change a database by itself. Who checks what it does? The answer is often "a person in the loop", but a person can stand in different places around a system, and each place asks something else of the person. In [The ironies of automation](/course/open/hai-ironies-of-automation?lang=en), you saw that a person who only watches loses track, and needs time to take over. In [A person in the loop](/course/open/rai-human-oversight?lang=en), you saw that oversight needs time, information and the power to say no. Here, you choose where a person stands for each decision, and count whether the person has the time to do the job.

    **An everyday example.** A driving instructor can stand in three places. In the first lessons, the learner asks before every turn, and the instructor says yes or no. Later, the learner drives, and the instructor watches with a foot above a second brake pedal. After the exam, the learner drives alone. The second brake only helps when the instructor sees the danger in time to press it.
    """)
    return


@app.cell(hide_code=True)
def predict_override():
    guess_override = L.guess(
        "override",
        question="In a report from 2012, Human Rights Watch quotes P. W. Singer (2010) on the C-RAM, a system that shoots down incoming rockets and shells by itself while a person watches and can override it. How much time does that person have to override a decision of the system? Answer before you read on.",
        options={
            "minute": "About a minute",
            "ten": "About ten seconds",
            "right": "About half a second",
            "waits": "As long as the person needs, since the system waits",
        },
        reveal="**About half a second.** \"Writing about the C-RAM, Singer notes\" that \"the operator really only exercises veto power, and a decision to override a robot's decision must be made in only half a second, with few willing to challenge what they view as the better judgment of the machine.\" A person who watches is there, but has hardly any time to judge, and hardly any reason to say no.",
    )
    guess_override
    return (guess_override,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three places.** In a report from 2012, Human Rights Watch sorted weapons that choose their own targets by where a person stands. A human-in-the-loop weapon acts "only with a human command". A human-on-the-loop weapon acts "under the oversight of a human operator who can override the robots' actions". A human-out-of-the-loop weapon acts "without any human input or interaction". The same three places fit any AI system that makes decisions. In the loop, a person approves every decision before it takes effect, as in [A person in the loop](/course/open/rai-human-oversight?lang=en). On the loop, the system acts and a person watches: that is **human-on-the-loop**, a setup in which an AI system acts by itself while a person watches and can step in or stop it. Out of the loop, the system acts alone.
        """),
        mo.md(r"""
        **Two meanings of out of the loop.** In [The ironies of automation](/course/open/hai-ironies-of-automation?lang=en), a person out of the loop was a person who had lost track of a task that a system does. Here, out of the loop is a place in the design: nobody looks at a decision before it takes effect. The two meet: a person on the loop who watches for hours, and rarely has to act, slowly loses track as well.
        """),
        mo.md(r"""
        **On the loop in name only.** A person on the loop has to notice a decision and stop it before it takes effect. About systems that defend against incoming rockets, Human Rights Watch writes: "Human involvement, when it exists at all, is limited to accepting or overriding the computer's plan of action in a matter of seconds." In its conclusion, it adds that "a human may not have enough time to override a computer's decision to fire on a target, or a single human operator may not be able to maintain adequate oversight of a swarm of dozens of unmanned aircraft." The report counts weapons with a person on the loop as fully autonomous when they are "effectively out-of-the-loop weapons because the supervision is so limited". Two numbers decide it: the time for each decision, and the number of decisions for each person.
        """),
        mo.md(r"""
        **In the loop is not enough.** Filippo Santoni de Sio and Jeroen van den Hoven (2018) write that "simple human presence or "being in the loop" is not a sufficient condition for being in control". As you saw in [A person in the loop](/course/open/rai-human-oversight?lang=en), a person needs time, information about the case and the power to say no, and you check it by counting how many of the system's mistakes the person catches. A person who has to approve the decisions of 40 agents, with a few seconds for each, is in the loop on paper only.
        """),
        mo.md(r"""
        **Choosing on purpose.** Human oversight as a design requirement means that you choose a place for each kind of decision, on purpose, and then give the person what that place needs. Directive 3000.09 of the US Department of Defense (2023) states that autonomous and semi-autonomous weapon systems "will be designed to allow commanders and operators to exercise appropriate levels of human judgment over the use of force". It names an exception for systems that an operator supervises, "for local defense to intercept attempted time-critical or saturation attacks": there, a person on the loop is a choice, made because a decision cannot wait for a person to judge it. Weapons that choose their own targets, and the control people should keep over them, come back in a later lesson.

        The picture shows the three places.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        In the loop, nothing happens before the person approves. On the loop, the system acts, and the person can only stop it. Out of the loop, nobody looks before the action.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **human-on-the-loop** | HYOO-mun on thuh LOOP | a setup in which an AI system acts by itself while a person watches and can step in or stop it | `"on"` |
        """),
        L.watch_out("The agents, the 8 situations and the seconds in the exercises are made up by the course. The rule in `position` only looks at time; a real choice also weighs what a mistake costs, and whether it can be undone."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To choose where a person stands:

    1. List the decisions the system makes, and for each one the time until it takes effect.
    2. Estimate how long a person needs to judge each decision, and how long to notice it and stop it.
    3. Choose in the loop when there is time to judge, on the loop when there is only time to stop, and out of the loop only on purpose, with other safeguards, such as limits set in advance.
    4. Count the decisions for each person in an hour: is there still enough time for each one?
    5. Give the person time, information and the power to say no, and count how many of the system's mistakes the person catches.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A person watches 12 made-up agents. Each agent makes 30 decisions an hour, and the person needs 20 seconds to judge one. `needed` is the number of seconds of judging that the decisions need in an hour, and `3600 / needed` compares the 3,600 seconds of an hour with it. Run the cell.
    """)
    return


@app.cell
def example_judged():
    systems = 12
    needed = systems * 30 * 20
    print(needed)
    print(3600 / needed)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The decisions need 7,200 seconds of judging an hour, twice the hour, so the person can judge half of them: 0.5. In Exercise 1, you turn this into a function for any number of systems: what should it give when the person has more time than the decisions need? In Exercise 2, you choose the place of a person for one decision.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_judged():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How much one person can judge

        `judged(systems, events, seconds)` gives the share of the decisions that one person can judge in an hour. `systems` is the number of systems the person watches, `events` the number of decisions each system makes in an hour, and `seconds` the seconds the person needs to judge one decision. `needed` holds the seconds of judging that all decisions need in an hour. The share is at most 1: with more time than needed, the person judges every decision once. `min(a, b)` gives the smaller of `a` and `b`. Replace the `...`.

        The check calls `judged(4, 30, 60)`, which should give `0.5`: the decisions need 7,200 seconds, twice the hour. Then `judged(2, 45, 50)`, which should give `0.8`, and `judged(6, 50, 30)`, which should give `0.4`. Then more cases.
        """),
        L.task("Give the share of the decisions that one person can judge, at most 1."),
    ])
    return


@app.cell(hide_code=True)
def exercise_judged():
    box_judged = L.code_box("judged", lines=4)
    box_judged
    return (box_judged,)


@app.cell(hide_code=True)
def check_judged(box_judged):
    result_judged = L.check("judged", box_judged.value)
    result_judged
    return (result_judged,)


@app.cell(hide_code=True)
def hints_judged():
    L.hints(
        "judged",
        [
            "`needed` holds the seconds that all decisions need, and an hour has 3,600 seconds. Which division gives the share of the decisions that fits into the hour, and how does `min` keep that share at most 1?",
            "Check by hand with `judged(8, 30, 20)`: the decisions need 8 × 30 × 20 = 4,800 seconds, and 3,600 of those fit into the hour. So the check expects `0.75`.",
            "`    return ___`",
        ],
        why="`3600 / needed` gives the share of the decisions that fits into the hour, and `min(1, 3600 / needed)` keeps it at 1 for a person with time to spare. `min(3600 / needed, 1)` gives the same. Without `min`, `judged(1, 30, 20)` gives `6.0`: the person has six times the time needed, and still judges each decision only once.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_position():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. In, on or out

        `position(deadline, judge, stop)` gives where a person can stand for one decision. `deadline` is the seconds until the decision takes effect, `judge` the seconds a person needs to judge it, and `stop` the seconds a person needs to notice it and stop it. With time to judge, the person can be in the loop, and the first `if` gives `"in"`. Otherwise, with time to stop it, the person can be on the loop: `"on"`. A person who needs exactly `deadline` seconds is still in time. Otherwise, `position` gives `"out"`. Replace the `...`.

        The check calls `position(60, 120, 10)`, which should give `"on"`: a minute is too short to judge the change, and long enough to stop it. Then `position(600, 120, 10)`, which should give `"in"`, and `position(0.5, 3, 1.5)`, which should give `"out"`, as for emergency braking. Then the 8 situations of the picture, and more cases.
        """),
        L.task("Give the test for a deadline that leaves time to stop the decision."),
    ])
    return


@app.cell(hide_code=True)
def exercise_position():
    box_position = L.code_box("position", lines=7)
    box_position
    return (box_position,)


@app.cell(hide_code=True)
def check_position(box_position):
    result_position = L.check("position", box_position.value)
    result_position
    return (result_position,)


@app.cell(hide_code=True)
def hints_position():
    L.hints(
        "position",
        [
            "`stop` holds the seconds a person needs to stop the decision, and `deadline` the seconds until it takes effect. Which comparison of the two is `True` when the person is in time, a person who needs exactly `deadline` seconds included?",
            "Check by hand with `position(5, 30, 5)`: 30 seconds to judge is too long for a deadline of 5 seconds, and 5 seconds to stop is just in time. So the check expects `\"on\"`.",
            "`    if ___:`",
        ],
        why="`stop <= deadline` is `True` when the person can stop the decision before it takes effect, the deadline itself included. `deadline >= stop` gives the same. With `<`, a person who needs exactly `deadline` seconds counts as too late.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A plan for an agent that pays invoices

    Use what the pictures of Exercises 1 and 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="A company lets an AI agent pay about 2,000 invoices an hour, from 20 cents to 50,000 euros each. Which plan for human oversight fits best?",
        options={
            "every": "A person approves every payment before it goes out, so that no payment ever goes out without a check by a person",
            "alone": "The agent pays by itself, since it makes fewer mistakes than people",
            "right": "In the loop for large payments, with time to judge, and on the loop for small ones, with a log and a stop",
            "fast": "On the loop for all payments, with 2 seconds for a person to stop each one",
        },
        correct="right",
        why={
            "right": "Right: a large payment can wait for a person who has time to judge it, and a small one goes ahead while a person can still stop it. Whether it works, you see by counting how many of the mistakes of the agent the person catches. How large is a large payment, for you?",
            "every": "In the picture of Exercise 1, the share that one person could judge dropped fast as the number of decisions grew. With 2,000 payments an hour, how many seconds does one person have for each?",
            "alone": "Out of the loop, nobody looks at a payment before it goes out. Which payments would you not let go out without a look, and is there time to give them one?",
            "fast": "In the picture of Exercise 2, a person on the loop needs time to notice a decision and stop it. Is 2 seconds enough to notice one wrong payment among 2,000 an hour?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The ironies of automation](/course/open/hai-ironies-of-automation?lang=en), you saw that a person who only watches loses track, and needs time to take over. In [A person in the loop](/course/open/rai-human-oversight?lang=en), you saw that oversight needs time, information and the power to say no. Here, you saw three places for a person: in the loop, approving every decision; on the loop, watching with the power to stop; and out of the loop, where the system acts alone. In Exercise 1, one person could judge every decision of 6 agents, and only 0.15 of them at 40; in Exercise 2, the time until a decision takes effect decided the place. Human oversight as a design requirement means choosing the place on purpose, and giving the person what that place needs. In *Who takes the initiative? Mixed-initiative interaction*, the person and the system can both start an action, and the system can choose to act, to ask or to wait.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_judged, result_position):
    L.wrap_up(result_judged, result_position, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
