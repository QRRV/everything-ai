# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-gestalt. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-gestalt", "en")
    C = L.checks   # the made-up rows of dots and shades, groups and alike, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [From eye to object: how vision works](/course/open/cog-vision?lang=en), and one about [Groups without labels: k-means](/course/open/ml-kmeans?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cell():
    quick_cell = L.choice(
        "quick-cell",
        question="A model simple cell is a filter of 3 by 3 numbers that it multiplies with a patch of pixels. When does it respond most?",
        options={
            "light": "When the patch is all light",
            "right": "When the patch holds an edge at the cell's own angle",
            "dark": "When the patch is all dark",
            "same": "Always the same, since every cell adds up nine numbers whatever the patch shows",
        },
        correct="right",
        why={
            "right": "Right: light where the filter holds 1 and none where it holds -1 gives the largest sum. In this lesson, you go from single edges to whole groups and shapes.",
            "light": "An even patch, all light, gives 0: the 1s and the -1s of the filter cancel out. What does the patch need for the sum to be large? See [From eye to object: how vision works](/course/open/cog-vision?lang=en).",
            "dark": "A dark patch gives 0 for every pixel, so the sum is 0. What does the patch need for the sum to be large? See [From eye to object: how vision works](/course/open/cog-vision?lang=en).",
            "same": "The sum depends on the pixels: each pixel is multiplied by the filter's number at the same place. Which patch makes the most products large? See [From eye to object: how vision works](/course/open/cog-vision?lang=en).",
        },
    )
    quick_cell
    return (quick_cell,)


@app.cell(hide_code=True)
def quick_check_k():
    quick_k = L.choice(
        "quick-k",
        question="What must you choose before k-means can split examples without labels into clusters?",
        options={
            "right": "k, the number of clusters",
            "labels": "Labels for the examples",
            "nothing": "Nothing: k-means finds the number of clusters on its own",
            "order": "The order of the examples, since k-means needs them sorted from small to large first",
        },
        correct="right",
        why={
            "right": "Right: you choose k, and k-means puts every example in one of k clusters. In this lesson, a rule groups dots by a gap instead, and the number of groups follows from the dots.",
            "labels": "k-means works without labels; you only use labels you held back to judge the clusters afterward. What number does k-means need? See [Groups without labels: k-means](/course/open/ml-kmeans?lang=en).",
            "nothing": "k-means starts with k centroids, so it needs k before its first step. What does the k stand for? See [Groups without labels: k-means](/course/open/ml-kmeans?lang=en).",
            "order": "k-means looks at distances between examples and centroids, so the order of the examples does not matter. What number does it need? See [Groups without labels: k-means](/course/open/ml-kmeans?lang=en).",
        },
    )
    quick_k
    return (quick_k,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Look at this page: you see words, lines and paragraphs, not loose letters on a white ground. Your brain groups the parts into wholes before you think about them. A computer gets only a list of pixels or positions, and it groups them only by a rule it is given or one it learns. In this lesson, you meet the Gestalt principles, the rules psychology found for how people group what they see. With Python, you write two of them as rules for a computer: grouping by distance and grouping by shade.

    **An everyday example.** In a restaurant, four chairs around a table read as one table for four, not as five loose things. The chairs are close to the table and alike, and that is enough for your eyes to group them.
    """)
    return


@app.cell(hide_code=True)
def predict_closure():
    guess_closure = L.guess(
        "closure",
        question="A circle is drawn with four small gaps in its line. What do most people see? Answer before you read on.",
        options={
            "pieces": "Four separate curved lines",
            "right": "One circle, with a few gaps in it",
            "square": "A square, since there are four pieces",
            "nothing": "Nothing in particular: an outline that is not closed does not form a shape for the eye",
        },
        reveal="**One circle.** In the words of the English Wikipedia, \"The principle of closure refers to the mind's tendency to see complete figures or forms even if a picture is incomplete\". The gaps do not stop you from seeing one shape.",
    )
    guess_closure
    return (guess_closure,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A whole before its parts.** Gestalt psychology grew from work by Max Wertheimer, with "Wolfgang Köhler and Kurt Koffka", in the early 20th century. A psychology textbook of OpenStax explains the name: the word gestalt "literally means form or pattern", and "its use reflects the idea that the whole is different from the sum of its parts".

        **The principles.** In the words of the English Wikipedia, "The principles of grouping (or Gestalt laws of grouping) are a set of principles in psychology, first proposed by Gestalt psychologists". The **Gestalt principles** describe how people see parts as a whole. Four of them:

        - Proximity: "things that are close to one another tend to be grouped together" (OpenStax).
        - Similarity: "things that are alike tend to be grouped together" (OpenStax).
        - Continuity: "Humans have a tendency to group and organize lines or curves that follow an established direction" (Wikipedia).
        - Closure: "we organize our perceptions into complete objects rather than as a series of parts" (OpenStax).

        Next to these, the eye splits a scene into a figure and a ground: "Figure is the object or person that is the focus of the visual field, while the ground is the background." Sometimes two principles point to different groups; Exercise 3 asks what happens then.

        **Rules for a computer.** A computer that gets a list of positions sees no groups in it, so you give it a rule. Proximity becomes: a dot starts a new group where it is more than a gap away from its neighbor. Similarity becomes: a dot starts a new group where its shade differs by more than a step from its neighbor's. [Groups without labels: k-means](/course/open/ml-kmeans?lang=en) groups by distance too, but there you choose k, the number of groups; with a gap, you choose how far apart two groups must be, and the number of groups follows from the dots.

        **Or the computer learns it.** A paper first posted on arXiv in 2019 examined "the law of closure" in a network that learned from photos: "a state-of-the-art convolutional neural network, trained to classify natural images, exhibits closure", "as assessed by similarity of internal representations". Nobody wrote a rule for closure into that network.

        The picture shows the four principles:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Proximity: eight dots in two clumps, seen as two groups. Similarity: a grid with even spaces, whose rows are solid and hollow by turns, seen as rows. Continuity: two smooth lines that cross, seen as two lines and not as four pieces. Closure: a circle with four gaps, seen as one circle.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Gestalt principles** | geh-SHTALT PRIN-suh-pulz | rules that describe how people see parts as a whole: things that are close together or alike form a group, a line that follows one direction stays one line, and an outline with gaps is seen as closed | `groups(xs, gap)`, `alike(shades, step)` |
        """),
        L.watch_out("The Gestalt principles describe what people tend to see; they are not laws of nature. In this lesson's code, a fixed gap or step is a model of a principle, not how people group."),
        L.watch_out("Proximity in this lesson links neighbors: a long chain of close dots is one group, however wide the chain gets."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To group a row of dots from left to right:

    1. Start the first group with the first dot.
    2. For each next dot, measure how far it is from its neighbor on the left, or how much its shade differs.
    3. If that is more than the gap or the step, start a new group with this dot.
    4. Otherwise, add the dot to the last group.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 and 3 for the dots at 1, 2, 3 and 7, with a gap of 2: the distance from the dot at 2 to its neighbor on the left, the distance from the dot at 7 to its neighbor, and whether that distance is more than the gap. Run the cell.
    """)
    return


@app.cell
def example_distances():
    xs = [1, 2, 3, 7]
    gap = 2
    print(xs[1] - xs[0])
    print(xs[3] - xs[2])
    print(xs[3] - xs[2] > gap)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The dots at 1 and 2 are `1` apart, close enough to stay in one group. The dots at 3 and 7 are `4` apart, more than the gap of 2, so the test gives `True`: the dot at 7 starts a new group. In Exercise 1, you write that test for every dot of a row; in Exercise 2, you do the same with shades.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_groups():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Close together

        `groups(xs, gap)` gets the positions `xs` of dots along a line, from left to right, and a distance `gap`, and gives back the dots in groups: a list of lists. `out` starts with one group that holds the first dot. The loop `for k in range(1, len(xs))` visits every next dot, `xs[k]`. If the test is true, `out.append([xs[k]])` starts a new group with that dot; otherwise, `out[-1]` is the last group so far, and `out[-1].append(xs[k])` adds the dot to it. Replace the `...` with the test: the dot at `k` is more than `gap` away from its neighbor on the left.

        The check calls `groups([1, 2, 3, 7, 8, 12], 2)`, which should give `[[1, 2, 3], [7, 8], [12]]`. Then `groups([5, 7, 12], 2)`, which should give `[[5, 7], [12]]`, since 5 and 7 are exactly 2 apart and stay together, and `groups([4], 3)`, a single dot, which should give `[[4]]`. Then other rows, among them `ROW`.
        """),
        L.task("Write the test for a dot that starts a new group because it is far from its neighbor."),
    ])
    return


@app.cell(hide_code=True)
def exercise_groups():
    box_groups = L.code_box("groups", lines=9)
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
            "In the loop, `xs[k]` is the dot at place `k`, and the dot just before it, its neighbor on the left, is at place `k - 1`. The `if` should be true when these two dots are more than `gap` apart.",
            "Check by hand with `groups([1, 2, 3, 7, 8, 12], 2)`: from 3 to 7 is a distance of 4, more than 2, so 7 starts a new group; from 7 to 8 is 1, so 8 joins the group of 7. The check expects `[[1, 2, 3], [7, 8], [12]]`.",
            "`        if ___:`",
        ],
        why="`xs[k] - xs[k - 1] > gap` is true when the dot at `k` is more than `gap` away from its neighbor on the left; then the dot starts a new group, and otherwise it joins the last group, `out[-1]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_alike():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Alike

        `alike(shades, step)` gets the shades of dots in a row with even spaces, from 0 (faint) to 9 (solid), and a number `step`, and gives back the shades in groups, the same way as `groups`: `out`, the loop `for k in range(1, len(shades))`, `out.append` and `out[-1].append`. Now a dot starts a new group when its shade differs by more than `step` from the shade of its neighbor on the left. A shade can be higher or lower than its neighbor's, and `abs` gives the size of a difference without its sign: `abs(-4)` is `4`, and so is `abs(4)`. Replace the `...` with the test.

        The check calls `alike([1, 2, 6, 7, 9], 2)`, which should give `[[1, 2], [6, 7, 9]]`. Then `alike([3, 3, 3], 1)`, which should give `[[3, 3, 3]]`, and `alike([0, 9], 4)`, which should give `[[0], [9]]`. Then other rows, among them `SHADES`.
        """),
        L.task("Write the test for a dot that starts a new group because its shade differs from its neighbor's."),
    ])
    return


@app.cell(hide_code=True)
def exercise_alike():
    box_alike = L.code_box("alike", lines=9)
    box_alike
    return (box_alike,)


@app.cell(hide_code=True)
def check_alike(box_alike):
    result_alike = L.check("alike", box_alike.value)
    result_alike
    return (result_alike,)


@app.cell(hide_code=True)
def hints_alike():
    L.hints(
        "alike",
        [
            "`shades[k]` is the shade at place `k`, and `shades[k - 1]` the shade on its left. Their difference is below zero when the shade goes down, so take its size with `abs`, and compare that size with `step`.",
            "Check by hand with `alike([1, 2, 6, 7, 9], 2)`: from 2 to 6 the shade changes by 4, more than 2, so 6 starts a new group; from 7 to 9 it changes by 2, not more than 2, so 9 stays. The check expects `[[1, 2], [6, 7, 9]]`.",
            "`        if ___:`",
        ],
        why="`abs(shades[k] - shades[k - 1]) > step` is true when two neighbors differ by more than `step`, whether the shade goes up or down; then the dot starts a new group.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_conflict():
    mo.md(r"""
    ### Exercise 3. When principles disagree

    Use what you know about the principles.
    """)
    return


@app.cell(hide_code=True)
def choice_conflict_cell():
    choice_conflict = L.choice(
        "conflict",
        question="In a grid of dots, proximity points to one set of groups and similarity to another. What does the English Wikipedia say happens when two principles disagree?",
        options={
            "proximity": "Proximity always wins, since distance comes first",
            "right": "Either one can win, depending on the figure",
            "similarity": "Similarity always wins, since shape and color come first",
            "neither": "People see no groups at all when two principles disagree, only loose dots, until they look away",
        },
        correct="right",
        why={
            "right": "Right: \"Either principle can dominate the other, depending on the application and combination of the two.\" In one figure of the article, \"the similarity principle dominates the proximity principle; the rows are probably seen before the columns.\" How would you change the figure to let proximity win?",
            "proximity": "In one figure of the article, similarity beats proximity, so proximity does not always win. What would decide which principle wins?",
            "similarity": "The article says either principle can dominate; it depends on the figure. What could make proximity win?",
            "neither": "People still see groups; the question is which ones. Which principle wins, and what decides that?",
        },
    )
    choice_conflict
    return (choice_conflict,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [From eye to object: how vision works](/course/open/cog-vision?lang=en), single cells responded to edges at one place; here, you saw how people group such parts into wholes. [Groups without labels: k-means](/course/open/ml-kmeans?lang=en) grouped examples by distance with k chosen in advance; the proximity rule of this lesson groups by a gap, and the number of groups follows. In *What you miss: the limits of attention*, you look at what people do not see, even when it is right in front of them.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_conflict, result_alike, result_groups):
    L.wrap_up(result_groups, result_alike, choice_conflict)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
