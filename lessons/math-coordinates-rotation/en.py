# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson math-coordinates-rotation. Route: course/route/lessen/robotica.yaml. Checks, figures and the slider: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("math-coordinates-rotation", "en")
    C = L.checks   # the house, the robot vacuum, the course's rotation, its figures and the slider over the angle


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Three short questions about [Flipping a matrix: the transpose](/course/open/math-transpose?lang=en), [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en) and [Broadcasting](/course/open/np-broadcasting?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_transpose():
    quick_transpose = L.choice(
        "quick-transpose",
        question="`points` has shape `(5, 2)` and `M` has shape `(2, 2)`. What is the shape of `points @ M.T`?",
        options={
            "right": "`(5, 2)`",
            "swapped": "`(2, 5)`",
            "error": "None: the shapes do not fit, so Python stops with an error",
        },
        correct="right",
        why={
            "right": "`M.T` is again 2 by 2, and the inner sizes of `(5, 2)` and `(2, 2)` agree: the product has the 5 rows of `points` and the 2 columns of `M.T`.",
            "swapped": "The product keeps the rows of the matrix on the left, the 5 rows of `points`, and takes the columns of `M.T`: how many rows and columns is that? See [Flipping a matrix: the transpose](/course/open/math-transpose?lang=en).",
            "error": "The transpose of a 2 by 2 matrix is 2 by 2 again, and `(5, 2)` times `(2, 2)` fits: do the inner sizes agree? See [Flipping a matrix: the transpose](/course/open/math-transpose?lang=en).",
        },
    )
    quick_transpose
    return (quick_transpose,)


@app.cell(hide_code=True)
def quick_check_cosine():
    quick_cosine = L.choice(
        "quick-cosine",
        question="What is the cosine similarity of the vectors (1, 0) and (0, 2), which stand at right angles?",
        options={
            "right": "0",
            "one": "1, since neither has a negative number",
            "half": "0.5, halfway between the same direction and the opposite one",
        },
        correct="right",
        why={
            "right": "Their dot product is 1 · 0 + 0 · 2 = 0, so the cosine similarity is 0: vectors at right angles point in unrelated directions.",
            "one": "A cosine similarity of 1 means the same direction, and (1, 0) and (0, 2) point at right angles: what is their dot product? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
            "half": "Cosine similarity is the dot product divided by the two lengths, and the dot product of (1, 0) and (0, 2) is 1 · 0 + 0 · 2: what does that make it? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
        },
    )
    quick_cosine
    return (quick_cosine,)


@app.cell(hide_code=True)
def quick_check_broadcast():
    quick_broadcast = L.choice(
        "quick-broadcast",
        question="`points` has shape `(5, 2)`, and `t = np.array([3.0, 1.0])`. What does `points + t` do?",
        options={
            "right": "It adds `t` to every row",
            "first": "It adds `t` to the first row only",
            "error": "It stops with an error, because the shapes `(5, 2)` and `(2,)` differ",
        },
        correct="right",
        why={
            "right": "Broadcasting stretches `t`, of shape `(2,)`, over the 5 rows: every row gets 3 added to its first number and 1 to its second.",
            "first": "Broadcasting does not pick one row: the smaller array is stretched to match the larger one. Over how many rows does `t` get stretched? See [Broadcasting](/course/open/np-broadcasting?lang=en).",
            "error": "The shapes are compared from the right: 2 and 2 agree, and `t` has no first axis, so it is stretched over all 5 rows. Do the last sizes agree? See [Broadcasting](/course/open/np-broadcasting?lang=en).",
        },
    )
    quick_broadcast
    return (quick_broadcast,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A robot vacuum sees a chair leg 40 cm in front of itself. Where is that chair leg on its map of the room? That depends on where the vacuum stands and which way it faces. Every machine that moves and looks around does this sum many times a second: a drone, a self-driving car, a camera on a moving arm. So does every computer game that draws its world from where you stand. Behind it are three things you can do to the points of a shape in a plane: move them, scale them and turn them. With one trick, an extra coordinate, all three become a matrix, and moves one after the other become a matrix product, which you already know how to compute.

    **An everyday example.** "The bakery is 100 m ahead, on your left" only helps if you know where you stand and which way you face. On a map, the same bakery has one spot, the same for everyone.
    """)
    return


@app.cell(hide_code=True)
def predict_order():
    guess_order = L.guess(
        "order",
        question="Take the point (1, 0). Turn it a quarter turn counterclockwise around the origin, then move it 2 to the right. Or first move it 2 to the right, then turn it. Do both orders end at the same point?",
        options={
            "same": "Yes: the same turn and the same move, so the same point",
            "right": "No",
            "small": "Only for turns smaller than a quarter turn",
        },
        reveal="**No.** Turning first gives (0, 1), and the move then gives (2, 1). Moving first gives (3, 0), and turning that around the origin gives (0, 3). A turn always goes around the origin, so a point far from it travels further. With moves, scales and turns, the order matters.",
    )
    guess_order
    return (guess_order,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## The idea

    A **coordinate frame** is a starting point, the origin, with two axes at right angles, x to the right and y up, and a unit, such as meters. Every point is a pair of numbers, its coordinates: how far along x and how far along y. In NumPy, a shape is an array with one point per row. The house below has five corners, so it has shape `(5, 2)`, with one corner at the origin.

    To move a shape, you add the same **translation vector** `t` to every point: (x, y) becomes (x + tx, y + ty). With the points as rows, `points + t` does that at once: broadcasting adds `t`, of shape `(2,)`, to every row. To scale a shape, you multiply every x by one number and every y by another. That is a matrix with those two numbers on its diagonal and 0 elsewhere, such as `S = [[1.5, 0], [0, 0.5]]`: `points @ S` makes the house 1.5 times as wide and half as high.
    """)
    return


@app.cell(hide_code=True)
def figure_moves():
    mo.Html(C.moves_html(L.lang))
    return


@app.cell(hide_code=True)
def text_turn():
    mo.vstack([
        mo.md(r"""
        **Turning** needs an angle. NumPy measures angles in radians: a full turn is 2π radians, about 6.28, so 360 degrees is 2π radians, 180 degrees is π and 90 degrees is π / 2. From degrees to radians is times π, divided by 180. One **radian** is the angle at which the arc of a circle is as long as its radius, a little over 57 degrees.

        Walk counterclockwise from the point (1, 0) along the circle of radius 1, over an angle θ (theta). Where you end up is the point (cos θ, sin θ): the **cosine** of θ is how far along x, the **sine** of θ how far along y. Together, **sine and cosine** give every point of the circle. At 0, the point is (1, 0); at π / 2, it is (0, 1); at π, (−1, 0). `np.cos` and `np.sin` compute them, for one number or for every entry of an array, with the angle in radians.

        A **rotation** turns every point around the origin by the same angle θ, counterclockwise, and keeps its distance to the origin. It is a matrix, the **rotation matrix**:

        ```
        R = [[cos θ, -sin θ],
             [sin θ,  cos θ]]
        ```

        Its columns say why. The first column, (cos θ, sin θ), is where the point (1, 0) goes: the point at angle θ on the circle. The point (0, 1) starts a quarter turn further on, and goes to (−sin θ, cos θ), the second column. Every point (x, y) is x times (1, 0) plus y times (0, 1), so it goes to x times the first column plus y times the second: `R @ p` turns one point `p`. With the points as rows, `points @ R.T` turns them all at once, with the transpose of [Flipping a matrix: the transpose](/course/open/math-transpose?lang=en); for the scale matrix `S` this did not matter, since a diagonal matrix is its own transpose. A rotation keeps every length, and the cosine similarity of [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en) gets a picture: between a vector and the same vector turned by θ, it is cos θ.
        """),
        L.watch_out("`np.cos(90)` is the cosine of 90 radians, about −0.45, and not of 90 degrees. Write `np.cos(90 * np.pi / 180)`, or work in radians from the start, as NumPy does."),
    ])
    return


@app.cell(hide_code=True)
def text_play():
    mo.md(r"""
    Slide to choose the angle θ, in degrees. On the left: the point at that angle on the circle of radius 1, with the cosine along x and the sine along y. On the right: the house turned by θ around the origin, with the corner (2, 0) in a ring. Under the pictures: the angle in radians, and the rotation matrix.
    """)
    return


@app.cell(hide_code=True)
def explore_angle_cell():
    explore_angle = L.explore("angle", "θ in degrees", lambda d: C.turn_frame(d, L.lang), start=30, low=0, high=360, step=15,
                              role="", task="Slide to 90, 180 and 270 degrees. What are cos θ and sin θ there, and where does the corner (2, 0) go?")
    explore_angle
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At 90 degrees, the matrix is [[0, −1], [1, 0]]: a quarter turn. At 180 degrees, every point goes to minus itself; at 360 degrees, 2π radians, everything is back where it started. All the way round, every corner stays as far from the origin as it was: the corner (2, 0) stays on a circle of radius 2.
    """)
    return


@app.cell(hide_code=True)
def text_homogeneous():
    mo.md(r"""
    **Turn and move in one matrix.** A turn is a matrix product, but a move is an addition: `points @ R.T + t`. The trick of **homogeneous coordinates** is one extra coordinate that is always 1: the point (x, y) becomes (x, y, 1). Then a single 3 by 3 matrix turns and moves at once:

    ```
    T = [[cos θ, -sin θ, tx],
         [sin θ,  cos θ, ty],
         [0,      0,     1 ]]
    ```

    The top left 2 by 2 part turns. The last column meets the 1 of the point, so it adds tx and ty after the turn. The bottom row gives back the 1, so the result can be turned and moved again. Two of these one after the other are one product: first `B`, then `A`, is `A @ B`, read from right to left.

    **Frames that move.** A robot vacuum has a coordinate frame of its own, with the origin at its middle, x straight ahead and y to its left. What it sees, it sees in its own frame. Say the vacuum stands at (2, 1) in the room and faces 30 degrees counterclockwise from the x-axis of the room. Then `T` with θ = 30 degrees and t = (2, 1) takes every point from the frame of the vacuum to the room: turn by the angle it faces, then move to where it stands.
    """)
    return


@app.cell(hide_code=True)
def figure_robot():
    mo.Html(C.robot_html(L.lang))
    return


@app.cell(hide_code=True)
def text_after_robot():
    mo.md(r"""
    Point a is 2 m straight ahead of the vacuum: (2, 0) in its own frame. `T @ (2, 0, 1)` gives (3.73, 2.00, 1), so a is at (3.73, 2.00) in the room. Point b is 1 m ahead and 1 m to the left, (1, 1), and lands at (2.37, 2.37). In both frames, a is 2 m from the vacuum and b 1.41 m: moving and turning change the coordinates, not the distances.
    """)
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | In code |
    |---|---|---|
    | **coordinate frame** | an origin with two axes at right angles and a unit, which give every point its coordinates | `np.array([2.0, 1.0])` |
    | **translation vector** | the vector you add to every point to move a shape | `points + t` |
    | **radian** | the unit of angle NumPy uses: a full turn is 2π radians, 360 degrees | `90 * np.pi / 180` |
    | **sine and cosine** | the point at angle θ on the circle of radius 1 is (cos θ, sin θ) | `np.cos(theta)`, `np.sin(theta)` |
    | **rotation** | turning every point around the origin by the same angle, counterclockwise, without changing its distance to the origin | |
    | **rotation matrix** | the 2 by 2 matrix [[cos θ, −sin θ], [sin θ, cos θ]], which turns a point by θ | `points @ R.T` |
    | **homogeneous coordinates** | a point with an extra coordinate 1, (x, y, 1), so that one 3 by 3 matrix turns and moves it | `T @ np.array([x, y, 1.0])` |
    | θ (theta) | the usual name of an angle | `theta` |
    | `np.cos`, `np.sin` | the cosine and the sine of an angle in radians, of one number or of every entry of an array | `np.cos(np.pi)` gives `-1.0` |
    | `np.pi` | the number π, 3.14159... | `2 * np.pi` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    From one frame to another, with the points as rows:

    1. Write the points as an array with one point per row: shape `(n, 2)`.
    2. Put the angle in radians: an angle in degrees times `np.pi / 180`.
    3. Build the rotation matrix `R` from `np.cos` and `np.sin` of the angle, and turn every row: `points @ R.T`.
    4. Move after turning: add the translation vector, `+ t`.
    5. For one matrix that does both, use homogeneous coordinates: the turn in the top left, `t` in the last column, (0, 0, 1) as the bottom row, and multiply by (x, y, 1). A chain of frames is a product of matrices, read from right to left.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The house of the figure: the cell moves it, scales it, gives it a quarter turn whose matrix you can work out from its columns, and checks that the turn keeps every length. `np.linalg.norm(..., axis=1)` gives the norm of every row. Then it turns the quarter turn and a move by (3, 1) into one matrix in homogeneous coordinates. Run the cell.
    """)
    return


@app.cell
def example_moves():
    import numpy as np

    # 1. the house: one corner per row, x then y
    _house = np.array([[0.0, 0.0], [2.0, 0.0], [2.0, 1.5], [1.0, 2.5], [0.0, 1.5]])

    # 2. move it: broadcasting adds the translation vector to every row
    _t = np.array([3.0, 1.0])
    print(_house + _t)

    # 3. scale it: x times 1.5 and y times 0.5, on the diagonal
    _scale = np.array([[1.5, 0.0], [0.0, 0.5]])
    print(_house @ _scale)

    # 4. a quarter turn: (1, 0) goes to (0, 1), and (0, 1) to (-1, 0)
    _quarter = np.array([[0.0, -1.0], [1.0, 0.0]])   # those two are its columns
    _turned = _house @ _quarter.T
    print(_turned)

    # 5. 30 degrees in radians, and the point at that angle on the circle
    _theta = 30 * np.pi / 180
    print(np.round([_theta, np.cos(_theta), np.sin(_theta)], 3))

    # 6. a turn keeps every length: the norm of each row, before and after
    print(np.linalg.norm(_house, axis=1))
    print(np.linalg.norm(_turned, axis=1))

    # 7. the quarter turn and the move by (3, 1) in one 3 by 3 matrix
    _T = np.array([[0.0, -1.0, 3.0], [1.0, 0.0, 1.0], [0.0, 0.0, 1.0]])
    print(_T @ np.array([2.0, 0.0, 1.0]))   # the corner (2, 0), with a 1 added
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Moved, the corner (0, 0) is at (3, 1) and the top of the roof at (4, 3.5). Scaled, the house is 3 wide and 1.25 high. Turned, the corner (2, 0) is at (0, 2) and the house stands to the left of the y-axis, as in the figure. 30 degrees is 0.524 radians, and the point at that angle on the circle is (0.866, 0.5). The norms before and after the turn are the same: 0, 2, 2.5, 2.69 and 1.5. The last line turns the corner (2, 0) to (0, 2) and moves it to (3, 3), and the 1 at the end is still there.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rotation():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Your own rotation matrix

        `rotation(theta)` should give the rotation matrix of an angle `theta` in radians. Replace the four `...`: `c` and `s` with the cosine and the sine of `theta`, from `np.cos` and `np.sin`, and the two places in `np.array` where a sine goes. The first column is where (1, 0) goes, the second where (0, 1) goes. The check calls `rotation(np.pi / 2)`, a quarter turn, and tries six other angles, among them 0 and more than a full turn.
        """),
        L.task("Make `rotation` give [[cos θ, −sin θ], [sin θ, cos θ]] for every `theta`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rotation():
    box_rotation = L.code_box("rotation", lines=9)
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
            "*The idea* gives the matrix. Which entry has the minus sign: the one at the top right, or the one at the bottom left?",
            "After a quarter turn, (1, 0) is at (0, 1) and (0, 1) is at (−1, 0): those are the two columns of `rotation(np.pi / 2)`.",
            "`c = np.cos(theta)`, `s = np.sin(theta)` and `np.array([[c, ___], [s, c]])`",
        ],
        why="`np.array([[c, -s], [s, c]])` has (cos θ, sin θ) as its first column, where (1, 0) goes, and (−sin θ, cos θ) as its second, where (0, 1) goes.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_turn():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Turn, then move

        `turn_and_move(points, theta, t)` turns every row of `points` by `theta` around the origin, then moves it by the translation vector `t`. The course's `rotation` is there for you to use; it gives the same as yours. Replace the two `...`: `turned` holds the turned points, and the function gives back `turned` moved by `t`. The check calls `turn_and_move(HOUSE, np.pi / 2, np.array([3.0, 1.0]))`, with the house of the worked example as `HOUSE`, and tries five other cases, among them a single point and three points.
        """),
        L.task("Turn all rows at once with one matrix product, then add `t`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_turn():
    box_turn = L.code_box("turn-and-move", lines=5)
    box_turn
    return (box_turn,)


@app.cell(hide_code=True)
def check_turn(box_turn):
    result_turn = L.check("turn-and-move", box_turn.value)
    result_turn
    return (result_turn,)


@app.cell(hide_code=True)
def hints_turn():
    L.hints(
        "turn-and-move",
        [
            "Steps 3 and 4 of the recipe: first turn, then move. For one point `p`, a turn is `rotation(theta) @ p`; what is it for points as rows?",
            "`points @ M.T` does `M @ p` for every row `p`, and broadcasting adds `t` to every row.",
            "`turned = points @ rotation(theta).___` and `return turned + ___`",
        ],
        why="`points @ rotation(theta).T` turns every row, as `rotation(theta) @ p` turns one point, and `turned + t` then moves every row by `t`: first the turn, then the move.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_frame():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. One matrix for the robot vacuum

        `frame_matrix(x, y, theta)` should give the 3 by 3 matrix, in homogeneous coordinates, of a frame at (`x`, `y`) turned by `theta`: turn first, then move. The turn is already in place, with `c` and `s` from `np.cos` and `np.sin`. Replace the five `...` of the last column and the bottom row. The check calls `frame_matrix(2.0, 1.0, np.pi / 6)`, the robot vacuum of this lesson, and tries five other places and angles.
        """),
        L.task("Fill in the last column and the bottom row, so that the matrix times (px, py, 1) turns the point and then adds `x` and `y`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_frame():
    box_frame = L.code_box("frame-matrix", lines=10)
    box_frame
    return (box_frame,)


@app.cell(hide_code=True)
def check_frame(box_frame):
    result_frame = L.check("frame-matrix", box_frame.value)
    result_frame
    return (result_frame,)


@app.cell(hide_code=True)
def hints_frame():
    L.hints(
        "frame-matrix",
        [
            "In the worked example, `[[0.0, -1.0, 3.0], [1.0, 0.0, 1.0], [0.0, 0.0, 1.0]]` gave a quarter turn and then a move by (3, 1). Where did the 3 and the 1 stand?",
            "The last column meets the 1 of the point, so what stands there is added after the turn; the bottom row should give back that 1.",
            "`[[c, -s, x], [s, c, ___], [0, 0, ___]]`",
        ],
        why="The last column (`x`, `y`, 1) adds `x` and `y` after the turn, and the bottom row (0, 0, 1) keeps the extra coordinate at 1, so the point can be turned and moved again.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chain():
    mo.md(r"""
    ### Exercise 4. A frame on a frame
    """)
    return


@app.cell(hide_code=True)
def choice_chain_cell():
    choice_chain = L.choice(
        "chain",
        question="The frame of the robot vacuum in the room is the matrix `A`. A camera sits on the vacuum, and the frame of the camera in the frame of the vacuum is `B`. The camera sees a point `p`, in homogeneous coordinates of its own frame. Which product gives that point in the room?",
        options={
            "right": "`A @ B @ p`",
            "swapped": "`B @ A @ p`",
            "sum": "`(A + B) @ p`",
        },
        correct="right",
        why={
            "right": "`B @ p` takes the point from the frame of the camera to the frame of the vacuum, and `A` takes it from there to the room. Read from right to left: first the camera, then the vacuum.",
            "swapped": "`A @ p` treats the point as if the vacuum saw it in its own frame, and `B` then turns and moves it once more, from the wrong frame. Which matrix must act on `p` first?",
            "sum": "Adding two matrices does not do one move after the other: the bottom row becomes (0, 0, 2), and the turns add up wrong. How do you do one move after another?",
        },
    )
    choice_chain
    return (choice_chain,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In *La Géométrie* (1637), René Descartes described curves with equations in two numbers, so that a question about a shape became a question about numbers; a frame of axes at right angles still carries the name of Descartes: Cartesian coordinates. In *Der barycentrische Calcul* (1827), August Ferdinand Möbius described points with coordinates that count only up to a common factor, the idea behind homogeneous coordinates. In 1955, Jacques Denavit and Richard Hartenberg described every joint of a mechanism with a 4 by 4 matrix of this kind, in the *Journal of Applied Mechanics*: the product of the matrices of all joints says where the end of the chain is. Robot software still uses their notation, with one matrix per joint.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** A scale and a turn are matrices, so they work with the matrix product and the transpose of [Flipping a matrix: the transpose](/course/open/math-transpose?lang=en): with the points as rows, `points @ R.T`. A move is broadcasting, as in [Broadcasting](/course/open/np-broadcasting?lang=en): the same vector added to every row. A turn keeps every norm of [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en), and the cosine similarity of a vector and the same vector turned by θ is cos θ. In the domain *Robotics and embodied AI*, frames come back again and again: a robot turns what it sees into coordinates of the room and keeps track of where it stands. In the next lesson, *A language model predicts the next token*, a model learns from text alone which token comes next.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_chain, result_frame, result_rotation, result_turn):
    L.wrap_up(result_rotation, result_turn, result_frame, choice_chain)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
