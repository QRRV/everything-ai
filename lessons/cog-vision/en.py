# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-vision. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-vision", "en")
    C = L.checks   # the made-up patches, images and filters, respond and scan, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Senses, and combining them](/course/open/cog-senses?lang=en), and one about [Convolution: one small filter slides over the image](/course/open/cnn-convolution-idea?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_weights():
    quick_weights = L.choice(
        "quick-weights",
        question="Seeing and touch both judge the height of a ridge, and both have a spread of 2 mm. Which share of the weight does seeing get in cue combination?",
        options={
            "all": "1: seeing always wins",
            "right": "0.5: both senses are equally reliable",
            "eighty": "0.8, as in the example with a spread of 1 mm for seeing",
            "heights": "It depends on the two heights: the larger height gets the larger weight, whatever the spreads",
        },
        correct="right",
        why={
            "right": "Right: equal spreads give equal reliabilities, 1 divided by 4 each, so each sense gets half of the weight. In this lesson, you follow one sense, seeing, from the eye into the brain.",
            "all": "In cue combination, the weights follow the reliabilities, not the sense. What are the reliabilities of two senses with the same spread? See [Senses, and combining them](/course/open/cog-senses?lang=en).",
            "eighty": "The 0.8 came from a spread of 1 mm for seeing against 2 mm for touch. What changes when both have a spread of 2 mm? See [Senses, and combining them](/course/open/cog-senses?lang=en).",
            "heights": "The weights come from the spreads alone: 1 divided by the square of each spread, as a share of the two. What do two equal spreads give? See [Senses, and combining them](/course/open/cog-senses?lang=en).",
        },
    )
    quick_weights
    return (quick_weights,)


@app.cell(hide_code=True)
def quick_check_map():
    quick_map = L.choice(
        "quick-map",
        question="A filter of 3 by 3 slides over an image of 6 by 6 pixels, to every place where it fits. How large is the feature map?",
        options={
            "six": "6 by 6, the same size as the image",
            "right": "4 by 4: 6 - 3 + 1 places each way",
            "three": "3 by 3, the size of the filter",
            "nine": "9 numbers, one for each weight of the filter, whatever the size of the image",
        },
        correct="right",
        why={
            "right": "Right: the filter fits at 4 places in each direction, so the feature map has 4 rows of 4 numbers. In this lesson, a filter like that is a model of a cell in the visual cortex.",
            "six": "At the edge of the image, the filter of 3 by 3 no longer fits. At how many places does it fit in a row of 6 pixels? See [Convolution: one small filter slides over the image](/course/open/cnn-convolution-idea?lang=en).",
            "three": "The feature map has one number for every place where the filter fits, not one per pixel of the filter. At how many places does it fit in each direction? See [Convolution: one small filter slides over the image](/course/open/cnn-convolution-idea?lang=en).",
            "nine": "The 9 weights are shared by every place; the feature map gets one number for each place. How many places are there? See [Convolution: one small filter slides over the image](/course/open/cnn-convolution-idea?lang=en).",
        },
    )
    quick_map
    return (quick_map,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    You open your eyes and see a cup on a table, not millions of points of light. Between the light that falls into your eye and the word "cup" lie several steps in the brain. The first steps were found by recording single cells in the visual cortex, and they are the ones that convolutional networks borrowed. In this lesson, you meet the visual cortex, simple cells and the ventral stream. With Python, you build a model of a simple cell, a small filter, and slide it over an image to see where it responds.

    **An everyday example.** Read the letter A on this page. Before you know it is an A, your brain picks up its parts: two oblique strokes and a horizontal one. Cells that each respond to an edge at one angle do that first step.
    """)
    return


@app.cell(hide_code=True)
def predict_orientation():
    guess_orientation = L.guess(
        "orientation",
        question="Hubel and Wiesel recorded single cells in the visual cortex of cats, while a slit of light shone at different angles. What did they find for a typical cell? Answer before you read on.",
        options={
            "any": "It responded the same to every angle, as long as light fell on the eye",
            "right": "It responded strongly at one angle, and much less at others",
            "color": "It responded to the color of the slit, not to its angle",
            "whole": "It responded only to whole objects that the animal knew, and never to a bare slit of light",
        },
        reveal="**At one angle.** In their paper of 1962, Hubel and Wiesel wrote about the angle a cell prefers: \"This orientation is a characteristic of each cortical cell, and may be vertical, horizontal, or oblique.\" Different cells prefer different angles, and together they cover them all.",
    )
    guess_orientation
    return (guess_orientation,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **From eye to cortex.** Light falls on the retina, at the back of the eye. From there, signals go to the thalamus, deep in the brain, and on to the primary visual cortex, V1, at the back of the head. A psychology glossary of Lancaster University describes V1 as "The part of cortex that receives direct visual input from the lateral geniculate nucleus of the thalamus", the LGN, "which in turn gets direct retinal input". The **visual cortex** is the part of the brain that works on what the eyes see, and V1 is its first area.

        **Simple cells.** In the words of the English Wikipedia, "Torsten Wiesel and David Hubel discovered these cells in the late 1950s." In a paper of 1962, they report on 303 cells of the visual cortex of cats: "The receptive fields of 233 of the 303 cortical cells in the present series were classified as 'simple'." A **simple cell** "is a cell that responds primarily to oriented edges and gratings". It looks at one small part of what the eye sees, its receptive field, and that field has "distinct excitatory and inhibitory regions": light in one region makes the cell respond, light in the other holds it back. So a simple cell responds most to an edge at one angle, at one place.

        **A cell as a filter.** In this lesson, a model cell is a filter of 3 by 3 numbers: 1 where light makes the cell respond, -1 where light holds it back, and 0 where light makes no difference. The cell's response to a patch of 3 by 3 pixels, with 1 for light and 0 for dark, is each pixel times the filter's number at the same place, added up. That is the filter of [Convolution: one small filter slides over the image](/course/open/cnn-convolution-idea?lang=en). An even patch, all light, gives 0: the 1s and the -1s cancel out. So the cell responds to an edge, not to light as such. Many cells with the same filter, each at its own place, are like one filter that slides over the whole image.

        **Two streams.** From V1, the information goes two ways. The **ventral stream**, "also known as the "what pathway"", "leads to the temporal lobe", at the side of the head; "The dorsal stream (or, "where pathway") leads to the parietal lobe", at the top, and was later called the "how" pathway, for how to act on what you see. The idea goes back to "papers by Leslie Ungerleider and Mortimer Mishkin in 1982", based on "lesion studies of monkeys"; "A decade later, David Milner and Melvyn A. Goodale in 1992, developed this further." Newer research offers "a more complex account than a simple separation of function into two-streams", so read the two streams as a rough map.

        **What convolutional networks borrowed.** The neocognitron, "proposed by Kunihiko Fukushima in 1979", "was inspired by the model proposed by Hubel & Wiesel in 1959"; it has several kinds of cells, "the most important of which are called S-cells and C-cells". According to the English Wikipedia, it "served as the inspiration for convolutional neural networks". The first layer of a convolutional network slides small filters over the image, as a sheet of simple cells would.

        The picture shows the path of what you see:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        From the eye, the signals go through the thalamus to V1, where cells respond to edges. From V1, the dorsal stream goes up to the parietal lobe, for where things are and how to act on them, and the ventral stream goes down to the temporal lobe, for what they are.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **visual cortex** | VIZH-oo-ul KOR-teks | the part of the brain at the back of the head that works on what the eyes see; its first area, the primary visual cortex or V1, gets its input from the eyes by way of the thalamus | — |
        | **simple cell** | SIM-pul SEL | a cell in the primary visual cortex that responds to an edge or bar at one orientation in one small part of what the eye sees, its receptive field | `respond(patch, kernel)` |
        | **ventral stream** | VEN-trul STREEM | the pathway in the brain from the primary visual cortex to the temporal lobe that recognizes what you see; each step responds to more complex patterns, from edges to whole objects and faces | — |
        """),
        L.watch_out("The model cell adds up nine numbers; a real cell is a living cell that sends electrical pulses. The model copies only what the cell responds to: an edge at one angle, at one place."),
        L.watch_out("Responding most to one angle does not mean responding to nothing else: in this lesson's model, the cell for a rising edge gives 3 for a rising edge and 2 for a vertical one."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find where a model cell responds in an image:

    1. Take the patch of 3 by 3 pixels whose top left corner is at row `r` and column `c`.
    2. Multiply each pixel by the filter's number at the same place.
    3. Add the 9 products up: the cell's response at that place.
    4. Do this at every place where the patch fits: the responses together form a map, large where the image has the cell's edge.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 2 and 3 for the patch `[[0, 0, 1], [0, 0, 1], [0, 0, 1]]`, with light in the right column, and the cell for a vertical edge, with -1 in its left column, 1 in its right column and 0 in between. Only the two outer columns count, so the response is the right column minus the left column. Run the cell.
    """)
    return


@app.cell
def example_columns():
    patch = [[0, 0, 1], [0, 0, 1], [0, 0, 1]]
    left = patch[0][0] + patch[1][0] + patch[2][0]
    right = patch[0][2] + patch[1][2] + patch[2][2]
    print(left)
    print(right)
    print(right - left)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The left column holds no light, `0`, and the right column holds 3 pixels of light, `3`: the response is `3`, the most this cell can give. With the light on the left instead, it would be `-3`, the edge the other way round. In Exercise 1, you complete a loop that does this for any patch and any filter; in Exercise 2, you slide the cell over a whole image.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_respond():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One cell, one patch

        `respond(patch, kernel)` gets a patch of 3 by 3 pixels and the filter of a model cell, both as lists of 3 rows of 3 numbers, and gives back the cell's response. The two loops, `for r in range(3)` and `for c in range(3)`, visit every row `r` and every column `c` of the patch, and `total` adds up what each place gives. Replace the `...` with what the pixel at row `r` and column `c` adds to the response.

        The check calls `respond(PATCH_RISING, RISING)`, which should give `3`. `PATCH_RISING` is `[[0, 0, 0], [0, 0, 1], [0, 1, 1]]`, with light at the bottom right, and `RISING` is `[[-1, -1, 0], [-1, 0, 1], [0, 1, 1]]`, the cell for an edge that rises from bottom left to top right. Then `respond(PATCH_RISING, VERTICAL)`, which should give `2`, and `respond(PATCH_PLAIN, RISING)`, all light, which should give `0`. Then other patches and cells, among them `HORIZONTAL` and `FALLING`.
        """),
        L.task("Write what one pixel adds to the response of the cell."),
    ])
    return


@app.cell(hide_code=True)
def exercise_respond():
    box_respond = L.code_box("respond", lines=7)
    box_respond
    return (box_respond,)


@app.cell(hide_code=True)
def check_respond(box_respond):
    result_respond = L.check("respond", box_respond.value)
    result_respond
    return (result_respond,)


@app.cell(hide_code=True)
def hints_respond():
    L.hints(
        "respond",
        [
            "`patch` and `kernel` are lists of 3 rows, and `patch[r]` is row `r` of the patch. At each place, row `r` and column `c`, `total` grows by the pixel times the filter's number at that same place.",
            "Check by hand with `respond(PATCH_RISING, RISING)`: light falls at row 1, column 2, and at row 2, columns 1 and 2, and the filter holds 1 at those three places. Where a pixel is 0, the product is 0, whatever the filter says. The check expects `3`.",
            "`            total = total + ___`",
        ],
        why="`patch[r][c] * kernel[r][c]` is the pixel at row `r` and column `c` times the filter's number at the same place. The two loops visit all 9 places, and `total` adds the 9 products up.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_scan():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A cell at every place

        `scan(image, kernel)` gets a square image and a filter, and gives back the map of responses: a list of rows, with the cell's response at every place where a patch of 3 by 3 fits. `size` is `len(image) - 2`, the number of places in each direction: 4 for an image of 6 by 6. The loops `for r in range(size)` and `for c in range(size)` visit every place; `row` collects the responses along one row of the map, and `rows` collects the rows. In this box, `respond` is the course's own version of your function from Exercise 1. For each place, `patch` starts empty, and `patch.append` adds 3 rows to it. Replace the `...` with row `i` of the patch: 3 pixels of the image, from row `r + i` and from column `c` on.

        The check calls `scan(SLOPE, RISING)`. `SLOPE` is an image of 6 by 6: dark at the top left, light at the bottom right, with a rising edge between them. It should give `[[0, 1, 3, 3], [1, 3, 3, 1], [3, 3, 1, 0], [3, 1, 0, 0]]`: 3 along the edge. Then `scan(SLOPE, VERTICAL)`, which should give `[[0, 1, 2, 2], [1, 2, 2, 1], [2, 2, 1, 0], [2, 1, 0, 0]]`, and `scan(PLAIN, RISING)`, an image of 4 by 4 that is all light, which should give `[[0, 0], [0, 0]]`. Then other images, among them `MOUNTAIN`.
        """),
        L.task("Write row i of the patch whose top left corner is at row r and column c."),
    ])
    return


@app.cell(hide_code=True)
def exercise_scan():
    box_scan = L.code_box("scan", lines=13)
    box_scan
    return (box_scan,)


@app.cell(hide_code=True)
def check_scan(box_scan):
    result_scan = L.check("scan", box_scan.value)
    result_scan
    return (result_scan,)


@app.cell(hide_code=True)
def hints_scan():
    L.hints(
        "scan",
        [
            "`image` is a list of rows, and `patch` should get 3 rows of 3 pixels. For row `i` of the patch, take row `r + i` of the image, and from it the pixels at columns `c`, `c + 1` and `c + 2`. A slice such as `row[2:5]` takes the items at 2, 3 and 4.",
            "Check by hand with the first place of `scan(SLOPE, RISING)`, at row 0 and column 0: the patch is the top left corner of the image, rows 0 to 2 and columns 0 to 2, all dark, so the response is 0. At row 0 and column 1, the patch holds one pixel of light, at its bottom right, and the response is 1. The check expects `[0, 1, 3, 3]` as the first row of the map.",
            "`                patch.append(___)`",
        ],
        why="`image[r + i][c:c + 3]` takes row `r + i` of the image, and from it the 3 pixels from column `c` on. With `i` from 0 to 2, `patch` gets the piece of 3 by 3 whose top left corner is at row `r` and column `c`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_streams():
    mo.md(r"""
    ### Exercise 3. Two streams

    Use what the two streams do.
    """)
    return


@app.cell(hide_code=True)
def choice_streams_cell():
    choice_streams = L.choice(
        "streams",
        question="Picture someone who, after damage to the brain, can no longer recognize objects by their shape, yet can still reach for them and pick them up. Along which stream does the damage fit best?",
        options={
            "dorsal": "The dorsal stream, since it carries where things are",
            "right": "The ventral stream, which carries what an object is",
            "v1": "V1, since that is where edges come in",
            "both": "Both streams equally, since recognizing and grabbing always fail together after damage to the brain",
        },
        correct="right",
        why={
            "right": "Right: recognizing what an object is goes along the ventral stream, and acting on it along the dorsal stream. Milner and Goodale built on patients such as D.F., who in the words of the Lancaster glossary \"suffered from visual form agnosia\"; critics note that the account leans on findings from a single case. Which stream would you expect to be damaged if grabbing went wrong while recognizing still worked?",
            "dorsal": "The dorsal stream carries where things are and how to act on them, and here, acting still works. Which stream carries what an object is?",
            "v1": "Without V1, the steps after it get no edges at all, and reaching would suffer too. Which stream, after V1, carries what an object is?",
            "both": "Here, one ability is gone and the other one works. If the two streams do different jobs, which stream fits the job that is gone?",
        },
    )
    choice_streams
    return (choice_streams,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Senses, and combining them](/course/open/cog-senses?lang=en), every sense was a noisy measurement; here, you followed one sense, seeing, from the retina to V1 and the two streams. The model cell of this lesson is the filter of [Convolution: one small filter slides over the image](/course/open/cnn-convolution-idea?lang=en), in plain Python: the same sliding, now as a model of the brain. In *Seeing the whole: Gestalt principles*, you look at the next step: how the brain groups edges and dots into shapes.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_streams, result_respond, result_scan):
    L.wrap_up(result_respond, result_scan, choice_streams)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
