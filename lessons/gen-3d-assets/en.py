# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-3d-assets. Route: course/route/lessen/generatief.yaml. Checks, the mesh, its drawing and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-3d-assets", "en")
    C = L.checks   # the mesh TripoSR made, the course's functions, the drawing and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en) and [A whole batch at once: matrix multiplication](/course/open/math-matrix-multiply?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_negative():
    quick_negative = L.choice(
        "quick-negative",
        question="You want a picture of a lighthouse without boats. Where does the word *boats* belong?",
        options={
            "right": "In the negative prompt",
            "prompt": "In the prompt, as *no boats*",
            "seed": "Nowhere: another seed takes the boats out",
            "late": "At the end of a long prompt, after token 75, where the text encoder no longer reads it",
        },
        correct="right",
        why={
            "right": "At every step the model also works out what the negative prompt would make, and steers away from it. The picture this lesson starts from had a negative prompt too, to keep a table, a floor and a shadow out.",
            "prompt": "*no boats* in the prompt adds the word *boats*. What did the picture get then? See [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en).",
            "seed": "A seed changes the random start, not what the picture is steered toward. Which part of the input steers away from what it names? See [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en).",
            "late": "Words after token 75 are lost: the model never sees them, so it cannot steer away from them either. Where does a word go that the picture should steer away from? See [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en).",
        },
    )
    quick_negative
    return (quick_negative,)


@app.cell(hide_code=True)
def quick_check_shapes():
    quick_shapes = L.choice(
        "quick-shapes",
        question="`points` is an array of shape (752, 3), and `m` one of shape (3, 3). What does `points @ m` give?",
        options={
            "right": "An array of shape (752, 3)",
            "small": "An array of shape (3, 3)",
            "big": "An array of shape (752, 752)",
            "error": "An error, because 752 and 3 are not the same number, so the shapes do not fit",
        },
        correct="right",
        why={
            "right": "(752, 3) @ (3, 3) gives (752, 3): the inner numbers are both 3, and the outer ones stay. Each row of the result is one row of `points` times `m`, so a single `@` handles all 752 rows at once. In this lesson that turns all the points of an object.",
            "small": "The result has as many rows as the first array. How many rows does `points` have? See [A whole batch at once: matrix multiplication](/course/open/math-matrix-multiply?lang=en).",
            "big": "The shape rule says (n, k) @ (k, m) gives (n, m). How many columns does `m` have? See [A whole batch at once: matrix multiplication](/course/open/math-matrix-multiply?lang=en).",
            "error": "Only the inner numbers must be equal: the 3 columns of `points` and the 3 rows of `m`. Which two numbers does the shape rule compare? See [A whole batch at once: matrix multiplication](/course/open/math-matrix-multiply?lang=en).",
        },
    )
    quick_shapes
    return (quick_shapes,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A game, a web shop that shows a chair from every side, a 3D printer that makes a toy: each needs an object you can turn around, not a flat picture. Making one by hand takes hours of work. An **image-to-3D** model makes one from a single picture in seconds, and **text-to-3D** tools make one from a prompt alone. Most of them give a mesh: points in space, and triangles between them.

    In this lesson you load a mesh that TripoSR, an open image-to-3D model, made from one picture, a picture the course generated with Stable Diffusion. You turn it with a matrix, draw it from every side, and find the part of it that the model never saw.

    **An everyday example.** Look at a mug from the front. You do not see its back, but you would be surprised if it had no back, or a second handle there. You fill in the back from all the mugs you have seen. An image-to-3D model does the same, from the 3D objects it learned from.
    """)
    return


@app.cell(hide_code=True)
def predict_share():
    guess_share = L.guess(
        "share",
        question="TripoSR made a mesh of 1,500 triangles from one picture, taken from the front. How many of those triangles, do you think, face away from the camera of that picture?",
        options={
            "right": "About half: 728",
            "none": "None: the picture shows every triangle",
            "few": "About a tenth: 150",
            "most": "Almost all: 1,400, because a camera sees little more than the outline of an object",
        },
        reveal="**About half: 728,** 48.5% of the triangles. They face away from the camera, so the picture shows none of them: the model made them up. It guessed even more than that, because some triangles that do face the camera hide behind other parts of the object. Further on, you find them yourself.",
    )
    guess_share
    return (guess_share,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## The idea

    **A mesh is points and triangles.** A **mesh** holds an object in 3D as two arrays. `points` has one row for every point: its x (to the right), its y (up) and its z (toward you, out of the screen). `faces` has one row for every triangle: the row numbers of its three corners in `points`. The mesh of this lesson has 752 points and 1,500 triangles; neighboring triangles share their corners, so there are about half as many points as triangles.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("en"))
    return


@app.cell(hide_code=True)
def text_idea_turn():
    mo.md(r"""
    **Turning is a matrix multiplication.** To turn an object about the vertical axis, every point keeps its y, and its x and z go around in a circle. For a turn by an angle with cosine c and sine s:

    - new x = c · x + s · z
    - new y = y
    - new z = c · z − s · x

    With the points as the rows of `points`, one matrix does this for all of them: `points @ matrix`. Each number of the result is the dot product of a row, one point, with a column of the matrix, so each column holds the numbers of one formula. Such a matrix is a **rotation matrix**. With a positive angle, the side that faced you moves to the right: at 90 degrees, c is 0 and s is 1, so the front point `[0, 0, 1]` lands on `[1, 0, 0]`.

    **Which triangles face you.** The **normal** of a triangle is an arrow that stands straight up from it. With corners a, b and c, the **cross product** of two sides gives it: `np.cross(b - a, c - a)`. Programs that make meshes list the corners of every triangle counterclockwise as seen from outside, so the normal points out of the object. A triangle faces you when its normal points toward you: when the z of the normal is above 0.

    **Far to near.** A drawing has no depth: what is drawn last covers what was drawn before. So you draw from far to near, as a painter paints the sky first and the tree in front of it last. The depth of a triangle is the mean z of its three corners, and `np.argsort` gives the row numbers that sort an array from low to high: the order to draw the triangles in.

    **What the model guessed.** The picture shows the object from the front, from a camera on the z-axis. A triangle that faces away from that camera cannot be in the picture: TripoSR had to guess it, from the 3D objects it learned from.

    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | **mesh** | an object in 3D as points and the triangles between them | 752 points, 1,500 triangles |
    | **rotation matrix** | a matrix that turns points; here about the vertical axis | `points @ rotation(90)` |
    | **normal** | an arrow that stands straight up from a triangle; here it points out of the object | the normal of the front of the pyramid points toward you |
    | **cross product** | of two arrows: a third arrow that stands straight up from both | `np.cross([1, 0, 0], [0, 1, 0])` gives `[0, 0, 1]` |
    | **image-to-3D** | a model that makes a 3D object from one picture | TripoSR |
    | **text-to-3D** | a model or tool that makes a 3D object from a prompt | DreamFusion |
    | `np.radians(angle)` | an angle in degrees as radians, which `np.cos` and `np.sin` need | `np.radians(180)` is π, about 3.14 |
    | `np.argsort(depth)` | the row numbers that sort `depth` from low to high | `np.argsort([5, 1, 3])` gives `[1, 2, 0]` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To turn a mesh and draw it:

    1. Make the rotation matrix: c and s of the angle in radians, with the numbers of each formula in a column.
    2. Turn: `points @` the matrix gives every point its new place.
    3. Find the triangles that face you: the z of their normal is above 0.
    4. Sort the triangles by the mean z of their corners, from far to near.
    5. Draw the triangles that face you, in that order.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe for a half turn, on a pyramid of 4 points and 4 triangles. At 180 degrees, c is −1 and s is 0, so the matrix needs no sine at all. Then the corners of every triangle, for step 4. Run the cell.
    """)
    return


@app.cell
def example_pyramid():
    import numpy as np

    pyramid = np.array([[0.0, 1.0, 0.0], [-1.0, -1.0, 1.0],
                        [1.0, -1.0, 1.0], [0.0, -1.0, -1.0]])
    pyramid_faces = np.array([[0, 1, 2], [0, 2, 3], [0, 3, 1], [1, 3, 2]])
    half_turn = np.array([[-1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, -1.0]])
    behind = pyramid @ half_turn     # all 4 points turned at once
    print(behind[1])
    corners = behind[pyramid_faces]  # for every triangle, its three corners
    print(corners.shape)
    print(corners[0])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Point 1 was at the front left, `[-1, -1, 1]`; after the half turn it is at the back right, `[1, -1, -1]`: x and z changed sign, and y stayed. Indexing `behind` with the whole array `pyramid_faces` gives an array of shape (4, 3, 3): for each of the 4 triangles its 3 corners, each with an x, a y and a z. `corners[0]` holds the corners of triangle 0, and `corners[:, :, 2]` holds the z of every corner of every triangle, an array of shape (4, 3).
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rotation():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Build the rotation matrix

        `rotation(angle)` makes the matrix that turns points by `angle` degrees about the vertical axis. `np.cos` and `np.sin` work in radians, not degrees: a full turn is 2π radians, and `np.radians` makes radians of degrees. Replace the first `...`: `a` is the angle in radians. The next line gives `c` and `s`, the cosine and the sine of `a`. Then fill in the top row and the bottom row of the matrix in `np.array`; the middle row is there already, as y never changes. Column 0 holds the numbers of the new x, c · x + s · z, and column 2 those of the new z, c · z − s · x. Row 0 holds what x is multiplied by, row 2 what z is multiplied by.

        The check calls `rotation(90)`: with it, the front point `[0, 0, 1]` should land on `[1, 0, 0]`, to the right. Then four more angles: 0, 30, −45 and 180.
        """),
        L.task("Make radians of the angle, and fill in the top and bottom rows so that each column holds one formula."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rotation():
    box_rotation = L.code_box("rotation", lines=6)
    box_rotation
    return (box_rotation,)


@app.cell(hide_code=True)
def check_rotation(box_rotation):
    result_rotation = L.check("rotation", box_rotation.value)
    result_rotation
    return (result_rotation,)


@app.cell(hide_code=True)
def hints_rotation():
    L.hints(
        "rotation",
        [
            "Step 1 of the recipe. `np.radians(180)` is π, about 3.14. Which name holds the angle in degrees?",
            "Row 0 holds what x is multiplied by in each formula: in the new x that is c, in the new y 0. What is x multiplied by in the new z? Row 2 works the same way for z.",
            "`    a = np.radians(___)`, `    return np.array([[c, 0.0, ___],` and `                     [___, 0.0, c]])`",
        ],
        why="`np.radians(angle)` makes radians of the degrees, and the rows `[c, 0.0, -s]` and `[s, 0.0, c]` put each formula in its column: at 90 degrees, the front `[0, 0, 1]` lands on `[1, 0, 0]`, to the right.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_turn():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Turn every point at once

        `turn(points, angle)` gives every point of `points` turned by `angle` degrees. Each row of `points` is one point, so a single matrix multiplication turns them all, with the matrix `rotation(angle)` on the right of `@`. Replace the `...` with that product. Here `rotation` is the course's version of your exercise 1.

        The check calls `turn(pyramid, 90)`, with the pyramid of the worked example: turned a quarter, the point at the front left, `[-1, -1, 1]`, should land at the front right, `[1, -1, 1]`. Then four more: all 752 `points` of the object by 30 degrees, the pyramid by 0 and by −90, and the object by 180.
        """),
        L.task("Turn all the points with one matrix multiplication."),
    ])
    return


@app.cell(hide_code=True)
def exercise_turn():
    box_turn = L.code_box("turn", lines=2)
    box_turn
    return (box_turn,)


@app.cell(hide_code=True)
def check_turn(box_turn):
    result_turn = L.check("turn", box_turn.value)
    result_turn
    return (result_turn,)


@app.cell(hide_code=True)
def hints_turn():
    L.hints(
        "turn",
        [
            "Step 2 of the recipe. In the worked example, `pyramid @ half_turn` turned all 4 points at once.",
            "The points are the rows, so `points` comes first: (4, 3) @ (3, 3) gives (4, 3), one turned point in every row.",
            "`    return points @ ___`",
        ],
        why="`points @ rotation(angle)` turns every row of `points` in one matrix multiplication: for the object, (752, 3) @ (3, 3) gives (752, 3).",
    )
    return


@app.cell(hide_code=True)
def text_exercise_facing():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Find the triangles that face you

        `facing(points, faces)` gives, for every triangle, `True` when it faces the camera and `False` when it faces away. The first lines pick the corners: `faces[:, 0]` holds the row number of the first corner of every triangle, so `points[faces[:, 0]]` gives those corners, one row for every triangle, in `a`; `b` and `c` hold the second and the third corners. Replace the first `...`: `normal` is `np.cross` of the sides `b - a` and `c - a`, a normal for every triangle at once. Replace the second `...` with what to give back: whether the z of each normal, the column `normal[:, 2]`, is above 0.

        The check calls `facing(pyramid, pyramid_faces)`: `[True, False, False, False]` should come back. Only the front of the pyramid faces you; two triangles face away, and the bottom you see edge-on. Then three more: the object, the pyramid turned around (`back`), and the object turned a quarter (`side`).
        """),
        L.task("Make the normal of every triangle with the cross product, and give back whether its z is above 0."),
    ])
    return


@app.cell(hide_code=True)
def exercise_facing():
    box_facing = L.code_box("facing", lines=6)
    box_facing
    return (box_facing,)


@app.cell(hide_code=True)
def check_facing(box_facing):
    result_facing = L.check("facing", box_facing.value)
    result_facing
    return (result_facing,)


@app.cell(hide_code=True)
def hints_facing():
    L.hints(
        "facing",
        [
            "Step 3 of the recipe. `np.cross` takes two arrays with a row for each triangle, and gives the cross product of each pair of rows.",
            "Both sides start at corner `a`: `b - a` and `c - a`, in that order. The z of every normal is the column `normal[:, 2]`, and `> 0` compares all of them at once.",
            "`    normal = np.cross(b - a, ___)` and `    return normal[:, ___] > 0`",
        ],
        why="`np.cross(b - a, c - a)` gives a normal for every triangle, pointing out of the object, and `normal[:, 2] > 0` is `True` where it points toward you: for 772 of the 1,500 triangles of the object.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_draw_order():
    mo.vstack([
        mo.md(r"""
        ### Exercise 4. Sort from far to near

        `draw_order(points, faces)` gives the row numbers of the triangles in the order to draw them: the far ones first. `corners = points[faces]` gives the corners of every triangle at once, as in the worked example. Replace the first `...`: `depth` is the mean z of the three corners of every triangle, so `corners[:, :, 2]` with `.mean` over its axis 1. Replace the second `...` with the order: `np.argsort` of `depth`, which goes from low to high, so from far to near.

        The check calls `draw_order(turned, pyramid_faces)`, where `turned` is the pyramid turned by 30 degrees: `[1, 2, 3, 0]` should come back, since triangle 1 is the farthest and triangle 0 the nearest. Then two more: the object as it stands, and the object turned a quarter (`side`).
        """),
        L.task("Take the mean z of the corners of every triangle, and give back the row numbers from far to near."),
    ])
    return


@app.cell(hide_code=True)
def exercise_draw_order():
    box_draw_order = L.code_box("draw_order", lines=4)
    box_draw_order
    return (box_draw_order,)


@app.cell(hide_code=True)
def check_draw_order(box_draw_order):
    result_draw_order = L.check("draw_order", box_draw_order.value)
    result_draw_order
    return (result_draw_order,)


@app.cell(hide_code=True)
def hints_draw_order():
    L.hints(
        "draw_order",
        [
            "Step 4 of the recipe. In the worked example, `corners[0]` held the three corners of triangle 0, and `corners[:, :, 2]` the z of every corner, one row for every triangle.",
            "`.mean(axis=1)` takes the mean of each row: one depth for every triangle. `np.argsort` then gives the row numbers from the lowest depth, the farthest, to the highest.",
            "`    depth = corners[:, :, 2].mean(axis=___)` and `    return np.argsort(___)`",
        ],
        why="`corners[:, :, 2].mean(axis=1)` gives the depth of every triangle, and `np.argsort(depth)` the order from far to near: `[1, 2, 3, 0]` for the turned pyramid.",
    )
    return


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Turn the object yourself

    The slider turns the object around. Gray triangles were in the picture; blue ones faced away from its camera, so TripoSR made them up. Turn it to 180 degrees and you see a back that nobody drew or photographed. Once your `turn`, `facing` and `draw_order` pass their checks, the drawing uses them.
    """)
    return


@app.cell(hide_code=True)
def explore_angle():
    explore_turn = mo.ui.slider(C.RANGE[0], C.RANGE[1], step=C.RANGE[2], value=45, show_value=True, label="Turn by (degrees)")
    explore_turn
    return (explore_turn,)


@app.cell(hide_code=True)
def explore_picture(box_draw_order, box_facing, box_turn, explore_turn):
    mo.Html(C.explore_html(explore_turn.value, L.lang, C.learner_fn("turn", box_turn.value),
                           C.learner_fn("facing", box_facing.value), C.learner_fn("draw_order", box_draw_order.value)))
    return


@app.cell(hide_code=True)
def text_back():
    mo.md(r"""
    ### Exercise 5. Where the back came from
    """)
    return


@app.cell(hide_code=True)
def choice_back_cell():
    choice_back = L.choice(
        "back",
        question="Turned around, the lighthouse has a back, in blue, that the picture never showed. Where did TripoSR get it from?",
        options={
            "right": "From what it learned of many 3D objects",
            "mirror": "It mirrored the front onto the back",
            "web": "It looked up photos of the back on the web",
            "pixels": "From the picture itself: Stable Diffusion hid the back in pixels too faint to see",
        },
        correct="right",
        why={
            "right": "TripoSR learned from many 3D objects what the back of an object usually looks like, given its front. Its guess is a likely back, not the true one: this toy lighthouse never existed, so it has no true back at all.",
            "mirror": "A mirror would copy the stripes and the lantern of the front onto the back, for every object. Where else could a model get a back from, after it has seen thousands of objects from every side?",
            "web": "TripoSR runs on a computer with nothing but the picture and its weights, without a connection. What is in those weights?",
            "pixels": "A picture holds only what its camera sees: every pixel is a color on the front. What does TripoSR bring along besides the picture?",
        },
    )
    choice_back
    return (choice_back,)


@app.cell(hide_code=True)
def text_big_models():
    mo.md(r"""
    ### What the large 3D models do

    TripoSR, by Stability AI and Tripo AI, was published in 2024 by Tochilkin and others. It is a transformer of about 420 million parameters that makes a 3D object from one picture in a single pass: no steps of denoising, and no optimizing for each object. On a strong data-center GPU, an A100, it takes less than half a second; on the processor of the computer that made this lesson's mesh, it took 10 seconds. It learned from 3D objects of Objaverse, a large collection of 3D models from the web, and that is where its guess of the back comes from. Its code and weights are open, under the MIT license.

    Text-to-3D can even do without 3D training data. DreamFusion, by Poole and others in 2022, starts from a random 3D object, held in a small neural network, and improves it by gradient descent. Again and again it draws the object from a random side, and a 2D text-to-image diffusion model says how that picture should change to fit the prompt better. In the authors' words: "Our approach requires no 3D training data and no modifications to the image diffusion model." It takes many steps for every object, far more than the single pass of TripoSR.

    ### Exercise 6. Text-to-3D without 3D data
    """)
    return


@app.cell(hide_code=True)
def choice_tools_cell():
    choice_tools = L.choice(
        "tools",
        question="DreamFusion makes a 3D object from a prompt, without any 3D training data. What tells it how the object should look?",
        options={
            "right": "A 2D text-to-image diffusion model",
            "library": "A library of 3D objects that it copies from",
            "picture": "One picture made from the prompt, turned into a mesh as TripoSR does",
            "words": "The words of the prompt, each looked up in a list of shapes that DreamFusion keeps for every word",
        },
        correct="right",
        why={
            "right": "DreamFusion draws its object from a random side, the diffusion model says how that picture should change to fit the prompt, and gradient descent moves the object that way, step by step. The diffusion model only ever saw flat pictures, yet its judgments from every side add up to a 3D object.",
            "library": "DreamFusion needs no 3D training data at all. Which model did it use that had learned from flat pictures?",
            "picture": "That is image-to-3D, from a single side. What judges the object of DreamFusion from many sides?",
            "words": "A prompt holds no shapes, and DreamFusion keeps no list of them. Which model in the text knows what a prompt should look like?",
        },
    )
    choice_tools
    return (choice_tools,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The picture this lesson starts from came from a prompt and a negative prompt, as in [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en). Turning the object is one matrix multiplication for all its points, with the shape rule of [A whole batch at once: matrix multiplication](/course/open/math-matrix-multiply?lang=en): (752, 3) @ (3, 3) gives (752, 3). The normal of a triangle comes from a cross product, and its depth is a mean, sorted with `np.argsort`. About half of the object faced away from the camera, so an image-to-3D model guesses at least half of what it makes.

    This is the last lesson of the basis of Generative AI. You made pictures with a prompt and steered them with a negative prompt and a sketch, trained a GAN and a small diffusion model, let CLIP judge pictures, played inside a world model, and turned an object that a model half guessed. Beyond the basis, this domain builds an autoencoder, a VAE, a GAN and a diffusion model on Fashion-MNIST, and then a diffusion model that follows a class with classifier-free guidance, and flow matching.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_back, choice_tools, result_draw_order, result_facing, result_rotation, result_turn):
    L.wrap_up(result_rotation, result_turn, result_facing, result_draw_order, choice_back, choice_tools)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
