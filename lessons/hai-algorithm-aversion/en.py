# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-algorithm-aversion. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-algorithm-aversion", "en")
    C = L.checks   # extra and woa, the made-up rounds and guesses, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_appropriate():
    quick_appropriate = L.choice(
        "quick-appropriate",
        question="A navigation app is right on 14 of 20 trips. Which person relies on it appropriately?",
        options={
            "always": "A person who follows it on all 20 trips",
            "random": "A person who follows it on 14 trips, picked at random",
            "right": "A person who follows it on the trips where it is right, and not on the others",
            "never": "A person who never follows it, since an app that is wrong on 6 of the 20 trips cannot be trusted on any trip",
        },
        correct="right",
        why={
            "right": "Right: appropriate reliance is decided case by case, following the good advice and skipping the wrong advice. In this lesson, you look at two things that push people away from it: seeing an algorithm make a mistake, and the label \"algorithm\" on a piece of advice.",
            "always": "On all 20 trips, this person follows the wrong advice on 6 trips as well. Which person skips those? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
            "random": "Following on 14 trips matches how often the app is right, so this trust is calibrated on average. But are they the right 14 trips? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
            "never": "Never following skips the 14 trips where the app is right as well. Which person keeps those and skips only the wrong ones? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
        },
    )
    quick_appropriate
    return (quick_appropriate,)


@app.cell(hide_code=True)
def quick_check_disuse():
    quick_disuse = L.choice(
        "quick-disuse",
        question="Nurses who have heard many false alarms start to ignore the alarms of a monitor, the real ones too. What did Raja Parasuraman and Victor Riley (1997) call this?",
        options={
            "right": "Disuse: neglecting automation, here after false alarms",
            "misuse": "Misuse: relying on automation too much",
            "appropriate": "Appropriate reliance",
            "calibrated": "Calibrated trust, since the nurses lower their trust to match an alarm that is often wrong, which is what the alarm deserves",
        },
        correct="right",
        why={
            "right": "Right: \"Disuse, or the neglect or underutilization of automation, is commonly caused by alarms that activate falsely,\" wrote Parasuraman and Riley. Algorithm aversion, in this lesson, is a turn away from a system too: after a single mistake that people saw, even when the system is still better than they are.",
            "misuse": "Misuse is the opposite: relying on automation too much. What do the nurses do with the alarms? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
            "appropriate": "Appropriate reliance would mean responding to the real alarms and not to the false ones. Do the nurses do that? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
            "calibrated": "Less trust in an alarm that is often wrong can be calibrated, but ignoring the real alarms goes too far. What is the name for neglecting automation? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
        },
    )
    quick_disuse
    return (quick_disuse,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Nikhil Agarwal and colleagues had 227 radiologists read chest X-rays, some of them with the prediction of an AI system beside the image. The AI was more accurate than 78% of the radiologists. Yet with its help, the radiologists did not get better on average: AI assistance "does not improve radiologists' average diagnostic quality", the researchers write. One reason they found: the radiologists "underweight AI predictions", which the paper calls automation neglect. The paper is a working paper, revised in 2026, and has not appeared in a journal yet. In *Following the machine when it is wrong*, people followed a machine too much; here, people follow a machine that is better than most of them too little.

    **An everyday example.** A navigation app sends you on a detour that turns out slower, once. From then on, you take your own route, even on the days when the app would have saved you time. The one mistake you saw counts for more than the many trips where the app was right.
    """)
    return


@app.cell(hide_code=True)
def predict_adjust():
    guess_adjust = L.guess(
        "adjust",
        question="Berkeley Dietvorst, Joseph Simmons and Cade Massey (2018) had people forecast the percentile of high-school students on a math test: a percentile of 80 means that 80% of the students scored lower. A model helped, and it was off by 17.5 percentiles on average. When people could only choose between the model's forecasts as they were and their own forecasts, 32% chose the model. How many chose the model when they could adjust each of its forecasts by up to 10 percentiles? Answer before you read on.",
        options={
            "same": "About a third, as before",
            "half": "About half",
            "right": "About three quarters",
            "fewer": "Fewer than a third, since being able to change the forecasts reminds people that the model makes mistakes",
        },
        reveal="**About three quarters: 76%.** \"Only 32% of participants in the can't-change condition chose to use the model's forecasts,\" write Dietvorst and colleagues, against 76% of the people who could adjust them. In a second study, even a limit of 2 percentiles worked: 68% chose the model, against 47%. The people who could adjust made some of the model's forecasts worse: \"Participants in our studies did often worsen the algorithm's forecasts when given the ability to adjust them.\" But because far more of them used the model, their errors were smaller overall.",
    )
    guess_adjust
    return (guess_adjust,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Seeing it err.** "Research shows that evidence-based algorithms more accurately predict the future than do human forecasters," wrote Berkeley Dietvorst, Joseph Simmons and Cade Massey (2015). "Yet when forecasters are deciding whether to use a human forecaster or a statistical algorithm, they often choose the human forecaster." In five studies, they had people forecast how well applicants for a business degree would do, or how US states ranked by the number of airline passengers. First, the participants saw the forecasts of a model, of a human, of both, or of neither, with the right answers. Then they chose whether their bonus would depend on the forecasts of the model or of the human. "Participants who saw the algorithm perform were less confident in it, and less likely to choose it over an inferior human forecaster." That held even for those who saw the model do better, and most people who saw both did: 610 of 741 across the five studies. In the task with the applicants, the humans made 15 to 29% more error than the model. The authors explain it like this: "people more quickly lose confidence in algorithmic than human forecasters after seeing them make the same mistake." That is **algorithm aversion**: the tendency of people to stop trusting an algorithm after seeing it make a mistake, even when it is still more accurate than a human.

        **The other way round.** Jennifer Logg, Julia Minson and Don Moore (2019) found the opposite: "lay people adhere more to advice when they think it comes from an algorithm". In their first experiment, people estimated the weight of a person in a photo. Then they got advice and could give a new estimate. Everyone got the same advice, 163 pounds, while the real weight was 164 pounds. Only the label differed: half of the people read that the advice came from other people, half that it came from an algorithm. In truth, it was the average estimate of 415 earlier participants. The researchers measured the weight of advice: the share of the way from the first estimate to the advice that a person moved, 0 for keeping the first estimate and 1 for taking over the advice. With the label algorithm, people moved 0.45 of the way on average; with the label other people, 0.30. Researchers whom Logg and colleagues asked beforehand "predicted the opposite result". When people chose whose estimate would set their bonus, 66% chose the algorithm's estimate over their own, and 88% chose it over the estimate of another participant. Experts were different: national security professionals took little advice from any source, and "the experts heavily discounted all advice sources". That is **algorithm appreciation**: the tendency of people to follow advice more when they think it comes from an algorithm than when the same advice comes from people.

        **Which one shows up.** The two findings fit together: in the experiments of Logg, people had not seen the algorithm make a mistake; in those of Dietvorst, they had. The task matters as well. Noah Castelo, Maarten Bos and Donald Lehmann (2019) found that "consumers trust algorithms more for objective tasks that involve quantifiable and measurable facts", and less for tasks that seem to need a human, such as choosing whom to hire. And Eric Bogert and colleagues (2021) found that people rely more on an algorithm than on the guesses of other people as a task gets harder. Turning away from a formula usually costs something. William Grove and Paul Meehl (1996) summed up 136 studies that compared a formula with the judgment of experts such as doctors and psychologists: in 64, the formula did better, in 64, the two were about equally accurate, and in 8, the expert did better. As the guess showed, a little control can bring people back to a better algorithm.

        The picture puts the two effects side by side.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The top track only shows the direction of the effect. The bottom track shows the numbers of the experiment with the photo: the same advice moved people further when it carried the label algorithm.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **algorithm aversion** | AL-guh-rith-um uh-VUR-zhun | the tendency of people to stop trusting an algorithm after seeing it make a mistake, even when it is still more accurate than a human | `extra(model, human, truth)` |
        | **algorithm appreciation** | AL-guh-rith-um uh-pree-shee-AY-shun | the tendency of people to follow advice more when they think it comes from an algorithm than when the same advice comes from people | `woa(first, advice, final)` |
        """),
        L.watch_out("The rounds, the forecasts, the jar of sweets and the guessers in the pictures are made up by the course. The weight of advice of one person can fall below 0, for someone who moves away from the advice, or rise above 1, for someone who moves past it."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out whether people use an algorithm too little or too much:

    1. Collect cases where you learn the right answer afterwards, with the forecasts of the algorithm and of people.
    2. Compare their average errors: how much more error does the one make than the other, as a share?
    3. Look at the order of the cases: one big early miss can make the better forecaster look worse for a while.
    4. To see how much people use advice, note for each person the first estimate, the advice and the final estimate, and work out the share of the way the person moved.
    5. Compare that share between setups, such as two labels, or with and without being allowed to adjust.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    On the 10 made-up rounds of the pictures, a model and a human forecast the percentile of 10 made-up applicants on a test. `truth` holds the right answers. `abs` turns each difference into a distance without a sign, so `abs(model - truth)` is the error of each forecast of the model, and `.max()` gives the largest number of an array. Run the cell.
    """)
    return


@app.cell
def example_rounds():
    import numpy as np

    truth = np.array([62, 35, 80, 47, 71, 55, 28, 90, 66, 40])
    model = np.array([70, 80, 68, 57, 56, 64, 42, 79, 50, 50])
    human = np.array([42, 50, 62, 69, 55, 74, 49, 73, 80, 58])

    print(abs(model - truth))
    print(abs(human - truth))
    print(abs(model - truth).max(), abs(human - truth).max())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The model's errors add up to 150, the human's to 180: over all 10 rounds, the model is better. But the model's miss in round 2, 45 percentiles, is bigger than any miss of the human, which is 22 at most. Someone who stopped watching after round 2 would think the human is better. In Exercise 1, you work out how much more error the human makes than the model, as a share, and the picture shows how that changes round by round. In Exercise 2, you work out how far people moved toward the same advice.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_extra():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How much better is the model?

        `extra(model, human, truth)` gives how much more error the human makes than the model, as a share: `0.2` means 20% more, and a number below 0 means that the human makes less error. `model` has the forecasts of the model, `human` the forecasts of the human, and `truth` the right answers. After `import numpy as np`, `np.array` turns the three lists into the arrays `m`, `h` and `t`, and `abs` gives `model_error` and `human_error`: the error of each forecast. `.mean()` gives the average of an array: `np.array([2, 4]).mean()` gives `3.0`. Replace the `...`.

        The check calls `extra([14, 48], [15, 45], [10, 60])`, which should give `0.25`. Then `extra([74, 16, 49], [76, 26, 39], [70, 20, 45])`, which should give `0.5`, and `extra([12, 46, 96, 22], [5, 60, 75, 50], [10, 50, 90, 30])`, which should give `1.5`. Then cases where the human makes less error than the model.
        """),
        L.task("Give how much more error the human makes than the model, as a share."),
    ])
    return


@app.cell(hide_code=True)
def exercise_extra():
    box_extra = L.code_box("extra", lines=11)
    box_extra
    return (box_extra,)


@app.cell(hide_code=True)
def check_extra(box_extra):
    result_extra = L.check("extra", box_extra.value)
    result_extra
    return (result_extra,)


@app.cell(hide_code=True)
def hints_extra():
    L.hints(
        "extra",
        [
            "`human_error.mean()` is the average error of the human, and `model_error.mean()` that of the model. Dividing the first by the second says how many times as large the human's error is, and 1.2 times as large is 20% more.",
            "Check by hand with `extra([12, 8], [15, 5], [10, 10])`: the model is off by 2 in both rounds, and the human by 5. The human's error is 2.5 times as large, which is 150% more. So the check expects `1.5`.",
            "`    return ___`",
        ],
        why="`human_error.mean() / model_error.mean() - 1` divides the two average errors and takes off 1, so that equal errors give 0. Dividing round by round first, `(human_error / model_error).mean() - 1`, gives another answer when the human's error is not the same multiple of the model's in every round, and it breaks in a round where the model is exactly right: a division by 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_woa():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How far people move toward the advice

        `woa(first, advice, final)` gives the average weight of advice of a group: for each person, the share of the way from the first estimate to the advice that the person moved, averaged over the group. `first` has the first estimate of each person, `advice` the advice that each person got, and `final` the estimate after the advice. After `import numpy as np`, `np.array` makes the arrays `s`, `a` and `f`. `moved` should have the share of each person: 0 for someone who keeps the first estimate, 1 for someone who takes over the advice. The last line averages it with `.mean()`. Replace the `...`.

        The check calls `woa([300, 600], [480, 480], [390, 480])`, which should give `0.75`. Then `woa([40, 80, 20, 60], [50, 50, 50, 50], [45, 50, 20, 55])`, which should give `0.5`, and `woa([10, 30], [20, 10], [20, 25])`, which should give `0.625`. Then people who move away from the advice, or past it.
        """),
        L.task("Give the share of the way to the advice that each person moved."),
    ])
    return


@app.cell(hide_code=True)
def exercise_woa():
    box_woa = L.code_box("woa", lines=10)
    box_woa
    return (box_woa,)


@app.cell(hide_code=True)
def check_woa(box_woa):
    result_woa = L.check("woa", box_woa.value)
    result_woa
    return (result_woa,)


@app.cell(hide_code=True)
def hints_woa():
    L.hints(
        "woa",
        [
            "For each person, `f - s` is how far the person moved, and `a - s` how far the advice was from the first estimate. NumPy works on all people at once. Which of the two goes on top of the division in `moved`?",
            "Check by hand with `woa([100], [200], [125])`: the advice is 100 away from the first estimate, and the person moved 25 toward it. So the check expects `0.25`.",
            "`    moved = ___`",
        ],
        why="`(f - s) / (a - s)` divides how far each person moved by how far the advice was. Both differences keep their sign: someone who moves away from the advice gets a share below 0, and that pulls the average of the group down. With `abs`, that person would count as moving toward the advice.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. Bringing people back to the model

    Use what the pictures of Exercises 1 and 2 showed, and the guess at the start.
    """)
    return


@app.cell(hide_code=True)
def choice_which_step():
    choice_which = L.choice(
        "which",
        question="A hospital wants its doctors to use a model that predicts which patients need extra care. The model is more accurate than the doctors, but they stop using it after a few mistakes. Which step does the research in this lesson support?",
        options={
            "practice": "Let the doctors first watch the model on past cases, mistakes included",
            "right": "Let the doctors adjust each prediction of the model a little",
            "experts": "Leave the choice to the most experienced doctors",
            "hide": "Hide that the predictions come from a model, since people always ignore advice once they know that an algorithm made it",
        },
        correct="right",
        why={
            "right": "Right: in the study of Dietvorst and colleagues (2018), 76% used the model when they could adjust it by up to 10 percentiles, against 32% when they could not, and even 2 percentiles helped. The people who adjusted made some forecasts worse, but used the model far more often. In the picture of Exercise 1, why would watching only the first rounds make the doctors doubt the model?",
            "practice": "Watching the model err is what made people turn away from it in the studies of Dietvorst and colleagues (2015). In the picture of Exercise 1, what did the first two rounds show about the better forecaster?",
            "experts": "In the study of Logg and colleagues, the experts discounted all advice, that of the algorithm too. Would the most experienced doctors follow the model more often, or less?",
            "hide": "In the study of Logg and colleagues, people moved further toward the same advice with the label algorithm, and in the picture of Exercise 2, the label algorithm moved the made-up guessers further as well. Does the label always put people off?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en), the person who never followed the app sat below the line of calibrated trust, and Parasuraman and Riley called neglecting automation disuse; algorithm aversion is one way to end up there, after a single mistake that people saw. In *Following the machine when it is wrong*, people followed a machine into its mistakes. Algorithm appreciation can lead there too, but it is about advice and its label, before anyone has seen the algorithm err. In *Losing a skill to the machine*, you look at what happens to people's own skill when a system does a task for them.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_extra, result_woa):
    L.wrap_up(result_extra, result_woa, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
