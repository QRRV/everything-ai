# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-wisdom-of-crowds. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-wisdom-of-crowds", "en")
    C = L.checks   # crowd_error and beaten, the made-up crowds, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en) and [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_team():
    quick_team = L.choice(
        "quick-team",
        question="In that lesson, a team of a person and an AI could beat both of them alone. What did that need?",
        options={
            "right": "That the two make different mistakes, and the team knows whom to trust when",
            "more": "That the AI gets more right than the person",
            "always": "That the team always follows the AI",
            "together": "Nothing more than putting a person and an AI together, since two members always know more than one, whatever mistakes each of them makes",
        },
        correct="right",
        why={
            "right": "Right: that is complementarity, and it needs different mistakes. In this lesson, a crowd does not pick one of its members: it averages many guesses, and their different errors cancel.",
            "more": "The AI got 14 of 20 right and the person 13, but a better member alone does not make a team beat both. In what did the two have to differ? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
            "always": "A team that always follows the AI gets exactly what the AI gets. When did the team follow the person? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
            "together": "In a review of 106 experiments, teams of a person and an AI did worse on average than the better of the two alone. What does a team need to beat both? See [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en).",
        },
    )
    quick_team
    return (quick_team,)


@app.cell(hide_code=True)
def quick_check_median():
    quick_median = L.choice(
        "quick-median",
        question="20 judges guess how many marbles are in a jar, and one of them types 8000 instead of 800. What happens to the mean and the median of the 20 guesses?",
        options={
            "same": "Both go up by the same amount",
            "right": "The mean jumps up, and the median hardly moves",
            "median": "The median jumps up, and the mean hardly moves",
            "neither": "Neither moves much, since one guess among twenty counts for only a twentieth of the result, in the mean as in the median",
        },
        correct="right",
        why={
            "right": "Right: the typo adds 7,200 to the sum, so the mean of the 20 goes up by 360, while the median still looks at the two middle guesses. In this lesson, you meet both: Francis Galton took the middlemost guess of a crowd, and the exercises take the average.",
            "same": "The median only looks at the middle values once you sort them, and a typo at the top does not change the middle. Which of the two does one outlier pull? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "median": "It is the other way around: the mean adds up all values, so one outlier pulls it, while the middle of the sorted values hardly changes. Which of the two moves? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "neither": "A twentieth of 7,200 extra is still 360 extra in the mean, while the median only looks at the middle. Which of the two moves? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
        },
    )
    quick_median
    return (quick_median,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Ask one person how many marbles are in a jar, and the guess can be far off. Ask 40 people, and take the average of their guesses: often, it lies closer to the truth than most of the single guesses. AI uses the same trick: many systems average the outputs of several models, and many forecasts average many forecasters. But it only works under one condition, and that condition is easy to miss. In this lesson, you work out how far the average of a crowd lies from the truth, and you find out why a crowd whose judges share an error stays wrong, however large it grows.

    **An everyday example.** Five people time the same runner with a stopwatch. Some press a little too early, others a little too late, and the average of their five times lies closer to the real time than most of the single watches. But if all five watches run 2 seconds slow, no average fixes that.
    """)
    return


@app.cell(hide_code=True)
def predict_ox():
    guess_ox = L.guess(
        "ox",
        question="In 1907, Francis Galton wrote about a contest at a cattle show in Plymouth, England. For sixpence, visitors could write on a card what an ox would weigh after it was slaughtered and dressed. Galton took the 787 readable cards, and the middlemost guess: half of the guesses were lower, half higher. How far was it from the real weight? Answer before you read on.",
        options={
            "five": "Off by about 5%",
            "fifteen": "Off by about 15%",
            "right": "Off by less than 1%",
            "far": "Off by more than 25%, since most visitors were no butchers, and their guesses ran from far too low to far too high",
        },
        reveal="**Less than 1%.** Galton wrote that \"the middlemost estimate expresses the vox populi\", the voice of the people, and reported it as 1207 pounds, against a real weight of 1198 pounds. In 2014, Kenneth Wallis went back to Galton's own papers and found two small slips: the ox weighed 1197 pounds, and the middlemost guess was 1208. \"So the true error in the middlemost estimate is 11 lb.\": still under 1%. The average of all the guesses, which Galton worked out in a later letter, was 1197 pounds. In the words of Wallis: \"the mean estimate has zero error.\"",
    )
    guess_ox
    return (guess_ox,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Errors that cancel.** Each guess is the truth plus an error. One judge guesses too high, another too low, and in the average, the errors cancel: the more judges, the more they cancel. That is the **wisdom of crowds**: the effect that the average of many independent guesses often lies closer to the truth than most of the single guesses, because their errors cancel. In 2004, James Surowiecki wrote a book with that title, and named four things a wise crowd needs: different opinions, judges who decide independently, judges who draw on what they know themselves, and a way to combine their answers, such as the average.

        **Only independent errors cancel.** Part of an error can be shared: all judges heard the same wrong hint, or all watches run 2 seconds slow. That part is in every guess, so it stays in the average, however many judges you add. Judges can start sharing their errors without noticing, just by hearing each other. In 2011, Jan Lorenz and colleagues let 144 people answer questions with a number, and showed some of them what the others had answered. They wrote: "even mild social influence can undermine the wisdom of crowd effect in simple estimation tasks." The answers moved closer together, while the crowd hardly got closer to the truth. And still: "the convergence of estimates significantly boosts individuals' confidence."

        **Many models.** AI uses the same idea: an ensemble averages the outputs of several models. In 1995, Anders Krogh and Jesper Vedelsby showed that the error of such an average is the average error of the models minus how much they disagree, and concluded: "We want the networks to disagree!" Models trained on the same data, or built the same way, tend to make the same mistakes. In 2025, Elliot Kim and colleagues compared more than 350 language models: on one leaderboard, "models agree 60% of the time when both models err". In 2024, Philipp Schoenegger and colleagues averaged the forecasts of 12 language models on 31 questions, and found them about as accurate as a crowd of 925 human forecasters.

        **People and AI in one crowd.** A crowd of people and AI systems gains most when their errors differ. Mark Steyvers and colleagues (2022) found that people and machine classifiers make different kinds of errors, and wrote: "Effective AI advice should not only be accurate but also be as independent as possible from human judgment." In the study of Schoenegger and colleagues, two of the models got better when they saw the median forecast of the people, but simply averaging the forecasts of the people and of the machines did better still.

        **Smarter together.** A crowd that guesses well is one form of **collective intelligence**: what a group knows or can do together beyond what its members can alone, such as the average guess of a crowd, an encyclopedia written by thousands of people, or a team of people and AI systems. Thomas Malone of MIT put it like this: "I'd define collective intelligence as groups of individuals acting collectively in ways that seem intelligent." In 2010, Anita Williams Woolley and colleagues gave 699 people tasks in groups, and found a factor for how well a group did that "is not strongly correlated with the average or maximum individual intelligence of group members". Not everyone agrees that this factor exists: Marcus Credé and Garett Howardson (2017) found too little support for it in the same kind of data.

        The picture shows the two crowds of this lesson: 40 made-up judges guess how many marbles are in a jar that holds 800.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        On their own, the errors of the judges cancel, and the average lies 4 from the truth. When all of them are 90 too high, the average lies 86 from the truth: the own errors still cancel, and the shared one does not.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **collective intelligence** | kuh-LEK-tiv in-TEL-uh-junss | what a group knows or can do together beyond what its members can alone, such as the average guess of a crowd, an encyclopedia written by thousands of people, or a team of people and AI systems | — |
        | **wisdom of crowds** | WIZ-dum uv KROWDZ | the effect that the average of many independent guesses often lies closer to the truth than most of the single guesses, because their errors cancel | `crowd_error(guesses, truth)` |
        """),
        L.watch_out("The marbles, the jar and the judges in the pictures are made up by the course. A crowd is not always wise: the average only helps when the judges know something about the question and their errors are independent."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out what a crowd knows:

    1. Let each judge guess without seeing the guesses of the others.
    2. Take the average of all guesses: that is the guess of the crowd.
    3. Compare: how far does the guess of the crowd lie from the truth, and how many single judges are farther away?
    4. Ask which part of the errors the judges may share, such as the same source, the same training data or the same hint: that part stays in the average, however many judges you add.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Each of 1,000 made-up judges gets an own error: a whole number from −200 to 200, drawn by a random number generator, as in [Random numbers and seeds](/course/open/np-random?lang=en). The cell averages the errors of the first 5 judges, of the first 50 and of all 1,000, and at the end, of all 1,000 with a shared error of 90 on top. Run the cell.
    """)
    return


@app.cell
def example_errors():
    import numpy as np

    rng = np.random.default_rng(787)
    own = rng.integers(-200, 201, size=1000)

    print(own[:5].mean())
    print(own[:50].mean())
    print(own.mean())
    print((90 + own).mean())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The average of the own errors shrinks toward 0: −62.8 with 5 judges, −21.9 with 50, and −0.016 with 1,000. The shared error does not shrink: with it, the average is 89.984, almost exactly 90. In Exercise 1, you work out how far the guess of a crowd lies from the truth. In Exercise 2, you count how many single judges the crowd beats.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_crowd():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How far is the crowd?

        `crowd_error(guesses, truth)` gives how far the guess of the crowd lies from the truth. `guesses` is a list with the guess of each judge, and `truth` is the right answer. The line `import numpy as np` gives NumPy as `np`, and `np.array` turns `guesses` into an array `x`, which has `.mean()`, as in [Describing data: mean, median and spread](/course/open/stats-describe?lang=en). `abs` gives the size of a number without its sign: `abs(-12)` is `12`. Replace the `...`.

        The check calls `crowd_error([900, 700, 860, 780], 800)`, which should give `10.0`. Then `crowd_error([950, 820, 870, 890, 970], 800)`, which should give `100.0`, and `crowd_error([12, 3, 7, 10], 6)`, which should give `2.0`. Then crowds whose average lies below the truth, and crowds of one judge.
        """),
        L.task("Give how far the average of the guesses lies from the truth."),
    ])
    return


@app.cell(hide_code=True)
def exercise_crowd():
    box_crowd = L.code_box("crowd", lines=7)
    box_crowd
    return (box_crowd,)


@app.cell(hide_code=True)
def check_crowd(box_crowd):
    result_crowd = L.check("crowd", box_crowd.value)
    result_crowd
    return (result_crowd,)


@app.cell(hide_code=True)
def hints_crowd():
    L.hints(
        "crowd",
        [
            "`x.mean()` is the guess of the crowd. How far it lies from `truth` is the difference of the two, and `abs` drops the sign, so a crowd 10 too low is as far off as a crowd 10 too high.",
            "Check by hand with `crowd_error([5, 9, 13], 10)`: the average of the three guesses is 9, which lies 1 below the truth. So the check expects `1.0`.",
            "`    return ___`",
        ],
        why="`abs(x.mean() - truth)` first takes the average of all guesses, and then its distance from the truth. The other way around, `abs(x - truth).mean()`, gives how far a single judge lies off on average: there, the errors cannot cancel, since each one has lost its sign first.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_beaten():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How many judges does the crowd beat?

        `beaten(guesses, truth)` gives the share of the judges who are farther from the truth than the crowd. After `import numpy as np`, `x` is `guesses` as an array, and `crowd` is the guess of the crowd: the average. `farther` should be an array with `True` for each judge whose guess lies farther from `truth` than `crowd` does, and `False` for the others. `abs` works on a whole array at once: `abs(np.array([-3, 2]))` gives `array([3, 2])`. And `farther.mean()` gives the share of `True`, since `True` counts as 1 and `False` as 0. Replace the `...`.

        The check calls `beaten([900, 700, 860, 780], 800)`, which should give `1.0`. Then `beaten([950, 820, 870, 890, 970], 800)`, which should give `0.4`, and `beaten([12, 3, 7, 10], 6)`, which should give `0.75`. Then crowds with a judge exactly as far from the truth as the crowd.
        """),
        L.task("Mark each judge who is farther from the truth than the crowd."),
    ])
    return


@app.cell(hide_code=True)
def exercise_beaten():
    box_beaten = L.code_box("beaten", lines=9)
    box_beaten
    return (box_beaten,)


@app.cell(hide_code=True)
def check_beaten(box_beaten):
    result_beaten = L.check("beaten", box_beaten.value)
    result_beaten
    return (result_beaten,)


@app.cell(hide_code=True)
def hints_beaten():
    L.hints(
        "beaten",
        [
            "How far each judge is from `truth` is `abs` of the difference with `x`, for the whole array at once. How far the crowd is, you build the same way with `crowd`. `farther` should be `True` where the distance of the judge is the larger of the two.",
            "Check by hand with `beaten([5, 7, 9], 6)`: the crowd guesses 7, which is 1 from the truth. The judges are 1, 1 and 3 from the truth, and only the last one is farther away than the crowd. So the check expects one third: `0.3333333333333333`.",
            "`    farther = ___`",
        ],
        why="`abs(x - truth) > abs(crowd - truth)` is `True` for each judge whose distance from the truth is larger than the distance of the crowd. A judge exactly as far off as the crowd is not beaten, so the comparison is `>`, not `>=`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. Which judge to add

    Use what the pictures of Exercises 1 and 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_judge():
    choice_which = L.choice(
        "which",
        question="Three language models, trained on the same data, score essays, and you average their scores. Their errors are mostly the same. Which fourth judge makes the average better the most?",
        options={
            "model": "A fourth model, trained on the same data",
            "twice": "The best of the three models, counted twice",
            "right": "A teacher who scores without seeing the scores of the models",
            "after": "A teacher who reads the scores of the models first and then adjusts them, since a teacher who knows what the models think can fix exactly their mistakes",
        },
        correct="right",
        why={
            "right": "Right: the errors of the teacher come from somewhere else, so in the average, they partly cancel against the errors of the models. A fourth model trained on the same data mostly brings the error the three already share, like the judges who all heard the same hint. Would a second teacher who scores alone help as well?",
            "model": "A model trained on the same data mostly makes the same mistakes as the three: in Exercise 1, a shared error stayed in the average, however many judges came in. Which judge brings an own error?",
            "twice": "Counting one model twice adds no new judge: its error just counts twice as hard. Which judge brings an error that the others do not have?",
            "after": "A teacher who sees the scores of the models first gets pulled toward them, and then shares their error, like the people in the study of Lorenz and colleagues who saw what the others had answered. Which teacher keeps an own error?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Human and AI as a team: from symbiosis to hybrid intelligence](/course/open/hai-human-ai-teams?lang=en), a team took either the AI's answer or the person's; here, a crowd averages many guesses, and their errors cancel as far as they are independent. The mean and the median come from [Describing data: mean, median and spread](/course/open/stats-describe?lang=en), and the made-up errors of the worked example from [Random numbers and seeds](/course/open/np-random?lang=en). In *Trust and reliance: when to rely on a system*, you look at when people should follow a system, and when they should not.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_beaten, result_crowd):
    L.wrap_up(result_crowd, result_beaten, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
