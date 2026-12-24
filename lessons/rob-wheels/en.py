# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-wheels. Route: course/route/lessen/robotica.yaml. Checks, the car, the mecanum robot, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-wheels", "en")
    C = L.checks   # the car, the mecanum robot, the stops of the slider, the course's functions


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
def quick_check_speeds():
    quick_speeds = L.choice(
        "quick-speeds",
        question="A robot with a differential drive has its two wheels 0.2 m apart. Its left wheel turns at 0.2 m/s and its right wheel at 0.4 m/s. How fast does it drive, and how fast does it turn?",
        options={
            "right": "0.3 m/s, and 1 radian per second to the left",
            "sum": "0.6 m/s, and 1 radian per second to the left, since both wheels push it forward",
            "turn": "0.3 m/s, and 1 radian per second to the right",
        },
        correct="right",
        why={
            "right": "The middle of the robot drives at the average, (0.2 + 0.4) / 2 = 0.3 m/s, and the robot turns at the difference divided by the distance between the wheels, (0.4 − 0.2) / 0.2 = 1 radian per second. The right wheel is faster, so the robot turns to the left.",
            "sum": "The middle of the robot is halfway between the two wheels: does it go as fast as both wheels together? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
            "turn": "The right wheel is the faster one: which way does the robot turn when its right wheel gets ahead? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
        },
    )
    quick_speeds
    return (quick_speeds,)


@app.cell(hide_code=True)
def quick_check_sideways():
    quick_sideways = L.choice(
        "quick-sideways",
        question="Why can a robot with a differential drive not slide sideways?",
        options={
            "right": "Its wheels can only roll along its heading",
            "dof": "It has only two degrees of freedom on a floor, one for each of its motors",
            "free": "Its small free wheel holds it in place",
        },
        correct="right",
        why={
            "right": "A wheel rolls forward and backward and does not slide along its axle. Both driven wheels sit on one axle, so the robot can drive along its heading and turn, and to get sideways, it turns first.",
            "dof": "On a floor, the robot has three degrees of freedom: x, y and its heading. What limits the directions it can move in at each moment? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
            "free": "The free wheel turns in every direction and holds nothing back: what do the two driven wheels allow? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
        },
    )
    quick_sideways
    return (quick_sideways,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en), a robot on two driven wheels drove along its heading and turned, and to get to a spot beside it, it had to turn first. Many robots that roll have other wheels. A car, and every robot built like one, steers its front wheels: it cannot turn on the spot, and its length sets how tight it can turn. Robots in warehouses and at RoboCup matches often roll on wheels with small rollers around their rim, and slide in any direction without turning. In this lesson you work out how tight a car turns, how far each of its front wheels turns, and how fast each of the four wheels of such a robot turns for a given motion. The wheels decide which moves a robot can make at each moment, and every plan for its path has to stay within those moves.

    **An everyday example.** A car cannot drive sideways into a parking spot beside it: the driver backs in on two arcs, with the steering wheel turned first one way and then the other. A shopping cart with four swivel wheels can be pushed sideways into the same kind of gap without turning at all.
    """)
    return


@app.cell(hide_code=True)
def predict_uturn():
    guess_uturn = L.guess(
        "uturn",
        question="A car has 2.7 m between its front and its rear axle, and turns its front wheels at most 35°. It wants to turn around in one go, in a street of 10 m from curb to curb. Does it fit?",
        options={
            "right": "No, it has to back up once: a three-point turn",
            "fits": "Yes, with room to spare, since the car is less than 5 m long and the street is twice that",
            "just": "Yes, with a few centimeters to spare",
        },
        reveal="**No, it has to back up once.** With its front wheels at 35°, the middle of the rear axle drives a circle with a radius of 2.7 / tan 35° = 3.86 m. The outer front wheel is farther from the center of that circle: 5.38 m. Its circle is 10.76 m across, the turning circle of the car, and a U-turn in one go takes about that much from curb to curb: more than the 10 m of the street. The driver turns, backs up once, and turns again.",
    )
    guess_uturn
    return (guess_uturn,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        A car steers with its front wheels, and its rear wheels always point straight ahead. Like the wheels of a differential drive, the wheels of a car roll forward and backward and do not slide sideways. For all four to roll without sliding, the car has to turn around one point, the center of the turn, with the axle of every wheel pointing at that center. The two rear wheels share one fixed axle, so the center lies on the line of the rear axle: to the left of the car in a turn to the left.

        Think of one front wheel in the middle of the front axle, turned by the **steering angle** δ, the Greek letter delta. The distance between the front and the rear axle is the **wheelbase** L. The middle of the rear axle, the middle of the front axle and the center form a triangle with a right angle at the rear axle, and its angle at the center is δ too. The tangent of an angle, tan, is the side across from it divided by the side next to it, so:

        ```
        tan δ = L / R
        R = L / tan δ
        ```

        R is the radius of the circle that the middle of the rear axle drives. The larger the steering angle, the tighter the circle: with L = 2.7 m, 20° gives 7.42 m, and 35°, as far as the car of the guess can steer, gives 3.86 m. A car cannot turn on the spot: a radius of 0 would need a steering angle of 90°. Below, that car from above at its tightest turn, facing up. The dashed lines run along the axles of the wheels and meet at the center.
        """),
        mo.Html(C.car_html(L.lang)),
        mo.md(r"""
        The real front wheels are not in the middle. The inner one, on the side of the turn, is half the **track** T closer to the center, where the track is the distance between the left and the right wheels, and the outer one is half the track farther away. For both axles to point at the center, the inner wheel turns farther than the outer one:

        ```
        inner = arctan(L / (R − T / 2))
        outer = arctan(L / (R + T / 2))
        ```

        The arctangent, arctan, goes back from a tangent to its angle. This is **Ackermann steering**: rods between the front wheels turn the inner one farther than the outer one. For the car of the guess, with T = 1.6 m, the inner wheel turns 41.5° and the outer one 30.1° at the tightest turn. If both turned equally far, their axles would point at two different centers, and the tires would scrub over the road.

        The outer front wheel drives the widest circle, at √((R + T / 2)² + L²) = 5.38 m from the center. Twice that, 10.76 m, is the **turning circle** of the car: about the width a car needs from curb to curb to turn around in one go.
        """),
        mo.Html(C.uturn_html(L.lang)),
        mo.md(r"""
        **Wheels with rollers.** An ordinary wheel rolls forward and backward, and holds still sideways. An **omni wheel** has small free rollers around its rim, each turning on an axle along the rim. Its motor rolls it forward and backward, and sideways it slides on its rollers. Three or four omni wheels at different angles let a robot drive in any direction and turn at the same time. A **mecanum wheel** has its rollers at 45°. The roller on the floor rolls freely across its own axle, so the wheel can only push along that axle: at 45°, forward and to one side.
        """),
        mo.Html(C.wheels_html(L.lang)),
        mo.md(r"""
        A mecanum robot rolls on four of these wheels, in two mirrored kinds. Seen from above, the floor rollers of the front left and the rear right wheel run from back left to front right: turning forward, those two push the robot forward and to the right. The floor rollers of the other two run the other way, and they push forward and to the left. All four forward: the pushes to the sides cancel, and the robot drives straight ahead. The front left and the rear right backward and the other two forward: now the pushes forward and backward cancel, and the robot slides to the left without turning.

        For a motion of vx forward and vy to the left, in m/s, and a turn ω, in radians per second, the speed of each wheel has three parts. Every wheel gets vx. A wheel that pushes forward and to the left gets +vy, and one that pushes forward and to the right −vy. And for the turn, the wheels on the left get −K · ω and the wheels on the right +K · ω, as in a differential drive. K is half the distance between the axles plus half the distance between the sides: 0.2 + 0.15 = 0.35 m for the robot of this lesson. Both count, since each wheel pushes at 45°. One row for each wheel, with the numbers that vx, vy and ω are multiplied by:

        | Wheel | Turning forward, it pushes | vx | vy | ω |
        |---|---|---|---|---|
        | front left | forward and to the right | 1 | −1 | −K |
        | front right | forward and to the left | 1 | 1 | K |
        | rear left | forward and to the left | 1 | ? | ? |
        | rear right | forward and to the right | 1 | ? | ? |

        With the four rows in a matrix M, one matrix product gives all four speeds: M @ [vx, vy, ω]. In exercise 3 you fill in the two rows with question marks.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **steering angle** | how far a car turns its front wheels, as the angle δ of a wheel in the middle of the front axle | `steer` |
        | **wheelbase** | L, the distance between the front and the rear axle | `wheelbase` |
        | **track** | T, the distance between the left and the right wheels | `track` |
        | **Ackermann steering** | steering in which the inner front wheel turns farther than the outer one, so that the axles of all four wheels meet at one center | `ackermann_angles(radius, wheelbase, track)` |
        | **turning circle** | the circle the outer front wheel drives at the largest steering angle; about the width a car needs to turn around in one go | — |
        | **omni wheel** | a wheel with free rollers around its rim: it rolls forward and backward, and slides sideways | — |
        | **mecanum wheel** | a wheel with free rollers at 45°: it pushes forward and to one side | `wheel_speeds(vx, vy, omega)` |
        | tan, arctan | the tangent of an angle, and the arctangent, which goes back from a tangent to its angle | `np.tan`, `np.arctan` |
        | degrees, radians | `np.radians` turns degrees into radians, and `np.degrees` radians into degrees | `np.radians(35)`, `np.degrees` |
        | δ, L, T, R | the steering angle, the wheelbase, the track and the radius of the turn | `steer`, `wheelbase`, `track`, `radius` |
        """),
        L.watch_out("Rollers pay for the freedom they give. They wear, gather dirt and slip more than an ordinary tire, so the turns of its wheels tell a mecanum robot less exactly where it is, and on a rough floor it bumps as one roller takes over from the next. A robot that never has to slide sideways mostly rolls on ordinary wheels."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To work out how a car or a mecanum robot moves:

    1. A car: turn the steering angle into radians with `np.radians`. The middle of the rear axle drives a circle with a radius of R = L / tan δ.
    2. Its front wheels: the inner one turns arctan(L / (R − T / 2)), the outer one arctan(L / (R + T / 2)). `np.degrees` turns the angles back into degrees.
    3. A mecanum robot: for each wheel, take vx, add +vy or −vy by the side the wheel pushes to, and add −K · ω on the left or +K · ω on the right.
    4. Put the four rows in a matrix M and multiply it with the motion: `M @ np.array([vx, vy, omega])` gives all four wheel speeds at once.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Three NumPy tools for this lesson. `np.tan` wants an angle in radians, and `np.radians` turns degrees into radians. `np.arctan` goes back from a tangent to an angle in radians, and `np.degrees` turns that into degrees. And `@` multiplies a matrix with a vector: each row of the matrix gives one number. Run the cell.
    """)
    return


@app.cell
def example_tools():
    import numpy as np

    _angle = 45   # degrees
    _slope = np.tan(np.radians(_angle))
    print(round(_slope, 3))

    _back = np.degrees(np.arctan(_slope))
    print(round(_back, 1))

    _rows = np.array([[1, 1], [1, -1]])
    print(_rows @ np.array([0.3, 0.1]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The tangent of 45° is 1: a slope that rises one meter for every meter across. `np.arctan` turns 1 back into π / 4 radians, and `np.degrees` into 45°. The first row of `_rows` adds the two numbers, 0.3 + 0.1 = 0.4, and the second row subtracts them, 0.3 − 0.1 = 0.2. In exercise 3, a matrix with four rows gives the speeds of four wheels in the same way.

    Below, the mecanum robot of this lesson from above, facing up, moving at 0.5 m/s without turning. The slider sets the direction it moves in, in degrees from straight ahead, counterclockwise: 90° is to the left. The arrows beside the wheels show how fast each wheel turns, with forward up. Move the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_direction_cell():
    explore_direction = L.explore("direction", "Direction (degrees)", lambda _v: C.direction_frame(_v, L.lang),
                                  start=90, values=list(C.DIRECTIONS), role="",
                                  task="Find the directions in which two of the wheels stand still, and the direction in which all four turn backward.")
    explore_direction
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At 0°, all four wheels turn forward at 0.5 m/s, and at 180°, all four turn backward. At 90°, the front left and the rear right wheel turn backward and the other two forward: the slide to the left. At 45°, 135°, 225° and 315°, two wheels stand still, and the other two push the robot along their rollers. In every direction, the two wheels on a diagonal turn equally fast, since the robot does not turn: only a turn ω would tell them apart.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_radius():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How tight does a car turn?

        `turning_radius(wheelbase, steer)` gets the `wheelbase` of a car in meters and its steering angle `steer` in degrees, and should give the radius of the circle that the middle of its rear axle drives. Replace the `...`, with `np.tan` and `np.radians`. The check calls `turning_radius(2.7, 35.0)`, the car of the guess, and tries six other cars. The picture drives your circles at 35°, 30° and 20°.
        """),
        L.task("Fill in the `...`, so `turning_radius` gives the radius of the turn."),
    ])
    return


@app.cell(hide_code=True)
def exercise_radius():
    box_radius = L.code_box("radius", lines=7)
    box_radius
    return (box_radius,)


@app.cell(hide_code=True)
def check_radius(box_radius):
    result_radius = L.check("radius", box_radius.value)
    result_radius
    return (result_radius,)


@app.cell(hide_code=True)
def hints_radius():
    L.hints(
        "radius",
        [
            "Step 1 of the recipe. In the triangle of the car, seen from the angle at the center, which side is the wheelbase, and which the radius?",
            "The tangent of the steering angle is the wheelbase divided by the radius, so the radius is the wheelbase divided by the tangent. `np.tan` wants the angle in radians.",
            "`return wheelbase / np.tan(___)`",
        ],
        why="`wheelbase / np.tan(np.radians(steer))` turns the steering angle into radians, takes its tangent and divides the wheelbase by it: for 2.7 m and 35°, 2.7 / 0.700 = 3.86 m. At 45°, the tangent is 1, and the radius is as long as the wheelbase.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_angles():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Two front wheels, one center

        `ackermann_angles(radius, wheelbase, track)` gets the `radius` of a turn to the left, the `wheelbase` and the `track` of the car, and should give the angles of the inner and the outer front wheel in degrees, so that both axles point at the center. Replace the two `...`: `inner` and `outer`, with `np.arctan` and `np.degrees`. The check calls `ackermann_angles(5.0, 2.7, 1.6)` and tries six other turns and cars. The picture draws your front wheels with their axles.
        """),
        L.task("Fill in the two `...`, so `ackermann_angles` gives the angles of the two front wheels."),
    ])
    return


@app.cell(hide_code=True)
def exercise_angles():
    box_angles = L.code_box("angles", lines=9)
    box_angles
    return (box_angles,)


@app.cell(hide_code=True)
def check_angles(box_angles):
    result_angles = L.check("angles", box_angles.value)
    result_angles
    return (result_angles,)


@app.cell(hide_code=True)
def hints_angles():
    L.hints(
        "angles",
        [
            "Step 2 of the recipe. If the middle of the car is `radius` from the center, how far is the inner front wheel, measured along the rear axle?",
            "The inner wheel is `radius - track / 2` from the center, the outer one `radius + track / 2`. Each angle is the arctangent of the wheelbase divided by that distance.",
            "`inner = np.degrees(np.arctan(wheelbase / (radius - track / 2)))` and `outer = ___`",
        ],
        why="`np.arctan(wheelbase / (radius - track / 2))` is the angle of the inner wheel in radians, and `np.degrees` turns it into degrees; the outer wheel has `+` in the same place. At a radius of 5 m: arctan(2.7 / 4.2) = 32.7° and arctan(2.7 / 5.8) = 25.0°. The closer to the center, the farther a wheel turns.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_wheels():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Four wheels, any direction

        `wheel_speeds(vx, vy, omega)` gets how fast the mecanum robot should move forward, `vx`, and to the left, `vy`, in m/s, and how fast it should turn to the left, `omega`, in radians per second. It should give the speeds of its four wheels, in the order front left, front right, rear left, rear right. The matrix `M` has one row for each wheel, with the numbers that `vx`, `vy` and `omega` are multiplied by, and the rows of the two front wheels are there. Replace the two `...` with the rows of the two rear wheels, with `K`, 0.35 m, as in the table of the idea. In the last line, `@` multiplies `M` by `np.array([vx, vy, omega])`, as in the worked example. The check calls `wheel_speeds(0.0, 0.3, 0.0)`, a slide to the left, and tries seven other motions. The picture drives the robot with your wheel speeds: forward, to the left, a quarter turn, and forward again.
        """),
        L.task("Fill in the two `...`, so `wheel_speeds` gives the speeds of all four wheels."),
    ])
    return


@app.cell(hide_code=True)
def exercise_wheels():
    box_wheels = L.code_box("wheels", lines=12)
    box_wheels
    return (box_wheels,)


@app.cell(hide_code=True)
def check_wheels(box_wheels):
    result_wheels = L.check("wheels", box_wheels.value)
    result_wheels
    return (result_wheels,)


@app.cell(hide_code=True)
def hints_wheels():
    L.hints(
        "wheels",
        [
            "Step 3 of the recipe. The rear left wheel pushes the same way as one of the front wheels, and sits on the same side as the other one: which is which?",
            "The rear left wheel pushes forward and to the left, like the front right wheel, so it gets `1` for `vy`; it sits on the left, so it gets `-K` for the turn. The rear right wheel pushes like the front left one, and sits on the right.",
            "`[1, 1, -K]` for the rear left wheel, and `[1, ___, K]` for the rear right one",
        ],
        why="The rear left wheel pushes forward and to the left, `+vy`, and sits on the left, `-K`: `[1, 1, -K]`. The rear right wheel pushes forward and to the right, `-vy`, and sits on the right, `+K`: `[1, -1, K]`. For a slide to the left at 0.3 m/s, the four speeds are −0.3, 0.3, 0.3 and −0.3 m/s.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.md(r"""
    ### Exercise 4. Into the gap
    """)
    return


@app.cell(hide_code=True)
def choice_gap_cell():
    choice_gap = L.choice(
        "gap",
        question="Three robots stand in a warehouse, each facing a shelf, with a free spot 0.5 m to its left. Which of them can get to that spot while it keeps facing the shelf the whole time?",
        options={
            "right": "The robot on four mecanum wheels",
            "car": "The robot with car steering, its front wheels turned all the way to the left",
            "diff": "The robot with a differential drive, since it can turn on the spot, drive and turn back",
        },
        correct="right",
        why={
            "right": "Its wheels let it slide: the front left and the rear right turn backward, the other two forward, and the robot moves 0.5 m to the left while it keeps facing the shelf. A car could only get there by parking, forward and back, and a differential drive by turning.",
            "car": "With its front wheels turned, a car drives a circle around a center on the line of its rear axle: can it get to the left without driving forward or back too?",
            "diff": "Turning on the spot turns it away from the shelf: can its two wheels move it to the left while it faces the shelf?",
        },
    )
    choice_gap
    return (choice_gap,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Steering that turns the inner wheel farther than the outer one is older than the car. Erasmus Darwin, an English doctor, described a steering of this kind for carriages in the 1750s. In 1816, Georg Lankensperger, a carriage maker at the court in Munich, received a Bavarian privilege for a steering in which each front wheel turns on a pivot of its own. Lankensperger's agent in London, Rudolph Ackermann, patented it there in 1818 for four-wheeled carriages, and the name Ackermann stuck. Wheels with free rollers around their rim go back at least to a US patent of 1919 by J. Grabowiecki. The mecanum wheel, with its rollers at 45°, comes from Bengt Ilon, an engineer at the Swedish company Mecanum AB, who patented it in the United States in the 1970s; the US Navy bought the rights in the 1980s. Mecanum wheels now move forklifts, wheelchairs and robots that have to slide sideways in tight places, and omni wheels roll under many small soccer robots in RoboCup, where a team from Cornell University brought them to the competition in 2000.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en), a robot drove along its heading and turned, and to get to a spot beside it, it had to turn first. In this lesson you met two other ways to roll. A car turns its front wheels so that the axles of all four wheels meet at one center: you computed the radius of its turn, R = L / tan δ, and the angles of its two front wheels. A robot on mecanum wheels slides in any direction: you gave each wheel its row in a matrix, and one matrix product gave all four wheel speeds. The domain *Robotics and embodied AI* builds on this: the next lesson, *Pick it up, put it down: pick-and-place*, moves from robots that roll to a robot over a table that picks up a part and puts it down somewhere else.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_gap, result_angles, result_radius, result_wheels):
    L.wrap_up(result_radius, result_angles, result_wheels, choice_gap)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
