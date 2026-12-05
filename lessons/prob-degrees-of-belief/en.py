# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson prob-degrees-of-belief. Route: course/route/lessen/onzekerheid.yaml. Checks, the weather, the forecasters and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("prob-degrees-of-belief", "en")
    C = L.checks   # the weather, the three forecasters, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Bayes' rule](/course/open/prob-bayes?lang=en) and [Broadcasting](/course/open/np-broadcasting?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bayes():
    quick_bayes = L.choice(
        "quick-bayes",
        question="Bayes' rule takes a prior and new evidence. What does it give back?",
        options={
            "right": "The posterior: your belief after the evidence",
            "stays": "The prior again: evidence changes nothing about a prior",
            "evidence": "The evidence alone: the prior is thrown away",
            "average": "The mean of the prior and the evidence, half and half, whatever the evidence says",
        },
        correct="right",
        why={
            "right": "The posterior is the prior, updated with the evidence. A probability that changes with what you know is a degree of belief: the idea of this lesson.",
            "stays": "With a positive test for a rare illness, the chance of being ill went up, but far less than the test suggests. Did the prior stay where it was? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
            "evidence": "Forgetting the prior has its own name, the base-rate fallacy. What does the rule do with the prior? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
            "average": "Bayes' rule multiplies the prior by how likely the evidence is, and divides by the chance of the evidence. Is that a mean? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
        },
    )
    quick_bayes
    return (quick_bayes,)


@app.cell(hide_code=True)
def quick_check_broadcast():
    quick_broadcast = L.choice(
        "quick-broadcast",
        question="`p` has the shape (3, 7) and `rained` the shape (7,). What shape does `p - rained` have?",
        options={
            "right": "(3, 7)",
            "seven": "(7,)",
            "three": "(3,)",
            "error": "None: the shapes do not fit, so NumPy stops with an error",
        },
        correct="right",
        why={
            "right": "Lined up on the right, 7 and 7 are the same, and the missing length counts as 1 and stretches to 3: `rained` is taken away from every row of `p`. Exercise 2 needs exactly that.",
            "seven": "Broadcasting stretches the smaller shape to the larger one; it never drops a row. How many rows does `p` have? See [Broadcasting](/course/open/np-broadcasting?lang=en).",
            "three": "A subtraction works number by number, and gives as many numbers as the larger array holds. How many is that? See [Broadcasting](/course/open/np-broadcasting?lang=en).",
            "error": "Line the shapes up on the right: 7 against 7, and 3 against nothing. Does a missing length count as 1? See [Broadcasting](/course/open/np-broadcasting?lang=en).",
        },
    )
    quick_broadcast
    return (quick_broadcast,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Tomorrow happens only once. When a weather app says there is a 70% chance of rain tomorrow, it cannot mean that it rains on 70% of all the tomorrows to come: there is only one. The 70% says how sure the forecaster is that it will rain: a **degree of belief**. Many probabilities in AI are of this kind. A model that gives 0.9 for a handwritten 7 says how sure it is about this one picture.

    One day cannot show whether a degree of belief was good: rain on a 70% day proves nothing, and neither does a dry one. Many days can. Of all the days called 70%, did it rain on about 70%? A forecaster for whom that holds at every level has good **calibration**, and the **Brier score** gives every forecaster one number for how good its forecasts were. In this lesson you score three forecasters over three years, and draw a picture that shows which one you can trust.

    **An everyday example.** A friend says "I'm sure" about a lot of things. After a while you know how often it turns out right, and you start to hear "I'm sure" as "probably". You have calibrated your friend: you compared what was said with what happened, many times over.
    """)
    return


@app.cell(hide_code=True)
def predict_meaning():
    guess_meaning = L.guess(
        "meaning",
        question="A weather app says: a 70% chance of rain tomorrow in Utrecht. What does the 70% mean, do you think?",
        options={
            "time": "It will rain during 70% of the day",
            "area": "It will rain on 70% of the region",
            "right": "At any one spot, the chance of rain is 70%",
            "experts": "Seven of the ten forecasters at the weather service expect rain tomorrow",
        },
        reveal="**At any one spot, the chance of rain is 70%.** The KNMI, the Dutch weather service, gives the chance that at least 0.3 mm of rain falls at a fixed spot during the day; the weather service of the United States uses at least 0.01 inch. In a study of 2005, Gigerenzer and others asked people in Amsterdam, Athens, Berlin, Milan and New York what a 30% chance of rain means. In the European cities, the answer chosen most often was rain during 30% of the time, and then rain on 30% of the area; only in New York did most people give the weather service's own reading.",
    )
    guess_meaning
    return (guess_meaning,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## The idea

    **Two readings of a probability.** A probability can be a frequency: a fair die shows a six in about 1 of every 6 throws, in the long run. Or it can be a **degree of belief**: how sure you are of one thing that happens once, from 0 (sure it will not happen) to 1 (sure it will). Bayes' rule changes a degree of belief when evidence comes in: the prior becomes the posterior. Both readings follow the same rules of probability; the next lesson shows why a degree of belief has to.

    **The course's weather service.** Three forecasters give a chance of rain for one spot, every day for three years: 1,095 days. As on a weather app, each forecast is a whole multiple of 10%. The course simulated the weather, so it knows the real chance of rain of every day:

    - the climate forecaster says 40% every day: the share of rainy days over the three years;
    - the careful forecaster says the real chance of each day, rounded to 10%;
    - the bold forecaster starts from the same real chance, and moves it further from 40%: a real chance of 70% becomes 90%, and one of 20% becomes 10%. On almost half the days it says 0% or 100%.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("en"))
    return


@app.cell(hide_code=True)
def text_idea_score():
    mo.md(r"""
    **Scoring forecasts: the Brier score.** Write a forecast as a number p between 0 and 1, and what happened as o: 1 if it rained, 0 if not. The squared difference (p − o)² is 0 for 100% on a rainy day, 0.49 for 70% on a dry day, and 1 for 100% on a dry day. The **Brier score** is the mean of these squared differences over all the days, and the lower, the better. A forecaster who says 50% every day scores 0.25, whatever the weather does. Glenn Brier proposed the score in 1950, for weather forecasts.

    **Calibration.** A forecaster has good **calibration** when what it says is what happens: of all the days called 70%, it rained on about 70%, and the same at every level. A calibration diagram has a dot for every forecast: across, what was said; up, the share of those days on which it rained. The dots of a well calibrated forecaster lie on the diagonal. A forecaster that is too sure has its dots under the diagonal on the right (it said 90%, and it rained less often) and over it on the left.

    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | **degree of belief** | how sure you are of one thing, as a probability from 0 to 1 | a 70% chance of rain tomorrow |
    | **Brier score** | the mean of (p − o)² over many forecasts; lower is better | 0.25 for 50% every day |
    | **calibration** | how well forecasts match what happens: of the days called p, a share p came true | said 70%, it rained on 71% |
    | calibration diagram | a dot for every forecast: across what was said, up what happened | dots on the diagonal |
    | `(p - rained) ** 2` | the squared difference of every day at once | `[0.01 0.49]` |
    | `.mean(axis=1)` | the mean along every row: one number per row | one score per forecaster |
    | `rained[percent == 70]` | the outcomes of the days with the forecast 70%, picked with a boolean mask | `rained[days].mean()` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To score forecasters and check their calibration:

    1. Turn the percentages into numbers between 0 and 1: `p = percent / 100`.
    2. Score: take the mean of `(p - rained) ** 2` over the days; for several forecasters at once, along each row.
    3. Calibrate: for every forecast level, pick the days with that forecast with a boolean mask, and take the mean of `rained` on those days.
    4. Compare: a lower Brier score is better, and dots on the diagonal mean what was said is what happened.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe, on four days. Run the cell.
    """)
    return


@app.cell
def example_four_days():
    import numpy as np

    p = np.array([0.9, 0.7, 0.2, 0.5])   # four forecasts
    rained = np.array([1, 0, 0, 1])      # 1: it rained, 0: it stayed dry
    errors = (p - rained) ** 2
    print(errors)
    print(round(errors.mean(), 4))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The 90% on the first day was nearly right and costs 0.01. The 70% on the dry second day costs 0.49, the most of the four, and the 50% on the fourth day costs 0.25, as 50% always does. The mean, 0.1975, is the Brier score of these four days. The numbers come out as 0.01 and not 0.1 because the difference is squared: a small miss costs very little, and a big one costs a lot.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_brier():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The Brier score

        `brier(p, rained)` gives the Brier score of the forecasts `p`, numbers between 0 and 1, against the outcomes `rained`, 1 for rain and 0 for a dry day: two arrays of the same length. Replace the `...`: `errors` is the squared difference of every day. The `return` line takes the mean with `errors.mean()` and makes a plain number of it with `float`.

        The check calls `brier(week, week_rained)`, where `week` holds the careful forecaster's first week, `[0.6, 0.4, 1.0, 0.2, 0.2, 0.8, 0.0]`, and `week_rained` what happened, `[0, 0, 1, 0, 0, 0, 0]`: about 0.177 should come back. Then four more: sure and right, 50% every day, sure and wrong, and the careful forecaster over all three years.
        """),
        L.task("Square the difference between forecast and outcome, for every day at once."),
    ])
    return


@app.cell(hide_code=True)
def exercise_brier():
    box_brier = L.code_box("brier", lines=3)
    box_brier
    return (box_brier,)


@app.cell(hide_code=True)
def check_brier(box_brier):
    result_brier = L.check("brier", box_brier.value)
    result_brier
    return (result_brier,)


@app.cell(hide_code=True)
def hints_brier():
    L.hints(
        "brier",
        [
            "Step 2 of the recipe, as in the worked example: there too the forecasts were `p` and the outcomes `rained`.",
            "`p - rained` takes the outcome of every day away from its forecast, and `** 2` squares every difference.",
            "`    errors = (p - ___) ** ___`",
        ],
        why="`(p - rained) ** 2` is the squared difference of every day, and `errors.mean()` their mean: 0.177 for the first week, where the 80% on the dry sixth day costs most, 0.64.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_brier_each():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. One score per forecaster

        `brier_each(p, rained)` gives one Brier score per forecaster. `p` has a row per forecaster and a column per day, the shape (3, 1095): the climate, the careful and the bold forecaster, as numbers between 0 and 1. `rained` has one number per day, the shape (1095,), so `p - rained` takes `rained` away from every row, by broadcasting. Replace the two `...`: `errors` is the squared difference of every day of every forecaster, and the function gives back the mean of every row.

        The check calls `brier_each(p, rained)`: three numbers should come back, about 0.240, 0.152 and 0.163. Then three more: two small rows of three days, one row, and the first week of all three forecasters.
        """),
        L.task("Square the differences of the whole matrix, and give back the mean along every row."),
    ])
    return


@app.cell(hide_code=True)
def exercise_brier_each():
    box_brier_each = L.code_box("brier_each", lines=3)
    box_brier_each
    return (box_brier_each,)


@app.cell(hide_code=True)
def check_brier_each(box_brier_each):
    result_brier_each = L.check("brier_each", box_brier_each.value)
    result_brier_each
    return (result_brier_each,)


@app.cell(hide_code=True)
def hints_brier_each():
    L.hints(
        "brier_each",
        [
            "Step 2 of the recipe, for three forecasters at once. The first line is the one of exercise 1: broadcasting makes it work on the whole matrix.",
            "A mean per row goes along each row: `axis=1` leaves one number per row, and `axis=0` one per column.",
            "`    errors = (p - rained) ** 2` and `    return errors.mean(axis=___)`",
        ],
        why="`(p - rained) ** 2` has the shape (3, 1095), and `errors.mean(axis=1)` gives one Brier score per forecaster: 0.240 for climate, 0.152 for careful and 0.163 for bold.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rain_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A dot of the calibration diagram

        `rain_share(percent, rained, level)` gives the share of rainy days among the days on which a forecaster said `level` percent. `percent` holds the forecaster's whole percentages, one per day, and `rained` the outcomes. Replace the two `...`: `days` is the boolean mask of the days on which `percent` equals `level`, and the function gives back the mean of `rained` on those days, as a plain number with `float`.

        The check calls `rain_share(careful, rained, 70)`, where `careful` holds the careful forecaster's 1,095 percentages: about 0.714 should come back. Then four more: the bold forecaster at 100% and at 0%, the climate forecaster at 40%, and five days of which two were called 30%.
        """),
        L.task("Pick the days with this forecast with a boolean mask, and give back the share of them with rain."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rain_share():
    box_rain_share = L.code_box("rain_share", lines=3)
    box_rain_share
    return (box_rain_share,)


@app.cell(hide_code=True)
def check_rain_share(box_rain_share):
    result_rain_share = L.check("rain_share", box_rain_share.value)
    result_rain_share
    return (result_rain_share,)


@app.cell(hide_code=True)
def hints_rain_share():
    L.hints(
        "rain_share",
        [
            "Step 3 of the recipe. A comparison on an array gives a boolean mask: `percent == level` is `True` on the days with that forecast.",
            "`rained[days]` keeps the outcomes of those days only, and the mean of zeros and ones is the share of ones.",
            "`    days = percent == ___` and `    return float(rained[___].mean())`",
        ],
        why="`days = percent == level` marks the days with the forecast, and `rained[days].mean()` is the share of them with rain: 55 of 77, about 0.714, for the careful forecaster at 70%.",
    )
    return


@app.cell(hide_code=True)
def text_bold():
    mo.md(r"""
    ### Exercise 4. What is wrong with the bold forecaster?

    Here is the calibration diagram of the bold forecaster, drawn by the course.
    """)
    return


@app.cell(hide_code=True)
def bold_picture():
    mo.Html(C.bold_html("en"))
    return


@app.cell(hide_code=True)
def choice_bold_cell():
    choice_bold = L.choice(
        "bold",
        question="When the bold forecaster said 100%, it rained on 89% of those days; when it said 0%, on 8%. What is wrong with its forecasts?",
        options={
            "right": "Too sure: further from 40% than the weather was",
            "unsure": "Not sure enough: closer to 40% than the weather was",
            "fine": "Nothing: 89% is close enough to 100%",
            "luck": "Nothing you can tell: three years are too few days to judge a forecaster",
        },
        correct="right",
        why={
            "right": "At both ends the weather was less certain than the forecast: the dots lie under the diagonal on the right and over it on the left. That costs Brier score: 0.163, against 0.152 for the careful forecaster, which said the real chance.",
            "unsure": "A forecaster that is not sure enough says 70% on days when it rains nine times in ten. On which side of the real share do the bold forecaster's 100% and 0% fall?",
            "fine": "On a day called 100%, a dry day costs (1 − 0)² = 1, the most one day can cost. On how many of the 175 days called 100% did it stay dry?",
            "luck": "On 175 days called 100%, it stayed dry 19 times, and on 357 days called 0%, it rained 28 times. Would a forecaster who is right to be that sure see so many surprises?",
        },
    )
    choice_bold
    return (choice_bold,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### How bold is best?

    The slider sets how far a forecaster moves the real chance away from 40%: 0 gives the climate forecaster, 1 the careful one and 1.6 the bold one. Left, the calibration diagram of that forecaster; right, the Brier score at every boldness, with this one marked. Once your `brier` and your `rain_share` pass their checks, the picture uses them.
    """)
    return


@app.cell(hide_code=True)
def explore_boldness():
    explore_bold = mo.ui.slider(C.RANGE[0], C.RANGE[1], step=C.RANGE[2], value=1.6, show_value=True, label="Boldness")
    explore_bold
    return (explore_bold,)


@app.cell(hide_code=True)
def explore_picture(box_brier, box_rain_share, explore_bold):
    mo.Html(C.explore_html(explore_bold.value, L.lang, C.learner_fn("brier", box_brier.value),
                           C.learner_fn("rain_share", box_rain_share.value)))
    return


@app.cell(hide_code=True)
def text_models():
    mo.md(r"""
    ### Models are forecasters too

    A model that gives a probability makes a forecast, and the same tools check it: the Brier score of its probabilities, and a calibration diagram of how often it was right at every probability. In 2017 Guo and others found that large modern models for pictures and text are often too sure, like the bold forecaster: they give a higher probability than how often they turn out right. A small correction after training, learned on extra data, brought them much closer to the diagonal.

    ### Exercise 5. Calibrated, and still the worst
    """)
    return


@app.cell(hide_code=True)
def choice_climate_cell():
    choice_climate = L.choice(
        "climate",
        question="The climate forecaster says 40% every day, and it rained on 39.9% of the days, so its one dot lies on the diagonal. Why is its Brier score, 0.240, still the worst of the three?",
        options={
            "right": "It never tells a rainy day from a dry one",
            "level": "40% is the wrong number: it should say 39.9%",
            "always": "A calibrated forecaster always scores badly",
            "rounding": "Its forecasts are rounded to whole tens, and the rounding costs it most",
        },
        correct="right",
        why={
            "right": "Calibration says that the numbers mean what they say, not that they help. The careful forecaster is calibrated too, and its forecasts differ by the day: on average 24% on the dry days and 61% on the rainy ones, so its squared differences are smaller. The climate forecaster says 40% on both. The Brier score rewards both: forecasts that mean what they say, and as sure as the weather allows.",
            "level": "With 39.9% every day, the score would get better by less than one millionth. What would the forecaster have to say differently on a rainy day than on a dry one?",
            "always": "The careful forecaster's dots lie close to the diagonal too, and it scores 0.152, the best of the three. What does the careful forecaster do that the climate forecaster does not?",
            "rounding": "The climate forecaster says 40% exactly, so it rounds nothing at all. What costs 0.16 on every dry day and 0.36 on every rainy one?",
        },
    )
    choice_climate
    return (choice_climate,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** A degree of belief is what [Bayes' rule](/course/open/prob-bayes?lang=en) updates: the prior and the posterior are degrees of belief before and after the evidence. Your `brier_each` takes `rained` away from every row by [Broadcasting](/course/open/np-broadcasting?lang=en) and averages along each row, and your `rain_share` picks the days of one forecast with a boolean mask, as in [Selecting parts of an array](/course/open/np-indexing?lang=en). A forecaster can be calibrated and still tell you little, as the climate forecaster does; the Brier score rewards forecasts that are calibrated and as sure as the weather allows. The next lesson, *Why beliefs must add up: the Dutch book*, shows why a degree of belief has to follow the rules of probability: otherwise a bookmaker can win from you, whatever the weather does.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_bold, choice_climate, result_brier, result_brier_each, result_rain_share):
    L.wrap_up(result_brier, result_brier_each, result_rain_share, choice_bold, choice_climate)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
