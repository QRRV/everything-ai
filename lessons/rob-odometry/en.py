# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-odometry. Route: course/route/lessen/robotica.yaml. Checks, the robot, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-odometry", "en")
    C = L.checks   # the robot with two wheel encoders, the stops of the slider, the course's odometry_step and track


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_turn():
    quick_turn = L.choice(
        "quick-turn",
        question="A robot has its two wheels 0.2 m apart. Its left wheel turns at 0.2 m/s and its right wheel at 0.4 m/s. How fast does the robot turn?",
        options={
            "right": "1 radian per second",
            "difference": "0.2 radians per second, the difference of the two wheels",
            "sum": "3 radians per second",
        },
        correct="right",
        why={
            "right": "The robot turns at the difference of its wheels divided by the distance between them: (0.4 − 0.2) / 0.2 = 1 radian per second, to the left, since the right wheel is faster.",
            "difference": "0.2 is a difference in m/s, not an angle: what do you divide it by to get radians per second? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
            "sum": "3 is the sum of the two speeds divided by 0.2: does adding the speeds say how fast the robot turns? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
        },
    )
    quick_turn
    return (quick_turn,)


@app.cell(hide_code=True)
def quick_check_pose():
    quick_pose = L.choice(
        "quick-pose",
        question="A robot on a floor stands at x = 1 m and y = 2 m, and faces straight up, along the y axis. What is its pose (x, y, θ)?",
        options={
            "right": "(1, 2, π / 2)",
            "place": "(1, 2), since a pose is where the robot is",
            "zero": "(1, 2, 0)",
        },
        correct="right",
        why={
            "right": "x and y say where the robot is, and the heading θ says which way it faces: straight up is a quarter turn to the left from the x axis, π / 2 radians.",
            "place": "On a floor, a pose has three numbers: what does (1, 2) leave out about the robot? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
            "zero": "A heading of 0 faces along the x axis: how far do you turn from there to face up? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
        },
    )
    quick_pose
    return (quick_pose,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en), you moved the pose of a robot forward from the speeds of its two wheels. A real robot does not know those speeds exactly, but it can count how far its wheels turn. This lesson turns that count into an estimate of where the robot is: after every short step, and over a whole drive. Robot vacuums, warehouse robots and robot lawn mowers do this all the time. It works well for a few meters and then drifts, and how it drifts tells you why a robot needs other sensors too, which the next lessons add.

    **An everyday example.** Walk across a room you know well with your eyes closed. You count your steps and feel your turns, and for the first few meters you know quite well where you are. After a while you feel less sure, and one turn that was a little off puts you at the wrong wall. As soon as you open your eyes, you know again.
    """)
    return


@app.cell(hide_code=True)
def predict_drift():
    guess_drift = L.guess(
        "drift",
        question="A robot counts the ticks of its two wheels to keep track of where it is. It drives until its count says 10 m straight ahead, with both wheels counting the same ticks. But its right wheel is 1% smaller than the program thinks, and the wheels are 0.2 m apart. How far is the robot from where its count says it is?",
        options={
            "right": "About 2.5 m",
            "percent": "About 10 cm, since 1 percent of 10 meters is 10 centimeters",
            "none": "Not at all: both wheels count the same ticks",
        },
        reveal="**About 2.5 m.** For every meter of the left wheel, the right wheel rolls 1 cm less. That turns the robot 0.01 / 0.2 = 0.05 radians to the right per meter, and the program never notices: it counts the same ticks on both sides. After 10 m, the heading is 0.5 radians off, about 29°, and the robot has drifted along a curve to the right. It is 0.1 m off after 2 m, 0.62 m after 5 m and 2.48 m after 10 m: twice the distance, four times the error. A small error in the heading grows into a large error in the position.",
    )
    guess_drift
    return (guess_drift,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        A wheel encoder counts ticks as its wheel turns: a fixed number for every turn. On the robot of this lesson, a wheel has a circumference of 0.36 m and its encoder gives 360 ticks per turn, so one tick is 1 mm of rolling. Turning those ticks into the motion of the robot is **odometry**. The word comes from the odometer of a car, which counts how far the car drove; in Greek, *hodos* is way and *metron* measure.

        Every short moment, say a hundred times per second, the robot reads how many ticks each wheel made since the last reading. The ticks times the meters per tick give how far each wheel rolled: left and right, in meters. As with the wheel speeds in [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en), the middle of the robot moved the average of the two, and the robot turned by their difference divided by the distance W between the wheels:

        ```
        distance = (left + right) / 2
        turn = (right − left) / W
        ```

        Then the pose (x, y, θ) moves one step, with the heading θ at the start of the step:

        ```
        x = x + distance · cos θ
        y = y + distance · sin θ
        θ = θ + turn
        ```

        These are the Euler steps of the differential drive, with the speeds times dt replaced by the distances the wheels rolled. Repeat this for every reading, each time from the pose the step before gave, and the robot always has an estimate of its pose. Working out where you are from where you started and every move since, how far and in which direction, is **dead reckoning**. Sailors found their way like this for centuries, with a compass, a clock and an estimate of the speed of the ship. Odometry is dead reckoning with wheel encoders. Below, the poses a robot computes from its ticks on a lap of 83 steps, and how far its estimate is off when its right wheel is 1% smaller than the program thinks.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        The lap closes, since every tick was counted right and every wheel is as large as the program thinks. The second picture is what happens when one number is off. Every meter, the heading drifts a little further, and a heading that is off sends every next step in the wrong direction. The error does not stay the same: it piles up, faster and faster, since each pose builds on the one before and keeps every error of the steps before it. Odometry is good for a short drive and poor for a long one, unless something else corrects it.

        Errors come in kinds. A wheel, a width or an encoder that differs from what the program thinks gives the same error on every drive, and you can measure it once and correct it. Slip on a wet floor or a bump over a door sill comes by chance and differs from drive to drive. And when the robot moves while its wheels stand still, odometry sees nothing at all.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **odometry** | estimating how far and in which direction a robot moved from how far its wheels turned, counted by wheel encoders | `odometry_step(pose, left_ticks, right_ticks)` |
        | **dead reckoning** | working out where you are from where you started and every move since; the error of each move stays in every position after it | `track(ticks)` |
        | tick | one count of a wheel encoder: here 1 mm of rolling | `METERS_PER_TICK` |
        | W | the distance between the two wheels, in meters | `WIDTH` |
        """),
        L.watch_out("Odometry cannot see the world. It only knows what the wheels did, so it cannot notice slip, a bump or a push, and it never gets better by itself: the estimate only drifts further. An error in the heading does the most harm, since it sends every next step in the wrong direction."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To keep track of a robot on two wheels from its encoders:

    1. Turn the ticks of each wheel into meters: the ticks times the meters per tick.
    2. The middle of the robot moved the average of the two distances. The robot turned by the right one minus the left one, divided by the distance between the wheels: positive for a turn to the left.
    3. Move the pose: x by the distance times cos θ and y by the distance times sin θ, with the heading at the start of the step. Then add the turn to θ.
    4. Repeat from the new pose for every reading. The errors come along: each pose builds on the one before.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A robot starts at the origin, facing along the x axis. In its first step, the left wheel counts 300 ticks and the right one 260, and in the second step, both count 200. The cell does steps 1 and 2 of the recipe for the first step. That step moved the middle 0.28 m along the x axis, since the heading was 0 at its start, and turned the robot by `_turn`. Then the cell moves the pose 0.2 m in that new direction: step 3 for the second step. Run the cell.
    """)
    return


@app.cell
def example_odometry():
    import numpy as np

    _left = 300 * 0.001
    _right = 260 * 0.001
    _distance = (_left + _right) / 2
    _turn = (_right - _left) / 0.2
    print(round(_distance, 3), round(_turn, 3))

    _x = 0.28 + 0.2 * np.cos(_turn)
    _y = 0.0 + 0.2 * np.sin(_turn)
    print(round(_x, 3), round(_y, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The first step moved the middle 0.28 m and turned the robot 0.2 radians to the right, since the left wheel went further. The second step goes 0.2 m in that new direction, a little to the right of the x axis, to (0.476, −0.04). After two steps, the robot thinks it is there, and every next step starts from that pose.

    Below, the robot drives straight ahead by its odometry: both encoders count the same ticks. But its right wheel is 1% smaller than the program thinks. The slider sets how many meters it drives, from 1 to 10. The dashed line is where the odometry says the robot went, the solid line is the true path, and the purple line is the error between their ends. Move the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_meters_cell():
    explore_meters = L.explore("meters", "meters driven", lambda m: C.drive_frame(m, L.lang), start=5,
                               values=list(C.METERS), role="",
                               task="Find the first distance at which the robot is more than 1 m off.")
    explore_meters
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At 7 m, the robot is 1.22 m off, after a turn of 20° that the odometry never saw. Compare 5 and 10 m: 0.62 and 2.48 m. Twice the distance gives about four times the error, since the heading error grows with every meter, and every meter goes in a direction that is a little further off. A wheel that is 1% off is not unusual: a worn tire or a little less air in it does it.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_odometry():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. From ticks to a step

        `odometry_step(pose, left_ticks, right_ticks)` gets the `pose` of the robot as `(x, y, heading)` and the ticks of its two wheels in one step, and should give the pose after that step. `METERS_PER_TICK` is 0.001 m, and `WIDTH`, the distance between the wheels, 0.2 m. `left` and `right` are already there, in meters, and the last lines move `x`, `y` and `heading` with `np.cos` and `np.sin`. Replace the two `...`: `distance`, how far the middle of the robot went, and `turn`, how far it turned in radians, positive to the left. The check calls `odometry_step((0.0, 0.0, 0.0), 100, 120)` and tries six other poses and ticks. The picture drives a square of 1 m with your function, 84 steps in a row.
        """),
        L.task("Fill in the two `...`, so `odometry_step` turns the ticks of one step into the new pose."),
    ])
    return


@app.cell(hide_code=True)
def exercise_odometry():
    box_odometry = L.code_box("odometry", lines=12)
    box_odometry
    return (box_odometry,)


@app.cell(hide_code=True)
def check_odometry(box_odometry):
    result_odometry = L.check("odometry", box_odometry.value)
    result_odometry
    return (result_odometry,)


@app.cell(hide_code=True)
def hints_odometry():
    L.hints(
        "odometry",
        [
            "Steps 1 and 2 of the recipe. If the left wheel rolled 0.1 m and the right one 0.12 m, how far did the point halfway between them go?",
            "`distance` is the average of `left` and `right`. `turn` is the right wheel minus the left one, divided by the distance between the two wheels.",
            "`distance = (left + right) / 2` and `turn = (right - left) / ___`",
        ],
        why="`(left + right) / 2` is how far the middle of the robot went, and `(right - left) / WIDTH` how far it turned: for 100 and 120 ticks, 0.11 m and (0.12 − 0.1) / 0.2 = 0.1 radians. The right wheel comes first, so a right wheel that went further gives a positive turn: to the left.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_track():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Add up the whole drive

        `track(ticks)` gets a list with one pair `(left_ticks, right_ticks)` for every step of a drive, and should give every pose: the start `(0.0, 0.0, 0.0)` first, then one pose after each step. The course's `odometry_step` is already there. Replace the two `...`: the new `pose` after each step, built on the pose before, and what `poses.append` adds to `poses`. The check calls `track([(1000, 1000), (-157, 157), (1000, 1000)])`: 1 m straight ahead, a quarter turn on the spot and 1 m on. It tries six other drives, among them an empty one. The picture runs your `track` on a lap of 82 steps.
        """),
        L.task("Fill in the two `...`, so `track` gives every pose of the drive."),
    ])
    return


@app.cell(hide_code=True)
def exercise_track():
    box_track = L.code_box("track", lines=8)
    box_track
    return (box_track,)


@app.cell(hide_code=True)
def check_track(box_track):
    result_track = L.check("track", box_track.value)
    result_track
    return (result_track,)


@app.cell(hide_code=True)
def hints_track():
    L.hints(
        "track",
        [
            "Step 4 of the recipe. Which pose does each step start from: the start, or the pose the step before gave?",
            "Call `odometry_step` with the current `pose` and the ticks of this step, and keep the result in `pose`. Then append that new pose to `poses`.",
            "`pose = odometry_step(pose, left_ticks, right_ticks)` and `poses.append(___)`",
        ],
        why="`pose = odometry_step(pose, left_ticks, right_ticks)` builds each pose on the one before, and `poses.append(pose)` keeps it. That is dead reckoning: 1 m straight ahead to (1, 0), a quarter turn of 0.314 / 0.2 = 1.57 radians, and 1 m along the y axis to (1, 1). An error in one step stays in all the poses after it.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_errors():
    mo.md(r"""
    ### Exercise 3. Where does the error come from?

    Nine things that go wrong for a robot that keeps track of itself with odometry. Give each the way it makes the estimate go wrong. Ask about each: is the error there on every meter in the same way, does it come by chance, or do the wheels not turn at all?
    """)
    return


@app.cell(hide_code=True)
def exercise_errors():
    sort_errors = L.sort("errors")
    sort_errors
    return (sort_errors,)


@app.cell(hide_code=True)
def check_errors(sort_errors):
    result_errors = L.check("errors", sort_errors)
    result_errors
    return (result_errors,)


@app.cell(hide_code=True)
def hints_errors():
    L.hints(
        "errors",
        [
            "For each cause, ask: is it there on every meter of every drive, or now and then? And do the wheels turn while the robot moves?",
            "A number in the program that differs from the real robot gives the same error on every meter. Slip and bumps come now and then. When the wheels stand still while the robot moves, the encoders count nothing.",
            "Worn tire, wrong width and new encoder give the same error on every drive. Which three causes move the robot while its wheels ___?",
        ],
        why="**Same error every drive:** worn tire, wrong width, new encoder. **By chance:** wet tile, door sill, gravel. **Encoders count nothing:** carried, pushed, conveyor belt. You can measure the same error once, for example by driving a square and looking where the robot ends, and correct it in the program. Errors by chance and moves the wheels do not see need a sensor that looks at the world.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fix():
    mo.md(r"""
    ### Exercise 4. Stay on track
    """)
    return


@app.cell(hide_code=True)
def choice_fix_cell():
    choice_fix = L.choice(
        "fix",
        question="A warehouse robot drives around a warehouse all day by odometry, and after an hour it is a meter off. What helps most?",
        options={
            "right": "Check the pose now and then against markers it sees",
            "finer": "An encoder with ten times as many ticks per turn, so every millimeter counts",
            "slow": "Drive more slowly",
        },
        correct="right",
        why={
            "right": "The errors of odometry pile up and never shrink by themselves. A sensor that sees the world, such as a camera that reads codes on the floor or a laser that sees the walls, tells the robot where it really is, and from there odometry goes on with a small error. Many warehouse robots drive over codes on the floor for this.",
            "finer": "More ticks make each step a little more exact, but a worn tire or a slip stays the same: does a finer count notice that a wheel is smaller than the program thinks?",
            "slow": "Driving slowly cuts slip a little, but a wheel that is 1% smaller still turns the robot on every meter: does the error ever shrink?",
        },
    )
    choice_fix
    return (choice_fix,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Counting wheel turns to measure a distance is old. Near the end of the first century BC, the Roman architect Vitruvius described a hodometer: a wheel of a cart turned a set of gears, and after every mile a small stone fell into a bronze vessel; at the end of the trip, you counted the stones. At sea, sailors kept track of their ship by dead reckoning, with a compass for the heading and an estimate of the speed. In 1578, the English writer William Bourne described the log and line: a piece of wood on a long line, thrown overboard, and how fast the line ran out gave the speed of the ship. In robotics, Johann Borenstein and Liqiang Feng measured the errors of odometry on mobile robots in 1995 with a test they called UMBmark: drive a square of 4 m, clockwise and counterclockwise, and see where the robot ends. They split the errors into those that are the same on every drive, such as unequal wheels, and those that come by chance, such as slip. Odometry went to Mars too: from January 2004, the rovers Spirit and Opportunity checked their wheel odometry with visual odometry, a camera that follows the ground, where their wheels slipped on rocks and steep slopes.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en), you moved the pose of a robot forward with the speeds of its two wheels. In this lesson you did the same with the ticks its encoders count: you turned the ticks of one step into a new pose, added up a whole drive by dead reckoning, and saw how a small error in the heading grows into a large error in the position. The domain *Robotics and embodied AI* builds on this: the next lesson, *Gyro plus gravity: a complementary filter*, combines two sensors that each go wrong in their own way, for an estimate that stays steady.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_fix, result_errors, result_odometry, result_track):
    L.wrap_up(result_odometry, result_track, result_errors, choice_fix)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
