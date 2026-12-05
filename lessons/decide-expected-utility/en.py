# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson decide-expected-utility. Route: course/route/lessen/onzekerheid.yaml. Checks and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("decide-expected-utility", "en")
    C = L.checks   # the umbrella, the weather of three years, the forecasters, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en) and [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_calibrated():
    quick_calibrated = L.choice(
        "quick-calibrated",
        question="On the 77 days the careful forecaster said 70 %, it rained on 55. What does that say about those forecasts?",
        options={
            "right": "They are about right",
            "wrong": "They are wrong, because it stayed dry on 22 of them",
            "low": "They are too low",
            "nothing": "Nothing, because a chance of rain for one day can never be checked against what happened",
        },
        correct="right",
        why={
            "right": "55 of 77 is about 0.71: on the days called 70 %, it rained on about 70 % of them. That is good calibration, and in this lesson such chances become decisions.",
            "wrong": "A chance of 70 % expects dry weather on about 3 in 10 of those days. How many dry days would fit? See [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en).",
            "low": "55 of 77 is about 0.71. Is that above 0.7 by much? See [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en).",
            "nothing": "One day cannot be checked, but all the days with the same forecast together can. What share of them should have rain? See [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en).",
        },
    )
    quick_calibrated
    return (quick_calibrated,)


@app.cell(hide_code=True)
def quick_check_false():
    quick_false = L.choice(
        "quick-false",
        question="A spam filter moves a real mail to the spam folder. With spam as the positive class, what is that mistake called?",
        options={
            "right": "A false positive",
            "negative": "A false negative",
            "true": "A true positive",
            "fine": "A true negative, because the mail really was negative and the filter did something with it",
        },
        correct="right",
        why={
            "right": "The filter said spam, the positive class, and it was wrong. In this lesson such a mistake gets a cost, and the cost decides the threshold.",
            "negative": "A false negative is a spam the filter lets through. What did the filter say about this mail? See [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).",
            "true": "The mail was not spam, so the prediction was not right. Which word says the prediction was wrong? See [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).",
            "fine": "A true negative is a real mail that stays in the inbox. What did the filter predict here? See [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).",
        },
    )
    quick_false
    return (quick_false,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A model gives probabilities: 30 % rain, 80 % spam, 5 % that a scan shows a tumor. Someone still has to decide: take the umbrella, move the mail, call the patient back. The probability alone does not say what to do, because the mistakes differ in how bad they are. Decision theory joins what you believe with what you want, and turns a probability into a choice.

    **An everyday example.** A smoke alarm goes off at the smell of toast more often than you would like. Its makers chose that: a false alarm costs you a minute, and a missed fire can cost everything. So it sounds even when a fire is unlikely.
    """)
    return


@app.cell(hide_code=True)
def predict_thirty():
    guess_thirty = L.guess(
        "thirty",
        question="The weather app gives a 30 % chance of rain. Should you take an umbrella?",
        options={
            "right": "It depends on how bad getting wet is to you",
            "no": "No: a dry day is more likely",
            "yes": "Yes: 30 % is a real chance",
            "half": "Only from 50 % on, because you should always bet on the most likely weather of the day",
        },
        reveal="**It depends on how bad getting wet is to you.** A probability says what you believe, not what you want. With the numbers of this lesson the umbrella wins from a chance of about 0.21, so at 0.3 you take it; for someone who minds getting soaked less, the line lies higher.",
    )
    guess_thirty
    return (guess_thirty,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **What you believe and what you want.** In *How sure are you? Probability as a degree of belief* a forecast was a degree of belief: how sure you are that it will rain. A decision needs one thing more: how good each outcome is to you.

        **Utility.** Give every outcome of every choice a number for how good it is to you: its **utility**. For the umbrella, from 0 for the worst to 100 for the best:

        | | it rains | it stays dry |
        |---|---|---|
        | umbrella | 75: dry, but you carry it | 80: you carry it for nothing |
        | no umbrella | 0: soaked | 100: dry and nothing to carry |

        **Expected utility.** Weigh every utility by its probability and add them up: the **expected utility** of a choice. At a chance of rain of 0.3, the umbrella gives 0.3 × 75 + 0.7 × 80 = 78.5, and no umbrella 0.3 × 0 + 0.7 × 100 = 70.

        **The best choice.** Take the choice with the highest expected utility: here the umbrella, although a dry day is more likely. That rule, and the study of how to choose under uncertainty, is **decision theory**.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Where the choice flips.** The two lines cross where both choices are worth the same: 80 − 5 × chance = 100 − 100 × chance, at a chance of 20/95, about 0.21. Below it you leave the umbrella at home, above it you take it. Someone who gives getting soaked a utility of 50 instead of 0 takes the umbrella only from 20/45, about 0.44.

        **A classifier decides the same way.** A spam filter gives a mail a probability p of spam. Moving a real mail to the spam folder costs `lost`, and a spam left in the inbox costs `missed`. Moving costs (1 − p) × `lost` on average, and keeping p × `missed`: move when that is less. The line lies at `lost` / (`lost` + `missed`): at 0.5 when both cost the same, the threshold of *Beyond accuracy: precision and recall*, and at 10/11, about 0.91, when losing a real mail costs ten times as much.
        """),
        L.watch_out("Expected utility is only as good as the probabilities in it. A forecaster with good calibration, as in *How sure are you? Probability as a degree of belief*, gives chances you can weigh by; an overconfident one says 0 % on days that still bring rain, and your umbrella stays at home."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | **utility** | a number for how good an outcome is to you | 0 for soaked, 100 for dry without an umbrella |
    | **expected utility** | the utilities of the outcomes of a choice, each weighed by its probability, added up | 0.3 × 75 + 0.7 × 80 = 78.5 |
    | **decision theory** | the study of how to choose under uncertainty, with the rule to take the highest expected utility | umbrella or not, spam folder or inbox |
    | `for option in table` | goes through the keys of a dictionary, one per round | `option` is `'umbrella'`, then `'none'` |
    | `highest is None` | `True` as long as `highest` still holds `None`, so before the first round stored a value | the first option is always stored |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how you choose with expected utility:

    1. List the choices and the outcomes, such as umbrella or not, and rain or dry.
    2. Give every outcome of every choice a utility.
    3. For every choice, weigh each utility by the probability of its outcome and add them up: its expected utility.
    4. Take the choice with the highest expected utility.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 2 to 4 for the umbrella, at a chance of rain of 0.3. Run the cell.
    """)
    return


@app.cell
def example_umbrella():
    utilities = {"umbrella": [75, 80], "none": [0, 100]}   # if it rains, if it stays dry
    rain = 0.3
    for option in utilities:
        when_rain = utilities[option][0]
        when_dry = utilities[option][1]
        value = rain * when_rain + (1 - rain) * when_dry
        print(option, round(value, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The umbrella is worth 0.3 × 75 + 0.7 × 80 = 22.5 + 56 = 78.5, and no umbrella 0.3 × 0 + 0.7 × 100 = 70. The umbrella wins by 8.5: a dry day is more likely, but getting soaked is so much worse than carrying an umbrella that even a chance of 0.3 tips the balance.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_expected_utility():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Expected utility

        `expected_utility(probs, utilities)` takes the probabilities of the outcomes and their utilities, in the same order, and gives the expected utility. `total` starts at 0, and `for i in range(len(probs))` goes through the outcomes. Replace the `...`: `total` plus the probability of outcome `i` times its utility.

        The check calls `expected_utility([0.3, 0.7], [75, 80])`: the umbrella at a chance of rain of 0.3, and 78.5 must come back. Then five more, among them three outcomes and one outcome only.
        """),
        L.task("Add up every utility times its probability."),
    ])
    return


@app.cell(hide_code=True)
def exercise_expected_utility():
    box_expected_utility = L.code_box("expected_utility", lines=5)
    box_expected_utility
    return (box_expected_utility,)


@app.cell(hide_code=True)
def check_expected_utility(box_expected_utility):
    result_expected_utility = L.check("expected_utility", box_expected_utility.value)
    result_expected_utility
    return (result_expected_utility,)


@app.cell(hide_code=True)
def hints_expected_utility():
    L.hints(
        "expected_utility",
        [
            "In the worked example, `value` was `rain * when_rain + (1 - rain) * when_dry`: a probability times a utility, for every outcome, added up.",
            "`probs[i]` is the probability of outcome `i`, and `utilities[i]` its utility. Every round adds their product to what `total` already holds.",
            "`        total = total + ___ * utilities[i]`",
        ],
        why="`total = total + probs[i] * utilities[i]` adds the probability of every outcome times its utility to the running total: 0.3 × 75 + 0.7 × 80 = 78.5 for the umbrella.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_best():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The best choice

        `best(rain, table)` takes a chance of rain and a table with, for every choice, its utility when it rains and when it stays dry. It gives the name of the choice with the highest expected utility: step 4 of the recipe. `choice` and `highest` remember the best option so far and its value, and `for option in table` goes through the choices. Replace the two `...`: `value`, the expected utility of `table[option]` with the chances `[rain, 1 - rain]`, using the course's `expected_utility`; and `option, value`, to remember when `value` beats `highest`.

        The check calls `best(0.3, UMBRELLA)`, with `UMBRELLA` the table `{'umbrella': [75, 80], 'none': [0, 100]}`: `'umbrella'` must come back. Then six more: the chances 0.1, 0.9, 0.2 and 0.25, a table with three ways to travel, and a table with one choice.
        """),
        L.task("Compute the expected utility of every option, and give back the name of the highest."),
    ])
    return


@app.cell(hide_code=True)
def exercise_best():
    box_best = L.code_box("best", lines=7)
    box_best
    return (box_best,)


@app.cell(hide_code=True)
def check_best(box_best):
    result_best = L.check("best", box_best.value)
    result_best
    return (result_best,)


@app.cell(hide_code=True)
def hints_best():
    L.hints(
        "best",
        [
            "`table[option]` is the list of two utilities of one choice, such as `[75, 80]`: the first when it rains, the second when it stays dry.",
            "The chances go in the same order as the utilities: `[rain, 1 - rain]`. When `value` is higher than `highest`, both `choice` and `highest` get new values.",
            "`        value = expected_utility([rain, 1 - rain], ___)` and `            choice, highest = option, ___`",
        ],
        why="`value = expected_utility([rain, 1 - rain], table[option])` is the expected utility of one choice, and `choice, highest = option, value` remembers it when it beats every choice before it. After the loop, `choice` holds the best one: the umbrella at 0.3, with 78.5 against 70.",
    )
    return


@app.cell(hide_code=True)
def text_flip():
    mo.md(r"""
    Your `best` makes the decision for any chance of rain. The picture under your check shows where it switches from no umbrella to the umbrella.

    ### Exercise 3. Where the choice flips
    """)
    return


@app.cell(hide_code=True)
def choice_flip_cell():
    choice_flip = L.choice(
        "flip",
        question="With the utilities of the umbrella, from about which chance of rain is the umbrella the better choice?",
        options={
            "right": "From about 0.21",
            "half": "From 0.5",
            "seventy": "From 0.75",
            "always": "At every chance, because with the umbrella you never drop below 75 and without it you can drop to 0",
        },
        correct="right",
        why={
            "right": "The umbrella is worth 80 − 5 × chance and no umbrella 100 − 100 × chance. They are equal at 20/95, about 0.21: from there the umbrella wins.",
            "half": "At 0.5 the umbrella is worth 77.5 and no umbrella 50. Is the umbrella already better at a lower chance?",
            "seventy": "75 is the utility of the umbrella in the rain, not a chance. Where are the two expected utilities equal?",
            "always": "At a chance of 0, no umbrella gives 100 and the umbrella 80. Which choice wins on a day that is sure to stay dry?",
        },
    )
    choice_flip
    return (choice_flip,)


@app.cell(hide_code=True)
def text_exercise_to_spam():
    mo.vstack([
        mo.md(r"""
        ### Exercise 4. A spam filter that weighs its mistakes

        `to_spam(p, lost, missed)` takes the probability `p` that a mail is spam, the cost `lost` of moving a real mail to the spam folder, and the cost `missed` of keeping a spam in the inbox. It gives `True` when moving costs less on average. Replace the two `...`: `move`, the chance of a real mail, `1 - p`, times `lost`; and `keep`, the chance of spam, `p`, times `missed`. The last line, `return move < keep`, makes the decision.

        The check calls `to_spam(0.8, 10, 1)`: losing a real mail costs ten times as much as a spam in the inbox, and `False` must come back, although the mail is probably spam. Then five more, with other probabilities and costs.
        """),
        L.task("Weigh each cost by the chance that the mistake happens, and move the mail when moving costs less."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_spam():
    box_to_spam = L.code_box("to_spam", lines=4)
    box_to_spam
    return (box_to_spam,)


@app.cell(hide_code=True)
def check_to_spam(box_to_spam):
    result_to_spam = L.check("to_spam", box_to_spam.value)
    result_to_spam
    return (result_to_spam,)


@app.cell(hide_code=True)
def hints_to_spam():
    L.hints(
        "to_spam",
        [
            "Moving goes wrong only when the mail is real, which happens with chance `1 - p`; keeping goes wrong only when it is spam, with chance `p`.",
            "Each average cost is a chance times a cost: the chance that the mistake happens, times what it costs.",
            "`    move = (1 - p) * ___` and `    keep = p * ___`",
        ],
        why="`move = (1 - p) * lost` is the average cost of moving, and `keep = p * missed` the average cost of keeping. At p = 0.8 with costs 10 and 1, moving costs 2 and keeping 0.8: the mail stays.",
    )
    return


@app.cell(hide_code=True)
def text_threshold():
    mo.md(r"""
    Your `to_spam` moves a mail once `p` passes `lost` / (`lost` + `missed`): about 0.91 when a lost mail costs 10 and a missed spam 1.

    ### Exercise 5. The threshold of 0.5
    """)
    return


@app.cell(hide_code=True)
def choice_threshold_cell():
    choice_threshold = L.choice(
        "threshold",
        question="A spam filter moves every mail with a probability of spam above 0.5. When is that the best threshold?",
        options={
            "right": "When both mistakes cost the same",
            "middle": "Always, since 0.5 lies in the middle",
            "rare": "When spam is rare",
            "never": "Never, because a filter should only move a mail it is completely sure about, at a probability of 1",
        },
        correct="right",
        why={
            "right": "The line lies at `lost` / (`lost` + `missed`), and that is 0.5 exactly when `lost` and `missed` are equal. With other costs, the best threshold moves.",
            "middle": "With `lost` 10 and `missed` 1 the line lay at about 0.91. What makes the two sides of 0.5 equal?",
            "rare": "How often spam comes is already in `p`. What else decides where the line lies?",
            "never": "At a threshold of 1, every spam stays in the inbox, and each one costs `missed`. Is that cheaper than an occasional lost mail?",
        },
    )
    choice_threshold
    return (choice_threshold,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Three years of umbrellas

    The weather of *How sure are you? Probability as a degree of belief* comes back: 1,095 days, with rain on 437 of them, and the three forecasters. Pick a forecaster and how bad getting soaked is to you, and see what following that forecaster with `best` brings, day after day. Once your `best` passes its check, the picture uses your own function.
    """)
    return


@app.cell(hide_code=True)
def explore_choose():
    explore_forecaster = mo.ui.dropdown(options=C.FORECASTER_NAMES["en"], value="careful", label="Forecaster")
    explore_wet = mo.ui.slider(steps=list(C.WET_STEPS), value=0, show_value=True, label="Utility of getting soaked")
    mo.hstack([explore_forecaster, explore_wet], justify="start")
    return explore_forecaster, explore_wet


@app.cell(hide_code=True)
def explore_picture(box_best, explore_forecaster, explore_wet):
    mo.Html(C.explore_html(explore_forecaster.value, explore_wet.value, L.lang, C.learner_fn("best", box_best.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    With the careful forecaster and a utility of 0 for getting soaked, you take the umbrella on 651 of the 1,095 days and get 81.9 a day: 3.9 more than always taking it, which gives 78.0, and 8.1 less than knowing the weather in advance, which gives 90.0. The climate forecaster says 40 % every day, above 0.21, so following it means always the umbrella: 78.0, the same as without any forecast. A forecast is worth something only when it changes what you do. The more you accept getting soaked, the less often you take the umbrella: at a utility of 50, from a chance of about 0.44, on 435 days.

    ### Where this idea comes from

    In 1738 Daniel Bernoulli wrote that a gamble should be judged by the utility of what it pays, not by the money: “a gain of one thousand ducats is more significant to a pauper than to a rich man though both gain the same amount”. In 1947, in the second edition of their book *Theory of Games and Economic Behavior*, John von Neumann and Oskar Morgenstern showed that anyone whose choices between gambles follow a few consistent rules chooses as if weighing utilities by their probabilities. Decision theory grew from there, and every model that turns a probability into an action, from a spam filter to a self-driving car, makes this choice somewhere.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en) gave forecasts as degrees of belief and checked their calibration; here those beliefs, weighed with utilities, became decisions, and the forecasts of the careful forecaster were worth 3.9 a day. [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en) said that the threshold depends on which mistake costs more; here you computed it from the two costs. The next lesson, *What a year of health may cost: utilities in public decisions*, puts utilities to work on a larger scale: how governments put a number on a year of health.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_flip, choice_threshold, result_best, result_expected_utility, result_to_spam):
    L.wrap_up(result_expected_utility, result_best, choice_flip, result_to_spam, choice_threshold)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
