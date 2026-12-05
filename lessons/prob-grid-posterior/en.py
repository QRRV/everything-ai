# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson prob-grid-posterior. Route: course/route/lessen/onzekerheid.yaml. Checks and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("prob-grid-posterior", "en")
    C = L.checks   # the grid, the priors, the course's thumbtack, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Two kinds of not knowing: chance and ignorance](/course/open/prob-kinds-of-uncertainty?lang=en) and [How good is a language model?](/course/open/lm-nll?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_shrinks():
    quick_shrinks = L.choice(
        "quick-shrinks",
        question="You have dropped a thumbtack 20 times. Which uncertainty shrinks when you drop it 200 more times?",
        options={
            "right": "How often it lands point up",
            "next": "How the next drop lands",
            "both": "Both",
            "neither": "Neither, because a thumbtack stays just as uncertain however often you drop it",
        },
        correct="right",
        why={
            "right": "That is epistemic uncertainty: what you do not know about the thumbtack shrinks with data, while the next drop stays a matter of chance. This lesson draws that shrinking doubt as a whole spread of possible shares.",
            "next": "Even when you know the share exactly, can you say how the next drop lands? See [Two kinds of not knowing: chance and ignorance](/course/open/prob-kinds-of-uncertainty?lang=en).",
            "both": "One of the two stays, however much you know. Which one? See [Two kinds of not knowing: chance and ignorance](/course/open/prob-kinds-of-uncertainty?lang=en).",
            "neither": "Your estimate of the share gets better with every drop. What does data take away? See [Two kinds of not knowing: chance and ignorance](/course/open/prob-kinds-of-uncertainty?lang=en).",
        },
    )
    quick_shrinks
    return (quick_shrinks,)


@app.cell(hide_code=True)
def quick_check_product():
    quick_product = L.choice(
        "quick-product",
        question="A model gives the three next characters of a text the probabilities 0.5, 0.2 and 0.1. What is the likelihood of the text?",
        options={
            "right": "0.01",
            "sum": "0.8",
            "mean": "0.27",
            "best": "0.5, the probability of the most likely character, since a text is as good as its best guess",
        },
        correct="right",
        why={
            "right": "0.5 × 0.2 × 0.1 = 0.01: the probabilities multiplied. In this lesson the likelihood of the drops of a thumbtack is such a product too.",
            "sum": "0.8 is the three probabilities added up. What do you do with the probabilities of the characters that really came? See [How good is a language model?](/course/open/lm-nll?lang=en).",
            "mean": "0.27 is their average. Which operation joins them into one probability for the whole text? See [How good is a language model?](/course/open/lm-nll?lang=en).",
            "best": "The likelihood looks at every character that came, not only the best one. How are the three joined? See [How good is a language model?](/course/open/lm-nll?lang=en).",
        },
    )
    quick_product
    return (quick_product,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A model tested on a handful of examples, a medicine tried on twenty patients, a button clicked by 6 of 10 visitors: each gives one number, and that number alone hides how far off it could be. Bayes' rule can learn such a number from data and keep the doubt. It gives a whole spread of possible values, with how believable each one is: what you now believe, and how sure you can be.

    **An everyday example.** A new restaurant has two reviews, both five stars; an older one has 400 reviews with an average of 4.7 stars. The new one scores higher, but most people trust the older one more: two reviews leave a lot of room, and 400 reviews hardly any.
    """)
    return


@app.cell(hide_code=True)
def predict_three():
    guess_three = L.guess(
        "three",
        question="A new thumbtack lands point up in each of its first 3 drops. Which shares of drops point up are still believable?",
        options={
            "right": "Anything from about 0.5 to 1",
            "one": "Only 1: it always lands point up",
            "middle": "Only shares near 0.75",
            "none": "None at all: three drops are far too few to say anything about a thumbtack",
        },
        reveal="**Anything from about 0.5 to 1.** The share in the data, 3 of 3, says 1: the thumbtack would never land on its side. Starting from a flat prior, the posterior after three drops point up gives the shares from 0.48 to 0.99 a probability of 0.9, and the shares above 0.5 a probability of 0.94. In this lesson you compute such a spread yourself.",
    )
    guess_three
    return (guess_three,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A number you do not know.** In *Two kinds of not knowing: chance and ignorance* the thumbtack had a share of 0.6 that the course chose. The share of a real thumbtack is unknown: any value from 0 to 1 is possible. Bayes' rule can learn such a number, not only a yes or a no.

        **A grid of shares.** Put the possible shares on a grid: 0, 0.01, 0.02 and so on up to 1, 101 values in all. Working with such a grid is called **grid approximation**: 101 values stand in for all the values in between, and every sum over them is a sum of 101 numbers.

        **The prior.** Give every share on the grid a belief before you drop anything: the prior, 101 numbers that add up to 1. A flat prior gives every share 1/101. A prior can lean somewhere too, such as toward 0.5 when thumbtacks you have seen before landed point up about half of the time.

        **The likelihood.** For each share p, how probable are the drops you saw? As in *How good is a language model?*, multiply the probabilities: p for every drop point up, and 1 − p for every drop on its side. For 6 of 10 point up, that is p⁶(1 − p)⁴: about 0.0012 for p = 0.6, and about 0.0000007 for p = 0.1.

        **The posterior.** Bayes' rule works on every share at once: multiply prior and likelihood, and divide by the sum, so that the posterior adds up to 1. That sum is P(B) of Bayes' rule, the probability of the drops at all, added up over every share. After 6 of 10 drops point up, the posterior is highest at 0.6, but 0.4 and 0.8 are still quite believable.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **The credible interval.** Add the posterior up from the left. Where the total reaches 0.05 and where it reaches 0.95 lie the two ends of the 90 % **credible interval**: given the prior and the drops, the share lies in between with probability 0.9. After 6 of 10 drops point up it runs from 0.35 to 0.80, and after 60 of 100 from 0.52 to 0.68. More drops give a narrower spread.

        **One number or a whole spread.** The share in the data, 6 of 10 = 0.6, is the estimate of classical, frequentist statistics: one number, with nothing about how sure it is. The posterior is a whole spread. With many drops the two agree; with few, the spread shows what the one number hides.
        """),
        L.watch_out("With 1,500 drops, 900 of them point up, the likelihood p⁹⁰⁰(1 − p)⁶⁰⁰ is smaller than the smallest number a float can hold, for every share. Python stores 0 everywhere, and 0 divided by 0 gives `nan`. Then do as in *How good is a language model?*: add logs instead of multiplying, take the largest log off every one, and only then take `np.exp`."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | **grid approximation** | standing in for every value between 0 and 1 with a grid of values, and working with those | 101 shares: 0, 0.01, …, 1 |
    | **credible interval** | a stretch of values that holds the unknown number with a given probability, according to the posterior | from 0.35 to 0.80 with probability 0.9, after 6 of 10 |
    | `np.linspace(0, 1, 101)` | 101 evenly spaced numbers from 0 to 1, both ends included | the grid `GRID` |
    | `GRID ** ups` | every value of the array to the power `ups`, at once | `np.array([0.5, 0.6]) ** 2` gives `[0.25, 0.36]` |
    | `np.cumsum(a)` | the running sums of an array: each value plus every value before it | `np.cumsum([0.2, 0.3, 0.5])` gives `[0.2, 0.5, 1.0]` |
    | `np.argmax(mask)` | for a boolean mask: the position of the first `True` | `np.argmax(np.array([False, True, True]))` gives `1` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how Bayes' rule learns a share from drops:

    1. Put every possible share on a grid: 0 to 1 in steps of 0.01.
    2. Choose a prior: a belief for every share, and together they add up to 1.
    3. For every share p, compute the likelihood of the drops: p to the power of the drops point up, times 1 − p to the power of the drops on their side.
    4. Multiply prior and likelihood, and divide by the sum: the posterior.
    5. Add the posterior up from the left. The 90 % credible interval runs from the share where the total reaches 0.05 to the share where it reaches 0.95.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 2 to 4 by hand, on a grid of only five shares: 0, 0.25, 0.5, 0.75 and 1. The prior is flat, 0.2 for each share, and the thumbtack lands point up, point up, then on its side. Run the cell.
    """)
    return


@app.cell
def example_five():
    shares = [0, 0.25, 0.5, 0.75, 1]
    prior = [0.2, 0.2, 0.2, 0.2, 0.2]   # every share equally believable
    unscaled = []
    for i in range(len(shares)):
        p = shares[i]
        likelihood = p * p * (1 - p)    # point up, point up, on its side
        unscaled.append(prior[i] * likelihood)
    total = sum(unscaled)
    for i in range(len(shares)):
        print(shares[i], round(unscaled[i], 6), round(unscaled[i] / total, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Each line shows a share, its prior times its likelihood, and its posterior. The sum of the middle column is 0.0625, and dividing by it makes the posterior add up to 1. One drop on its side rules out the share 1, and one drop point up rules out 0. The share 0.75 gets the most belief, 0.45, just above 0.5 with 0.4: two drops point up of three lean a little toward the high shares, but not by much.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_posterior():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The posterior

        `posterior(prior, ups, drops)` takes a prior, an array of 101 beliefs, one for every share in `GRID`, and the drops you saw: `ups` point up out of `drops`. It gives the posterior. Replace the three `...`, steps 3 and 4 of the recipe: `likelihood`, for every share in `GRID` at once, `GRID ** ups` times `(1 - GRID) ** (drops - ups)`; `unscaled`, the prior times the likelihood; and `unscaled` divided by its sum.

        The check calls `posterior(FLAT, 6, 10)`, with the flat prior `FLAT`: an array of 101 numbers that adds up to 1 and is highest at 0.6 must come back. Then five more: 3 of 3, no drops at all, 6 of 10 with the prior `HUNCH`, which leans to the middle, 60 of 100, and 0 of 5.
        """),
        L.task("Multiply the prior by the likelihood of the drops for every share, and divide by the sum."),
    ])
    return


@app.cell(hide_code=True)
def exercise_posterior():
    box_posterior = L.code_box("posterior", lines=4)
    box_posterior
    return (box_posterior,)


@app.cell(hide_code=True)
def check_posterior(box_posterior):
    result_posterior = L.check("posterior", box_posterior.value)
    result_posterior
    return (result_posterior,)


@app.cell(hide_code=True)
def hints_posterior():
    L.hints(
        "posterior",
        [
            "In the worked example, `likelihood` was `p * p * (1 - p)` for one share at a time. With the array `GRID`, one line does it for all 101 shares.",
            "`GRID ** ups` raises every share to the power `ups`, and `unscaled.sum()` adds up all values of an array.",
            "`    likelihood = GRID ** ups * (1 - GRID) ** (___ - ups)` and `    return unscaled / ___.sum()`",
        ],
        why="`likelihood = GRID ** ups * (1 - GRID) ** (drops - ups)` gives the probability of the drops for every share, `unscaled = prior * likelihood` weighs it by the prior, and `unscaled / unscaled.sum()` makes it add up to 1: Bayes' rule on all 101 shares at once.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_interval():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The credible interval

        `interval(post, mass)` takes a posterior `post` and a probability `mass`, such as 0.9, and gives the two ends of the credible interval with that probability, as shares: step 5 of the recipe. `total = np.cumsum(post)` is the posterior added up from the left, and `tail` what stays outside on each side, 0.05 for 0.9. Replace the two `...`: `low`, the share in `GRID` at the position where `total` first reaches `tail`, and `high`, the share where `total` first reaches `1 - tail`.

        The check calls `interval(posterior(FLAT, 6, 10), 0.9)`: `(0.35, 0.8)` must come back. Then five more: 60 of 100, `FLAT` itself, the probabilities 0.5 and 0.99, and 3 of 3.
        """),
        L.task("Find where the running total first reaches each tail, and look up the share at that position."),
    ])
    return


@app.cell(hide_code=True)
def exercise_interval():
    box_interval = L.code_box("interval", lines=6)
    box_interval
    return (box_interval,)


@app.cell(hide_code=True)
def check_interval(box_interval):
    result_interval = L.check("interval", box_interval.value)
    result_interval
    return (result_interval,)


@app.cell(hide_code=True)
def hints_interval():
    L.hints(
        "interval",
        [
            "`total >= tail` is a boolean mask: `False` while the running total is below `tail`, and `True` from where it reaches it.",
            "`np.argmax(total >= tail)` gives the position of the first `True`, and `GRID[...]` turns a position into its share.",
            "`    low = GRID[np.argmax(total >= ___)]` and `    high = GRID[np.argmax(total >= 1 - ___)]`",
        ],
        why="`low = GRID[np.argmax(total >= tail)]` is the first share where the running total reaches 0.05, and `high = GRID[np.argmax(total >= 1 - tail)]` the first where it reaches 0.95. Between them lies 90 % of the posterior: from 0.35 to 0.80 after 6 of 10.",
    )
    return


@app.cell(hide_code=True)
def text_narrow():
    mo.md(r"""
    Your two functions say how sure you can be. After 6 of 10 drops point up, the 90 % interval runs from 0.35 to 0.80, 0.45 wide; after 60 of 100, from 0.52 to 0.68, 0.16 wide. Ten times as many drops make it about three times narrower: about the square root of 10, just as the spread of an estimate shrank with the square root of the number of drops in *Two kinds of not knowing: chance and ignorance*.

    ### Exercise 3. Half as wide
    """)
    return


@app.cell(hide_code=True)
def choice_narrow_cell():
    choice_narrow = L.choice(
        "narrow",
        question="After 60 of 100 drops point up, the 90 % interval is 0.16 wide. About how many drops, with the same share point up, make it half as wide?",
        options={
            "right": "About 400",
            "double": "About 200",
            "thousand": "About 1,000",
            "hundredfold": "About 10,000, because every halving of the width takes a hundred times as many drops",
        },
        correct="right",
        why={
            "right": "The width shrinks with the square root of the number of drops: four times the drops, half the width. After 240 of 400 the interval runs from 0.56 to 0.64, 0.08 wide.",
            "double": "Twice the drops make the interval narrower by the square root of 2, about 1.4. How many times the drops halve it?",
            "thousand": "Ten times the drops make it about three times narrower, more than half. Which factor gives exactly half, with a square root?",
            "hundredfold": "A hundred times the drops make it ten times narrower, the square root of 100. Which number of times the drops has a square root of 2?",
        },
    )
    choice_narrow
    return (choice_narrow,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### More and more drops

    The course's thumbtack lands point up with a share of 0.6, which only the course knows. Pick how many of its drops you see and which prior you start from, and watch the posterior. Once your `posterior` and `interval` pass their checks, the picture uses your own functions.
    """)
    return


@app.cell(hide_code=True)
def explore_choose():
    explore_drops = mo.ui.slider(steps=list(C.DROP_STEPS), value=10, show_value=True, label="Drops")
    explore_prior = mo.ui.dropdown(options=C.PRIOR_NAMES["en"], value="flat", label="Prior")
    mo.hstack([explore_drops, explore_prior], justify="start")
    return explore_drops, explore_prior


@app.cell(hide_code=True)
def explore_picture(box_interval, box_posterior, explore_drops, explore_prior):
    mo.Html(C.explore_html(explore_drops.value, explore_prior.value, L.lang,
                           C.learner_fn("posterior", box_posterior.value), C.learner_fn("interval", box_interval.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Without drops, the posterior is the prior. The first three drops all land point up, and the posterior leans toward 1; after 10 drops, 6 of them point up, it is highest at 0.6 but still wide. From 100 drops on, the interval closes in around 0.6, and after 1,000 drops it runs from 0.58 to 0.63. With few drops, the prior that leans to the middle pulls the posterior toward 0.5; with many, both priors give almost the same posterior, because the data outweighs the prior.

    ### Where this question comes from

    This is the question Thomas Bayes worked on. The essay of Bayes, published in 1763 by Bayes's friend Richard Price, two years after Bayes died, asks: given how often an event happened in a number of trials, how probable is it that its chance lies between two given values? In 1774 Pierre-Simon Laplace worked out the same question independently, and a few years later used the answer on the birth registers of Paris, to show that slightly more boys than girls are born.

    ### Exercise 4. Which classifier is better?

    How often a classifier is right on test examples is a share too, and you learn it the same way: every right answer is a drop point up, and every wrong one a drop on its side.
    """)
    return


@app.cell(hide_code=True)
def choice_classifier_cell():
    choice_classifier = L.choice(
        "classifier",
        question="Classifier A gets 9 of 10 test examples right, and classifier B 85 of 100. Which one is better?",
        options={
            "right": "You cannot tell yet",
            "a": "A, since 90 % beats 85 %",
            "b": "B, since it is right more often",
            "same": "Both are equally good, because 9 of 10 and 85 of 100 are almost the same share of right answers",
        },
        correct="right",
        why={
            "right": "With a flat prior, A's 90 % interval runs from 0.64 to 0.97 and holds all of B's, from 0.78 to 0.90. The probability that A is really better comes out at about 0.51: a coin toss. Ten test examples are too few to compare two classifiers.",
            "a": "90 % is the share in A's ten examples. How wide is A's credible interval after only 10 test examples?",
            "b": "B gets 85 right and A 9, but out of different numbers of examples. What do the two credible intervals say?",
            "same": "The shares differ by 5 percentage points, and the two posteriors differ a lot in width. What does each one say about how sure you can be?",
        },
    )
    choice_classifier
    return (choice_classifier,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Two kinds of not knowing: chance and ignorance](/course/open/prob-kinds-of-uncertainty?lang=en) showed that what you do not know about a thumbtack shrinks with data; here that doubt became a whole posterior over its share, with a credible interval that narrows as the drops come in. [How good is a language model?](/course/open/lm-nll?lang=en) multiplied the probabilities of a text into its likelihood; here the same product, times a prior, gave Bayes' rule on a grid of 101 shares. The next lesson, *Take the umbrella? Expected utility*, puts beliefs to work: what you believe and what you want together decide what to do.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_classifier, choice_narrow, result_interval, result_posterior):
    L.wrap_up(result_posterior, result_interval, choice_narrow, choice_classifier)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
