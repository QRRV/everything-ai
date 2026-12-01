# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-human-evaluation. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-human-evaluation", "en")
    C = L.checks   # penalty and prefer, the made-up translations and raters, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en) and [Labeling well: guidelines and agreement](/course/open/data-annotation?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_sus():
    quick_sus = L.choice(
        "quick-sus",
        question="After a usability test, each tester answers the ten statements of the System Usability Scale, from 1 to 5. What do the ten answers of one tester give?",
        options={
            "right": "One score from 0 to 100, which is not a percentage",
            "ten": "Ten separate scores, one per statement",
            "share": "The share of the problems that this tester found",
            "mean": "The mean of the ten answers, from 1 to 5, with every statement counted the same way",
        },
        correct="right",
        why={
            "right": "Right: an odd statement adds the answer minus 1, an even one 5 minus the answer, and the sum times 2.5 gives a score from 0 to 100. But one tester's 4 can be another tester's 3: what does that do to a score?",
            "ten": "The SUS adds the ten answers up into one score. Which range does that score have? See [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en).",
            "share": "The share of the problems comes from watching users, about 31% for one user, and the SUS is a questionnaire. What does the questionnaire give? See [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en).",
            "mean": "Half of the statements are negative, so their answers are turned around first, and the sum times 2.5 gives the score. Which range does it have? See [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en).",
        },
    )
    quick_sus
    return (quick_sus,)


@app.cell(hide_code=True)
def quick_check_kappa():
    quick_kappa = L.choice(
        "quick-kappa",
        question="Two annotators agree on 80% of the messages, and by chance they would agree on 60%. What is Cohen's kappa?",
        options={
            "eighty": "0.8, how often they agree",
            "right": "0.5, half the room above chance",
            "twenty": "0.2, the agreement minus chance",
            "ratio": "About 1.33, the agreement divided by chance, since they agree more often than chance",
        },
        correct="right",
        why={
            "right": "Right: (0.8 - 0.6) / (1 - 0.6) = 0.5. Would two people who judge the same answers agree more often on scores, or on choices between two answers?",
            "eighty": "80% is how often they agree, and kappa takes chance out. Which part of the room above 60% do they use? See [Labeling well: guidelines and agreement](/course/open/data-annotation?lang=en).",
            "twenty": "0.2 is the agreement above chance, and kappa divides it by the room above chance, 1 - 0.6. What does that give? See [Labeling well: guidelines and agreement](/course/open/data-annotation?lang=en).",
            "ratio": "Kappa does not divide by chance: it divides the agreement above chance by the room above chance. What does (0.8 - 0.6) / (1 - 0.6) give? See [Labeling well: guidelines and agreement](/course/open/data-annotation?lang=en).",
        },
    )
    quick_kappa
    return (quick_kappa,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en), people tried a design. Often the question is about what a system makes: is this translation right, is this answer of a chatbot helpful? A program can count words, but whether a text is good is something people judge. And people judge differently. This lesson shows three ways to ask them, and how to tell how far their answers can be trusted, with the agreement beyond chance from [Labeling well: guidelines and agreement](/course/open/data-annotation?lang=en).

    **An everyday example.** Two friends rate pizza places with stars. One gives almost every place 5 stars, the other never more than 3. Their stars hardly ever match. But ask them which of two places is better, and they agree on nearly every pair.
    """)
    return


@app.cell(hide_code=True)
def predict_ranking():
    guess_ranking = L.guess(
        "ranking",
        question="In 2007, Callison-Burch and colleagues had judges rate translations made by machines in two ways: a score from 1 to 5 for fluency and one for adequacy, how much of the meaning a translation keeps, or a ranking of five translations of the same sentence from best to worst. With which way did two judges agree more often beyond chance? Answer before you read on.",
        options={
            "scores": "With the scores from 1 to 5",
            "same": "About equally with both ways",
            "right": "With the rankings",
            "neither": "With neither: two judges agreed no more often than chance in both ways",
        },
        reveal="**With the rankings.** Kappa, the agreement beyond chance, was 0.250 for fluency and 0.226 for adequacy, against 0.373 for ranking whole sentences. Chance counted as 1 in 5 for a scale of five steps, and as 1 in 3 for a pair of translations: better, the same, or worse. The authors wrote: \"The K values for fluency and adequacy should give us pause about using these metrics in the future.\" Ranking was faster too: 20 seconds for a sentence, against 26 seconds for the two scores. \"This suggests that fluency and adequacy should be replaced with ranking tasks in future evaluation exercises.\"",
    )
    guess_ranking
    return (guess_ranking,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three ways to ask.** **Human evaluation** is judging the output of a model by having people rate or compare it, for example on fluency, correctness, or which of two answers they prefer. The most common way is a score. Callison-Burch and colleagues (2007): "The most widely used methodology when manually evaluating MT is to assign values from two five point scales representing fluency and adequacy." MT stands for translation by machines; fluency runs from "5 = Flawless English" to "1 = Incomprehensible", and adequacy from "5 = All" to "1 = None" of the meaning. Van der Lee and colleagues (2019) went through 89 papers on generated text from two conferences of 2018: "The 5-point Likert scale is the most popular option, but preference ratings are a close second". The trouble with a score: the judges got no clear guidelines for which value to give, and "Because of this many judges either develop their own rules of thumb, or use the scales as relative rather than absolute." One judge's 4 is another judge's 3.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Marking errors.** **MQM** is a scheme, Multidimensional Quality Metrics, in which trained translators mark each error in a translation with its kind and severity; the score follows from the weighted errors. Freitag and colleagues (2021) had professional translators, all native speakers of the language they translated into, mark every error in translations from English into German and from Chinese into English; three translators of a pool of six judged each part of a text. A major error counts 5, a minor error 1, a minor error of punctuation 0.1, and a passage left untranslated 25, so that "segment-level scores can range from 0 (perfect) to 25 (worst)": lower is better. Their result differed from the WMT, a yearly comparison of translation systems: "a substantially different ranking of evaluated systems from the one established by the WMT crowd workers, exhibiting a clear preference for human over machine output." With MQM, the translations by people ranked above all the machines.
        """),
        mo.md(r"""
        **Choosing between two.** **Pairwise comparison** is judging two outputs for the same input side by side and choosing the better one, or a tie; people agree more often on which of two is better than on how good one is. Callison-Burch and colleagues asked: "Rank each whole sentence translation from Best to Worst relative to the other choices (ties are allowed)." A ranking of five translations holds a choice for each pair of them, and it "resulted in much higher inter-annotator agreement." Turning the old scores into choices afterward helped little: "Even when we reassessed fluency and adequacy as relative ranks the agreements increased only minimally." Novikova, Dušek and Rieser (2018) let crowd workers rate outputs relative to each other, on a scale without fixed steps: "RankME significantly improves the reliability and consistency of human ratings compared to traditional evaluation methods." The advice of van der Lee and colleagues: "In sum, we advise to use either multiple-item 7-point Likert scales, or a (continuous) ranking task."
        """),
        mo.md(r"""
        **How far to trust it.** As with labels in [Labeling well: guidelines and agreement](/course/open/data-annotation?lang=en), let two people judge the same outputs, and compute Cohen's kappa. Van der Lee and colleagues found "a median of 4 annotators", but: "Only 12.5% of the papers with a human evaluation reported inter-annotator agreement". In Exercise 1, `penalty(errors, weights)` adds up the weights of the errors of one translation, as MQM does, and in Exercise 2, `prefer(a, b)` turns the scores of one rater into a choice for each question.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **human evaluation** | HYOO-mun ih-val-yoo-AY-shun | judging the output of a model by having people rate or compare it, for example on fluency, correctness, or which of two answers they prefer | — |
        | **MQM** | em-kyoo-EM | a scheme, Multidimensional Quality Metrics, in which trained translators mark each error in a translation with its kind and severity; the score follows from the weighted errors | `penalty(errors, weights)` |
        | **pairwise comparison** | PAIR-wyz kum-PAIR-ih-sun | judging two outputs for the same input side by side and choosing the better one, or a tie; people agree more often on which of two is better than on how good one is | `prefer(a, b)` |
        """),
        L.watch_out("The eight translations and their errors, the two raters and their scores, the worked example and the team of Exercise 3 are made up by the course. The studies and their numbers are real, such as the kappa of 0.373 for ranking and the weights 5 and 1 of MQM."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To judge outputs with people:

    1. Choose what to ask: a score, marked errors, or a choice between two outputs for the same input.
    2. Write guidelines with examples, and let at least two people judge the same outputs, without telling them which system made which.
    3. Turn the answers into a number for each system: a mean score, a sum of weighted errors, or how often the system wins.
    4. Compute how well the people agree beyond chance, report it with who judged, and read the outputs on which they differ.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A translation with three marked errors: one major error of accuracy, where the meaning changed, and two minor errors of fluency, such as a clumsy word order. Each error is a tuple of two strings, its kind and its severity, and `for kind, severity in errors:` takes each tuple apart into its two names. `len(errors)` counts the errors. Run the cell.
    """)
    return


@app.cell
def example_errors():
    errors = [("accuracy", "major"), ("fluency", "minor"), ("fluency", "minor")]
    for kind, severity in errors:
        print(kind, severity)
    print(len(errors))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In each round of the loop, `kind` and `severity` get the two strings of one error. The cell counts 3 errors, but MQM weighs them: 5 + 1 + 1 = 7. In Exercise 1, your `penalty` adds up those weights. In Exercise 2, you turn scores into choices.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_penalty():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Weigh the errors

        `penalty(errors, weights)` gives the MQM penalty of one translation: the sum of the weights of its errors. `errors` is a list of tuples of a kind and a severity, as in the worked example, and `weights` is a dict that gives each severity its weight, such as `{"minor": 1, "major": 5}`. The loop goes through the errors with `for kind, severity in errors:`, and adds to `total`. Replace the `...` with the weight of this error.

        The check calls `penalty([("accuracy", "major"), ("fluency", "minor")], {"minor": 1, "major": 5})`, which should give `6`. Then `penalty([], {"minor": 1, "major": 5})`, which should give `0`, and `penalty([("fluency", "minor"), ("style", "minor"), ("terminology", "minor")], {"minor": 1, "major": 5})`, which should give `3`. Then more cases, with the eight translations of the picture and other weights among them.
        """),
        L.task("Add up the weight of each error, by its severity."),
    ])
    return


@app.cell(hide_code=True)
def exercise_penalty():
    box_penalty = L.code_box("penalty", lines=6)
    box_penalty
    return (box_penalty,)


@app.cell(hide_code=True)
def check_penalty(box_penalty):
    result_penalty = L.check("penalty", box_penalty.value)
    result_penalty
    return (result_penalty,)


@app.cell(hide_code=True)
def hints_penalty():
    L.hints(
        "penalty",
        [
            "`weights` is a dict: `weights[\"minor\"]` gives the weight of a minor error. In each round, `severity` holds the severity of this error, and `total` grows by its weight.",
            "Check by hand with `penalty([(\"accuracy\", \"major\"), (\"accuracy\", \"major\")], {\"minor\": 1, \"major\": 5})`: two major errors weigh 5 each. So the check expects `10`.",
            "`        total = total + ___`",
        ],
        why="`weights[severity]` looks up the weight of the severity of this error, so the same function works for any weights, such as 10 for a major error. In the cases that the check shows first, the weights are always 1 and 5, so a function with those numbers in its own code only shows up as wrong in the other cases.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_prefer():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which of two?

        `prefer(a, b)` turns the scores of one rater into choices: for each question, `"A"` when chatbot A scored higher, `"B"` when B scored higher, and `"tie"` when both scores are the same. `a` and `b` are lists of scores, so `a[i]` and `b[i]` belong to question `i`. The loop goes through `range(len(a))`, starts each `choice` at `"tie"`, sets it to `"A"` when `a[i] > b[i]`, and `choices.append(choice)` adds it to `choices`. Replace the `...` with a condition: B scores higher than A on question `i`.

        The check calls `prefer([5, 2], [3, 4])`, which should give `["A", "B"]`. Then `prefer([1, 4, 3], [2, 2, 5])`, which should give `["B", "A", "B"]`, and `prefer([3], [1])`, which should give `["A"]`. Then more cases, with the two raters of the picture and equal scores among them.
        """),
        L.task("Choose B only when B scores higher than A."),
    ])
    return


@app.cell(hide_code=True)
def exercise_prefer():
    box_prefer = L.code_box("prefer", lines=11)
    box_prefer
    return (box_prefer,)


@app.cell(hide_code=True)
def check_prefer(box_prefer):
    result_prefer = L.check("prefer", box_prefer.value)
    result_prefer
    return (result_prefer,)


@app.cell(hide_code=True)
def hints_prefer():
    L.hints(
        "prefer",
        [
            "`a[i]` is the score of A on question `i`, and `b[i]` that of B. The first `if` sets the choice to `\"A\"` with `>`. Which comparison sets it to `\"B\"`? When both scores are the same, the choice stays `\"tie\"`.",
            "Check by hand with `prefer([2, 4], [4, 4])`: on the first question B scores higher, and on the second both score 4. So the check expects `[\"B\", \"tie\"]`.",
            "`        if ___:`",
        ],
        why="`a[i] < b[i]` is `True` only when B scores higher. With `<=`, two equal scores become a win for B. In the cases that the check shows first, no two scores are the same, so `<=` only shows up as wrong in the other cases.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_method():
    mo.md(r"""
    ### Exercise 3. How to ask?

    Use the three ways to ask people.
    """)
    return


@app.cell(hide_code=True)
def choice_method_cell():
    choice_method = L.choice(
        "method",
        question="A made-up team will compare two versions of its chatbot. Thirty volunteers without any training will judge the answers of both versions to the same 200 questions. Which way of asking fits best?",
        options={
            "score": "Let them give each answer a score from 1 to 5",
            "mqm": "Let them mark each error with its kind and severity",
            "right": "Show both answers side by side and let them pick one, or a tie",
            "guess": "Let them guess for each answer whether a person or a chatbot wrote it",
        },
        correct="right",
        why={
            "right": "Right: a choice between two needs no scale that each volunteer reads in another way, and people agree more often on which of two is better than on how good one is. Would you still compute how well the volunteers agree?",
            "score": "Without training, each volunteer reads the scale in another way: one gives almost everything a 5, another never more than 3. Which way needs no scale at all?",
            "mqm": "Marking errors by kind and severity asks for trained people, such as the professional translators of Freitag and colleagues. Which way can volunteers without training do well?",
            "guess": "Whether a person or a chatbot wrote an answer says nothing about which version answers better. Which way compares the two versions directly?",
        },
    )
    choice_method
    return (choice_method,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en), people tried a design; here, people judged what a system makes. By your `penalty`, system B makes fewer errors than A, 3 against 7, and still scores worse, 11 against 7, since two of its errors change the meaning. By your `prefer`, the two raters choose the same on 9 of the 10 questions, while only 1 of their 20 scores is the same. As in [Labeling well: guidelines and agreement](/course/open/data-annotation?lang=en), kappa takes chance out: 0.83 for the choices, and -0.25 for the scores. Real judges are less tidy than these two: in the study of 2007, turning the scores into choices only raised kappa from 0.250 to 0.281 for fluency, while asking for a ranking from the start raised it to 0.373. In *Project: describe your AI application and test it with people*, you test an application of your own with people.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_method, result_penalty, result_prefer):
    L.wrap_up(result_penalty, result_prefer, choice_method)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
