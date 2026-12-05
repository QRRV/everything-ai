# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-new-digits. Route: course/route/lessen/generatief.yaml. Checks, the groups and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-new-digits", "en")
    C = L.checks   # the digits, the groups and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Sampling: let the model write](/course/open/lm-sampling?lang=en) and [Groups without labels: k-means](/course/open/ml-kmeans?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_sample():
    quick_sample = L.choice(
        "quick-sample",
        question="After \"q\", your bigram model gives \"u\" a probability of 0.9 and \"a\" a probability of 0.1. You let it draw the character after \"q\" 100 times, each time with another seed. About how often do you get \"a\"?",
        options={
            "never": "Never: sampling always takes the most likely character",
            "right": "About 10 times: one draw in ten",
            "half": "About 50 times: there are two characters, so each one gets half",
            "ninety": "About 90 times",
        },
        correct="right",
        why={
            "right": "Sampling draws each character with its probability: \"a\" in about one draw in ten. This lesson draws pixels the same way, each with a probability of ink of its own.",
            "never": "Always taking the most likely character is greedy decoding. How often does sampling draw a character with probability 0.1? See [Sampling: let the model write](/course/open/lm-sampling?lang=en).",
            "half": "The two characters are not equally likely: \"u\" has 0.9. How often does a character with probability 0.1 come? See [Sampling: let the model write](/course/open/lm-sampling?lang=en).",
            "ninety": "90 times is how often \"u\" comes, with its 0.9. How often does \"a\" come, with 0.1? See [Sampling: let the model write](/course/open/lm-sampling?lang=en).",
        },
    )
    quick_sample
    return (quick_sample,)


@app.cell(hide_code=True)
def quick_check_centroid():
    quick_centroid = L.choice(
        "quick-centroid",
        question="k-means puts 6,000 pictures of digits into groups. Each picture is 784 numbers: 1 where a pixel has ink, 0 where it has none. What is the centroid of a group?",
        options={
            "random": "One of the pictures in the group: the one k-means picked at random as its starting centroid",
            "right": "For each pixel, the mean of the group's pictures there: a number from 0 to 1",
            "count": "The number of pictures in the group",
            "digit": "The digit that most pictures in the group show",
        },
        correct="right",
        why={
            "right": "A centroid is the mean, feature by feature, and here every pixel is a feature. The mean of zeros and ones is the share of ones: the share of the group's digits with ink at that pixel. This lesson uses that share as a probability.",
            "random": "k-means starts from examples picked at random, but then moves every centroid to the mean of its group. What is the mean of a group of pictures? See [Groups without labels: k-means](/course/open/ml-kmeans?lang=en).",
            "count": "The number of pictures says how large a group is; the centroid says where it lies, with one number per feature. What is that number for a pixel? See [Groups without labels: k-means](/course/open/ml-kmeans?lang=en).",
            "digit": "k-means never sees which digit a picture shows: it only has the pixels. What does it work out from them? See [Groups without labels: k-means](/course/open/ml-kmeans?lang=en).",
        },
    )
    quick_centroid
    return (quick_centroid,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Sampling: let the model write](/course/open/lm-sampling?lang=en), your bigram model wrote text that was in none of the plays: it drew one character after another, with the probabilities it had counted. Image generators, chatbots and music generators do the same at a much larger scale: they learned how their examples are spread, and they draw new ones. Such a model is a generative model. This lesson builds one for handwritten digits from counts, random numbers and the k-means of [Groups without labels: k-means](/course/open/ml-kmeans?lang=en): a taste of the domain *Generative AI and multimodal models*, where networks draw pictures from a description.

    **An everyday example.** A child who has seen many trees draws a tree. It is not a copy of one tree the child saw: the trunk stands at the bottom and the leaves are on top, in a shape trees have. Had the child seen only one tree, every drawing would be that tree.
    """)
    return


@app.cell(hide_code=True)
def predict_blob():
    guess_blob = L.guess(
        "blob",
        question="You count, for each of the 784 pixels, how many of the 6,000 training digits have ink there, and draw a new digit with one weighted coin per pixel: ink with the probability you counted. What do you get?",
        options={
            "digit": "A clear digit, another one at every draw",
            "right": "A speckled blob, a mix of all ten digits",
            "noise": "Speckles spread evenly over the whole picture, edges included",
            "copy": "A copy of one of the training digits",
        },
        reveal="**A speckled blob.** The pixel with the most ink, near the middle, has ink in 57% of the training digits, and 153 pixels along the edges never have ink. So a drawn digit has its ink in the middle, 104 pixels on average, as many as a real digit. But every coin is flipped on its own: a pixel does not know whether its neighbors have ink, and the ink of a 1, a 0 and an 8 lands in one blob.",
    )
    guess_blob
    return (guess_blob,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        A **generative model** learns how its examples are spread, and then draws new examples from what it learned. Your bigram model was one: it counted which character follows which, and drew new text with those counts. For pictures of digits, counts work too.

        **One coin per pixel.** First make every pixel ink or no ink: `ink = images > 127` is `True` where a pixel is brighter than halfway. The share of the 6,000 training digits with ink at a pixel is the probability of ink there: `p = ink.mean(axis=0)`, 784 numbers. To draw a digit, flip a weighted coin for every pixel: `rng.random(784) < p` (the same as `rng.random(size=784) < p`) gives `True` where a random number from 0 to 1 is below the probability of that pixel, so a pixel with probability 0.57 gets ink in 57% of the draws. That gives the blob of the guess.

        **Groups first.** k-means splits the training digits into k groups of digits that look alike. The centroid of a group is the mean of its pictures, pixel by pixel: the share of its digits with ink at each pixel: the probabilities of ink of that group. To draw a digit, first draw a group, with its share of the training digits as its probability: `j = rng.choice(k, p=shares)`. Then flip the coins with the probabilities of group `j`. Within a group the digits look alike, so coins that are each flipped on their own do less harm.

        **New, or a copy?** A model that hands back its training digits draws perfect digits, and nothing new. To check, find the nearest training digit: count, for each of the 6,000, how many pixels differ from the drawn digit, and take the smallest count. 0, or only a few pixels, means a copy. For comparison: a real test digit, by another writer, differs from its nearest training digit by 45 pixels on average.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **generative model** | a model that learns how its examples are spread, so that it can draw new examples like them | |
        | `ink = images > 127` | every pixel as ink, `True`, or no ink, `False`: one row of 784 for each digit | |
        | `rng.random(784) < p` | 784 weighted coins at once: `True` where the random number is below the probability of that pixel | |
        | `(ink != digit).sum(axis=1)` | for every training digit, how many of its pixels differ from `digit` | |
        """),
        L.watch_out("Being far from every training digit does not make a digit good: a picture of pure noise is far from all 6,000 too. A generative model has to do two things at once: draw digits that look like the data, and that are not copies of it."),
        mo.md(r"""
        The picture draws five digits, with the seeds 0 to 4, for as many groups as the slider says, found by k-means in the 6,000 training digits. At the top, the probabilities of ink of the group each digit is drawn from: white where almost all digits of the group have ink, gray where some do. In the middle, the drawn digits. At the bottom, the nearest of the 6,000 training digits to each, with how many pixels differ. Move the slider.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_groups_cell():
    def _frame(k):
        return C.explore_frame(int(k), L.lang)

    explore_groups = L.explore("groups", "k", _frame, start=1, values=C.KS, role="",
                               task="Go from 1 group to 6,000. When do the drawn digits start to look like digits, and when do they stop being new?")
    explore_groups
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    With more groups the drawn digits look more like digits, and come closer to the training digits: on average 95 pixels differ with 1 group, 75 with 10, 64 with 50 and 55 with 200. With 6,000 groups, one per training digit, 0 differ: every drawn digit is a copy. The drawn digits stay farther from the training digits than the real test digits, at 45, because of the speckles: a stray dot beside the stroke, or a gap in it, counts as a pixel that differs. Between the blobs and the copies lies a model that draws new digits, and every generative model has to find that place, from this one to an image generator.

    ### Recipe

    To draw new digits from the training digits:

    1. Make every training digit ink or no ink: `ink = images > 127`.
    2. Split the digits into k groups with k-means. The centroids are the probabilities of ink of each group, and the share of the digits in each group is its probability.
    3. Draw a group, with those shares as the probabilities.
    4. Flip a weighted coin for every pixel, with the probabilities of that group.
    5. Find the nearest training digit: how many pixels differ? 0, or only a few, means a copy.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 and 2 of the recipe, with k = 50. The digits come from QMNIST, a set of handwritten digits; the course keeps 6,000 of its training digits and 1,000 of its test digits in `data/qmnist-small.npz`, each as 784 numbers from 0, no ink, to 255. The cell makes the training digits ink or no ink and works out the share of ink at every pixel over all digits: it prints the largest share, the pixel where it is, and how many pixels never have ink. Then k-means with 50 groups; `n_init=1` runs it from one start, which is enough here and takes a fraction of the time. Its centroids are the probabilities of each group, and the shares come from the labels, as a list of 50 means. The cell prints the shape of the probabilities, the smallest and the largest share, and draws the probabilities of group 29. The comments with `#` say which step of the recipe each part is. Run the cell.
    """)
    return


@app.cell
def example_groups():
    import numpy as np
    import matplotlib.pyplot as plt
    from sklearn.cluster import KMeans

    # np.load opens the arrays saved in the file: 6,000 training digits of 28 by 28 pixels
    _images = np.load("data/qmnist-small.npz")["train_images"]
    # 1. ink or no ink, for each of the 784 pixels of each digit
    _ink = _images > 127
    _p = _ink.mean(axis=0)
    print(_ink.shape, round(_p.max(), 3), np.argmax(_p), np.sum(_p == 0))
    # 2. 50 groups; a centroid is the share of ink at each pixel in its group
    _km = KMeans(n_clusters=50, n_init=1, random_state=0).fit(_ink)
    # cluster_centers_ holds the 50 centroids, each a row of 784 numbers
    _probs = _km.cluster_centers_
    _shares = np.array([np.mean(_km.labels_ == j) for j in range(50)])
    print(_probs.shape, _shares.min(), _shares.max())
    # reshape(28, 28) puts the 784 numbers back in 28 rows of 28 pixels
    plt.imshow(_probs[29].reshape(28, 28), cmap="gray")
    plt.show()
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The cell prints `(6000, 784) 0.569 407 153`: 6,000 digits of 784 pixels; the pixel with the most ink is number 407, row 14 and column 15, near the middle, with ink in 57% of the digits; and 153 pixels, along the edges, never have ink. Then `(50, 784) 0.0095 0.0345`: 50 rows of probabilities, and groups that hold from 0.95% to 3.45% of the digits, from 57 to 207 digits. The picture is group 29: a gray 2, white where almost all its 142 digits have ink and gray where some do. k-means never saw a label, yet 136 of those 142 are a 2, and on average 82% of the digits in a group show the same digit.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_draw():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One coin per pixel

        `draw(p, seed)` gets the probability of ink of each of the 784 pixels and a seed, and gives back a drawn digit: 784 times `True` or `False`. `rng` is the random number generator with that seed. Replace the `...` in `digit = ...` with 784 weighted coins: `True` where a random number from 0 to 1 is below the probability of that pixel.

        The check calls `draw(C.P, 0)`: `C.P` is the `_p` of the worked example, the share of all 6,000 training digits with ink at each pixel. Then the seeds 1 and 2, a probability of 0.5, of 0 and of 1 for every pixel, and the probabilities of group 29.
        """),
        L.task("Draw a digit with one weighted coin per pixel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_draw():
    box_draw = L.code_box("draw", lines=7)
    box_draw
    return (box_draw,)


@app.cell(hide_code=True)
def check_draw(box_draw):
    result_draw = L.check("draw", box_draw.value)
    result_draw
    return (result_draw,)


@app.cell(hide_code=True)
def hints_draw():
    L.hints(
        "draw",
        [
            "In [Random numbers and seeds](/course/open/np-random?lang=en), `rng.random(size=n)` gave n floats from 0 up to 1. A random float is below 0.57 in 57% of the draws.",
            "`rng.random(784)` gives one random number for each pixel, and `<` compares two arrays of the same length pixel by pixel, with `True` or `False` for each.",
            "`    digit = rng.random(___) < ___`",
        ],
        why="`rng.random(784) < p` gives 784 booleans: `True` where the random number of that pixel is below its probability. A pixel with probability 0.57 then gets ink for 57% of the seeds, a pixel with probability 0 never, and one with probability 1 always.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_groups():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Groups first

        `draw_from_groups(probs, shares, seed)` gets the probabilities of ink of the groups, one row per group, the share of each group, and a seed. The line under the `...`, `digit = rng.random(784) < probs[j]`, flips the coins with the probabilities of group `j`. Replace the `...` with the number of a group, drawn with `shares` as the probabilities, as `rng.choice` drew a character in [Sampling: let the model write](/course/open/lm-sampling?lang=en).

        The check calls `draw_from_groups(C.PROBS, C.SHARES, 0)`: the 50 groups of the worked example, its `_probs` and `_shares`. Then the seeds 1 to 3, and three made-up groups, `C.THREE`, with the shares `C.THREE_SHARES`.
        """),
        L.task("Draw a group, and then a digit with the probabilities of that group."),
    ])
    return


@app.cell(hide_code=True)
def exercise_groups():
    box_groups = L.code_box("groups", lines=8)
    box_groups
    return (box_groups,)


@app.cell(hide_code=True)
def check_groups(box_groups):
    result_groups = L.check("groups", box_groups.value)
    result_groups
    return (result_groups,)


@app.cell(hide_code=True)
def hints_groups():
    L.hints(
        "groups",
        [
            "In [Sampling: let the model write](/course/open/lm-sampling?lang=en), `rng.choice(n, p=probs)` drew one of the numbers 0 to n − 1, with the probabilities in `probs`.",
            "There is one number per group, `len(shares)` of them. A group with share 0.0345 should come more than three times as often as one with 0.0095.",
            "`    j = rng.choice(___, p=___)`",
        ],
        why="`rng.choice(len(shares), p=shares)` draws group `j` with probability `shares[j]`, so a large group comes more often, in proportion to the training digits it holds. The coins of that group then make a digit that looks like the digits in it.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_nearest():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. New, or a copy?

        `nearest(digit, ink)` gets a drawn digit and the training digits, one per row, and gives back the row of the training digit with the fewest pixels that differ, and how many differ there. Replace the two `...`: `diffs`, for each training digit the number of pixels that differ from `digit`, and `i`, the row with the smallest number.

        The check calls `nearest(C.DRAWN, C.INK)`: `C.DRAWN` is the digit that `draw_from_groups(C.PROBS, C.SHARES, 0)` draws, and `C.INK` is the `_ink` of the worked example. Then a training digit itself, `C.INK[42]`, an empty picture, the first test digit, and a made-up digit of four pixels.
        """),
        L.task("Find the nearest training digit, and how many pixels differ."),
    ])
    return


@app.cell(hide_code=True)
def exercise_nearest():
    box_nearest = L.code_box("nearest", lines=8)
    box_nearest
    return (box_nearest,)


@app.cell(hide_code=True)
def check_nearest(box_nearest):
    result_nearest = L.check("nearest", box_nearest.value)
    result_nearest
    return (result_nearest,)


@app.cell(hide_code=True)
def hints_nearest():
    L.hints(
        "nearest",
        [
            "`ink != digit` compares every training digit with `digit`, pixel by pixel: `True` where they differ. How do you count the `True`s in every row?",
            "`.sum(axis=1)` adds up along every row, as in [Sums and means along an axis](/course/open/np-axis?lang=en); `np.argmin` gives the place of the smallest number, as in k-means.",
            "`    diffs = (ink != digit).sum(axis=___)` and `    i = np.___(diffs)`",
        ],
        why="`ink != digit` has 6,000 rows of 784 booleans; `.sum(axis=1)` counts the pixels that differ for every training digit, and `np.argmin` takes the row with the fewest. For `C.DRAWN` that is row 3179, 79 pixels away: a new 2, not a copy.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_greedy():
    mo.md(r"""
    ### Exercise 4. Greedy pixels
    """)
    return


@app.cell(hide_code=True)
def choice_greedy_cell():
    choice_greedy = L.choice(
        "greedy",
        question="Instead of flipping coins, you give a pixel ink when its probability in the group is above 0.5, as greedy decoding always took the most likely character. How many different digits can you draw from the 50 groups?",
        options={
            "right": "50: every group always gives the same picture",
            "all": "6,000: one for every training digit",
            "endless": "As many as you like: the random numbers make every draw new",
            "none": "None: no pixel has a probability above 0.5",
        },
        correct="right",
        why={
            "right": "Greedy decoding wrote the same text from the same start every time; greedy pixels give every group one picture, its pixels above 0.5. Clean, but only 50 digits ever, each the average shape of its group. Coins give a new digit at every draw, with speckles as the price.",
            "all": "The training digits are not used when you draw: only the 50 rows of probabilities are. What does one group give, again and again?",
            "endless": "Only the group is still drawn at random; within a group nothing random is left, and its probabilities decide every pixel. How many groups are there to choose from?",
            "none": "Within a group, the pixels of the stroke have ink in most of its digits: group 29 has many pixels above 0.5. What does a group give when you take those pixels?",
        },
    )
    choice_greedy
    return (choice_greedy,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Sampling: let the model write](/course/open/lm-sampling?lang=en), your bigram model drew new text from counted probabilities; here the same idea drew new digits: a probability of ink per pixel, a weighted coin per pixel, and the groups of [Groups without labels: k-means](/course/open/ml-kmeans?lang=en) to keep the pixels of one digit together. The nearest training digit told a new digit from a copy. The domain *Generative AI and multimodal models* goes much further: two networks that train against each other, models that remove noise step by step until a picture is left, and image generators that make a picture from a description. With *Show extra lessons* on, *Spam or not: naive Bayes* comes next, where counted words sort messages into spam and ok. In the next lesson, *What a paper, a preprint and peer review are*, you start reading research yourself.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_greedy, result_draw, result_groups, result_nearest):
    L.wrap_up(result_draw, result_groups, result_nearest, choice_greedy)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
