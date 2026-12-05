# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson prob-kinds-of-uncertainty. Route: course/route/lessen/onzekerheid.yaml. Checks, the models and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("prob-kinds-of-uncertainty", "en")
    C = L.checks   # the thumbtack, the digit models, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Random numbers and seeds](/course/open/np-random?lang=en) and [Logistic regression and the decision boundary](/course/open/ml-logistic-regression?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_seed():
    quick_seed = L.choice(
        "quick-seed",
        question="A cell makes `rng = np.random.default_rng(5)` and then prints `rng.random(3)` twice. You run the cell, and then run it again. What does the second run print?",
        options={
            "right": "The same two rows of numbers as the first run",
            "same": "The same three numbers twice",
            "new": "Two rows that you have never seen, because random numbers never come back the same",
            "error": "An error: a seed can be used only once",
        },
        correct="right",
        why={
            "right": "The seed fixes the whole series: the second `rng.random(3)` goes on with the series, and running the cell again starts it over. In this lesson every simulation has a seed, so that it comes out the same every time.",
            "same": "The second `rng.random(3)` goes on where the first stopped. Do two calls on one generator give the same numbers? See [Random numbers and seeds](/course/open/np-random?lang=en).",
            "new": "A generator with a seed gives the same series every time the cell starts again. What does the seed 5 fix? See [Random numbers and seeds](/course/open/np-random?lang=en).",
            "error": "A seed only says where the series starts, and the cell makes a new generator every run. Why would that stop with an error? See [Random numbers and seeds](/course/open/np-random?lang=en).",
        },
    )
    quick_seed
    return (quick_seed,)


@app.cell(hide_code=True)
def quick_check_boundary():
    quick_boundary = L.choice(
        "quick-boundary",
        question="A logistic regression gives a picture a logit of 0. What probability does it give, and where does the picture lie?",
        options={
            "right": "0.5, on the decision boundary",
            "zero": "0, far from the decision boundary",
            "one": "1, because the sigmoid of 0 is 1",
            "side": "0.5, on the side of the positive class, because 0 counts as positive",
        },
        correct="right",
        why={
            "right": "The sigmoid of 0 is 0.5: the model cannot choose between the two classes. This lesson is about what such a model should answer then.",
            "zero": "A logit of 0 lies between negative and positive logits. What is the sigmoid of 0? See [Logistic regression and the decision boundary](/course/open/ml-logistic-regression?lang=en).",
            "one": "The sigmoid only gets close to 1 for large logits. What does it give halfway, at 0? See [Logistic regression and the decision boundary](/course/open/ml-logistic-regression?lang=en).",
            "side": "At a probability of 0.5, both classes are equally likely. Which side is that? See [Logistic regression and the decision boundary](/course/open/ml-logistic-regression?lang=en).",
        },
    )
    quick_boundary
    return (quick_boundary,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A weather app says 30% chance of rain. That one number can hide two different kinds of not knowing. Part of it is chance: even a perfect model cannot say today what the weather does tomorrow. Part of it is ignorance: the model has seen too little data, or the wrong data. More data takes away the second kind, but not the first. For an AI system the difference decides what to do next: collect more data, or accept that some cases stay uncertain and let a person look at them. A digit reader that answers "a 4 or a 9, I cannot tell" is more useful than one that guesses wrong with confidence.

    **An everyday example.** You drop a thumbtack on the table: it lands point up, or on its side. You do not know how often it lands point up; after five drops you have a rough idea, after five hundred a good one. That doubt is about the thumbtack, and it shrinks. But even when you know that it lands point up 60% of the time, you cannot say how the next drop lands. That doubt is about the drop, and it stays.
    """)
    return


@app.cell(hide_code=True)
def predict_drops():
    guess_drops = L.guess(
        "drops",
        question="You drop the thumbtack 10 times and count how often it lands point up. Then you drop it 1,000 times. After the 1,000 drops, how sure are you, do you think?",
        options={
            "right": "Surer of how often it lands point up, not of the next drop",
            "both": "Surer of both",
            "same": "Equally sure of both, because it is still the same thumbtack after all",
            "next": "Surer of the next drop, not of how often it lands point up",
        },
        reveal="**Surer of how often it lands point up, not of the next drop.** With 10 drops, your estimate of the share has a spread of about 0.15; with 1,000 drops, about 0.016. The next drop stays a matter of chance: point up with probability 0.6, on its side with 0.4, however many drops you have seen. This lesson measures both kinds.",
    )
    guess_drops
    return (guess_drops,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## The idea

    **Two kinds of uncertainty.** **Aleatoric uncertainty** (from *alea*, Latin for die) is the spread in the outcomes themselves: what stays uncertain when you know everything about the process, such as the next drop of a thumbtack whose share you know. **Epistemic uncertainty** (from *epistēmē*, Greek for knowledge) is what you do not know about the process: the share of the thumbtack, before you have dropped it often. Data takes away epistemic uncertainty, but not aleatoric uncertainty.

    **Measuring both.** Simulate the thumbtack with a share of 0.6 that you chose yourself: then you know the true answer. Repeat an experiment of n drops many times, and estimate the share in each one. The spread of those estimates, their standard deviation, measures the epistemic uncertainty after n drops, and it shrinks as n grows. The spread of single drops measures the aleatoric uncertainty: for a share p it is √(p(1 − p)), about 0.49 for 0.6, however many drops you see. The spread of the estimate is that spread divided by √n, the square root of the number of drops.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("en"))
    return


@app.cell(hide_code=True)
def text_idea_sets():
    mo.md(r"""
    **A number for how unsure.** Giving a prediction together with how uncertain it is, is called **uncertainty quantification**. A classifier already gives a probability for each label, but one label alone hides how unsure it is. A **prediction set** shows it: take the labels from most likely down, until their probabilities together reach a chosen mass, such as 0.9. A sure model answers with one label, an unsure one with several, such as "9 or 4". The larger the set, the larger the uncertainty.

    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | **aleatoric uncertainty** | spread in the outcomes that stays when you know everything about the process | the next drop of a thumbtack |
    | **epistemic uncertainty** | what you do not know about the process itself; it shrinks with data | the share of point-up drops after 10 drops |
    | **uncertainty quantification** | giving a prediction together with how uncertain it is | a spread, or a set of labels |
    | **prediction set** | the labels from most likely down, until their probabilities reach a chosen mass | [9, 4] at a mass of 0.9 |
    | √n | the square root of the number of drops: 10 for 100 drops | `n ** 0.5` |
    | `rng.random((repeats, n)) < p` | a table of `True` and `False`, one row per experiment, with about a share p of `True` | `rng.random((3, 5)) < 0.6` |
    | `drops.mean(axis=1)` | the mean of every row: with `True` as 1 and `False` as 0, the share of `True` in each row | `[0.6, 0.4, 0.8]` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To measure the two kinds of uncertainty, and to let a classifier answer with a set:

    1. Simulate many experiments of n drops each with a known share p: `drops = rng.random((repeats, n)) < p`.
    2. Estimate the share in each experiment: the mean of each row.
    3. The standard deviation of those estimates is the epistemic uncertainty after n drops. The standard deviation of single drops, √(p(1 − p)), is the aleatoric uncertainty.
    4. Predict the first from the second: divide by √n.
    5. For a classifier, go through the labels from most likely down, and take a label while the labels taken so far have less probability together than the chosen mass. The labels you took are the prediction set.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 to 3 of the recipe with a die, where a six comes up with probability 1/6: five experiments of ten throws. Run the cell.
    """)
    return


@app.cell
def example_die():
    import numpy as np

    rng = np.random.default_rng(3)
    throws = rng.random((5, 10)) < 1 / 6   # 5 experiments of 10 throws: a six or not
    shares = throws.mean(axis=1)           # the share of sixes in each experiment
    print(shares)
    print(round(shares.std(), 3))          # the spread of the estimates
    print(round(throws.std(), 3))          # the spread of single throws
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    With ten throws each, the five estimates of the share of sixes run from 0.0 to 0.4, around the true 1/6 ≈ 0.17: their spread is 0.136, close to √(1/6 × 5/6) / √10 ≈ 0.118. Single throws have a spread of 0.367, close to √(1/6 × 5/6) ≈ 0.373. Five experiments measure a spread roughly; the exercises use a thousand.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_spread_of_estimates():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The spread of the estimate

        `spread_of_estimates(p, n, repeats, seed)` simulates `repeats` experiments of `n` drops each, with a thumbtack that lands point up with probability `p`, and gives the standard deviation of the estimated shares. `np` is NumPy, `rng` makes the random numbers from `seed`, and `drops` is the table, one row per experiment. Replace the `...` in the line with `estimates`: the share of point-up drops in each row.

        The check calls `spread_of_estimates(0.6, 100, 1000, 1)`: about 0.051 should come back. Then five more: 10 drops, 1,000 drops, a share of 0.5, a share of 0.9, and one drop per experiment.
        """),
        L.task("Take the share of point-up drops in every row."),
    ])
    return


@app.cell(hide_code=True)
def exercise_spread_of_estimates():
    box_spread_of_estimates = L.code_box("spread_of_estimates", lines=8)
    box_spread_of_estimates
    return (box_spread_of_estimates,)


@app.cell(hide_code=True)
def check_spread_of_estimates(box_spread_of_estimates):
    result_spread_of_estimates = L.check("spread_of_estimates", box_spread_of_estimates.value)
    result_spread_of_estimates
    return (result_spread_of_estimates,)


@app.cell(hide_code=True)
def hints_spread_of_estimates():
    L.hints(
        "spread_of_estimates",
        [
            "In the worked example, `throws.mean(axis=1)` gave the share of sixes in each experiment.",
            "`drops` has one row per experiment, and `axis=1` goes along a row: the mean of a row of `True` and `False` is its share of `True`.",
            "`    estimates = drops.mean(axis=___)`",
        ],
        why="`drops.mean(axis=1)` gives one estimated share per experiment, 1,000 in all; `estimates.std()` is how far they lie from each other. With 100 drops that is about 0.05.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_predicted_spread():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Predict the spread

        `predicted_spread(p, n)` predicts the spread of exercise 1 without a simulation. `outcome_spread` is the spread of one drop, √(p(1 − p)). Replace the `...`: the spread of the share in `n` drops, step 4 of the recipe.

        The check calls `predicted_spread(0.6, 100)`: about 0.049 should come back. Then five more, with the same shares and numbers of drops as exercise 1.
        """),
        L.task("Divide the spread of one drop by the square root of the number of drops."),
    ])
    return


@app.cell(hide_code=True)
def exercise_predicted_spread():
    box_predicted_spread = L.code_box("predicted_spread", lines=3)
    box_predicted_spread
    return (box_predicted_spread,)


@app.cell(hide_code=True)
def check_predicted_spread(box_predicted_spread):
    result_predicted_spread = L.check("predicted_spread", box_predicted_spread.value)
    result_predicted_spread
    return (result_predicted_spread,)


@app.cell(hide_code=True)
def hints_predicted_spread():
    L.hints(
        "predicted_spread",
        [
            "Step 4 of the recipe: the spread of the estimate is the spread of one drop divided by √n.",
            "In Python, √n is `n ** 0.5`.",
            "`    return outcome_spread / ___`",
        ],
        why="`outcome_spread / n ** 0.5` is 0.49 / 10 ≈ 0.049 for 100 drops: a hundred times more drops makes the spread ten times smaller, as the simulation of exercise 1 measured.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_prediction_set():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A set of labels

        The course trained a logistic regression on the 1,224 fours and nines of its handwritten digits, each picture shrunk to 14 by 14 pixels; how a model learns its weights is the topic of [Training logistic regression](/course/open/ml-train-logistic?lang=en). For each digit it gives the probability of a 9. It reads 197 of the 204 test digits right, so it is not always sure.

        `prediction_set(ranked, mass)` turns probabilities into a set. `ranked` is a list of pairs of a label and its probability, the most likely first, such as `[(9, 0.8), (4, 0.2)]`. `chosen` is the set so far, a list, and `total` the probability of its labels together; the `for` line goes over each `label` with its probability `p`. Replace the two `...`: take the label while `total` is still below `mass`, and add its probability to `total`.

        The check calls `prediction_set([(9, 0.8), (4, 0.2)], 0.9)`: `[9, 4]` should come back. Then six more: a sure 4, three labels that reach the mass exactly, two labels that reach it exactly, three labels that all count, one label, and a low mass.
        """),
        L.task("Take labels while the labels so far have less probability than the mass."),
    ])
    return


@app.cell(hide_code=True)
def exercise_prediction_set():
    box_prediction_set = L.code_box("prediction_set", lines=8)
    box_prediction_set
    return (box_prediction_set,)


@app.cell(hide_code=True)
def check_prediction_set(box_prediction_set):
    result_prediction_set = L.check("prediction_set", box_prediction_set.value)
    result_prediction_set
    return (result_prediction_set,)


@app.cell(hide_code=True)
def hints_prediction_set():
    L.hints(
        "prediction_set",
        [
            "Step 5 of the recipe: a label goes into the set while the labels before it have less probability together than the mass.",
            "`total` holds the probability of the labels taken so far; compare it with `mass`, and after `chosen.append(label)` add `p` to it.",
            "`        if total < ___:` and `            total = total + ___`",
        ],
        why="`if total < mass:` takes a label while there is not enough probability yet, and `total = total + p` keeps count. A 9 at 0.8 is not enough for 0.9, so the 4 joins it; a 4 at 0.97 is enough on its own.",
    )
    return


@app.cell(hide_code=True)
def text_ambiguous():
    mo.md(r"""
    At a mass of 0.9, the sets hold the right digit for 203 of the 204 test digits, and 57 of them have two digits. That is more than 9 in 10: this model is careful, its probabilities stay a little too close to the middle. A well-calibrated model, as in [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en), would get close to 9 in 10 with smaller sets.

    ### Exercise 4. A digit that nobody can read
    """)
    return


@app.cell(hide_code=True)
def choice_ambiguous_cell():
    choice_ambiguous = L.choice(
        "ambiguous",
        question="Imagine a digit written so that half of the people who see it read a 4, and half a 9. The model gives it a probability of 0.5. Which kind of uncertainty is that, mostly?",
        options={
            "right": "Aleatoric: the picture itself fits both",
            "epistemic": "Epistemic: more training images will make the model sure",
            "pixels": "Epistemic: the model needs more pixels of the same picture",
            "none": "Neither: a probability of 0.5 means that the model is broken and has to be trained again",
        },
        correct="right",
        why={
            "right": "Even a perfect reader cannot tell what the writer meant: the uncertainty sits in the picture, like the next drop of the thumbtack. More training images do not change this picture, so an honest model keeps the set [9, 4].",
            "epistemic": "More training images teach the model about other digits. Do they change what this one picture shows?",
            "pixels": "People see every pixel and are still split. Would a sharper copy of the same digit settle it?",
            "none": "If people are split half and half, what probability would a perfect model give?",
        },
    )
    choice_ambiguous
    return (choice_ambiguous,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Five models, more and more images

    Five logistic regressions each learn from their own random pick of training images. Set how many images each one gets, and look at eight test digits: every dot is one model's probability of a 9, and above the dots is the prediction set of the five together. Once your `prediction_set` passes its check, the picture uses it.
    """)
    return


@app.cell(hide_code=True)
def explore_size():
    explore_images = mo.ui.slider(steps=list(C.TRAIN_SIZES), value=C.TRAIN_SIZES[0], show_value=True,
                                  label="Training images per model")
    explore_images
    return (explore_images,)


@app.cell(hide_code=True)
def explore_picture(box_prediction_set, explore_images):
    mo.Html(C.explore_html(explore_images.value, L.lang, C.learner_fn("prediction_set", box_prediction_set.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    With 20 images each, the five models scatter across the line, by 0.50 on average: they do not know enough yet, and that is epistemic uncertainty. With 600 they almost agree, by 0.05, yet digits 5 to 8 stay well away from 0 and 1, and digit 7 sits right in the middle. For those, more images of this kind no longer help: to this simple model they look halfway between a 4 and a 9. Part of such a rest can be aleatoric, a digit that is really unclear; part can be the model itself, a straight boundary on 14 by 14 pixels, and a better model shrinks that part.

    ### Uncertainty in practice

    Models that say how unsure they are can hand the hard cases to a person: a scan for which a model gives the set [healthy, ill] goes to a doctor, and a sure one does not. Epistemic uncertainty also warns when a model meets something new, such as a road under snow for a model that only learned from summer roads: models that learned from different data disagree there. Methods such as conformal prediction build prediction sets with a promise of how often they hold the right answer; they come at a later level.

    ### Exercise 5. A style the model never saw
    """)
    return


@app.cell(hide_code=True)
def choice_new_style_cell():
    choice_new_style = L.choice(
        "new_style",
        question="You give the five digit models fours and nines written with a broad marker, a style that none of their training images has. The five models disagree a lot on these digits. Which kind of uncertainty is that, and what helps?",
        options={
            "right": "Epistemic: training images in this style",
            "aleatoric": "Aleatoric: these digits are unclear, and nothing helps",
            "longer": "Aleatoric: training the same models for longer",
            "mass": "Epistemic: a prediction set with a larger mass, such as 0.99, so that the sets are always right",
        },
        correct="right",
        why={
            "right": "The models have never seen this style, so they do not know what it looks like: that is a lack of knowledge, and it shrinks with examples of the style. Disagreement between models trained on different data is a sign of exactly this kind of uncertainty.",
            "aleatoric": "People read these digits without trouble; only the models are lost. Is the doubt in the digits, or in what the models know?",
            "longer": "Longer training on the same images teaches nothing about the new style. Where would the models learn it?",
            "mass": "A larger mass makes the sets larger, but the models still know nothing about the style. What would make them know it?",
        },
    )
    choice_new_style
    return (choice_new_style,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** A degree of belief from [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en) now has two sources: chance in the outcomes, which stays, and ignorance about the process, which data takes away. With the seeds of [Random numbers and seeds](/course/open/np-random?lang=en), you simulated both: the spread of an estimated share falls with √n, while the spread of one drop stays 0.49. The probability of a 9 from [Logistic regression and the decision boundary](/course/open/ml-logistic-regression?lang=en) became a prediction set, one digit when the model is sure and two when it is not, and five models that disagree showed epistemic uncertainty shrinking with more images. The next lesson, *Warm is vague: fuzzy sets*, looks at a third kind of not knowing: words without a sharp edge, where nothing is unknown at all.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(
    choice_ambiguous,
    choice_new_style,
    result_predicted_spread,
    result_prediction_set,
    result_spread_of_estimates,
):
    L.wrap_up(result_spread_of_estimates, result_predicted_spread, result_prediction_set, choice_ambiguous,
              choice_new_style)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
