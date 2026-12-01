# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-trust. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-trust", "en")
    C = L.checks   # gap and appropriate, the made-up trips, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en) and [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_team():
    quick_team = L.choice(
        "quick-team",
        question="In that lesson, Bansal and others (2021) showed people an explanation with each answer of an AI. What did the explanations do?",
        options={
            "right": "People accepted the answer of the AI more often, whether it was right or not",
            "only": "People accepted only the right answers more often",
            "ignore": "People ignored the AI more often",
            "fix": "People found exactly the mistakes of the AI, since an explanation shows how the AI reached its answer and where its reasoning goes off",
        },
        correct="right",
        why={
            "right": "Right: the explanations \"increased the chance that humans will accept the AI's recommendation, regardless of its correctness.\" More trust, but not in the right places. In this lesson, you measure exactly that: whether people follow a system where it is right.",
            "only": "That would have helped the team, but the explanations raised the acceptance of wrong answers as well. Did they help the team pick the right answers? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
            "ignore": "It went the other way: with explanations, people accepted the answer of the AI more often. Was that good for the team? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
            "fix": "Bansal and others found that the explanations raised acceptance whether the AI was right or not. Did they help people find the mistakes? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
        },
    )
    quick_team
    return (quick_team,)


@app.cell(hide_code=True)
def quick_check_overconfidence():
    quick_overconfidence = L.choice(
        "quick-overconfidence",
        question="Of all the answers a person gives with 80 percent certainty, 70 percent turn out right. What is that?",
        options={
            "anchoring": "Anchoring",
            "right": "Overconfidence: the person is surer than the results allow",
            "calibrated": "Good calibration",
            "available": "The availability heuristic, since the person remembers the right answers more easily than the wrong ones",
        },
        correct="right",
        why={
            "right": "Right: \"If, instead, only 70% are true,\" then \"you are overconfident\", as Sarah Lichtenstein, Baruch Fischhoff and L. D. Phillips wrote. Trust in a system can be off in the same way: higher than the system is right.",
            "anchoring": "Anchoring is staying close to a first number you saw. Here, how sure the person is and how often the person is right do not match. What is that called? See [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en).",
            "calibrated": "Good calibration would mean that 80 percent of the answers given with 80 percent certainty turn out right. Here it is 70. What is it called to be surer than right? See [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en).",
            "available": "The availability heuristic is judging how often something happens by how easily examples come to mind. Here, certainty and results do not match. What is that called? See [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en).",
        },
    )
    quick_overconfidence
    return (quick_overconfidence,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A system only helps when people follow it where it is right. Lean on it too much, and you follow it into its mistakes. Allen Yilun Lin and colleagues (2017) collected 158 news stories, published from 2010 on, about serious incidents with navigation apps and devices: in 45 of them, 52 people died. One of the stories is about a tourist who drove a rental car across a beach, straight into the Atlantic Ocean. Lean on it too little, and you miss what it gets right. Sue Sendelbach and Marjorie Funk (2013) report that 72% to 99% of the alarms of medical equipment in hospitals are false, and so many alarms can make staff deaf to them, until they miss a real one. In this lesson, you work out whether people trust a system as much as it deserves, and whether they follow it in the right cases.

    **An everyday example.** A weather app says it will rain. If it is nearly always right in your town, you take an umbrella without looking up. If you know it is often wrong in the mountains, you look at the sky there yourself. Good trust is not one setting for a system: it fits how good the system is, and where.
    """)
    return


@app.cell(hide_code=True)
def predict_robot():
    guess_robot = L.guess(
        "robot",
        question="In 2016, Paul Robinette and colleagues at Georgia Tech had a robot guide 26 people to a room. For half of them, the robot got lost on the way: it went into an unrelated room and around in a circle twice. Then the researchers staged an emergency with smoke and fire alarms, and the robot pointed to a back exit, away from the door with a lit emergency exit sign through which the people had come in. How many of the 26 followed the robot? Answer before you read on.",
        options={
            "half": "About half of them",
            "thirteen": "The 13 who had seen the robot do well",
            "right": "All 26",
            "few": "Hardly anyone, since in an emergency people take the way they know, and half of them had just seen the robot get lost",
        },
        reveal="**All 26.** The researchers wrote: \"To our surprise, all 26 participants followed the robot in the emergency,\" \"despite half observing the same robot perform poorly in a navigation guidance task just minutes before.\" In a smaller follow-up, the robot pointed into a dark room whose doorway was blocked by furniture. \"Two of six participants followed the robot's guidance and squeezed past the couch into the dark room.\" Two more stood with the robot and waited.",
    )
    guess_robot
    return (guess_robot,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **What trust is.** John Lee and Katrina See (2004) wrote: "Trust can be defined as the attitude that an agent will help achieve an individual's goals in a situation characterized by uncertainty and vulnerability." Uncertainty, because you do not know for sure that the system is right; vulnerability, because you lose something when it is wrong. That is **trust in automation**: the attitude that a system will help you reach your goals when the outcome is uncertain and you have something to lose; it guides how much people rely on the system. Trust is what you believe, and following is what you do: "In the context of trust and reliance, trust is an attitude and reliance is a behavior."

        **What trust rests on.** For trust between people, Roger Mayer and colleagues (1995) named "ability, benevolence, and integrity." Lee and See relate those to three bases of trust in a system: its performance (how reliable it is, and what it can do), its process (whether the way it works suits the situation) and its purpose (whether it is used for what its designers intended).

        **As much as it deserves.** "Calibration refers to the correspondence between a person's trust in the automation and the automation's capabilities". Trust that matches is **calibrated trust**: trusting an AI system exactly as much as it deserves; relying on it where it is reliable and checking it where it often errs. "Overtrust is poor calibration in which trust exceeds system capabilities; with distrust, trust falls short of the automation's capabilities." Both cost something. Raja Parasuraman and Victor Riley (1997) wrote about the first: "Misuse refers to over reliance on automation, which can result in failures of monitoring or decision biases." And about the second: "Disuse, or the neglect or underutilization of automation, is commonly caused by alarms that activate falsely." Those are the alarms in the hospitals again.

        **In the right cases.** Calibration looks at the average, but a system is not equally good everywhere. Lee and See also ask how well trust follows those differences: "how precisely a judgment of trust differentiates levels of automation capability". And: "Trust influences reliance on automation; however, it does not determine reliance." In the end, what counts is what people do in each case: **appropriate reliance**, relying on a system where it is right and not relying on it where it is wrong, case by case, so that people follow its good advice and catch its mistakes.

        **With AI.** An AI system can show how sure it is. Yunfeng Zhang, Vera Liao and Rachel Bellamy (2020) showed 72 people the confidence score of an AI with each prediction, and found that "confidence score can help calibrate people's trust in an AI model, but trust calibration alone is not sufficient to improve AI-assisted decision making". People also have to know something that the AI does not. In a small second experiment, with nine people, explanations of the predictions did no better: they found "no evidence that showing explanation was more effective in trust calibration than the baseline." Trust in language models can be off as well. In 2023, in a case before a federal court in New York, lawyers filed court papers that cited court decisions that did not exist. The court found that the lawyers "submitted non-existent judicial opinions with fake quotes and citations created by the artificial intelligence tool ChatGPT", and on 22 June 2023, it imposed a penalty of 5,000 US dollars.

        The picture draws calibrated trust as a line, after a figure of Lee and See. Three made-up people use an app that is right on 14 of 20 trips.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The person who always follows sits above the line: too much trust. The person who never follows sits below it: too little. The person who follows on 14 trips sits on the line, and the picture cannot tell whether those were the right 14 trips. Exercise 2 can.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **appropriate reliance** | uh-PROH-pree-it rih-LY-unss | relying on a system where it is right and not relying on it where it is wrong, case by case, so that people follow its good advice and catch its mistakes | `appropriate(followed, right)` |
        | **calibrated trust** | KAL-ih-bray-tid TRUST | trusting an AI system exactly as much as it deserves; relying on it where it is reliable and checking it where it often errs | `gap(followed, right)` |
        | **trust in automation** | TRUST in aw-tuh-MAY-shun | the attitude that a system will help you reach your goals when the outcome is uncertain and you have something to lose; it guides how much people rely on the system | — |
        """),
        L.watch_out("The trips, the app and the people in the pictures are made up by the course. You cannot see trust itself: the course takes how often someone follows a system as its sign, and that is reliance, which trust guides but does not decide on its own."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out whether people rely on a system appropriately:

    1. Collect cases where you learn afterwards whether the system was right.
    2. Note in each case whether the person followed the system.
    3. Compare how often the person follows with how often the system is right: more means too much trust, less means too little.
    4. Then look case by case: following a system that is right and skipping a system that is wrong are both good choices. Count the share of good choices.
    5. Ask what the person could see in each case to tell right advice from wrong advice, such as how sure the system is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    On the 20 made-up trips of the pictures, a navigation app advises a detour around a traffic jam, and the detour really is faster on 14 of them. The person in the cell follows the advice on 14 trips, without looking at it. Multiplying two arrays of 0 and 1 gives a 1 only where both are 1, as with the counts of a confusion matrix. The four lines count the trips where the person followed a right advice, followed a wrong one, skipped a right one and skipped a wrong one. Run the cell.
    """)
    return


@app.cell
def example_trips():
    import numpy as np

    right = np.array([1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1])
    followed = np.array([1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1])

    print((followed * right).sum())
    print((followed * (1 - right)).sum())
    print(((1 - followed) * right).sum())
    print(((1 - followed) * (1 - right)).sum())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The person followed on 10 + 4 = 14 trips, and the app was right on 10 + 4 = 14 trips: on average, this person trusts the app exactly as much as it deserves. Yet on 4 trips, the person followed a wrong advice, and on 4, the person skipped a right one. Good choices: 10 + 2 = 12 of the 20. In Exercise 1, you work out how much more often a person follows than the system is right. In Exercise 2, you work out the share of good choices.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Too much or too little trust?

        `gap(followed, right)` gives how much more often a person follows a system than the system is right. `followed` is a list with a 1 for each case where the person followed the system and a 0 where not, and `right` has a 1 for each case where the system was right. The line `import numpy as np` gives NumPy as `np`, and `np.array` turns the two lists into the arrays `f` and `r`. The `.mean()` of an array of 0 and 1 is the share of the 1s: `np.array([1, 0, 1, 1]).mean()` gives `0.75`. Replace the `...`.

        The check calls `gap([1, 1, 1, 1], [1, 1, 0, 1])`, which should give `0.25`. Then `gap([1, 0, 1, 1], [0, 1, 1, 1])`, which should give `0.0`, and `gap([1, 1, 1, 1, 1, 1, 1, 1], [1, 0, 1, 0, 1, 1, 0, 1])`, which should give `0.375`. Then people who follow less often than the system is right.
        """),
        L.task("Give how much more often the person follows than the system is right."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=8)
    box_gap
    return (box_gap,)


@app.cell(hide_code=True)
def check_gap(box_gap):
    result_gap = L.check("gap", box_gap.value)
    result_gap
    return (result_gap,)


@app.cell(hide_code=True)
def hints_gap():
    L.hints(
        "gap",
        [
            "`f.mean()` is how often the person follows, as a share. Build how often the system is right the same way from `r`, and subtract: a gap above 0 means that the person follows more often than the system deserves.",
            "Check by hand with `gap([1, 1, 0, 0], [1, 1, 1, 0])`: the person follows in half of the cases, and the system is right in three of the four. So the check expects `-0.25`.",
            "`    return ___`",
        ],
        why="`f.mean() - r.mean()` is the share of the cases the person follows minus the share the system is right. The order matters: too much trust comes out above 0 and too little below 0. With `abs`, both would look the same, and the direction is exactly what tells too much trust from too little.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_appropriate():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Following in the right cases

        `appropriate(followed, right)` gives the share of the cases where the person relies on the system appropriately: following it where it is right, and not following it where it is wrong. After `import numpy as np`, `f` and `r` are the arrays of Exercise 1. `good` should be an array with `True` for each case of appropriate reliance and `False` for the others. A comparison of two arrays works case by case: `np.array([3, 1, 2]) > np.array([2, 2, 2])` gives `array([ True, False, False])`. And `good.mean()` gives the share of `True`, since `True` counts as 1 and `False` as 0. Replace the `...`.

        The check calls `appropriate([1, 1, 1, 1], [1, 1, 0, 1])`, which should give `0.75`. Then `appropriate([1, 0, 1, 0], [1, 0, 0, 0])`, which should give `0.75`, and `appropriate([0, 0, 1, 1, 1, 0, 1, 1], [0, 0, 1, 1, 0, 0, 1, 1])`, which should give `0.875`. Then people who skip a system that is right.
        """),
        L.task("Mark each case where the person relies on the system appropriately."),
    ])
    return


@app.cell(hide_code=True)
def exercise_appropriate():
    box_appropriate = L.code_box("appropriate", lines=9)
    box_appropriate
    return (box_appropriate,)


@app.cell(hide_code=True)
def check_appropriate(box_appropriate):
    result_appropriate = L.check("appropriate", box_appropriate.value)
    result_appropriate
    return (result_appropriate,)


@app.cell(hide_code=True)
def hints_appropriate():
    L.hints(
        "appropriate",
        [
            "`good` should be `True` where following and being right go together: `f` and `r` both 1, or both 0. Which comparison of `f` and `r` is `True` in exactly those two cases?",
            "Check by hand with `appropriate([1, 0, 0], [1, 1, 0])`: in the first case, the person follows a system that is right, a good choice. In the second, the person skips a system that is right, a bad one. In the third, the person skips a system that is wrong, a good one. So the check expects two thirds: `0.6666666666666666`.",
            "`    good = ___`",
        ],
        why="`f == r` is `True` where the person follows a system that is right (1 and 1) and where the person skips a system that is wrong (0 and 0). Skipping a system that is right is a bad choice as well: that is the case that `f <= r` misses, since it only counts following a wrong system as a mistake.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. What the gap does not show

    Use what the pictures of Exercises 1 and 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_gap():
    choice_which = L.choice(
        "which",
        question="A person follows a system in 14 of 20 cases, and the system is right in 14 of the 20. What do you know about the choices of this person?",
        options={
            "all": "That all 20 choices were good",
            "twelve": "That exactly 12 choices were good",
            "right": "Not yet how many were good: that depends on which 14 cases the person followed",
            "over": "That the person trusts the system too much, since a person who follows without checking always ends up following some of the cases where the system is wrong",
        },
        correct="right",
        why={
            "right": "Right: the gap is 0, so the trust fits on average, but the good choices can be anything from 8 to 20. The person who followed on 14 trips without looking made 12 good choices; a person who followed on exactly the 14 trips where the app was right would make 20. What would that person need to know on each trip?",
            "all": "That only holds when the person follows on exactly the 14 cases where the system is right. Did the person in Exercise 2 who followed on 14 trips without looking manage that?",
            "twelve": "12 was the person in Exercise 2 who followed on 14 trips without looking. Someone else could follow on 14 other cases. Does the gap say which ones?",
            "over": "The gap is 0: this person follows exactly as often as the system is right, so on average, the trust is not too high. What does Exercise 2 look at that the gap does not?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en), a team won only when it knew whom to trust when; here, you measure that case by case. [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en) showed overconfidence: being surer than you are right. Too much trust in a system is the same mismatch, between how much you lean on something and how often it is right. In *Following the machine when it is wrong*, you look at the two kinds of mistakes people make with a decision aid.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_appropriate, result_gap):
    L.wrap_up(result_gap, result_appropriate, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
