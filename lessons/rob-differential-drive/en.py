# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-differential-drive. Route: course/route/lessen/robotica.yaml. Checks, the robot, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-differential-drive", "en")
    C = L.checks   # the robot with two wheels, the stops of the slider, the course's speeds and step


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en) and [Change one small step at a time: differential equations](/course/open/math-euler-steps?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_vacuum():
    quick_vacuum = L.choice(
        "quick-vacuum",
        question="How many degrees of freedom does a robot vacuum have on a flat floor?",
        options={
            "right": "Three",
            "two": "Two, one for each wheel motor, since every motor adds one way to move",
            "six": "Six",
        },
        correct="right",
        why={
            "right": "x and y for where it is, and one angle for the direction it faces: three numbers, with just two wheel motors.",
            "two": "Count the numbers you need, not the motors: how many numbers say where a body on a flat floor is? See [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en).",
            "six": "Six is for a body free in the air or in water: does a robot vacuum leave the floor? See [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en).",
        },
    )
    quick_vacuum
    return (quick_vacuum,)


@app.cell(hide_code=True)
def quick_check_tank():
    quick_tank = L.choice(
        "quick-tank",
        question="A tank holds 10 liters of water and loses 2 liters per minute. You take one Euler step with a time step of 0.5 minutes. How much water is left after that step?",
        options={
            "right": "9 liters",
            "minute": "8 liters, since the tank loses 2 liters in every minute",
            "half": "9.5 liters",
        },
        correct="right",
        why={
            "right": "An Euler step adds the rate of change times the time step: 10 + (−2) · 0.5 = 9 liters.",
            "minute": "That is a step of a whole minute: how long is one step here? See [Change one small step at a time: differential equations](/course/open/math-euler-steps?lang=en).",
            "half": "Then the tank would lose 0.5 liters in the step: what do you multiply by the time step? See [Change one small step at a time: differential equations](/course/open/math-euler-steps?lang=en).",
        },
    )
    quick_tank
    return (quick_tank,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en), a robot vacuum had three degrees of freedom on the floor and just two wheel motors. In [Change one small step at a time: differential equations](/course/open/math-euler-steps?lang=en), an Euler step moved a quantity forward by its rate of change. This lesson puts the two together. A robot with two driven wheels steers by turning them at different speeds. From the two speeds you work out how fast the robot drives and how fast it turns, and with Euler steps where it goes: a straight line, a circle or a turn on the spot. Robot vacuums, warehouse robots and power wheelchairs drive this way, and the next lessons build on it to let a robot keep track of where it is and steer to a goal.

    **An everyday example.** An excavator on two tracks has no steering wheel. To turn left, the driver lets the right track run faster than the left one, and to turn on the spot, the two tracks run in opposite directions. A power wheelchair steers the same way, with two large wheels that each have their own motor.
    """)
    return


@app.cell(hide_code=True)
def predict_circle():
    guess_circle = L.guess(
        "circle",
        question="A robot has its two wheels 0.2 m apart. Its left wheel turns at 0.1 m/s and its right wheel at 0.3 m/s, and both keep those speeds. Which path does the robot drive?",
        options={
            "right": "A circle, over and over",
            "spiral": "A spiral that winds inward, closer to the center with every round",
            "line": "A straight line, a little to the left",
        },
        reveal="**A circle, over and over.** The robot drives at the average of its two wheels, (0.1 + 0.3) / 2 = 0.2 m/s, and turns at their difference divided by the distance between them, (0.3 − 0.1) / 0.2 = 1 radian per second. Both numbers stay the same, so the robot keeps turning equally fast: a circle with a radius of 0.2 / 1 = 0.2 m, once around in 2π / 1 ≈ 6.3 seconds. The right wheel is faster, so the circle goes to the left.",
    )
    guess_circle
    return (guess_circle,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        A robot with a **differential drive** has two wheels on one axle, each with its own motor, and one or two small free wheels that only keep it from tipping over. The robot steers by turning its two wheels at different speeds. Call the speed of the left wheel l and of the right wheel r, in meters per second, and the distance between the wheels W. The middle of the robot then drives at the average of the two speeds, and the robot turns at their difference divided by W:

        ```
        v = (l + r) / 2
        ω = (r − l) / W
        ```

        v is in meters per second, and ω, the Greek letter omega, in radians per second. When the right wheel is faster, ω is positive and the robot turns left, counterclockwise: the same way angles go in the coordinates of the plane. This is the **kinematics** of the robot: how the speeds of its wheels become its motion, without the forces behind it.

        Where the robot is takes three numbers, its three degrees of freedom on the floor: the x and y of its middle, and its **heading** θ, the direction it faces, as an angle in radians from the x axis. Together, those three numbers are its **pose** (x, y, θ). The pose changes over time: x and y change at the speed v in the direction θ, and θ changes at the speed ω. An Euler step with a time step dt moves the pose forward:

        ```
        x = x + v · cos θ · dt
        y = y + v · sin θ · dt
        θ = θ + ω · dt
        ```

        Each step uses the heading at the start of the step, as every Euler step uses the rate of change at its start. With fixed wheel speeds, v and ω stay the same. Equal speeds give ω = 0: a straight line. Equal speeds in opposite directions give v = 0: a turn on the spot. Any other pair drives a circle with a radius of v / ω. Below, the robot from above with its left wheel at 0.1 and its right wheel at 0.3 m/s, and three paths of ten seconds, each from its own start.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        The circle has a radius of 0.2 m, with its center 0.2 m to the left of the middle of the robot. The spiral is what changing speeds do: the left wheel stays at 0.3 m/s while the right wheel speeds up from 0.05 to 0.3 m/s, ω shrinks to 0, and the circle opens up until the robot drives straight. A few pairs of wheel speeds, with W = 0.2 m:

        | Left | Right | v (m/s) | ω (rad/s) | Path |
        |---|---|---|---|---|
        | 0.2 | 0.2 | 0.2 | 0 | straight ahead |
        | 0.1 | 0.3 | 0.2 | 1 | circle to the left, radius 0.2 m |
        | 0.3 | 0.1 | 0.2 | −1 | circle to the right, radius 0.2 m |
        | −0.2 | 0.2 | 0 | 2 | on the spot, to the left |

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **differential drive** | a way to drive a robot with two wheels on one axle, each with its own motor: equal speeds drive straight, different speeds turn | `speeds(left, right)` |
        | **kinematics** | how the speeds of the wheels or the joints of a robot become its motion, without the forces behind it | `v`, `omega` |
        | **heading** | the direction a robot faces, as an angle in radians from the x axis; a turn to the left is positive | `heading` |
        | **pose** | where a robot is and which way it faces: on a floor, the x and y of its middle and its heading | `(x, y, heading)` |
        | v, ω | how fast the middle of the robot drives, in m/s, and how fast it turns, in radians per second | `v`, `omega` |
        | W | the distance between the two wheels, in meters | `WIDTH` |
        """),
        L.watch_out("The formulas assume that the wheels roll without slipping. On a thick rug, a wet floor or a slope, a wheel slips a little, and the real robot drifts away from the path you computed. A robot that only counts on its wheels slowly loses track of where it is."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To follow a robot with two driven wheels:

    1. The middle of the robot drives at the average of the two wheel speeds: that is v.
    2. The robot turns at the difference, the right wheel minus the left one, divided by the distance between the wheels: that is ω, positive for a turn to the left.
    3. Move the pose one Euler step of dt seconds: x by v · cos θ · dt, y by v · sin θ · dt, and θ by ω · dt.
    4. Repeat step 3 for as long as the robot drives. With fixed speeds, the path is a circle with a radius of v / ω, or a straight line when ω is 0.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The robot of the guess: wheels 0.2 m apart, the left one at 0.1 m/s and the right one at 0.3 m/s. The cell does steps 1 and 2 of the recipe, and then works out the radius of the circle and how many seconds one round takes. Run the cell.
    """)
    return


@app.cell
def example_drive():
    import numpy as np

    _left = 0.1
    _right = 0.3
    _width = 0.2

    _v = (_left + _right) / 2
    _omega = (_right - _left) / _width
    print(round(_v, 3), round(_omega, 3))

    _radius = _v / _omega
    print(round(_radius, 3), round(2 * np.pi / _omega, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The robot drives 0.2 m/s and turns 1 radian per second: a circle with a radius of 0.2 m, once around in 6.28 seconds, since a full turn is 2π radians.

    Below, the left wheel stays at 0.2 m/s, and the slider sets the speed of the right wheel, from −0.2 to 0.4 m/s. The panel shows the path the robot drives in eight seconds, from the origin, facing up. The open dot is the start, and the robot stands at the end of its path. Move the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_right_cell():
    explore_right = L.explore("right", "right wheel (m/s)", lambda r: C.right_frame(r, L.lang), start=0.3,
                              values=list(C.RIGHTS), role="",
                              task="Find the speed at which the robot drives straight, and the speed at which it turns on the spot.")
    explore_right
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At 0.2 m/s, both wheels turn equally fast, and the robot drives straight ahead: 1.6 m in eight seconds. At −0.2 m/s, the right wheel turns backward as fast as the left one turns forward: v = 0, and the robot turns on the spot. At 0 m/s, the right wheel stands still, and the robot circles around it. The more the two speeds differ, the smaller the circle, and whichever wheel is faster sets the side: a faster right wheel turns the robot to the left.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_speeds():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How fast does it drive and turn?

        `speeds(left, right)` gets the speeds of the left and the right wheel in m/s, and should give how fast the robot drives and how fast it turns. The distance between the wheels is `WIDTH`, 0.2 m. Replace the two `...`: `v`, the speed of the middle of the robot, and `omega`, how fast it turns in radians per second, positive to the left. The check calls `speeds(0.1, 0.3)`, the robot of the guess, and tries six other pairs, among them two equal speeds and two opposite ones. The picture drives your `v` and `omega` for six seconds, for three pairs of wheel speeds.
        """),
        L.task("Fill in the two `...`, so `speeds` gives how fast the robot drives and how fast it turns."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speeds():
    box_speeds = L.code_box("speeds", lines=6)
    box_speeds
    return (box_speeds,)


@app.cell(hide_code=True)
def check_speeds(box_speeds):
    result_speeds = L.check("speeds", box_speeds.value)
    result_speeds
    return (result_speeds,)


@app.cell(hide_code=True)
def hints_speeds():
    L.hints(
        "speeds",
        [
            "Steps 1 and 2 of the recipe. If one wheel drives 0.1 m/s and the other 0.3 m/s, how fast does the point halfway between them go?",
            "`v` is the average of `left` and `right`. `omega` is the right wheel minus the left one, divided by the distance between the two.",
            "`v = (left + right) / 2` and `omega = (right - left) / ___`",
        ],
        why="`(left + right) / 2` is the speed of the middle of the robot, halfway between the wheels, and `(right - left) / WIDTH` is how fast it turns: for 0.1 and 0.3 m/s, 0.2 m/s and (0.3 − 0.1) / 0.2 = 1 radian per second. The right wheel comes first, so a faster right wheel gives a positive turn: to the left.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_step():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. One step at a time

        `step(pose, left, right)` gets the `pose` of the robot as `(x, y, heading)` and the speeds of its two wheels, and should give the pose `DT` seconds later, with `DT` 0.1 s. `v` and `omega` are already there, worked out from `left`, `right` and `WIDTH` as in exercise 1. Replace the three `...`: how far `x`, `y` and `heading` change in one Euler step, with `np.cos` and `np.sin` of the heading. The check calls `step((0.0, 0.0, np.pi / 2), 0.1, 0.3)`, the robot at the origin facing up, and tries six other poses and speeds. The picture takes sixty of your steps, six seconds, for three pairs of wheel speeds.
        """),
        L.task("Fill in the three `...`, so `step` moves the pose of the robot one Euler step forward."),
    ])
    return


@app.cell(hide_code=True)
def exercise_step():
    box_step = L.code_box("step", lines=13)
    box_step
    return (box_step,)


@app.cell(hide_code=True)
def check_step(box_step):
    result_step = L.check("step", box_step.value)
    result_step
    return (result_step,)


@app.cell(hide_code=True)
def hints_step():
    L.hints(
        "step",
        [
            "Step 3 of the recipe. In one step of `DT` seconds at the speed `v`, how far does the robot get, and in which direction?",
            "The robot moves `v * DT` meters in the direction `heading`: `np.cos(heading)` of that goes to `x`, and `np.sin(heading)` to `y`. The heading turns by `omega * DT`.",
            "`x = x + v * np.cos(heading) * DT`, `y = y + v * np.sin(heading) * DT` and `heading = heading + ___`",
        ],
        why="`v * np.cos(heading) * DT` and `v * np.sin(heading) * DT` move the robot `v * DT` meters in the direction it faces, and `omega * DT` turns it. Facing up, at a heading of π / 2, the cosine is 0 and the sine 1: at 0.2 m/s, the robot moves 0.02 m up and turns 0.1 radians to the left.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_paths():
    mo.md(r"""
    ### Exercise 3. Which path?

    Nine moments in the life of a robot vacuum, each with the speeds of its two wheels in m/s and its wheels 0.2 m apart. Give each pair the path the robot drives while it keeps those speeds. Ask about each: are the two speeds equal, equal with opposite signs, or neither?
    """)
    return


@app.cell(hide_code=True)
def exercise_paths():
    sort_paths = L.sort("paths")
    sort_paths
    return (sort_paths,)


@app.cell(hide_code=True)
def check_paths(sort_paths):
    result_paths = L.check("paths", sort_paths)
    result_paths
    return (result_paths,)


@app.cell(hide_code=True)
def hints_paths():
    L.hints(
        "paths",
        [
            "Work out v and ω for each pair, or look at the two speeds: are they the same, the same with opposite signs, or neither?",
            "Equal speeds give ω = 0: the robot does not turn. Opposite speeds give v = 0: the robot does not drive. Every other pair drives and turns at once.",
            "Left 0.3 and right 0.3, left −0.2 and right −0.2, and left 0.05 and right 0.05 drive a straight line. Which three pairs have an average of ___?",
        ],
        why="**Straight line:** left 0.3, right 0.3; left −0.2, right −0.2; left 0.05, right 0.05. **Turn on the spot:** left −0.2, right 0.2; left 0.3, right −0.3; left −0.1, right 0.1. **Circle:** left 0.1, right 0.3; left 0.3, right 0.1; left 0, right 0.2. Equal speeds give ω = 0, backward and slow ones too, and opposite speeds give v = 0. With one wheel standing still, the robot drives a circle around that wheel, with a radius of half the distance between the wheels: 0.1 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sideways():
    mo.md(r"""
    ### Exercise 4. Sideways
    """)
    return


@app.cell(hide_code=True)
def choice_sideways_cell():
    choice_sideways = L.choice(
        "sideways",
        question="A robot vacuum has to end up 30 cm to its left, facing the same way as now. How does it get there?",
        options={
            "right": "Turn left on the spot, drive 30 cm, turn back right",
            "slide": "Slide 30 cm sideways in one go, since a robot on a floor has three degrees of freedom",
            "cannot": "It cannot get there with two wheels",
        },
        correct="right",
        why={
            "right": "The two wheels can only drive the robot forward or backward along its heading, and turn it. To get sideways, it turns a quarter turn on the spot, drives 30 cm and turns back. Every pose on the floor can be reached, just not in every direction at once: at each moment, the robot can move in only two ways.",
            "slide": "Three degrees of freedom say where the robot can end up, not in which direction it can move at each moment: can a wheel roll sideways?",
            "cannot": "Every pose on the floor can be reached by turning and driving: what if the robot turns first?",
        },
    )
    choice_sideways
    return (choice_sideways,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Steering with two tracks or two wheels at different speeds is old: tracked tractors, tanks and excavators have steered this way for more than a hundred years, and power wheelchairs do the same with two wheels. In robotics, the formulas of this lesson are a common first model of a mobile robot on wheels. In 2002, iRobot brought out the Roomba, a robot vacuum on two driven wheels with a differential drive. Robot vacuums, warehouse robots and many research robots still drive this way: two motors, two wheels and a free wheel are cheap, and they let the robot turn on the spot.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en), a robot vacuum had three degrees of freedom and two wheel motors, and in [Change one small step at a time: differential equations](/course/open/math-euler-steps?lang=en), an Euler step moved a quantity forward by its rate of change. In this lesson you turned two wheel speeds into how fast a robot drives and turns, moved its pose forward one Euler step at a time, and predicted its path: a straight line, a circle or a turn on the spot. The domain *Robotics and embodied AI* builds on this: the next lesson, *Where am I? Odometry and dead reckoning*, takes the same steps with the wheel speeds a robot measures, to keep track of where it is.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_sideways, result_paths, result_speeds, result_step):
    L.wrap_up(result_speeds, result_step, result_paths, choice_sideways)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
