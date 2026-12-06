# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-sensors. Route: course/route/lessen/robotica.yaml. Checks, the room, the scans, the figures and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-sensors", "en")
    C = L.checks   # the room and its lidar scans, the gyroscope, the figures, the course's ticks_to_meters and scan_to_points


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Arms, wheels, legs and wings: kinds of robots](/course/open/rob-kinds-of-robots?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_plan():
    quick_plan = L.choice(
        "quick-plan",
        question="A gripper of silicone sits on a fixed base and picks strawberries. Asked in the order of the recipe, which body plan does it get?",
        options={
            "right": "A soft robot",
            "arm": "A robot arm, since its base stays in one place and never moves around",
            "wheels": "A robot on wheels or tracks",
        },
        correct="right",
        why={
            "right": "The first question of the recipe is about the material, and silicone bends all over. Soft comes before the question about the base.",
            "arm": "Its base does stay in one place, but which question does the recipe ask first? See [Arms, wheels, legs and wings: kinds of robots](/course/open/rob-kinds-of-robots?lang=en).",
            "wheels": "It does not move itself around at all: which question does the recipe ask first? See [Arms, wheels, legs and wings: kinds of robots](/course/open/rob-kinds-of-robots?lang=en).",
        },
    )
    quick_plan
    return (quick_plan,)


@app.cell(hide_code=True)
def quick_check_dict():
    quick_dict = L.choice(
        "quick-dict",
        question='`dog = {"material": "hard", "base": "moving", "rotors": 0, "legs": 4, "wheels": 0}`. What does `dog["legs"] > 0` give?',
        options={
            "right": "`True`",
            "four": "`4`",
            "false": "`False`, since the dog has no wheels to drive on",
        },
        correct="right",
        why={
            "right": '`dog["legs"]` is 4, and 4 > 0 is `True`: the dog is a legged robot.',
            "four": '`dog["legs"]` alone gives 4. What does the comparison `> 0` turn that 4 into? See [Arms, wheels, legs and wings: kinds of robots](/course/open/rob-kinds-of-robots?lang=en).',
            "false": 'The comparison asks about the key `"legs"`, not about `"wheels"`: what is stored under `"legs"`? See [Arms, wheels, legs and wings: kinds of robots](/course/open/rob-kinds-of-robots?lang=en).',
        },
    )
    quick_dict
    return (quick_dict,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    The robots of [Arms, wheels, legs and wings: kinds of robots](/course/open/rob-kinds-of-robots?lang=en) were bodies. A body alone does nothing useful: a robot has to know how far it drove, which way it faces and what is in front of it. The line follower had two light sensors. A robot vacuum carries many more: switches in its bumper, sensors that look down for the edge of a stair, counters on its wheels, a gyroscope, and on many models a spinning laser on top. Each sensor gives numbers, and each kind of number has to be turned into something the robot can use, such as meters, degrees or points in a room. In this lesson you sort sensors into those that measure the robot itself and those that measure the world, turn the ticks of a wheel encoder into meters, turn a lidar scan into a point cloud, and read the gyroscope of an IMU.

    **An everyday example.** A phone knows how you hold it from a tiny accelerometer inside: turn it on its side, and the screen turns along with it.
    """)
    return


@app.cell(hide_code=True)
def predict_glass():
    guess_glass = L.guess(
        "glass",
        question="A robot with a lidar drives toward a closed glass door. What does the lidar measure, most of the time, in the direction of the door?",
        options={
            "right": "What is behind the glass, or nothing",
            "door": "The distance to the door, the same as for a wall",
            "error": "An error: a lidar notices when its light goes through glass, and reports it",
        },
        reveal="**What is behind the glass, or nothing.** Most of the laser light goes straight through clear glass, so the lidar measures the distance to whatever is behind the door, or gets no light back at all. For the robot, the door is not there. Only a ray that hits the glass head on sometimes bounces back. Robots in buildings with a lot of glass often carry an ultrasonic sensor as well: sound bounces off glass.",
    )
    guess_glass
    return (guess_glass,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        A sensor turns something in the physical world into a number. Robot sensors come in two kinds. A **proprioceptive sensor** measures the robot itself: how far its wheels turned, how fast it turns, the angle of each joint, how much charge its battery has left. An **exteroceptive sensor** measures the world around it: how far away the wall is, what is in front of the robot, where on Earth it is.

        A **wheel encoder** sits on the axle of a wheel and counts ticks: with 360 ticks per turn, one tick is one degree of the wheel. One turn rolls the robot once around the wheel, 2 · π · r, so ticks / 360 · 2 · π · r is how far it rolled. Turning backward counts the ticks down.

        An **IMU** (inertial measurement unit) holds a gyroscope and an accelerometer. The gyroscope measures how fast the robot turns, in degrees per second. The accelerometer measures how the robot speeds up, slows down and tilts, in m/s², and it feels gravity too: that is how a robot knows which way is down.

        A **lidar** sends out a pulse of laser light, times how long the light takes to come back, and turns that time into a distance. It spins around, so one turn gives a distance at every angle: a scan. In the robot's own frame, with x straight ahead and y to the left, a ray at angle a with distance d ends at x = d · cos a and y = d · sin a. All those points together are a **point cloud**: here flat, one x and y per ray. A lidar with many beams above each other gives a cloud in 3D, with a z for each point as well.

        A **radar** does the same with radio waves. It sees coarser than lidar, it keeps working in fog, rain and the dark, and it measures how fast something comes closer as well. A camera gives a grid of pixels, many numbers at once, and what they show takes a model to work out. GPS gives a place on Earth to within a few meters outdoors, and does not work indoors.
        """),
        mo.Html(C.sensors_html(L.lang)),
        mo.md(r"""
        | Sensor | Measures | Gives |
        |---|---|---|
        | wheel encoder | the robot itself | ticks, whole numbers that count up or down |
        | IMU | the robot itself | how fast it turns, in °/s, and how it speeds up, in m/s² |
        | lidar | the world | a distance in m at each angle, many times a second |
        | radar | the world | distances and speeds, coarser, through fog and rain |
        | camera | the world | a grid of pixels, 30 or more pictures a second |
        | GPS | the world | a place on Earth, to within a few meters, outdoors |

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **proprioceptive sensor** | a sensor that measures the robot itself, such as a wheel encoder or a gyroscope | |
        | **exteroceptive sensor** | a sensor that measures the world around the robot, such as a lidar or a camera | |
        | **wheel encoder** | a sensor on the axle of a wheel that counts how far the wheel turned, in ticks | `TICKS_PER_TURN` |
        | **IMU** | inertial measurement unit: a gyroscope and an accelerometer in one, for turning and speeding up | |
        | **lidar** | a sensor that spins a laser around and measures the distance at each angle from the time the light takes | `DISTANCES` |
        | **radar** | a sensor that measures distances and speeds with radio waves, coarser than lidar, and through fog | |
        | **point cloud** | the points a scan hits, as an array with one row (x, y) per point, or (x, y, z) in 3D | `np.array([x, y]).T` |
        """),
        L.watch_out("The word encoder means two things in this course. Here it is a sensor on a wheel that counts ticks. In the lessons about neural networks, an encoder is the part of a network that turns its input into numbers. The two have nothing to do with each other."),
        mo.md(r"""
        Sensors give readings over time. The gyroscope below gives 10 readings a second while the robot stands still, turns for one second and stands still again. Each reading is a speed of turning, in degrees per second.
        """),
        mo.Html(C.gyro_html(L.lang)),
        mo.md(r"""
        A reading times 0.1 s is how far the robot turned in that tenth of a second, and those pieces add up to the whole turn: here 89.98°, a quarter turn. The small wiggles are noise, which every sensor has, and the sum adds up the noise too.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To turn the readings of a sensor into something a robot can use:

    1. Find out what the sensor measures, and in which unit: ticks, degrees per second, meters at an angle.
    2. Turn the readings into the unit you need: ticks / 360 gives turns, and turns · 2 · π · r gives meters.
    3. For a distance d at an angle a, take x = d · cos a and y = d · sin a, in the robot's own frame.
    4. With NumPy arrays, do step 2 or 3 for all readings at once.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A wheel with a radius of 5 cm, an encoder with 360 ticks per turn, and 180 ticks counted. Then a single lidar ray at angle π / 2, straight to the left, that hit something 2 m away. The cell does step 2 of the recipe for the ticks and step 3 for the ray, and rounds to three decimals. Run the cell.
    """)
    return


@app.cell
def example_sensors():
    import numpy as np

    _ticks_per_turn = 360
    _radius = 0.05
    _ticks = 180
    _turns = _ticks / _ticks_per_turn
    print(round(_turns * 2 * np.pi * _radius, 3))

    _angle = np.pi / 2
    _distance = 2.0
    print(round(_distance * np.cos(_angle), 3), round(_distance * np.sin(_angle), 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    180 ticks are half a turn, and half of 31.4 cm is 0.157 m. The ray to the left lands at x = 0.0 and y = 2.0: the cosine of π / 2 is 0, so nothing ahead, and the sine is 1, so the whole 2 m to the left. Without the rounding, x would be a tiny number such as 1.2e-16 instead of 0: π / 2 is not exact in a computer.

    The picture below is a room seen from above, with the robot near its middle, facing right. Its lidar sends out rays at equal angles all the way around, and each ray ends where it hits a wall or the cabinet. Between two rays the lidar sees nothing. Move the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_rays_cell():
    explore_rays = L.explore("rays", "degrees between two rays", lambda s: C.rays_frame(s, L.lang), start=10,
                             values=list(C.STEPS), role="",
                             task="Find the largest number of degrees between two rays at which the lidar still sees the leg of the table.")
    explore_rays
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    With 10° between two rays, 36 rays, the table leg of 5 cm is invisible: at 1.3 m from the robot, the rays are 23 cm apart. At 5° they are still 11.5 cm apart. Only from 2° on do rays hit the leg. A robot that plans its path from this scan would drive straight into it. Real lidars send a ray every degree or less, many times a second, and a thin leg or a cable on the floor can still slip between them.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_kinds():
    mo.md(r"""
    ## Your turn

    ### Exercise 1. Ten sensors

    Put each sensor in one of the two groups. Ask about each: does it measure a part of the robot, or something outside it?
    """)
    return


@app.cell(hide_code=True)
def exercise_kinds():
    sort_kinds = L.sort("kinds")
    sort_kinds
    return (sort_kinds,)


@app.cell(hide_code=True)
def check_kinds(sort_kinds):
    result_kinds = L.check("kinds", sort_kinds)
    result_kinds
    return (result_kinds,)


@app.cell(hide_code=True)
def hints_kinds():
    L.hints(
        "kinds",
        [
            "For each sensor, ask what would change its reading: the robot moving its own parts, or something in the world around it?",
            "The wheel encoder, the joint angle sensor and the battery meter measure parts of the robot. The gyroscope and the accelerometer feel how the robot itself turns and speeds up.",
            "Five measure the robot itself. Of the other five, which one closes a switch only when the robot drives into something, and where do the signals of GPS come from?",
        ],
        why="**Proprioceptive:** the wheel encoder, the gyroscope, the accelerometer, the joint angle sensor, the battery meter. **Exteroceptive:** the lidar, the camera, the bump sensor, the GPS receiver, the light sensor. The bump sensor and the light sensor sit on the robot, but what they measure is outside it.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ticks():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Ticks to meters

        `ticks_to_meters(ticks)` gets a number of ticks of a wheel encoder and should give how far the wheel rolled, in meters. The box knows `TICKS_PER_TURN`, 360, and `RADIUS`, the radius of the wheel, 0.05 m. Replace the two `...`: `turns`, how many turns of the wheel the ticks are, and how far one turn rolls the robot. The check calls `ticks_to_meters(720)`, and tries six other counts, among them 0 and a negative count, for a wheel that turned backward. The picture draws your function from 0 to 1800 ticks.
        """),
        L.task("Fill in the two `...`, so `ticks_to_meters` turns ticks into turns and turns into meters."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ticks():
    box_ticks = L.code_box("ticks", lines=7)
    box_ticks
    return (box_ticks,)


@app.cell(hide_code=True)
def check_ticks(box_ticks):
    result_ticks = L.check("ticks", box_ticks.value)
    result_ticks
    return (result_ticks,)


@app.cell(hide_code=True)
def hints_ticks():
    L.hints(
        "ticks",
        [
            "Step 2 of the recipe: how many turns are 720 ticks, with 360 ticks per turn? And how far does a wheel roll in one turn?",
            "Divide the ticks by `TICKS_PER_TURN` for the turns. One turn rolls the robot once around the wheel: 2 · π · `RADIUS`.",
            "`turns = ticks / TICKS_PER_TURN` and then `return turns * 2 * np.pi * ___`",
        ],
        why="`ticks / TICKS_PER_TURN` counts turns, and `turns * 2 * np.pi * RADIUS` multiplies them by the distance of one turn, 0.314 m. For 720 ticks that is 2 turns, 0.628 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_points():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A scan as a point cloud

        `scan_to_points(angles, distances)` gets a lidar scan as two arrays, one angle in radians and one distance in meters per ray, and should give the point cloud: an array with one row (x, y) per ray. Replace the three `...`: `x` and `y` for all rays at once, and the array to give back, with one row per ray. The check calls `scan_to_points(np.array([0.0, np.pi / 2, np.pi]), np.array([2.0, 1.0, 1.5]))`, three rays: ahead, to the left and behind. Then it tries `scan_to_points(ANGLES, DISTANCES)`, the 36 rays of the room of the slider, and three other scans, among them an empty one. The picture draws your points in the room.
        """),
        L.task("Fill in the three `...`, so `scan_to_points` gives one row (x, y) per ray."),
    ])
    return


@app.cell(hide_code=True)
def exercise_points():
    box_points = L.code_box("points", lines=8)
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
            "Step 3 of the recipe for every ray at once: with arrays, `distances * np.cos(angles)` multiplies each distance by the cosine of its own angle.",
            "`np.array([x, y])` has two rows, one with all the x and one with all the y. A point cloud wants it the other way around: one row per ray.",
            "`x = distances * np.cos(angles)`, `y = distances * np.sin(angles)` and `return np.array([x, y]).___`",
        ],
        why="`distances * np.cos(angles)` and `distances * np.sin(angles)` do step 3 of the recipe for every ray at once, and `np.array([x, y]).T` turns the two rows into one row (x, y) per ray, shape (36, 2) for the room.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_standing():
    mo.md(r"""
    ### Exercise 4. An accelerometer at rest
    """)
    return


@app.cell(hide_code=True)
def choice_standing_cell():
    choice_standing = L.choice(
        "standing",
        question="A robot stands still on a flat table. Its accelerometer measures along the axis that points straight up. What does it read?",
        options={
            "right": "About 9.8 m/s², upward",
            "zero": "0 m/s², since the robot does not move and nothing about it speeds up or slows down",
            "down": "About 9.8 m/s², downward, toward the floor",
        },
        correct="right",
        why={
            "right": "An accelerometer feels the push that keeps it from falling. On the table, the table pushes the robot up against gravity, so it reads about 9.8 m/s² upward. Falling freely, it would read 0. That reading is how a robot, or a phone, knows which way is down.",
            "zero": "Falling freely, it would read 0. On the table, something holds the robot up against gravity: what does the accelerometer feel of that?",
            "down": "Gravity pulls down, but the accelerometer feels the push that keeps the robot from falling: which way does the table push?",
        },
    )
    choice_standing
    return (choice_standing,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1852, Léon Foucault used a fast-spinning wheel in a frame to show that the Earth turns, and named the device a gyroscope. The gyroscope in an IMU today is a chip of a few millimeters with no spinning wheel at all. In 1971, during the Apollo 15 mission, a laser altimeter measured the height of the surface of the Moon from orbit by timing laser light. In 2005, the car Stanley of Stanford University won the DARPA Grand Challenge, 212 km through the Mojave Desert without a driver, with five lidars on its roof, a camera, two radars, GPS and an IMU.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The robots of [Arms, wheels, legs and wings: kinds of robots](/course/open/rob-kinds-of-robots?lang=en) had a body; in this lesson they got senses, each with its own kind of number. The domain *Robotics and embodied AI* puts these readings to work: the ticks of two wheels tell how far and which way a robot drove, the gyroscope helps keep that estimate on track, and the point cloud of a lidar becomes a map. The next lesson, *Motors and grippers: how a robot moves things*, looks at the other side of the loop: what turns a command into movement.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_standing, result_kinds, result_points, result_ticks):
    L.wrap_up(result_kinds, result_ticks, result_points, choice_standing)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
