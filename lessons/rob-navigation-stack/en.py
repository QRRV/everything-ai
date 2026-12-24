# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-navigation-stack. Route: course/route/lessen/robotica.yaml. Checks, the room with the box, the drives, the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-navigation-stack", "en")
    C = L.checks   # the room and the box, the course's arc, costmap and choose, and the two drives


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [A path through the room: planning on a grid](/course/open/rob-grid-planning?lang=en) and [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_inflate():
    quick_inflate = L.choice(
        "quick-inflate",
        question="Obstacle inflation grows every occupied cell by the robot's radius. What does that let A\\* do?",
        options={
            "right": "Treat the robot as a point",
            "walls": "Drive closer to the walls than before",
            "narrow": "Find a path through a door narrower than the robot",
        },
        correct="right",
        why={
            "right": "Wherever the robot's center can go on the grown grid, its whole body stays clear of the walls: A\\* may plan for its center alone.",
            "walls": "The grown cells are closed to the robot's center: does the robot get closer to the walls, or stay further away? See [A path through the room: planning on a grid](/course/open/rob-grid-planning?lang=en).",
            "narrow": "In a door narrower than the robot, the grown cells from both posts meet: what is left for A\\* to search? See [A path through the room: planning on a grid](/course/open/rob-grid-planning?lang=en).",
        },
    )
    quick_inflate
    return (quick_inflate,)


@app.cell(hide_code=True)
def quick_check_turn():
    quick_turn = L.choice(
        "quick-turn",
        question="A robot turns at ω = 1 rad/s. By how much does its heading change in one Euler step of 0.1 s?",
        options={
            "right": "0.1 rad",
            "rate": "1 rad, the turn rate itself",
            "square": "0.01 rad",
        },
        correct="right",
        why={
            "right": "The heading changes by ω · Δt = 1 · 0.1 = 0.1 rad in one step.",
            "rate": "The turn rate is in radians per second, and the step lasts a tenth of a second: how far does the heading turn in that time? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
            "square": "An Euler step multiplies the turn rate by the time step once: what is 1 · 0.1? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
        },
    )
    quick_turn
    return (quick_turn,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [A path through the room: planning on a grid](/course/open/rob-grid-planning?lang=en), A\* found a path on a map before the robot moved. A real robot has to follow that path with its wheels, and the world does not hold still: a box stands where the map shows open floor, a door is half closed, a cart rolls past. A map planner alone drives into the box; a robot that only looks at what is right in front of it gets lost. A **navigation stack** splits the work into layers: a planner for the whole route on the map, a map of how close every spot is to an obstacle, and a planner for the next second that picks the speeds of the wheels. Warehouse robots, hospital robots and robot vacuums drive this way.

    **An everyday example.** On a walk through a city, you plan the route on a map: down this street, across the square, left at the church. Along the way, you step around a sign on the pavement without thinking about the map. And when a street turns out to be closed, you look at the map again and plan another way.
    """)
    return


@app.cell(hide_code=True)
def predict_box():
    guess_box = L.guess(
        "box",
        question="The map does not have a box that stands on the route. The robot drives with the local planner alone, which steers clear of what the lidar sees, and never plans the route again. What does the robot do?",
        options={
            "right": "It stops in front of the box",
            "around": "It drives around the box and then on to the goal",
            "crash": "It drives into the box",
        },
        reveal="**It stops in front of the box.** The local planner steers toward a point on the old route, behind the box. Every arc toward that point comes too close to the box, and an arc that turns away gets a lower score for its heading: the robot slows down, and after 5.2 s it stands still, 5 cm from the box. It never gets to the goal.",
    )
    guess_box
    return (guess_box,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        The room is the one of [A path through the room: planning on a grid](/course/open/rob-grid-planning?lang=en): 6 by 4 m, a wall across with a narrow and a wide door, and a cabinet. The robot is round, with a radius of 0.2 m, and starts at (1.05, 1.05), facing along x. The goal lies behind the wide door, at (4.85, 3.25). On the floor stands a box of 30 by 30 cm that the map does not have.

        A navigation stack has three layers.

        The **costmap** gives every cell of 10 by 10 cm the distance from its middle to the nearest lidar point, in meters. It starts with the points of the map, and while the robot drives, every point the lidar sees within 1 m joins it. Real costmaps turn that distance into a cost, high near an obstacle and low in open space; here, the costmap keeps the distance itself.

        The **global planner** is A\* on the costmap, with every cell within 0.28 m of a point closed: the inflation of the grid, now from distances. It plans the route from the robot's cell to the goal, and plans it again once a second and whenever the costmap gets new points.

        The **local planner** picks the speed v and the turn rate ω for the next tenth of a second. It uses the **dynamic window approach**: in a tenth of a second, the speed can change by at most 0.1 m/s and the turn rate by 0.5 rad/s, so it tries the pairs within that window, 5 speeds by 11 turn rates, 55 pairs. For each pair, it simulates the **arc** the robot would drive in the next second, with ten Euler steps, and reads the costmap at every pose of the arc. An arc that comes within 0.28 m of a point counts as a crash. Every safe arc gets a score from three parts:

        - `toward`: how well the robot faces the **local goal** at the end of the arc, a point of the route 0.6 m ahead: 1 when it faces the local goal, 0 when it is side on, −1 when it faces away;
        - `min(clear, 0.5)`: its clearance, the smallest distance along the arc, up to 0.5 m;
        - `v / 0.4`: its speed, as a part of the top speed of 0.4 m/s.

        The robot drives the pair with the highest score for a tenth of a second, and then the local planner chooses again.

        Below: the route on the map, the 55 arcs of the local planner at one moment, and the two drives, without and with a new plan.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        The route on the map runs diagonally to the wide door, straight through the box: 4.71 m. At 1.6 s, without a new plan, the robot heads for the box: 28 of the 55 arcs come within 0.28 m of it, and the local planner takes a slower arc, at 0.35 m/s. It keeps slowing down, and stops in front of the box. With a new plan, the lidar sees the box after 0.6 s; the global planner finds a new route below the box and through the narrow door, and the robot gets to the goal in 12.7 s, along 4.65 m.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **navigation stack** | the layers of software that bring a robot from where it is to a goal: costmap, global planner and local planner | |
        | **costmap** | a grid that gives each cell how close it is to an obstacle; here the distance in meters | `dist[r, c]` |
        | **global planner** | plans the whole route on the costmap, such as with A\*, and plans it again when the costmap changes | |
        | **local planner** | picks the wheel speeds for the next moment, from what the robot sees now | `choose(...)` |
        | **dynamic window approach** | a local planner that tries the speeds the robot can reach in one step, simulates each arc and scores it | `window(v, w)` |
        | arc | the path the robot drives in the next second at one pair of speeds | `arc(pose, v, w)` |
        | clearance | the smallest distance from an arc to an obstacle | `clear` |
        | local goal | the point of the global route 0.6 m ahead, which the local planner steers toward | `carrot` |
        | the smallest value of an array | as `min` gives it for a list | `np.min(a)` |
        """),
        L.watch_out("A local planner alone can get stuck, as in front of the box: every safe arc leads away from its local goal, and standing still scores best. Real navigation stacks add recovery behaviors, such as turning on the spot or backing up, and above all a global planner that plans the route again."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To drive a round robot to a goal through a room that may hold obstacles the map does not have:

    1. Make the costmap: for every cell, the distance from its middle to the nearest point of the map.
    2. Let the global planner find a route with A\* over the cells further than the safe distance from every point.
    3. Ten times a second: add the lidar points within 1 m to the costmap, and plan the route again when new points came in, or once a second.
    4. Take the local goal on the route, 0.6 m ahead of the robot.
    5. For every pair of speeds in the dynamic window, simulate the arc of the next second and find its clearance in the costmap.
    6. Score every arc that stays further than the safe distance: heading toward the local goal, clearance up to 0.5 m, and speed.
    7. Drive the pair with the best score for a tenth of a second; with no safe arc, stand still.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell does three small parts of the recipe: one Euler step of an arc from the start at 0.4 m/s and 0.5 rad/s for step 5, the distance from the middle of a cell to two points for step 1, and the score of an arc for step 6. Run the cell.
    """)
    return


@app.cell
def example_steps():
    import numpy as np

    _x, _y, _heading = 1.05, 1.05, 0.0
    _v, _w = 0.4, 0.5
    _x = _x + _v * np.cos(_heading) * 0.1
    _y = _y + _v * np.sin(_heading) * 0.1
    _heading = _heading + _w * 0.1
    print(round(_x, 3), round(_y, 3), round(_heading, 3))

    _points = np.array([[1.9, 1.8], [3.05, 0.75]])
    print(np.round(np.linalg.norm(_points - (1.55, 1.45), axis=1), 3))

    _toward, _clear, _speed = 0.9, 0.62, 0.35
    print(round(_toward + min(_clear, 0.5) + _speed / 0.4, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In one step of 0.1 s, the robot moves 0.04 m along x and turns 0.05 rad: from (1.05, 1.05) to (1.09, 1.05), with heading 0.05. The middle of cell (14, 15) is (1.55, 1.45): the point (1.9, 1.8) on the box lies 0.495 m away, and the point (3.05, 0.75) on the post of the narrow door 1.655 m: of these two, the costmap keeps the nearest, 0.495 m. An arc with `toward` 0.9, clearance 0.62 m and speed 0.35 m/s scores 0.9 + 0.5 + 0.875 = 2.275: its clearance counts as 0.5, the cap.

    Below, the drive with a new plan once a second, from the start to the goal: the costmap, the route dashed, the trail, and at each moment the arcs the local planner tries, the ones that come too close in purple. Drag the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_time_cell():
    explore_time = L.explore("time", "Time (s)", lambda _v: C.time_frame(_v, L.lang), start=0.0,
                             values=list(C.TIMES), role="",
                             task="Find the moment the robot passes through the narrow door, and how many arcs come too close then.")
    explore_time
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At the start, the map does not have the box, and the route runs straight through it. After 0.6 s, the lidar sees the box, and the global planner plans a route below it. The robot turns right and drives straight ahead below the box at 0.4 m/s, with every arc safe. From 4.0 s on, arcs come too close to the posts of the narrow door, up to 44 of the 55 at 5.5 s. The robot slows a little and passes the post above the door with 6.5 cm between its edge and the post. Then it heads up toward the goal, slows down for the last 0.45 m, and gets there after 12.7 s, along 4.65 m.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_arc():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The arc of a pair of speeds

        `arc(pose, v, w)` gets the robot's `pose` (x, y, heading), a speed `v` in m/s and a turn rate `w` in rad/s, and should give the `poses` of the next second: a list of `STEPS` = 10 tuples (`x`, `y`, `heading`), one after each Euler step of `DT` = 0.1 s, made with `np.cos` and `np.sin`. The loop `for k in range(STEPS)` takes the steps one by one, and `poses.append` adds each pose to the list. Replace the three `...`: the new `x`, `y` and `heading` after one step, with the heading at the start of the step. The check calls `arc((1.05, 1.05, 0.0), 0.4, 0.5)` and tries four other poses and speeds. The picture draws your arcs from the start for 20 pairs of speeds.
        """),
        L.task("Fill in the three `...`, so `arc` gives the ten poses of the next second."),
    ])
    return


@app.cell(hide_code=True)
def exercise_arc():
    box_arc = L.code_box("arc", lines=16)
    box_arc
    return (box_arc,)


@app.cell(hide_code=True)
def check_arc(box_arc):
    result_arc = L.check("arc", box_arc.value)
    result_arc
    return (result_arc,)


@app.cell(hide_code=True)
def hints_arc():
    L.hints(
        "arc",
        [
            "Step 5 of the recipe, and the first part of the worked example: which line moved `_x`, and what did it multiply?",
            "In one step, `x` grows by the speed times the cosine of the heading times `DT`, and `y` by the speed times the sine; the heading grows by the turn rate times `DT`.",
            "`x = x + v * np.cos(heading) * DT`, `y = y + v * np.sin(heading) * DT` and `heading = ___`",
        ],
        why="`x = x + v * np.cos(heading) * DT`, `y = y + v * np.sin(heading) * DT` and `heading = heading + w * DT`: at 0.4 m/s and 0.5 rad/s, the robot ends one second later at (1.44, 1.14), turned 0.5 rad. Without `DT`, every step would last a whole second.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_costmap():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The costmap

        `costmap(points)` gets the lidar `points`, an array with one row (x, y) per point in meters, and should give `dist`: `ROWS` = 40 rows and `COLS` = 60 columns, made with `np.zeros`, with in every cell the distance from its middle to the nearest point. The loops go over every row `r` in `range(ROWS)` and every column `c` in `range(COLS)`; a cell is `CELL` = 0.1 m wide. Replace the two `...`: the `center` of cell (`r`, `c`) as (x, y) in meters, and the smallest of the distances from `center` to the points, with `np.linalg.norm` and `np.min`. `points - center` subtracts `center` from every row at once. The check calls `costmap(POINTS)`, where `POINTS` holds the 809 points of the room and the 40 points of the box, and tries three sets of points of its own. The picture draws your costmap.
        """),
        L.task("Fill in the two `...`, so `costmap` gives every cell its distance to the nearest point."),
    ])
    return


@app.cell(hide_code=True)
def exercise_costmap():
    box_costmap = L.code_box("costmap", lines=14)
    box_costmap
    return (box_costmap,)


@app.cell(hide_code=True)
def check_costmap(box_costmap):
    result_costmap = L.check("costmap", box_costmap.value)
    result_costmap
    return (result_costmap,)


@app.cell(hide_code=True)
def hints_costmap():
    L.hints(
        "costmap",
        [
            "Step 1 of the recipe, and the second part of the worked example: the middle of cell (14, 15) was (1.55, 1.45). Which of the two numbers came from the column?",
            "The middle of cell (r, c) lies half a cell in from its lower left corner: x is `(c + 0.5) * CELL` and y is `(r + 0.5) * CELL`. `np.linalg.norm(..., axis=1)` gives the distance to every point, and `np.min` the smallest.",
            "`center = ((c + 0.5) * CELL, (r + 0.5) * CELL)` and `dist[r, c] = ___`",
        ],
        why="`center = ((c + 0.5) * CELL, (r + 0.5) * CELL)` and `dist[r, c] = np.min(np.linalg.norm(points - center, axis=1))`: the middle of the start cell lies 0.99 m from the nearest point, and 875 of the 2400 cells lie within 0.28 m of a point.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_choose():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The local planner

        `choose(pose, v, w, carrot, dist)` is the dynamic window approach: it gets the robot's `pose`, its speed `v` and turn rate `w` now, the local goal `carrot` and the costmap `dist`, and should give the pair of speeds with the best score. `window(v, w)` gives the 55 pairs (`v_try`, `w_try`) the robot can reach in one step, and `arc` gives the 10 `poses` of each, as in exercise 1; both are the course's. `best` starts as `(0.0, 0.0)`, standing still, and `best_score` as `-1000.0`, lower than any score. For each arc, `clear` should end as the smallest costmap value at its poses (`x`, `y`, `heading`), with the row from `y` and the column from `x`, each divided by `CELL`. For a safe arc, `dx`, `dy` is the way from its end to `carrot`, and `toward` is 1 when the robot faces it, from `np.cos`, `np.sin` and `np.linalg.norm`. Replace the three `...`: the new `clear`, the test that the arc stays further than `SAFE` = 0.28 m from every point, and the `score`, with `CAP` = 0.5 and `V_MAX` = 0.4. The check calls `choose((2.84, 1.27, 0.08), 0.4, 0.0, (3.35, 1.55), dist)`, in front of the narrow door, where `dist` is the costmap of the room with the box, and tries nine other moments. The picture drives the whole way with your local planner.
        """),
        L.task("Fill in the three `...`, so `choose` picks the safe arc with the best score."),
    ])
    return


@app.cell(hide_code=True)
def exercise_choose():
    box_choose = L.code_box("choose", lines=24)
    box_choose
    return (box_choose,)


@app.cell(hide_code=True)
def check_choose(box_choose):
    result_choose = L.check("choose", box_choose.value)
    result_choose
    return (result_choose,)


@app.cell(hide_code=True)
def hints_choose():
    L.hints(
        "choose",
        [
            "Steps 5 and 6 of the recipe, and the third part of the worked example. `clear` starts at 1000.0: what keeps the smallest of it and the costmap value at the pose?",
            "`min(clear, dist[int(y / CELL), int(x / CELL)])` keeps the smallest distance so far. An arc is safe when `clear > SAFE`. The score adds `toward`, the clearance capped with `min(clear, CAP)`, and `v_try / V_MAX`.",
            "`clear = min(clear, dist[int(y / CELL), int(x / CELL)])`, `if clear > SAFE:` and `score = ___`",
        ],
        why="`clear = min(clear, dist[int(y / CELL), int(x / CELL)])`, `if clear > SAFE:` and `score = toward + min(clear, CAP) + v_try / V_MAX`: in front of the narrow door, 25 of the 55 arcs come too close to its posts, and the robot drives straight ahead at 0.375 m/s. Without the speed in the score, a slow arc scores as well as a fast one.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_safe():
    mo.md(r"""
    ### Exercise 4. Why 0.28 m
    """)
    return


@app.cell(hide_code=True)
def choice_safe_cell():
    choice_safe = L.choice(
        "safe",
        question="The robot has a radius of 0.2 m, and the local planner counts an arc as a crash when it comes within `SAFE` = 0.28 m of a point. Why 0.28 m, and not 0.2 m?",
        options={
            "right": "The costmap measures from the middle of each cell",
            "wall": "Walls in the costmap are 8 cm thicker than the real walls",
            "turn": "The robot needs the 8 cm to turn on the spot without touching anything",
        },
        correct="right",
        why={
            "right": "A pose can lie anywhere in its cell, up to half the diagonal of a cell from its middle: 7 cm. The costmap gives the distance from the middle, so the robot itself can be 7 cm closer: 0.2 + 0.07 m is just below 0.28 m.",
            "wall": "The costmap is built from the lidar points themselves: from where does it measure each distance?",
            "turn": "A round robot that turns on the spot stays inside its own disc: what changes its distance to a wall, then?",
        },
    )
    choice_safe
    return (choice_safe,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1997, Dieter Fox, Wolfram Burgard and Sebastian Thrun described the dynamic window approach. Their robot RHINO drove at speeds of up to 95 cm per second. At every moment, it searched only the speeds and turn rates it could reach within a short time, kept those with which it could still stop before an obstacle, and scored them on its heading toward the goal, the distance to the nearest obstacle on its path, and its speed. In 2010, Eitan Marder-Eppstein, Eric Berger, Tully Foote, Brian Gerkey and Kurt Konolige at Willow Garage let a PR2 robot drive 26.2 miles, 42.2 km, through an office in about 30 hours, at 0.4 m/s on average. Its navigation stack had the layers of this lesson: a global planner with A\*, a costmap built from its sensors, and a local planner with the dynamic window approach, which simulated 60 paths of 1.7 seconds each.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [A path through the room: planning on a grid](/course/open/rob-grid-planning?lang=en), A\* planned a path on a grid grown by the robot's radius, and in [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en), Euler steps moved a pose forward. Here, the two worked together in a navigation stack: a costmap of distances, a global planner that plans the route again when the costmap changes, and a local planner that tries 55 arcs ten times a second and drives the best one. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Layers of reflexes: behavior-based robots*, a robot acts well without a map or a plan.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_safe, result_arc, result_choose, result_costmap):
    L.wrap_up(result_arc, result_costmap, result_choose, choice_safe)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
