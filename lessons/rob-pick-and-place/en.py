# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-pick-and-place. Route: course/route/lessen/robotica.yaml. Checks, the setup, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-pick-and-place", "en")
    C = L.checks   # the setup, the gantry robot, the stops of the slider, the course's functions


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en) and [States and trees: how a robot chooses what to do next](/course/open/rob-behavior-trees?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_slides():
    quick_slides = L.choice(
        "quick-slides",
        question="A robot has three prismatic joints at right angles to each other: one slides along x, one along y and one along z. How many degrees of freedom does it have?",
        options={
            "right": "3, one for each joint",
            "six": "6, since it moves its gripper through space, where a body has six",
            "one": "1, since each joint slides along a single line",
        },
        correct="right",
        why={
            "right": "Each prismatic joint leaves one distance, and three joints leave three numbers: the x, y and z of the gripper. The robot cannot turn its gripper; for that, it would need more joints.",
            "six": "A body free in space has six, three for where it is and three for how it is turned: can three slides turn the gripper? See [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en).",
            "one": "Each joint leaves one, but how many joints does the robot have? See [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en).",
        },
    )
    quick_slides
    return (quick_slides,)


@app.cell(hide_code=True)
def quick_check_sequence():
    quick_sequence = L.choice(
        "quick-sequence",
        question="A sequence in a behavior tree has three children. The first two give `\"success\"` and the third gives `\"running\"`. What does the sequence give?",
        options={
            "right": "`\"running\"`",
            "success": "`\"success\"`, since most of its children succeed",
            "failure": "`\"failure\"`, since not all of its children have succeeded yet",
        },
        correct="right",
        why={
            "right": "A sequence ticks its children in turn, stops at the first that does not succeed, and gives what that child gives: here `\"running\"`. At the next tick, it starts again with the first child.",
            "success": "A sequence succeeds only when every child succeeds: what does the third child give? See [States and trees: how a robot chooses what to do next](/course/open/rob-behavior-trees?lang=en).",
            "failure": "A child that is still running has not failed: what does a sequence give when a child gives `\"running\"`? See [States and trees: how a robot chooses what to do next](/course/open/rob-behavior-trees?lang=en).",
        },
    )
    quick_sequence
    return (quick_sequence,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Most robots in factories spend their days on one job: picking something up in one place and putting it down in another. They take parts out of machines, put chocolates into boxes, place chips on circuit boards and stack boxes on pallets. This is **pick-and-place**. In [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en), you counted the joints of a robot and worked out where the hand of an arm is, and in [States and trees: how a robot chooses what to do next](/course/open/rob-behavior-trees?lang=en), a robot chose which task to do next. In this lesson you program the motion itself: a list of points the gripper passes through, a check that no move runs into anything, and the time one round takes, which decides how many parts the robot handles in an hour.

    **An everyday example.** To move a cup from the table to a shelf with a row of books in front of it, you lift the cup, carry it over the books and lower it onto the shelf. You do not push it through the books. A robot does the same only if its program says so.
    """)
    return


@app.cell(hide_code=True)
def predict_cycle():
    guess_cycle = L.guess(
        "cycle",
        question="The gripper of this lesson moves at 0.5 m/s, and closing or opening it takes 0.25 s. It carries a part to a spot 0.75 m away in a straight line, over a wall in between, and comes back for the next part. How long does one round take?",
        options={
            "right": "Almost 5 s",
            "short": "1.5 s: 0.75 m at 0.5 m/s",
            "back": "About 3.5 s: 0.75 m there, 0.75 m back, and 0.5 s for the gripper",
        },
        reveal="**Almost 5 s: 4.9 s.** The gripper does not fly in a straight line over the wall: it goes up and down four times, 0.7 m in all, and across twice, there with the part and back for the next one, 1.5 m. That is 2.2 m at 0.5 m/s, 4.4 s, and 0.5 s for closing and opening.",
    )
    guess_cycle
    return (guess_cycle,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        The tool at the end of a robot, the part that does the work, is its **end effector**: a gripper with two fingers, a suction cup, a welding torch or a paint nozzle. For pick-and-place it is a gripper or a suction cup.

        The robot of this lesson is a **gantry robot**: a frame over a table with three prismatic joints at right angles. A bridge rolls along x on two rails, a carriage slides along y on the bridge, and a vertical slide moves the gripper up and down along z. Its three joint values are the x, y and z of the gripper themselves, with no sines and cosines, as an arm with hinges needs. It has 3 degrees of freedom and cannot turn the gripper, which this job does not need.

        A pick-and-place program is a list of points the end effector passes through in order, and each point is a **waypoint**. From one waypoint to the next, the robot moves in a straight line. One cycle of this lesson has six:

        1. above the part, at the **safe height** of 22 cm
        2. down to the part, where the gripper closes
        3. up again
        4. across, to above the spot in the box
        5. down to the spot, where the gripper opens
        6. up again

        The part lies on the table at x = 0.2 m and y = 0.1 m, and the gripper holds it at z = 2 cm. In the box, the gripper lets go at x = 0.8 m, y = 0.55 m and z = 7 cm. Between them stands the near side of the box, the wall: from x = 0.5 to 0.55 m, and 18 cm high. At 22 cm, the bottom of the part, 2 cm below the gripper, passes 2 cm over the wall.
        """),
        mo.Html(C.scene_html(L.lang)),
        mo.md(r"""
        Why all the going up and down? The straight move from waypoint 2 to waypoint 4 would be shorter, but it passes through the wall. A point on the straight move from a to b lies at

        ```
        p = a + s · (b − a)
        ```

        where s goes from 0 at a to 1 at b: for s = 0.5, p lies halfway. To check a move, a robot looks at many points along it, and asks of each whether it lies in the wall: x between 0.5 and 0.55 m, and z below 0.18 m. Of the 21 points below, at s = 0, 0.05, 0.1 and so on up to 1, the one at s = 0.55 lies in the wall, at x = 0.53 m and z = 0.13 m.
        """),
        mo.Html(C.shortcut_html(L.lang)),
        mo.md(r"""
        How long does one cycle take? Each straight move takes its length divided by the speed, and its length is the distance between its two waypoints, √(Δx² + Δy² + Δz²). The gripper moves at 0.5 m/s, and closing or opening takes 0.25 s. A cycle starts where the last one ended, at waypoint 6 above the spot. The two moves across are 0.75 m each, √(0.6² + 0.45²), and the four moves up and down 0.7 m together: 2.2 m and 4.4 s, and 0.5 s for the gripper. That makes a **cycle time** of 4.9 s, or 3600 / 4.9 ≈ 735 parts an hour.
        """),
        mo.Html(C.times_html(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **pick-and-place** | picking an object up in one place and putting it down in another | — |
        | **end effector** | the tool at the end of a robot that does the work, such as a gripper or a suction cup | — |
        | **gantry robot** | a robot with three prismatic joints at right angles over a table: its joint values are x, y and z | — |
        | **waypoint** | a point the end effector passes through; from one waypoint to the next, it moves in a straight line | `waypoints(part, spot, safe)` |
        | **safe height** | the height at which the gripper moves across, above everything in the way | `safe` |
        | **cycle time** | how long one round of the program takes, back to where it started | `cycle_time(points, speed, grip)` |
        | s | how far along a move a point lies: 0 at its start, 1 at its end | `s` |
        | a + s · (b − a) | the point at s on the straight move from a to b | `a[0] + s * (b[0] - a[0])` |
        """),
        L.watch_out("A check at points can miss a thin wall between two of them. With 11 points on the shortcut, at s = 0, 0.1 and so on, the points at s = 0.5 and s = 0.6 lie just in front of the wall and just behind it, and the check would let the move through. The check of exercise 2 looks at 101 points, about one every 8 mm on this move. It also looks only at the middle of the gripper: a real check gives the wall a margin for the fingers and for the part they hold."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To program one cycle and check it:

    1. Write the waypoints: above the part, down, up, across to above the spot, down, up. Move across only at the safe height.
    2. Check every straight move from a to b at the points a + s · (b − a), for s from 0 to 1 in small steps: no point may lie in the wall.
    3. Add up the times: each move takes its length, `np.linalg.norm(b - a)`, divided by the speed, and each grip its own time. The sum is the cycle time, and 3600 divided by it the number of parts an hour.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Two tools for this lesson. `np.linalg.norm` of the difference of two points is the distance between them, and a distance divided by a speed is a time. And a point on a straight move: as `_s` goes from 0 to 1, `_a[0] + _s * (_b[0] - _a[0])` goes from the x of `_a` to the x of `_b`. Run the cell.
    """)
    return


@app.cell
def example_tools():
    import numpy as np

    _a = (0.2, 0.1, 0.22)   # waypoint 3
    _b = (0.8, 0.55, 0.22)  # waypoint 4
    _d = np.linalg.norm(np.array(_b) - np.array(_a))
    print(round(_d, 2), round(_d / 0.5, 2))

    for _i in range(3):
        _s = _i / 2
        _x = _a[0] + _s * (_b[0] - _a[0])
        print(_s, round(_x, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The move across, from waypoint 3 to waypoint 4, is 0.75 m long and takes 1.5 s at 0.5 m/s. Its x goes from 0.2 at `_s` = 0, through 0.5 halfway, to 0.8 at `_s` = 1. With `_a[2]` and `_b[2]` in place of `_a[0]` and `_b[0]`, the same line gives the height.

    Below, the robot during one cycle, from the side and from above. The slider sets the time, from 0 to 4.9 s in steps of 0.1 s. Dashed: the path of the cycle.
    """)
    return


@app.cell(hide_code=True)
def explore_time_cell():
    explore_time = L.explore("time", "Time (s)", lambda _v: C.time_frame(_v, L.lang),
                             start=3.0, values=list(C.TIMES), role="",
                             task="Find the moment the gripper starts to close around the part, and the moment it lets go of it in the box.")
    explore_time
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    The gripper reaches the part after 1.9 s and closes in 0.25 s. It carries the part from 2.15 s on: up, across over the wall and down into the box, where it starts to open at 4.35 s. The two moves across take 3 of the 4.9 s, and closing and opening together 0.5 s, about a tenth of the cycle.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_points():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The last three waypoints

        `waypoints(part, spot, safe)` gets the `part` and the `spot` as (x, y, z), where the gripper closes and where it opens, and the height `safe` at which it moves across. It should give the six waypoints of one cycle, as a list of (x, y, z). The function unpacks the two points into `px`, `py`, `pz` and `sx`, `sy`, `sz`, and the first three waypoints are there: above the part, down to the part, and up again. Replace the `...` with the last three, with commas between them: above the spot, down to the spot, and up again. The check calls `waypoints((0.2, 0.1, 0.02), (0.8, 0.55, 0.07), 0.22)`, the setup of the lesson, and tries five other setups. The picture draws your cycle from the side and from above, and colors a move through the wall.
        """),
        L.task("Fill in the `...`, so `waypoints` gives all six waypoints of the cycle."),
    ])
    return


@app.cell(hide_code=True)
def exercise_points():
    box_points = L.code_box("points", lines=10)
    box_points
    return (box_points,)


@app.cell(hide_code=True)
def check_points(box_points):
    result_points = L.check("points", box_points.value)
    result_points
    return (result_points,)


@app.cell(hide_code=True)
def hints_points():
    L.hints(
        "points",
        [
            "Step 1 of the recipe. The first three waypoints go above the part, down to it and up again. What do the last three do at the spot?",
            "The last three use `sx` and `sy` for x and y. Their heights are `safe`, `sz` and `safe`.",
            "`(sx, sy, ___), (sx, sy, sz), (sx, sy, safe),`",
        ],
        why="`(sx, sy, safe), (sx, sy, sz), (sx, sy, safe)` does at the spot what the first three do at the part: across at the safe height, straight down to the spot, and straight up again. For the setup of the lesson: (0.8, 0.55, 0.22), (0.8, 0.55, 0.07) and (0.8, 0.55, 0.22).",
    )
    return


@app.cell(hide_code=True)
def text_exercise_hits():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Does a move hit the wall?

        `hits(a, b, wall)` gets the start `a` and the end `b` of a straight move, as (x, y, z), and the `wall` as (`left`, `right`, `top`): the wall stands from x = `left` to x = `right`, from the table up to z = `top`. It should give `True` when the move passes through the wall, and `False` when it stays clear. The loop goes over `i` from 0 to 100 with `range(101)`, and `s = i / 100` goes from 0 to 1 in steps of 0.01. Replace the two `...` with the `x` and the `z` of the point at `s`, from `a` and `b`; the `if` line then checks whether that point lies in the wall. The y of a point does not matter here, since the wall runs across the whole table. The check calls `hits((0.2, 0.1, 0.02), (0.8, 0.55, 0.22), (0.5, 0.55, 0.18))`, the shortcut from waypoint 2 to waypoint 4, and tries nine other moves and walls. The picture checks nine moves with your function.
        """),
        L.task("Fill in the two `...`, so `hits` checks every point along the move."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hits():
    box_hits = L.code_box("hits", lines=11)
    box_hits
    return (box_hits,)


@app.cell(hide_code=True)
def check_hits(box_hits):
    result_hits = L.check("hits", box_hits.value)
    result_hits
    return (result_hits,)


@app.cell(hide_code=True)
def hints_hits():
    L.hints(
        "hits",
        [
            "Step 2 of the recipe. At `s = 0` the point is `a`, and at `s = 1` it is `b`. Where does it lie in between?",
            "The x of the point is the x of `a`, `a[0]`, plus `s` times the way from `a[0]` to `b[0]`. The height is the third number of a point, at index 2.",
            "`x = a[0] + s * (___)`",
        ],
        why="`a[0] + s * (b[0] - a[0])` and `a[2] + s * (b[2] - a[2])` are the x and the z of the point at `s`. On the shortcut, at s = 0.55: x = 0.2 + 0.55 · 0.6 = 0.53 m and z = 0.02 + 0.55 · 0.2 = 0.13 m, in the wall.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cycle():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How long does one cycle take?

        `cycle_time(points, speed, grip)` gets the waypoints of a cycle in `points`, the `speed` in m/s and the seconds `grip` the gripper needs to close or to open. It should give the seconds one cycle takes. A cycle starts where the last one ended, so `here` starts at the last waypoint, `points[-1]`, and `total` starts with the gripper, `2 * grip`. The loop goes over the waypoints in order, each as a NumPy array `p`, made with `np.array`. Replace the two `...`: the seconds of the move from `here` to `p`, with `np.linalg.norm`, and where the gripper is after that move. The check calls `cycle_time([(0.2, 0.1, 0.22), (0.2, 0.1, 0.02), (0.2, 0.1, 0.22), (0.8, 0.55, 0.22), (0.8, 0.55, 0.07), (0.8, 0.55, 0.22)], 0.5, 0.25)`, the cycle of the lesson, and tries six other cycles. The picture draws your cycle time at speeds from 0.2 to 1 m/s.
        """),
        L.task("Fill in the two `...`, so `cycle_time` adds up the times of all the moves."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cycle():
    box_cycle = L.code_box("cycle", lines=12)
    box_cycle
    return (box_cycle,)


@app.cell(hide_code=True)
def check_cycle(box_cycle):
    result_cycle = L.check("cycle", box_cycle.value)
    result_cycle
    return (result_cycle,)


@app.cell(hide_code=True)
def hints_cycle():
    L.hints(
        "cycle",
        [
            "Step 3 of the recipe. How long does a move of a few meters take at `speed` meters per second?",
            "The length of the move is `np.linalg.norm(p - here)`; divide it by `speed`. After the move, the gripper is at `p`, and the next move starts there.",
            "`total = total + np.linalg.norm(p - here) / ___`",
        ],
        why="`np.linalg.norm(p - here) / speed` is the time of one move, and `here = p` moves the gripper on, so the next move starts where this one ends. For the cycle of the lesson: 2.2 m at 0.5 m/s is 4.4 s, and 0.5 s for the gripper makes 4.9 s.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_miss():
    mo.md(r"""
    ### Exercise 4. A missed part
    """)
    return


@app.cell(hide_code=True)
def choice_miss_cell():
    choice_miss = L.choice(
        "miss",
        question="The program of this lesson runs all day. Once, the gripper closes beside the part and holds nothing. What does the robot do next?",
        options={
            "right": "It carries on, and opens an empty gripper above the box",
            "retry": "It goes back down and tries again, since the waypoints form a sequence that stops at a failure",
            "stop": "It stops, since its motors notice that the gripper is empty",
        },
        correct="right",
        why={
            "right": "A list of waypoints is played back the same way every time: nothing in it looks at whether the part is there. To notice, the gripper needs a sensor, such as a switch between its fingers or a camera, and the program a check after closing. In a behavior tree, that is a sequence of close, holding and carry: when holding fails, the sequence stops, and a fallback can try again.",
            "retry": "Does anything in the list of waypoints look at what the gripper holds?",
            "stop": "The motors move the gripper to the next waypoint: do they know whether there is a part between its fingers?",
        },
    )
    choice_miss
    return (choice_miss,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1961, a Unimate robot at a plant of General Motors in New Jersey took castings out of a die-casting machine. Nobody wrote it a program in a language: a worker moved its gripper to each spot, the robot recorded the spot on a magnetic drum, and then it played the list of spots back, over and over. Factory robots are still taught by leading them through their waypoints, and they still play the list back without looking at the part. In the early 1980s, after a visit to a chocolate maker, a team led by Reymond Clavel at EPFL in Lausanne built the delta robot, to put pralines into their boxes: three light arms that meet at the gripper and keep it level, so it can move fast. Delta robots now pick and pack food, pills and electronic parts at hundreds of picks a minute. Gantry robots like the one of this lesson, with three slides at right angles, cover large areas, such as a whole pallet.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en), each joint gave a robot one degree of freedom; a gantry robot has three prismatic joints, and its joint values are x, y and z themselves. In [States and trees: how a robot chooses what to do next](/course/open/rob-behavior-trees?lang=en), a robot chose its next task from what it sensed. A pick-and-place cycle is a fixed list of waypoints, played back without a look: you wrote its last waypoints, checked a move against the wall at 101 points, and added up the moves and the gripper into a cycle time of 4.9 s. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Programs that talk: how ROS 2 organizes a robot's software*, the program of a robot becomes many small programs that send each other messages.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_miss, result_cycle, result_hits, result_points):
    L.wrap_up(result_points, result_hits, result_cycle, choice_miss)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
