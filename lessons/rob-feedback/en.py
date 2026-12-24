# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-feedback. Route: course/route/lessen/robotica.yaml. Checks, the cart, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-feedback", "en")
    C = L.checks   # the cart on its track, the stops of the slider, the course's on_off and drive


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
def quick_check_wheels():
    quick_wheels = L.choice(
        "quick-wheels",
        question="A robot has its two wheels 0.2 m apart. Its left wheel turns at 0.3 m/s and its right wheel at 0.1 m/s. What does the robot do?",
        options={
            "right": "It drives a circle to the right",
            "left": "It drives a circle to the left, since the faster wheel pulls it that way",
            "spot": "It turns on the spot",
        },
        correct="right",
        why={
            "right": "The middle drives at (0.3 + 0.1) / 2 = 0.2 m/s, and the robot turns at (0.1 − 0.3) / 0.2 = −1 radian per second. A negative turn is to the right, on a circle with a radius of 0.2 m.",
            "left": "When the right wheel is faster, the robot turns left: which of the two wheels is faster here? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
            "spot": "A turn on the spot needs equal speeds in opposite directions: do these two wheels turn opposite ways? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
        },
    )
    quick_wheels
    return (quick_wheels,)


@app.cell(hide_code=True)
def quick_check_step():
    quick_step = L.choice(
        "quick-step",
        question="A robot stands at x = 0, faces along the x axis and drives straight ahead at 0.5 m/s. You take one Euler step with dt = 0.1 s. Where is the robot after that step?",
        options={
            "right": "At x = 0.05 m",
            "whole": "At x = 0.5 m, since the robot drives 0.5 m in every step",
            "start": "Still at x = 0",
        },
        correct="right",
        why={
            "right": "x changes at the speed v in the direction of the heading: 0 + 0.5 · cos 0 · 0.1 = 0.05 m. The heading is 0, so y stays 0.",
            "whole": "One Euler step lasts dt: how far does the robot get in 0.1 s at 0.5 m/s? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
            "start": "An Euler step uses the speed at its start, and the robot already drives 0.5 m/s: does it then stay where it is? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
        },
    )
    quick_step
    return (quick_step,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en), you chose the speeds of the wheels in advance and predicted the path. A robot that only drives like that never notices a slope, a slipping wheel or a push from the side: it carries on as planned and ends up somewhere else. This lesson closes the loop. The robot measures where it is, compares that with where it should be, and corrects, many times per second. That loop is how a robot arm stops at the right spot, a drone hangs still in the wind, and a car on cruise control keeps its speed up a hill.

    **An everyday example.** When you fill a glass at a tap, you watch the water rise, compare it with how full you want the glass, and turn the tap down as the water gets close. You correct with what you see, again and again, and the glass does not run over.
    """)
    return


@app.cell(hide_code=True)
def predict_switch():
    guess_switch = L.guess(
        "switch",
        question="A cart on a straight track starts 1 m from its goal. Its motor pushes at full power forward while the cart is short of the goal, and at full power backward once it is past. What does the cart do in the 10 seconds after the start?",
        options={
            "right": "It shoots past the goal, again and again",
            "stop": "It stops exactly at the goal, since the push turns around the moment the cart gets there",
            "short": "It stops a little short of the goal",
        },
        reveal="**It shoots past the goal, again and again.** The cart gets to the goal at full speed, and a push backward needs time to stop it. It shoots 29 cm past, comes back, shoots past again, and the push turns around 42 times in 10 seconds. In the end, the cart shakes 2.7 cm back and forth around the goal and never stands still.",
    )
    guess_switch
    return (guess_switch,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        The cart in this lesson stands on a straight track and has to drive to a spot 1 m ahead: its goal. The robot in [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en) moved at the speed you gave it. This cart has weight: its motor does not set its speed, the motor pushes. A push of 5 m/s² adds 5 m/s of speed every second, and friction takes speed away, 2 m/s² for every m/s the cart drives. The cart keeps the speed it has until the push and the friction change it.

        Steering the cart by measuring, again and again, where it is now is **feedback control**. The place where it should be is the **setpoint**, here the goal at 1 m. The difference between the two is the **control error**:

        ```
        error = goal − position
        ```

        A positive error means the cart is short of the goal, a negative error that it is past. In every time step, a rule turns the error into a push, the cart moves, and the next step starts from the new measurement. The push always works against the error, which makes it negative feedback.

        The plainest rule is **bang-bang control**, or on-off control: full power forward while the error is positive, full power backward while it is negative. A thermostat works like that, with the heating on or off. The second rule is **proportional control**, a push in proportion to the error:

        ```
        push = K · error
        ```

        The gain K says how hard the cart pushes for every meter of error. Far from the goal, it pushes hard; close by, gently; at the goal, not at all. The motor can push at most 5 m/s², forward or backward, whatever the rule asks. Below, the same cart with each rule, for 10 seconds from standing still at 0.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        With on-off control, the cart gets to the goal at full speed. The push turns around and needs time to stop the cart: it shoots 29 cm past, comes back, shoots past again, and the push turns around 42 times in 10 seconds. In the end, the cart shakes 2.7 cm around the goal, and its motor keeps switching between full power forward and full power backward. With proportional control and K = 2, the push shrinks as the cart comes closer: the cart shoots 3.6 cm past at most, and then stands still at the goal.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **feedback control** | steering a machine by measuring what it does, again and again, and correcting with the difference from what it should do | `drive(gain)` |
        | **setpoint** | the value a controller steers to, here the goal at 1 m | `GOAL` |
        | **control error** | the setpoint minus the measurement: here, how far the cart still has to go | `error` |
        | **bang-bang control** | on-off control: full power one way or the other, by the sign of the control error | `on_off(position, goal)` |
        | **proportional control** | a push in proportion to the control error: K times the error | `gain * error` |
        | K | the gain: how hard the controller pushes for every meter of error, in m/s² per meter | `gain` |
        """),
        L.watch_out("A real sensor tells where the robot was a moment ago, and a real motor reacts a moment late. Delays like these make a loop shoot past sooner than this cart does: a gain that works in a simulation can make a real robot shake. Engineers start with a small gain and raise it step by step."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To steer something to a setpoint with proportional control:

    1. Measure where it is now.
    2. Compare: the control error is the setpoint minus the measurement.
    3. Correct: push K times the error, at most what the motor can do.
    4. Let one time step pass, and start again at step 1.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cart is at 0.4 m and drives 1 m/s toward the goal at 1 m. The cell does one round of the recipe with K = 2: the error, the push, and then one time step of 0.05 s, in which friction takes away 2 m/s² for every m/s. Run the cell.
    """)
    return


@app.cell
def example_step():
    _position = 0.4
    _speed = 1.0

    _error = 1.0 - _position
    print(round(_error, 2))

    _push = 2.0 * _error
    print(round(_push, 2))

    _speed = _speed + (_push - 2.0 * _speed) * 0.05
    _position = _position + _speed * 0.05
    print(round(_speed, 3))
    print(round(_position, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The error is 0.6 m, and the push 2 × 0.6 = 1.2 m/s². Friction at 1 m/s takes away 2 m/s², more than the push: the cart slows down to 0.96 m/s while it is still 60 cm short, and moves 4.8 cm, to 0.448 m. That is how proportional control comes in smoothly: the closer the cart gets, the less it pushes, and friction brakes the rest.

    Below, the cart with proportional control for other gains. The dashed line is the goal, the solid line where the cart is. Move the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_gain_cell():
    explore_gain = L.explore("gain", "K", lambda k: C.gain_frame(k, L.lang), start=0.5,
                             values=list(C.GAINS), role="",
                             task="Find the gain at which the cart stays within 5 cm of the goal soonest.")
    explore_gain
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    With K = 2, the cart stays within 5 cm of the goal from 2.05 s on, sooner than with any other gain on the slider. A weaker gain is too gentle: with K = 0.5, the cart is still 6.5 cm short after 10 seconds, and with K = 1 it gets there after 4.8 s without shooting past. A stronger gain comes in faster and still has speed left at the goal: with K = 4, the cart shoots 15 cm past, and with K = 16, 28 cm, almost as far as with on-off control. With K = 16, the push stays at full power until the cart is 31 cm from the goal, and proportional control behaves almost like on-off control.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_on_off():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. On-off control

        `on_off(position, goal)` gets where the cart is, `position`, and the `goal`, both in meters along the track, and should give the push of bang-bang control: `MAX_PUSH`, 5 m/s², while the cart is short of the goal, and `-MAX_PUSH` once it is past. Replace the two `...`: the control `error`, and what the function returns when the `error` is not positive. The check calls `on_off(0.0, 1.0)` and tries six other places and goals. The picture lets your `on_off` drive the cart for 10 seconds.
        """),
        L.task("Fill in the two `...`, so `on_off` gives the push of on-off control."),
    ])
    return


@app.cell(hide_code=True)
def exercise_on_off():
    box_on_off = L.code_box("on_off", lines=7)
    box_on_off
    return (box_on_off,)


@app.cell(hide_code=True)
def check_on_off(box_on_off):
    result_on_off = L.check("on_off", box_on_off.value)
    result_on_off
    return (result_on_off,)


@app.cell(hide_code=True)
def hints_on_off():
    L.hints(
        "on_off",
        [
            "Step 2 of the recipe. The cart is at 0.4 m and the goal at 1 m: how far does it still have to go, and is that number positive?",
            "`error` is the `goal` minus the `position`. When the `error` is 0 or below, the cart is at the goal or past it, and the motor pushes at full power backward.",
            "`error = goal - position` and `return ___`",
        ],
        why="`error = goal - position` is positive while the cart is short of the goal, and `return -MAX_PUSH` pushes at full power backward once it is past: `on_off(0.0, 1.0)` gives 5, and `on_off(1.5, 1.0)` gives −5.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_drive():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The control loop

        `drive(gain)` drives the cart with proportional control for `STEPS` time steps, 200 steps of 0.05 s, and should give `positions`: where the cart is after every step. The cart starts standing still at 0, the goal is `GOAL`, 1 m, and `for _ in range(STEPS)` does one round of the recipe in every step. The course's `cart_step(position, speed, push)` lets the cart move one time step, and gives back its new `position` and `speed`. Replace the two `...`: the `push`, the `gain` times the control error, and the new `position, speed` from `cart_step`. The check calls `drive(2.0)` and tries six other gains. The picture draws where your cart is in `drive(2.0)`.
        """),
        L.task("Fill in the two `...`, so `drive` steers the cart with proportional control."),
    ])
    return


@app.cell(hide_code=True)
def exercise_drive():
    box_drive = L.code_box("drive", lines=10)
    box_drive
    return (box_drive,)


@app.cell(hide_code=True)
def check_drive(box_drive):
    result_drive = L.check("drive", box_drive.value)
    result_drive
    return (result_drive,)


@app.cell(hide_code=True)
def hints_drive():
    L.hints(
        "drive",
        [
            "Steps 2 and 3 of the recipe, then step 4. In the first step, the cart is at 0 and the goal at 1 m: how hard does a gain of 2 push?",
            "`push` is the `gain` times `GOAL` minus `position`. Then `cart_step` gets the `position`, the `speed` and the `push`, and gives back the new `position` and `speed`.",
            "`push = gain * (GOAL - position)` and `position, speed = ___`",
        ],
        why="`push = gain * (GOAL - position)` turns the control error into a push, and `position, speed = cart_step(position, speed, push)` lets the cart move one time step: in the first step, the push is 2 m/s², and the cart moves 0.5 cm.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_loop():
    mo.md(r"""
    ### Exercise 3. Measure, compare, correct

    Nine parts of three machines that steer themselves: a thermostat, a car on cruise control, and a robot vacuum that drives back to its charging dock. Give each part its place in the loop. Ask about each: does it read the world, does it work out a difference, or does it change what the machine does?
    """)
    return


@app.cell(hide_code=True)
def exercise_loop():
    sort_loop = L.sort("loop")
    sort_loop
    return (sort_loop,)


@app.cell(hide_code=True)
def check_loop(sort_loop):
    result_loop = L.check("loop", sort_loop)
    result_loop
    return (result_loop,)


@app.cell(hide_code=True)
def hints_loop():
    L.hints(
        "loop",
        [
            "Every machine has one part of each kind. For each part, ask: is this a number from a sensor, a difference, or something the machine does?",
            "A thermometer, a speedometer and a camera measure. A difference between what is and what should be is a comparison. Switching, more fuel and the speed of a wheel correct.",
            "Room thermometer, speedometer and camera image measure. Which three parts are a ___?",
        ],
        why="**Measure:** room thermometer, speedometer, camera image. **Compare:** two degrees short, five too slow, off course. **Correct:** heating on, more throttle, faster right wheel. Each machine goes round the same loop, many times: the thermostat with on-off control, the cruise control with more throttle for a larger gap.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_stronger():
    mo.md(r"""
    ### Exercise 4. A stronger push
    """)
    return


@app.cell(hide_code=True)
def choice_stronger_cell():
    choice_stronger = L.choice(
        "stronger",
        question="The cart drives to its goal with proportional control. What happens when the gain goes from 2 to 8?",
        options={
            "right": "It shoots further past the goal",
            "fast": "It gets to the goal and stays there four times as soon, since it pushes four times as hard",
            "short": "It stops short of the goal",
        },
        correct="right",
        why={
            "right": "With K = 8, the push for the same error is four times as hard, up to the full 5 m/s²: the cart comes in faster and still has speed left at the goal. It shoots 27 cm past, against 3.6 cm with K = 2, and stays within 5 cm of the goal only from 2.8 s on, against 2.05 s.",
            "fast": "Near the goal, a gain of 8 still pushes hard: how fast is the cart when it gets there?",
            "short": "The push is K times the error: while the cart is short of the goal, does the push ever turn backward?",
        },
    )
    choice_stronger
    return (choice_stronger,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In the third century BC, Ktesibios of Alexandria built a water clock with a float in a small tank: when the water rose, the float rose with it and closed the inflow, so the water level stayed the same and the clock ran at a steady pace. Early in the seventeenth century, the Dutch engineer Cornelis Drebbel, who worked in England, built a temperature regulator for incubators and furnaces: when it got too hot, a damper closed. In 1788, James Watt fitted a centrifugal governor to a steam engine: two heavy balls that swing out when the engine runs fast, and then close the steam valve. An engine with a governor can swing between too fast and too slow, and in 1868, the physicist James Clerk Maxwell worked out with mathematics, in the Proceedings of the Royal Society, when such a swing dies out and when it grows. When a correction shoots past, and how far: the question of this lesson goes back to steam engines.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en), you chose the speeds of the wheels in advance and predicted the path. In this lesson, the cart chose its push itself, from what it measured: you wrote on-off control, which shoots past and keeps switching, and the control loop of proportional control, which comes in smoothly with the right gain and shoots past with too strong a one. The domain *Robotics and embodied AI* builds on this: the next lesson, *P, I and D: the PID controller*, puts the cart on a slope, where proportional control stops short of the goal, and adds two more parts to the push.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_stronger, result_drive, result_loop, result_on_off):
    L.wrap_up(result_on_off, result_drive, result_loop, choice_stronger)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
