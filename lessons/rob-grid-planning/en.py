# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-grid-planning. Route: course/route/lessen/robotica.yaml. Checks, the room, its lidar points, the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-grid-planning", "en")
    C = L.checks   # the room, its lidar points, the course's occupancy, inflate and astar


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [A*: search with a sense of direction](/course/open/search-astar?lang=en) and [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_f():
    quick_f = L.choice(
        "quick-f",
        question="A\\* takes the path with the smallest f = g + h out of the frontier. A path took 6 steps so far, and h estimates 4 more to the goal. What is its f?",
        options={
            "right": "10",
            "g": "6, the steps the path took so far",
            "h": "4, the steps still to go",
        },
        correct="right",
        why={
            "right": "f = g + h = 6 + 4 = 10: the steps so far plus the estimate of the steps still to go.",
            "g": "That is g alone, the steps so far: what does A\\* add to them? See [A*: search with a sense of direction](/course/open/search-astar?lang=en).",
            "h": "That is h alone, the estimate of the steps still to go: what does A\\* add to it? See [A*: search with a sense of direction](/course/open/search-astar?lang=en).",
        },
    )
    quick_f
    return (quick_f,)


@app.cell(hide_code=True)
def quick_check_ray():
    quick_ray = L.choice(
        "quick-ray",
        question="A lidar ray at 90°, straight to the robot's left, measures 2 m. Where is that point in the robot's own frame, with x straight ahead and y to the left?",
        options={
            "right": "(0, 2)",
            "x": "(2, 0), since x is the distance the ray measures",
            "angle": "(2, 90)",
        },
        correct="right",
        why={
            "right": "x = 2 · cos 90° = 0 and y = 2 · sin 90° = 2: the point lies 2 m to the left of the robot.",
            "x": "x points straight ahead, and this ray goes to the left: what are 2 · cos 90° and 2 · sin 90°? See [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).",
            "angle": "A point in the robot's frame is an x and a y in meters, not a distance and an angle: what are 2 · cos 90° and 2 · sin 90°? See [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).",
        },
    )
    quick_ray
    return (quick_ray,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A robot in a house or a warehouse that has to get somewhere cannot simply drive straight at its goal: walls, doors and furniture stand in the way. It needs a map, and a way to search that map for a route. In [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en), a lidar turned its distances into points; in [A*: search with a sense of direction](/course/open/search-astar?lang=en), A\* found the shortest way through a maze. This lesson puts the two together: the points become a map of cells, and A\* searches that map. One thing comes on top: a robot has a width, and a path that brushes past a door post does not work for a robot 60 cm across. Robot vacuums, warehouse robots and delivery robots plan on maps like these.

    **An everyday example.** To get a sofa into a room, you look at the floor plan: where the walls and the cupboards are, and which doors the sofa fits through. A door of 70 cm is wide enough for you, and too narrow for a sofa of 90 cm: the route that works for you does not work for the sofa.
    """)
    return


@app.cell(hide_code=True)
def predict_corner():
    guess_corner = L.guess(
        "corner",
        question="A\\* searches a map of the room for the shortest path from the start to the goal, and treats the robot as a point. How far does that path stay from the post of the narrow door?",
        options={
            "right": "It brushes past: through the cell right next to the post",
            "radius": "About 30 cm, the robot's radius, since A\\* knows how wide the robot is",
            "half": "About half a meter, since A\\* keeps clear of walls",
        },
        reveal="**It brushes past: through the cell right next to the post.** A\\* only knows free and occupied cells, and the shortest path runs as close to every corner as the cells allow: through the narrow door, it passes the post one cell away, 10 cm. A round robot of 0.3 m radius would overlap the post by 20 cm.",
    )
    guess_corner
    return (guess_corner,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        The room of this lesson is 6 m wide and 4 m deep. A wall runs across it at x = 3.05 m, with a narrow door of 70 cm and a wide door of 1.1 m, and in the right half stands a cabinet. The robot drove through the room once and turned each lidar scan into points in the room's frame, with x along the width and y along the depth: 809 points in `POINTS`, on every wall and on the cabinet.

        An **occupancy grid** cuts the floor into square cells, here of 10 by 10 cm: 40 rows and 60 columns. A cell that holds a lidar point is occupied, 1; every other cell is free, 0. A point (x, y) lies in row `int(y / 0.1)` and column `int(x / 0.1)`: the point (3.05, 0.75), at the end of the lower post of the narrow door, lands in row 7, column 30. Real occupancy grids hold the probability that a cell is occupied, built up from many scans; here, a cell is simply occupied or free.

        Then A\*, as in [A*: search with a sense of direction](/course/open/search-astar?lang=en): the cells are the states, and the robot moves from a cell to one of its eight neighbors. A straight move costs 1 cell, 10 cm; a diagonal move costs √2 ≈ 1.41 cells, by Pythagoras: 1² + 1² = 2. The estimate h is the straight-line distance to the goal, which is never more than the real way.

        A\* treats the robot as a point, and the shortest path brushes past every corner. A real robot has a radius, here 0.3 m: a round robot 60 cm across. **Obstacle inflation** grows every occupied cell by the robot's radius: every cell within 3 cells of an occupied cell closes too. Wherever the robot's center can go on the grown grid, its whole body stays clear of the walls, so A\* may treat the robot as a point there.

        Below: the narrow door up close, A\* for a point, and A\* on the grid grown by 0.3 m.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        For a point, A\* finds 4.32 m through the narrow door, and passes the post in the next cell: the robot drawn there in purple overlaps the post. Grown by 3 cells, 1040 of the 2400 cells are closed to the robot's center, and one row stays free in the narrow door. The path is 4.66 m instead of 4.32 m, and keeps the robot's body clear of every wall.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **occupancy grid** | a map of the floor in square cells, each occupied (1) or free (0); real ones hold the probability that a cell is occupied | `grid[row, col]` |
        | cell | a square of the floor, here 10 by 10 cm; its row comes from y, its column from x | `int(y / CELL)`, `int(x / CELL)` |
        | **obstacle inflation** | growing every occupied cell by the robot's radius, so the robot can be treated as a point | `inflate(grid, radius)` |
        | diagonal move | one row and one column at once; it costs √2 ≈ 1.41 cells | `np.linalg.norm([1, 1])` |
        | a copy of a grid | a new grid with the same values, which you can change without changing the old one | `grid.copy()` |
        """),
        L.watch_out("The radius goes in whole cells, rounded up, never down: a robot of 0.25 m needs 3 cells of 10 cm, and with 2 it would scrape along the walls. A coarse grid also makes the walls thicker than they are: a cell counts as occupied even when a point lies at its very edge."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To plan a path for a round robot from the points of its lidar:

    1. Make a grid of zeros, one cell for every 10 by 10 cm of floor.
    2. For every lidar point, set its cell to 1: the row from y, the column from x.
    3. Grow every occupied cell by the robot's radius, in whole cells, rounded up: close every cell within that distance.
    4. Let A\* search the free cells from the start to the goal, with eight moves: a straight move costs 1, a diagonal move √2.
    5. When A\* finds no path, no way exists for a robot this wide: try another goal, or a smaller robot.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell does three small parts of the recipe: the cell of the point (3.05, 0.75) for step 2, the cost of a diagonal move for step 4, and for step 3, whether two cells lie within a radius of 3 cells. Run the cell.
    """)
    return


@app.cell
def example_cells():
    import numpy as np

    _x, _y = 3.05, 0.75
    print(int(_y / 0.1), int(_x / 0.1))

    print(round(np.linalg.norm([1, 1]), 4))

    print(2 * 2 + 2 * 2 <= 3 * 3, 3 * 3 + 1 * 1 <= 3 * 3)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The point (3.05, 0.75) lands in row 7, column 30: 0.75 / 0.1 = 7.5 and 3.05 / 0.1 = 30.5, and `int` cuts off the decimals. A diagonal move costs 1.4142 cells, 14 cm. With a radius of 3 cells, the cell 2 rows and 2 columns away lies within reach, as 2 · 2 + 2 · 2 = 8 is at most 9, and the cell 3 rows and 1 column away does not, as 10 is more than 9: the robot is round, and the corners of the square around it stay free.

    Below, the room with every obstacle grown by the robot's radius, from 0 to 0.6 m, and the path A\* finds. Drag the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_radius_cell():
    explore_radius = L.explore("radius", "Robot radius (m)", lambda _v: C.radius_frame(_v, L.lang), start=0.3,
                               values=list(C.RADII_M), role="",
                               task="Find the widest robot that still gets from the start to the goal.")
    explore_radius
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    A robot without width takes 4.32 m. Up to a radius of 0.3 m, the robot fits through the narrow door, and its path grows with every 10 cm: 4.41, 4.49 and 4.66 m. At 0.4 m, the robot is 80 cm across: the narrow door of 70 cm closes, and the robot takes the wide door, along 6.51 m. At 0.5 m, it still fits through the wide door of 1.1 m, along 6.83 m. At 0.6 m, both doors close, and A\* finds no path: the widest robot that gets to the goal has a radius of 0.5 m.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_grid():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. From points to cells

        `occupancy(points)` gets the lidar points, an array with one row (x, y) per point in meters, and should give the occupancy `grid`: `ROWS` = 40 rows and `COLS` = 60 columns of zeros of type `int`, made with `np.zeros`, with a 1 in every cell that holds a point. The loop `for x, y in points` takes the points one by one. Replace the two `...`: the `row` and the `col` of the point's cell, with `CELL` = 0.1, the size of a cell in meters. The check calls `occupancy(POINTS)` and tries four sets of points of its own. The picture draws your grid with the points on top.
        """),
        L.task("Fill in the two `...`, so `occupancy` turns the points into an occupancy grid."),
    ])
    return


@app.cell(hide_code=True)
def exercise_grid():
    box_grid = L.code_box("grid", lines=12)
    box_grid
    return (box_grid,)


@app.cell(hide_code=True)
def check_grid(box_grid):
    result_grid = L.check("grid", box_grid.value)
    result_grid
    return (result_grid,)


@app.cell(hide_code=True)
def hints_grid():
    L.hints(
        "grid",
        [
            "Step 2 of the recipe. In the worked example, the point (3.05, 0.75) got row 7 and column 30: which coordinate gave the row, and what did it get divided by?",
            "The row comes from `y` and the column from `x`, each divided by `CELL`. `int` cuts off the decimals: `int(7.5)` is 7.",
            "`row = int(y / CELL)` and `col = ___`",
        ],
        why="`row = int(y / CELL)` and `col = int(x / CELL)`: the point (3.05, 0.75) gets row 7 and column 30, and the 809 points of the room fill 242 of the 2400 cells.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_inflate():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Grow the obstacles

        `inflate(grid, radius)` gets an occupancy `grid` and the robot's `radius` in cells, and should give `grown`: the grid with every cell within `radius` of an occupied cell set to 1. `rows, cols = grid.shape` gives the size of the grid. The loops go over every `row` in `range(rows)` and every `col` in `range(cols)`, and around each occupied cell over every offset `dr` and `dc` from `-radius` to `radius`; `r` and `c` are the cell at that offset, and the end of the condition keeps it inside the grid. Replace the two `...`: `grown` starts as a copy of the grid, and a cell closes when it lies within `radius` of the occupied cell, by Pythagoras. The check calls `inflate(GRID, 3)`, where `GRID` is the occupancy grid of the room, and tries six other grids and radii. The picture draws your grown grid.
        """),
        L.task("Fill in the two `...`, so `inflate` grows every occupied cell by the robot's radius."),
    ])
    return


@app.cell(hide_code=True)
def exercise_inflate():
    box_inflate = L.code_box("inflate", lines=14)
    box_inflate
    return (box_inflate,)


@app.cell(hide_code=True)
def check_inflate(box_inflate):
    result_inflate = L.check("inflate", box_inflate.value)
    result_inflate
    return (result_inflate,)


@app.cell(hide_code=True)
def hints_inflate():
    L.hints(
        "inflate",
        [
            "In the worked example, the cell 2 rows and 2 columns away was within a radius of 3, and the cell 3 rows and 1 column away was not. What did the example compare?",
            "`grown` has to be a grid of its own, or every cell you close grows again: `grid.copy()`. A cell `dr` rows and `dc` columns away lies within `radius` when `dr * dr + dc * dc` is at most `radius * radius`.",
            "`grown = grid.copy()` and `if ___ and 0 <= r < rows and 0 <= c < cols:`",
        ],
        why="`grown = grid.copy()` and `dr * dr + dc * dc <= radius * radius`: grown by 3 cells, 1040 of the 2400 cells are closed. Without the copy, the cells you close grow again, and the walls spread through the whole room.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_astar():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A\* with diagonal moves

        `astar(grid, start, goal)` is the A\* of [A*: search with a sense of direction](/course/open/search-astar?lang=en) on a grid: `start` and `goal` are cells (row, column), and it should give the shortest `path` as a list of cells, or `None` when no path exists. Each item of the `frontier` is (`f`, `g`, `path`), and `heapq` takes out the one with the smallest `f`; `done` is the `set` of cells already expanded, and the loop goes on while `len(frontier)` is more than 0. `h(cell, goal)` is the straight-line distance from a `cell` to the goal, by `np.linalg.norm`. For each move `dr`, `dc` in `MOVES`, `nxt` is the neighbor, and the condition keeps it inside the `rows` and `cols` of the grid and on a free cell. Replace the three `...`: the four diagonal moves in `MOVES`, the cost `step` of the move, and `g_next`, the length of the new path. The check calls `astar(GROWN, (10, 10), (7, 52))`, where `GROWN` is the grid of the room grown by 3 cells, and tries seven other grids and cells, among them a grid where both doors are closed. The picture draws your path.
        """),
        L.task("Fill in the three `...`, so `astar` finds the shortest path with eight moves."),
    ])
    return


@app.cell(hide_code=True)
def exercise_astar():
    box_astar = L.code_box("astar", lines=30)
    box_astar
    return (box_astar,)


@app.cell(hide_code=True)
def check_astar(box_astar):
    result_astar = L.check("astar", box_astar.value)
    result_astar
    return (result_astar,)


@app.cell(hide_code=True)
def hints_astar():
    L.hints(
        "astar",
        [
            "A diagonal move goes one row and one column at once. Which four (dr, dc) are those, and how long is such a move, by Pythagoras?",
            "The four diagonal moves are (-1, -1), (-1, 1), (1, -1) and (1, 1). `np.linalg.norm([dr, dc])` gives 1 for a straight move and 1.41 for a diagonal one. The new path is as long as the old one, `g`, plus the move.",
            "`step = np.linalg.norm([dr, dc])` and `g_next = ___`",
        ],
        why="`MOVES` gets `(-1, -1), (-1, 1), (1, -1), (1, 1)`, `step = np.linalg.norm([dr, dc])` and `g_next = g + step`: on the grown grid, the path is 4.66 m. With a cost of 1 for every move, a zigzag of diagonals looks as short to A\\* as a straight line, and the path becomes 4.90 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_no_path():
    mo.md(r"""
    ### Exercise 4. No path
    """)
    return


@app.cell(hide_code=True)
def choice_no_path_cell():
    choice_no_path = L.choice(
        "no-path",
        question="Grown by 6 cells, for a robot of 0.6 m radius, both doors are closed, and A\\* gives `None`. What does that tell you?",
        options={
            "right": "A robot this wide cannot get to the goal",
            "time": "A\\* gave up too soon: with more time, it would find a path",
            "diagonal": "The robot fits through the wide door if it drives through diagonally, since the door is longer that way",
        },
        correct="right",
        why={
            "right": "The grown grid holds every place where the robot's center may be. When no free cells connect the start to the goal, no way exists for the whole robot: at 1.2 m across, it is wider than both doors.",
            "time": "A\\* stops only when the frontier is empty: which free cells has it not tried?",
            "diagonal": "A round robot is equally wide in every direction: how wide is it, whichever way it drives through the door?",
        },
    )
    choice_no_path
    return (choice_no_path,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1979, Tomás Lozano-Pérez and Michael Wesley, at IBM's Thomas J. Watson Research Center, described how to plan paths that keep a moving object clear of obstacles. They grew every obstacle by the shape of the moving object, so that the object itself could be treated as a point. In 1985, Hans Moravec and Alberto Elfes at Carnegie Mellon University built maps of cells from sonar: their robot Neptune carried a ring of 24 sonar sensors, each with a beam of about 30 degrees, and the map held cells of 6 inches, 15 cm. Each cell held a number from −1, probably empty, to 1, probably occupied, with 0 for unknown. A\* itself came out of the work on Shakey at the Stanford Research Institute, a robot that planned its way between rooms, in 1968.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en), a lidar gave points, and in [A*: search with a sense of direction](/course/open/search-astar?lang=en), A\* searched a maze. Here, the points became an occupancy grid, the obstacles grew by the robot's radius, and A\* with diagonal moves found the shortest path that fits the robot: through the narrow door up to 0.3 m, through the wide door up to 0.5 m, and none beyond. The domain *Robotics and embodied AI* builds on this: in the next lesson, *From a map to the wheels: a navigation stack*, a planner like this one and a controller that drives the wheels work together, while the robot moves and the map changes.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_no_path, result_astar, result_grid, result_inflate):
    L.wrap_up(result_grid, result_inflate, result_astar, choice_no_path)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
