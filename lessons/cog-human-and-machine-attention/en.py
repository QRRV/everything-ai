# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-human-and-machine-attention. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-human-and-machine-attention", "en")
    C = L.checks   # the made-up displays and values, looks and blend, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [What you miss: the limits of attention](/course/open/cog-attention-limits?lang=en) and [Attention: every word looks at the others](/course/open/attn-idea?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_blink():
    quick_blink = L.choice(
        "quick-blink",
        question="With the model of the attentional blink, a second target is missed when it comes 200 up to and including 500 ms after the first. Which second target is missed?",
        options={
            "early": "One 100 ms after the first",
            "right": "A target that comes 300 ms after the first",
            "late": "One 700 ms after the first",
            "none": "None of them, since a target in a fast stream is always seen once the eyes are on the stream",
        },
        correct="right",
        why={
            "right": "Right: 300 is at least 200 and at most 500. In this lesson, you see how attention in people searches a display, and how it differs from attention in a transformer.",
            "early": "100 ms is right after the first target, before the window starts. Where does the window begin? See [What you miss: the limits of attention](/course/open/cog-attention-limits?lang=en).",
            "late": "700 ms is after the window has closed, and the target is seen again. Where does the window end? See [What you miss: the limits of attention](/course/open/cog-attention-limits?lang=en).",
            "none": "Looking is not the same as seeing: in the window, a second target is often missed even with the eyes on the stream. Which target falls in the window? See [What you miss: the limits of attention](/course/open/cog-attention-limits?lang=en).",
        },
    )
    quick_blink
    return (quick_blink,)


@app.cell(hide_code=True)
def quick_check_weights():
    quick_weights = L.choice(
        "quick-weights",
        question="In attention, as in a transformer, how does every word get its new vector?",
        options={
            "own": "It keeps its own embedding, and reads the others",
            "right": "A weighted average of all embeddings, with the softmax of the dot products as weights",
            "sum": "The plain sum of all embeddings, without weights",
            "best": "It takes the embedding of the one word that matches it best, and leaves every other word out of the calculation",
        },
        correct="right",
        why={
            "right": "Right: every word gets a weight, and the new vector mixes all embeddings. In this lesson, you compare that with attention in people.",
            "own": "Attention mixes: the new vector is built from the embeddings of all words, its own included. How are they mixed? See [Attention: every word looks at the others](/course/open/attn-idea?lang=en).",
            "sum": "Without weights, every word would count the same, however well it matches. What does the softmax of the dot products add? See [Attention: every word looks at the others](/course/open/attn-idea?lang=en).",
            "best": "That would be a spotlight on one word; attention gives every word a weight, larger where the match is better. What does the softmax do with all the dot products? See [Attention: every word looks at the others](/course/open/attn-idea?lang=en).",
        },
    )
    quick_weights
    return (quick_weights,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    The word attention leads two lives. In psychology, it is what people pay: it picks out what gets processed, and it has limits. In a transformer, it is a calculation, the one you met in [Attention: every word looks at the others](/course/open/attn-idea?lang=en). In this lesson, you see how people search a display, with a theory from 1980, and compare it with what a transformer does. With Python, you write a search that looks at one item after another, and the weighted average that a transformer computes over all inputs at once.

    **An everyday example.** One lit window in a dark building jumps out at you at once. To find one lit window with open curtains among lit windows with closed curtains and dark windows with open curtains, you have to go window by window.
    """)
    return


@app.cell(hide_code=True)
def predict_popout():
    guess_popout = L.guess(
        "popout",
        question="A display shows one big X among small Xs. Does finding the big X take longer with 30 items than with 6? Answer before you read on.",
        options={
            "right": "Hardly: the big X pops out",
            "five": "About five times as long",
            "twice": "About twice as long",
            "always": "Much longer, since people always look at the items one at a time, whatever the display",
        },
        reveal="**Hardly.** In the words of an open textbook on perception, in such a search on one feature, \"Reaction time remains constant regardless of the number of distractors\". For a big X among big Os and small Xs, a target with two features, \"Reaction time increases with more distractors because focused attention is required to bind features together\".",
    )
    guess_popout
    return (guess_popout,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two stages.** "Feature integration theory is a theory of attention developed in 1980 by Anne Treisman and Garry Gelade" (English Wikipedia). An open textbook on perception sums it up: "Treisman proposed that visual processing occurs in two distinct stages." In the first, "different parts of the brain automatically gather information about basic features", such as color, size and shape, "processed automatically and in parallel across the visual field". In the second, attention binds them: "a subject combines individual features of an object to perceive the whole object".

        **Searching a display.** In **visual search**, people look for a target among other items, the distractors. "Feature searches can be performed fast and pre-attentively for targets defined by only one feature": a big X among small Xs pops out, however many there are. But "conjunction searches occur with the combination of two or more features and are identified serially." A big X among big Os and small Xs shares its size with the Os and its shape with the small Xs, so only the combination sets it apart, "leading to slower, serial processing as items are examined one at a time". The Wikipedia article puts it plainly: "Conjunction search is much slower than feature search and requires conscious attention and effort." In Exercise 1, you write a model of that search.

        **Attention in a transformer.** The paper *Attention Is All You Need*, which describes the transformer, puts it this way: "An attention function can be described as mapping a query and a set of key-value pairs to an output, where the query, keys, values, and output are all vectors." And: "The output is computed as a weighted sum of the values, where the weight assigned to each value is computed by a compatibility function of the query with the corresponding key." In [Attention: every word looks at the others](/course/open/attn-idea?lang=en), the compatibility was the dot product, and the softmax made the weights. Every input gets a weight, all inputs count at once, and nothing is looked at in turn. In Exercise 2, you write that weighted average in plain Python.

        **Same name, different thing.** Attention in people selects: it binds the features at one place, then moves on, and what it does not select can be missed, as in [What you miss: the limits of attention](/course/open/cog-attention-limits?lang=en). Attention in a transformer mixes: it never moves from item to item, and an input with a small weight still counts, just a little. When all the weight goes to one input, the weighted average is that one input: the closest a transformer comes to a spotlight.

        The picture shows both sides:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        One feature: a big X among small Xs. Two features: a big X among big Os and small Xs. Transformer: four inputs, each joined to one output by a line, the thicker the line, the larger the weight of that input.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **feature integration theory** | FEE-cher in-tuh-GRAY-shun THEER-ee | a theory of attention in which basic features such as color, size and shape are registered all at once, and focused attention, one place at a time, is needed to combine them into one object | |
        | **visual search** | VIZH-oo-ul SURCH | looking for a target among other items, the distractors; the time it takes can stay the same or grow with every extra item | `looks(items, size, shape)` |
        """),
        L.watch_out("`looks` counts looks, not milliseconds: it is a model of a search that goes from item to item, and says nothing about how long one look takes."),
        L.watch_out("A weight close to 0 is not the same as missing something: the input still counts in the weighted average, just very little."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    How the model searches for a target with two features:

    1. Look at the next item, and count one look.
    2. Check both features: the size and the shape.
    3. If both match the target, stop: the count is the number of looks.
    4. If not, go on with step 1; after the last item, the target is absent, and the search has looked at every item.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 2 and 3 for the first three items of a display, with a big X as the target. An item is two letters: `item[0]` is its size, `"b"` big or `"s"` small, and `item[1]` its shape. Run the cell.
    """)
    return


@app.cell
def example_search():
    items = ["sX", "bO", "bX", "sO"]
    print(items[0][0] == "b", items[0][1] == "X")
    print(items[1][0] == "b", items[1][1] == "X")
    print(items[2][0] == "b", items[2][1] == "X")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The first item has the right shape but not the right size, and the second the right size but not the right shape: each has one feature of the target, and neither is the target. Only the third has both, `True True`: the search stops at look `3`. In Exercise 1, you write this as a loop over all items; in Exercise 2, you compute what a transformer does instead, with every item at once.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_looks():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One item at a time

        `looks(items, size, shape)` gets a display, `items`, a list of items of two letters, and the target's `size`, `"b"` or `"s"`, and `shape`, such as `"X"`. `n` counts the looks: the loop `for item in items` goes from item to item, `n = n + 1` counts one look, and `return n` stops the search. Replace the `...` with the test for the target: the size of `item` is `size`, and its shape is `shape`.

        The check calls `looks(["sX", "bO", "bX", "sO"], "b", "X")`, which should give `3`. Then `looks(["bX", "sX", "bO"], "b", "X")`, which should give `1`, and `looks(["bO", "sX", "bO", "sX"], "b", "X")`, which should give `4`, since the target is absent and the search looks at every item. Then other displays and targets.
        """),
        L.task("Write the test for an item with both the size and the shape of the target."),
    ])
    return


@app.cell(hide_code=True)
def exercise_looks():
    box_looks = L.code_box("looks", lines=8)
    box_looks
    return (box_looks,)


@app.cell(hide_code=True)
def check_looks(box_looks):
    result_looks = L.check("looks", box_looks.value)
    result_looks
    return (result_looks,)


@app.cell(hide_code=True)
def hints_looks():
    L.hints(
        "looks",
        [
            "`item[0]` is the size of `item`, and `item[1]` its shape. The test has two parts: `item[0]` equals `size`, and `item[1]` equals `shape`. Write each as a comparison with `==`, and join the two with `and`.",
            "Check by hand with `looks([\"sX\", \"bO\", \"bX\", \"sO\"], \"b\", \"X\")`: `\"sX\"` has the shape but not the size, `\"bO\"` the size but not the shape, and `\"bX\"` both, at look 3. The check expects `3`.",
            "`        if ___:`",
        ],
        why="`item[0] == size and item[1] == shape` is true only for an item with both features of the target; one feature alone does not set it apart in this display, so the search has to look at one item after another.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_blend():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. All at once

        `blend(values, weights)` gets a list of `values`, one for each input, and a list of `weights` that add up to 1, one for each value. `total` starts at 0, and the loop `for k in range(len(values))` goes over every place `k`. Replace the `...` with what place `k` adds to the total: its value, counted with its weight.

        The check calls `blend([2, 4], [0.5, 0.5])`, which should give `3.0`, an ordinary average. Then `blend([1, 5, 9], [0.0, 1.0, 0.0])`, which should give `5.0`, with all the weight on one value, and `blend([0, 6, 3], [0.25, 0.25, 0.5])`, which should give `3.0`. Then other values and weights.
        """),
        L.task("Write what place `k` adds to the total: its value, counted with its weight."),
    ])
    return


@app.cell(hide_code=True)
def exercise_blend():
    box_blend = L.code_box("blend", lines=6)
    box_blend
    return (box_blend,)


@app.cell(hide_code=True)
def check_blend(box_blend):
    result_blend = L.check("blend", box_blend.value)
    result_blend
    return (result_blend,)


@app.cell(hide_code=True)
def hints_blend():
    L.hints(
        "blend",
        [
            "`values[k]` is the value at place `k`, and `weights[k]` its weight; `total` adds up what every place brings. A weighted average counts each value as much as its weight says: multiply the two with `*`.",
            "Check by hand with `blend([2, 4], [0.5, 0.5])`: place 0 adds 0.5 times 2, which is 1.0, and place 1 adds 0.5 times 4, which is 2.0. The check expects `3.0`.",
            "`        total = total + ___`",
        ],
        why="`weights[k] * values[k]` counts every value as much as its weight: all values take part at once, and the result lies between them, or on one of them when all the weight is there.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. Same word

    Use what you know about both kinds of attention.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="A transformer reads a sentence of 50 words. Which is true of its attention, as in this lesson?",
        options={
            "serial": "It looks at the words one at a time and stops at a match",
            "right": "Every word gets a weight, and all words count at once",
            "blink": "It misses a word that comes right after an important one",
            "bind": "It needs focused attention to bind features, as in the second stage of feature integration theory, so every extra word costs it one more look",
        },
        correct="right",
        why={
            "right": "Right: a weighted average over all inputs at once, with no search from item to item. Which of the two kinds of attention needs one more look for every extra item?",
            "serial": "That is the search of Exercise 1, the way people find a target with two features. What does a transformer compute instead?",
            "blink": "That is the attentional blink, a limit of attention in people. Does a weighted average skip an input?",
            "bind": "Binding features at one place after another is the second stage in people, after feature integration theory. What does a transformer compute instead, in one go?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What you miss: the limits of attention](/course/open/cog-attention-limits?lang=en), you saw what attention in people can miss; here, you saw how it searches: one feature at once, a combination one item at a time. In [Attention: every word looks at the others](/course/open/attn-idea?lang=en), attention was a weighted average, and here, your `blend` computed one in plain Python, over all inputs at once. The same word names two different things. In *Theory of mind: what others believe and want*, you turn from what people see to what people understand of the minds of others.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_blend, result_looks):
    L.wrap_up(result_looks, result_blend, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
