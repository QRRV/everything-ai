# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-technology-acceptance. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-technology-acceptance", "en")
    C = L.checks   # scores and fit, the made-up questionnaire of eight people, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en) and [Linear regression on many features](/course/open/ml-linear-regression-numpy?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_calibrated():
    quick_calibrated = L.choice(
        "quick-calibrated",
        question="A driver follows a navigation app on 14 of 20 trips, and the app is right on 14 of the 20. What does that say?",
        options={
            "every": "That the driver relies on the app appropriately on every trip",
            "right": "That the trust fits on average, not yet that it fits trip by trip",
            "much": "That the driver trusts the app too much",
            "little": "That the driver trusts the app too little, since a driver with good trust would follow it on all 20 trips",
        },
        correct="right",
        why={
            "right": "Right: following the app as often as it is right is calibrated trust on average. Appropriate reliance asks more: following it on the trips where it is right, and not on the others. In this lesson, you look at the step before: whether people start using a system at all.",
            "every": "Following the app on 14 trips when it is right on 14 does not say on which trips: the driver can follow it on some trips where it is wrong. What does the match of 14 and 14 say? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
            "much": "Too much trust would show as following the app more often than it is right, and here both are 14 of 20. What does the match say? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
            "little": "Following the app on all 20 trips would mean following it on the 6 trips where it is wrong as well. What does following it as often as it is right say? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
        },
    )
    quick_calibrated
    return (quick_calibrated,)


@app.cell(hide_code=True)
def quick_check_rows():
    quick_rows = L.choice(
        "quick-rows",
        question="`X` has a row for each of 5 people and a column for each of 2 scores, and `w` has 2 weights. What does `X @ w + b` give?",
        options={
            "two": "2 numbers, one for each score",
            "right": "5 numbers, a prediction for each person",
            "one": "1 number for the whole group",
            "table": "A table with 5 rows and 2 columns: each score times its own weight, plus b",
        },
        correct="right",
        why={
            "right": "Right: each row of `X` times the weights, plus `b`, gives one prediction for that row. In Exercise 2, the rows are people and the columns are their scores on a questionnaire.",
            "two": "`X @ w` takes each row of `X` with the weights; the scores are the columns, and they are added up within each row. How many rows does `X` have? See [Linear regression on many features](/course/open/ml-linear-regression-numpy?lang=en).",
            "one": "`@` adds up within each row, not over the whole group. How many rows does `X` have? See [Linear regression on many features](/course/open/ml-linear-regression-numpy?lang=en).",
            "table": "Each score is multiplied by its weight inside `@`, which then adds up the products of each row. What is left for each row? See [Linear regression on many features](/course/open/ml-linear-regression-numpy?lang=en).",
        },
    )
    quick_rows
    return (quick_rows,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A system can work well in tests and still go unused. Before anyone can say whether an AI system helps a hospital, a school or a company, people have to start using it, and whether they do is a question about the people. Lisa Cornelissen and colleagues (2022) asked 67 medical professionals in the Netherlands about care pathways run with AI, with a questionnaire built on a model from this lesson. The strongest predictor of acceptance was what the researchers call medical performance expectancy: whether the AI would help with the medical work itself, with a weight of 0.465 in a linear regression. Together, the answers accounted for 75.4% of the differences in acceptance between the professionals. In a study by Rui Zheng and colleagues (2025) among 247 clinicians and a system that supports diagnosis with AI, the performance they expected and the risk they saw predicted whether they intended to use it, while perceived ease of use, against the expectations of the researchers, "did not have a significant impact on use intention". In [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en), people already used a system, and the question was when to follow it; here, the question is whether they take it up at all.

    **An everyday example.** Your sports club starts a new app to book a court. It looks clumsy and takes a few tries to learn, but it shows the free courts at a glance and saves you a phone call every week, so you keep using it. A meal-planning app on your phone is smooth and pretty, but it saves you no time over the list on the fridge, and after a week you stop opening it. What kept you using the first app was not that it was easy.
    """)
    return


@app.cell(hide_code=True)
def predict_weight():
    guess_weight = L.guess(
        "weight",
        question="Fred Davis (1989) asked 112 people at IBM Canada how useful and how easy to use they found two systems, an email system and a file editor, and how much they used them. Then Davis predicted use from both answers at once, with a linear regression. Usefulness got a weight of 0.57. What weight did ease of use get? Answer before you read on.",
        options={
            "same": "About 0.57 as well",
            "more": "About 1.1, twice as much",
            "right": "About 0.07, close to 0",
            "negative": "Below 0, since people expect a system that is easy to use to be too simple to be useful",
        },
        reveal="**About 0.07.** \"In both studies, usefulness was significantly more strongly linked to usage than was ease of use,\" Davis writes; in a second study, with 40 students who tried two graphics programs for an hour each, the weights were 0.75 and 0.17. On its own, ease of use did go along with use, but with usefulness in the model, little of it was left. Davis read this as a chain: ease of use makes a system more useful, and usefulness leads to use. And: \"no amount of ease of use can compensate for a system that does not perform a useful function.\"",
    )
    guess_weight
    return (guess_weight,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two beliefs.** Davis named two beliefs. Perceived usefulness is how strongly a person believes that using a system would improve the work. Perceived ease of use is how strongly a person believes that using the system would be "free of effort". Davis measured each with six statements, such as "Using CHART-MASTER in my job would enable me to accomplish tasks more quickly." and "I would find CHART-MASTER easy to use.", each rated on seven steps from likely to unlikely. Usefulness carried the most weight: "users are often willing to cope with some difficulty of use in a system that provides critically needed functionality." That is the **technology acceptance model**, TAM for short: a model that explains whether people start using a technology from two beliefs: how useful they find it and how easy they find it to use.

        **Four things.** Many models followed. Viswanath Venkatesh, Michael Morris, Gordon Davis and Fred Davis (2003) compared eight of them, TAM among them, on 215 people in four organizations, each asked three times in six months. The eight models accounted for between 17% and 53% of the differences in how strongly people intended to use a system. A model built from their parts accounted for 69%, and for 70% in two other organizations. Its four things are performance expectancy, how strongly a person believes that the system will help to do the job better; effort expectancy, "the degree of ease associated with the use of the system"; social influence, how strongly a person believes that people who matter think the person should use the system; and facilitating conditions, whether help and the right equipment are at hand. The first three act on the intention to use a system. Facilitating conditions act on use itself: help at hand does not make people want a system more, but it makes it easier to keep using it. How strong each link is changes with gender, age, experience and whether the use is voluntary. That is **UTAUT**: a model that combines the technology acceptance model with seven other models; it predicts whether people use a technology from the gain they expect, the effort they expect, what important others think and the help at hand.

        **Measured with statements.** Rensis Likert (1932) let people respond to statements with one of five answers, from strongly approve to strongly disapprove, and gave the answers the numbers 1 to 5. Davis and Venkatesh used seven steps. One statement on its own is a Likert item. The score of a person on one belief is the mean, or the sum, of the answers to all the statements about that belief, so that a single statement that someone reads differently weighs less. That is a **Likert scale**: a set of statements that people rate on the same steps, for example from 1, strongly disagree, to 7, strongly agree, with the mean or the sum of the ratings as the score.

        **What it does not say.** Izak Benbasat and Henri Barki (2007) warned that all the attention for TAM "has created an illusion of progress in knowledge accumulation", with "very little research effort going into investigating what actually makes a system useful". TAM says that usefulness matters, not what makes a system useful to these people. And a questionnaire measures what people say: Davis named that limit too, since the use in the study at IBM was what people reported. For AI systems, later studies add trust and risk, as Zheng and colleagues did.

        The picture shows both models.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        In the technology acceptance model, the arrow from usefulness to use is thick and the one from ease of use is thin: in the study at IBM, ease of use mostly worked through usefulness. In UTAUT, facilitating conditions skip the intention and point to use itself.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **technology acceptance model** | tek-NOL-uh-jee ak-SEP-tunss MOD-ul | a model that explains whether people start using a technology from two beliefs: how useful they find it and how easy they find it to use | `fit(X, y, lr, steps)` |
        | **UTAUT** | YOO-tee-AY-yoo-tee | a model that combines the technology acceptance model with seven other models; it predicts whether people use a technology from the gain they expect, the effort they expect, what important others think and the help at hand | — |
        | **Likert scale** | LICK-ert SKAYL | a set of statements that people rate on the same steps, for example from 1, strongly disagree, to 7, strongly agree, with the mean or the sum of the ratings as the score | `scores(answers)` |
        """),
        L.watch_out("The eight people, their answers and their intentions in the pictures are made up by the course. A weight from a questionnaire shows what goes along with what among the people who answered; it does not prove that a better score causes more use."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out whether people will take up a system, and what holds them back:

    1. Write a few statements for each belief you want to measure, such as how useful the system is and how easy it is to use, all with the same steps, such as 1 to 7.
    2. Ask the people who would use the system, and give each person a score for each belief: the mean of the answers to its statements.
    3. Ask, with statements too, how strongly each person intends to use the system, and later, if you can, measure how much they really use it.
    4. Fit a linear regression from the scores to the intention, and compare the weights: all scores are on the same steps.
    5. Work first on the belief with the most weight, often usefulness, and keep in mind that a questionnaire measures what people say, not what they do.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    With the weights from the study at IBM, 0.57 for usefulness and 0.07 for ease of use, you can compare two systems for the same person. The first is useful but hard to use: a score of 6 for usefulness and 3 for ease of use. The second is easy to use but hardly useful: 3 and 6. `X @ w` gives a prediction for each row of `X`. The `b` is left out: it adds the same number to both rows, so it drops out of the difference. Run the cell.
    """)
    return


@app.cell
def example_systems():
    import numpy as np

    w = np.array([0.57, 0.07])
    X = np.array([[6, 3], [3, 6]])
    print(X @ w)
    print(round(X[0] @ w - X[1] @ w, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The useful but hard system gets a prediction 1.5 steps higher, although the two systems have the same two scores, only swapped. A step more usefulness counts about eight times as much as a step more ease of use: 0.57 against 0.07. In Exercise 1, you score a questionnaire, one score for each person. In Exercise 2, you find the weights yourself, from the scores of eight made-up people.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_scores():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One score for each person

        `scores(answers)` gives the scale score of each person: the mean of the answers of that person. `answers` has a row for each person and a column for each statement, with answers from 1 to 7. After `import numpy as np`, `np.array` turns it into the array `a`. Replace the `...`.

        The check calls `scores([[7, 6, 6, 5], [2, 3, 1, 2]])`, which should give `[6.0, 2.0]`. Then `scores([[4, 4, 5, 5], [7, 7, 7, 7], [1, 2, 2, 1]])`, which should give `[4.5, 7.0, 1.5]`, and `scores([[3, 5, 4, 6]])`, which should give `[4.5]`. Then questionnaires with more statements.
        """),
        L.task("Give the mean of the answers in each row."),
    ])
    return


@app.cell(hide_code=True)
def exercise_scores():
    box_scores = L.code_box("scores", lines=7)
    box_scores
    return (box_scores,)


@app.cell(hide_code=True)
def check_scores(box_scores):
    result_scores = L.check("scores", box_scores.value)
    result_scores
    return (result_scores,)


@app.cell(hide_code=True)
def hints_scores():
    L.hints(
        "scores",
        [
            "`a` has a row for each person. `a.mean()` takes the mean of all the numbers at once. With `axis`, `mean` works in one direction only: `axis=0` goes down each column and gives a mean for each statement. Which `axis` gives one number for each row?",
            "Check by hand with `scores([[1, 3], [5, 7], [2, 2]])`: the first person answered 1 and 3, a mean of 2; the second 5 and 7, a mean of 6; the third 2 and 2. So the check expects `[2.0, 6.0, 2.0]`.",
            "`    return ___`",
        ],
        why="`a.mean(axis=1)` takes the mean along each row, so each person gets one number, on the same steps as the answers. `a.mean(axis=0)` gives a mean for each statement, which helps to spot a statement that people read differently, but it is not a score for each person. `a.sum(axis=1) / 4` only works for exactly four statements; dividing by the number of columns, `a.shape[1]`, works for any number.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fit():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which belief carries the weight?

        `fit(X, y, lr, steps)` finds with gradient descent the weights that predict how strongly people intend to use a system, as in [Linear regression on many features](/course/open/ml-linear-regression-numpy?lang=en). `X` has a row for each person and a column for each score, such as usefulness and ease of use; `y` has the intention of each person. After `import numpy as np`, `np.array` turns both into arrays. `w = np.zeros(X.shape[1])` gives a weight of 0 for each column, and `b` starts at 0. The `for` loop takes `steps` steps, counted by `step` with `range`. In each step, `r` should hold the residuals: the intentions minus the predictions of the model, for every person at once. From `r` come the slopes `grad_w` and `grad_b`, with `len(y)` and `r.mean()`, and each step moves `w` and `b` a little downhill, by the learning rate `lr`. Replace the `...`.

        The check calls `fit([[2], [0], [-2]], [1, 0, -1], 0.1, 100)`, which should give `([0.5], 0.0)`: the weights in `w`, then `b`. Then `fit([[1, 1], [-1, 0], [0, -1]], [2, -1, -1], 0.1, 500)`, which should give `([1.0, 1.0], 0.0)`, and `fit([[2, 1], [-2, -1], [0, 1], [0, -1]], [2, -2, 0, 0], 0.1, 500)`, which should give `([1.0, 0.0], 0.0)`: there, the intention follows the first score, and the second score adds nothing. These scores and intentions are measured from the middle of the scale, so that 0 means neither agree nor disagree. Then scores on the steps from 1 to 7 themselves.
        """),
        L.task("Give the residuals: the intentions minus the predictions."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fit():
    box_fit = L.code_box("fit", lines=16)
    box_fit
    return (box_fit,)


@app.cell(hide_code=True)
def check_fit(box_fit):
    result_fit = L.check("fit", box_fit.value)
    result_fit
    return (result_fit,)


@app.cell(hide_code=True)
def hints_fit():
    L.hints(
        "fit",
        [
            "The predictions of the model for all people at once are `X @ w + b`. A residual is what is left of an intention in `y` once the prediction is taken off, and `r` holds the residuals of all people. In which order do the two go?",
            "Check by hand with a single step: `fit([[2], [0], [-2]], [1, 0, -1], 0.1, 1)`. With `w` and `b` at 0, every prediction is 0, so the residuals are the intentions themselves: 1, 0 and −1. Then `grad_w` is −2 × (1 × 2 + 0 × 0 + (−1) × (−2)) / 3, which is −8/3, and one step makes `w` 0.1 × 8/3. So the check expects `([0.2667], 0.0)`.",
            "`        r = ___`",
        ],
        why="`y - (X @ w + b)` takes the prediction of the model away from each intention, so `r` is above 0 where the model predicts too low, and with the slopes as they stand, each step goes downhill. `y - X @ w` leaves out `b`: on scores measured from the middle of the scale, the best `b` is 0 and stays 0 in every step, so it gives the same, but on scores from 1 to 7, the weights then have to make up for the missing `b`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. What to work on first

    Use what the pictures of Exercises 1 and 2 showed, and the guess at the start.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="A team built an AI tool that writes draft letters for doctors. On a questionnaire with seven steps, the doctors give it a mean of 6.1 for ease of use and 2.8 for usefulness, and few of them use it. What should the team work on first?",
        options={
            "easier": "Making it even easier to use, with fewer clicks",
            "boss": "A message from the head of the department that everyone has to use it",
            "right": "What the tool does for the work of the doctors, so that it saves them time",
            "help": "A help desk and a course, since with help at hand, doctors keep using a tool, even one they find hard to use",
        },
        correct="right",
        why={
            "right": "Right: at IBM and in the picture of Exercise 2, usefulness carried the weight, and ease of use added little once usefulness was in the model. A mean of 2.8 for usefulness is where this tool falls short. What would make it save the doctors time?",
            "easier": "With a mean of 6.1, the tool is already easy to use. In the picture of Exercise 2, what weight did ease of use get once usefulness was in the model too?",
            "boss": "An order can make people open a tool, but it does not make the tool more useful, and the score of 2.8 for usefulness stays where it is. Which of the two scores falls short here?",
            "help": "In UTAUT, help at hand acts on use, but this tool is already easy to use, with a mean of 6.1, and help with using it does not make it more useful. Which of the two scores falls short?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en), people already used a system, and the question was when to follow it. Acceptance comes before that: whether people take up a system at all. The technology acceptance model and UTAUT say that the gain people expect weighs the most. You measured beliefs the way these studies do, with a Likert scale, and found the weights with the gradient descent of [Linear regression on many features](/course/open/ml-linear-regression-numpy?lang=en). A questionnaire shows what people believe a system does for them. In *What users think the system does: mental models*, you look at what they believe about how it works.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_fit, result_scores):
    L.wrap_up(result_scores, result_fit, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
