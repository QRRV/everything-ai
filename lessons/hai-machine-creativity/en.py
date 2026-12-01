# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-machine-creativity. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-machine-creativity", "en")
    C = L.checks   # novelty and creative, the made-up tunes and ratings, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Can a machine make something new? The Lovelace objection](/course/open/phil-lovelace-objection?lang=en) and [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_new():
    quick_new = L.choice(
        "quick-new",
        question="A made-up program writes a tune that is new to the program, but a composer wrote the same tune in 1850. In Margaret Boden's words, is the program's tune P-creative or H-creative?",
        options={
            "h": "H-creative, since the program never heard the old tune",
            "right": "P-creative: new to the program, not to history",
            "both": "Both, since the tune is new to the program",
            "neither": "Neither, since a machine can only do what we tell it to, as Lovelace wrote",
        },
        correct="right",
        why={
            "right": "Right: new to the one who comes up with it is P-creative, and H-creative asks for new to all of history. How would a program know whether a tune is new to history?",
            "h": "H-creative asks for new to all of history, and the composer of 1850 came earlier. What is a tune that is new only to its maker? See [Can a machine make something new? The Lovelace objection](/course/open/phil-lovelace-objection?lang=en).",
            "both": "New to the program makes the tune P-creative, and H-creative asks for more: new to all of history, and the composer of 1850 came earlier. Which word is left? See [Can a machine make something new? The Lovelace objection](/course/open/phil-lovelace-objection?lang=en).",
            "neither": "That is the Lovelace objection, and Boden's two words do not depend on it: they ask to whom the tune is new. Which kind asks only for new to its maker? See [Can a machine make something new? The Lovelace objection](/course/open/phil-lovelace-objection?lang=en).",
        },
    )
    quick_new
    return (quick_new,)


@app.cell(hide_code=True)
def quick_check_distance():
    quick_distance = L.choice(
        "quick-distance",
        question="How far apart are the vectors `[1, 2]` and `[4, 6]`?",
        options={
            "squares": "25, the sum of the squares",
            "plus": "7, adding 3 and 4",
            "right": "5, the length of `[3, 4]`",
            "cosine": "About 1, since both vectors point nearly the same way",
        },
        correct="right",
        why={
            "right": "Right: the difference is `[3, 4]`, and its length is the square root of 9 + 16. Would a copy of a tune lie 0 away from the tune?",
            "squares": "9 + 16 = 25 is the sum of the squares, and the distance is its square root. What is the square root of 25? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
            "plus": "3 + 4 adds the differences, and the distance squares them first, adds them up, and takes the square root. What does that give? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
            "cosine": "That is the cosine similarity, which only looks at the direction. How long is the difference, `[3, 4]`? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
        },
    )
    quick_distance
    return (quick_distance,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Can a machine make something new? The Lovelace objection](/course/open/phil-lovelace-objection?lang=en), you saw that new alone is not creative. Today, programs write stories, poems and tunes on request. This lesson shows the kinds of creativity that Margaret Boden tells apart, and two numbers that researchers use to judge what a program makes: how new it is, and how good. You measure how new with a distance, as in [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).

    **An everyday example.** A music app writes "a brand new tune" in the style you ask for. It sounds fresh. But is it new, or a tune you heard before with one note changed?
    """)
    return


@app.cell(hide_code=True)
def predict_poems():
    guess_poems = L.guess(
        "poems",
        question="Porter and Machery (2024) showed non-expert readers poems by human poets, and poems that ChatGPT 3.5 wrote in the style of those poets. For each poem, the readers said whether a person or AI wrote it. How often were they right? Answer before you read on.",
        options={
            "quarter": "About one time in four",
            "right": "A little less than half the time",
            "most": "About three times in four",
            "all": "Nearly always, since AI poems are easy to spot by their dull rhymes",
        },
        reveal="**A little less than half the time: 46.6% of the judgments were right.** The abstract says that \"participants performed below chance levels in identifying AI-generated poems\", and that \"participants were more likely to judge AI-generated poems as human-authored than actual human-authored poems\". The reason the authors give: \"AI-generated poems were rated more favorably in qualities such as rhythm and beauty\". That readers like a poem, or take it for human, does not yet say that it is new.",
    )
    guess_poems
    return (guess_poems,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three kinds.** For Boden (1998), a creative idea is "novel, surprising, and valuable", and novel to its maker (P-creative) or to all of history (H-creative). Boden then tells three kinds apart. The first kind "involves novel (improbable) combinations of familiar ideas": **combinational creativity** is making something new by joining familiar ideas in an unfamiliar way, such as a poetic image, a collage or a pun. The second kind "involves the generation of novel ideas by the exploration of structured conceptual spaces", such as a new tune in a known style. The third kind changes the space itself, "so that new structures can be generated which could not have arisen before": **transformational creativity** is changing the rules of a style, so that things can be made that could not be made before; exploratory creativity, by contrast, finds new things within the rules.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What AI does well.** Boden wrote that "Computer models of creativity include examples of all three types", but: "As yet, those focussed on the second (exploratory) type are the most successful." The hard part, Boden expected, comes after the making: "AI will have less difficulty in modelling the generation of new ideas than in automating their evaluation." Changing the space does not guarantee value either: "if the space is transformed then the resulting structures may not have any interest or value".
        """),
        mo.md(r"""
        **How new is it?** Graeme Ritchie (2007) proposed to judge a program by its output, with two questions at the core: "Novelty: To what extent is the produced item dissimilar to existing examples of its genre?" and "Quality: To what extent is the produced item a high quality example of its genre?" The existing examples form the inspiring set: it "could be all the relevant artefacts known to the program designer", and an output that lies in it is a "reinvention". A **novelty score** is a number for how new an output is, often its distance to the nearest known examples; it says nothing about whether the output is any good. Lehman and Stanley (2011) let a program search for novelty alone, with this score: "A simple measure of sparseness at a point is the average distance to the k-nearest neighbors of that point". In their maze, the behavior was the ending position of a simulated robot, and k was 15. With k = 1, the score is the distance to the nearest known example.
        """),
        mo.md(r"""
        **How good is it, and for whom?** Quality is usually rated by people. Doshi and Hauser (2024) had 293 writers write a short story, without AI, with one idea from GPT-4, or with up to five, and 600 other people rated the stories. With five ideas available, the stories were rated 8.1% more novel and 9.0% more useful, and for the writers with a low score on a test of creativity, 10.7% and 11.5%. But the authors measured how alike the stories were, with the cosine similarity of lists of numbers that stand for the stories, and found that "generative AI–enabled stories are more similar to each other than stories by humans alone". Each story got better, and together they covered less ground: "collectively a narrower scope of novel content is produced". In Exercise 1, `novelty(tune, known)` gives the distance from a tune to the nearest known tune, and in Exercise 2, `creative(novel, value, min_novel, min_value)` asks for both a high enough novelty and a high enough value.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **combinational creativity** | kom-bih-NAY-shun-ul kree-ay-TIV-ih-tee | making something new by joining familiar ideas in an unfamiliar way, such as a poetic image, a collage or a pun | — |
        | **transformational creativity** | trans-for-MAY-shun-ul kree-ay-TIV-ih-tee | changing the rules of a style, so that things can be made that could not be made before; exploratory creativity, by contrast, finds new things within the rules | — |
        | **novelty score** | NOV-ul-tee skor | a number for how new an output is, often its distance to the nearest known examples; it says nothing about whether the output is any good | `novelty(tune, known)` |
        """),
        L.watch_out("The six known tunes, the eight tunes of the generator, the ratings of listeners, the bars of 2 and 6, the tunes of the worked example and the program of Exercise 3 are made up by the course. The studies and their numbers are real, such as the 293 writers of Doshi and Hauser and the 46.6% of Porter and Machery."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To judge what a program makes by two numbers:

    1. Collect the known examples: what the program learned from, or what its makers knew.
    2. Give each output a novelty score: its distance to the nearest known example. A copy scores 0.
    3. Have people rate the value of each output, and keep that number apart from the novelty.
    4. Count an output only when both numbers reach their bar, and look at what the numbers miss, such as a known tune played one step higher.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Tune B of the pictures against known tune 1: the same five notes, apart from the last, which is 3 instead of 1. The `for` loop goes through the notes with `range(len(tune))`, adds up the squares of the differences in `total`, and `total ** 0.5` takes the square root, as in [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en). Run the cell.
    """)
    return


@app.cell
def example_distance():
    tune = [1, 3, 5, 3, 3]
    other = [1, 3, 5, 3, 1]
    total = 0
    for i in range(len(tune)):
        total = total + (tune[i] - other[i]) ** 2
    print(total, total ** 0.5)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Only the last note differs, by 2, so `total` is 4 and the distance 2.0. In Exercise 1, this loop runs once for each known tune, and your `novelty` keeps the right one of the distances. In Exercise 2, you set the novelty against the value.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_novelty():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How new is a tune?

        `novelty(tune, known)` gives the novelty score of a tune: its distance to the nearest known tune. `tune` is a list of notes, and `known` is a list of known tunes. For each `other` tune in `known`, the function works out `total` with the loop of the worked example, over the notes `i` in `range(len(tune))`, and adds the distance to `distances` with `distances.append(total ** 0.5)`. Replace the `...` with the smallest of the `distances`.

        The check calls `novelty([1, 2, 3], [[1, 2, 3], [5, 5, 5]])`, which should give `0.0`: a copy. Then `novelty([4, 4], [[1, 0], [8, 8]])`, which should give `5.0`, and `novelty([2, 6], [[2, 2], [5, 2]])`, which should give `4.0`. Then more cases, with the eight tunes of the picture among them.
        """),
        L.task("Give the distance to the nearest known tune: the smallest of the distances."),
    ])
    return


@app.cell(hide_code=True)
def exercise_novelty():
    box_novelty = L.code_box("novelty", lines=9)
    box_novelty
    return (box_novelty,)


@app.cell(hide_code=True)
def check_novelty(box_novelty):
    result_novelty = L.check("novelty", box_novelty.value)
    result_novelty
    return (result_novelty,)


@app.cell(hide_code=True)
def hints_novelty():
    L.hints(
        "novelty",
        [
            "`distances` holds one distance for each known tune. Python's `min` gives the smallest number of a list, as `max` gives the largest. The `return` line gives it back.",
            "Check by hand with `novelty([0, 0], [[6, 8], [3, 4]])`: the distances are 10 and 5, and the nearest known example lies 5 away. So the check expects `5.0`.",
            "`    return ___`",
        ],
        why="`min(distances)` gives the smallest distance: the known tune nearest to `tune`. In the cases that the check shows first, the nearest known example comes first in the list, so a function that only looks at `distances[0]` only shows up as wrong in the other cases.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_creative():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. New and good

        `creative(novel, value, min_novel, min_value)` gives, for each output, `True` when it counts as creative by two numbers: its novelty is at least `min_novel`, and its value is at least `min_value`. `novel` and `value` are lists with one score for each output, so `novel[i]` and `value[i]` belong to output `i`. The function builds the list in one line, for each `i` in `range(len(novel))`. Replace the `...` with a condition: output `i` is new enough and good enough.

        The check calls `creative([3, 1], [8, 9], 2, 6)`, which should give `[True, False]`. Then `creative([4, 5], [5, 7], 2, 6)`, which should give `[False, True]`, and `creative([0.5, 3, 6], [2, 7, 9], 2, 6)`, which should give `[False, True, True]`. Then more cases, with the eight tunes of the picture among them.
        """),
        L.task("Count an output only when its novelty and its value both reach their bar."),
    ])
    return


@app.cell(hide_code=True)
def exercise_creative():
    box_creative = L.code_box("creative", lines=3)
    box_creative
    return (box_creative,)


@app.cell(hide_code=True)
def check_creative(box_creative):
    result_creative = L.check("creative", box_creative.value)
    result_creative
    return (result_creative,)


@app.cell(hide_code=True)
def hints_creative():
    L.hints(
        "creative",
        [
            "`novel[i] >= min_novel` is `True` when output `i` is new enough, and `value[i]` is the value of output `i`, with its bar `min_value`. `and` gives `True` only when the conditions on both sides are `True`. The list goes over every `i` in `range(len(novel))`, and `return` gives it back.",
            "Check by hand with `creative([2, 6], [9, 3], 2, 6)`: the first output lies exactly on the bar of novelty, 2, and has a value of 9; the second is new, but its value of 3 is below 6. So the check expects `[True, False]`.",
            "`    return [___ for i in range(len(novel))]`",
        ],
        why="`novel[i] >= min_novel and value[i] >= min_value` asks for both: new enough and good enough. With `>`, an output exactly on a bar drops out. In the cases that the check shows first, no output lies exactly on a bar, so `>` only shows up as wrong in the other cases.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_kind():
    mo.md(r"""
    ### Exercise 3. Which kind?

    Use Boden's three kinds of creativity.
    """)
    return


@app.cell(hide_code=True)
def choice_kind_cell():
    choice_kind = L.choice(
        "kind",
        question="A made-up program has learned the rules of a style of tunes. It writes new tunes that keep to those rules, in parts of the style that no one had tried yet. Which of Boden's kinds of creativity is that?",
        options={
            "combinational": "Combinational: it joins two familiar ideas",
            "transformational": "Transformational: it changes the rules of the style",
            "right": "Exploratory: a new place within the rules",
            "none": "None of the three, since a program that follows rules only does what it was told",
        },
        correct="right",
        why={
            "right": "Right: the rules stay as they are, and the program finds new places within them. Boden found such programs the most successful; would a tune that breaks a rule of the style count as a failure or as a change of the rules?",
            "combinational": "Combinational creativity joins familiar ideas from different places, and this program stays within one style. What does a program do that finds new places within the rules?",
            "transformational": "The program keeps to the rules, and transformational creativity changes them. What does a program do that finds new places within the rules?",
            "none": "That is the Lovelace objection, and Boden's kinds do not depend on it: Boden counted computer models of all three types. What does a program do that finds new places within the rules?",
        },
    )
    choice_kind
    return (choice_kind,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Can a machine make something new? The Lovelace objection](/course/open/phil-lovelace-objection?lang=en), you saw that new alone is not creative. Here, you measured new and good apart. By your `novelty`, the copy A scores 0 and the jumble D 6.6, and by your `creative`, C, E, F and H are new enough and good enough. But H is known tune 2 one step higher: a distance between notes does not hear that, and Boden's third word, surprising, has no number here at all. As in [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en), the distance is the square root of the sum of the squared differences. The value came from ratings by people, and in *Where labels come from*, you look at where such labels come from.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_kind, result_novelty, result_creative):
    L.wrap_up(result_novelty, result_creative, choice_kind)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
