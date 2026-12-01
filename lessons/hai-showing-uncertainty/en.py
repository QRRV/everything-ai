# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-showing-uncertainty. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-showing-uncertainty", "en")
    C = L.checks   # out_of and chance_by, the made-up forecasts and bus lines, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Guidelines for AI products: PAIR and HAX](/course/open/hai-design-guidelines?lang=en) and [Logistic regression and the decision boundary](/course/open/ml-logistic-regression?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_guideline():
    quick_guideline = L.choice(
        "quick-guideline",
        question="Guideline 2 of the 18 guidelines asks to make clear how well the system can do what it can do. In which phase does it come?",
        options={
            "right": "Initially, at the start",
            "during": "During interaction",
            "wrong": "When wrong",
            "time": "Over time, once the system has learned from what the user does",
        },
        correct="right",
        why={
            "right": "Right: guideline 1 says what the system can do, and guideline 2 how well, from the first time a person uses it. This lesson is about that second part: how do you show how sure a model is?",
            "during": "During interaction holds the guidelines 3 to 6, such as the right moment and social norms. When should a person learn how well the system works? See [Guidelines for AI products: PAIR and HAX](/course/open/hai-design-guidelines?lang=en).",
            "wrong": "When wrong holds the guidelines 7 to 11, such as easy correction. Guideline 2 comes before any mistake: in which phase? See [Guidelines for AI products: PAIR and HAX](/course/open/hai-design-guidelines?lang=en).",
            "time": "Over time holds the guidelines 12 to 18, such as learning with care. Guideline 2 helps from the very start: in which phase? See [Guidelines for AI products: PAIR and HAX](/course/open/hai-design-guidelines?lang=en).",
        },
    )
    quick_guideline
    return (quick_guideline,)


@app.cell(hide_code=True)
def quick_check_boundary():
    quick_boundary = L.choice(
        "quick-boundary",
        question="A logistic regression model gives an example the probability 0.5. What does that say about the example?",
        options={
            "sure": "The model is sure it is class 1",
            "right": "It lies on the decision boundary: the model is unsure",
            "half": "Half of its features are 0",
            "data": "The model saw too few examples to give it any probability at all, so 0.5 means nothing",
        },
        correct="right",
        why={
            "right": "Right: where the logit is 0, the probability is 0.5, and the model leans to neither class. In this lesson, a product that gets such a probability says that it is unsure. What could it show?",
            "sure": "Class 1 comes above 0.5, and 0.5 lies exactly in between. What lies at 0.5? See [Logistic regression and the decision boundary](/course/open/ml-logistic-regression?lang=en).",
            "half": "The probability comes from the logit, not from how many features are 0. Where is the logit 0? See [Logistic regression and the decision boundary](/course/open/ml-logistic-regression?lang=en).",
            "data": "0.5 is a real probability: the logit is 0, and the model leans to neither class. Where do such examples lie? See [Logistic regression and the decision boundary](/course/open/ml-logistic-regression?lang=en).",
        },
    )
    quick_boundary
    return (quick_boundary,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A weather app says "30% chance of rain". A bus app says that the bus comes in 9 minutes, and it comes after 15. A plant app names a plant for a blurry photo, as sure as for a sharp one. A model such as logistic regression gives a probability, and the product decides how to show it: as a number, a percentage, a word, a picture, or not at all. People read the same chance in different ways, and one number can look more certain than the model is. In [Guidelines for AI products: PAIR and HAX](/course/open/hai-design-guidelines?lang=en), guideline 2 asked to make clear how well the system can do what it can do. This lesson shows ways to do that.

    **An everyday example.** One friend texts "there at 8". Another texts "between 8 and 8:15, most likely around 8:05, and I'll text you if the train is late". Both may arrive at 8:10, but only the second message lets you plan.
    """)
    return


@app.cell(hide_code=True)
def predict_rain():
    guess_rain = L.guess(
        "rain",
        question="750 people in Amsterdam, Athens, Berlin, Milan and New York were asked what \"a 30% chance of rain tomorrow\" means. In New York, two-thirds chose rain on 30% of the days like tomorrow, the meaning forecasters intend. How many chose that reading in the four European cities? Answer before you read on.",
        options={
            "most": "Most of them, as in New York",
            "right": "Only one third to one fifth of them",
            "all": "All of them, since a forecast means the same thing in every city",
            "nobody": "Nobody",
        },
        reveal="**Only one third to one fifth of them.** In New York, \"two-thirds of the respondents in New York chose days\", but \"only one-third to one-fifth of respondents in Amsterdam, Berlin, Milan, and Athens did so.\" In Europe, the reading chosen most was rain for 30% of the time. The same 30% meant different things to different people.",
    )
    guess_rain
    return (guess_rain,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Saying how sure.** A model such as logistic regression gives a probability, such as 0.7. The People + AI Guidebook of Google PAIR, in its chapter Explainability + Trust, names several ways to show it. Categories: "These visualizations categorize confidence values into buckets, such as High / Medium / Low and show the category rather than the numerical value." The few likeliest answers: "This photo might be of New York, Tokyo, or Los Angeles." Or a number: "A common form of this is a simple percentage." The guidebook warns: "Numeric confidence indicators are risky because they presume your users have a good baseline understanding of probability." And: "If it doesn't make an impact on user decision making, consider not showing it."
        """),
        mo.md(r"""
        **Counts out of a group.** Gigerenzer and Hoffrage (1995) gave 60 students in Salzburg 15 problems, such as a medical test, written once with probabilities, such as 1%, 80% and 9.6%, and once as counts: "we simply replaced 1% with '10 out of 1,000,' '80%' with '8 out of 10,' and so on." With counts, 46% of the answers reached the result by the right steps; with probabilities, 16%: "Frequency formats elicited a substantially higher proportion of Bayesian algorithms than probability formats: 46% in the standard menu and 50% in the short menu." A **frequency format** is a way of writing a chance as a count out of a group of cases, such as "7 out of 10" or "on 3 of 10 days like tomorrow" instead of 0.7 or 30%, which many people follow more easily than a probability.
        """),
        mo.md(r"""
        **Out of what?** A count needs its group. In the study of the guess above, Gigerenzer and others (2005) offered readings such as "It will rain tomorrow in 30% of the region.", "It will rain tomorrow for 30% of the time." and "It will rain on 30% of the days like tomorrow." Forecasters mean the days. The authors advise saying it: "Misunderstandings can be easily reduced if a statement specifying the intended reference class is added." So a weather app can say "rain on 3 of 10 days like tomorrow".
        """),
        mo.md(r"""
        **A range, in dots.** Matthew Kay and others (2016) studied apps that say when the bus comes, starting with the users of OneBusAway, an app for bus times: "We surveyed 172 users of OneBusAway." They warn that "a point estimate without uncertainty will often convey a false precision": the app says 9 minutes, and the bus may come after 5 or after 15. They drew the prediction as dots: "We plot the quantile "draws" using a Wilkinsonian dotplot, yielding what we call a quantile dotplot". With 20 dots, each dot stands for one twentieth of the chance, and you count: "knowing there are 50 dots here, if we are willing to miss our bus 3/50 times, we can count 3 dots from the left". In an online study with 541 participants, "They are asked what the chance is that the bus will arrive 10 minutes or earlier." With 20 dots, their answers spread the least, less than with a smooth curve of the chance: "Dotplot-20 has the lowest estimated variance (SD of ~11 percentage points), being about 1.15 times more precise than density plots." More dots did not help: "dotplot-100 has similar variance to density." And the dots "were also rated less visually appealing."
        """),
        mo.md(r"""
        **When the model does not know.** Near a probability of 0.5, a model is unsure: the example lies close to the decision boundary. A product should not guess with confidence then. The guidebook's chapter Errors + Graceful Failure advises: "Explain why a certain result couldn't be given and provide alternative paths forward." And: "When an AI system fails, often the easiest path forward is to let the user take over." Its example: "There's not enough data to predict prices for flights to Paris next year. Try checking again in a month". **Graceful failure** is the way an AI product behaves when it cannot give a good answer: it says that it is unsure or cannot help, and offers a way forward, such as asking for more input or letting the person take over, instead of guessing with confidence. The other side is a risk too: "A misleadingly high confidence, for example, may cause users to blindly accept a result."

        The picture shows one chance written three ways, and one prediction of a bus as one number and as 20 dots.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The probability, the percentage and the count say the same, and only the count names its group. The single dot at 9 minutes hides that the bus may come after 3 minutes, or after 22.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **frequency format** | FREE-kwun-see FOR-mat | a way of writing a chance as a count out of a group of cases, such as "7 out of 10" or "on 3 of 10 days like tomorrow" instead of 0.7 or 30%, which many people follow more easily than a probability | `out_of(p, group)` |
        | **graceful failure** | GRAYS-ful FAYL-yur | the way an AI product behaves when it cannot give a good answer: it says that it is unsure or cannot help, and offers a way forward, such as asking for more input or letting the person take over, instead of guessing with confidence | |
        """),
        L.watch_out("The forecasts, the bus lines and the plant app in this lesson are made up by the course. The numbers of the studies, such as 46% and 16%, are real."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To show how sure an AI product is:

    1. Ask what the person will do with the chance, and leave it out when it changes nothing.
    2. Write a chance as a count out of a group: 0.68 becomes 7 out of 10.
    3. Say what the count is out of, such as days like tomorrow.
    4. Show a range instead of one number, such as 20 dots, and let people count the dots up to the minute they care about.
    5. When the model is unsure, say so and offer a way forward, such as asking for more input or letting the person take over.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The 20 dots of line 12, a made-up bus line: the prediction of when the bus comes, in minutes from now. The loop counts the dots after 12 minutes. Run the cell.
    """)
    return


@app.cell
def example_later():
    dots = [3, 4, 5, 6, 6, 7, 7, 8, 8, 8, 9, 10, 11, 12, 13, 14, 15, 17, 19, 22]
    later = 0
    for dot in dots:
        if dot > 12:
            later += 1
    print(later)
    print(later / len(dots))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    6 of the 20 dots lie after 12 minutes: the chance that the bus of line 12 comes later than that is 0.3, and the chance that it comes within 12 minutes is 0.7. In Exercise 1, you write a chance as a count out of a group. In Exercise 2, you count the dots at a minute or before it: what about a dot that lies exactly at the minute?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_out_of():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A chance as a count

        `out_of(p, group)` gives the probability `p` as a count out of a `group` of cases, such as 7 out of 10. `count` holds that count, a whole number. Replace the `...`.

        The check calls `out_of(0.7, 10)`, which should give `7`. Then `out_of(0.3, 10)`, which should give `3`, and `out_of(0.85, 20)`, which should give `17`. Then more cases, with the four made-up predictions among them.
        """),
        L.task("Give the count out of the group, a whole number."),
    ])
    return


@app.cell(hide_code=True)
def exercise_out_of():
    box_out_of = L.code_box("out_of", lines=4)
    box_out_of
    return (box_out_of,)


@app.cell(hide_code=True)
def check_out_of(box_out_of):
    result_out_of = L.check("out_of", box_out_of.value)
    result_out_of
    return (result_out_of,)


@app.cell(hide_code=True)
def hints_out_of():
    L.hints(
        "out_of",
        [
            "`p` is a share from 0 to 1, and `group` the number of cases. `count` should be a whole number: `round(6.8)` gives `7`.",
            "Check by hand with `out_of(0.68, 10)`: 0.68 of 10 mornings is 6.8, and the closest whole number is 7. So the check expects `7`.",
            "`    count = ___`",
        ],
        why="`round(p * group)` takes the share `p` of the group, and rounds it to the closest whole number. `int(p * group)` cuts off the decimals instead, and gives 6 for 0.68 of 10, where 7 lies closer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chance_by():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Counting the dots

        `chance_by(dots, minute)` gives the chance that the bus comes at the `minute` or earlier. `dots` is the prediction of the app, a list of minutes, such as the 20 dots of a line. The `for` loop goes through each `dot`, and `count` counts the dots that pass the test in the `if` line. The `return` line divides `count` by `len(dots)`, the number of dots. Replace the `...` with the test.

        The check calls `chance_by([6, 8, 9, 12], 10)`, which should give `0.75`. Then `chance_by([3, 5, 11, 14, 15], 10)`, which should give `0.4`, and `chance_by([12, 13], 10)`, which should give `0.0`. Then more cases, with the three made-up lines among them.
        """),
        L.task("Count each dot at the minute or earlier."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chance_by():
    box_chance_by = L.code_box("chance_by", lines=7)
    box_chance_by
    return (box_chance_by,)


@app.cell(hide_code=True)
def check_chance_by(box_chance_by):
    result_chance_by = L.check("chance_by", box_chance_by.value)
    result_chance_by
    return (result_chance_by,)


@app.cell(hide_code=True)
def hints_chance_by():
    L.hints(
        "chance_by",
        [
            "`dot` is one minute of the prediction, and `minute` the minute by which the rider wants the bus. Which comparison is true for a dot before the minute, and for a dot exactly at it?",
            "Check by hand with `chance_by([10, 10, 11], 10)`: two dots lie exactly at minute 10, and one after it. So the check expects `0.6667`.",
            "`        if ___:`",
        ],
        why="`dot <= minute` is true for a dot at the minute or before it. `minute >= dot` says the same. `dot < minute` leaves out the dots exactly at the minute, and is only right when no dot lies there, as in the first cases of the check.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A blurry photo

    Use what you read about graceful failure, and what the pictures of Exercises 1 and 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_plant():
    choice_which = L.choice(
        "which",
        question="A made-up plant app gets a blurry photo. Its model gives 0.38 for the likeliest plant, 0.33 for the second and 0.29 for the third. What should the app show?",
        options={
            "first": "The likeliest plant as its answer, with 38%",
            "right": "That it is not sure, the three plants it is between, and a tip to take a sharper photo",
            "nothing": "An error, and nothing else",
            "high": "The likeliest plant as a sure answer, since three plants on the screen would only confuse the user and make the app look less clever",
        },
        correct="right",
        why={
            "right": "Right: this is graceful failure. The app says that it is unsure, shows the few likeliest answers, and offers a way forward, since a sharper photo may give one plant 0.9. Which of the three parts matters most when a plant may be poisonous?",
            "first": "38% looks like an answer, but the model gives the other two almost as much: 0.33 and 0.29. What would tell the user that the app is unsure?",
            "nothing": "An error on its own leaves the user stuck, with nothing to try. Which way forward could the app offer?",
            "high": "A sure answer where the model is unsure is the misleadingly high confidence that the guidebook warns about: users may accept a wrong plant. What should the app show instead?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Guidelines for AI products: PAIR and HAX](/course/open/hai-design-guidelines?lang=en), guideline 2 asked to make clear how well the system can do what it can do. In [Logistic regression and the decision boundary](/course/open/ml-logistic-regression?lang=en), a model gave a probability, and was unsure at 0.5. Here, you wrote chances as counts out of a group, such as the bus within 10 minutes on 7 of 10 mornings, and counted 20 dots: line 12 comes within 8 minutes in 10 of the 20 dots, 0.5, while one number would say 9 minutes. When the model is unsure, graceful failure says so and offers a way forward. In *Pointing, talking or delegating: styles of interaction*, you compare the ways in which people tell a system what they want.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_chance_by, result_out_of):
    L.wrap_up(result_out_of, result_chance_by, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
